# SAP Joule Studio Projects

A portfolio of hands-on projects developed using **SAP Joule Studio**, exploring AI agents, agent extensions, SAP Business AI, and Agentic AI workflows.

These projects were built during the hands-on practice for the **SAP Certified – Joule Studio Developer** certification, using the 24-hour Joule Studio practice environment provided for the certification.

> **Fictional scenario data:** "Barton Industrial Supply" is a fictional company created for this practice scenario. All customer, billing, invoice, contract, and payment data in these projects is mock/scenario data — no real company or customer data is used. Any target metrics mentioned in the project documents are scenario targets, not measured production results.

## About

These projects demonstrate practical learning and implementation of AI-powered solutions for enterprise business scenarios, with a focus on intelligent information retrieval, business process analysis, escalation rules, and responsible AI.

## My Role

What I did:

- Defined the business scenarios and agent intents (customer billing review; financial closing escalation).
- Wrote the prompts and answered Joule Studio's clarifying questions during the 24-hour practice access.
- Reviewed the generated intent, product requirements, and specifications, and applied fixes where the generated output did not match the scenario.
- Ran the agent tests in Joule Studio and reviewed the results.
- Exported the projects (zip download) before the practice access expired and published them to GitHub.

What Joule Studio did:

- Generated the agent scaffolding, code, and tests from my intent and answers (intent-based development). Files such as the agent runtime code and platform test setup are platform-generated, and some platform files referenced by the configuration (for example `prebuilt_tests/`) are not part of this export.

## Projects

### 1. Customer Billing Review Agent

**Domain:** SAP Business AI | AI Agents | Finance

A read-only conversational AI agent designed to help finance teams review customer billing information and contractual payment terms. It works on the fictional Barton Industrial Supply scenario with mock customer and contract data.

**Key Features**
- Retrieves customer billing and invoice information.
- Retrieves contractual payment terms.
- Compares actual payment behavior against agreed terms.
- Identifies billing and payment discrepancies.
- Generates structured billing review summaries.
- Enforces read-only access and declines out-of-scope financial actions.

**Technologies**
- SAP Joule Studio
- Python
- AI Agents
- MCP (Model Context Protocol)
- Pytest

**Testing Results**
- 125/125 tests passed in the Joule Studio test run, which included SAP platform prebuilt tests; 23 agent-owned tests are included in this repo.
- Code coverage: 73.08% (from that Joule Studio test run)

**Screenshots**

![Agent intent and fixes](Customer-Billing-Review-Agent/screenshots/01-agent-intent-and-fixes.png)

![Customer billing preview](Customer-Billing-Review-Agent/screenshots/02-customer-billing-preview.png)

![Agent preview screen](Customer-Billing-Review-Agent/screenshots/03-agent-preview-screen.png)

![Testing overview](Customer-Billing-Review-Agent/screenshots/04-joule-studio-projects-overview.png)

![Business goals and milestones](Customer-Billing-Review-Agent/screenshots/06-testing-overview.png)

### 2. Financial Closing Assistant Extension

**Domain:** SAP Business AI | Agent Extensions | Finance

An extension concept for the Financial Closing Assistant that introduces company-specific escalation rules to help identify critical risks and prioritize financial closing activities.

**Key Features**
- **Critical:** Identifies posting errors exceeding €100,000.
- **Urgent:** Highlights incomplete closing tasks with fewer than four hours remaining.
- **Flag:** Identifies overdue tasks blocking downstream activities.
- Generates prioritized summaries with references and recommended next steps.
- Preserves the existing assistant's capabilities.
- Maintains a strictly read-only advisory approach.

**Technologies**
- SAP Joule Studio
- SAP Business AI
- Agent Extensions
- Agentic AI

**Screenshot**

![Financial Closing Assistant Extension](01-financial-closing-extension-overview.png)

## Skills Demonstrated

- SAP Joule Studio
- SAP Business AI
- AI Agent Development
- Agent Extensions
- Agentic AI
- Python
- Model Context Protocol (MCP)
- Prompt Engineering
- AI Safety and Guardrails
- Software Testing
- Business Process Analysis

## About the Developer

I am an Electronics and Telecommunication Engineering student interested in **AI Engineering, enterprise AI solutions, and full-stack software development**.

I have also earned the **SAP Certified – Joule Studio Developer** certification.

## Disclaimer

These projects were developed in an SAP learning and practice environment. They are learning and portfolio projects, not production deployments. SAP names and platform references belong to their respective owners. Any platform-generated materials remain subject to applicable SAP terms and permissions.
