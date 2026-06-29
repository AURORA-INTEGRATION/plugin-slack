"""Slack connector — List channels."""
from __future__ import annotations

from aurora_engine.connector_helper import get_connector_config

from connectors.slack.client import call


def run(input: dict, context: dict) -> dict:
    config = get_connector_config("slack", input["slack_alias"])
    params = {"limit": input.get("limit", 100), "types": input.get("types", "public_channel")}
    return call(config, "conversations.list", params, http_method="GET")
