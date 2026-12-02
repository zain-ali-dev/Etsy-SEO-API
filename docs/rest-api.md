# REST API

Base URL: **`https://estats.info/api/v1`**. All requests and responses are JSON over HTTPS.

## Run a tool

```
POST https://estats.info/api/v1/agent/tools/{tool}
Authorization: Bearer est_…
Content-Type: application/json

{ ...the tool's parameters... }
```

Every tool in the [tool reference](tools/README.md) uses this one endpoint. Only the tool name and the body change.

**Success** (HTTP 200):

```json
{
  "ok": true,
  "tool": "keyword_research",
  "result": { }
}
```

`result` is the tool's output. Its fields are described on each tool's page.

**Failure** (HTTP 4xx/5xx):

```json
{
  "ok": false,
  "error": "tool_failed",
  "message": "Pass the IMG-BATCH-… batch_id returned by generate_image."
}
```

`error` is a stable code you can branch on, and `message` is written for people. Show it to your user or log it.
See [Errors, limits & plans](errors-and-limits.md).

### Example: Python

```python
import os
import requests

API = "https://estats.info/api/v1/agent/tools"
HEADERS = {"Authorization": f"Bearer {os.environ['ESTATS_API_KEY']}"}

def run(tool: str, **params):
    resp = requests.post(f"{API}/{tool}", headers=HEADERS, json=params, timeout=120)
    data = resp.json()
    if not data.get("ok"):
        raise RuntimeError(f"{tool}: {data.get('error')}: {data.get('message')}")
    return data["result"]

print(run("keyword_research", keyword="personalized necklace"))
print(run("generate_tags", product="handmade ceramic coffee mug"))
```

Complete clients: [Python](../examples/python) · [JavaScript](../examples/javascript) · [PHP](../examples/php) · [Go](../examples/go) · [Ruby](../examples/ruby) · [cURL](../examples/curl).

## List the tools

```
GET https://estats.info/api/v1/agent/tools
Authorization: Bearer est_…
```

Returns every tool your key can use, as **OpenAI-style function definitions** (`name`, `description`, `parameters` as JSON Schema).
Pass them straight to any model that supports function calling. See [`examples/agents`](../examples/agents).

```json
{
  "ok": true,
  "openapi_url": "https://estats.info/openapi.json",
  "tools": [
    {
      "type": "function",
      "function": {
        "name": "keyword_research",
        "description": "Search volume, competition, trend, and related keywords for an Etsy search phrase.",
        "parameters": { "type": "object", "properties": { "keyword": { "type": "string" } }, "required": ["keyword"] }
      }
    }
  ]
}
```

## OpenAPI 3.1 spec

**[`https://estats.info/openapi.json`](https://estats.info/openapi.json)** describes every tool endpoint. It is public (no key
needed) and is the source for the parameter tables in this repository. Use it to:

- add eStats as **actions in a custom ChatGPT GPT** ([how](mcp.md#custom-gpt-actions)),
- generate a typed client (`openapi-generator`, `openapi-typescript`, …),
- import the API into Postman, Insomnia or Bruno.

## Timeouts and long-running tools

Most tools answer in a few seconds. Live research can take up to about 30 seconds, so set your HTTP client timeout to at least **120 seconds**.

Image generation, SynthID removal and automation runs wait about 40 seconds. If the work isn't done by then, they return
`"status": "processing"` and a `next_step` naming the tool to call to check on it. See [Long-running tools](long-running-tools.md).

## Rate limits and quotas

- **60 requests per minute per key.** Over that you get HTTP `429` with a `Retry-After` header.
- Each call uses your **plan's tool quota**, just like the web app. Check what's left with the [`get_usage`](tools/get_usage.md) tool
  or on [API & MCP Analytics](https://estats.info/api-analytics).

## Files and images

- Send images as a public `https://` link (`image`) or as base64 (`image_base64`, raw base64 or a `data:image/png;base64,…` URL, up to 10 MB).
- Image results are **signed download links valid for 24 hours** (`download_url`, `expires_at`). Download them if you need to keep them.

## Using no-code tools (Zapier, Make, n8n)

Add an **HTTP request** step:

| Field | Value |
|---|---|
| Method | `POST` |
| URL | `https://estats.info/api/v1/agent/tools/generate_seo_meta` (any tool) |
| Headers | `Authorization: Bearer est_…` and `Content-Type: application/json` |
| Body (JSON) | `{"product": "{{product title from the previous step}}"}` |

Map fields from `result` into the next steps. eStats also has its own [Automations](https://estats.info/automations)
builder. Start a saved workflow from anywhere with [`run_automation`](tools/run_automation.md).
