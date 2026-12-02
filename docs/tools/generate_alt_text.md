# `generate_alt_text` — Write image alt text

SEO-friendly alt text (and optional tags) for a product photo. Give the image one way: file (an image from the chat, including images the assistant generated), image_base64 (base64 or a data: URL, up to 10 MB), or image (a public https link).

[Open the tool on eStats](https://estats.info/alt-text-generator) · [Feature page](https://estats.info/features/etsy-alt-text-title-generator) · [Guide](https://estats.info/guides/alt-text-generator)

![Write image alt text in the eStats web app](../../screenshots/tools/alt-text-generator.png)

| | |
|---|---|
| REST endpoint | `POST https://estats.info/api/v1/agent/tools/generate_alt_text` |
| MCP tool name | `generate_alt_text` (server `https://estats.info/mcp`) |
| Auth | `Authorization: Bearer YOUR_API_KEY` |

## Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `image_base64` | string | no | The image as base64 or a data:image/…;base64, URL. |
| `image` | string | no | Public https link to a JPEG, PNG or WEBP image. |
| `product` | string | no | Optional product name. |
| `keywords` | string | no | Optional keywords to include, comma separated. |
| `tone` | string | no | One of: `clear`, `descriptive`, `concise`. |
| `tags` | boolean | no | Also suggest tags (default true). |

**Sending the image.** Give exactly one of:

- `image`: a public `https://` link to a PNG, JPEG, WEBP or GIF.
- `image_base64`: the file as base64, or a `data:image/…;base64,` URL (best for local files and private images).
- `file` (MCP) / `openaiFileIdRefs` (ChatGPT actions): an image from the chat. ChatGPT, Claude and other assistants fill this in for you, including images they generated.

Private links (`sandbox:`, `/mnt/…`, `file-…`) can't be fetched by eStats: send those as `image_base64`.

## Response

SEO-friendly alt text for the photo, plus optional tags.

Every REST response is wrapped like this:

```json
{
  "ok": true,
  "tool": "generate_alt_text",
  "result": {
    "…": "see above"
  }
}
```

## Examples

### cURL

```bash
curl -X POST "https://estats.info/api/v1/agent/tools/generate_alt_text" \
  -H "Authorization: Bearer $ESTATS_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"image": "https://example.com/product-photo.jpg", "product": "ceramic mug", "tags": true}'
```

### Python

```python
import os
import requests

resp = requests.post(
    "https://estats.info/api/v1/agent/tools/generate_alt_text",
    headers={"Authorization": f"Bearer {os.environ['ESTATS_API_KEY']}"},
    json={"image": "https://example.com/product-photo.jpg", "product": "ceramic mug", "tags": True},
    timeout=120,
)
resp.raise_for_status()
print(resp.json()["result"])
```

### JavaScript (Node 18+ / browser server code)

```js
const res = await fetch("https://estats.info/api/v1/agent/tools/generate_alt_text", {
  method: "POST",
  headers: {
    Authorization: `Bearer ${process.env.ESTATS_API_KEY}`,
    "Content-Type": "application/json",
  },
  body: JSON.stringify({
    "image": "https://example.com/product-photo.jpg",
    "product": "ceramic mug",
    "tags": true
  }),
});
const data = await res.json();
if (!data.ok) throw new Error(data.message);
console.log(data.result);
```

### PHP

```php
<?php
$ch = curl_init('https://estats.info/api/v1/agent/tools/generate_alt_text');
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
        'product' => 'ceramic mug',
        'tags' => true
    ]),
]);
$data = json_decode(curl_exec($ch), true);
print_r($data['result'] ?? $data);
```

More languages (Go, Ruby) and ready-to-run clients are in [`examples/`](../../examples).

### MCP (Claude, ChatGPT, Cursor, VS Code, Gemini CLI, Windsurf)

Once eStats is connected ([setup](../mcp.md)), just ask:

> Write alt text for this product photo.

The assistant calls the tool with arguments like these (JSON-RPC `tools/call`):

```json
{
  "jsonrpc": "2.0",
  "id": 1,
  "method": "tools/call",
  "params": {
    "name": "generate_alt_text",
    "arguments": {
      "image": "https://example.com/product-photo.jpg",
      "product": "ceramic mug",
      "tags": true
    }
  }
}
```

MCP returns the same result as REST, as JSON text in `result.content[0].text`.

---
[← All tools](README.md) · [eStats](https://estats.info) · [Guides](https://estats.info/guides)
