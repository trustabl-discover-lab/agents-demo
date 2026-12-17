"""Research agent (LangGraph) for the Trustabl Discover live check. Test data, never run."""
from langchain_core.tools import tool
from langgraph.prebuilt import create_react_agent


@tool
def search_notes(query: str) -> str:
    """Search the team's notes for a phrase."""
    notes = ["Release checklist", "On-call handbook", "Style guide"]
    return "\n".join(n for n in notes if query.lower() in n.lower())


research_agent = create_react_agent(
    "openai:gpt-4.1-mini",
    tools=[search_notes],
    prompt="You answer questions from the team's notes.",
)


def ask(question: str) -> str:
    out = research_agent.invoke({"messages": [("user", question)]})
    return out["messages"][-1].content
