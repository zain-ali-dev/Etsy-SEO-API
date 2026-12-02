# `generate_seo_meta` — Generate Etsy SEO title, description, and tags

Write a full SEO set (title, alternate titles, description, meta description, 13 tags) with a score. Use mode 'listing_url' to improve an existing listing; optionally pass competitor listing URLs.

[Open the tool on eStats](https://estats.info/seo-meta-generator) · [Feature page](https://estats.info/features/etsy-seo-title-description-generator) · [Guide](https://estats.info/guides/seo-meta-generator)

![Generate Etsy SEO title, description, and tags in the eStats web app](../../screenshots/tools/seo-meta-generator.png)

| | |
|---|---|
| REST endpoint | `POST https://estats.info/api/v1/agent/tools/generate_seo_meta` |
| MCP tool name | `generate_seo_meta` (server `https://estats.info/mcp`) |
| Auth | `Authorization: Bearer YOUR_API_KEY` |

## Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `product` | string | yes | Product description, or an Etsy listing URL when mode is listing_url. |
| `mode` | string | no | One of: `product`, `listing_url`. |
| `competitor_urls` | array of string | no | Optional Etsy listing URLs of competitors to learn from. |

## Response

A full SEO set: title, alternate titles, description, meta description, 13 tags, and a score.

Every REST response is wrapped like this:

```json
{
  "ok": true,
  "tool": "generate_seo_meta",
  "result": {
    "…": "see above"
  }
}
```

## Examples

### cURL

```bash
curl -X POST "https://estats.info/api/v1/agent/tools/generate_seo_meta" \
  -H "Authorization: Bearer $ESTATS_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"product": "minimalist gold bar necklace, personalized with initials"}'
```

### Python

```python
import os
import requests

resp = requests.post(
    "https://estats.info/api/v1/agent/tools/generate_seo_meta",
    headers={"Authorization": f"Bearer {os.environ['ESTATS_API_KEY']}"},
    json={"product": "minimalist gold bar necklace, personalized with initials"},
    timeout=120,
)
resp.raise_for_status()
print(resp.json()["result"])
```

### JavaScript (Node 18+ / browser server code)

```js
const res = await fetch("https://estats.info/api/v1/agent/tools/generate_seo_meta", {
  method: "POST",
  headers: {
    Authorization: `Bearer ${process.env.ESTATS_API_KEY}`,
    "Content-Type": "application/json",
  },
  body: JSON.stringify({
    "product": "minimalist gold bar necklace, personalized with initials"
  }),
});
const data = await res.json();
if (!data.ok) throw new Error(data.message);
console.log(data.result);
```

### PHP

```php
<?php
$ch = curl_init('https://estats.info/api/v1/agent/tools/generate_seo_meta');
curl_setopt_array($ch, [
    CURLOPT_POST => true,
    CURLOPT_RETURNTRANSFER => true,
    CURLOPT_TIMEOUT => 120,
    CURLOPT_HTTPHEADER => [
        'Authorization: Bearer ' . getenv('ESTATS_API_KEY'),
        'Content-Type: application/json',
    ],
    CURLOPT_POSTFIELDS => json_encode([
        'product' => 'minimalist gold bar necklace, personalized with initials'
    ]),
]);
$data = json_decode(curl_exec($ch), true);
print_r($data['result'] ?? $data);
```

More languages (Go, Ruby) and ready-to-run clients are in [`examples/`](../../examples).

### MCP (Claude, ChatGPT, Cursor, VS Code, Gemini CLI, Windsurf)

Once eStats is connected ([setup](../mcp.md)), just ask:

> Write an Etsy title, description and tags for a minimalist gold bar necklace with initials.

The assistant calls the tool with arguments like these (JSON-RPC `tools/call`):

```json
{
  "jsonrpc": "2.0",
  "id": 1,
  "method": "tools/call",
  "params": {
    "name": "generate_seo_meta",
    "arguments": {
      "product": "minimalist gold bar necklace, personalized with initials"
    }
  }
}
```

MCP returns the same result as REST, as JSON text in `result.content[0].text`.

---
[← All tools](README.md) · [eStats](https://estats.info) · [Guides](https://estats.info/guides)
