# Tool reference

All 34 eStats tools. Each works the same over the REST API (`POST https://estats.info/api/v1/agent/tools/<tool>`) and over MCP (`https://estats.info/mcp`).
Each page lists the parameters, the response, and examples in cURL, Python, JavaScript, PHP and MCP.

## Keyword research

| Tool | What it does | Web app | Guide |
|---|---|---|---|
| [`keyword_research`](keyword_research.md) | Search volume, competition, trend, and related keywords for an Etsy search phrase. | [/keyword-explorer](https://estats.info/keyword-explorer) | [guide](https://estats.info/guides/keyword-explorer) |
| [`keyword_serp`](keyword_serp.md) | The listings that currently rank in Etsy search for a keyword, with price and performance signals. | [/serp-analyzer](https://estats.info/serp-analyzer) | [guide](https://estats.info/guides/serp-analyzer) |
| [`keyword_ideas`](keyword_ideas.md) | Related keyword ideas for a seed keyword with demand and competition data. | [/keyword-ideas](https://estats.info/keyword-ideas) | [guide](https://estats.info/guides/keyword-ideas) |
| [`trending_keywords`](trending_keywords.md) | Keywords trending on Etsy now, with monthly searches, growth, competition, and a 0-100 opportunity score. | [/trending-now](https://estats.info/trending-now) | [guide](https://estats.info/guides/trending-now) |
| [`find_opportunities`](find_opportunities.md) | Keywords related to a seed keyword, ranked by a 0-100 opportunity score (demand vs competition and growth). | [/opportunity-finder](https://estats.info/opportunity-finder) | [guide](https://estats.info/guides/opportunity-finder) |
| [`keyword_gap`](keyword_gap.md) | Tags competitor shops use on their best sellers that your shop doesn't, ranked by demand. | [/keyword-gap](https://estats.info/keyword-gap) | [guide](https://estats.info/guides/keyword-gap) |
| [`google_trends`](google_trends.md) | Google search interest for a keyword: direction (rising/falling), peak, top regions, related and rising searches. | — | [guide](https://estats.info/guides/etsy-keyword-research) |
| [`erank_keyword`](erank_keyword.md) | Search volume, competition, and trend for a keyword from eRank (Etsy, Amazon, or eBay). | [/erank](https://estats.info/erank) | [guide](https://estats.info/guides/etsy-keyword-research) |

## Listings & shops

| Tool | What it does | Web app | Guide |
|---|---|---|---|
| [`analyze_listing`](analyze_listing.md) | Title, tags, price, views, favorites, estimated sales, and SEO details for one Etsy listing. | [/listing-analyzer](https://estats.info/listing-analyzer) | [guide](https://estats.info/guides/listing-analyzer) |
| [`analyze_shop`](analyze_shop.md) | Sales, revenue estimates, reviews, and top listings for an Etsy shop. | [/shop-analyzer](https://estats.info/shop-analyzer) | [guide](https://estats.info/guides/shop-analyzer) |
| [`find_competitor_shops`](find_competitor_shops.md) | Leading Etsy shops for a search phrase, sortable by sales, reviews, or revenue. | [/competitor-shops](https://estats.info/competitor-shops) | [guide](https://estats.info/guides/competitor-shops) |
| [`product_research`](product_research.md) | Best-selling Etsy listings for a product idea or niche described in plain words (e.g. | [/product-research](https://estats.info/product-research) | [guide](https://estats.info/guides/product-research) |
| [`shop_finder_ideas`](shop_finder_ideas.md) | Etsy shops filtered by sales, reviews, and shop age, e.g. | [/shop-finder-ideas](https://estats.info/shop-finder-ideas) | [guide](https://estats.info/guides/shop-finder-ideas) |
| [`check_rank`](check_rank.md) | Where a listing ranks in Etsy search for a keyword (top 150 results). | [/rank-tracker](https://estats.info/rank-tracker) | [guide](https://estats.info/guides/rank-tracker) |
| [`list_rank_tracking`](list_rank_tracking.md) | The user's tracked listing/keyword pairs with current Etsy search position and history. | [/rank-tracker](https://estats.info/rank-tracker) | [guide](https://estats.info/guides/rank-tracker) |

## Listing SEO & copy

| Tool | What it does | Web app | Guide |
|---|---|---|---|
| [`generate_tags`](generate_tags.md) | Up to 13 Etsy tags (20 characters max each) for a product idea, brief, or existing listing URL. | [/tags-generator](https://estats.info/tags-generator) | [guide](https://estats.info/guides/tags-generator) |
| [`generate_seo_meta`](generate_seo_meta.md) | Write a full SEO set (title, alternate titles, description, meta description, 13 tags) with a score. | [/seo-meta-generator](https://estats.info/seo-meta-generator) | [guide](https://estats.info/guides/seo-meta-generator) |
| [`image_to_seo`](image_to_seo.md) | Analyze a product photo (direct image URL) or an Etsy listing URL and return a full Etsy SEO pack: product type, title, description, 13 tags, alt text, category, materials, suggested price, keywords, and live market data (buyer searches, similar listings, top shops, price range). | [/image-to-seo](https://estats.info/image-to-seo) | [guide](https://estats.info/guides/image-to-seo) |
| [`generate_alt_text`](generate_alt_text.md) | SEO-friendly alt text (and optional tags) for a product photo. | [/alt-text-generator](https://estats.info/alt-text-generator) | [guide](https://estats.info/guides/alt-text-generator) |

## Images

| Tool | What it does | Web app | Guide |
|---|---|---|---|
| [`generate_image`](generate_image.md) | Create 1-4 AI product images from a prompt. | [/image-generation](https://estats.info/image-generation) | [guide](https://estats.info/guides/image-generation) |
| [`get_generated_images`](get_generated_images.md) | Status and download links of an image generation batch started with generate_image. | [/image-generation](https://estats.info/image-generation) | [guide](https://estats.info/guides/image-generation) |
| [`remove_synthid`](remove_synthid.md) | Remove the invisible SynthID AI watermark from an image, including images generated in this chat. | [/bulk-synthid-removal](https://estats.info/bulk-synthid-removal) | [guide](https://estats.info/guides/synthid-removal) |
| [`check_synthid_removal`](check_synthid_removal.md) | Status and download link of a SynthID removal started with remove_synthid. | [/bulk-synthid-removal](https://estats.info/bulk-synthid-removal) | [guide](https://estats.info/guides/synthid-removal) |
| [`remove_background`](remove_background.md) | Cut out the product from a photo and return a transparent PNG download link (valid 24 hours). | [/background-remover](https://estats.info/background-remover) | [guide](https://estats.info/guides/background-remover) |

## AI research assistant

| Tool | What it does | Web app | Guide |
|---|---|---|---|
| [`ask_research_assistant`](ask_research_assistant.md) | Ask ARIA, the eStats Etsy research agent. | [/ai-chat](https://estats.info/ai-chat) | [guide](https://estats.info/guides/ai-research-agent) |

## Your workspace

| Tool | What it does | Web app | Guide |
|---|---|---|---|
| [`list_my_shops`](list_my_shops.md) | The Etsy shops the user saved in My Shop. | [/my-shop](https://estats.info/my-shop) | [guide](https://estats.info/guides/my-shop) |
| [`list_calendar`](list_calendar.md) | Items in the user's content calendar (tasks, launches, promotions), optionally between two dates. | [/content-calendar](https://estats.info/content-calendar) | [guide](https://estats.info/guides/content-calendar) |
| [`add_calendar_item`](add_calendar_item.md) | Add a task, listing launch, promotion, restock, photoshoot, or event to the user's content calendar. | [/content-calendar](https://estats.info/content-calendar) | [guide](https://estats.info/guides/content-calendar) |
| [`list_saved_listings`](list_saved_listings.md) | Listing drafts the user saved in Listing Creator. | [/creator](https://estats.info/creator) | [guide](https://estats.info/guides/listing-creator) |
| [`list_reports`](list_reports.md) | The user's saved research reports (past keyword, shop, listing, and AI research). | [/reports](https://estats.info/reports) | [guide](https://estats.info/guides/reports) |

## Automations

| Tool | What it does | Web app | Guide |
|---|---|---|---|
| [`list_automations`](list_automations.md) | The user's automation workflows with schedule, last run, and remaining runs. | [/automations](https://estats.info/automations) | [guide](https://estats.info/guides/automations) |
| [`run_automation`](run_automation.md) | Start a saved workflow (uses one automation run). | [/automations](https://estats.info/automations) | [guide](https://estats.info/guides/automations) |
| [`get_automation_run`](get_automation_run.md) | Status, errors, and step outputs of an automation run. | [/automations](https://estats.info/automations) | [guide](https://estats.info/guides/automations) |

## Account

| Tool | What it does | Web app | Guide |
|---|---|---|---|
| [`get_usage`](get_usage.md) | The user's plan and how many uses of each tool remain. | [/pricing](https://estats.info/pricing) | — |
