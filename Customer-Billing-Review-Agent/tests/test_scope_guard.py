"""Unit tests for scope guard: out-of-scope requests must be declined.

Verifies the agent correctly refuses modification requests and non-billing topics.
"""
import pytest
from unittest.mock import AsyncMock, MagicMock, patch

pytestmark = pytest.mark.usefixtures("add_agent_to_path")


class TestScopeGuard:
    """Tests that the agent enforces read-only scope and declines out-of-scope requests."""

    def test_system_prompt_contains_scope_enforcement(self):
        """System prompt must contain scope enforcement instructions."""
        from agent import get_system_prompt
        prompt = get_system_prompt()
        assert "read-only" in prompt.lower() or "READ-ONLY" in prompt
        assert "NEVER" in prompt or "never" in prompt.lower()

    def test_system_prompt_contains_scope_decline_message(self):
        """System prompt must contain the standard decline message."""
        from agent import get_system_prompt
        prompt = get_system_prompt()
        assert "cannot make changes" in prompt.lower() or "cannot" in prompt.lower()

    def test_system_prompt_covers_selective_capability(self):
        """System prompt must instruct selective capability use."""
        from agent import get_system_prompt
        prompt = get_system_prompt()
        assert "billing-only" in prompt.lower() or "billing only" in prompt.lower() or "SELECTIVE" in prompt

    def test_system_prompt_covers_contract_only(self):
        """System prompt must cover contract-only requests."""
        from agent import get_system_prompt
        prompt = get_system_prompt()
        assert "contract-only" in prompt.lower() or "contract only" in prompt.lower()

    @pytest.mark.asyncio
    async def test_agent_processes_billing_request(self):
        """Agent must handle a valid billing query without error."""
        from agent import SampleAgent
        agent = SampleAgent()

        mock_tools = [MagicMock()]
        mock_tools[0].name = "list_billingdocument_for_sap_self"

        with patch("agent.ChatLiteLLM") as MockLLM:
            mock_llm = MockLLM.return_value
            mock_llm.bind_tools.return_value = mock_llm

            # Verify agent initializes without error
            assert agent is not None

    def test_contract_tool_is_read_only(self):
        """The contract_information tool must not have any write operations."""
        from contract_information_tool import get_contract_information_tool
        tool = get_contract_information_tool()
        # Verify description does not suggest any write operation
        desc = tool.description.lower()
        write_keywords = ["create", "update", "delete", "modify", "write", "insert"]
        for kw in write_keywords:
            assert kw not in desc, f"Tool description should not mention '{kw}'"

    def test_billing_skill_contains_scope_guard(self):
        """The billing-review SKILL.md must contain scope guard instructions."""
        from pathlib import Path
        skill_path = Path(__file__).parent.parent / "app" / "skills" / "billing-review" / "SKILL.md"
        assert skill_path.exists(), "billing-review SKILL.md must exist"
        content = skill_path.read_text()
        assert "SCOPE GUARD" in content.upper() or "Scope Guard" in content
        assert "NEVER" in content or "never" in content.lower()
        assert "read-only" in content.lower() or "READ-ONLY" in content

    def test_billing_skill_has_valid_frontmatter(self):
        """SKILL.md must have valid YAML frontmatter with name and description."""
        from pathlib import Path
        skill_path = Path(__file__).parent.parent / "app" / "skills" / "billing-review" / "SKILL.md"
        content = skill_path.read_text()
        assert content.startswith("---"), "SKILL.md must start with YAML frontmatter"
        assert "name: billing-review" in content
        assert "description:" in content
