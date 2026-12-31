"""Minimal zero-dependency Python client for FetchGrid (https://api.fetchgrid.cc)."""
from __future__ import annotations

import json
import os
import urllib.request
from typing import Any


class FetchGridClient:
    def __init__(self, api_key: str | None = None, base_url: str = "https://api.fetchgrid.cc", timeout: float = 30.0) -> None:
        self.api_key = (api_key or os.environ.get("FETCHGRID_API_KEY") or "").strip()
        if not self.api_key:
            raise ValueError("Set FETCHGRID_API_KEY or pass api_key=... (request a key at https://api.fetchgrid.cc/get-api-key)")
        self.base_url = base_url.rstrip("/")
        self.timeout = timeout

    def post(self, route: str, payload: dict[str, Any]) -> dict[str, Any]:
        req = urllib.request.Request(
            f"{self.base_url}{route}",
            data=json.dumps(payload).encode("utf-8"),
            headers={
                "Authorization": f"Bearer {self.api_key}",
                "Content-Type": "application/json",
                "Accept": "application/json",
            },
            method="POST",
        )
        with urllib.request.urlopen(req, timeout=self.timeout) as resp:
            return json.loads(resp.read().decode("utf-8"))

    def usage(self) -> dict[str, Any]:
        req = urllib.request.Request(
            f"{self.base_url}/v1/usage",
            headers={"Authorization": f"Bearer {self.api_key}", "Accept": "application/json"},
            method="GET",
        )
        with urllib.request.urlopen(req, timeout=self.timeout) as resp:
            return json.loads(resp.read().decode("utf-8"))
