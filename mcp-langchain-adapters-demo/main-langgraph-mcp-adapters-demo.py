import asyncio
import json

from dotenv import load_dotenv
from langchain.agents import create_agent
from langchain.messages import HumanMessage
from langchain_mcp_adapters.tools import load_mcp_tools
from langchain_openai import ChatOpenAI
from mcp import ClientSession, ListToolsResult, StdioServerParameters
from mcp.client.stdio import stdio_client

load_dotenv()
llm = ChatOpenAI(temperature=0)

stdio_server_params = StdioServerParameters(
    command="python",
    args=[
        "/Users/behzad.pirvali/src/udemy/mcp/langchain-mcp-adapters-demo/servers/math_server.py"
    ],
)


async def main():
    async with stdio_client(stdio_server_params) as (read, write):
        async with ClientSession(read, write) as session:
            # --- initialize session ---
            await session.initialize()  # this will fetch tools from the server

            # --- print tools ---
            mcp_tools: ListToolsResult = (
                await session.list_tools()
            )  # it will only return mcp tools
            json_str = json.dumps([t.model_dump() for t in mcp_tools.tools], indent=2)
            # print(json_str)

            # --- convert mcp tools to langchain ---
            lg_tools = await load_mcp_tools(session)
            tools: ListToolsResult = (
                await session.list_tools()
            )  # it will only return mcp tools
            json_str = json.dumps([t.model_dump() for t in tools.tools], indent=2)
            print(json_str)

            # --- print tools ---
            tools: ListToolsResult = await session.list_tools()

            # --- create the langgraph ReAct Agent ---
            agent = create_agent(llm, lg_tools)
            result = await agent.ainvoke({"messages": [HumanMessage(content="What is 54 + (2 * 3)?")]})
            print(result["messages"][-1].content)           

if __name__ == "__main__":
    asyncio.run(main())
