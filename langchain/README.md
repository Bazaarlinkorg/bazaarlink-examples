# LangChain + BazaarLink

Connect LangChain to a free LLM API in 3 steps.

**Full guide:** [bazaarlink.ai/blog/langchain-free-llm-api-setup](https://bazaarlink.ai/blog/langchain-free-llm-api-setup)

## Install

```bash
pip install langchain langchain-openai
```

## Examples

| File | What it shows |
|------|--------------|
| [basic_chat.py](basic_chat.py) | ChatOpenAI with auto:free |
| [lcel_chain.py](lcel_chain.py) | Prompt template + LCEL chain |
| [agent_with_tools.py](agent_with_tools.py) | Tool-calling agent |
| [agent_self_register.py](agent_self_register.py) | Agent that provisions its own key |

## Quick Start

```python
from langchain_openai import ChatOpenAI

llm = ChatOpenAI(
    model="auto:free",
    openai_api_key="sk-bl-YOUR_KEY",
    openai_api_base="https://bazaarlink.ai/api/v1",
)
response = llm.invoke("Explain LangChain in one sentence.")
print(response.content)
```

Get a free key at [bazaarlink.ai/free](https://bazaarlink.ai/free).
