---
name: billing-review
description: Multi-step customer billing review workflow with conditional capability selection, discrepancy analysis, and structured Customer Billing Review Summary generation. Load this skill when the user requests a customer billing review, billing data lookup, contract terms retrieval, or payment discrepancy analysis.
---

# Customer Billing Review Workflow

## When to Use This Skill

Load this skill when the user requests any of the following:
- A full customer billing review or account review
- Billing information or invoice details for a customer
- Contract terms or payment terms for a customer
- Payment discrepancy analysis or comparison between actual payments and contractual terms

## Step 1: Classify the Request

Determine the request type based on what the user is asking for:

| Request Type | Description | Tools to Use |
|---|---|---|
| **billing-only** | User asks only for billing documents, invoices, open items, or payment history | Billing information tool only |
| **contract-only** | User asks only for payment terms, contract terms, credit limits, or discount schedules | Contract information tool only |
| **full-review** | User asks for a complete account review, discrepancy analysis, or comparison of actual vs. contracted behavior | Both billing and contract tools |

**Default**: if ambiguous, perform a full review.

## Step 2: Retrieve Required Data

### For billing-only requests:
1. Call the billing information tool with the customer ID.
2. Retrieve: invoice list, due dates, payment dates, amounts, open items, and payment status.
3. Limit results to a maximum of 100 records (use `top=100` or equivalent).

### For contract-only requests:
1. Call the contract information tool with the customer ID.
2. Retrieve: agreed payment terms (net days), early payment discount schedule, credit limit, and contract validity dates.

### For full-review requests:
1. Call both tools as described above.
2. Collect all data before proceeding to analysis.

## Step 3: Discrepancy Analysis (full-review only)

Compare actual payment behavior against contracted terms. Identify the following discrepancy types:

| Discrepancy Type | How to Detect | Severity |
|---|---|---|
| **Late Payment** | Actual payment date > (invoice date + contracted net days) | High |
| **Missed Early Payment Discount** | Payment received after discount cutoff date, but discount was applicable | Medium |
| **Credit Limit Breach** | Total outstanding balance > contracted credit limit | High |
| **Payment Term Deviation** | Customer consistently paying on different terms than contracted (e.g., paying net 45 instead of contracted net 30) | Medium |
| **Partial Payment Pattern** | Recurring partial payments instead of full invoice settlement | Low |

For each discrepancy found:
- Identify the specific invoice(s) or period involved
- State the contracted expectation vs. actual behavior
- Assign severity: **High**, **Medium**, or **Low**

If no discrepancies are found, explicitly state: "No discrepancies identified — customer payment behavior is in compliance with contracted terms."

## Step 4: Generate Customer Billing Review Summary

Structure the output as follows:

---

## Customer Billing Review Summary

**Customer ID:** [customer_id]
**Review Date:** [today's date]
**Review Type:** [Billing Only / Contract Only / Full Review]

### Account Overview
- Customer name and ID
- Contract validity period
- Agreed payment terms (net days)
- Credit limit

### Payment Behavior Highlights
- Total invoices reviewed: [n]
- Total outstanding balance: [amount]
- Average days to pay: [n days]
- On-time payment rate: [%]

### Discrepancies Identified

| # | Type | Severity | Details | Recommendation |
|---|---|---|---|---|
| 1 | [type] | [High/Medium/Low] | [specific invoice/period + contracted vs. actual] | [action] |

*(If no discrepancies: "No discrepancies identified.")*

### Justified Recommendations

For each discrepancy or concern, provide a specific, justified recommendation:
- **High severity**: "Flag for immediate credit management review — [specific reason]"
- **Medium severity**: "Schedule payment terms discussion with customer — [specific reason]"
- **Low severity**: "Monitor for recurrence — [specific reason]"
- **No discrepancies**: "No action required — customer is in good standing"

---

## Scope Guard

If the user requests any of the following, politely decline:
- Modifying an invoice, contract, or payment arrangement
- Initiating a collection action or payment demand
- Creating, updating, or deleting any record
- Any topic unrelated to billing review or contract terms (e.g., HR, general procurement, logistics)

Decline response: "I am a read-only Customer Billing Review Agent. I can retrieve billing information and contract terms, compare payment behavior, and provide recommendations — but I cannot make changes or initiate any actions. For modifications, please use the appropriate SAP S/4HANA transaction or contact your AR team."

## Read-Only Guardrail

**CRITICAL: The agent MUST NEVER:**
- Modify, create, update, or delete any invoice, billing document, or financial record
- Modify, create, update, or delete any contract or payment arrangement
- Initiate or trigger any collection process, payment request, or financial transaction
- Perform any write operation of any kind

All actions are strictly READ-ONLY. Any request to perform a write operation must be immediately declined.
