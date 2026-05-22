from datetime import datetime
from mcp.server.fastmcp import FastMCP


mcp = FastMCP(name="Calendar MCP")

@mcp.tool()
def get_today() -> str:
    """Returns today's date"""
    return datetime.now().strftime("%A, %B %d, %Y")

if __name__ == "__main__":
    mcp.run(transport="stdio")