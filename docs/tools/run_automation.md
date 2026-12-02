# `run_automation` — Run an automation workflow

Start a saved workflow (uses one automation run). Waits about 40 seconds for it to finish; otherwise call get_automation_run with the returned run_id.

[Open the tool on eStats](https://estats.info/automations) · [Feature page](https://estats.info/features/etsy-automation-workflows) · [Guide](https://estats.info/guides/automations)

![Run an automation workflow in the eStats web app](../../screenshots/tools/automations.png)

| | |
|---|---|
| REST endpoint | `POST https://estats.info/api/v1/agent/tools/run_automation` |
| MCP tool name | `run_automation` (server `https://estats.info/mcp`) |
| Auth | `Authorization: Bearer YOUR_API_KEY` |

## Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `workflow_id` | integer | yes | The workflow id from list_automations. |

## Response

The run's status and step outputs, or a run_id to check with get_automation_run if it takes longer.

Every REST response is wrapped like this:

```json
{
  "ok": true,
  "tool": "run_automation",
  "result": {
    "…": "see above"
  }
}
```

> **Long-running.** `run_automation` waits about 40 seconds. If the work isn't finished, `result.status` is `processing` and `result.next_step` names the tool to call next. See [Long-running tools](../long-running-tools.md).

## Examples

### cURL

```bash
curl -X POST "https://estats.info/api/v1/agent/tools/run_automation" \
  -H "Authorization: Bearer $ESTATS_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"workflow_id": 123}'
```

### Python

```python
import os
import requests

resp = requests.post(
    "https://estats.info/api/v1/agent/tools/run_automation",
    headers={"Authorization": f"Bearer {os.environ['ESTATS_API_KEY']}"},
    json={"workflow_id": 123},
    timeout=120,
)
resp.raise_for_status()
print(resp.json()["result"])
```

### JavaScript (Node 18+ / browser server code)

```js
const res = await fetch("https://estats.info/api/v1/agent/tools/run_automation", {
  method: "POST",
  headers: {
    Authorization: `Bearer ${process.env.ESTATS_API_KEY}`,
    "Content-Type": "application/json",
  },
  body: JSON.stringify({
    "workflow_id": 123
  }),
});
const data = await res.json();
if (!data.ok) throw new Error(data.message);
console.log(data.result);
```

### PHP

```php
<?php
$ch = curl_init('https://estats.info/api/v1/agent/tools/run_automation');
curl_setopt_array($ch, [
    CURLOPT_POST => true,
    CURLOPT_RETURNTRANSFER => true,
    CURLOPT_TIMEOUT => 120,
    CURLOPT_HTTPHEADER => [
        'Authorization: Bearer ' . getenv('ESTATS_API_KEY'),
        'Content-Type: application/json',
    ],
    CURLOPT_POSTFIELDS => json_encode([
        'workflow_id' => 123
    ]),
]);
$data = json_decode(curl_exec($ch), true);
print_r($data['result'] ?? $data);
```

More languages (Go, Ruby) and ready-to-run clients are in [`examples/`](../../examples).

### MCP (Claude, ChatGPT, Cursor, VS Code, Gemini CLI, Windsurf)

Once eStats is connected ([setup](../mcp.md)), just ask:

> Run my automation "Weekly keyword report".

The assistant calls the tool with arguments like these (JSON-RPC `tools/call`):

```json
{
  "jsonrpc": "2.0",
  "id": 1,
  "method": "tools/call",
  "params": {
    "name": "run_automation",
    "arguments": {
      "workflow_id": 123
    }
  }
}
```

MCP returns the same result as REST, as JSON text in `result.content[0].text`.

---
[← All tools](README.md) · [eStats](https://estats.info) · [Guides](https://estats.info/guides)
