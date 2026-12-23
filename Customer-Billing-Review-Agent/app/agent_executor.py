import logging

from langchain_core.messages import SystemMessage
from langchain_core.messages.utils import count_tokens_approximately
from opentelemetry import trace

from a2a.server.agent_execution import AgentExecutor as A2AAgentExecutor, RequestContext
from a2a.server.events import EventQueue
from a2a.server.tasks import TaskUpdater
from a2a.types import (
    InternalError,
    Part,
    TaskState,
    TextPart,
    UnsupportedOperationError,
)
from a2a.utils import new_agent_text_message, new_task
from a2a.utils.errors import ServerError

from agent import SampleAgent
from contract_information_tool import get_contract_information_tool
from datetime_tool import get_datetime_tool
from load_skill_resources import get_load_skill_resource_tool
from mcp_providers.agw import get_mcp_tools
from prompt_injection_detector import wrap_tool

logger = logging.getLogger(__name__)
tracer = trace.get_tracer(__name__)


class AgentExecutor(A2AAgentExecutor):
    def __init__(self):
        self.agent = SampleAgent()
        self.skill_tools = [
            get_datetime_tool(),
            *get_load_skill_resource_tool(),
            get_contract_information_tool(),
        ]

    async def _run_agent(
        self,
        query: str,
        context_id: str,
        tools: list,
        updater: TaskUpdater,
    ) -> None:
        """Execute the agent and emit business milestone instrumentation.

        Business milestones (M1–M5) are logged here from the executor level.
        Detailed span instrumentation wraps the full execution.
        """
        # M1 — Request Scope Classification
        with tracer.start_as_current_span("M1_request_scope_classification"):
            query_lower = query.lower()
            if any(kw in query_lower for kw in ["billing", "invoice", "payment history", "open item"]) \
                    and not any(kw in query_lower for kw in ["contract", "terms", "credit limit"]):
                scope = "billing-only"
            elif any(kw in query_lower for kw in ["contract", "payment terms", "credit limit", "discount schedule"]) \
                    and not any(kw in query_lower for kw in ["billing", "invoice", "open item", "payment history"]):
                scope = "contract-only"
            else:
                scope = "full-review"
            logger.info("M1.achieved: request classified as %s", scope)

        with tracer.start_as_current_span("agent_execution"):
            async for item in self.agent.stream(query, context_id, tools=tools):
                is_task_complete = item["is_task_complete"]
                require_user_input = item["require_user_input"]
                content = item["content"]

                if require_user_input:
                    await updater.update_status(
                        TaskState.input_required,
                        new_agent_text_message(content, updater.task_id, updater.context_id),
                        final=True,
                    )
                    break
                elif is_task_complete:
                    # M5 — Customer Billing Review Summary Generated
                    if any(kw in content.lower() for kw in ["billing review summary", "recommendations", "discrepanc"]):
                        logger.info("M5.achieved: Customer Billing Review Summary delivered")
                    else:
                        logger.info("M5.achieved: response delivered to user")

                    await updater.add_artifact(
                        [Part(root=TextPart(text=content))], name="agent_result"
                    )
                    await updater.complete()
                    break
                else:
                    await updater.update_status(
                        TaskState.working,
                        new_agent_text_message(content, updater.task_id, updater.context_id),
                    )

    async def execute(self, context: RequestContext, event_queue: EventQueue) -> None:
        """Execute the agent and stream results back via A2A protocol.

        Discovers and loads MCP tools from Agent Gateway before each execution.
        The user token is read from the context var set by JWTContextMiddleware.

        Args:
            context: Request context containing user input and task info
            event_queue: Queue for publishing task status updates

        Raises:
            ServerError: On unrecoverable agent execution errors
        """
        query = context.get_user_input()
        task = context.current_task
        if not task:
            assert context.message is not None, "Cannot create task without a message"
            task = new_task(context.message)
            await event_queue.enqueue_event(task)

        # Load MCP tools — user token is read from context var set by JWTContextMiddleware
        mcp_tools = []
        try:
            mcp_tools = await get_mcp_tools()
            if not mcp_tools:
                logger.warning("No tools returned from Agent Gateway")
        except Exception as e:
            logger.error("Failed to load tools from Agent Gateway: %s", e)

        tools = [*mcp_tools, *self.skill_tools]

        # Wrap all tools with prompt injection scanning for uniform protection
        tools = [wrap_tool(t) for t in tools]

        from agent import get_system_prompt
        _system_prompt = get_system_prompt()
        _msg_tokens = count_tokens_approximately([SystemMessage(content=_system_prompt)])
        _total_tokens = count_tokens_approximately(
            [SystemMessage(content=_system_prompt)], tools=list(tools)
        )
        logger.info(
            "Loaded %d tool(s); token estimate — prompt: %d, tools: %d, total: %d",
            len(tools), _msg_tokens, _total_tokens - _msg_tokens, _total_tokens,
        )

        updater = TaskUpdater(event_queue, task.id, task.context_id)

        try:
            await self._run_agent(query, task.context_id, tools, updater)
        except Exception as e:
            logger.exception("Agent execution error")
            raise ServerError(error=InternalError()) from e

    async def cancel(self, context: RequestContext, event_queue: EventQueue) -> None:
        raise ServerError(error=UnsupportedOperationError())
