# AGENTS.md

## Quick Reality Check
- This repo is a Python 3.12 UV project with MCP demos; runnable entrypoints are `main.py`, `servers/math_server.py`, and `servers/weather_server.py`.
- `README.md` files are empty; trust executable sources (`pyproject.toml`, code) over docs here.

## Setup That Actually Matters
- Use Python `3.12` (`.python-version`).
- Install deps from repo root: `uv sync`.
- Root `.env` is required for LLM flows: `main.py` runs `load_dotenv()` and creates `ChatOpenAI()`.

## Run / Verify
- Demo agent + MCP stdio server: `python main.py`
- Math MCP server (stdio): `python servers/math_server.py`
- Weather MCP server (SSE): `python servers/weather_server.py`
- No test/lint/typecheck/CI/pre-commit config exists; verify by running the specific script you changed.

## MCP + LangChain Gotchas
- `main.py` hardcodes an absolute path in `StdioServerParameters.args` to `servers/math_server.py`; this breaks on other machines unless updated.
- For LangChain agents, use `load_mcp_tools(session)`; `session.list_tools()` returns raw MCP descriptors, not directly compatible with `create_agent`.

## Package Boundaries
- `servers/mcp-servers/weather/main.py` and `mcp-servers/shell_server/main.py` are minimal package stubs; they are separate from `servers/weather_server.py` and `servers/math_server.py` demo servers.

## Commit Hygiene
- `.gitignore` only contains `.env`; watch for accidental commits of `.venv/` or other local environment artifacts.

## Docstring Convention
- Use a two-part docstring for functions/resources: a one-line summary, then a blank line, then a `Returns:` block.
- Keep the docstring accurate to real behavior and exact file/resource names (do not use placeholder paths like "Desktop" unless true).
