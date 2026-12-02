# `ask_research_assistant` — Ask the eStats AI research assistant

Ask ARIA, the eStats Etsy research agent. It can run live research and answers in Markdown.

[Open the tool on eStats](https://estats.info/ai-chat) · [Feature page](https://estats.info/features/ai-etsy-research-assistant) · [Guide](https://estats.info/guides/ai-research-agent)

![Ask the eStats AI research assistant in the eStats web app](../../screenshots/tools/ai-chat.png)

| | |
|---|---|
| REST endpoint | `POST https://estats.info/api/v1/agent/tools/ask_research_assistant` |
| MCP tool name | `ask_research_assistant` (server `https://estats.info/mcp`) |
| Auth | `Authorization: Bearer YOUR_API_KEY` |

## Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `message` | string | yes | Your question or instruction for ARIA, in plain words. |
| `conversation_id` | integer | no | Continue an earlier conversation. |

## Response

ARIA's answer in Markdown and a conversation_id to continue the same conversation.

Every REST response is wrapped like this:

```json
{
  "ok": true,
  "tool": "ask_research_assistant",
  "result": {
    "…": "see above"
  }
}
```

## Examples

### cURL

```bash
curl -X POST "https://estats.info/api/v1/agent/tools/ask_research_assistant" \
  -H "Authorization: Bearer $ESTATS_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"message": "Find 5 low-competition keywords for personalized dog collars and suggest a title"}'
```

### Python

```python
import os
import requests

resp = requests.post(
    "https://estats.info/api/v1/agent/tools/ask_research_assistant",
    headers={"Authorization": f"Bearer {os.environ['ESTATS_API_KEY']}"},
    json={"message": "Find 5 low-competition keywords for personalized dog collars and suggest a title"},
    timeout=120,
)
resp.raise_for_status()
print(resp.json()["result"])
```

### JavaScript (Node 18+ / browser server code)

```js
const res = await fetch("https://estats.info/api/v1/agent/tools/ask_research_assistant", {
  method: "POST",
  headers: {
    Authorization: `Bearer ${process.env.ESTATS_API_KEY}`,
    "Content-Type": "application/json",
  },
  body: JSON.stringify({
    "message": "Find 5 low-competition keywords for personalized dog collars and suggest a title"
  }),
});
const data = await res.json();
if (!data.ok) throw new Error(data.message);
console.log(data.result);
```

### PHP

```php
<?php
$ch = curl_init('https://estats.info/api/v1/agent/tools/ask_research_assistant');
curl_setopt_array($ch, [
    CURLOPT_POST => true,
    CURLOPT_RETURNTRANSFER => true,
    CURLOPT_TIMEOUT => 120,
    CURLOPT_HTTPHEADER => [
        'Authorization: Bearer ' . getenv('ESTATS_API_KEY'),
        'Content-Type: application/json',
    ],
    CURLOPT_POSTFIELDS => json_encode([
        'message' => 'Find 5 low-competition keywords for personalized dog collars and suggest a title'
    ]),
]);
$data = json_decode(curl_exec($ch), true);
print_r($data['result'] ?? $data);
```

More languages (Go, Ruby) and ready-to-run clients are in [`examples/`](../../examples).

### MCP (Claude, ChatGPT, Cursor, VS Code, Gemini CLI, Windsurf)

Once eStats is connected ([setup](../mcp.md)), just ask:

> Ask ARIA to find 5 low-competition keywords for personalized dog collars.

The assistant calls the tool with arguments like these (JSON-RPC `tools/call`):

```json
{
  "jsonrpc": "2.0",
  "id": 1,
  "method": "tools/call",
  "params": {
    "name": "ask_research_assistant",
    "arguments": {
      "message": "Find 5 low-competition keywords for personalized dog collars and suggest a title"
    }
  }
}
```

MCP returns the same result as REST, as JSON text in `result.content[0].text`.

---
[← All tools](README.md) · [eStats](https://estats.info) · [Guides](https://estats.info/guides)
