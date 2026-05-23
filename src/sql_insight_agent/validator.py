from __future__ import annotations

import re
from dataclasses import dataclass, asdict


@dataclass(slots=True)
class ValidationResult:
    passed: bool
    errors: list[str]

    def to_dict(self) -> dict:
        return asdict(self)


class SQLSafetyValidator:
    FORBIDDEN = {"insert", "update", "delete", "drop", "alter", "create", "replace", "attach", "detach", "pragma", "vacuum"}
    ALLOWED_TABLES = {"orders", "products", "customers"}

    def run(self, sql: str) -> ValidationResult:
        errors: list[str] = []
        stripped = sql.strip().rstrip(";").strip()
        lowered = stripped.lower()
        if not lowered.startswith("select"):
            errors.append("Only SELECT statements are allowed")
        if ";" in stripped:
            errors.append("Only a single SQL statement is allowed")
        tokens = set(re.findall(r"[a-z_]+", lowered))
        dangerous = sorted(tokens & self.FORBIDDEN)
        if dangerous:
            errors.append(f"Forbidden SQL keywords: {', '.join(dangerous)}")
        referenced_tables = set(re.findall(r"(?:from|join)\s+([a-z_][a-z0-9_]*)", lowered))
        unknown = sorted(referenced_tables - self.ALLOWED_TABLES)
        if unknown:
            errors.append(f"Unknown or disallowed tables: {', '.join(unknown)}")
        return ValidationResult(passed=not errors, errors=errors)
