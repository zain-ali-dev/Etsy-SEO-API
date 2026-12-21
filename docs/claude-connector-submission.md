# Claude MCP connector submission: Etsy SEO by eStats

Copy each field into the connector submission form.

## Basics

| Field | Value |
|---|---|
| Name | Etsy SEO by eStats |
| Publisher | eStats |
| Tagline | Etsy keyword, shop and listing research |
| Server URL | `https://estats.info/mcp/directory` |
| Transport | Streamable HTTP |
| Category | Productivity / E-commerce |
| Website | https://estats.info |
| Documentation | https://estats.info/developers |
| Privacy policy | https://estats.info/privacy |
| Terms of service | https://estats.info/terms |
| Logo | [`plugins/etsy-seo-api/.claude-plugin/icon.png`](../plugins/etsy-seo-api/.claude-plugin/icon.png) (1024×1024 PNG) |

## Authentication

OAuth 2.1 with PKCE (S256) and dynamic client registration. Users click **Sign in with eStats**, then **Allow**.

| Field | Value |
|---|---|
| Authorization URL | `https://estats.info/oauth/authorize` |
| Token URL | `https://estats.info/oauth/token` |
| Registration URL | `https://estats.info/oauth/register` |
| Revocation URL | `https://estats.info/oauth/revoke` |
| Scope | `mcp` |
| Client ID / secret | none: Claude registers itself |
| Protected resource metadata | `https://estats.info/.well-known/oauth-protected-resource/mcp/directory` |
| Authorization server metadata | `https://estats.info/.well-known/oauth-authorization-server` |

## Description

Etsy SEO by eStats gives Claude live Etsy market data and listing SEO tools. Ask in plain words and Claude
researches keywords (search volume, competition, trends and opportunity scores), checks which listings rank for a
search, analyzes any Etsy shop or listing (estimated sales, revenue, reviews and best sellers), finds competitor shops
and keyword gaps, tracks where your listings rank, and writes titles, descriptions, 13 tags and alt text for your
listings. It can also read your eStats workspace: saved shops, research reports, listing drafts, content calendar and
automations.

eStats is an independent tool for Etsy sellers. It is not made by or affiliated with Etsy, Inc.

## Example prompts

1. Research the Etsy keyword "personalized dog collar", find 5 low-competition variations, then write a title and 13 tags for my listing.
2. Analyze the Etsy shop ExampleShopName and tell me which listings make the most money.
3. What's trending on Etsy for Christmas right now? Give me the 10 keywords with the best opportunity score.
4. Where does my listing https://www.etsy.com/listing/1234567890 rank for "boho wall art"?
5. Which tags do the top shops selling ceramic mugs use that my shop doesn't?

## Tools

30 tools. "Writes" means the tool changes something in the user's eStats account. Most tools use the user's plan credits.

| Tool | What it does | Writes |
|---|---|---|
| `keyword_research` | Search volume, competition, trend and related keywords for an Etsy search phrase | no |
| `keyword_serp` | The listings that rank in Etsy search for a keyword, with price and performance signals | no |
| `keyword_ideas` | Related keyword ideas for a seed keyword with demand and competition | no |
| `trending_keywords` | Keywords trending on Etsy now, with growth and a 0-100 opportunity score | no |
| `find_opportunities` | Related keywords ranked by opportunity score | no |
| `keyword_gap` | Tags competitor shops use on their best sellers that your shop doesn't | no |
| `google_trends` | Google search interest for a keyword: direction, peak, regions, related searches | no |
| `erank_keyword` | Search volume, competition and trend from eRank (Etsy, Amazon or eBay) | no |
| `analyze_listing` | Title, tags, price, views, favorites, estimated sales and SEO details of a listing | no |
| `analyze_shop` | Sales, revenue estimates, reviews and top listings of a shop | no |
| `find_competitor_shops` | Leading Etsy shops for a search phrase | no |
| `product_research` | Best-selling listings for a product idea or niche | no |
| `shop_finder_ideas` | Etsy shops filtered by sales, reviews and shop age | no |
| `check_rank` | Where a listing ranks in Etsy search for a keyword (top 150); starts tracking the pair if needed | yes |
| `list_rank_tracking` | The user's tracked listing and keyword pairs with position history | no |
| `generate_tags` | Up to 13 Etsy tags for a product idea or listing | no |
| `generate_seo_meta` | Title, alternate titles, description, meta description and 13 tags with a score | no |
| `image_to_seo` | An Etsy SEO pack (title, tags, description, alt text, price, market data) from a product photo or listing | no |
| `generate_alt_text` | SEO alt text for a product photo | no |
| `remove_background` | Cuts the product out of the user's own photo and returns a transparent PNG | no |
| `ask_research_assistant` | Ask ARIA, the eStats Etsy research agent | no |
| `list_my_shops` | The shops the user saved in My Shop | no |
| `list_calendar` | Items in the user's content calendar | no |
| `add_calendar_item` | Adds a task, launch, promotion or event to the user's content calendar | yes |
| `list_saved_listings` | Listing drafts the user saved | no |
| `list_reports` | The user's saved research reports | no |
| `list_automations` | The user's automation workflows | no |
| `run_automation` | Starts a saved workflow (uses one automation run) | yes |
| `get_automation_run` | Status and output of an automation run | no |
| `get_usage` | The user's plan and remaining uses of each tool | no |

Not offered on this endpoint: `generate_image`, `get_generated_images`, `remove_synthid` and `check_synthid_removal`.

## Test account for reviewers

Create an eStats account for the reviewers with enough credits for every tool, and give its sign-in in the form's
reviewer notes field, not in this file.
