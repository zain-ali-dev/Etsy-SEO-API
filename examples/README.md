# Examples

Ready-to-run code for the eStats REST API and MCP server. Every example reads your key from the `ESTATS_API_KEY`
environment variable, so nothing secret goes into the code.

```bash
export ESTATS_API_KEY="est_your_key_here"
```

| Folder | Language | What's inside | Run |
|---|---|---|---|
| [`python/`](python) | Python 3.8+ | `estats_client.py` client (retries, polling, base64 images), a keyword report, image tools | `pip install -r requirements.txt && python keyword_report.py "wedding gift"` |
| [`javascript/`](javascript) | Node.js 18+ | `estats.mjs` client (no dependencies) and examples | `node examples.mjs` |
| [`php/`](php) | PHP 7.4+ (curl) | `EstatsClient.php` and examples | `php examples.php [image-or-link]` |
| [`go/`](go) | Go 1.21+ | standard-library client, polling for images | `go run .` |
| [`ruby/`](ruby) | Ruby 2.7+ | standard-library client | `ruby estats.rb` |
| [`curl/`](curl) | Bash + cURL (+ jq) | one-liners for every kind of call | `./examples.sh` |
| [`mcp/`](mcp) | Python / Node | official MCP SDK clients (`initialize`, `tools/list`, `tools/call`) | `python python_client.py` · `node node_client.mjs` |
| [`agents/`](agents) | Python | a function-calling agent for any OpenAI-compatible model | `python function_calling.py "your question"` |

Every client does the same things:

- `run(tool, params)` → `POST https://estats.info/api/v1/agent/tools/<tool>`, returns `result`, raises on `ok: false`
- waits and retries on `429 rate_limited` using `Retry-After`
- `run_until_done(...)` polls long-running tools (`generate_image`, `remove_synthid`, `run_automation`) while `status` is `processing`
- turns a local image into an `image_base64` data URL

See the [tool reference](../docs/tools/README.md) for every tool's parameters.
