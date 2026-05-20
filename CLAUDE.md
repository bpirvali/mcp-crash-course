# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## Project Overview

This is an MCP (Model Context Protocol) crash course project demonstrating how to build MCP servers and integrate them with LangChain agents. The project uses UV workspace management to organize multiple MCP server implementations.

## Architecture

**Root-level Demo (`main.py`)**
- Demonstrates integrating an MCP server with a LangChain agent
- Uses `langchain-mcp-adapters` to load MCP tools into LangChain
- Connects to MCP servers via stdio transport using `ClientSession`
- Creates agents with `create_agent(llm, tools)` and invokes them asynchronously

**MCP Server Implementations**
- `servers/math_server.py` - Simple FastMCP server with stdio transport, provides add/multiply tools
- `servers/weather_server.py` - FastMCP server with SSE transport
- `servers/langchain_client.py` - Example of MultiServerMCPClient (commented out, reference implementation)

**UV Workspace Members**
- `servers/mcp-servers/weather/` - Workspace package using mcp[cli]
- `mcp-servers/shellserver/` - Workspace package using fastmcp

Each workspace member has its own pyproject.toml and virtual environment.

## Technology Stack

- **FastMCP**: Framework for building MCP servers with decorator-based tool definitions
- **langchain-mcp-adapters**: Bridges MCP tools to LangChain agents
- **UV**: Package manager and workspace orchestrator
- **Python 3.12+**: Required version (see `.python-version`)
- **OpenAI**: LLM provider (requires OPENAI_API_KEY in `.env`)

## Common Commands

**Running the main demo:**
```bash
cd /Users/behzad.pirvali/src/udemy/mcp-crash-course
python main.py
```

**Running standalone MCP servers:**
```bash
# Math server (stdio transport)
python servers/math_server.py

# Weather server (SSE transport)
python servers/weather_server.py
```

**Managing dependencies with UV:**
```bash
# Sync all workspace dependencies
uv sync

# Add a dependency to root project
uv add <package>

# Add a dependency to a workspace member
uv add <package> --package shellserver
```

**Working with workspace members:**
```bash
# Navigate to a workspace member
cd mcp-servers/shellserver

# Each member has its own venv, activate if needed
source .venv/bin/activate
```

## Key Patterns

**Creating MCP tools with FastMCP:**
```python
from mcp.server.fastmcp import FastMCP

mcp = FastMCP("ServerName")

@mcp.tool()
def tool_name(param: type) -> return_type:
    """Tool description"""
    return result

mcp.run(transport="stdio")  # or "sse"
```

**Connecting to MCP servers from LangChain:**
```python
# 1. Setup stdio server parameters
stdio_server_params = StdioServerParameters(
    command="python",
    args=["/path/to/server.py"]
)

# 2. Create client session
async with stdio_client(stdio_server_params) as (read, write):
    async with ClientSession(read_stream=read, write_stream=write) as session:
        await session.initialize()
        
        # 3. Load tools for LangChain (not session.list_tools())
        tools = await load_mcp_tools(session)
        
        # 4. Create and invoke agent
        agent = create_agent(llm, tools)
        result = await agent.ainvoke({"messages": [HumanMessage(content="...")]})
```

**Important:** Use `load_mcp_tools(session)` from langchain-mcp-adapters, not `session.list_tools()` which returns raw MCP tools incompatible with LangChain agents.

## Transport Types

- **stdio**: Standard input/output, used for local server processes (math_server.py)
- **SSE**: Server-Sent Events, used for HTTP-based servers (weather_server.py runs on port 8000)
- **HTTP**: For remote MCP servers via MultiServerMCPClient

## Environment Setup

The `.env` file at the root contains configuration including OPENAI_API_KEY. Make sure this is present before running the demo.
