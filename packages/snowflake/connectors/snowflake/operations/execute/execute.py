"""Snowflake connector — Execute."""
from __future__ import annotations

from aurora_engine.connector_helper import get_connector_config

from connectors.snowflake.client import execute


def run(input: dict, context: dict) -> dict:
    config = get_connector_config("snowflake", input["snowflake_alias"])
    return execute(config, input["sql"], input.get("params"))
