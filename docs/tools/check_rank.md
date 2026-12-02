# `check_rank` — Check a listing's Etsy search rank

Where a listing ranks in Etsy search for a keyword (top 150 results). Starts tracking the pair if needed.

[Open the tool on eStats](https://estats.info/rank-tracker) · [Feature page](https://estats.info/features/etsy-rank-tracker) · [Guide](https://estats.info/guides/rank-tracker)

![Check a listing's Etsy search rank in the eStats web app](../../screenshots/tools/rank-tracker.png)

| | |
|---|---|
| REST endpoint | `POST https://estats.info/api/v1/agent/tools/check_rank` |
| MCP tool name | `check_rank` (server `https://estats.info/mcp`) |
| Auth | `Authorization: Bearer YOUR_API_KEY` |

## Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `listing` | string | yes | Etsy listing URL or numeric listing ID. |
| `keyword` | string | yes | The Etsy search phrase to check the listing's position for. |

## Response

The listing's position in Etsy search for the keyword (top 150). The pair is added to your rank tracker.

Every REST response is wrapped like this:

```json
{
  "ok": true,
  "tool": "check_rank",
  "result": {
    "…": "see above"
  }
}
```

## Examples

### cURL

```bash
curl -X POST "https://estats.info/api/v1/agent/tools/check_rank" \
  -H "Authorization: Bearer $ESTATS_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"listing": "https://www.etsy.com/listing/1234567890/example-listing", "keyword": "personalized necklace"}'
```

### Python

```python
import os
import requests

resp = requests.post(
    "https://estats.info/api/v1/agent/tools/check_rank",
    headers={"Authorization": f"Bearer {os.environ['ESTATS_API_KEY']}"},
    json={"listing": "https://www.etsy.com/listing/1234567890/example-listing", "keyword": "personalized necklace"},
    timeout=120,
)
resp.raise_for_status()
print(resp.json()["result"])
```

### JavaScript (Node 18+ / browser server code)

```js
const res = await fetch("https://estats.info/api/v1/agent/tools/check_rank", {
  method: "POST",
  headers: {
    Authorization: `Bearer ${process.env.ESTATS_API_KEY}`,
    "Content-Type": "application/json",
  },
  body: JSON.stringify({
    "listing": "https://www.etsy.com/listing/1234567890/example-listing",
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
$ch = curl_init('https://estats.info/api/v1/agent/tools/check_rank');
curl_setopt_array($ch, [
    CURLOPT_POST => true,
    CURLOPT_RETURNTRANSFER => true,
    CURLOPT_TIMEOUT => 120,
    CURLOPT_HTTPHEADER => [
        'Authorization: Bearer ' . getenv('ESTATS_API_KEY'),
        'Content-Type: application/json',
    ],
    CURLOPT_POSTFIELDS => json_encode([
        'listing' => 'https://www.etsy.com/listing/1234567890/example-listing',
        'keyword' => 'personalized necklace'
    ]),
]);
$data = json_decode(curl_exec($ch), true);
print_r($data['result'] ?? $data);
```

More languages (Go, Ruby) and ready-to-run clients are in [`examples/`](../../examples).

### MCP (Claude, ChatGPT, Cursor, VS Code, Gemini CLI, Windsurf)

Once eStats is connected ([setup](../mcp.md)), just ask:

> Where does my listing https://www.etsy.com/listing/1234567890 rank for "personalized necklace"?

The assistant calls the tool with arguments like these (JSON-RPC `tools/call`):

```json
{
  "jsonrpc": "2.0",
  "id": 1,
  "method": "tools/call",
  "params": {
    "name": "check_rank",
    "arguments": {
      "listing": "https://www.etsy.com/listing/1234567890/example-listing",
      "keyword": "personalized necklace"
    }
  }
}
```

MCP returns the same result as REST, as JSON text in `result.content[0].text`.

---
[← All tools](README.md) · [eStats](https://estats.info) · [Guides](https://estats.info/guides)
