# Dublin Rental Market Analysis — Official Rents vs Live Asking Prices (2007–2025)

Analysing how Dublin rents have evolved over 18 years, and measuring the gap between
**official registered rents** and **what a new mover actually pays today** — the
"newcomer premium." Built with Python, SQL, and Power BI.

![Dashboard](dashboard.png)

---

## The business question

Dublin employers consistently cite housing costs as a barrier to attracting and relocating
talent. But the official rent figures most people quote (the RTB Rent Index) report the
*average registered rent* — which is diluted by long-term tenants on older, below-market
rents. So they understate what someone moving to Dublin **today** actually faces.

This project answers two questions:
1. **How have Dublin rents changed since 2007, and where is the best value?**
2. **How much more do new movers pay than the official average — and where is that gap widest?**

The intended audience is an **HR / talent team** setting salary bands and relocation budgets.

---

## Data sources

| Source | What | How obtained |
|---|---|---|
| **RTB Rent Index (RIQ02)** via CSO PxStat | Official average monthly rents by area, bedroom count, property type, quarter (2007–2025) | Downloaded from [data.cso.ie](https://data.cso.ie) |
| **Daft.ie live listings** | ~500 current Dublin rental listings (price, address, beds, type) | Scraped with Playwright (see ethics note below) |

---

## Tools & skills demonstrated

- **Python (pandas):** data cleaning, transformation, exploratory analysis
- **Web scraping (Playwright):** automated a real browser to collect live listings from a
  JavaScript site protected by anti-bot defences; parsed the embedded Next.js JSON
- **SQL (SQLite):** aggregation, filtering, **window functions** (`LAG` for year-on-year
  change), **CTEs**, and a **join across two different data sources**
- **Power BI:** interactive dashboard with KPI cards, slicer, data model relationships,
  and conditional formatting

---

## Project structure

```
.
├── notebook.ipynb                    # Part 1 (RTB analysis) + Part 2 (comparison), Python + SQL
├── daft_scraper.py                   # Part 2 — Playwright scraper for Daft.ie listings
├── Dublin_Rental_Dashboard.pbix      # Part 3 — Power BI dashboard
├── data/
│   ├── RIQ02.csv                     # RTB official data (Dublin)
│   └── daft_dublin_rentals_500.csv   # scraped live listings
└── dashboard.png                     # dashboard screenshot
```

---

## Key findings

**Part 1 — Official rent trends (RTB data):**
- Rents fell ~23% during the 2008–2011 financial crisis (€1,313 → €1,007), then climbed
  almost continuously to **€2,139 by 2025** — **+63% since 2007** (+112% above the 2011 low).
- Growth is **decelerating**: +5.7% (2024) → +4.6% (2025).
- Huge spread within the city: Foxrock (€3,476) costs **€1,868/month more** than Cabra (€1,608).
- Cost per bedroom is **non-linear** — sharing a 2-bed saves each person ~35%.

**Part 2 — The newcomer premium (live Daft vs official RTB):**
- In **17 of 18** well-sampled postcodes, live asking rents sit **above** the official
  registered average.
- The premium is **largest in high-demand central/southside postcodes** (Dublin 2 +45%,
  Dublin 6 +36%, Dublin 4 +33% on 52 listings) and **smallest in outer postcodes**
  (Dublin 7 +2%, Dublin 24 +3%).
- **Average newcomer premium across Dublin: ~+21%.**

**Implication for HR:** budgeting a relocating hire's housing allowance off the published
average will *under-fund* them — especially for central/southside postcodes, where they
should plan for 25–45% above the headline RTB figure.

---

## Limitations (stated honestly)

- Daft prices are **"from" / starting prices** for build-to-rent developments, which
  dominate the listings — not a random sample of all rentals.
- ~500 listings is a **snapshot in time**, not a longitudinal sample.
- The postcode join drops listings without a numbered Dublin postcode (e.g. some
  "Co. Dublin" suburbs).
- This is a **reproducible pipeline and proof-of-concept**; a definitive study would scrape
  more listings over time and include non-PRS rentals.

---

## How to reproduce

```bash
pip install pandas matplotlib playwright
playwright install chromium

# 1. Scrape live Daft listings (opens a real browser; scrapes politely with delays)
python daft_scraper.py

# 2. Open notebook.ipynb and run all cells (loads RTB data, runs the SQL analysis)
```

---

## A note on the scraping

The Daft.ie data was collected for **educational, non-commercial portfolio purposes only**,
at **low volume** (~500 listings) with **delays between requests** to avoid burdening the
site. No personal data (landlord names, contact details) was collected — only property
facts (price, area, bedrooms). The data is a point-in-time snapshot and is not republished
or resold.
