#!/usr/bin/env bash
# eStats API with cURL. Needs curl (and jq for pretty output).
#
#   export ESTATS_API_KEY="est_..."
#   ./examples.sh
#
# Docs: https://estats.info/developers
set -euo pipefail

: "${ESTATS_API_KEY:?Set ESTATS_API_KEY to your eStats API key (est_...)}"
API="https://estats.info/api/v1/agent/tools"

# estats <tool> '<json body>'
estats() {
  local body="${2:-}"
  if [ -z "$body" ]; then body='{}'; fi
  curl -sS -X POST "$API/$1" \
    -H "Authorization: Bearer $ESTATS_API_KEY" \
    -H "Content-Type: application/json" \
    --max-time 120 \
    -d "$body"
}

pretty() { if command -v jq >/dev/null; then jq .; else cat; fi; }

echo "== Tools your key can use"
if command -v jq >/dev/null; then
  curl -sS "$API" -H "Authorization: Bearer $ESTATS_API_KEY" | jq -r '.tools[].function.name'
else
  curl -sS "$API" -H "Authorization: Bearer $ESTATS_API_KEY"; echo
fi

echo "== Keyword research"
estats keyword_research '{"keyword": "personalized necklace"}' | pretty

echo "== 13 Etsy tags"
estats generate_tags '{"product": "handmade ceramic coffee mug"}' | pretty

echo "== Trending keywords"
estats trending_keywords '{"contains": "christmas", "limit": 10}' | pretty

echo "== Remove SynthID from a local image (base64)"
# estats remove_synthid "{\"image_base64\": \"$(base64 < photo.png | tr -d '\n')\"}" | pretty

echo "== Usage left"
estats get_usage | pretty
