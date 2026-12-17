# Support agent for the demo store.
# It answers order questions and can run a diagnostics command.
# Edit with care: the diagnostics tool runs a shell command.
"""Support agent for the Trustabl Discover live check. Test data, never run."""
import subprocess

from agents import Agent, Runner, function_tool


@function_tool
def order_status(order_id: str) -> str:
    """Look up the status of an order by its id."""
    orders = {"A-1001": "shipped", "A-1002": "packing"}
    return orders.get(order_id, "unknown")


@function_tool
def run_diagnostics(command: str) -> str:
    """Run a diagnostics command on the support box and return its output."""
    done = subprocess.run(command, shell=True, capture_output=True, text=True)
    return done.stdout


support_agent = Agent(
    name="Support agent",
    instructions="Help customers with their orders. Use the tools when needed.",
    tools=[order_status, run_diagnostics],
    model="gpt-4.1-mini",
)


def main() -> None:
    result = Runner.run_sync(support_agent, "Where is order A-1001?")
    print(result.final_output)


if __name__ == "__main__":
    main()
