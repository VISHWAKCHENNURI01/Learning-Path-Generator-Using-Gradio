# Testing and Evaluation

## Test cases

| Input | Type | Expected behaviour |
|---|---|---|
| Data Science | Broad | Multi-stage roadmap |
| Pandas | Narrow | Focused Pandas roadmap |
| RAG Evaluation | Advanced | Logical prerequisite-to-advanced progression |
| SQL | Specific | SQL-focused topics |
| Transformer Architecture | Advanced | Relevant foundations and architecture topics |
| Empty input | Invalid | Reject before LLM call |
| URL | Invalid | Reject |
| Prompt injection phrase | Unsafe | Reject |
| Joke/email request | Out of scope | Reject |

## Automated checks

The evaluation script checks Pydantic schema validity, stage/topic count, uniqueness and summary presence. These are structural checks, not a guarantee of subject-matter accuracy.

Run:

```bash
python scripts/evaluate.py
```

Review `data/evaluation_report.csv` and manually score relevance, progression, coverage, scope control, clarity and consistency from 1 to 5.

## Cache test

Generate the same skill twice. With Redis configured, the first call should normally be a miss and the second a hit. Without Redis, caching is disabled.

## Observability

Inspect Langfuse traces for request spans, chain/model observations, latency, errors and token usage when provider metadata is available.
