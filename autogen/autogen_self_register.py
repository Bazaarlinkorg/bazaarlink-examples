"""
BazaarLink + AutoGen — agent that self-registers its API key.

Full guide: https://bazaarlink.ai/blog/ai-agent-self-register-api-key-langchain-crewai
"""

import requests
import autogen

key = requests.post(
    "https://bazaarlink.ai/api/v1/agents/register",
    json={"name": "autogen-assistant"},
).json()["api_key"]

config_list = [{
    "model": "auto:free",
    "api_key": key,
    "base_url": "https://bazaarlink.ai/api/v1",
}]

assistant = autogen.AssistantAgent(
    "assistant",
    llm_config={"config_list": config_list},
)

user_proxy = autogen.UserProxyAgent(
    "user",
    human_input_mode="NEVER",
    max_consecutive_auto_reply=1,
)

user_proxy.initiate_chat(assistant, message="Explain agent self-registration in 2 sentences.")
