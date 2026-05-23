# SQL Insight Agent

In operations teams, BI requests are often repetitive: “Which products are dropping revenue this month?” repeated dozens of times by different managers. This project was built for that practical pain point—turning natural-language questions into safe SQL workflows and clear insight reports without exposing production systems directly.

This is an offline NL2SQL analytics agent. It turns business questions into SQL plans, validates read-only safety, executes against SQLite seed data, and generates Markdown insight reports.

## Features

- Schema agent: reads SQLite table and column metadata.
- Planner agent: maps common analytics questions into SQL plans.
- Safety validator: blocks mutation statements and unknown tables.
- Executor agent: runs SQL and returns structured rows.
- Reporter agent: generates Markdown reports with tables, key takeaways, and ASCII charts.
- Offline seed data: products, customers, and orders.

## Quick Start

```bash
python -m venv .venv
source .venv/bin/activate  # Windows: .venv\Scripts\activate
pip install -e .

sql-insight-agent --question "What is monthly revenue by month?" --out report.md
sql-insight-agent --question "Which products have the highest revenue?" --out top_products.md
```

Run tests:

```bash
python -m unittest discover -s tests
```

## Supported Questions

- `What is monthly revenue by month?`
- `Which products have the highest revenue?`
- `What is the refund rate by product category?`
- `Who are the top customers by revenue?`
- `What is daily order volume?`

### Business scenario

An operations team might ask the same analytics question repeatedly during weekly ops reviews. This workflow standardizes that process:

1. User asks in plain language.
2. Workflow creates a constrained SQL plan.
3. Read-only validator blocks risky SQL operations.
4. Query executes on safe data source.
5. Result is formatted as a report with highlights and simple chart-like output.

## VS Code: local setup and use (step-by-step)

### 1) Open project
In VS Code:
- **File -> Open Folder...**
- select `/Users/loong/Desktop/ai-agent-projects-selected-3-v2/sql-insight-agent`

### 2) Create and activate environment

```bash
python -m venv .venv
source .venv/bin/activate  # Windows: .venv\Scripts\activate
pip install -e .
```

### 3) Run first question

```bash
sql-insight-agent --question "What is monthly revenue by month?" --out report.md
```
This creates `report.md` in the current working directory.

### 4) Try other stock flows

```bash
sql-insight-agent --question "Which products have the highest revenue?" --out top_products.md
sql-insight-agent --question "What is refund rate by product category?" --out refunds.md
sql-insight-agent --question "Who are the top customers by revenue?" --out top_customers.md
```

### 5) Run project tests

```bash
python -m unittest discover -s tests
```

### 6) Customize for your data source

1. Replace sample SQLite seed with your own local DB configuration.
2. Keep the same safe-path constraints, then add/adjust intent patterns in planner logic.
3. Expand the test set to include your team’s high-risk query patterns.
