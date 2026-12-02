# `keyword_research` — Etsy keyword research

Search volume, competition, trend, and related keywords for an Etsy search phrase.

[Open the tool on eStats](https://estats.info/keyword-explorer) · [Feature page](https://estats.info/features/etsy-keyword-research) · [Guide](https://estats.info/guides/keyword-explorer)

![Etsy keyword research in the eStats web app](../../screenshots/tools/keyword-explorer.png)

| | |
|---|---|
| REST endpoint | `POST https://estats.info/api/v1/agent/tools/keyword_research` |
| MCP tool name | `keyword_research` (server `https://estats.info/mcp`) |
| Auth | `Authorization: Bearer YOUR_API_KEY` |

## Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `keyword` | string | yes | Etsy search phrase, e.g. 'personalized mug'. |

## Response

Monthly search volume, competition, click data, a trend series, and related keywords for the phrase.

Every REST response is wrapped like this:

```json
{
  "ok": true,
  "tool": "keyword_research",
  "result": {
    "…": "see above"
  }
}
```

## Examples

### cURL

```bash
curl -X POST "https://estats.info/api/v1/agent/tools/keyword_research" \
  -H "Authorization: Bearer $ESTATS_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"keyword": "personalized necklace"}'
```

### Python

```python
import os
import requests

resp = requests.post(
    "https://estats.info/api/v1/agent/tools/keyword_research",
    headers={"Authorization": f"Bearer {os.environ['ESTATS_API_KEY']}"},
    json={"keyword": "personalized necklace"},
    timeout=120,
)
resp.raise_for_status()
print(resp.json()["result"])
```

### JavaScript (Node 18+ / browser server code)

```js
const res = await fetch("https://estats.info/api/v1/agent/tools/keyword_research", {
  method: "POST",
  headers: {
    Authorization: `Bearer ${process.env.ESTATS_API_KEY}`,
    "Content-Type": "application/json",
  },
  body: JSON.stringify({
    "keyword": "personalized necklace"
  }),
});
const data = await res.json();
if (!data.ok) throw new Error(data.message);
console.log(data.result);
```

### PHP

```php
<?php
$ch = curl_init('https://estats.info/api/v1/agent/tools/keyword_research');
curl_setopt_array($ch, [
    CURLOPT_POST => true,
    CURLOPT_RETURNTRANSFER => true,
    CURLOPT_TIMEOUT => 120,
    CURLOPT_HTTPHEADER => [
        'Authorization: Bearer ' . getenv('ESTATS_API_KEY'),
        'Content-Type: application/json',
    ],
    CURLOPT_POSTFIELDS => json_encode([
        'keyword' => 'personalized necklace'
    ]),
]);
$data = json_decode(curl_exec($ch), true);
print_r($data['result'] ?? $data);
```

More languages (Go, Ruby) and ready-to-run clients are in [`examples/`](../../examples).

### MCP (Claude, ChatGPT, Cursor, VS Code, Gemini CLI, Windsurf)

Once eStats is connected ([setup](../mcp.md)), just ask:

> Research the Etsy keyword "personalized necklace" and tell me if it's worth targeting.

The assistant calls the tool with arguments like these (JSON-RPC `tools/call`):

```json
{
  "jsonrpc": "2.0",
  "id": 1,
  "method": "tools/call",
  "params": {
    "name": "keyword_research",
    "arguments": {
      "keyword": "personalized necklace"
    }
  }
}
```

MCP returns the same result as REST, as JSON text in `result.content[0].text`.

---
[← All tools](README.md) · [eStats](https://estats.info) · [Guides](https://estats.info/guides)
