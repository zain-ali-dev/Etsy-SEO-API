# `trending_keywords` — Trending Etsy keywords

Keywords trending on Etsy now, with monthly searches, growth, competition, and a 0-100 opportunity score.

[Open the tool on eStats](https://estats.info/trending-now) · [Feature page](https://estats.info/features/etsy-trends) · [Guide](https://estats.info/guides/trending-now)

![Trending Etsy keywords in the eStats web app](../../screenshots/tools/trending-now.png)

| | |
|---|---|
| REST endpoint | `POST https://estats.info/api/v1/agent/tools/trending_keywords` |
| MCP tool name | `trending_keywords` (server `https://estats.info/mcp`) |
| Auth | `Authorization: Bearer YOUR_API_KEY` |

## Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `contains` | string | no | Only keywords containing this text. |
| `limit` | integer | no | Range 1–100. |

## Response

Keywords trending on Etsy right now with monthly searches, growth, competition and a 0-100 opportunity score.

Every REST response is wrapped like this:

```json
{
  "ok": true,
  "tool": "trending_keywords",
  "result": {
    "…": "see above"
  }
}
```

## Examples

### cURL

```bash
curl -X POST "https://estats.info/api/v1/agent/tools/trending_keywords" \
  -H "Authorization: Bearer $ESTATS_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"contains": "christmas", "limit": 20}'
```

### Python

```python
import os
import requests

resp = requests.post(
    "https://estats.info/api/v1/agent/tools/trending_keywords",
    headers={"Authorization": f"Bearer {os.environ['ESTATS_API_KEY']}"},
    json={"contains": "christmas", "limit": 20},
    timeout=120,
)
resp.raise_for_status()
print(resp.json()["result"])
```

### JavaScript (Node 18+ / browser server code)

```js
const res = await fetch("https://estats.info/api/v1/agent/tools/trending_keywords", {
  method: "POST",
  headers: {
    Authorization: `Bearer ${process.env.ESTATS_API_KEY}`,
    "Content-Type": "application/json",
  },
  body: JSON.stringify({
    "contains": "christmas",
    "limit": 20
  }),
});
const data = await res.json();
if (!data.ok) throw new Error(data.message);
console.log(data.result);
```

### PHP

```php
<?php
$ch = curl_init('https://estats.info/api/v1/agent/tools/trending_keywords');
curl_setopt_array($ch, [
    CURLOPT_POST => true,
    CURLOPT_RETURNTRANSFER => true,
    CURLOPT_TIMEOUT => 120,
    CURLOPT_HTTPHEADER => [
        'Authorization: Bearer ' . getenv('ESTATS_API_KEY'),
        'Content-Type: application/json',
    ],
    CURLOPT_POSTFIELDS => json_encode([
        'contains' => 'christmas',
        'limit' => 20
    ]),
]);
$data = json_decode(curl_exec($ch), true);
print_r($data['result'] ?? $data);
```

More languages (Go, Ruby) and ready-to-run clients are in [`examples/`](../../examples).

### MCP (Claude, ChatGPT, Cursor, VS Code, Gemini CLI, Windsurf)

Once eStats is connected ([setup](../mcp.md)), just ask:

> What Christmas keywords are trending on Etsy right now?

The assistant calls the tool with arguments like these (JSON-RPC `tools/call`):

```json
{
  "jsonrpc": "2.0",
  "id": 1,
  "method": "tools/call",
  "params": {
    "name": "trending_keywords",
    "arguments": {
      "contains": "christmas",
      "limit": 20
    }
  }
}
```

MCP returns the same result as REST, as JSON text in `result.content[0].text`.

---
[← All tools](README.md) · [eStats](https://estats.info) · [Guides](https://estats.info/guides)
