import asyncio
from pathlib import Path
from urllib.request import Request, urlopen

from mcp.server.fastmcp import FastMCP

mcp = FastMCP("ShellServer")
DEFAULT_TIMEOUT_SECONDS = 60
RESOURCE_PATH = Path(__file__).with_name("mcp_sdk_readme.md")
GIST_RAW_URL = "https://gist.githubusercontent.com/bpirvali/41834f77879257652c002d22d0ea8a1f/raw"

# --------------------------------
# -- run_shell
# --------------------------------
@mcp.tool()
async def run_shell(command: str) -> str:
    """Run a shell command with a timeout and capture command output.

    Returns:
        A formatted string containing the exit code, stdout, and stderr.
    """
    try:
        proc = await asyncio.create_subprocess_shell(
            command,
            stdout=asyncio.subprocess.PIPE,
            stderr=asyncio.subprocess.PIPE,
        )
    except Exception as exc:
        return (
            "exit_code: -1\n"
            "stdout:\n(empty)\n"
            f"stderr:\nfailed to start command: {exc}"
        )

    try:
        stdout_bytes, stderr_bytes = await asyncio.wait_for(
            proc.communicate(),
            timeout=DEFAULT_TIMEOUT_SECONDS,
        )
    except TimeoutError:
        proc.kill()
        await proc.communicate()
        return (
            "exit_code: -1\n"
            "stdout:\n(empty)\n"
            f"stderr:\ncommand timed out after {DEFAULT_TIMEOUT_SECONDS} seconds"
        )
    except Exception as exc:
        return (
            "exit_code: -1\n"
            "stdout:\n(empty)\n"
            f"stderr:\ncommand execution failed: {exc}"
        )

    stdout = stdout_bytes.decode("utf-8", errors="replace").strip()
    stderr = stderr_bytes.decode("utf-8", errors="replace").strip()

    return (
        f"exit_code: {proc.returncode}\n"
        f"stdout:\n{stdout if stdout else '(empty)'}\n"
        f"stderr:\n{stderr if stderr else '(empty)'}"
    )


# --------------------------------
# -- mcp_sdk_readme
# --------------------------------
@mcp.resource("file://mcp-sdk-readme")
async def mcp_sdk_readme() -> str:
    """Return the full text of the local MCP SDK README markdown file.

    Returns:
        The UTF-8 decoded contents of `mcp_sdk_readme.md` as a string.
    """
    def _read_resource() -> str:
        with open(RESOURCE_PATH, encoding="utf-8") as f:
            return f.read()

    try:
        return await asyncio.to_thread(_read_resource)
    except Exception as exc:
        return f"failed to read resource at {RESOURCE_PATH}: {exc}"


# --------------------------------
# -- mcp_sdk_readme
# --------------------------------
@mcp.tool()
async def fetch_gist() -> str:
    """Fetch the configured GitHub Gist content and return it.

    Returns:
        The UTF-8 decoded text content from the configured gist raw URL.
    """

    def _fetch() -> str:
        request = Request(
            GIST_RAW_URL,
            headers={"User-Agent": "shell-server-mcp/1.0"},
        )
        with urlopen(request, timeout=DEFAULT_TIMEOUT_SECONDS) as response:
            return response.read().decode("utf-8", errors="replace")

    try:
        return await asyncio.to_thread(_fetch)
    except Exception as exc:
        return f"failed to fetch gist at {GIST_RAW_URL}: {exc}"


if __name__ == "__main__":
    mcp.run(transport="stdio")
