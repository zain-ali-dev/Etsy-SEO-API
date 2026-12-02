# `shop_finder_ideas` — Find Etsy shops to learn from

Etsy shops filtered by sales, reviews, and shop age, e.g. young shops with high sales.

[Open the tool on eStats](https://estats.info/shop-finder-ideas) · [Feature page](https://estats.info/features/etsy-shop-finder) · [Guide](https://estats.info/guides/shop-finder-ideas)

![Find Etsy shops to learn from in the eStats web app](../../screenshots/tools/shop-finder-ideas.png)

| | |
|---|---|
| REST endpoint | `POST https://estats.info/api/v1/agent/tools/shop_finder_ideas` |
| MCP tool name | `shop_finder_ideas` (server `https://estats.info/mcp`) |
| Auth | `Authorization: Bearer YOUR_API_KEY` |

## Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `sales_min` | integer | no | Range 0–…. |
| `sales_max` | integer | no | Range 0–…. |
| `reviews_min` | integer | no | Range 0–…. |
| `reviews_max` | integer | no | Range 0–…. |
| `age_min` | integer | no | Minimum shop age in months. Range 0–…. |
| `age_max` | integer | no | Maximum shop age in months. Range 0–…. |
| `sort_by` | string | no | e.g. sales, reviews, age. |
| `sort_order` | string | no | One of: `asc`, `desc`. |
| `limit` | integer | no | Range 1–100. |

## Response

Etsy shops that match your sales, review and shop-age filters (for example young shops with high sales).

Every REST response is wrapped like this:

```json
{
  "ok": true,
  "tool": "shop_finder_ideas",
  "result": {
    "…": "see above"
  }
}
```

## Examples

### cURL

```bash
curl -X POST "https://estats.info/api/v1/agent/tools/shop_finder_ideas" \
  -H "Authorization: Bearer $ESTATS_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"sales_min": 1000, "age_max": 24, "sort_by": "sales", "sort_order": "desc", "limit": 20}'
```

### Python

```python
import os
import requests

resp = requests.post(
    "https://estats.info/api/v1/agent/tools/shop_finder_ideas",
    headers={"Authorization": f"Bearer {os.environ['ESTATS_API_KEY']}"},
    json={"sales_min": 1000, "age_max": 24, "sort_by": "sales", "sort_order": "desc", "limit": 20},
    timeout=120,
)
resp.raise_for_status()
print(resp.json()["result"])
```

### JavaScript (Node 18+ / browser server code)

```js
const res = await fetch("https://estats.info/api/v1/agent/tools/shop_finder_ideas", {
  method: "POST",
  headers: {
    Authorization: `Bearer ${process.env.ESTATS_API_KEY}`,
    "Content-Type": "application/json",
  },
  body: JSON.stringify({
    "sales_min": 1000,
    "age_max": 24,
    "sort_by": "sales",
    "sort_order": "desc",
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
$ch = curl_init('https://estats.info/api/v1/agent/tools/shop_finder_ideas');
curl_setopt_array($ch, [
    CURLOPT_POST => true,
    CURLOPT_RETURNTRANSFER => true,
    CURLOPT_TIMEOUT => 120,
    CURLOPT_HTTPHEADER => [
        'Authorization: Bearer ' . getenv('ESTATS_API_KEY'),
        'Content-Type: application/json',
    ],
    CURLOPT_POSTFIELDS => json_encode([
        'sales_min' => 1000,
        'age_max' => 24,
        'sort_by' => 'sales',
        'sort_order' => 'desc',
        'limit' => 20
    ]),
]);
$data = json_decode(curl_exec($ch), true);
print_r($data['result'] ?? $data);
```

More languages (Go, Ruby) and ready-to-run clients are in [`examples/`](../../examples).

### MCP (Claude, ChatGPT, Cursor, VS Code, Gemini CLI, Windsurf)

Once eStats is connected ([setup](../mcp.md)), just ask:

> Find Etsy shops under 2 years old with more than 1,000 sales.

The assistant calls the tool with arguments like these (JSON-RPC `tools/call`):

```json
{
  "jsonrpc": "2.0",
  "id": 1,
  "method": "tools/call",
  "params": {
    "name": "shop_finder_ideas",
    "arguments": {
      "sales_min": 1000,
      "age_max": 24,
      "sort_by": "sales",
      "sort_order": "desc",
      "limit": 20
    }
  }
}
```

MCP returns the same result as REST, as JSON text in `result.content[0].text`.

---
[← All tools](README.md) · [eStats](https://estats.info) · [Guides](https://estats.info/guides)
