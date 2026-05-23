from __future__ import annotations

from dataclasses import dataclass, asdict


@dataclass(slots=True)
class SQLPlan:
    question: str
    intent: str
    sql: str
    rationale: str

    def to_dict(self) -> dict:
        return asdict(self)


class PlannerAgent:
    def run(self, question: str) -> SQLPlan:
        q = question.lower()
        if "monthly" in q or "month" in q or "revenue by month" in q:
            return SQLPlan(
                question=question,
                intent="monthly_revenue",
                rationale="Aggregate paid order revenue by YYYY-MM month.",
                sql="""
SELECT substr(o.order_date, 1, 7) AS month,
       ROUND(SUM(o.quantity * p.price), 2) AS revenue,
       COUNT(*) AS orders
FROM orders o
JOIN products p ON p.product_id = o.product_id
WHERE o.status = 'paid'
GROUP BY month
ORDER BY month;
""".strip(),
            )
        if "product" in q and ("highest" in q or "top" in q or "revenue" in q):
            return SQLPlan(
                question=question,
                intent="top_products",
                rationale="Rank products by paid revenue.",
                sql="""
SELECT p.name AS product,
       p.category,
       ROUND(SUM(o.quantity * p.price), 2) AS revenue,
       SUM(o.quantity) AS units
FROM orders o
JOIN products p ON p.product_id = o.product_id
WHERE o.status = 'paid'
GROUP BY p.product_id, p.name, p.category
ORDER BY revenue DESC
LIMIT 10;
""".strip(),
            )
        if "refund" in q or "refunded" in q:
            return SQLPlan(
                question=question,
                intent="refund_rate_by_category",
                rationale="Compute refunded order share by category.",
                sql="""
SELECT p.category,
       COUNT(*) AS total_orders,
       SUM(CASE WHEN o.status = 'refunded' THEN 1 ELSE 0 END) AS refunded_orders,
       ROUND(100.0 * SUM(CASE WHEN o.status = 'refunded' THEN 1 ELSE 0 END) / COUNT(*), 2) AS refund_rate_pct
FROM orders o
JOIN products p ON p.product_id = o.product_id
GROUP BY p.category
ORDER BY refund_rate_pct DESC;
""".strip(),
            )
        if "customer" in q or "customers" in q:
            return SQLPlan(
                question=question,
                intent="top_customers",
                rationale="Rank customers by paid revenue contribution.",
                sql="""
SELECT c.name AS customer,
       c.segment,
       c.country,
       ROUND(SUM(o.quantity * p.price), 2) AS revenue,
       COUNT(*) AS paid_orders
FROM orders o
JOIN customers c ON c.customer_id = o.customer_id
JOIN products p ON p.product_id = o.product_id
WHERE o.status = 'paid'
GROUP BY c.customer_id, c.name, c.segment, c.country
ORDER BY revenue DESC
LIMIT 10;
""".strip(),
            )
        if "daily" in q or "volume" in q or "order count" in q:
            return SQLPlan(
                question=question,
                intent="daily_order_volume",
                rationale="Count daily order volume by order date.",
                sql="""
SELECT o.order_date AS day,
       COUNT(*) AS orders,
       SUM(CASE WHEN o.status = 'paid' THEN 1 ELSE 0 END) AS paid_orders,
       SUM(CASE WHEN o.status = 'refunded' THEN 1 ELSE 0 END) AS refunded_orders
FROM orders o
GROUP BY day
ORDER BY day;
""".strip(),
            )
        return SQLPlan(
            question=question,
            intent="fallback_revenue_summary",
            rationale="Default to a compact paid revenue summary because the question did not match a supported template.",
            sql="""
SELECT ROUND(SUM(o.quantity * p.price), 2) AS paid_revenue,
       COUNT(*) AS paid_orders,
       SUM(o.quantity) AS paid_units
FROM orders o
JOIN products p ON p.product_id = o.product_id
WHERE o.status = 'paid';
""".strip(),
        )
