

import asyncio
import os

from autogen_agentchat.agents import AssistantAgent, UserProxyAgent
from autogen_agentchat.conditions import TextMentionTermination
from autogen_agentchat.teams import RoundRobinGroupChat
from autogen_agentchat.ui import Console
from autogen_ext.models.openai import OpenAIChatCompletionClient
from config import get as cfg_get, require as cfg_require, masked as cfg_masked
from autogen_ext.tools.mcp import StdioServerParams, McpWorkbench

# Read OpenAI key from environment (use .env file locally). Do not hard-code secrets.
OPENAI_API_KEY = cfg_require('OPENAI_API_KEY')
print(f"OPENAI_API_KEY present: {cfg_masked('OPENAI_API_KEY')}")


async def agentic():
    server_params = StdioServerParams(command="npx", args= [
            "-y",
            "@modelcontextprotocol/server-filesystem",
            "D://AgenticAIOutput"
    ], read_timeout_seconds=60)

    fs_workbench = McpWorkbench(server_params)

    async with fs_workbench as fs_b:
        model_client = OpenAIChatCompletionClient(model='gpt-4o-mini', api_key=OPENAI_API_KEY)

        teacher = AssistantAgent(name="Teacher", model_client=model_client, workbench=fs_b, system_message="You are a math teacher. Help the user solve and understand the math problem."
                                                                                 "You have access to file system"
                                                                               "When the user enters 'Thanks done' or similar end the session by saying 'LESSON COMPLETE'")

        user = UserProxyAgent(name="Student")

        team = RoundRobinGroupChat(participants=[teacher,user],termination_condition=TextMentionTermination("LESSON COMPLETE"))


        await Console(team.run_stream(task="Can you explain 2x+3y=8?, feel free to create a file for student reference"))

        await model_client.close()

asyncio.run(agentic())

