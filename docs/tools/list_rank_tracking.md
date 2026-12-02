# `list_rank_tracking` — Tracked keyword rankings

The user's tracked listing/keyword pairs with current Etsy search position and history.

[Open the tool on eStats](https://estats.info/rank-tracker) · [Feature page](https://estats.info/features/etsy-rank-tracker) · [Guide](https://estats.info/guides/rank-tracker)

![Tracked keyword rankings in the eStats web app](../../screenshots/tools/rank-tracker.png)

| | |
|---|---|
| REST endpoint | `POST https://estats.info/api/v1/agent/tools/list_rank_tracking` |
| MCP tool name | `list_rank_tracking` (server `https://estats.info/mcp`) |
| Auth | `Authorization: Bearer YOUR_API_KEY` |

## Parameters

None. Send an empty JSON object `{}`.

## Response

Your tracked listing/keyword pairs with their current position and history.

Every REST response is wrapped like this:

```json
{
  "ok": true,
  "tool": "list_rank_tracking",
  "result": {
    "…": "see above"
  }
}
```

## Examples

### cURL

```bash
curl -X POST "https://estats.info/api/v1/agent/tools/list_rank_tracking" \
  -H "Authorization: Bearer $ESTATS_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{}'
```

### Python

```python
import os
import requests

resp = requests.post(
    "https://estats.info/api/v1/agent/tools/list_rank_tracking",
    headers={"Authorization": f"Bearer {os.environ['ESTATS_API_KEY']}"},
    json={},
    timeout=120,
)
resp.raise_for_status()
print(resp.json()["result"])
```

### JavaScript (Node 18+ / browser server code)

```js
const res = await fetch("https://estats.info/api/v1/agent/tools/list_rank_tracking", {
  method: "POST",
  headers: {
    Authorization: `Bearer ${process.env.ESTATS_API_KEY}`,
    "Content-Type": "application/json",
  },
  body: JSON.stringify({}),
});
const data = await res.json();
if (!data.ok) throw new Error(data.message);
console.log(data.result);
```

### PHP

```php
<?php
$ch = curl_init('https://estats.info/api/v1/agent/tools/list_rank_tracking');
curl_setopt_array($ch, [
    CURLOPT_POST => true,
    CURLOPT_RETURNTRANSFER => true,
    CURLOPT_TIMEOUT => 120,
    CURLOPT_HTTPHEADER => [
        'Authorization: Bearer ' . getenv('ESTATS_API_KEY'),
        'Content-Type: application/json',
    ],
    CURLOPT_POSTFIELDS => json_encode(new stdClass()),
]);
$data = json_decode(curl_exec($ch), true);
print_r($data['result'] ?? $data);
```

More languages (Go, Ruby) and ready-to-run clients are in [`examples/`](../../examples).

### MCP (Claude, ChatGPT, Cursor, VS Code, Gemini CLI, Windsurf)

Once eStats is connected ([setup](../mcp.md)), just ask:

> Show my tracked keyword rankings.

The assistant calls the tool with arguments like these (JSON-RPC `tools/call`):

```json
{
  "jsonrpc": "2.0",
  "id": 1,
  "method": "tools/call",
  "params": {
    "name": "list_rank_tracking",
    "arguments": {}
  }
}
```

MCP returns the same result as REST, as JSON text in `result.content[0].text`.

---
[← All tools](README.md) · [eStats](https://estats.info) · [Guides](https://estats.info/guides)
