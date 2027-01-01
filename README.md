# Learning-Path-Generator-Using-Gradio

A Generative AI application that accepts a target skill or domain and creates a structured roadmap containing learning stages, key topics and a learning-goal summary.

## Project structure

```text
Learning_Path_Generator/
├── src/learning_path_generator/  # application package
├── scripts/                      # evaluation, Langfuse upload, conversion
├── data/                         # golden evaluation cases and reports
├── notebooks/                    # notebook implementation
├── docs/                         # architecture, testing, labelling rules
├── app.py                        # Gradio entry point
├── .env.example                  # environment template
├── pyproject.toml                # package configuration
└── requirements.txt              # pip dependencies
```

## Setup

```bash
python -m venv .venv
```

Windows PowerShell:
```powershell
.venv\Scripts\Activate.ps1
```

macOS/Linux:
```bash
source .venv/bin/activate
```

Install:
```bash
pip install -r requirements.txt
```

Configure environment:
```bash
copy .env.example .env
```
On macOS/Linux use `cp .env.example .env`. Edit `.env` and set `GOOGLE_API_KEY`. Set the model to one currently available to your Google AI Studio project.

## Run Gradio

From the project root:

```bash
pip install -e .
python app.py
```

Open the local URL printed by Gradio (normally http://127.0.0.1:7860).

## CLI

```bash
learning-path "Data Science"
```

or:
```bash
python -m learning_path_generator.cli "Pandas"
```

## Evaluation

```bash
python scripts/evaluate.py
```

The report is saved to `data/evaluation_report.csv`. Automated checks are structural; manually review relevance, progression, coverage, focus and clarity.

## Convert JSON to Markdown

```bash
python scripts/convert.py roadmap.json --output roadmap.md
```

## Upload golden cases to Langfuse

Configure Langfuse credentials in `.env`, then:

```bash
python scripts/upload_langfuse.py
```

This creates a Langfuse dataset and uploads golden skill inputs with expected-guidance notes. Review your installed Langfuse SDK version if its dataset API differs.

## Redis

Set `REDIS_URL`, for example `redis://localhost:6379/0`, and ensure the Redis server is running. The application continues without caching if Redis is not available.

## Security notes

- Never commit `.env` or API keys.
- Input guardrails are basic and are not a complete security boundary.
- For public deployment, add authentication, rate limiting and managed secret storage.
- `GRADIO_SHARE=true` creates a temporary public demo link; it is not persistent hosting.
