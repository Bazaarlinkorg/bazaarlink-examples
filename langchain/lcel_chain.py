"""
BazaarLink + LangChain — LCEL chain with prompt template and output parser.

Get a free key: https://bazaarlink.ai/free
Full guide:     https://bazaarlink.ai/blog/langchain-free-llm-api-setup
"""

import os
from langchain_openai import ChatOpenAI
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser

llm = ChatOpenAI(
    model="auto:free",
    openai_api_key=os.environ["BAZAARLINK_API_KEY"],
    openai_api_base="https://bazaarlink.ai/api/v1",
)

prompt = ChatPromptTemplate.from_template("Summarize this in one sentence: {text}")
chain = prompt | llm | StrOutputParser()

result = chain.invoke({"text": "LangChain is a framework for building applications powered by language models."})
print(result)
