from __future__ import annotations

import argparse
import json
from pathlib import Path

from .agent import SQLInsightWorkflow


def main() -> None:
    parser = argparse.ArgumentParser(description="Run the SQL insight agent.")
    parser.add_argument("--question", required=True, help="Natural-language analytics question")
    parser.add_argument("--out", default="report.md", help="Markdown report output path")
    parser.add_argument("--json", action="store_true", help="Print full JSON result")
    args = parser.parse_args()
    workflow = SQLInsightWorkflow()
    result = workflow.run(args.question)
    Path(args.out).write_text(result.report, encoding="utf-8")
    if args.json:
        print(json.dumps(result.to_dict(), ensure_ascii=False, indent=2))
    else:
        print(f"Report written to {args.out}")


if __name__ == "__main__":
    main()
