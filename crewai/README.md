# CrewAI + BazaarLink

Connect CrewAI to a free LLM API using BazaarLink's `auto:free` routing.

**Full guide:** [bazaarlink.ai/blog/ai-agent-self-register-api-key-langchain-crewai](https://bazaarlink.ai/blog/ai-agent-self-register-api-key-langchain-crewai)

## Install

```bash
pip install crewai langchain-openai
```

## Examples

| File | What it shows |
|------|--------------|
| [crew_basic.py](crew_basic.py) | Basic crew with auto:free |
| [crew_self_register.py](crew_self_register.py) | Crew that registers its own API key |
