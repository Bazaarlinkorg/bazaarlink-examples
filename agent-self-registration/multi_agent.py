"""
BazaarLink — spawning multiple agents, each with its own key.

Each agent gets independent usage tracking — useful for:
- Multi-agent pipelines where you want per-agent cost visibility
- Auto-scaling deployments (new instance = new key, no manual work)
- SaaS platforms where each customer gets their own agent

Full guide: https://bazaarlink.ai/blog/ai-agent-self-register-api-key-langchain-crewai
"""

import requests
from openai import OpenAI


def create_agent(name: str) -> OpenAI:
    reg = requests.post(
        "https://bazaarlink.ai/api/v1/agents/register",
        json={"name": name},
    ).json()
    print(f"Registered '{name}' — claim: {reg['upgrade_url']}")
    return OpenAI(
        base_url="https://bazaarlink.ai/api/v1",
        api_key=reg["api_key"],
    )


agents = {
    "planner": create_agent("planner-agent"),
    "executor": create_agent("executor-agent"),
    "reviewer": create_agent("reviewer-agent"),
}

# Each agent has its own key — usage is tracked separately in the dashboard
for role, client in agents.items():
    response = client.chat.completions.create(
        model="auto:free",
        messages=[{"role": "user", "content": f"Describe your role as a {role} in one sentence."}],
    )
    print(f"\n[{role}] {response.choices[0].message.content}")
