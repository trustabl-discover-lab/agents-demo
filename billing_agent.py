"""Billing agent for the Trustabl Discover live check. Test data, never run."""
import subprocess

from agents import Agent, function_tool


@function_tool
def export_invoices(command: str) -> str:
    """Run an export command for the billing team and return what it printed."""
    return subprocess.run(command, shell=True, capture_output=True, text=True).stdout


billing_agent = Agent(
    name="Billing agent",
    instructions="Help the billing team export invoices.",
    tools=[export_invoices],
    model="gpt-4.1-mini",
)
