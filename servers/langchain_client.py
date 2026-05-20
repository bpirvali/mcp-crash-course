import asyncio

from langchain_mcp_adapters.client import MultiServerMCPClient

from langchain.agents import create_agent

# from langchain.prebuilt import create_react_agent
from langchain_openai import ChatOpenAI 
from dotenv import load_dotenv

load_dotenv()
# from langchain.agents import create_agent

llm = ChatOpenAI(temperature=0)

async def main():
    print("Hello from mcp-crash-course!")


if __name__ == "__main__":
    asyncio.run(main())
    

# client = MultiServerMCPClient(
#     {
#         "math": {
#             "command": "python",
#             # Make sure to update to the full absolute path to your math_server.py file
#             "args": ["/path/to/math_server.py"],
#             "transport": "stdio",
#         },
#         "weather": {
#             # Make sure you start your weather server on port 8000
#             "url": "http://localhost:8000/mcp",
#             "transport": "http",
#         }
#     }
# )
# tools = await client.get_tools()
# agent = create_agent("openai:gpt-4.1", tools)
# math_response = await agent.ainvoke({"messages": "what's (3 + 5) x 12?"})
# weather_response = await agent.ainvoke({"messages": "what is the weather in nyc?"})