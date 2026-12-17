"""A small MCP server for the Trustabl Discover live check. Test data, never run."""
from mcp.server.fastmcp import FastMCP

server = FastMCP("notes")


@server.tool()
def list_notes() -> list[str]:
    """List the note titles."""
    return ["Release checklist", "On-call handbook"]


if __name__ == "__main__":
    server.run()
