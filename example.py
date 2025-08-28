from mcp.server.fastmcp import FastMCP

mcp = FastMCP("sample_mcp", port=3002, host="0.0.0.0", debug=True)

@mcp.tool()
def get_weather(city: str) -> str:
    """Get the weather of a city(mock)"""
    return f"The weather in {city} is sunny."

mcp.run(transport="streamable-http")
