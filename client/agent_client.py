import os
from dotenv import load_dotenv

from langchain_groq import ChatGroq
from langgraph.prebuilt import create_react_agent
from langchain_mcp_adapters.client import MultiServerMCPClient
from langchain_core.messages import HumanMessage


load_dotenv()

agent = None

async def setup_agent():

    global agent

    if agent is not None:
        return agent

    llm = ChatGroq(
        model="qwen/qwen3-32b",
        api_key=os.getenv("GROQ_API_KEY"),
        temperature=0
    )

    client = MultiServerMCPClient({
        "tools_server": {
            "command": "python",
            "args": ["server/mcp_server.py"],
            "transport": "stdio"
        }
    })

    tools = await client.get_tools()

    agent = create_react_agent(
        llm,
        tools,
        prompt=
        """You are an AI assistant with access to tools.
        STRICT RULES:
        - ALWAYS call the actual tool. NEVER write out function calls as text like <function=...>.
        - For math expressions like '9+0-8+8-6*9', break them down and call add/multiply tools step by step, then give the steps to reach the final answer.
        - For weather questions, ALWAYS call the weather tool and return only the result.
        - For searches, call the search tool.
        - After getting tool results, respond with a clean, short answer. No raw function syntax ever."""
)
    return agent


async def ask_agent(query):

    agent = await setup_agent()

    result = await agent.ainvoke({
        "messages": [HumanMessage(content=query)]
    })

    return result["messages"][-1].content