import asyncio
from client.agent_client import ask_agent

async def chat():
    print("AI MCP Agent Chat")
    print("Type 'exit' to stop\n")
    while True:
        user_input = input("You: ").strip()
        if user_input.lower() == "exit":
            break
        response = await ask_agent(user_input)
        print(f"Agent: {response}\n")

asyncio.run(chat())