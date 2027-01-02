![Unified 9-Portal ATS Jobs API — 487,000+ Live Postings](https://raw.githubusercontent.com/API-Scope/API-Scope/main/banner-ats-jobs.png)

<p align="center">
  <a href="https://apify.com/api_scope/career-site-ats-jobs-api"><img src="https://img.shields.io/badge/Try_Free_(3,333_Rows/mo)-Apify_Store-6366F1?style=for-the-badge" alt="Free Trial"/></a>
  <img src="https://img.shields.io/badge/Live_Jobs-487,121+-4F46E5?style=for-the-badge" alt="Live Jobs"/>
  <img src="https://img.shields.io/badge/ATS_Portals-9_(US_+_EU)-10B981?style=for-the-badge" alt="9 Portals"/>
  <img src="https://img.shields.io/badge/MCP-Ready-8B5CF6?style=for-the-badge" alt="MCP"/>
</p>

Search **487,121+ live, pre-indexed job postings** across **26,949+ employer career boards** and **9 major US & European ATS portals** (**Greenhouse US/EU, Ashby, Lever US/EU, Workable, Recruitee, SmartRecruiters, Personio `.de`/`.com`, Teamtailor & BambooHR**) — or switch to **`hiring_companies` mode** for B2B outbound leads enriched with MX-verified emails & active Google Ads.

> **Live Free Trial:** Export **3,333 jobs or hiring-company leads/month free** on Apify's `$5` credit (`$1.50/1K` Free tier; `$0.00` on empty runs) — [open on Apify Store →](https://apify.com/api_scope/career-site-ats-jobs-api).

---

## 📊 2027 Benchmark: 9-Portal Distribution & USD Salaries (`487,121` Jobs)

![Live ATS Job Distribution Across 9 Major Portals](https://raw.githubusercontent.com/API-Scope/API-Scope/main/chart-ats-2027.png)

- **61,510 active roles (`12.6%`)** disclose normalized annual USD salaries (`$76K–$92K` Junior → `$113K–$146K` Senior → `$143K–$197K` Lead/Mgr → `$183K–$250K` Director → `$213K–$247K` Executive).
- **14.9% (`72,768` postings)** are fully remote; **6.0%** (`29,205`) are hybrid.
- Closed roles are automatically reconciled out so downstream job boards never serve dead apply links.

---

## 30-Second Quickstart (Python CLI)

```bash
git clone https://github.com/API-Scope/ats-jobs-scraper-greenhouse-ashby-workable.git
cd ats-jobs-scraper-greenhouse-ashby-workable
export APIFY_TOKEN="apify_api_YOUR_FREE_TOKEN"

# Remote Senior/Mid Python roles with $140K+ USD salary
python client.py --mode jobs --query python --countries US,DE,GB --workplace remote --min-salary 140000 --only-salary

# B2B Hiring-Intent Leads: companies hiring sales reps w/ MX email & Google Ads
python client.py --mode hiring_companies --query "account executive" --days 14 --only-email --running-ads

# EU & mid-market ATS portals (Workable, Personio, Recruitee)
python client.py --providers workable,personio,recruitee --limit 50
```

---

## Python Library & `cURL`

```python
from client import search_ats_jobs

companies = search_ats_jobs(
    token="apify_api_YOUR_FREE_TOKEN",
    mode="hiring_companies",
    query="engineer",
    posted_within_days=14,
    only_with_email=True,
    only_new=True,
    limit=100,
)
for c in companies:
    print(c["companyName"], c["matchedJobsCount"], c["primaryEmail"], c["runsGoogleAds"])
```

```bash
curl -X POST "https://api.apify.com/v2/acts/api_scope~career-site-ats-jobs-api/run-sync-get-dataset-items" \
  -H "Authorization: Bearer $APIFY_TOKEN" \
  -H "Content-Type: application/json" \
  -d '{"mode":"jobs","query":"engineer","countries":["US","DE"],"workplace_type":"remote","limit":25}'
```

---

## Sample Output

```json
{
  "jobUid": "ashby:linear:5e7b2f91",
  "provider": "ashby",
  "companyName": "Linear",
  "companyDomain": "linear.app",
  "title": "Senior Fullstack Engineer",
  "workplaceType": "remote",
  "countryCode": "US",
  "salaryAnnualUsdMin": 180000,
  "salaryAnnualUsdMax": 240000,
  "tags": ["typescript", "react", "sql", "saas"],
  "companyEmail": "hello@linear.app",
  "companyRunsGoogleAds": true,
  "applyUrl": "https://jobs.ashbyhq.com/linear/5e7b2f91"
}
```

---

## 1-Click Presets & MCP Config
- [Greenhouse, Ashby & Lever Jobs (With Salaries)](https://apify.com/api_scope/career-site-ats-jobs-api/greenhouse-ashby-lever-jobs-scraper)
- [Workable, Personio & Recruitee Jobs (US + EU)](https://apify.com/api_scope/career-site-ats-jobs-api/workable-personio-eu-ats-jobs-scraper)
- [Hiring Companies B2B Leads (Emails & Google Ads)](https://apify.com/api_scope/career-site-ats-jobs-api/hiring-companies-b2b-leads-finder)

```json
{
  "mcpServers": {
    "ats-jobs-api": {
      "command": "npx",
      "args": ["-y", "@apify/actors-mcp-server", "--actors", "api_scope/career-site-ats-jobs-api"],
      "env": { "APIFY_TOKEN": "YOUR_APIFY_TOKEN" }
    }
  }
}
```

Explore the full **[API Scope Intelligence Suite →](https://github.com/API-Scope)** · **[DEV.to Articles →](https://dev.to/api-scope)**
