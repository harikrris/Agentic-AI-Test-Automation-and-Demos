import asyncio

from autogen_agentchat.agents import AssistantAgent
from autogen_agentchat.conditions import MaxMessageTermination, TextMessageTermination
from autogen_agentchat.teams import SelectorGroupChat
from autogen_agentchat.ui import Console
from autogen_ext.models.openai import OpenAIChatCompletionClient
from config import get as cfg_get, require as cfg_require, masked as cfg_masked


async def multi_agent():

    OPENAI_API_KEY = cfg_require('OPENAI_API_KEY')
    print(f"OPENAI_API_KEY present: {cfg_masked('OPENAI_API_KEY')}")
    model_client = OpenAIChatCompletionClient(model='gemini-1.5-flash-8b', api_key=OPENAI_API_KEY)

    reporter_agent = AssistantAgent(name="Reporter", model_client=model_client, system_message="You are a reporter. You have to research and organize the data. Do not write any data just collect high quality data.")

    writer_agent = AssistantAgent(name="Writer", model_client=model_client, system_message="You are a writer. From the data collected, you have to write a well written article neatly and well organized. Keep it short and sweet")

    critic_agent = AssistantAgent(name="Critic", model_client=model_client, system_message="You are a critic. You have to analyze the report and provide your feedback. Say 'TERMINATE' once you are done with the review")

    max_message_termination = MaxMessageTermination(max_messages=10)

    text_msg_termination = TextMessageTermination("TERMINATE")

    msg_termination = max_message_termination | text_msg_termination

    team = SelectorGroupChat(participants=[reporter_agent, writer_agent, critic_agent], termination_condition=msg_termination, model_client=model_client, allow_repeated_speaker=True)

    await Console(team.run_stream(task="Research renewable energy trends and write a brief article about future of solar power."))

asyncio.run(multi_agent())
