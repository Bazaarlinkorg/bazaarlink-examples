"""
BazaarLink + LangChain — agent that provisions its own API key.

Useful for multi-agent systems, auto-scaling deployments, or any scenario
where you want per-agent usage tracking without manual key management.

Full guide: https://bazaarlink.ai/blog/ai-agent-self-register-api-key-langchain-crewai
"""

import requests
from langchain_openai import ChatOpenAI


def bootstrap_agent(name: str) -> ChatOpenAI:
    """Register a new agent and return a ready-to-use ChatOpenAI instance."""
    response = requests.post(
        "https://bazaarlink.ai/api/v1/agents/register",
        json={"name": name},
    )
    response.raise_for_status()
    data = response.json()

    print(f"Registered: {name}")
    print(f"API key   : {data['api_key'][:12]}...")
    print(f"Claim URL : {data['upgrade_url']}")

    return ChatOpenAI(
        model="auto:free",
        openai_api_key=data["api_key"],
        openai_api_base="https://bazaarlink.ai/api/v1",
    )


# Each instance gets its own key and independent usage tracking
worker_1 = bootstrap_agent("langchain-worker-1")
worker_2 = bootstrap_agent("langchain-worker-2")

print(worker_1.invoke("What is 2 + 2?").content)
print(worker_2.invoke("What is the capital of France?").content)
