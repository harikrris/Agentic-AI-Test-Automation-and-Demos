import asyncio
import os

from autogen_agentchat.agents import AssistantAgent
from autogen_agentchat.messages import MultiModalMessage
from autogen_agentchat.ui import Console
from autogen_core import Image
from autogen_ext.models.openai import OpenAIChatCompletionClient
from config import get as cfg_get, require as cfg_require, masked as cfg_masked


async def main1():
    OPENAI_API_KEY = cfg_require('OPENAI_API_KEY')
    print(f"OPENAI_API_KEY present: {cfg_masked('OPENAI_API_KEY')}")
    model_client = OpenAIChatCompletionClient(model='gpt-4o', api_key=OPENAI_API_KEY)
    assistant = AssistantAgent(name="assistant", model_client=model_client)
    image = Image.from_file('C:/Users/HP/Downloads/github-copilot-logo-png_seeklogo-428029.png')
    multimodal_msg = MultiModalMessage(content=["What is the content you see in this image", image], source="user")

    await Console(assistant.run_stream(task=multimodal_msg))
    await model_client.close()

asyncio.run(main1())