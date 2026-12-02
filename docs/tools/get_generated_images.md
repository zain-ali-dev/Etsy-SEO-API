# `get_generated_images` — Check generated images

Status and download links of an image generation batch started with generate_image.

[Open the tool on eStats](https://estats.info/image-generation) · [Feature page](https://estats.info/features/ai-etsy-image-generator) · [Guide](https://estats.info/guides/image-generation)

![Check generated images in the eStats web app](../../screenshots/tools/image-generation.png)

| | |
|---|---|
| REST endpoint | `POST https://estats.info/api/v1/agent/tools/get_generated_images` |
| MCP tool name | `get_generated_images` (server `https://estats.info/mcp`) |
| Auth | `Authorization: Bearer YOUR_API_KEY` |

## Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `batch_id` | string | yes | IMG-BATCH-… id from generate_image. |

## Response

The batch status and a download_url for each finished image.

Every REST response is wrapped like this:

```json
{
  "ok": true,
  "tool": "get_generated_images",
  "result": {
    "…": "see above"
  }
}
```

> Download links are signed and expire after **24 hours**. Save the file if you need it longer.

## Examples

### cURL

```bash
curl -X POST "https://estats.info/api/v1/agent/tools/get_generated_images" \
  -H "Authorization: Bearer $ESTATS_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"batch_id": "IMG-BATCH-XXXXXXXX"}'
```

### Python

```python
import os
import requests

resp = requests.post(
    "https://estats.info/api/v1/agent/tools/get_generated_images",
    headers={"Authorization": f"Bearer {os.environ['ESTATS_API_KEY']}"},
    json={"batch_id": "IMG-BATCH-XXXXXXXX"},
    timeout=120,
)
resp.raise_for_status()
print(resp.json()["result"])
```

### JavaScript (Node 18+ / browser server code)

```js
const res = await fetch("https://estats.info/api/v1/agent/tools/get_generated_images", {
  method: "POST",
  headers: {
    Authorization: `Bearer ${process.env.ESTATS_API_KEY}`,
    "Content-Type": "application/json",
  },
  body: JSON.stringify({
    "batch_id": "IMG-BATCH-XXXXXXXX"
  }),
});
const data = await res.json();
if (!data.ok) throw new Error(data.message);
console.log(data.result);
```

### PHP

```php
<?php
$ch = curl_init('https://estats.info/api/v1/agent/tools/get_generated_images');
curl_setopt_array($ch, [
    CURLOPT_POST => true,
    CURLOPT_RETURNTRANSFER => true,
    CURLOPT_TIMEOUT => 120,
    CURLOPT_HTTPHEADER => [
        'Authorization: Bearer ' . getenv('ESTATS_API_KEY'),
        'Content-Type: application/json',
    ],
    CURLOPT_POSTFIELDS => json_encode([
        'batch_id' => 'IMG-BATCH-XXXXXXXX'
    ]),
]);
$data = json_decode(curl_exec($ch), true);
print_r($data['result'] ?? $data);
```

More languages (Go, Ruby) and ready-to-run clients are in [`examples/`](../../examples).

### MCP (Claude, ChatGPT, Cursor, VS Code, Gemini CLI, Windsurf)

Once eStats is connected ([setup](../mcp.md)), just ask:

> Are my generated images ready yet?

The assistant calls the tool with arguments like these (JSON-RPC `tools/call`):

```json
{
  "jsonrpc": "2.0",
  "id": 1,
  "method": "tools/call",
  "params": {
    "name": "get_generated_images",
    "arguments": {
      "batch_id": "IMG-BATCH-XXXXXXXX"
    }
  }
}
```

MCP returns the same result as REST, as JSON text in `result.content[0].text`.

---
[← All tools](README.md) · [eStats](https://estats.info) · [Guides](https://estats.info/guides)
