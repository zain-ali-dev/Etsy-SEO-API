# `product_research` — Etsy product research

Best-selling Etsy listings for a product idea or niche described in plain words (e.g. 'gold name necklaces under $40'), with price, sales, and revenue estimates.

[Open the tool on eStats](https://estats.info/product-research) · [Feature page](https://estats.info/features/etsy-product-research) · [Guide](https://estats.info/guides/product-research)

![Etsy product research in the eStats web app](../../screenshots/tools/product-research.png)

| | |
|---|---|
| REST endpoint | `POST https://estats.info/api/v1/agent/tools/product_research` |
| MCP tool name | `product_research` (server `https://estats.info/mcp`) |
| Auth | `Authorization: Bearer YOUR_API_KEY` |

## Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `query` | string | yes | Product idea, niche, or filter description. |
| `limit` | integer | no | Range 1–50. |

## Response

Best-selling listings for the idea or niche, with price, sales and revenue estimates.

Every REST response is wrapped like this:

```json
{
  "ok": true,
  "tool": "product_research",
  "result": {
    "…": "see above"
  }
}
```

## Examples

### cURL

```bash
curl -X POST "https://estats.info/api/v1/agent/tools/product_research" \
  -H "Authorization: Bearer $ESTATS_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"query": "gold name necklaces under $40", "limit": 20}'
```

### Python

```python
import os
import requests

resp = requests.post(
    "https://estats.info/api/v1/agent/tools/product_research",
    headers={"Authorization": f"Bearer {os.environ['ESTATS_API_KEY']}"},
    json={"query": "gold name necklaces under $40", "limit": 20},
    timeout=120,
)
resp.raise_for_status()
print(resp.json()["result"])
```

### JavaScript (Node 18+ / browser server code)

```js
const res = await fetch("https://estats.info/api/v1/agent/tools/product_research", {
  method: "POST",
  headers: {
    Authorization: `Bearer ${process.env.ESTATS_API_KEY}`,
    "Content-Type": "application/json",
  },
  body: JSON.stringify({
    "query": "gold name necklaces under $40",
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
$ch = curl_init('https://estats.info/api/v1/agent/tools/product_research');
curl_setopt_array($ch, [
    CURLOPT_POST => true,
    CURLOPT_RETURNTRANSFER => true,
    CURLOPT_TIMEOUT => 120,
    CURLOPT_HTTPHEADER => [
        'Authorization: Bearer ' . getenv('ESTATS_API_KEY'),
        'Content-Type: application/json',
    ],
    CURLOPT_POSTFIELDS => json_encode([
        'query' => 'gold name necklaces under $40',
        'limit' => 20
    ]),
]);
$data = json_decode(curl_exec($ch), true);
print_r($data['result'] ?? $data);
```

More languages (Go, Ruby) and ready-to-run clients are in [`examples/`](../../examples).

### MCP (Claude, ChatGPT, Cursor, VS Code, Gemini CLI, Windsurf)

Once eStats is connected ([setup](../mcp.md)), just ask:

> Find best-selling gold name necklaces under $40 on Etsy.

The assistant calls the tool with arguments like these (JSON-RPC `tools/call`):

```json
{
  "jsonrpc": "2.0",
  "id": 1,
  "method": "tools/call",
  "params": {
    "name": "product_research",
    "arguments": {
      "query": "gold name necklaces under $40",
      "limit": 20
    }
  }
}
```

MCP returns the same result as REST, as JSON text in `result.content[0].text`.

---
[← All tools](README.md) · [eStats](https://estats.info) · [Guides](https://estats.info/guides)
