"""
BazaarLink + CrewAI — basic crew with auto:free routing.

Get a free key: https://bazaarlink.ai/free
Full guide:     https://bazaarlink.ai/blog/ai-agent-self-register-api-key-langchain-crewai
"""

import os
from crewai import Agent, Crew, Task
from langchain_openai import ChatOpenAI

llm = ChatOpenAI(
    model="auto:free",
    openai_api_key=os.environ["BAZAARLINK_API_KEY"],
    openai_api_base="https://bazaarlink.ai/api/v1",
)

researcher = Agent(
    role="Researcher",
    goal="Find and summarize key facts",
    backstory="An expert at finding and distilling information.",
    llm=llm,
    verbose=True,
)

task = Task(
    description="Summarize the main benefits of using free LLM APIs for prototyping.",
    expected_output="A 3-bullet summary.",
    agent=researcher,
)

crew = Crew(agents=[researcher], tasks=[task])
result = crew.kickoff()
print(result)
