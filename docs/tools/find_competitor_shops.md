# `find_competitor_shops` — Find competitor shops

Leading Etsy shops for a search phrase, sortable by sales, reviews, or revenue.

[Open the tool on eStats](https://estats.info/competitor-shops) · [Feature page](https://estats.info/features/etsy-competitor-shops) · [Guide](https://estats.info/guides/competitor-shops)

![Find competitor shops in the eStats web app](../../screenshots/tools/competitor-shops.png)

| | |
|---|---|
| REST endpoint | `POST https://estats.info/api/v1/agent/tools/find_competitor_shops` |
| MCP tool name | `find_competitor_shops` (server `https://estats.info/mcp`) |
| Auth | `Authorization: Bearer YOUR_API_KEY` |

## Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `query` | string | yes | A product or niche, e.g. 'leather wallet'. |
| `sort_by` | string | no | Optional sort field, e.g. sales, reviews, revenue. |
| `limit` | integer | no | Range 1–50. |

## Response

The leading Etsy shops for the phrase, sorted by sales, reviews or revenue.

Every REST response is wrapped like this:

```json
{
  "ok": true,
  "tool": "find_competitor_shops",
  "result": {
    "…": "see above"
  }
}
```

## Examples

### cURL

```bash
curl -X POST "https://estats.info/api/v1/agent/tools/find_competitor_shops" \
  -H "Authorization: Bearer $ESTATS_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"query": "leather wallet", "sort_by": "sales", "limit": 10}'
```

### Python

```python
import os
import requests

resp = requests.post(
    "https://estats.info/api/v1/agent/tools/find_competitor_shops",
    headers={"Authorization": f"Bearer {os.environ['ESTATS_API_KEY']}"},
    json={"query": "leather wallet", "sort_by": "sales", "limit": 10},
    timeout=120,
)
resp.raise_for_status()
print(resp.json()["result"])
```

### JavaScript (Node 18+ / browser server code)

```js
const res = await fetch("https://estats.info/api/v1/agent/tools/find_competitor_shops", {
  method: "POST",
  headers: {
    Authorization: `Bearer ${process.env.ESTATS_API_KEY}`,
    "Content-Type": "application/json",
  },
  body: JSON.stringify({
    "query": "leather wallet",
    "sort_by": "sales",
    "limit": 10
  }),
});
const data = await res.json();
if (!data.ok) throw new Error(data.message);
console.log(data.result);
```

### PHP

```php
<?php
$ch = curl_init('https://estats.info/api/v1/agent/tools/find_competitor_shops');
curl_setopt_array($ch, [
    CURLOPT_POST => true,
    CURLOPT_RETURNTRANSFER => true,
    CURLOPT_TIMEOUT => 120,
    CURLOPT_HTTPHEADER => [
        'Authorization: Bearer ' . getenv('ESTATS_API_KEY'),
        'Content-Type: application/json',
    ],
    CURLOPT_POSTFIELDS => json_encode([
        'query' => 'leather wallet',
        'sort_by' => 'sales',
        'limit' => 10
    ]),
]);
$data = json_decode(curl_exec($ch), true);
print_r($data['result'] ?? $data);
```

More languages (Go, Ruby) and ready-to-run clients are in [`examples/`](../../examples).

### MCP (Claude, ChatGPT, Cursor, VS Code, Gemini CLI, Windsurf)

Once eStats is connected ([setup](../mcp.md)), just ask:

> Who are the top 10 Etsy shops for "leather wallet" by sales?

The assistant calls the tool with arguments like these (JSON-RPC `tools/call`):

```json
{
  "jsonrpc": "2.0",
  "id": 1,
  "method": "tools/call",
  "params": {
    "name": "find_competitor_shops",
    "arguments": {
      "query": "leather wallet",
      "sort_by": "sales",
      "limit": 10
    }
  }
}
```

MCP returns the same result as REST, as JSON text in `result.content[0].text`.

---
[← All tools](README.md) · [eStats](https://estats.info) · [Guides](https://estats.info/guides)
