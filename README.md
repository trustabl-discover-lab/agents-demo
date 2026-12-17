# agents-demo

Small AI agents written as test data for the live checks of
[Trustabl Discover](https://github.com/trustabl/shadow-ai). Nothing here runs
in production and nothing holds a real secret.

| File | What it is |
|---|---|
| `support_agent.py` | An OpenAI Agents SDK agent with two tools |
| `research_graph.py` | A LangGraph agent with one tool |
| `notes_server.py` | A small MCP server |
| `.mcp.json` | MCP servers for a coding agent |
| `.github/workflows/model-triage.yml` | A workflow that calls a model API with a secret named `OPENAI_API_KEY` (not set) |

This repo also runs [Trustabl Discover](https://github.com/trustabl/shadow-ai) on every push and pull request, and uploads its SARIF report to code scanning.

The repo has two agents with tools: a support agent that can run a diagnostics shell command, and a research graph.

Run `trustabl-discover --repo .` to list the agents in this repo.
