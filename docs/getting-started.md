# Getting started

This page takes you from zero to your first API call and your first MCP-connected assistant in about five minutes.

## 1. Create an eStats account

Sign up at [estats.info/register](https://estats.info/register). API keys and the MCP server are part of selected plans: check
[estats.info/pricing](https://estats.info/pricing). Every API or MCP call uses the same tool quotas as the web app.

## 2. Create an API key

Open **[API Keys & MCP](https://estats.info/api-keys)** (in the app's sidebar under *Developer*, or from your account menu).

The two cards at the top show whether the **REST API** and the **MCP server** are included in your plan and how many requests you have left.

![API Keys & MCP page](../screenshots/api-keys-page.png)

Type a name that tells you where the key is used (for example `Claude Desktop`, `Zapier` or `My app`) and click **Create key**.

![Create a key](../screenshots/create-key-step1.png)

The key (`est_…`) is shown **once**. Click **Copy** and store it somewhere safe, such as a password manager or your server's
environment variables. eStats only keeps a hash, so a lost key can't be shown again: revoke it and create a new one.

![The new key is shown once](../screenshots/create-key-step2.png)

You can create up to 10 keys and **Revoke** any of them at any time. Each key shows when it was last used and how many requests it made.

## 3. Store the key in an environment variable

Never paste the key into code you commit. Every example in this repository reads it from `ESTATS_API_KEY`.

```bash
# macOS / Linux
export ESTATS_API_KEY="est_your_key_here"
```

```powershell
# Windows PowerShell
$env:ESTATS_API_KEY = "est_your_key_here"
```

Or copy [`.env.example`](../.env.example) to `.env` (already in `.gitignore`) and load it with your framework.

## 4. Make your first request

```bash
curl -X POST "https://estats.info/api/v1/agent/tools/generate_tags" \
  -H "Authorization: Bearer $ESTATS_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"product": "handmade ceramic coffee mug"}'
```

A successful call returns `ok: true` and the tool's output in `result`:

```json
{
  "ok": true,
  "tool": "generate_tags",
  "result": { "tags": ["ceramic coffee mug", "handmade mug", "..."] }
}
```

If something is wrong you get `ok: false` with an `error` code and a readable `message`. See [Errors, limits & plans](errors-and-limits.md).

## 5. Connect an AI assistant (optional)

The same key connects Claude, ChatGPT, Cursor, VS Code, Gemini CLI and Windsurf to eStats over MCP.
The **Quick start** box on the API Keys page has a ready-to-copy config for each one:

![Quick start for Claude](../screenshots/quickstart-claude.png)

Full instructions for every client: [MCP server](mcp.md).

## 6. Watch your usage

**[API & MCP Analytics](https://estats.info/api-analytics)** shows requests per day, which tools you call, errors, and response times, per key.

![API & MCP Analytics](../screenshots/api-analytics.png)

## Next steps

- [REST API reference](rest-api.md)
- [All 34 tools](tools/README.md)
- [Code examples](../examples/) in Python, JavaScript, PHP, Go, Ruby and cURL
