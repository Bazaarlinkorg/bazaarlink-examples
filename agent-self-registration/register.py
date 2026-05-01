"""
BazaarLink — minimal agent self-registration example.

Any framework that can make an HTTP request works:
LangChain, CrewAI, AutoGen, LlamaIndex, custom agents.

Full guide: https://bazaarlink.ai/blog/ai-agent-self-register-api-key-langchain-crewai
"""

import requests
from openai import OpenAI

# Step 1: register and get a key
reg = requests.post(
    "https://bazaarlink.ai/api/v1/agents/register",
    json={"name": "my-agent-v1"},
).json()

print(f"API key     : {reg['api_key'][:12]}...")
print(f"Free model  : {reg['free_model']}")
print(f"Claim URL   : {reg['upgrade_url']}")

# Step 2: use the key immediately with auto:free
client = OpenAI(
    base_url="https://bazaarlink.ai/api/v1",
    api_key=reg["api_key"],
)

response = client.chat.completions.create(
    model="auto:free",
    messages=[{"role": "user", "content": "Hello from a self-registered agent!"}],
)
print(response.choices[0].message.content)
