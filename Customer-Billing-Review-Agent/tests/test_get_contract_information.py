"""Unit tests for the get_contract_information custom tool.

Verifies the tool returns correct contract data, handles unknown customers,
and is properly configured as a LangChain StructuredTool.
"""
import pytest
from unittest.mock import patch

pytestmark = pytest.mark.usefixtures("add_agent_to_path")


class TestContractInformationTool:
    """Tests for the contract information tool."""

    def test_tool_name(self):
        """Tool must be named get_contract_information."""
        from contract_information_tool import get_contract_information_tool
        tool = get_contract_information_tool()
        assert tool.name == "get_contract_information"

    def test_tool_description_mentions_readonly(self):
        """Tool description must mention read-only nature."""
        from contract_information_tool import get_contract_information_tool
        tool = get_contract_information_tool()
        assert "READ-ONLY" in tool.description or "read-only" in tool.description.lower()

    def test_known_customer_c1000(self):
        """Customer C1000 returns correct contract terms."""
        from contract_information_tool import _get_contract_information
        result = _get_contract_information("C1000")
        assert result["found"] is True
        contract = result["contract"]
        assert contract["customerId"] == "C1000"
        assert contract["paymentTermsDays"] == 30
        assert contract["creditLimit"] == 500000.00
        assert len(contract["earlyPaymentDiscounts"]) == 1
        assert contract["earlyPaymentDiscounts"][0]["discountPercent"] == 2.0

    def test_known_customer_c2000(self):
        """Customer C2000 returns correct contract terms."""
        from contract_information_tool import _get_contract_information
        result = _get_contract_information("C2000")
        assert result["found"] is True
        contract = result["contract"]
        assert contract["paymentTermsDays"] == 45
        assert contract["creditLimit"] == 250000.00
        assert contract["earlyPaymentDiscounts"] == []

    def test_known_customer_c3000(self):
        """Customer C3000 returns correct contract terms."""
        from contract_information_tool import _get_contract_information
        result = _get_contract_information("C3000")
        assert result["found"] is True
        contract = result["contract"]
        assert contract["paymentTermsDays"] == 60
        assert contract["creditLimit"] == 1000000.00

    def test_unknown_customer_returns_default(self):
        """Unknown customer returns default terms with found=False."""
        from contract_information_tool import _get_contract_information
        result = _get_contract_information("ACME-999")
        assert result["found"] is False
        assert "customerId" in result["contract"]
        assert result["contract"]["customerId"] == "ACME-999"
        assert "message" in result
        assert "ACME-999" in result["message"]

    def test_customer_id_case_insensitive(self):
        """Customer ID lookup should be case-insensitive."""
        from contract_information_tool import _get_contract_information
        result_upper = _get_contract_information("C1000")
        result_lower = _get_contract_information("c1000")
        assert result_upper["found"] == result_lower["found"]
        assert result_upper["contract"]["paymentTermsDays"] == result_lower["contract"]["paymentTermsDays"]

    def test_contract_has_required_fields(self):
        """Every returned contract must have all required fields."""
        from contract_information_tool import _get_contract_information
        required_fields = [
            "customerId", "paymentTerms", "paymentTermsDays",
            "creditLimit", "currency", "earlyPaymentDiscounts"
        ]
        for cid in ["C1000", "C2000", "C3000"]:
            result = _get_contract_information(cid)
            for field in required_fields:
                assert field in result["contract"], f"Field {field} missing for {cid}"

    def test_tool_invocable_via_langchain(self):
        """Tool must be invocable as a LangChain tool."""
        from contract_information_tool import get_contract_information_tool
        tool = get_contract_information_tool()
        result = tool.invoke({"customer_id": "C1000"})
        assert isinstance(result, dict)
        assert "contract" in result
