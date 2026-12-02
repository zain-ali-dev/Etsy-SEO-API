# MCP server

eStats runs an [MCP](https://modelcontextprotocol.io) server, so AI assistants can use all 34 eStats tools on your behalf.

| | |
|---|---|
| Server URL | `https://estats.info/mcp` |
| Transport | Streamable HTTP (JSON-RPC 2.0 over `POST`) |
| Protocol versions | `2025-06-18`, `2025-03-26`, `2024-11-05` |
| Auth | `Authorization: Bearer est_…`, **or** OAuth "Sign in with eStats", **or** `?key=est_…` in the URL |
| Tools | the same 34 tools as the [REST API](tools/README.md) |

Once connected, ask in plain words. The assistant picks the tool and the arguments:

> *Research "personalized dog collar" on Etsy, find 5 low-competition variations, then write a title and 13 tags for my listing.*

> *Generate 2 product photos of a wooden coat rack in a Scandinavian hallway and remove SynthID from them.*

> *Analyze the Etsy shop ExampleShopName and tell me which listings make the most money.*

Every config below is also on the **Quick start** box of the [API Keys & MCP](https://estats.info/api-keys) page, with your
site's URL filled in. Replace `YOUR_API_KEY` with your `est_…` key.

- [Claude Desktop & Claude Code](#claude-desktop--claude-code)
- [ChatGPT (connectors)](#chatgpt-connectors)
- [Custom GPT actions](#custom-gpt-actions)
- [Cursor](#cursor)
- [VS Code (GitHub Copilot)](#vs-code-github-copilot)
- [Gemini CLI](#gemini-cli)
- [Windsurf](#windsurf)
- [Other clients and your own code](#other-clients-and-your-own-code)

---

## Claude Desktop & Claude Code

![Claude quick start](../screenshots/quickstart-claude.png)

**Claude Desktop:** *Settings → Developer → Edit config*, add the `estats` entry, save and restart Claude.

```json
{
  "mcpServers": {
    "estats": {
      "type": "http",
      "url": "https://estats.info/mcp",
      "headers": { "Authorization": "Bearer YOUR_API_KEY" }
    }
  }
}
```

If your Claude Desktop version only runs local (stdio) servers, bridge it with `mcp-remote`:

```json
{
  "mcpServers": {
    "estats": {
      "command": "npx",
      "args": ["-y", "mcp-remote", "https://estats.info/mcp", "--header", "Authorization:${ESTATS_AUTH}"],
      "env": { "ESTATS_AUTH": "Bearer YOUR_API_KEY" }
    }
  }
}
```

**Claude.ai (web) and Claude apps:** *Settings → Connectors → Add custom connector*, URL `https://estats.info/mcp`. Claude
opens **Sign in with eStats**; click **Allow**. No key to copy.

**Claude Code** (terminal):

```bash
claude mcp add --transport http estats https://estats.info/mcp --header "Authorization: Bearer YOUR_API_KEY"
```

Check with `claude mcp list`, or type `/mcp` inside Claude Code.

---

## ChatGPT (connectors)

![ChatGPT quick start](../screenshots/quickstart-chatgpt.png)

1. In ChatGPT open *Settings → Apps & Connectors → Advanced settings* and turn on **Developer mode**.
2. Click **Create** (connector) and fill in:

```
Name:            eStats
Description:     Etsy keyword, shop and listing research
MCP server URL:  https://estats.info/mcp
Authentication:  OAuth   (leave Client ID and Client Secret empty)
```

3. Click **Connect → Sign in with eStats → Allow**. ChatGPT registers itself, so there's no key to copy.
   The connection shows under **Connected apps** on your API Keys page, where you can disconnect it.
4. In a chat, enable the eStats connector from the **+** menu and ask your question.

Without OAuth, use `https://estats.info/mcp?key=YOUR_API_KEY` with **No authentication**. The URL then contains your key, so keep it private.

Images in the chat, including ones ChatGPT generated, are passed straight to tools like `remove_synthid`,
`remove_background` and `generate_alt_text`. Custom connectors are available on ChatGPT plans that allow them.

---

## Custom GPT actions

![Custom GPT quick start](../screenshots/quickstart-custom-gpt.png)

1. In ChatGPT: *Explore GPTs → Create → Configure → Create new action*.
2. **Import from URL**: `https://estats.info/openapi.json`
3. **Authentication**: *API Key*, Auth Type *Bearer*, paste your `est_…` key.
4. Save, then try: *"Remove the SynthID watermark from this image"* or *"Find trending Etsy keywords for Christmas"*.

The GPT gets every tool from the spec. Uploaded or generated images are sent to the image tools automatically.

---

## Cursor

![Cursor quick start](../screenshots/quickstart-cursor.png)

*Settings → MCP → Add new MCP server*, or edit `~/.cursor/mcp.json` (all projects) or `.cursor/mcp.json` (one project):

```json
{
  "mcpServers": {
    "estats": {
      "url": "https://estats.info/mcp",
      "headers": { "Authorization": "Bearer YOUR_API_KEY" }
    }
  }
}
```

---

## VS Code (GitHub Copilot)

![VS Code quick start](../screenshots/quickstart-vs-code.png)

Save as `.vscode/mcp.json` in your project, or run **MCP: Add Server** from the Command Palette. Then use Copilot Chat in **Agent** mode.

```json
{
  "servers": {
    "estats": {
      "type": "http",
      "url": "https://estats.info/mcp",
      "headers": { "Authorization": "Bearer YOUR_API_KEY" }
    }
  }
}
```

To avoid committing the key, let VS Code prompt for it:

```json
{
  "inputs": [{ "type": "promptString", "id": "estats-key", "description": "eStats API key", "password": true }],
  "servers": {
    "estats": {
      "type": "http",
      "url": "https://estats.info/mcp",
      "headers": { "Authorization": "Bearer ${input:estats-key}" }
    }
  }
}
```

---

## Gemini CLI

![Gemini CLI quick start](../screenshots/quickstart-gemini-cli.png)

Add to `~/.gemini/settings.json`, then run `/mcp` in Gemini CLI to check that the eStats tools are listed:

```json
{
  "mcpServers": {
    "estats": {
      "httpUrl": "https://estats.info/mcp",
      "headers": { "Authorization": "Bearer YOUR_API_KEY" }
    }
  }
}
```

---

## Windsurf

![Windsurf quick start](../screenshots/quickstart-windsurf.png)

*Settings → Cascade → MCP servers → View raw config* (`~/.codeium/windsurf/mcp_config.json`), paste and refresh:

```json
{
  "mcpServers": {
    "estats": {
      "serverUrl": "https://estats.info/mcp",
      "headers": { "Authorization": "Bearer YOUR_API_KEY" }
    }
  }
}
```

---

## Other clients and your own code

Any MCP client that supports **Streamable HTTP** works with the URL and header above.

### Raw JSON-RPC

The server is stateless: each `POST` carries one JSON-RPC message (or a batch of up to 20).

```bash
# 1. Handshake
curl -s https://estats.info/mcp \
  -H "Authorization: Bearer $ESTATS_API_KEY" -H "Content-Type: application/json" \
  -H "Accept: application/json, text/event-stream" \
  -d '{"jsonrpc":"2.0","id":1,"method":"initialize","params":{"protocolVersion":"2025-06-18","capabilities":{},"clientInfo":{"name":"my-app","version":"1.0"}}}'

# 2. List tools
curl -s https://estats.info/mcp \
  -H "Authorization: Bearer $ESTATS_API_KEY" -H "Content-Type: application/json" \
  -H "Accept: application/json, text/event-stream" \
  -d '{"jsonrpc":"2.0","id":2,"method":"tools/list"}'

# 3. Call a tool
curl -s https://estats.info/mcp \
  -H "Authorization: Bearer $ESTATS_API_KEY" -H "Content-Type: application/json" \
  -H "Accept: application/json, text/event-stream" \
  -d '{"jsonrpc":"2.0","id":3,"method":"tools/call","params":{"name":"generate_tags","arguments":{"product":"ceramic mug"}}}'
```

A tool result comes back as MCP text content holding the JSON result:

```json
{
  "jsonrpc": "2.0",
  "id": 3,
  "result": {
    "content": [{ "type": "text", "text": "{\"tags\": [\"ceramic mug\", \"...\"]}" }],
    "structuredContent": { "tags": ["ceramic mug", "..."] },
    "isError": false
  }
}
```

`structuredContent` holds the same result as a JSON object (when the result is an object), so you don't need to parse the text.

When a tool can't run, `isError` is `true` and the text says why (for example a missing image or an exhausted quota).

### SDK examples

- Python (`mcp` package): [`examples/mcp/python_client.py`](../examples/mcp/python_client.py)
- TypeScript/Node (`@modelcontextprotocol/sdk`): [`examples/mcp/node_client.mjs`](../examples/mcp/node_client.mjs)

## Troubleshooting

| Symptom | Fix |
|---|---|
| `401` / client asks you to sign in | The key is missing, wrong or revoked. Check the `Authorization` header or reconnect with OAuth. |
| `-32003 The eStats MCP server is turned off` | The site administrator disabled MCP. Use the REST API or contact support. |
| A tool is missing from the list | The administrator turned that tool off for API keys. |
| "limit reached" in a tool result | Your plan quota for that tool is used up. See [`get_usage`](tools/get_usage.md) and [pricing](https://estats.info/pricing). |
| Image tool says it can't fetch the link | Private links (`sandbox:`, `/mnt/…`, `file-…`) can't be downloaded. Attach the image in the chat or send base64. |
| Result says `processing` | Normal for images and automations. The assistant calls the check tool named in `next_step`. See [Long-running tools](long-running-tools.md). |
