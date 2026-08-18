# Lead Generation Tool

Finds prospective website clients: local businesses in a given category and
location that show up on Google Maps, flagged by whether they already have a
website listed. Businesses with no website are the best leads for selling a
new site.

This tool is **not** part of the ui-ux-pro-max skill itself — it's a
standalone script for the repo owner's own use, kept out of the skill's
`src/`/`cli/assets` sync so it never ships to skill users.

Uses the [Apify](https://apify.com) platform's Google Maps Scraper actor
(`compass/crawler-google-places`).

## Setup

1. Get an API token from your Apify account: https://console.apify.com/settings/integrations
2. Set it as an environment variable (never commit it):
   ```bash
   export APIFY_API_TOKEN="your-apify-token"
   ```
   Or copy `.env.example` to `.env` and fill it in, then `export $(cat .env | xargs)` before running.

## Usage

```bash
python3 tools/leadgen/find_leads.py --query "dentists" --location "Austin, TX" -n 50
python3 tools/leadgen/find_leads.py --query "roofers" --location "Denver, CO" --no-website-only -o roofers.csv
```

Flags:
- `--query` — business category/search term (required)
- `--location` — city/region to search (required)
- `-n, --max-results` — max places to fetch, default 50
- `--no-website-only` — keep only businesses with no listed website
- `-o, --output` — output CSV path, default `leads.csv`

Output CSV columns: `name, category, has_website, website, phone, address,
rating, reviews_count, google_maps_url`.

No external Python packages required — the script uses only the standard
library (`urllib`).
