# Architecture

## Request flow

```text
User
  |
Gradio UI / CLI
  |
Input Guardrails
  |
Redis Cache Lookup ---- cache hit ----> Validated JSON response
  |
cache miss
  |
LangChain Prompt -> Gemini LLM -> Pydantic Parser
  |
Output Guardrails
  |
Redis Cache Write
  |
Validated JSON response
```

Langfuse observes the generation span and LangChain callback activity when credentials are configured.

## Main modules

- `config.py`: environment-based settings.
- `schemas.py`: exact response schema.
- `guardrails.py`: input and output validation.
- `cache.py`: optional Redis cache.
- `observability.py`: optional Langfuse setup.
- `service.py`: orchestration and LLM chain.
- `ui.py`: Gradio interface.
- `evaluation.py`: structural evaluation.
