# Errors, limits & plans

## Error format

Every failed REST call returns `ok: false`, a stable `error` code, and a readable `message`:

```json
{ "ok": false, "error": "rate_limited", "message": "Too many requests for this API key. Try again in 12s.", "retry_after": 12 }
```

Branch on `error` (or the HTTP status). Show or log `message`.

## Error codes

| HTTP | `error` | What happened | What to do |
|---|---|---|---|
| 400 | `tool_failed` | The tool couldn't run: a missing or wrong parameter, an image that can't be fetched, nothing found, or that tool's quota is used up. | Read `message`. Fix the input, or wait or upgrade for quota. |
| 401 | `api_key_required` | No API key was sent. | Add `Authorization: Bearer est_…`. |
| 401 | `invalid_api_key` | The key is wrong or revoked. | Create a new key on [API Keys](https://estats.info/api-keys). |
| 403 | `plan_upgrade_required` | API access (or this tool) isn't in your plan. | See [pricing](https://estats.info/pricing). |
| 403 | `api_key_not_allowed` | API keys can't use this endpoint. | Use the website for account and billing actions. |
| 403 | `tool_disabled` | The site administrator turned this tool off for API keys. | Use another tool, or contact support. |
| 403 | `account_suspended` | The account is suspended. | Contact [support](https://estats.info/contact). |
| 404 | `unknown_tool` | No tool with that name. | Check the name in the [tool list](tools/README.md). |
| 405 | `method_not_allowed` | Wrong HTTP method. | Run tools with `POST`, list them with `GET`. |
| 429 | `rate_limited` | More than 60 requests in a minute on this key. | Wait `Retry-After` seconds (also in `retry_after`). |
| 429 | `limit_reached` | Your plan's API request quota is used up. | Wait for the quota to reset, or upgrade. |
| 500 | `tool_failed` | Unexpected error. | Retry after a few seconds. Contact support if it keeps happening. |
| 503 | `security_unavailable` | A temporary problem checking the key. | Retry with backoff. |

Over **MCP** these come back as a tool result with `isError: true` and the same message, so the assistant can explain
the problem. Protocol problems use JSON-RPC errors (`-32601` unknown method, `-32602` bad params or unknown tool,
`-32003` MCP turned off by the administrator).

## Rate limit

**60 requests per minute per API key** (a sliding one-minute window). Each MCP tool call counts as one request.

On `429 rate_limited`, wait the number of seconds in the `Retry-After` header. A simple retry helper:

```python
import time, requests

def post_with_retry(url, headers, body, tries=4):
    for attempt in range(tries):
        resp = requests.post(url, headers=headers, json=body, timeout=120)
        if resp.status_code != 429 or resp.json().get("error") != "rate_limited":
            return resp
        time.sleep(int(resp.headers.get("Retry-After", 2 ** attempt)))
    return resp
```

Need more throughput? Spread work over several keys for different integrations, or contact support.

## Plan quotas

API and MCP calls use the **same quotas as the web app**: a keyword search through the API counts like a keyword search on the website.
Image tools use image credits, and SynthID removal uses SynthID removal credits.

- Check what's left with the [`get_usage`](tools/get_usage.md) tool.
- Watch requests, errors and response times per key on [API & MCP Analytics](https://estats.info/api-analytics).
- Compare plans on [estats.info/pricing](https://estats.info/pricing).

## Good practice

- Set an HTTP timeout of at least 120 seconds. Live research can take up to 30 seconds.
- Retry `429` and `5xx` with backoff. Don't retry `400`, `401` or `403` unchanged.
- Cache research results you reuse: keyword data doesn't change minute to minute.
- Use one key per integration and revoke keys you no longer use.
