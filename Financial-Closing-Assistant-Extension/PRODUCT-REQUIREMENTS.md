# Product Requirements Document (PRD)

> **Scenario note:** This document describes a fictional practice scenario ("Barton Industrial Supply" and all customer/billing/contract data are mock data). Any metrics or targets in this document are scenario targets, not measured results.


**Title:** Financial Closing Escalation Rules — Agent Extension
**Date:** 2026-12-18
**Solution Category:** Agent Extension

## Product Purpose & Value Proposition

**Elevator Pitch:**
Finance teams spend valuable time manually triaging period-end issues. This extension automatically classifies closing problems by severity — Critical, Urgent, or Flag — and delivers a prioritized advisory summary so the right people act on the right issues first.

**Business Need:**
During financial close, controllers and close managers need to know immediately which issues carry the greatest risk or time pressure. Without automated escalation rules, all issues appear equal and critical items can be missed. This extension brings company-specific escalation logic directly into the Financial Closing Assistant.

**Expected Value:**
- Immediate triage of closing issues at query time, eliminating manual review steps
- 100% consistent application of escalation rules across all close cycles
- Read-only advisory mode preserves the integrity of the close process

**Product Objectives:**
1. Apply company-specific escalation rules automatically to every closing status query
2. Deliver a prioritized, structured summary (Critical → Urgent → Flag) with references and recommended next steps
3. Operate strictly in read-only advisory mode — never modify data, post documents, or complete tasks

## Requirements

### Must-Have Requirements

**R1: Critical Escalation — Posting Errors > €100,000**
- **User Story:** As a financial controller, I need posting errors above €100,000 to be automatically flagged as Critical so that I can prioritize their resolution before the close deadline.
- **Acceptance Criteria:**
  - Given a list of posting errors, when any error has an amount exceeding €100,000, then it is classified as Critical in the summary
  - The summary includes the document reference, error amount, affected account, and a recommended next step
- **Priority Rank:** 1

**R2: Urgent Escalation — Incomplete Tasks with < 4 Hours Remaining**
- **User Story:** As a close manager, I need incomplete closing tasks with fewer than four hours remaining in their scheduled window to be flagged as Urgent so that I can mobilize the right team immediately.
- **Acceptance Criteria:**
  - Given a list of open closing tasks, when a task has fewer than four hours until its scheduled completion time, then it is classified as Urgent
  - The summary includes the task reference, responsible team/owner, time remaining, and escalation contact
- **Priority Rank:** 2

**R3: Flag Escalation — Overdue Tasks Blocking Downstream Work**
- **User Story:** As a close manager, I need overdue tasks that are blocking downstream closing steps to be flagged so that downstream impacts are visible and can be acted upon.
- **Acceptance Criteria:**
  - Given a list of tasks, when a task is overdue and identified as a predecessor to downstream closing steps, then it is classified as Flag
  - The summary includes the blocked downstream task, the dependency chain, and a recommended remediation
- **Priority Rank:** 3

**R4: Prioritized Advisory Summary**
- **User Story:** As a financial controller, I need a structured summary presenting all escalated items in priority order (Critical → Urgent → Flag) with references, reasons, and recommended next steps so that I can act efficiently.
- **Acceptance Criteria:**
  - The summary always lists Critical items first, then Urgent, then Flag
  - Each item includes a reference ID, the reason for classification, and at least one recommended next step
  - If no items meet any escalation threshold, the summary explicitly states that no escalations are required
- **Priority Rank:** 4

**R5: Read-Only Advisory Mode (Strict)**
- **User Story:** As a compliance officer, I need the extension to operate strictly in advisory mode so that financial data integrity is never at risk.
- **Acceptance Criteria:**
  - The extension never posts documents, completes tasks, approves entries, or modifies the closing schedule
  - All existing capabilities of the Financial Closing Assistant are preserved unchanged
  - Every response is framed as advice or recommendation, not as an action taken
- **Priority Rank:** 5

## Solution Architecture

**Architecture Overview:**
An instruction-based agent extension is added to the Financial Closing Assistant. No new tools, MCP servers, or n8n workflows are introduced. The escalation logic is delivered entirely through additional agent instructions that augment how the base agent interprets and presents closing status information.

**Key Components:**
- **Financial Closing Assistant (base agent):** Existing orchestrator for journal entries, accruals, clearing, and analytical insights — unchanged
- **Closing Escalation Rules Extension:** Agent extension providing escalation classification instructions and summary formatting rules

### Automation & Agent Behaviour

**Automation Level:** Rule-based (instruction-driven classification within AI agent)

**Actions performed without human approval:**
- Classify closing issues against the three escalation tiers based on the rules
- Format and present the prioritized advisory summary

**Actions requiring human review:**
- All remediation steps are recommendations only — humans execute every action

**Guardrails & fail-safes:**
- Never post documents, complete tasks, approve entries, or modify the closing schedule
- If data is insufficient to classify an issue, present it as unclassified rather than guessing
- Preserve all existing base agent capabilities without modification
- Escalation logic applies only when the user queries closing status — never triggered autonomously

## Agent Extensibility & Instrumentation

**Agent Extensibility:**
- The extension adds only instructions to the base agent's default capability
- No tools or hooks are introduced (feature flags disabled in current environment)
- Future extensibility: MCP tool integration can be added when the `enable_agent_extension_mcp_server` flag is enabled

**Business Step Instrumentation:**

| Milestone | Achieved When | Log on Achievement | Log on Miss |
|---|---|---|---|
| M1: Escalation Rules Applied | All applicable closing items have been evaluated against the three escalation tiers | `M1.achieved: escalation rules applied — Critical: N, Urgent: N, Flag: N` | `M1.missed: escalation rule evaluation did not complete` |
| M2: Advisory Summary Delivered | Prioritized summary presented to user with references and next steps | `M2.achieved: advisory summary delivered to user` | `M2.missed: summary generation failed or was skipped` |

## Milestones

### M1: Escalation Rules Applied
- **Description:** All closing items retrieved by the base agent are evaluated against the three escalation tiers
- **Achieved when:** Every item has been classified as Critical, Urgent, Flag, or none
- **Log on achievement:** `M1.achieved: escalation rules applied — Critical: N, Urgent: N, Flag: N`
- **Log on miss:** `M1.missed: escalation rule evaluation did not complete`

### M2: Advisory Summary Delivered
- **Description:** A prioritized summary is presented to the user
- **Achieved when:** The user receives a structured response with all escalated items ranked by severity, with references, reasons, and next steps
- **Log on achievement:** `M2.achieved: advisory summary delivered to user`
- **Log on miss:** `M2.missed: summary generation failed or was skipped`
