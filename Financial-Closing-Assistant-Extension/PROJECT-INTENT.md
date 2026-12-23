# Financial Closing Escalation Rules — Agent Extension

> **Scenario note:** This document describes a fictional practice scenario ("Barton Industrial Supply" and all customer/billing/contract data are mock data). Any metrics or targets in this document are scenario targets, not measured results.


Extend the Financial Closing Assistant with company-specific closing escalation rules to surface critical risks, urgent deadlines, and downstream blockers during the financial period-end close.

## Business Challenge

Finance teams running period-end close need a way to triage issues automatically. Three escalation tiers must be applied: posting errors above €100,000 must be flagged as **Critical**; incomplete closing tasks with fewer than four hours remaining in their window must be flagged as **Urgent**; overdue tasks that are blocking downstream work must be flagged with a **Flag** status. The assistant must provide a prioritized summary with references, reasons, and recommended next steps — strictly in read-only advisory mode, never posting documents, completing tasks, approving entries, or modifying the closing schedule.

## Business Goals & Success Criteria

| Metric | Baseline | Target | Timeline | Process / Capability | Source |
|--------|----------|--------|----------|----------------------|--------|
| Reduction in time to identify critical closing issues | — | Immediate triage at query time | Per close cycle | Financial Period-End Close | agent-derived |
| Advisory accuracy for escalation rules | — | 100% rule compliance (Critical/Urgent/Flag) | Per close cycle | Perform Accounting and Financial Close | agent-derived |

## Business Architecture (RBA)

### End-to-End Process

Record to Report (Finance E2E)

### Process Hierarchy

```
Record to Report (Finance)
└── Record to Report
    └── Perform accounting and financial close (BPS-413_002)
        └── Perform financial accounting
        └── Perform financial closing
```

### Summary

The escalation rules requirement maps directly to the "Perform accounting and financial close" sub-process within the Record to Report E2E, covering error identification, task status monitoring, and downstream dependency tracking during period-end close.

## Fit Gap Analysis

| Requirement (business) | Standard asset(s) found | API ORD ID | MCP Server ORD ID | MCP Server Version | Webhook API ORD ID | Gap? | Notes / assumptions |
|---|---|---|---|---|---|---|---|
| Identify posting errors > €100k as Critical | SAP S/4HANA Cloud (Private/Public), SAP Advanced Financial Closing | `sap.s4:apiResource:API_JOURNALENTRYITEMBASIC_SRV:v1` | — | — | — | Yes | No MCP server available; rule applied via agent instruction using existing assistant context |
| Incomplete closing tasks < 4h remaining as Urgent | SAP Advanced Financial Closing, SAP S/4HANA Cloud | `sap.s4:apiResource:CE_STATUTORYREPORTINGTASK_0001:v1` | — | — | — | Yes | No MCP server available; rule applied via agent instruction |
| Overdue tasks blocking downstream work as Flag | SAP Advanced Financial Closing, SAP S/4HANA Cloud | `sap.s4:apiResource:CE_CONSOLIDATIONUNITTASKRUN_0001:v1` | — | — | — | Yes | No MCP server available; rule applied via agent instruction |
| Prioritized advisory summary (read-only) | Financial Closing Assistant (base agent) | — | — | — | — | No | Base agent already operates in read-only advisory mode; extension adds escalation logic via instructions |

### Key Findings

- The base agent (Financial Closing Assistant) already handles read-only financial close orchestration — the extension adds escalation rule intelligence on top.
- Three escalation tiers (Critical / Urgent / Flag) are implemented purely as instruction logic since MCP server integration is not available in the current environment.
- SAP Advanced Financial Closing and SAP S/4HANA Cloud cover the "Perform accounting and financial close" sub-process with 20 products and 116 capabilities.
- No MCP servers were found for the relevant financial closing APIs; escalation reasoning relies on the base agent's existing data retrieval capabilities.
- The extension is strictly read-only: it must never post documents, complete tasks, approve entries, or modify the closing schedule.
- Industry variants (manufacturing, oil & gas, public sector, carbon accounting) are supported by the same RBA sub-process and require no additional extension scope.

## Recommendations

### Company-Specific Closing Escalation Rules via Agent Extension

#### Executive Summary

Extend Financial Closing Assistant with instruction-based escalation rules for Critical, Urgent, and Flag classification.

#### Recommended Solution

Add an agent extension to the existing Financial Closing Assistant (`sap.agtcloass:agent:financial-closing-assistant:v1`) that injects company-specific escalation instructions. The extension defines three tiers:
- **Critical**: Any posting error with an amount exceeding €100,000. Include document reference, amount, affected account, and recommended resolution path.
- **Urgent**: Any incomplete closing task with fewer than four hours remaining in its scheduled window. Include task reference, responsible team, time remaining, and escalation contact.
- **Flag**: Any overdue task identified as a blocker for downstream closing steps. Include the blocked downstream task, dependency chain, and recommended remediation.
The assistant must present a prioritized summary (Critical first, then Urgent, then Flag) with references, root-cause reasoning, and recommended next steps — strictly in advisory mode.

#### Recommended solution category

Agent Extension (instructions only)

#### Intent fit
95%
