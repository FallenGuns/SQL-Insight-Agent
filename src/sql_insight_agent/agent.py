from __future__ import annotations

from dataclasses import dataclass, asdict
from pathlib import Path

from .database import connect, describe_schema, initialize_database
from .executor import execute_query
from .planner import PlannerAgent
from .reporter import ReporterAgent
from .validator import SQLSafetyValidator


@dataclass(slots=True)
class InsightResult:
    question: str
    plan: dict
    validation: dict
    rows: list[dict]
    report: str

    def to_dict(self) -> dict:
        return asdict(self)


class SQLInsightWorkflow:
    def __init__(self, db_path: str | Path | None = None, data_dir: str | Path | None = None):
        self.conn = connect(db_path)
        initialize_database(self.conn, data_dir)
        self.planner = PlannerAgent()
        self.validator = SQLSafetyValidator()
        self.reporter = ReporterAgent()

    def run(self, question: str) -> InsightResult:
        schema = describe_schema(self.conn)
        plan = self.planner.run(question)
        validation = self.validator.run(plan.sql)
        if not validation.passed:
            return InsightResult(question, plan.to_dict(), validation.to_dict(), [], "Validation failed: " + "; ".join(validation.errors))
        rows = execute_query(self.conn, plan.sql)
        report = self.reporter.run(plan, rows, schema)
        return InsightResult(question, plan.to_dict(), validation.to_dict(), rows, report)
