# `keyword_serp` — Etsy search results for a keyword

The listings that currently rank in Etsy search for a keyword, with price and performance signals.

[Open the tool on eStats](https://estats.info/serp-analyzer) · [Feature page](https://estats.info/features/etsy-serp-analyzer) · [Guide](https://estats.info/guides/serp-analyzer)

![Etsy search results for a keyword in the eStats web app](../../screenshots/tools/serp-analyzer.png)

| | |
|---|---|
| REST endpoint | `POST https://estats.info/api/v1/agent/tools/keyword_serp` |
| MCP tool name | `keyword_serp` (server `https://estats.info/mcp`) |
| Auth | `Authorization: Bearer YOUR_API_KEY` |

## Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `keyword` | string | yes | The search phrase, e.g. 'personalized necklace'. |

## Response

The listings ranking on Etsy's first search pages for the keyword, with price, favorites, views and sales signals.

Every REST response is wrapped like this:

```json
{
  "ok": true,
  "tool": "keyword_serp",
  "result": {
    "…": "see above"
  }
}
```

## Examples

### cURL

```bash
curl -X POST "https://estats.info/api/v1/agent/tools/keyword_serp" \
  -H "Authorization: Bearer $ESTATS_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"keyword": "personalized necklace"}'
```

### Python

```python
import os
import requests

resp = requests.post(
    "https://estats.info/api/v1/agent/tools/keyword_serp",
    headers={"Authorization": f"Bearer {os.environ['ESTATS_API_KEY']}"},
    json={"keyword": "personalized necklace"},
    timeout=120,
)
resp.raise_for_status()
print(resp.json()["result"])
```

### JavaScript (Node 18+ / browser server code)

```js
const res = await fetch("https://estats.info/api/v1/agent/tools/keyword_serp", {
  method: "POST",
  headers: {
    Authorization: `Bearer ${process.env.ESTATS_API_KEY}`,
    "Content-Type": "application/json",
  },
  body: JSON.stringify({
    "keyword": "personalized necklace"
  }),
});
const data = await res.json();
if (!data.ok) throw new Error(data.message);
console.log(data.result);
```

### PHP

```php
<?php
$ch = curl_init('https://estats.info/api/v1/agent/tools/keyword_serp');
curl_setopt_array($ch, [
    CURLOPT_POST => true,
    CURLOPT_RETURNTRANSFER => true,
    CURLOPT_TIMEOUT => 120,
    CURLOPT_HTTPHEADER => [
        'Authorization: Bearer ' . getenv('ESTATS_API_KEY'),
        'Content-Type: application/json',
    ],
    CURLOPT_POSTFIELDS => json_encode([
        'keyword' => 'personalized necklace'
    ]),
]);
$data = json_decode(curl_exec($ch), true);
print_r($data['result'] ?? $data);
```

More languages (Go, Ruby) and ready-to-run clients are in [`examples/`](../../examples).

### MCP (Claude, ChatGPT, Cursor, VS Code, Gemini CLI, Windsurf)

Once eStats is connected ([setup](../mcp.md)), just ask:

> Show me what ranks on Etsy page one for "personalized necklace" and the average price.

The assistant calls the tool with arguments like these (JSON-RPC `tools/call`):

```json
{
  "jsonrpc": "2.0",
  "id": 1,
  "method": "tools/call",
  "params": {
    "name": "keyword_serp",
    "arguments": {
      "keyword": "personalized necklace"
    }
  }
}
```

MCP returns the same result as REST, as JSON text in `result.content[0].text`.

---
[← All tools](README.md) · [eStats](https://estats.info) · [Guides](https://estats.info/guides)
