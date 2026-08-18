#!/usr/bin/env python3
"""Find website-sales leads via Apify's Google Maps Scraper actor.

Searches Google Maps for businesses in a category/location and writes them
to a CSV, flagging which ones have no listed website (the best leads for
selling a new site).

Setup:
    export APIFY_API_TOKEN="your-apify-token"

Usage:
    python3 find_leads.py --query "dentists" --location "Austin, TX" -n 50
    python3 find_leads.py --query "roofers" --location "Denver, CO" --no-website-only -o roofers.csv
"""

import argparse
import csv
import json
import os
import sys
import urllib.error
import urllib.request

ACTOR_ID = "compass~crawler-google-places"
RUN_SYNC_URL = f"https://api.apify.com/v2/acts/{ACTOR_ID}/run-sync-get-dataset-items"

FIELDS = [
    "name",
    "category",
    "has_website",
    "website",
    "phone",
    "address",
    "rating",
    "reviews_count",
    "google_maps_url",
]


def run_search(token, query, location, max_results):
    payload = {
        "searchStringsArray": [query],
        "locationQuery": location,
        "maxCrawledPlacesPerSearch": max_results,
        "language": "en",
        "skipClosedPlaces": True,
    }
    url = f"{RUN_SYNC_URL}?token={token}"
    req = urllib.request.Request(
        url,
        data=json.dumps(payload).encode("utf-8"),
        headers={"Content-Type": "application/json"},
        method="POST",
    )
    try:
        with urllib.request.urlopen(req, timeout=300) as resp:
            return json.loads(resp.read().decode("utf-8"))
    except urllib.error.HTTPError as e:
        body = e.read().decode("utf-8", errors="replace")
        raise SystemExit(f"Apify API error {e.code}: {body}")


def to_row(item):
    website = (item.get("website") or "").strip()
    return {
        "name": item.get("title", ""),
        "category": item.get("categoryName", ""),
        "has_website": "no" if not website else "yes",
        "website": website,
        "phone": item.get("phone", ""),
        "address": item.get("address", ""),
        "rating": item.get("totalScore", ""),
        "reviews_count": item.get("reviewsCount", ""),
        "google_maps_url": item.get("url", ""),
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("--query", required=True, help='Business category/search term, e.g. "dentists"')
    parser.add_argument("--location", required=True, help='Location, e.g. "Austin, TX"')
    parser.add_argument("-n", "--max-results", type=int, default=50, help="Max places to fetch (default: 50)")
    parser.add_argument("--no-website-only", action="store_true", help="Keep only businesses with no listed website")
    parser.add_argument("-o", "--output", default="leads.csv", help="Output CSV path (default: leads.csv)")
    args = parser.parse_args()

    token = os.environ.get("APIFY_API_TOKEN")
    if not token:
        sys.exit("APIFY_API_TOKEN is not set. Run: export APIFY_API_TOKEN=your-token")

    items = run_search(token, args.query, args.location, args.max_results)
    rows = [to_row(item) for item in items]
    if args.no_website_only:
        rows = [r for r in rows if r["has_website"] == "no"]

    with open(args.output, "w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=FIELDS)
        writer.writeheader()
        writer.writerows(rows)

    no_site_count = sum(1 for r in rows if r["has_website"] == "no")
    print(f"Wrote {len(rows)} leads to {args.output} ({no_site_count} with no website)")


if __name__ == "__main__":
    main()
