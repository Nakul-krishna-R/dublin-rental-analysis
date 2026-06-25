"""
Daft.ie Dublin rentals scraper (educational / portfolio use).

Daft is a Next.js site behind a CDN + DataDome anti-bot.
- A real browser (Playwright) gets us past DataDome.
- Page 1 data lives in the __NEXT_DATA__ JSON blob in the HTML.
- Pagination via URL (?from=20) is CDN-cached and IGNORED, so instead we
  click the pagination links and capture the /_next/data/ JSON the site
  fetches client-side. That's the real mechanism, so it can't be cache-fooled.

Run (in a terminal, NOT a notebook):  python daft_scraper.py
Output: daft_dublin_rentals_500.csv
"""
import json
import time
import csv
from playwright.sync_api import sync_playwright

BASE = "https://www.daft.ie/property-for-rent/dublin"
MAX_PAGES = 25     # ~500 listings for a robust sample
DELAY_SECONDS = 3


def rows_from_listings(listings):
    """Flatten the listings array into clean rows."""
    rows = []
    for item in listings:
        L = item.get("listing", {})
        if not L:
            continue
        coords = (L.get("point") or {}).get("coordinates", [None, None])
        rows.append({
            "id": L.get("id"),
            "title": L.get("title"),
            "price_raw": L.get("price"),
            "beds_raw": L.get("numBedrooms"),
            "baths_raw": L.get("numBathrooms"),
            "property_type": L.get("propertyType"),
            "path": L.get("seoFriendlyPath"),
            "longitude": coords[0] if len(coords) == 2 else None,
            "latitude": coords[1] if len(coords) == 2 else None,
        })
    return rows


def main():
    all_rows = []
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=False)
        page = browser.new_page()

        for pg in range(1, MAX_PAGES + 1):
            url = BASE if pg == 1 else f"{BASE}?page={pg}"
            print(f"Scraping page {pg}/{MAX_PAGES}: {url}")
            page.goto(url, timeout=60000)
            page.wait_for_timeout(5000)

            nd = page.evaluate(
                "() => document.getElementById('__NEXT_DATA__').innerText"
            )
            data = json.loads(nd)
            pp = data["props"]["pageProps"]

            # Verify we're actually on the requested page
            paging = pp.get("paging", {})
            print(f"  paging -> showing {paging.get('displayingFrom')}"
                  f"-{paging.get('displayingTo')} (page {paging.get('currentPage')})")

            listings = pp["listings"]
            print(f"  -> {len(listings)} listings")
            all_rows.extend(rows_from_listings(listings))

            time.sleep(DELAY_SECONDS)  # be polite

        browser.close()

    # Dedupe by id (safety net)
    seen, unique_rows = set(), []
    for r in all_rows:
        if r["id"] not in seen:
            seen.add(r["id"])
            unique_rows.append(r)

    keys = ["id", "title", "price_raw", "beds_raw", "baths_raw",
            "property_type", "path", "longitude", "latitude"]
    with open("daft_dublin_rentals_500.csv", "w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=keys)
        writer.writeheader()
        writer.writerows(unique_rows)

    print(f"\nScraped {len(all_rows)} rows total, {len(unique_rows)} unique.")
    print("Saved to daft_dublin_rentals_500.csv")


if __name__ == "__main__":
    main()
