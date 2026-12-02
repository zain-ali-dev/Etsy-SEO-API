# `image_to_seo` — Etsy SEO from a product photo

Analyze a product photo (direct image URL) or an Etsy listing URL and return a full Etsy SEO pack: product type, title, description, 13 tags, alt text, category, materials, suggested price, keywords, and live market data (buyer searches, similar listings, top shops, price range). Set full_listing to also write a ready-made listing. Uses one Image to SEO credit, plus one for the full listing.

[Open the tool on eStats](https://estats.info/image-to-seo) · [Feature page](https://estats.info/features/etsy-image-to-seo) · [Guide](https://estats.info/guides/image-to-seo)

![Etsy SEO from a product photo in the eStats web app](../../screenshots/tools/image-to-seo.png)

| | |
|---|---|
| REST endpoint | `POST https://estats.info/api/v1/agent/tools/image_to_seo` |
| MCP tool name | `image_to_seo` (server `https://estats.info/mcp`) |
| Auth | `Authorization: Bearer YOUR_API_KEY` |

## Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `image` | string | yes | Direct https link to a product image, or an Etsy listing URL. |
| `notes` | string | no | Optional details the photo can't show: materials, sizes, personalisation. |
| `market_research` | boolean | no | Include live Etsy market data (default true). |
| `full_listing` | boolean | no | Also write a complete ready-made Etsy listing (one more credit). |

## Response

Product type, title, description, 13 tags, alt text and (optionally) pricing research from one product photo.

Every REST response is wrapped like this:

```json
{
  "ok": true,
  "tool": "image_to_seo",
  "result": {
    "…": "see above"
  }
}
```

## Examples

### cURL

```bash
curl -X POST "https://estats.info/api/v1/agent/tools/image_to_seo" \
  -H "Authorization: Bearer $ESTATS_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"image": "https://example.com/product-photo.jpg", "notes": "925 silver, adjustable chain"}'
```

### Python

```python
import os
import requests

resp = requests.post(
    "https://estats.info/api/v1/agent/tools/image_to_seo",
    headers={"Authorization": f"Bearer {os.environ['ESTATS_API_KEY']}"},
    json={"image": "https://example.com/product-photo.jpg", "notes": "925 silver, adjustable chain"},
    timeout=120,
)
resp.raise_for_status()
print(resp.json()["result"])
```

### JavaScript (Node 18+ / browser server code)

```js
const res = await fetch("https://estats.info/api/v1/agent/tools/image_to_seo", {
  method: "POST",
  headers: {
    Authorization: `Bearer ${process.env.ESTATS_API_KEY}`,
    "Content-Type": "application/json",
  },
  body: JSON.stringify({
    "image": "https://example.com/product-photo.jpg",
    "notes": "925 silver, adjustable chain"
  }),
});
const data = await res.json();
if (!data.ok) throw new Error(data.message);
console.log(data.result);
```

### PHP

```php
<?php
$ch = curl_init('https://estats.info/api/v1/agent/tools/image_to_seo');
curl_setopt_array($ch, [
    CURLOPT_POST => true,
    CURLOPT_RETURNTRANSFER => true,
    CURLOPT_TIMEOUT => 120,
    CURLOPT_HTTPHEADER => [
        'Authorization: Bearer ' . getenv('ESTATS_API_KEY'),
        'Content-Type: application/json',
    ],
    CURLOPT_POSTFIELDS => json_encode([
        'image' => 'https://example.com/product-photo.jpg',
        'notes' => '925 silver, adjustable chain'
    ]),
]);
$data = json_decode(curl_exec($ch), true);
print_r($data['result'] ?? $data);
```

More languages (Go, Ruby) and ready-to-run clients are in [`examples/`](../../examples).

### MCP (Claude, ChatGPT, Cursor, VS Code, Gemini CLI, Windsurf)

Once eStats is connected ([setup](../mcp.md)), just ask:

> Here's my product photo: write the Etsy title, tags and description for it.

The assistant calls the tool with arguments like these (JSON-RPC `tools/call`):

```json
{
  "jsonrpc": "2.0",
  "id": 1,
  "method": "tools/call",
  "params": {
    "name": "image_to_seo",
    "arguments": {
      "image": "https://example.com/product-photo.jpg",
      "notes": "925 silver, adjustable chain"
    }
  }
}
```

MCP returns the same result as REST, as JSON text in `result.content[0].text`.

---
[← All tools](README.md) · [eStats](https://estats.info) · [Guides](https://estats.info/guides)
