"""A small eStats API client (Python 3.8+, needs `requests`).

    export ESTATS_API_KEY="est_..."
    python estats_client.py

Docs: https://estats.info/developers
"""
import base64
import os
import time
from typing import Any, Dict

import requests

API_BASE = "https://estats.info/api/v1/agent/tools"


class EstatsError(Exception):
    def __init__(self, code: str, message: str, status: int):
        super().__init__(f"{code}: {message}")
        self.code, self.message, self.status = code, message, status


class Estats:
    def __init__(self, api_key: str = None, base: str = API_BASE, timeout: int = 120):
        self.api_key = api_key or os.environ.get("ESTATS_API_KEY", "")
        if not self.api_key.startswith("est_"):
            raise ValueError("Set ESTATS_API_KEY to your eStats API key (est_...).")
        self.base = base.rstrip("/")
        self.timeout = timeout
        self.session = requests.Session()
        self.session.headers["Authorization"] = f"Bearer {self.api_key}"

    def tools(self):
        """Every tool your key can use, as OpenAI-style function definitions."""
        resp = self.session.get(self.base, timeout=self.timeout)
        return self._unwrap(resp)["tools"]

    def run(self, tool: str, **params: Any) -> Any:
        """Run one tool and return its result. Retries when the per-minute rate limit is hit."""
        for attempt in range(4):
            resp = self.session.post(f"{self.base}/{tool}", json=params, timeout=self.timeout)
            if resp.status_code == 429 and attempt < 3:
                data = resp.json()
                if data.get("error") == "rate_limited":
                    time.sleep(int(resp.headers.get("Retry-After", 5)))
                    continue
            return self._unwrap(resp)["result"]

    def run_until_done(self, tool: str, check_tool: str, id_field: str, poll_seconds: int = 20, **params: Any) -> Any:
        """Run a long-running tool, then poll its check tool while the status is 'processing'."""
        result = self.run(tool, **params)
        while isinstance(result, dict) and result.get("status") == "processing":
            time.sleep(poll_seconds)
            result = self.run(check_tool, **{id_field: result[id_field]})
        return result

    @staticmethod
    def image_base64(path: str) -> str:
        """A local image file as a data: URL, for the image_base64 parameter."""
        ext = os.path.splitext(path)[1].lower().lstrip(".") or "png"
        mime = "image/jpeg" if ext in ("jpg", "jpeg") else f"image/{ext}"
        with open(path, "rb") as fh:
            return f"data:{mime};base64," + base64.b64encode(fh.read()).decode("ascii")

    @staticmethod
    def _unwrap(resp: requests.Response) -> Dict[str, Any]:
        try:
            data = resp.json()
        except ValueError:
            raise EstatsError("bad_response", f"HTTP {resp.status_code}: not JSON", resp.status_code)
        if not data.get("ok"):
            raise EstatsError(data.get("error", "error"), data.get("message", ""), resp.status_code)
        return data


if __name__ == "__main__":
    estats = Estats()
    print("Tools:", ", ".join(t["function"]["name"] for t in estats.tools()))
    print(estats.run("generate_tags", product="handmade ceramic coffee mug"))
