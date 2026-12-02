# `analyze_listing` — Analyze an Etsy listing

Title, tags, price, views, favorites, estimated sales, and SEO details for one Etsy listing.

[Open the tool on eStats](https://estats.info/listing-analyzer) · [Feature page](https://estats.info/features/etsy-listing-analyzer) · [Guide](https://estats.info/guides/listing-analyzer)

![Analyze an Etsy listing in the eStats web app](../../screenshots/tools/listing-analyzer.png)

| | |
|---|---|
| REST endpoint | `POST https://estats.info/api/v1/agent/tools/analyze_listing` |
| MCP tool name | `analyze_listing` (server `https://estats.info/mcp`) |
| Auth | `Authorization: Bearer YOUR_API_KEY` |

## Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `listing` | string | yes | Etsy listing URL or numeric listing ID. |

## Response

Title, tags, price, views, favorites, estimated sales and SEO details for the listing.

Every REST response is wrapped like this:

```json
{
  "ok": true,
  "tool": "analyze_listing",
  "result": {
    "…": "see above"
  }
}
```

## Examples

### cURL

```bash
curl -X POST "https://estats.info/api/v1/agent/tools/analyze_listing" \
  -H "Authorization: Bearer $ESTATS_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"listing": "https://www.etsy.com/listing/1234567890/example-listing"}'
```

### Python

```python
import os
import requests

resp = requests.post(
    "https://estats.info/api/v1/agent/tools/analyze_listing",
    headers={"Authorization": f"Bearer {os.environ['ESTATS_API_KEY']}"},
    json={"listing": "https://www.etsy.com/listing/1234567890/example-listing"},
    timeout=120,
)
resp.raise_for_status()
print(resp.json()["result"])
```

### JavaScript (Node 18+ / browser server code)

```js
const res = await fetch("https://estats.info/api/v1/agent/tools/analyze_listing", {
  method: "POST",
  headers: {
    Authorization: `Bearer ${process.env.ESTATS_API_KEY}`,
    "Content-Type": "application/json",
  },
  body: JSON.stringify({
    "listing": "https://www.etsy.com/listing/1234567890/example-listing"
  }),
});
const data = await res.json();
if (!data.ok) throw new Error(data.message);
console.log(data.result);
```

### PHP

```php
<?php
$ch = curl_init('https://estats.info/api/v1/agent/tools/analyze_listing');
curl_setopt_array($ch, [
    CURLOPT_POST => true,
    CURLOPT_RETURNTRANSFER => true,
    CURLOPT_TIMEOUT => 120,
    CURLOPT_HTTPHEADER => [
        'Authorization: Bearer ' . getenv('ESTATS_API_KEY'),
        'Content-Type: application/json',
    ],
    CURLOPT_POSTFIELDS => json_encode([
        'listing' => 'https://www.etsy.com/listing/1234567890/example-listing'
    ]),
]);
$data = json_decode(curl_exec($ch), true);
print_r($data['result'] ?? $data);
```

More languages (Go, Ruby) and ready-to-run clients are in [`examples/`](../../examples).

### MCP (Claude, ChatGPT, Cursor, VS Code, Gemini CLI, Windsurf)

Once eStats is connected ([setup](../mcp.md)), just ask:

> Analyze this Etsy listing and tell me how to improve its SEO: https://www.etsy.com/listing/1234567890/example-listing

The assistant calls the tool with arguments like these (JSON-RPC `tools/call`):

```json
{
  "jsonrpc": "2.0",
  "id": 1,
  "method": "tools/call",
  "params": {
    "name": "analyze_listing",
    "arguments": {
      "listing": "https://www.etsy.com/listing/1234567890/example-listing"
    }
  }
}
```

MCP returns the same result as REST, as JSON text in `result.content[0].text`.

---
[← All tools](README.md) · [eStats](https://estats.info) · [Guides](https://estats.info/guides)
