# `analyze_shop` — Analyze an Etsy shop

Sales, revenue estimates, reviews, and top listings for an Etsy shop.

[Open the tool on eStats](https://estats.info/shop-analyzer) · [Feature page](https://estats.info/features/etsy-shop-analyzer) · [Guide](https://estats.info/guides/shop-analyzer)

![Analyze an Etsy shop in the eStats web app](../../screenshots/tools/shop-analyzer.png)

| | |
|---|---|
| REST endpoint | `POST https://estats.info/api/v1/agent/tools/analyze_shop` |
| MCP tool name | `analyze_shop` (server `https://estats.info/mcp`) |
| Auth | `Authorization: Bearer YOUR_API_KEY` |

## Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `shop` | string | yes | Shop name or shop URL. |

## Response

Sales and revenue estimates, reviews, and the shop's top listings.

Every REST response is wrapped like this:

```json
{
  "ok": true,
  "tool": "analyze_shop",
  "result": {
    "…": "see above"
  }
}
```

## Examples

### cURL

```bash
curl -X POST "https://estats.info/api/v1/agent/tools/analyze_shop" \
  -H "Authorization: Bearer $ESTATS_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"shop": "ExampleShopName"}'
```

### Python

```python
import os
import requests

resp = requests.post(
    "https://estats.info/api/v1/agent/tools/analyze_shop",
    headers={"Authorization": f"Bearer {os.environ['ESTATS_API_KEY']}"},
    json={"shop": "ExampleShopName"},
    timeout=120,
)
resp.raise_for_status()
print(resp.json()["result"])
```

### JavaScript (Node 18+ / browser server code)

```js
const res = await fetch("https://estats.info/api/v1/agent/tools/analyze_shop", {
  method: "POST",
  headers: {
    Authorization: `Bearer ${process.env.ESTATS_API_KEY}`,
    "Content-Type": "application/json",
  },
  body: JSON.stringify({
    "shop": "ExampleShopName"
  }),
});
const data = await res.json();
if (!data.ok) throw new Error(data.message);
console.log(data.result);
```

### PHP

```php
<?php
$ch = curl_init('https://estats.info/api/v1/agent/tools/analyze_shop');
curl_setopt_array($ch, [
    CURLOPT_POST => true,
    CURLOPT_RETURNTRANSFER => true,
    CURLOPT_TIMEOUT => 120,
    CURLOPT_HTTPHEADER => [
        'Authorization: Bearer ' . getenv('ESTATS_API_KEY'),
        'Content-Type: application/json',
    ],
    CURLOPT_POSTFIELDS => json_encode([
        'shop' => 'ExampleShopName'
    ]),
]);
$data = json_decode(curl_exec($ch), true);
print_r($data['result'] ?? $data);
```

More languages (Go, Ruby) and ready-to-run clients are in [`examples/`](../../examples).

### MCP (Claude, ChatGPT, Cursor, VS Code, Gemini CLI, Windsurf)

Once eStats is connected ([setup](../mcp.md)), just ask:

> Analyze the Etsy shop ExampleShopName: sales, revenue and best sellers.

The assistant calls the tool with arguments like these (JSON-RPC `tools/call`):

```json
{
  "jsonrpc": "2.0",
  "id": 1,
  "method": "tools/call",
  "params": {
    "name": "analyze_shop",
    "arguments": {
      "shop": "ExampleShopName"
    }
  }
}
```

MCP returns the same result as REST, as JSON text in `result.content[0].text`.

---
[← All tools](README.md) · [eStats](https://estats.info) · [Guides](https://estats.info/guides)
