import asyncio

from autogen_agentchat.teams import RoundRobinGroupChat
from autogen_agentchat.ui import Console
from autogen_ext.agents.web_surfer import MultimodalWebSurfer
from autogen_ext.models.openai import OpenAIChatCompletionClient
from config import get as cfg_get, require as cfg_require, masked as cfg_masked


async def browser_agent():
    OPENAI_API_KEY = cfg_require('OPENAI_API_KEY')
    print(f"OPENAI_API_KEY present: {cfg_masked('OPENAI_API_KEY')}")
    model_client = OpenAIChatCompletionClient(model='gemini-1.5-flash-8b', api_key=OPENAI_API_KEY)

    web_surfer = MultimodalWebSurfer(name="WebSurfer", model_client=model_client, headless=False, animate_actions=True)

    agent_team = RoundRobinGroupChat(participants=[web_surfer], max_turns=3)

    await Console(agent_team.run_stream(task = "Navigate to google.com. Search for playwright and give me the first 5 Links and description which you find."))

asyncio.run(browser_agent())