from __future__ import annotations

from typing import Any

from .planner import SQLPlan


def markdown_table(rows: list[dict[str, Any]]) -> str:
    if not rows:
        return "No rows returned."
    columns = list(rows[0].keys())
    header = "| " + " | ".join(columns) + " |"
    sep = "| " + " | ".join(["---"] * len(columns)) + " |"
    body = []
    for row in rows:
        body.append("| " + " | ".join(str(row.get(column, "")) for column in columns) + " |")
    return "\n".join([header, sep] + body)


def ascii_bar_chart(rows: list[dict[str, Any]]) -> str:
    if not rows:
        return ""
    columns = list(rows[0].keys())
    label_col = columns[0]
    numeric_cols = [column for column in columns[1:] if isinstance(rows[0].get(column), (int, float))]
    if not numeric_cols:
        return ""
    value_col = numeric_cols[0]
    max_value = max(float(row.get(value_col) or 0) for row in rows) or 1.0
    lines = []
    for row in rows[:12]:
        value = float(row.get(value_col) or 0)
        width = int((value / max_value) * 32)
        lines.append(f"{str(row[label_col])[:24]:24} | {'█' * width} {value:g}")
    return "\n".join(lines)


class ReporterAgent:
    def run(self, plan: SQLPlan, rows: list[dict[str, Any]], schema: dict[str, list[str]]) -> str:
        chart = ascii_bar_chart(rows)
        parts = [
            "# SQL Insight Report",
            "",
            f"**Question:** {plan.question}",
            f"**Intent:** `{plan.intent}`",
            f"**Rationale:** {plan.rationale}",
            "",
            "## SQL",
            "```sql",
            plan.sql,
            "```",
            "",
            "## Result",
            markdown_table(rows),
            "",
            "## Quick Chart",
            "```text",
            chart or "No numeric chart available.",
            "```",
            "",
            "## Key Takeaway",
            self._takeaway(plan.intent, rows),
            "",
            "## Schema Used",
            "```json",
            str(schema).replace("'", '"'),
            "```",
        ]
        return "\n".join(parts)

    @staticmethod
    def _takeaway(intent: str, rows: list[dict[str, Any]]) -> str:
        if not rows:
            return "No data matched the query."
        if intent in {"top_products", "top_customers"}:
            first = rows[0]
            label = next(iter(first.values()))
            return f"The leading item is **{label}** based on the requested ranking."
        if intent == "monthly_revenue":
            best = max(rows, key=lambda row: row.get("revenue", 0))
            return f"The strongest revenue month is **{best.get('month')}** with revenue **{best.get('revenue')}**."
        if intent == "refund_rate_by_category":
            worst = rows[0]
            return f"The highest refund rate category is **{worst.get('category')}** at **{worst.get('refund_rate_pct')}%**."
        return "The report contains the requested aggregate metrics."
