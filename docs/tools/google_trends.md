# `google_trends` — Google Trends for a keyword

Google search interest for a keyword: direction (rising/falling), peak, top regions, related and rising searches.

[Feature page](https://estats.info/features/etsy-automation-integrations) · [Guide](https://estats.info/guides/etsy-keyword-research)

| | |
|---|---|
| REST endpoint | `POST https://estats.info/api/v1/agent/tools/google_trends` |
| MCP tool name | `google_trends` (server `https://estats.info/mcp`) |
| Auth | `Authorization: Bearer YOUR_API_KEY` |

## Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `keyword` | string | yes | The search phrase, e.g. 'personalized necklace'. |
| `geo` | string | no | Two-letter country code, e.g. US, GB; empty for worldwide. |
| `timeframe` | string | no | One of: `now 7-d`, `today 1-m`, `today 3-m`, `today 12-m`, `today 5-y`. |
| `output` | string | no | One of: `summary`, `timeline`, `regions`, `related`, `rising`, `full`. |

## Response

Google search interest: direction (rising/falling), peak, top regions, related and rising searches.

Every REST response is wrapped like this:

```json
{
  "ok": true,
  "tool": "google_trends",
  "result": {
    "…": "see above"
  }
}
```

## Examples

### cURL

```bash
curl -X POST "https://estats.info/api/v1/agent/tools/google_trends" \
  -H "Authorization: Bearer $ESTATS_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"keyword": "macrame wall hanging", "geo": "US", "timeframe": "today 12-m"}'
```

### Python

```python
import os
import requests

resp = requests.post(
    "https://estats.info/api/v1/agent/tools/google_trends",
    headers={"Authorization": f"Bearer {os.environ['ESTATS_API_KEY']}"},
    json={"keyword": "macrame wall hanging", "geo": "US", "timeframe": "today 12-m"},
    timeout=120,
)
resp.raise_for_status()
print(resp.json()["result"])
```

### JavaScript (Node 18+ / browser server code)

```js
const res = await fetch("https://estats.info/api/v1/agent/tools/google_trends", {
  method: "POST",
  headers: {
    Authorization: `Bearer ${process.env.ESTATS_API_KEY}`,
    "Content-Type": "application/json",
  },
  body: JSON.stringify({
    "keyword": "macrame wall hanging",
    "geo": "US",
    "timeframe": "today 12-m"
  }),
});
const data = await res.json();
if (!data.ok) throw new Error(data.message);
console.log(data.result);
```

### PHP

```php
<?php
$ch = curl_init('https://estats.info/api/v1/agent/tools/google_trends');
curl_setopt_array($ch, [
    CURLOPT_POST => true,
    CURLOPT_RETURNTRANSFER => true,
    CURLOPT_TIMEOUT => 120,
    CURLOPT_HTTPHEADER => [
        'Authorization: Bearer ' . getenv('ESTATS_API_KEY'),
        'Content-Type: application/json',
    ],
    CURLOPT_POSTFIELDS => json_encode([
        'keyword' => 'macrame wall hanging',
        'geo' => 'US',
        'timeframe' => 'today 12-m'
    ]),
]);
$data = json_decode(curl_exec($ch), true);
print_r($data['result'] ?? $data);
```

More languages (Go, Ruby) and ready-to-run clients are in [`examples/`](../../examples).

### MCP (Claude, ChatGPT, Cursor, VS Code, Gemini CLI, Windsurf)

Once eStats is connected ([setup](../mcp.md)), just ask:

> Is Google interest in "macrame wall hanging" rising or falling in the US this year?

The assistant calls the tool with arguments like these (JSON-RPC `tools/call`):

```json
{
  "jsonrpc": "2.0",
  "id": 1,
  "method": "tools/call",
  "params": {
    "name": "google_trends",
    "arguments": {
      "keyword": "macrame wall hanging",
      "geo": "US",
      "timeframe": "today 12-m"
    }
  }
}
```

MCP returns the same result as REST, as JSON text in `result.content[0].text`.

---
[← All tools](README.md) · [eStats](https://estats.info) · [Guides](https://estats.info/guides)
