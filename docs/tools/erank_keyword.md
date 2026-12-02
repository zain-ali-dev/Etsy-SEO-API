# `erank_keyword` — eRank keyword stats

Search volume, competition, and trend for a keyword from eRank (Etsy, Amazon, or eBay).

[Open the tool on eStats](https://estats.info/erank) · [Guide](https://estats.info/guides/etsy-keyword-research)

![eRank keyword stats in the eStats web app](../../screenshots/tools/erank.png)

| | |
|---|---|
| REST endpoint | `POST https://estats.info/api/v1/agent/tools/erank_keyword` |
| MCP tool name | `erank_keyword` (server `https://estats.info/mcp`) |
| Auth | `Authorization: Bearer YOUR_API_KEY` |

## Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `keyword` | string | yes | The search phrase, e.g. 'personalized necklace'. |
| `country` | string | no | One of: `USA`, `GBR`, `CAN`, `AUS`, `DEU`, `FRA`. |
| `marketplace` | string | no | One of: `etsy`, `amazon`, `ebay`. |

## Response

Search volume, competition and trend for the keyword from eRank (Etsy, Amazon or eBay).

Every REST response is wrapped like this:

```json
{
  "ok": true,
  "tool": "erank_keyword",
  "result": {
    "…": "see above"
  }
}
```

## Examples

### cURL

```bash
curl -X POST "https://estats.info/api/v1/agent/tools/erank_keyword" \
  -H "Authorization: Bearer $ESTATS_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"keyword": "boho earrings", "country": "USA", "marketplace": "etsy"}'
```

### Python

```python
import os
import requests

resp = requests.post(
    "https://estats.info/api/v1/agent/tools/erank_keyword",
    headers={"Authorization": f"Bearer {os.environ['ESTATS_API_KEY']}"},
    json={"keyword": "boho earrings", "country": "USA", "marketplace": "etsy"},
    timeout=120,
)
resp.raise_for_status()
print(resp.json()["result"])
```

### JavaScript (Node 18+ / browser server code)

```js
const res = await fetch("https://estats.info/api/v1/agent/tools/erank_keyword", {
  method: "POST",
  headers: {
    Authorization: `Bearer ${process.env.ESTATS_API_KEY}`,
    "Content-Type": "application/json",
  },
  body: JSON.stringify({
    "keyword": "boho earrings",
    "country": "USA",
    "marketplace": "etsy"
  }),
});
const data = await res.json();
if (!data.ok) throw new Error(data.message);
console.log(data.result);
```

### PHP

```php
<?php
$ch = curl_init('https://estats.info/api/v1/agent/tools/erank_keyword');
curl_setopt_array($ch, [
    CURLOPT_POST => true,
    CURLOPT_RETURNTRANSFER => true,
    CURLOPT_TIMEOUT => 120,
    CURLOPT_HTTPHEADER => [
        'Authorization: Bearer ' . getenv('ESTATS_API_KEY'),
        'Content-Type: application/json',
    ],
    CURLOPT_POSTFIELDS => json_encode([
        'keyword' => 'boho earrings',
        'country' => 'USA',
        'marketplace' => 'etsy'
    ]),
]);
$data = json_decode(curl_exec($ch), true);
print_r($data['result'] ?? $data);
```

More languages (Go, Ruby) and ready-to-run clients are in [`examples/`](../../examples).

### MCP (Claude, ChatGPT, Cursor, VS Code, Gemini CLI, Windsurf)

Once eStats is connected ([setup](../mcp.md)), just ask:

> Check the eRank search volume for "boho earrings" on Etsy USA.

The assistant calls the tool with arguments like these (JSON-RPC `tools/call`):

```json
{
  "jsonrpc": "2.0",
  "id": 1,
  "method": "tools/call",
  "params": {
    "name": "erank_keyword",
    "arguments": {
      "keyword": "boho earrings",
      "country": "USA",
      "marketplace": "etsy"
    }
  }
}
```

MCP returns the same result as REST, as JSON text in `result.content[0].text`.

---
[← All tools](README.md) · [eStats](https://estats.info) · [Guides](https://estats.info/guides)
