# `remove_background` — Remove an image background

Cut out the product from a photo and return a transparent PNG download link (valid 24 hours). Give the image one way: file (an image from the chat, including images the assistant generated), image_base64 (base64 or a data: URL, up to 10 MB), or image (a public https link).

[Open the tool on eStats](https://estats.info/background-remover) · [Feature page](https://estats.info/features/etsy-background-remover) · [Guide](https://estats.info/guides/background-remover)

![Remove an image background in the eStats web app](../../screenshots/tools/background-remover.png)

| | |
|---|---|
| REST endpoint | `POST https://estats.info/api/v1/agent/tools/remove_background` |
| MCP tool name | `remove_background` (server `https://estats.info/mcp`) |
| Auth | `Authorization: Bearer YOUR_API_KEY` |

## Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `image_base64` | string | no | The image as base64 or a data:image/…;base64, URL. |
| `image` | string | no | Public https link to a JPEG, PNG or WEBP image. |

**Sending the image.** Give exactly one of:

- `image`: a public `https://` link to a PNG, JPEG, WEBP or GIF.
- `image_base64`: the file as base64, or a `data:image/…;base64,` URL (best for local files and private images).
- `file` (MCP) / `openaiFileIdRefs` (ChatGPT actions): an image from the chat. ChatGPT, Claude and other assistants fill this in for you, including images they generated.

Private links (`sandbox:`, `/mnt/…`, `file-…`) can't be fetched by eStats: send those as `image_base64`.

## Response

A transparent PNG download_url (valid 24 hours).

Every REST response is wrapped like this:

```json
{
  "ok": true,
  "tool": "remove_background",
  "result": {
    "…": "see above"
  }
}
```

> Download links are signed and expire after **24 hours**. Save the file if you need it longer.

## Examples

### cURL

```bash
curl -X POST "https://estats.info/api/v1/agent/tools/remove_background" \
  -H "Authorization: Bearer $ESTATS_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"image": "https://example.com/product-photo.jpg"}'
```

### Python

```python
import os
import requests

resp = requests.post(
    "https://estats.info/api/v1/agent/tools/remove_background",
    headers={"Authorization": f"Bearer {os.environ['ESTATS_API_KEY']}"},
    json={"image": "https://example.com/product-photo.jpg"},
    timeout=120,
)
resp.raise_for_status()
print(resp.json()["result"])
```

### JavaScript (Node 18+ / browser server code)

```js
const res = await fetch("https://estats.info/api/v1/agent/tools/remove_background", {
  method: "POST",
  headers: {
    Authorization: `Bearer ${process.env.ESTATS_API_KEY}`,
    "Content-Type": "application/json",
  },
  body: JSON.stringify({
    "image": "https://example.com/product-photo.jpg"
  }),
});
const data = await res.json();
if (!data.ok) throw new Error(data.message);
console.log(data.result);
```

### PHP

```php
<?php
$ch = curl_init('https://estats.info/api/v1/agent/tools/remove_background');
curl_setopt_array($ch, [
    CURLOPT_POST => true,
    CURLOPT_RETURNTRANSFER => true,
    CURLOPT_TIMEOUT => 120,
    CURLOPT_HTTPHEADER => [
        'Authorization: Bearer ' . getenv('ESTATS_API_KEY'),
        'Content-Type: application/json',
    ],
    CURLOPT_POSTFIELDS => json_encode([
        'image' => 'https://example.com/product-photo.jpg'
    ]),
]);
$data = json_decode(curl_exec($ch), true);
print_r($data['result'] ?? $data);
```

More languages (Go, Ruby) and ready-to-run clients are in [`examples/`](../../examples).

### MCP (Claude, ChatGPT, Cursor, VS Code, Gemini CLI, Windsurf)

Once eStats is connected ([setup](../mcp.md)), just ask:

> Remove the background from this product photo.

The assistant calls the tool with arguments like these (JSON-RPC `tools/call`):

```json
{
  "jsonrpc": "2.0",
  "id": 1,
  "method": "tools/call",
  "params": {
    "name": "remove_background",
    "arguments": {
      "image": "https://example.com/product-photo.jpg"
    }
  }
}
```

MCP returns the same result as REST, as JSON text in `result.content[0].text`.

---
[← All tools](README.md) · [eStats](https://estats.info) · [Guides](https://estats.info/guides)
