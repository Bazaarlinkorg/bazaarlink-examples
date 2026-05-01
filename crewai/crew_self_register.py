"""
BazaarLink + CrewAI — crew that self-registers its API key.

Each crew deployment gets its own key and usage tracking — no manual key management.

Full guide: https://bazaarlink.ai/blog/ai-agent-self-register-api-key-langchain-crewai
"""

import requests
from crewai import Agent, Crew, Task
from langchain_openai import ChatOpenAI

# Register this deployment's key at startup
reg = requests.post(
    "https://bazaarlink.ai/api/v1/agents/register",
    json={"name": "crewai-deployment"},
).json()

llm = ChatOpenAI(
    model="auto:free",
    openai_api_key=reg["api_key"],
    openai_api_base="https://bazaarlink.ai/api/v1",
)

researcher = Agent(
    role="Researcher",
    goal="Analyze and summarize topics",
    backstory="Expert researcher with broad knowledge.",
    llm=llm,
)

task = Task(
    description="List 3 use cases for AI agents in software development.",
    expected_output="A numbered list of 3 use cases with one-line descriptions.",
    agent=researcher,
)

crew = Crew(agents=[researcher], tasks=[task])
print(crew.kickoff())
