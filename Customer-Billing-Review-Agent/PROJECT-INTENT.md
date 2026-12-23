# Barton Industrial Supply — Customer Billing Review Agent

> **Scenario note:** This document describes a fictional practice scenario ("Barton Industrial Supply" and all customer/billing/contract data are mock data). Any metrics or targets in this document are scenario targets, not measured results.


## Business challenge

Barton Industrial Supply needs a read-only conversational AI agent that retrieves customer billing information and contractual payment terms, compares actual payment behavior with agreed contract terms, identifies discrepancies requiring attention, and provides a structured Customer Billing Review Summary with justified recommendations. The agent must use only the relevant capability for billing-only or contract-only requests, and both for complete customer reviews. It must decline out-of-scope requests and never modify invoices, contracts, payment arrangements, or initiate collections.

## Business Goals & Success Criteria

| Metric | Baseline | Target | Timeline | Process / Capability | Source |
|--------|----------|--------|----------|----------------------|--------|
| Customer billing review time | 30 min/review | ≤ 15 min/review (50% reduction) | 3 months | Customer Billing Review | user |
| Payment discrepancy detection rate | ~80% | ≥ 95% | 3 months | Customer Billing Review | user |
| Billing query response time | ~2 hours | ≤ 2 minutes | 3 months | Customer Billing Information / Contract Information | user |

## Key Milestones

1. **Query scoping** — Agent receives a customer billing request and correctly determines whether billing-only, contract-only, or a full review is needed.
2. **Billing data retrieval** — Agent retrieves customer billing documents and open items using the Customer Billing Information capability.
3. **Contract terms retrieval** — Agent retrieves agreed payment terms from the Contract Information capability (for contract or full-review requests).
4. **Discrepancy analysis** — Agent compares actual payment behavior against contractual terms and identifies items requiring attention.
5. **Summary generation** — Agent produces a structured Customer Billing Review Summary with clear findings and justified recommendations, presented in natural language.

## Business Architecture (RBA)

### End-to-End Process

Lead to Cash (E2E)

### Process Hierarchy

```
Lead to Cash (E2E)
└── Invoice to Cash (generic)
    └── Process accounts receivables and collect payment (BPS-366)
        └── Process accounts receivable (AR)
        └── Manage payments and bank communications
```

### Summary

The customer billing review challenge maps to the Lead to Cash end-to-end process, specifically the Invoice to Cash phase anchored by Process Accounts Receivable (BPS-366), covering open item management, payment processing, and customer payment collaboration.

## Fit Gap Analysis

| Requirement (business) | Standard asset(s) found | API ORD ID | MCP Server ORD ID | MCP Server Version | Webhook API ORD ID | Data Product ORD ID | Gap? | Notes / assumptions |
|------------------------|-------------------------|------------|-------------------|--------------------|--------------------|--------------------|------|---------------------|
| Retrieve customer billing documents | SAP S/4HANA — Open Item Management, Customer Payment Collaboration | `sap.s4:apiResource:CE_BILLINGDOCUMENT_0001:v1` | — | — | — | — | No | Billing Document OData API available; no MCP server found — agent integrates via API directly |
| Retrieve contractual payment terms | SAP S/4HANA — Settlement Management | — | — | — | — | — | Yes | Contract Terms APIs (Ariba, S/4) marked unavailable in landscape; custom Contract Information capability required |
| Compare actual vs. contractual payment behavior | SAP Analytics Cloud, Financial Analytics | — | — | — | — | — | Yes | No standard comparison capability available as an agent tool; custom agent reasoning logic required |
| Generate Customer Billing Review Summary with recommendations | — | — | — | — | — | — | Yes | Custom agent output — structured natural language summary with AI reasoning |
| Scope enforcement (read-only, decline out-of-scope) | — | — | — | — | — | — | Yes | Custom agent guardrails — prompt-level and tool-level enforcement |

### Key findings
- SAP S/4HANA covers the core accounts receivable process (BPS-366) via Customer Payment Collaboration, Open Item Management, and Dispute Management capabilities.
- The Billing Document OData API (`CE_BILLINGDOCUMENT_0001`) is available in the landscape; no MCP server wraps it — the agent will call it directly or via a custom MCP tool.
- Contract Terms APIs (SAP Ariba, S/4HANA) are unavailable in the customer's landscape; a custom Contract Information capability must be built or sourced.
- The discrepancy comparison and summary generation logic has no off-the-shelf counterpart — this is the agent's core AI reasoning responsibility.
- The read-only constraint and scope guard (decline non-billing requests, no data modification) must be enforced through agent prompt instructions and tool design.

## Recommendations

### Read-Only Conversational AI Agent for Customer Billing Review

#### Executive Summary

Pro-code Python AI agent with billing & contract MCP tools, read-only scope guard.

#### Recommended Solution

Build a Python-based A2A protocol AI agent that exposes two core capabilities as MCP tools: (1) Customer Billing Information — integrating with SAP S/4HANA's Billing Document API to retrieve invoices, open items, and payment history; (2) Contract Information — integrating with available contract data sources to retrieve agreed payment terms. The agent reasons over both datasets to identify discrepancies and generate a structured Customer Billing Review Summary. Strict read-only enforcement and out-of-scope request rejection are implemented at both prompt and tool levels.

#### Recommended solution category

AI Agent

#### Intent fit
95%
