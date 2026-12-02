# `add_calendar_item` — Add to the content calendar

Add a task, listing launch, promotion, restock, photoshoot, or event to the user's content calendar.

[Open the tool on eStats](https://estats.info/content-calendar) · [Feature page](https://estats.info/features/etsy-content-calendar) · [Guide](https://estats.info/guides/content-calendar)

![Add to the content calendar in the eStats web app](../../screenshots/tools/content-calendar.png)

| | |
|---|---|
| REST endpoint | `POST https://estats.info/api/v1/agent/tools/add_calendar_item` |
| MCP tool name | `add_calendar_item` (server `https://estats.info/mcp`) |
| Auth | `Authorization: Bearer YOUR_API_KEY` |

## Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `title` | string | yes | What to do, e.g. 'Launch Valentine's collection'. |
| `date` | string | yes | YYYY-MM-DD |
| `type` | string | no | One of: `task`, `listing`, `promotion`, `restock`, `photoshoot`, `event`. |
| `notes` | string | no | Optional notes for the item. |

## Response

The created calendar item.

Every REST response is wrapped like this:

```json
{
  "ok": true,
  "tool": "add_calendar_item",
  "result": {
    "…": "see above"
  }
}
```

## Examples

### cURL

```bash
curl -X POST "https://estats.info/api/v1/agent/tools/add_calendar_item" \
  -H "Authorization: Bearer $ESTATS_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"title": "Launch Valentine'\''s collection", "date": "2027-01-15", "type": "listing", "notes": "10 new listings"}'
```

### Python

```python
import os
import requests

resp = requests.post(
    "https://estats.info/api/v1/agent/tools/add_calendar_item",
    headers={"Authorization": f"Bearer {os.environ['ESTATS_API_KEY']}"},
    json={"title": "Launch Valentine's collection", "date": "2027-01-15", "type": "listing", "notes": "10 new listings"},
    timeout=120,
)
resp.raise_for_status()
print(resp.json()["result"])
```

### JavaScript (Node 18+ / browser server code)

```js
const res = await fetch("https://estats.info/api/v1/agent/tools/add_calendar_item", {
  method: "POST",
  headers: {
    Authorization: `Bearer ${process.env.ESTATS_API_KEY}`,
    "Content-Type": "application/json",
  },
  body: JSON.stringify({
    "title": "Launch Valentine's collection",
    "date": "2027-01-15",
    "type": "listing",
    "notes": "10 new listings"
  }),
});
const data = await res.json();
if (!data.ok) throw new Error(data.message);
console.log(data.result);
```

### PHP

```php
<?php
$ch = curl_init('https://estats.info/api/v1/agent/tools/add_calendar_item');
curl_setopt_array($ch, [
    CURLOPT_POST => true,
    CURLOPT_RETURNTRANSFER => true,
    CURLOPT_TIMEOUT => 120,
    CURLOPT_HTTPHEADER => [
        'Authorization: Bearer ' . getenv('ESTATS_API_KEY'),
        'Content-Type: application/json',
    ],
    CURLOPT_POSTFIELDS => json_encode([
        'title' => 'Launch Valentine\'s collection',
        'date' => '2027-01-15',
        'type' => 'listing',
        'notes' => '10 new listings'
    ]),
]);
$data = json_decode(curl_exec($ch), true);
print_r($data['result'] ?? $data);
```

More languages (Go, Ruby) and ready-to-run clients are in [`examples/`](../../examples).

### MCP (Claude, ChatGPT, Cursor, VS Code, Gemini CLI, Windsurf)

Once eStats is connected ([setup](../mcp.md)), just ask:

> Add "Launch Valentine's collection" to my content calendar on January 15.

The assistant calls the tool with arguments like these (JSON-RPC `tools/call`):

```json
{
  "jsonrpc": "2.0",
  "id": 1,
  "method": "tools/call",
  "params": {
    "name": "add_calendar_item",
    "arguments": {
      "title": "Launch Valentine's collection",
      "date": "2027-01-15",
      "type": "listing",
      "notes": "10 new listings"
    }
  }
}
```

MCP returns the same result as REST, as JSON text in `result.content[0].text`.

---
[← All tools](README.md) · [eStats](https://estats.info) · [Guides](https://estats.info/guides)
