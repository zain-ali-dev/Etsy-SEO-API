# `keyword_gap` — Keyword gap between shops

Tags competitor shops use on their best sellers that your shop doesn't, ranked by demand.

[Open the tool on eStats](https://estats.info/keyword-gap) · [Feature page](https://estats.info/features/etsy-keyword-gap) · [Guide](https://estats.info/guides/keyword-gap)

![Keyword gap between shops in the eStats web app](../../screenshots/tools/keyword-gap.png)

| | |
|---|---|
| REST endpoint | `POST https://estats.info/api/v1/agent/tools/keyword_gap` |
| MCP tool name | `keyword_gap` (server `https://estats.info/mcp`) |
| Auth | `Authorization: Bearer YOUR_API_KEY` |

## Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `shop` | string | yes | Your shop name or URL. |
| `competitors` | array of string | yes | Competitor shop names or URLs (one or more). |

## Response

Tags your competitors use on their best sellers that your shop doesn't, ranked by demand.

Every REST response is wrapped like this:

```json
{
  "ok": true,
  "tool": "keyword_gap",
  "result": {
    "…": "see above"
  }
}
```

## Examples

### cURL

```bash
curl -X POST "https://estats.info/api/v1/agent/tools/keyword_gap" \
  -H "Authorization: Bearer $ESTATS_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"shop": "YourShopName", "competitors": ["CompetitorShopOne", "CompetitorShopTwo"]}'
```

### Python

```python
import os
import requests

resp = requests.post(
    "https://estats.info/api/v1/agent/tools/keyword_gap",
    headers={"Authorization": f"Bearer {os.environ['ESTATS_API_KEY']}"},
    json={"shop": "YourShopName", "competitors": ["CompetitorShopOne", "CompetitorShopTwo"]},
    timeout=120,
)
resp.raise_for_status()
print(resp.json()["result"])
```

### JavaScript (Node 18+ / browser server code)

```js
const res = await fetch("https://estats.info/api/v1/agent/tools/keyword_gap", {
  method: "POST",
  headers: {
    Authorization: `Bearer ${process.env.ESTATS_API_KEY}`,
    "Content-Type": "application/json",
  },
  body: JSON.stringify({
    "shop": "YourShopName",
    "competitors": [
      "CompetitorShopOne",
      "CompetitorShopTwo"
    ]
  }),
});
const data = await res.json();
if (!data.ok) throw new Error(data.message);
console.log(data.result);
```

### PHP

```php
<?php
$ch = curl_init('https://estats.info/api/v1/agent/tools/keyword_gap');
curl_setopt_array($ch, [
    CURLOPT_POST => true,
    CURLOPT_RETURNTRANSFER => true,
    CURLOPT_TIMEOUT => 120,
    CURLOPT_HTTPHEADER => [
        'Authorization: Bearer ' . getenv('ESTATS_API_KEY'),
        'Content-Type: application/json',
    ],
    CURLOPT_POSTFIELDS => json_encode([
        'shop' => 'YourShopName',
        'competitors' => ['CompetitorShopOne', 'CompetitorShopTwo']
    ]),
]);
$data = json_decode(curl_exec($ch), true);
print_r($data['result'] ?? $data);
```

More languages (Go, Ruby) and ready-to-run clients are in [`examples/`](../../examples).

### MCP (Claude, ChatGPT, Cursor, VS Code, Gemini CLI, Windsurf)

Once eStats is connected ([setup](../mcp.md)), just ask:

> Which tags do CompetitorShopOne and CompetitorShopTwo use that my shop YourShopName is missing?

The assistant calls the tool with arguments like these (JSON-RPC `tools/call`):

```json
{
  "jsonrpc": "2.0",
  "id": 1,
  "method": "tools/call",
  "params": {
    "name": "keyword_gap",
    "arguments": {
      "shop": "YourShopName",
      "competitors": [
        "CompetitorShopOne",
        "CompetitorShopTwo"
      ]
    }
  }
}
```

MCP returns the same result as REST, as JSON text in `result.content[0].text`.

---
[← All tools](README.md) · [eStats](https://estats.info) · [Guides](https://estats.info/guides)
