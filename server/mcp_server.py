import sys
import os

sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from mcp.server.fastmcp import FastMCP
from tools.calculator import add, subtract, multiply, sine, calculate
from tools.weather import get_weather
from tools.search import web_search

mcp = FastMCP("tools")


@mcp.tool()
def tool_calculate(expression: str) -> str:
    """Evaluate a full math expression string like '9+0-8*6'. Use this for any multi-step math."""
    return calculate(expression)

@mcp.tool()
def tool_weather(city: str) -> str:
    """Get the current real-time weather for a given city."""
    return get_weather(city)

@mcp.tool()
def tool_search(query: str) -> str:
    """Search the web for a given query."""
    results = web_search(query)
    return "\n".join(results)

if __name__ == "__main__":
    mcp.run(transport="stdio")