"""Slack connector — Post message."""
from __future__ import annotations

from aurora_engine.connector_helper import get_connector_config

from connectors.slack.client import call


def run(input: dict, context: dict) -> dict:
    config = get_connector_config("slack", input["slack_alias"])
    payload = {"channel": input["channel"], "text": input.get("text", "")}
    if input.get("blocks") is not None:
        payload["blocks"] = input["blocks"]
    return call(config, "chat.postMessage", payload)
