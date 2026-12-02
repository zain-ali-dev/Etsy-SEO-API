# `find_opportunities` — Find keyword opportunities

Keywords related to a seed keyword, ranked by a 0-100 opportunity score (demand vs competition and growth).

[Open the tool on eStats](https://estats.info/opportunity-finder) · [Feature page](https://estats.info/features/etsy-opportunity-finder) · [Guide](https://estats.info/guides/opportunity-finder)

![Find keyword opportunities in the eStats web app](../../screenshots/tools/opportunity-finder.png)

| | |
|---|---|
| REST endpoint | `POST https://estats.info/api/v1/agent/tools/find_opportunities` |
| MCP tool name | `find_opportunities` (server `https://estats.info/mcp`) |
| Auth | `Authorization: Bearer YOUR_API_KEY` |

## Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `seed` | string | yes | Seed keyword, e.g. 'wedding gift'. |

## Response

Keywords related to the seed, ranked by a 0-100 opportunity score (demand vs competition and growth).

Every REST response is wrapped like this:

```json
{
  "ok": true,
  "tool": "find_opportunities",
  "result": {
    "…": "see above"
  }
}
```

## Examples

### cURL

```bash
curl -X POST "https://estats.info/api/v1/agent/tools/find_opportunities" \
  -H "Authorization: Bearer $ESTATS_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"seed": "dog bandana"}'
```

### Python

```python
import os
import requests

resp = requests.post(
    "https://estats.info/api/v1/agent/tools/find_opportunities",
    headers={"Authorization": f"Bearer {os.environ['ESTATS_API_KEY']}"},
    json={"seed": "dog bandana"},
    timeout=120,
)
resp.raise_for_status()
print(resp.json()["result"])
```

### JavaScript (Node 18+ / browser server code)

```js
const res = await fetch("https://estats.info/api/v1/agent/tools/find_opportunities", {
  method: "POST",
  headers: {
    Authorization: `Bearer ${process.env.ESTATS_API_KEY}`,
    "Content-Type": "application/json",
  },
  body: JSON.stringify({
    "seed": "dog bandana"
  }),
});
const data = await res.json();
if (!data.ok) throw new Error(data.message);
console.log(data.result);
```

### PHP

```php
<?php
$ch = curl_init('https://estats.info/api/v1/agent/tools/find_opportunities');
curl_setopt_array($ch, [
    CURLOPT_POST => true,
    CURLOPT_RETURNTRANSFER => true,
    CURLOPT_TIMEOUT => 120,
    CURLOPT_HTTPHEADER => [
        'Authorization: Bearer ' . getenv('ESTATS_API_KEY'),
        'Content-Type: application/json',
    ],
    CURLOPT_POSTFIELDS => json_encode([
        'seed' => 'dog bandana'
    ]),
]);
$data = json_decode(curl_exec($ch), true);
print_r($data['result'] ?? $data);
```

More languages (Go, Ruby) and ready-to-run clients are in [`examples/`](../../examples).

### MCP (Claude, ChatGPT, Cursor, VS Code, Gemini CLI, Windsurf)

Once eStats is connected ([setup](../mcp.md)), just ask:

> Find low-competition keyword opportunities around "dog bandana".

The assistant calls the tool with arguments like these (JSON-RPC `tools/call`):

```json
{
  "jsonrpc": "2.0",
  "id": 1,
  "method": "tools/call",
  "params": {
    "name": "find_opportunities",
    "arguments": {
      "seed": "dog bandana"
    }
  }
}
```

MCP returns the same result as REST, as JSON text in `result.content[0].text`.

---
[← All tools](README.md) · [eStats](https://estats.info) · [Guides](https://estats.info/guides)
