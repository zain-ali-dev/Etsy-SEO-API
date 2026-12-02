"""Keyword research report: volume and competition, top-ranking listings, ideas, and ready tags.

    pip install -r requirements.txt
    export ESTATS_API_KEY="est_..."
    python keyword_report.py "personalized necklace"
"""
import json
import sys

from estats_client import Estats, EstatsError

keyword = " ".join(sys.argv[1:]) or "personalized necklace"
estats = Estats()


def show(title, value):
    print(f"\n=== {title} ===")
    print(json.dumps(value, indent=2, ensure_ascii=False)[:2000])


try:
    show(f"Keyword research: {keyword}", estats.run("keyword_research", keyword=keyword))
    show("What ranks on Etsy now", estats.run("keyword_serp", keyword=keyword))
    show("Keyword ideas", estats.run("keyword_ideas", keyword=keyword, match_type="broad"))
    show("Opportunities", estats.run("find_opportunities", seed=keyword))
    show("13 tags", estats.run("generate_tags", product=keyword))
    show("Usage left", estats.run("get_usage"))
except EstatsError as exc:
    print(f"eStats error ({exc.status} {exc.code}): {exc.message}")
    sys.exit(1)
