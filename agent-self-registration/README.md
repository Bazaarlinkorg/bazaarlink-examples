# Agent Self-Registration

BazaarLink lets AI agents provision their own API keys in a single POST request — no human sign-up, no browser, no credit card.

**Full guide:** [bazaarlink.ai/blog/ai-agent-self-register-api-key-langchain-crewai](https://bazaarlink.ai/blog/ai-agent-self-register-api-key-langchain-crewai)

## Why This Matters

In multi-agent systems or auto-scaling deployments, manually creating API keys for each agent instance is a bottleneck. Self-registration removes the human from the loop entirely.

Each registered agent gets:
- Its own `api_key` — ready to use immediately
- Access to `auto:free` — zero-cost inference, no credits required
- A `claim_token` so a human can later upgrade the account

## Examples

| File | What it shows |
|------|--------------|
| [register.py](register.py) | Minimal registration example |
| [multi_agent.py](multi_agent.py) | Spawning multiple agents, each with its own key |

## The API

```bash
curl -X POST https://bazaarlink.ai/api/v1/agents/register \
  -H "Content-Type: application/json" \
  -d '{"name": "my-agent-v1"}'
```

Response:
```json
{
  "api_key": "sk-bl-xxxxxxxxxxxxxxxx",
  "credits": 0,
  "free_model": "auto:free",
  "claim_token": "...",
  "claim_expires": "2026-05-08T...",
  "upgrade_url": "https://bazaarlink.ai/claim?token=...",
  "referral_code": "...",
  "base_url": "https://bazaarlink.ai/api/v1"
}
```

The key works immediately. Use `auto:free` as the model for zero-cost inference — no credits needed.
