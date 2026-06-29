"""Shared client for the `snowflake` connector (snowflake-connector-python)."""
from __future__ import annotations

from typing import Any

import snowflake.connector


def _connect(config: dict[str, Any]):
    return snowflake.connector.connect(
        account=config.get("account"),
        user=config.get("user"),
        password=config.get("password"),
        warehouse=config.get("warehouse"),
        database=config.get("database"),
        schema=config.get("schema"),
        role=config.get("role"),
    )


def execute(config: dict[str, Any], sql: str, params: Any = None) -> dict[str, Any]:
    conn = _connect(config)
    try:
        cur = conn.cursor(snowflake.connector.DictCursor)
        cur.execute(sql, params or None)
        try:
            rows = cur.fetchall()
        except Exception:  # noqa: BLE001 — non-SELECT statements have no result set
            rows = []
        return {"rows": rows, "rowcount": cur.rowcount}
    finally:
        conn.close()


def test_connection(config: dict[str, Any]) -> dict[str, Any]:
    try:
        execute(config, "SELECT 1")
        return {"ok": True}
    except Exception as exc:  # noqa: BLE001
        return {"ok": False, "error": str(exc)}
