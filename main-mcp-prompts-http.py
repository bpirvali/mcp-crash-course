from fastmcp import FastMCP

mcp = FastMCP("mcp-prompts")


@mcp.prompt()
def ask_about_topic(topic: str) -> str:
    """Generates a user message asking for explanation about a topic."""
    return f"Can you please explain the concept of: {topic}"


# async def main() -> str:
#     return "Hello from mcp-prompts!"

if __name__ == "__main__":
    mcp.run(transport="http")
