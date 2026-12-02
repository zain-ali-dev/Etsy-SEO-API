# `generate_tags` — Generate Etsy tags

Up to 13 Etsy tags (20 characters max each) for a product idea, brief, or existing listing URL.

[Open the tool on eStats](https://estats.info/tags-generator) · [Feature page](https://estats.info/features/etsy-tag-generator) · [Guide](https://estats.info/guides/tags-generator)

![Generate Etsy tags in the eStats web app](../../screenshots/tools/tags-generator.png)

| | |
|---|---|
| REST endpoint | `POST https://estats.info/api/v1/agent/tools/generate_tags` |
| MCP tool name | `generate_tags` (server `https://estats.info/mcp`) |
| Auth | `Authorization: Bearer YOUR_API_KEY` |

## Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `product` | string | yes | Keyword, product brief, or Etsy listing URL. |
| `mode` | string | no | Defaults to keyword. One of: `keyword`, `prompt`, `listing_url`. |

## Response

Up to 13 Etsy tags (each 20 characters or less).

Every REST response is wrapped like this:

```json
{
  "ok": true,
  "tool": "generate_tags",
  "result": {
    "…": "see above"
  }
}
```

## Examples

### cURL

```bash
curl -X POST "https://estats.info/api/v1/agent/tools/generate_tags" \
  -H "Authorization: Bearer $ESTATS_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"product": "handmade ceramic coffee mug with speckled glaze"}'
```

### Python

```python
import os
import requests

resp = requests.post(
    "https://estats.info/api/v1/agent/tools/generate_tags",
    headers={"Authorization": f"Bearer {os.environ['ESTATS_API_KEY']}"},
    json={"product": "handmade ceramic coffee mug with speckled glaze"},
    timeout=120,
)
resp.raise_for_status()
print(resp.json()["result"])
```

### JavaScript (Node 18+ / browser server code)

```js
const res = await fetch("https://estats.info/api/v1/agent/tools/generate_tags", {
  method: "POST",
  headers: {
    Authorization: `Bearer ${process.env.ESTATS_API_KEY}`,
    "Content-Type": "application/json",
  },
  body: JSON.stringify({
    "product": "handmade ceramic coffee mug with speckled glaze"
  }),
});
const data = await res.json();
if (!data.ok) throw new Error(data.message);
console.log(data.result);
```

### PHP

```php
<?php
$ch = curl_init('https://estats.info/api/v1/agent/tools/generate_tags');
curl_setopt_array($ch, [
    CURLOPT_POST => true,
    CURLOPT_RETURNTRANSFER => true,
    CURLOPT_TIMEOUT => 120,
    CURLOPT_HTTPHEADER => [
        'Authorization: Bearer ' . getenv('ESTATS_API_KEY'),
        'Content-Type: application/json',
    ],
    CURLOPT_POSTFIELDS => json_encode([
        'product' => 'handmade ceramic coffee mug with speckled glaze'
    ]),
]);
$data = json_decode(curl_exec($ch), true);
print_r($data['result'] ?? $data);
```

More languages (Go, Ruby) and ready-to-run clients are in [`examples/`](../../examples).

### MCP (Claude, ChatGPT, Cursor, VS Code, Gemini CLI, Windsurf)

Once eStats is connected ([setup](../mcp.md)), just ask:

> Write 13 Etsy tags for a handmade ceramic coffee mug with speckled glaze.

The assistant calls the tool with arguments like these (JSON-RPC `tools/call`):

```json
{
  "jsonrpc": "2.0",
  "id": 1,
  "method": "tools/call",
  "params": {
    "name": "generate_tags",
    "arguments": {
      "product": "handmade ceramic coffee mug with speckled glaze"
    }
  }
}
```

MCP returns the same result as REST, as JSON text in `result.content[0].text`.

---
[← All tools](README.md) · [eStats](https://estats.info) · [Guides](https://estats.info/guides)
