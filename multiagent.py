import asyncio

from autogen_agentchat.agents import AssistantAgent
from autogen_agentchat.conditions import MaxMessageTermination
from autogen_agentchat.teams import RoundRobinGroupChat
from autogen_agentchat.ui import Console
from autogen_ext.models.openai import OpenAIChatCompletionClient
from config import get as cfg_get, require as cfg_require, masked as cfg_masked


async def multi_agents():

    OPENAI_API_KEY = cfg_require('OPENAI_API_KEY')
    print(f"OPENAI_API_KEY present: {cfg_masked('OPENAI_API_KEY')}")
    model_client = OpenAIChatCompletionClient(model='gemini-1.5-flash-8b', api_key=OPENAI_API_KEY)

    math_assistant = AssistantAgent(name="Teacher", model_client=model_client,
                               system_message="You are a math teacher. Explain concepts clearly and precisely and ask follow-up questions.")

    student_assistant = AssistantAgent(name="Student", model_client=model_client,
                                       system_message="You are a curious student. Ask questions and show your passion")

    team = RoundRobinGroupChat(participants=[math_assistant, student_assistant],
                               termination_condition=MaxMessageTermination(max_messages=6))
    await Console(team.run_stream(task="Lets discuss what is multiplication and how it works"))


asyncio.run(multi_agents())
