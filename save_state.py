import asyncio
import json

from autogen_agentchat.agents import AssistantAgent
from autogen_agentchat.ui import Console
from autogen_ext.models.openai import OpenAIChatCompletionClient
from config import get as cfg_get, require as cfg_require, masked as cfg_masked


async def save_state():

    OPENAI_API_KEY = cfg_require('OPENAI_API_KEY')
    print(f"OPENAI_API_KEY present: {cfg_masked('OPENAI_API_KEY')}")
    model_client = OpenAIChatCompletionClient(model='gemini-1.5-flash-8b', api_key=OPENAI_API_KEY)

    agent1 = AssistantAgent(name="Helper", model_client=model_client)

    agent2 = AssistantAgent(name="Helper", model_client=model_client)

    await Console(agent1.run_stream(task="My favorite color is blue. Note this down as it will be used by other agent"))

    state = await agent1.save_state()

    with open("memory.json", "w") as f:
        json.dump(state, f, default=str)



    with open("memory.json", "r") as f:
        saved_state = json.load(f)

    await agent2.load_state(saved_state)
    await Console(agent2.run_stream(task="What is my favorite color?"))

    await model_client.close()

asyncio.run(save_state())