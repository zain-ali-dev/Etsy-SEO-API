# Etsy SEO API & MCP Server

**Developer docs and examples for the [eStats](https://estats.info) Etsy SEO API and MCP server.**

Use every [eStats](https://estats.info) Etsy research, AI and image tool from your own code and AI agents:
keyword research, competitor shops, listing SEO, tag generation, AI product images, **SynthID removal**, background removal, automations and more.

- **REST API**: call any tool with one HTTP request and a personal API key, from Python, JavaScript, PHP, Go, Ruby, cURL, Zapier, Make, n8n…
- **MCP server**: connect Claude, ChatGPT, Cursor, VS Code (Copilot), Gemini CLI, Windsurf and other AI assistants. They then use the tools for you when you ask in plain words.
- **OpenAPI spec**: [`https://estats.info/openapi.json`](https://estats.info/openapi.json) for ChatGPT custom GPT actions, code generators and API clients.

![The API & MCP developer page on estats.info](screenshots/developers-page.png)

> This repository contains documentation and example code only. It holds no keys or secrets. Your API key belongs in an
> environment variable (`ESTATS_API_KEY`), never in code you commit.

## Contents

| | |
|---|---|
| [Getting started](docs/getting-started.md) | Create an account and an API key, make your first request |
| [Authentication](docs/authentication.md) | API keys, headers, OAuth sign-in for ChatGPT/Claude, keeping keys safe |
| [REST API](docs/rest-api.md) | Endpoints, request and response format, listing tools, OpenAPI |
| [MCP server](docs/mcp.md) | Step-by-step setup for Claude, ChatGPT, Cursor, VS Code, Gemini CLI, Windsurf and custom GPTs |
| [Long-running tools](docs/long-running-tools.md) | Image generation, SynthID removal and automations: `processing` and `next_step` |
| [Errors, limits & plans](docs/errors-and-limits.md) | Error codes, the 60 requests/minute rate limit, plan quotas |
| [Tool reference](docs/tools/README.md) | All 34 tools: parameters, responses and examples |
| [Examples](examples/) | Ready-to-run code: Python, JavaScript, PHP, Go, Ruby, cURL, MCP clients, AI agents |

## Quick start

Get the examples:

```bash
git clone https://github.com/zain-ali-dev/Etsy-SEO-API.git
cd Etsy-SEO-API/examples
```

Then:

1. Sign up at [estats.info](https://estats.info/register) on a plan that includes API access ([pricing](https://estats.info/pricing)).
2. Open **[API Keys & MCP](https://estats.info/api-keys)**, type a name and click **Create key**. Copy the `est_…` key: it is shown only once.
3. Save it as an environment variable:

```bash
export ESTATS_API_KEY="est_your_key_here"
```

4. Call a tool:

```bash
curl -X POST "https://estats.info/api/v1/agent/tools/keyword_research" \
  -H "Authorization: Bearer $ESTATS_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"keyword": "personalized necklace"}'
```

```json
{ "ok": true, "tool": "keyword_research", "result": { "...": "search volume, competition, trend, related keywords" } }
```

Or connect your AI assistant over MCP (Claude Code shown):

```bash
claude mcp add --transport http estats https://estats.info/mcp --header "Authorization: Bearer $ESTATS_API_KEY"
```

Then ask: *"Research the Etsy keyword personalized necklace and write 13 tags for my listing."*

### Install as a plugin

This repository also holds plugins that connect the eStats MCP server. You sign in with **Sign in with eStats**
(OAuth) the first time a tool runs, so there's no key to paste.

| Agent | Plugin folder | Install |
|---|---|---|
| Claude Code | [`plugins/etsy-seo-api`](plugins/etsy-seo-api) | `/plugin install estats-etsy-seo --marketplace zain-ali-dev/Etsy-SEO-API` |
| Cursor | [`plugins/etsy-seo-api-cursor`](plugins/etsy-seo-api-cursor) | add the marketplace `zain-ali-dev/Etsy-SEO-API` in Cursor |
| Codex and ChatGPT | [`plugins/etsy-seo-api-openai`](plugins/etsy-seo-api-openai) | `codex plugin marketplace add zain-ali-dev/Etsy-SEO-API` |
| Gemini CLI | [`gemini-extension.json`](gemini-extension.json) | `gemini extensions install https://github.com/zain-ali-dev/Etsy-SEO-API` |

## Same tools, two ways

| | REST API | MCP |
|---|---|---|
| URL | `POST https://estats.info/api/v1/agent/tools/<tool>` | `https://estats.info/mcp` (Streamable HTTP) |
| Auth | `Authorization: Bearer est_…` | `Authorization: Bearer est_…`, or "Sign in with eStats" (OAuth) |
| Input | JSON body with the tool's parameters | The assistant fills in the arguments |
| Output | `{"ok": true, "tool": "…", "result": {…}}` | The same result as JSON text |
| Best for | Scripts, back ends, no-code tools | Claude, ChatGPT, Cursor, Copilot, Gemini… |

## All tools

Each link opens the tool's documentation with parameters and examples in every language. **Web app** opens the same tool on estats.info.

| Tool | What it does | Web app |
|---|---|---|
| **Keyword research** | | |
| [`keyword_research`](docs/tools/keyword_research.md) | Etsy keyword research | [open](https://estats.info/keyword-explorer) |
| [`keyword_serp`](docs/tools/keyword_serp.md) | Etsy search results for a keyword | [open](https://estats.info/serp-analyzer) |
| [`keyword_ideas`](docs/tools/keyword_ideas.md) | Etsy keyword ideas | [open](https://estats.info/keyword-ideas) |
| [`trending_keywords`](docs/tools/trending_keywords.md) | Trending Etsy keywords | [open](https://estats.info/trending-now) |
| [`find_opportunities`](docs/tools/find_opportunities.md) | Find keyword opportunities | [open](https://estats.info/opportunity-finder) |
| [`keyword_gap`](docs/tools/keyword_gap.md) | Keyword gap between shops | [open](https://estats.info/keyword-gap) |
| [`google_trends`](docs/tools/google_trends.md) | Google Trends for a keyword | — |
| [`erank_keyword`](docs/tools/erank_keyword.md) | eRank keyword stats | [open](https://estats.info/erank) |
| **Listings & shops** | | |
| [`analyze_listing`](docs/tools/analyze_listing.md) | Analyze an Etsy listing | [open](https://estats.info/listing-analyzer) |
| [`analyze_shop`](docs/tools/analyze_shop.md) | Analyze an Etsy shop | [open](https://estats.info/shop-analyzer) |
| [`find_competitor_shops`](docs/tools/find_competitor_shops.md) | Find competitor shops | [open](https://estats.info/competitor-shops) |
| [`product_research`](docs/tools/product_research.md) | Etsy product research | [open](https://estats.info/product-research) |
| [`shop_finder_ideas`](docs/tools/shop_finder_ideas.md) | Find Etsy shops to learn from | [open](https://estats.info/shop-finder-ideas) |
| [`check_rank`](docs/tools/check_rank.md) | Check a listing's Etsy search rank | [open](https://estats.info/rank-tracker) |
| [`list_rank_tracking`](docs/tools/list_rank_tracking.md) | Tracked keyword rankings | [open](https://estats.info/rank-tracker) |
| **Listing SEO & copy** | | |
| [`generate_tags`](docs/tools/generate_tags.md) | Generate Etsy tags | [open](https://estats.info/tags-generator) |
| [`generate_seo_meta`](docs/tools/generate_seo_meta.md) | Generate Etsy SEO title, description, and tags | [open](https://estats.info/seo-meta-generator) |
| [`image_to_seo`](docs/tools/image_to_seo.md) | Etsy SEO from a product photo | [open](https://estats.info/image-to-seo) |
| [`generate_alt_text`](docs/tools/generate_alt_text.md) | Write image alt text | [open](https://estats.info/alt-text-generator) |
| **Images** | | |
| [`generate_image`](docs/tools/generate_image.md) | Generate product images | [open](https://estats.info/image-generation) |
| [`get_generated_images`](docs/tools/get_generated_images.md) | Check generated images | [open](https://estats.info/image-generation) |
| [`remove_synthid`](docs/tools/remove_synthid.md) | Remove the SynthID watermark from an image | [open](https://estats.info/bulk-synthid-removal) |
| [`check_synthid_removal`](docs/tools/check_synthid_removal.md) | Check a SynthID removal | [open](https://estats.info/bulk-synthid-removal) |
| [`remove_background`](docs/tools/remove_background.md) | Remove an image background | [open](https://estats.info/background-remover) |
| **AI research assistant** | | |
| [`ask_research_assistant`](docs/tools/ask_research_assistant.md) | Ask the eStats AI research assistant | [open](https://estats.info/ai-chat) |
| **Your workspace** | | |
| [`list_my_shops`](docs/tools/list_my_shops.md) | My saved shops | [open](https://estats.info/my-shop) |
| [`list_calendar`](docs/tools/list_calendar.md) | Content calendar | [open](https://estats.info/content-calendar) |
| [`add_calendar_item`](docs/tools/add_calendar_item.md) | Add to the content calendar | [open](https://estats.info/content-calendar) |
| [`list_saved_listings`](docs/tools/list_saved_listings.md) | Saved listing drafts | [open](https://estats.info/creator) |
| [`list_reports`](docs/tools/list_reports.md) | Saved research reports | [open](https://estats.info/reports) |
| **Automations** | | |
| [`list_automations`](docs/tools/list_automations.md) | My automation workflows | [open](https://estats.info/automations) |
| [`run_automation`](docs/tools/run_automation.md) | Run an automation workflow | [open](https://estats.info/automations) |
| [`get_automation_run`](docs/tools/get_automation_run.md) | Automation run status | [open](https://estats.info/automations) |
| **Account** | | |
| [`get_usage`](docs/tools/get_usage.md) | Plan and remaining limits | [open](https://estats.info/pricing) |

## Guides

Learn the Etsy side of each tool on the [eStats guides](https://estats.info/guides):
[Etsy SEO](https://estats.info/guides/etsy-seo-guide) ·
[Etsy tags](https://estats.info/guides/etsy-tags-guide) ·
[Etsy titles](https://estats.info/guides/etsy-title-guide) ·
[Keyword research](https://estats.info/guides/etsy-keyword-research) ·
[Pricing](https://estats.info/guides/etsy-pricing-guide) ·
[Finding products to sell](https://estats.info/guides/find-products-to-sell-on-etsy) ·
[Seasonal calendar](https://estats.info/guides/etsy-seasonal-calendar) ·
[AI research agent](https://estats.info/guides/ai-research-agent) ·
[Image generation](https://estats.info/guides/image-generation) ·
[SynthID removal](https://estats.info/guides/synthid-removal) ·
[Automations](https://estats.info/guides/automations) ·
[Integrations](https://estats.info/guides/automation-integrations)

## Links

- Website: [estats.info](https://estats.info)
- Developer page: [estats.info/developers](https://estats.info/developers)
- API keys: [estats.info/api-keys](https://estats.info/api-keys) (sign in)
- API & MCP usage analytics: [estats.info/api-analytics](https://estats.info/api-analytics) (sign in)
- OpenAPI: [estats.info/openapi.json](https://estats.info/openapi.json)
- Support: [estats.info/contact](https://estats.info/contact)

## License

The documentation and example code in this repository are released under the [MIT License](LICENSE).
Use of the eStats service is subject to the [Terms of Service](https://estats.info/terms).
