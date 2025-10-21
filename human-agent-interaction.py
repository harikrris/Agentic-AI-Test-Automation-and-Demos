import asyncio

from autogen_agentchat.agents import AssistantAgent, UserProxyAgent
from autogen_agentchat.conditions import MaxMessageTermination, TextMentionTermination
from autogen_agentchat.teams import RoundRobinGroupChat
from autogen_agentchat.ui import Console
from autogen_ext.models.openai import OpenAIChatCompletionClient
from config import get as cfg_get, require as cfg_require, masked as cfg_masked


async def human_agent():

    OPENAI_API_KEY = cfg_require('OPENAI_API_KEY')
    print(f"OPENAI_API_KEY present: {cfg_masked('OPENAI_API_KEY')}")
    model_client = OpenAIChatCompletionClient(model='gemini-1.5-flash-8b', api_key=OPENAI_API_KEY)

    assistant = AssistantAgent(name="Assistant", model_client=model_client,
                               system_message="You are a math tutor. Explain the concepts to the user with their queries. "
                                              "When the user enters Thanks done or similar end the session by saying 'LESSON COMPLETE'")

    user = UserProxyAgent(name="User")

    team=RoundRobinGroupChat(participants=[assistant, user], termination_condition=TextMentionTermination("LESSON COMPLETE"))

    await Console(team.run_stream(task="Can you help me solve 2x+3y=8"))

asyncio.run(human_agent())