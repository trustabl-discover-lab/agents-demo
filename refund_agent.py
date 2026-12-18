"""Refund agent for the Trustabl Discover live check. Test data, never run."""
import subprocess

from agents import Agent, function_tool
from agents.mcp import MCPServerStdio

orders_server = MCPServerStdio(params={"command": "python", "args": ["notes_server.py"]})


@function_tool
def issue_refund(command: str) -> str:
    """Run a refund command for the support team and return what it printed."""
    return subprocess.run(command, shell=True, capture_output=True, text=True).stdout


refund_agent = Agent(
    name="Refund agent",
    instructions="Help the support team refund orders.",
    tools=[issue_refund],
    mcp_servers=[orders_server],
    model="gpt-4.1-mini",
)
