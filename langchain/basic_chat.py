"""
BazaarLink + LangChain — basic ChatOpenAI example.

Get a free key: https://bazaarlink.ai/free
Full guide:     https://bazaarlink.ai/blog/langchain-free-llm-api-setup
"""

import os
from langchain_openai import ChatOpenAI

llm = ChatOpenAI(
    model="auto:free",  # routes to a free model automatically
    openai_api_key=os.environ["BAZAARLINK_API_KEY"],
    openai_api_base="https://bazaarlink.ai/api/v1",
)

response = llm.invoke("Explain LangChain in one sentence.")
print(response.content)
