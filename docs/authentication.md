# Authentication

eStats uses **personal API keys**. A key acts as your account: requests use your plan, your quotas and your saved data
(shops, reports, calendar, automations).

## API keys

Keys start with `est_` and are created on [API Keys & MCP](https://estats.info/api-keys). See [Getting started](getting-started.md#2-create-an-api-key).

Send the key in **one** of these ways:

| Method | Example | Where |
|---|---|---|
| Bearer token (recommended) | `Authorization: Bearer est_…` | REST API and MCP |
| Header | `X-API-Key: est_…` | REST API and MCP |
| URL parameter | `https://estats.info/mcp?key=est_…` | **MCP only**, for clients that can't send headers |

```bash
curl -H "Authorization: Bearer $ESTATS_API_KEY" https://estats.info/api/v1/agent/tools
```

A key only reaches research, AI and image tools. Account settings, billing, and admin actions always require signing in to
the website, so a leaked key can't change your password, plan or payment details.

## Sign in with eStats (OAuth) for ChatGPT and Claude

ChatGPT custom connectors and other OAuth-capable MCP clients don't need a key at all. Add the MCP server URL
`https://estats.info/mcp`, choose **OAuth** and leave Client ID and Client Secret empty. The client registers itself,
opens an **eStats sign-in** window, and you click **Allow**.

Each connected app gets its own key behind the scenes. It is listed under **Connected apps** on the API Keys page, where
you can **Disconnect** it at any time.

## Keeping keys safe

- Keep keys in environment variables or a secrets manager. Never commit them, put them in front-end JavaScript, or share them in screenshots.
- Use one key per app or integration, so you can revoke one without breaking the others.
- Call the API from your server, not the browser: a key in a web page is visible to anyone.
- A key in an MCP URL (`?key=`) is a secret too. Only use that form in a client you trust.
- If a key leaks, **Revoke** it on the API Keys page right away and create a new one. Revoked keys stop working immediately.

## Errors

| HTTP | `error` | Meaning |
|---|---|---|
| 401 | `invalid_api_key` | The key is wrong or was revoked. |
| 401 | `api_key_required` | No key was sent (agent tools need one). |
| 403 | `api_key_not_allowed` | Keys can't use this endpoint (account, billing and admin routes). |
| 403 | `account_suspended` | The account is suspended. |

More in [Errors, limits & plans](errors-and-limits.md).
