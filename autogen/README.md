# AutoGen + BazaarLink

Connect AutoGen to a free LLM API using BazaarLink's `auto:free` routing.

**Full guide:** [bazaarlink.ai/blog/ai-agent-self-register-api-key-langchain-crewai](https://bazaarlink.ai/blog/ai-agent-self-register-api-key-langchain-crewai)

## Install

```bash
pip install pyautogen
```

## Examples

| File | What it shows |
|------|--------------|
| [autogen_basic.py](autogen_basic.py) | AssistantAgent + UserProxyAgent with auto:free |
| [autogen_self_register.py](autogen_self_register.py) | AutoGen agent that registers its own key |
