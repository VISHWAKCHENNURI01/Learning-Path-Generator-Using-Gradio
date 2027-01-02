"""Command-line entry point."""
import argparse
import json
from .service import LearningPathService

def main():
    parser = argparse.ArgumentParser(description="Generate a learning roadmap.")
    parser.add_argument("skill", help="Target skill or domain")
    args = parser.parse_args()
    service = LearningPathService()
    result = service.generate(args.skill)
    print(json.dumps(result["result"], indent=2, ensure_ascii=False))
    print(f"\nCache: {result['cache_status']} | {result['execution_seconds']} sec")
    service.flush_observability()

if __name__ == "__main__":
    main()
