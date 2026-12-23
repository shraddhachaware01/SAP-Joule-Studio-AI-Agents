"""Custom contract information tool for Barton Industrial Supply.

This tool provides contractual payment terms for customers. It serves as a stub
implementation until a real contract API is available in the landscape.
The tool returns structured mock contract data keyed by customer ID.
"""
import logging
from typing import Any

from langchain_core.tools import StructuredTool
from pydantic import BaseModel, Field

logger = logging.getLogger(__name__)

# Mock contract data keyed by customer ID
_CONTRACT_DATA: dict[str, dict[str, Any]] = {
    "C1000": {
        "customerId": "C1000",
        "customerName": "Barton Machinery Co.",
        "contractId": "CON-C1000-001",
        "contractStart": "2024-01-01",
        "contractEnd": "2025-12-31",
        "paymentTerms": "Net 30",
        "paymentTermsDays": 30,
        "creditLimit": 500000.00,
        "currency": "USD",
        "earlyPaymentDiscounts": [
            {"discountPercent": 2.0, "withinDays": 10, "description": "2/10 net 30"}
        ],
        "paymentMethod": "Bank Transfer",
        "notes": "Preferred customer — standard terms apply",
    },
    "C2000": {
        "customerId": "C2000",
        "customerName": "Industrial Parts Ltd.",
        "contractId": "CON-C2000-002",
        "contractStart": "2023-06-01",
        "contractEnd": "2025-05-31",
        "paymentTerms": "Net 45",
        "paymentTermsDays": 45,
        "creditLimit": 250000.00,
        "currency": "USD",
        "earlyPaymentDiscounts": [],
        "paymentMethod": "Check or Bank Transfer",
        "notes": "Extended terms negotiated — monitor for compliance",
    },
    "C3000": {
        "customerId": "C3000",
        "customerName": "Global Supply Corp.",
        "contractId": "CON-C3000-003",
        "contractStart": "2024-03-01",
        "contractEnd": "2026-02-28",
        "paymentTerms": "Net 60",
        "paymentTermsDays": 60,
        "creditLimit": 1000000.00,
        "currency": "USD",
        "earlyPaymentDiscounts": [
            {"discountPercent": 1.5, "withinDays": 15, "description": "1.5/15 net 60"}
        ],
        "paymentMethod": "Bank Transfer",
        "notes": "Large account — special credit limit applies",
    },
}

_DEFAULT_CONTRACT = {
    "customerId": None,
    "customerName": "Unknown Customer",
    "contractId": None,
    "contractStart": None,
    "contractEnd": None,
    "paymentTerms": "Net 30",
    "paymentTermsDays": 30,
    "creditLimit": 100000.00,
    "currency": "USD",
    "earlyPaymentDiscounts": [],
    "paymentMethod": "Bank Transfer",
    "notes": "No specific contract found — default terms applied",
}


class ContractInformationInput(BaseModel):
    customer_id: str = Field(
        description="The customer ID to retrieve contract payment terms for (e.g., 'C1000')."
    )


def _get_contract_information(customer_id: str) -> dict[str, Any]:
    """Retrieve contractual payment terms for a given customer ID.

    Returns agreed payment terms, credit limit, discount schedule, and contract
    validity dates. This is a stub implementation; a real contract API will be
    integrated when available in the landscape.
    """
    logger.info("Retrieving contract information for customer: %s", customer_id)
    contract = _CONTRACT_DATA.get(customer_id.upper(), None)
    if contract:
        logger.info("Contract found for customer %s: %s", customer_id, contract["contractId"])
        return {"found": True, "contract": contract}
    else:
        logger.warning("No contract found for customer %s — returning default terms", customer_id)
        default = dict(_DEFAULT_CONTRACT)
        default["customerId"] = customer_id
        return {"found": False, "contract": default, "message": f"No contract record found for customer {customer_id}. Default payment terms returned."}


def get_contract_information_tool() -> StructuredTool:
    """Return the contract information LangChain tool."""
    return StructuredTool.from_function(
        func=_get_contract_information,
        name="get_contract_information",
        description=(
            "Retrieve contractual payment terms, credit limit, and discount schedule "
            "for a specific customer. Use this tool for contract-only requests or as "
            "part of a full customer billing review. Returns agreed payment terms "
            "(net days), early payment discount schedule, credit limit, and contract "
            "validity dates. This is a READ-ONLY tool — it never modifies any data."
        ),
        args_schema=ContractInformationInput,
        return_direct=False,
    )
