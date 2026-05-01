"""
BazaarLink + AutoGen — AssistantAgent with auto:free routing.

Get a free key: https://bazaarlink.ai/free
Full guide:     https://bazaarlink.ai/blog/ai-agent-self-register-api-key-langchain-crewai
"""

import os
import autogen

config_list = [{
    "model": "auto:free",
    "api_key": os.environ["BAZAARLINK_API_KEY"],
    "base_url": "https://bazaarlink.ai/api/v1",
}]

assistant = autogen.AssistantAgent(
    name="assistant",
    llm_config={"config_list": config_list},
)

user_proxy = autogen.UserProxyAgent(
    name="user",
    human_input_mode="NEVER",
    max_consecutive_auto_reply=1,
)

user_proxy.initiate_chat(
    assistant,
    message="What are the top 3 benefits of using LLM agents for automation?",
)
