# `generate_image` — Generate product images

Create 1-4 AI product images from a prompt. Set remove_synthid to also remove the invisible SynthID watermark from each image. Waits about 40 seconds; if the images aren't ready yet, call get_generated_images with the returned batch_id. Results include download links valid for 24 hours.

[Open the tool on eStats](https://estats.info/image-generation) · [Feature page](https://estats.info/features/ai-etsy-image-generator) · [Guide](https://estats.info/guides/image-generation)

![Generate product images in the eStats web app](../../screenshots/tools/image-generation.png)

| | |
|---|---|
| REST endpoint | `POST https://estats.info/api/v1/agent/tools/generate_image` |
| MCP tool name | `generate_image` (server `https://estats.info/mcp`) |
| Auth | `Authorization: Bearer YOUR_API_KEY` |

## Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `prompt` | string | yes | What to show, e.g. 'gold name necklace on linen, soft daylight'. |
| `size` | string | no | Defaults to 1024x1024. One of: `1024x1024`, `1536x1024`, `1024x1536`. |
| `count` | integer | no | Range 1–4. |
| `remove_synthid` | boolean | no | Remove the SynthID watermark after generating (uses SynthID removal credits). |
| `model` | string | no | Optional image model name or id. |

## Response

A batch with one entry per image: status, and when done a download_url (valid 24 hours). If it is still running, status is 'processing' and next_step says to call get_generated_images.

Every REST response is wrapped like this:

```json
{
  "ok": true,
  "tool": "generate_image",
  "result": {
    "…": "see above"
  }
}
```

> **Long-running.** `generate_image` waits about 40 seconds. If the work isn't finished, `result.status` is `processing` and `result.next_step` names the tool to call next. See [Long-running tools](../long-running-tools.md).

> Download links are signed and expire after **24 hours**. Save the file if you need it longer.

## Examples

### cURL

```bash
curl -X POST "https://estats.info/api/v1/agent/tools/generate_image" \
  -H "Authorization: Bearer $ESTATS_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"prompt": "A wooden coat rack in a bright Scandinavian hallway, product photo", "count": 2, "remove_synthid": true}'
```

### Python

```python
import os
import requests

resp = requests.post(
    "https://estats.info/api/v1/agent/tools/generate_image",
    headers={"Authorization": f"Bearer {os.environ['ESTATS_API_KEY']}"},
    json={"prompt": "A wooden coat rack in a bright Scandinavian hallway, product photo", "count": 2, "remove_synthid": True},
    timeout=120,
)
resp.raise_for_status()
print(resp.json()["result"])
```

### JavaScript (Node 18+ / browser server code)

```js
const res = await fetch("https://estats.info/api/v1/agent/tools/generate_image", {
  method: "POST",
  headers: {
    Authorization: `Bearer ${process.env.ESTATS_API_KEY}`,
    "Content-Type": "application/json",
  },
  body: JSON.stringify({
    "prompt": "A wooden coat rack in a bright Scandinavian hallway, product photo",
    "count": 2,
    "remove_synthid": true
  }),
});
const data = await res.json();
if (!data.ok) throw new Error(data.message);
console.log(data.result);
```

### PHP

```php
<?php
$ch = curl_init('https://estats.info/api/v1/agent/tools/generate_image');
curl_setopt_array($ch, [
    CURLOPT_POST => true,
    CURLOPT_RETURNTRANSFER => true,
    CURLOPT_TIMEOUT => 120,
    CURLOPT_HTTPHEADER => [
        'Authorization: Bearer ' . getenv('ESTATS_API_KEY'),
        'Content-Type: application/json',
    ],
    CURLOPT_POSTFIELDS => json_encode([
        'prompt' => 'A wooden coat rack in a bright Scandinavian hallway, product photo',
        'count' => 2,
        'remove_synthid' => true
    ]),
]);
$data = json_decode(curl_exec($ch), true);
print_r($data['result'] ?? $data);
```

More languages (Go, Ruby) and ready-to-run clients are in [`examples/`](../../examples).

### MCP (Claude, ChatGPT, Cursor, VS Code, Gemini CLI, Windsurf)

Once eStats is connected ([setup](../mcp.md)), just ask:

> Generate 2 product photos of a wooden coat rack in a Scandinavian hallway, without SynthID.

The assistant calls the tool with arguments like these (JSON-RPC `tools/call`):

```json
{
  "jsonrpc": "2.0",
  "id": 1,
  "method": "tools/call",
  "params": {
    "name": "generate_image",
    "arguments": {
      "prompt": "A wooden coat rack in a bright Scandinavian hallway, product photo",
      "count": 2,
      "remove_synthid": true
    }
  }
}
```

MCP returns the same result as REST, as JSON text in `result.content[0].text`.

---
[← All tools](README.md) · [eStats](https://estats.info) · [Guides](https://estats.info/guides)
