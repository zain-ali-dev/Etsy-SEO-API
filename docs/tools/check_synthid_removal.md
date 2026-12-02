# `check_synthid_removal` — Check a SynthID removal

Status and download link of a SynthID removal started with remove_synthid.

[Open the tool on eStats](https://estats.info/bulk-synthid-removal) · [Feature page](https://estats.info/features/synthid-removal-tool) · [Guide](https://estats.info/guides/synthid-removal)

![Check a SynthID removal in the eStats web app](../../screenshots/tools/synthid-removal.png)

| | |
|---|---|
| REST endpoint | `POST https://estats.info/api/v1/agent/tools/check_synthid_removal` |
| MCP tool name | `check_synthid_removal` (server `https://estats.info/mcp`) |
| Auth | `Authorization: Bearer YOUR_API_KEY` |

## Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `task_id` | string | yes | task_id from remove_synthid. |

## Response

status 'processing', 'removed' (with download_url) or 'failed' (with error).

Every REST response is wrapped like this:

```json
{
  "ok": true,
  "tool": "check_synthid_removal",
  "result": {
    "…": "see above"
  }
}
```

> Download links are signed and expire after **24 hours**. Save the file if you need it longer.

## Examples

### cURL

```bash
curl -X POST "https://estats.info/api/v1/agent/tools/check_synthid_removal" \
  -H "Authorization: Bearer $ESTATS_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"task_id": "TASK_ID_FROM_REMOVE_SYNTHID"}'
```

### Python

```python
import os
import requests

resp = requests.post(
    "https://estats.info/api/v1/agent/tools/check_synthid_removal",
    headers={"Authorization": f"Bearer {os.environ['ESTATS_API_KEY']}"},
    json={"task_id": "TASK_ID_FROM_REMOVE_SYNTHID"},
    timeout=120,
)
resp.raise_for_status()
print(resp.json()["result"])
```

### JavaScript (Node 18+ / browser server code)

```js
const res = await fetch("https://estats.info/api/v1/agent/tools/check_synthid_removal", {
  method: "POST",
  headers: {
    Authorization: `Bearer ${process.env.ESTATS_API_KEY}`,
    "Content-Type": "application/json",
  },
  body: JSON.stringify({
    "task_id": "TASK_ID_FROM_REMOVE_SYNTHID"
  }),
});
const data = await res.json();
if (!data.ok) throw new Error(data.message);
console.log(data.result);
```

### PHP

```php
<?php
$ch = curl_init('https://estats.info/api/v1/agent/tools/check_synthid_removal');
curl_setopt_array($ch, [
    CURLOPT_POST => true,
    CURLOPT_RETURNTRANSFER => true,
    CURLOPT_TIMEOUT => 120,
    CURLOPT_HTTPHEADER => [
        'Authorization: Bearer ' . getenv('ESTATS_API_KEY'),
        'Content-Type: application/json',
    ],
    CURLOPT_POSTFIELDS => json_encode([
        'task_id' => 'TASK_ID_FROM_REMOVE_SYNTHID'
    ]),
]);
$data = json_decode(curl_exec($ch), true);
print_r($data['result'] ?? $data);
```

More languages (Go, Ruby) and ready-to-run clients are in [`examples/`](../../examples).

### MCP (Claude, ChatGPT, Cursor, VS Code, Gemini CLI, Windsurf)

Once eStats is connected ([setup](../mcp.md)), just ask:

> Is the SynthID removal finished?

The assistant calls the tool with arguments like these (JSON-RPC `tools/call`):

```json
{
  "jsonrpc": "2.0",
  "id": 1,
  "method": "tools/call",
  "params": {
    "name": "check_synthid_removal",
    "arguments": {
      "task_id": "TASK_ID_FROM_REMOVE_SYNTHID"
    }
  }
}
```

MCP returns the same result as REST, as JSON text in `result.content[0].text`.

---
[← All tools](README.md) · [eStats](https://estats.info) · [Guides](https://estats.info/guides)
