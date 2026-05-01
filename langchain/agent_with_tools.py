"""
BazaarLink + LangChain — tool-calling agent.

Uses auto:free for prototyping. For guaranteed tool-call support in production,
swap model to "openai/gpt-4o-mini" — same key and endpoint.

Get a free key: https://bazaarlink.ai/free
Full guide:     https://bazaarlink.ai/blog/langchain-free-llm-api-setup
"""

import os
from langchain_openai import ChatOpenAI
from langchain.agents import create_tool_calling_agent, AgentExecutor
from langchain_core.tools import tool
from langchain_core.prompts import ChatPromptTemplate


@tool
def get_word_count(text: str) -> int:
    """Count the number of words in a text."""
    return len(text.split())


@tool
def reverse_string(text: str) -> str:
    """Reverse a string."""
    return text[::-1]


llm = ChatOpenAI(
    model="auto:free",
    openai_api_key=os.environ["BAZAARLINK_API_KEY"],
    openai_api_base="https://bazaarlink.ai/api/v1",
)

prompt = ChatPromptTemplate.from_messages([
    ("system", "You are a helpful assistant with access to tools."),
    ("human", "{input}"),
    ("placeholder", "{agent_scratchpad}"),
])

tools = [get_word_count, reverse_string]
agent = create_tool_calling_agent(llm, tools, prompt)
executor = AgentExecutor(agent=agent, tools=tools, verbose=True)

result = executor.invoke({"input": "How many words are in 'the quick brown fox'? Also reverse it."})
print(result["output"])
