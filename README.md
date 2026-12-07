# Build an AI Release Readiness Agent
A hands-on workshop with Microsoft Foundry Toolkit, GitHub Platform and GitHub Copilot



## The Story

Imagine Contoso Shop, an online retail company that runs a modern e-commerce application and ships new releases regularly. Before every release, the release manager must answer one critical question: is the application ready to ship?

Today, that decision is made by manually checking build health, test results, and the open issue tracker before writing an update for stakeholders. This workshop replaces that manual review with an AI Release Readiness Assistant. You will build an agent that uses real local tool data to decide whether a release is safe to proceed. The agent will not guess, invent evidence, or approve risky actions. Instead, it will gather facts, explain blockers, and recommend next steps.

By the end of the workshop, you will have created a tool-grounded agent that:

1. **Gathers evidence** from build, test, and issue data using local tools.
2. **Assesses readiness** strictly from the data returned by those tools.
3. **Reports clearly** with an Overall Status, Evidence, Blockers, and Recommended Next Steps.
4. **Keeps the human in charge**, recommending actions without approving, merging, or deploying.

This hands-on journey walks you through setting up the repository, scaffolding the agent, connecting tools, validating the logic, evaluating performance, and adding a web UI.

---

## Build the Release Readiness Agent

| Step | Exercise | What you do | Platform focus |
| --- | --- | --- | --- |
| 1 | [Repository Creation & Advanced Security](workshop/exercise-01-Repocreation&Advancesecurity.md) | Create the repo from the template, enable code scanning and secret scanning, and verify the local environment. | GitHub and local setup |
| 2 | [Foundry Toolkit Setup & Agent Scaffold](workshop/exercise-02-foundryagentsetup.md) | Connect to a Foundry project, scaffold the agent, run it locally, and try it in Agent Inspector. | Microsoft Foundry Toolkit |
| 3 | [AI Release Readiness Agent with Tools](workshop/exercise-03-agentwithtools.md) | Add the agent instructions and local tools for build status, test results, and open issues. Verify that its findings come from tool results. | Foundry Agent Framework and GitHub Copilot |
| 4 | [Agent Testing and Quality Gate](workshop/exercise-04-agenttestingandqualitygate.md) | Add unit tests for the data-loading functions, validate readiness logic, and enable Copilot code review for pull requests. | GitHub Copilot and GitHub pull requests |
| 5 | [Agent Evaluation](workshop/exercise-05-agentevaluation.md) | Create an evaluation suite in Foundry Toolkit and automate agent evaluation with GitHub Actions. | Foundry evaluation and GitHub Actions |
| 6 | [Web UI (Optional)](workshop/exercise-06-web-ui-optional.md) | Add a FastAPI backend and React chat interface for the deployed agent. This is an optional extension, separate from the core sequence. | FastAPI and React |

---

## Prerequisites

- [VS Code](https://code.visualstudio.com/)
- [Azure CLI](https://learn.microsoft.com/en-us/cli/azure/install-azure-cli)
- [Azure Developer CLI](https://learn.microsoft.com/en-us/azure/developer/azure-developer-cli/install-azd)
- [Git](https://git-scm.com/downloads)
- [Foundry Toolkit extension](https://marketplace.visualstudio.com/items?itemName=ms-windows-ai-studio.windows-ai-studio)
- [GitHub Copilot](https://marketplace.visualstudio.com/items?itemName=GitHub.copilot)
- [Python 3.12 or later](https://www.python.org/downloads/)
- [Node.js and npm](https://nodejs.org/en/download/)

---

## Getting Started

Start with [Exercise 01: Repository Creation & Advanced Security](workshop/exercise-01-Repocreation&Advancesecurity.md) to create your repository and enable advanced security checks. Then follow the exercises in order to build, test, and enhance your agent.
