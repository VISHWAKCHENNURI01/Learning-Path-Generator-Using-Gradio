"""Upload golden skill cases as a Langfuse dataset (optional).

This script creates a dataset and items for evaluation workflows. It does not
upload secrets. Requires LANGFUSE credentials in .env.
"""
import json
import os
from pathlib import Path
from dotenv import load_dotenv

ROOT = Path(__file__).resolve().parents[1]
load_dotenv(ROOT / ".env")

def main():
    from langfuse import Langfuse
    client = Langfuse(
        public_key=os.environ["LANGFUSE_PUBLIC_KEY"],
        secret_key=os.environ["LANGFUSE_SECRET_KEY"],
        host=os.getenv("LANGFUSE_HOST", "https://cloud.langfuse.com"),
    )
    cases = json.loads((ROOT / "data" / "golden_skills.json").read_text(encoding="utf-8"))
    dataset_name = "learning-path-generator-golden-skills"
    client.create_dataset(name=dataset_name)
    for index, case in enumerate(cases, start=1):
        client.create_dataset_item(
            dataset_name=dataset_name,
            input={"skill": case["skill"]},
            expected_output=case.get("expected_guidance", ""),
            metadata={"case_id": index, "category": case["category"]},
        )
    client.flush()
    print(f"Uploaded {len(cases)} dataset items to Langfuse dataset '{dataset_name}'.")

if __name__ == "__main__":
    main()
