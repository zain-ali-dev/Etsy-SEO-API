# `remove_synthid` — Remove the SynthID watermark from an image

Remove the invisible SynthID AI watermark from an image, including images generated in this chat. Give the image one way: file (an image from the chat, including images the assistant generated), image_base64 (base64 or a data: URL, up to 10 MB), or image (a public https link). image can also be the job_id of an image from generate_image. Waits about 40 seconds; if it isn't finished, call check_synthid_removal with the returned task_id. Returns a download link valid for 24 hours. Uses SynthID removal credits.

[Open the tool on eStats](https://estats.info/bulk-synthid-removal) · [Feature page](https://estats.info/features/synthid-removal-tool) · [Guide](https://estats.info/guides/synthid-removal)

![Remove the SynthID watermark from an image in the eStats web app](../../screenshots/tools/synthid-removal.png)

| | |
|---|---|
| REST endpoint | `POST https://estats.info/api/v1/agent/tools/remove_synthid` |
| MCP tool name | `remove_synthid` (server `https://estats.info/mcp`) |
| Auth | `Authorization: Bearer YOUR_API_KEY` |

## Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `image_base64` | string | no | The image as base64 or a data:image/…;base64, URL. |
| `image` | string | no | Public https link to a PNG, JPEG, WEBP or GIF image, or an IMG-… job id from generate_image. |
| `model` | string | no | Optional SynthID removal model name or id. |

**Sending the image.** Give exactly one of:

- `image`: a public `https://` link to a PNG, JPEG, WEBP or GIF, or an `IMG-…` job id from `generate_image`.
- `image_base64`: the file as base64, or a `data:image/…;base64,` URL (best for local files and private images).
- `file` (MCP) / `openaiFileIdRefs` (ChatGPT actions): an image from the chat. ChatGPT, Claude and other assistants fill this in for you, including images they generated.

Private links (`sandbox:`, `/mnt/…`, `file-…`) can't be fetched by eStats: send those as `image_base64`.

## Response

status 'removed' with a download_url (valid 24 hours), or status 'processing' with a task_id to pass to check_synthid_removal.

Every REST response is wrapped like this:

```json
{
  "ok": true,
  "tool": "remove_synthid",
  "result": {
    "…": "see above"
  }
}
```

> **Long-running.** `remove_synthid` waits about 40 seconds. If the work isn't finished, `result.status` is `processing` and `result.next_step` names the tool to call next. See [Long-running tools](../long-running-tools.md).

> Download links are signed and expire after **24 hours**. Save the file if you need it longer.

## Examples

### cURL

```bash
curl -X POST "https://estats.info/api/v1/agent/tools/remove_synthid" \
  -H "Authorization: Bearer $ESTATS_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"image": "https://example.com/ai-generated-photo.png"}'
```

### Python

```python
import os
import requests

resp = requests.post(
    "https://estats.info/api/v1/agent/tools/remove_synthid",
    headers={"Authorization": f"Bearer {os.environ['ESTATS_API_KEY']}"},
    json={"image": "https://example.com/ai-generated-photo.png"},
    timeout=120,
)
resp.raise_for_status()
print(resp.json()["result"])
```

### JavaScript (Node 18+ / browser server code)

```js
const res = await fetch("https://estats.info/api/v1/agent/tools/remove_synthid", {
  method: "POST",
  headers: {
    Authorization: `Bearer ${process.env.ESTATS_API_KEY}`,
    "Content-Type": "application/json",
  },
  body: JSON.stringify({
    "image": "https://example.com/ai-generated-photo.png"
  }),
});
const data = await res.json();
if (!data.ok) throw new Error(data.message);
console.log(data.result);
```

### PHP

```php
<?php
$ch = curl_init('https://estats.info/api/v1/agent/tools/remove_synthid');
curl_setopt_array($ch, [
    CURLOPT_POST => true,
    CURLOPT_RETURNTRANSFER => true,
    CURLOPT_TIMEOUT => 120,
    CURLOPT_HTTPHEADER => [
        'Authorization: Bearer ' . getenv('ESTATS_API_KEY'),
        'Content-Type: application/json',
    ],
    CURLOPT_POSTFIELDS => json_encode([
        'image' => 'https://example.com/ai-generated-photo.png'
    ]),
]);
$data = json_decode(curl_exec($ch), true);
print_r($data['result'] ?? $data);
```

More languages (Go, Ruby) and ready-to-run clients are in [`examples/`](../../examples).

### MCP (Claude, ChatGPT, Cursor, VS Code, Gemini CLI, Windsurf)

Once eStats is connected ([setup](../mcp.md)), just ask:

> Remove the SynthID watermark from this image.

The assistant calls the tool with arguments like these (JSON-RPC `tools/call`):

```json
{
  "jsonrpc": "2.0",
  "id": 1,
  "method": "tools/call",
  "params": {
    "name": "remove_synthid",
    "arguments": {
      "image": "https://example.com/ai-generated-photo.png"
    }
  }
}
```

MCP returns the same result as REST, as JSON text in `result.content[0].text`.

---
[← All tools](README.md) · [eStats](https://estats.info) · [Guides](https://estats.info/guides)
