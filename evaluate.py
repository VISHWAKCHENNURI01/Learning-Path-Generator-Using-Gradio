"""Run evaluation cases and save a CSV report."""
import csv
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))

from learning_path_generator.service import LearningPathService
from learning_path_generator.evaluation import evaluate_roadmap

def main():
    cases_path = ROOT / "data" / "golden_skills.json"
    cases = json.loads(cases_path.read_text(encoding="utf-8"))
    service = LearningPathService()
    rows = []
    for case in cases:
        skill = case["skill"]
        try:
            result = service.generate(skill)["result"]
            evaluation = evaluate_roadmap(result)
            rows.append({
                "skill": skill,
                "status": "PASS" if all(evaluation["checks"].values()) else "REVIEW",
                "score_percent": evaluation["score_percent"],
                "checks": json.dumps(evaluation["checks"]),
                "output": json.dumps(result, ensure_ascii=False),
            })
        except Exception as exc:
            rows.append({
                "skill": skill, "status": "FAIL", "score_percent": 0,
                "checks": str(exc), "output": "",
            })
    output_path = ROOT / "data" / "evaluation_report.csv"
    with output_path.open("w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=rows[0].keys())
        writer.writeheader()
        writer.writerows(rows)
    print(f"Evaluation report saved: {output_path}")
    service.flush_observability()

if __name__ == "__main__":
    main()
