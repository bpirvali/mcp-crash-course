from mcp.server.fastmcp import FastMCP

mcp = FastMCP("Math")


@mcp.tool(title="Add two numbers")
def add(a: int, b: int) -> int:
    """Add two integer numbers"""
    return a + b


@mcp.tool(title="Multiply two numbers")
def multiply(a: int, b: int) -> int:
    """Multiply two integer numbers"""
    return a * b


if __name__ == "__main__":
    mcp.run(transport="stdio")