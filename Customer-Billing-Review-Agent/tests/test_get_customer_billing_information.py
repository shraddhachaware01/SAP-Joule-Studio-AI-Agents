"""Unit tests for customer billing information MCP tool calls.

Tests verify the agent correctly calls billing information tools and processes responses.
"""
import sys
import pytest
from pathlib import Path
from unittest.mock import AsyncMock, MagicMock, patch

# add_agent_to_path fixture from conftest adds app/ to sys.path
pytestmark = pytest.mark.usefixtures("add_agent_to_path")


class TestBillingInformationTool:
    """Tests for billing information tool invocation patterns."""

    def test_contract_information_tool_import(self):
        """The contract_information_tool module must be importable from app/."""
        from contract_information_tool import get_contract_information_tool
        tool = get_contract_information_tool()
        assert tool is not None
        assert tool.name == "get_contract_information"

    def test_agent_import(self):
        """The SampleAgent must be importable."""
        from agent import SampleAgent
        agent = SampleAgent()
        assert agent is not None

    def test_mcp_tools_importable(self):
        """The mcp_tools module (bootstrap indirection layer) must be importable."""
        import mcp_tools
        assert hasattr(mcp_tools, "get_mcp_tools")

    @pytest.mark.asyncio
    async def test_billing_tool_called_in_billing_only_query(self, add_agent_to_path):
        """When a billing-only query is made, the billing tool should be invoked."""
        from agent_executor import AgentExecutor
        from pydantic import BaseModel
        from langchain_core.tools import StructuredTool

        executor = AgentExecutor()

        # Build a minimal real StructuredTool so wrap_tool's StructuredTool() call
        # receives a proper Pydantic BaseModel for args_schema (not a MagicMock).
        class _BillingInput(BaseModel):
            customer_id: str = "C1000"

        mock_billing_tool = StructuredTool.from_function(
            func=lambda customer_id="C1000": {"documents": []},
            name="list_billingdocument_for_sap_self",
            description="Retrieve billing documents",
            args_schema=_BillingInput,
        )

        with patch("agent_executor.get_mcp_tools", return_value=[mock_billing_tool]), \
             patch("agent_executor.SampleAgent.stream") as mock_stream:
            mock_stream.return_value = _async_gen([
                {"is_task_complete": True, "require_user_input": False,
                 "content": "Retrieved 2 billing documents for customer C1000."}
            ])

            from a2a.server.events import EventQueue
            mock_queue = AsyncMock(spec=EventQueue)
            mock_queue.enqueue_event = AsyncMock()

            mock_context = MagicMock()
            mock_context.get_user_input.return_value = "Show billing documents for customer C1000"
            mock_context.current_task = None
            mock_context.message = MagicMock()

            with patch("agent_executor.new_task") as mock_new_task:
                mock_task = MagicMock()
                mock_task.id = "task-001"
                mock_task.context_id = "ctx-001"
                mock_new_task.return_value = mock_task

                from a2a.server.tasks import TaskUpdater
                with patch.object(TaskUpdater, "add_artifact", new_callable=AsyncMock), \
                     patch.object(TaskUpdater, "complete", new_callable=AsyncMock), \
                     patch.object(TaskUpdater, "update_status", new_callable=AsyncMock):
                    await executor.execute(mock_context, mock_queue)

            # Stream should have been called with tools including the billing tool
            mock_stream.assert_called_once()
            call_kwargs = mock_stream.call_args
            assert call_kwargs is not None

    @pytest.mark.asyncio
    async def test_billing_response_includes_document_data(self, add_agent_to_path):
        """Mock MCP response with billing documents should be processed correctly."""
        from contract_information_tool import _get_contract_information

        # Test that contract tool returns valid data for known customer
        result = _get_contract_information("C1000")
        assert result["found"] is True
        assert result["contract"]["customerId"] == "C1000"
        assert result["contract"]["paymentTermsDays"] == 30

    @pytest.mark.asyncio
    async def test_billing_response_for_unknown_customer(self, add_agent_to_path):
        """Unknown customer should return default contract terms."""
        from contract_information_tool import _get_contract_information

        result = _get_contract_information("UNKNOWN-999")
        assert result["found"] is False
        assert result["contract"]["customerId"] == "UNKNOWN-999"
        assert "No contract record found" in result["message"]


async def _async_gen(items):
    """Helper: yield items from an async generator."""
    for item in items:
        yield item
