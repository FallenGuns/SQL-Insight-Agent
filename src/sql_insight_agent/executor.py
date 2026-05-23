from __future__ import annotations

import sqlite3


def execute_query(conn: sqlite3.Connection, sql: str) -> list[dict]:
    cursor = conn.execute(sql)
    rows = cursor.fetchall()
    return [dict(row) for row in rows]
