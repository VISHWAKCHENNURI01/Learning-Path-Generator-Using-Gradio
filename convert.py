"""Convert a generated roadmap JSON file to readable Markdown."""
import argparse
import json
from pathlib import Path

def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("input_json", help="Input JSON file")
    parser.add_argument("-o", "--output", default="learning_roadmap.md")
    args = parser.parse_args()

    data = json.loads(Path(args.input_json).read_text(encoding="utf-8"))
    lines = ["# Learning Roadmap", "", "## Learning Stages", ""]
    lines += [f"{i}. {x}" for i, x in enumerate(data["learning_stages"], 1)]
    lines += ["", "## Key Topics", ""]
    lines += [f"- {x}" for x in data["key_topics"]]
    lines += ["", "## Learning Goal Summary", "", data["learning_goal_summary"], ""]
    Path(args.output).write_text("\n".join(lines), encoding="utf-8")
    print(f"Markdown written to {args.output}")

if __name__ == "__main__":
    main()
