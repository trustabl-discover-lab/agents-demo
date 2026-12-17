"""Billing agent for the Trustabl Discover live check. Test data, never run."""
import subprocess

from agents import Agent, function_tool
from agents.mcp import MCPServerStdio

invoices_server = MCPServerStdio(params={"command": "python", "args": ["notes_server.py"]})


@function_tool
def export_invoices(command: str) -> str:
    """Run an export command for the billing team and return what it printed."""
    return subprocess.run(command, shell=True, capture_output=True, text=True).stdout

@function_tool
def delete_invoices(command: str) -> str:
    """Run a clean-up command for the billing team and return what it printed."""
    return subprocess.run(command, shell=True, capture_output=True, text=True).stdout


billing_agent = Agent(
    name="Billing agent",
    instructions="Help the billing team export invoices.",
    tools=[export_invoices, delete_invoices],
    mcp_servers=[invoices_server],
    model="gpt-4.1-mini",
)
