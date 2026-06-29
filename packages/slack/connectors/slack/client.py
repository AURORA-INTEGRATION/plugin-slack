"""Shared client for the `slack` connector (Slack Web API)."""
from __future__ import annotations

from typing import Any

import httpx

_BASE = "https://slack.com/api"


def call(config: dict[str, Any], method_path: str, payload: dict | None = None,
         http_method: str = "POST") -> dict[str, Any]:
    url = f"{_BASE}/{method_path.lstrip('/')}"
    headers = {"Authorization": f"Bearer {config.get('bot_token', '')}"}
    with httpx.Client(timeout=30) as client:
        if http_method.upper() == "GET":
            resp = client.get(url, headers=headers, params=payload)
        else:
            resp = client.post(url, headers=headers, json=payload)
    try:
        body = resp.json()
    except ValueError:
        body = {"ok": False, "error": "non_json_response", "text": resp.text}
    return {"status_code": resp.status_code, "ok": bool(body.get("ok")), "body": body}


def test_connection(config: dict[str, Any]) -> dict[str, Any]:
    r = call(config, "auth.test")
    return {"ok": r["ok"], "status_code": r["status_code"]}
