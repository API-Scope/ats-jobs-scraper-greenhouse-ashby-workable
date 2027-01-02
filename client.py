#!/usr/bin/env python3
"""Zero-dependency Python client for Career Site & ATS Jobs API (9 US/EU portals, 487K+ live jobs).

Usage:
    export APIFY_TOKEN="apify_api_..."
    python client.py --mode jobs --query "python" --countries US,DE --workplace remote --min-salary 140000
"""

from __future__ import annotations

import argparse
import json
import os
import urllib.request
from typing import Any

ACTOR_ID = "api_scope~career-site-ats-jobs-api"
STANDBY_URL = "https://api.apify.com/v2/acts/api_scope~career-site-ats-jobs-api/run-sync-get-dataset-items"


def search_ats_jobs(
    token: str,
    mode: str = "jobs",
    query: str = "engineer",
    countries: list[str] | None = None,
    workplace_type: str = "",
    providers: list[str] | None = None,
    min_salary_usd: int = 0,
    only_with_salary: bool = False,
    only_with_email: bool = False,
    only_running_google_ads: bool = False,
    posted_within_days: int = 0,
    limit: int = 50,
    only_new: bool = False,
    state_key: str = "default",
    use_standby: bool = True,
) -> list[dict[str, Any]]:
    payload = {
        "mode": mode,
        "query": query,
        "countries": countries or [],
        "workplace_type": workplace_type,
        "providers": providers or [],
        "min_salary_usd": min_salary_usd,
        "only_with_salary": only_with_salary,
        "only_with_email": only_with_email,
        "only_running_google_ads": only_running_google_ads,
        "posted_within_days": posted_within_days,
        "limit": limit,
        "only_new": only_new,
        "state_key": state_key,
    }
    if use_standby:
        req = urllib.request.Request(
            STANDBY_URL,
            data=json.dumps(payload).encode("utf-8"),
            headers={"Authorization": f"Bearer {token}", "Content-Type": "application/json"},
            method="POST",
        )
        with urllib.request.urlopen(req, timeout=120) as resp:
            data = json.loads(resp.read().decode("utf-8"))
            return data if isinstance(data, list) else (data.get("items") or [])

    url = f"https://api.apify.com/v2/acts/{ACTOR_ID}/run-sync-get-dataset-items?token={token}"
    req = urllib.request.Request(
        url,
        data=json.dumps(payload).encode("utf-8"),
        headers={"Content-Type": "application/json"},
        method="POST",
    )
    with urllib.request.urlopen(req, timeout=180) as resp:
        return json.loads(resp.read().decode("utf-8"))


def main() -> None:
    ap = argparse.ArgumentParser(description="Search 487K+ live ATS jobs or hiring-company B2B leads across 9 portals.")
    ap.add_argument("--mode", default="jobs", choices=["jobs", "hiring_companies"])
    ap.add_argument("--query", default="engineer")
    ap.add_argument("--countries", default="", help="Comma-separated ISO-2 codes")
    ap.add_argument("--workplace", default="", choices=["", "remote", "hybrid", "onsite"])
    ap.add_argument("--providers", default="", help="greenhouse,ashby,lever,workable,recruitee,smartrecruiters,personio,teamtailor,bamboohr")
    ap.add_argument("--min-salary", type=int, default=0)
    ap.add_argument("--only-salary", action="store_true")
    ap.add_argument("--only-email", action="store_true")
    ap.add_argument("--running-ads", action="store_true")
    ap.add_argument("--days", type=int, default=0, help="Posted within last N days")
    ap.add_argument("--limit", type=int, default=25)
    ap.add_argument("--only-new", action="store_true")
    ap.add_argument("--batch", action="store_true")
    args = ap.parse_args()

    token = os.environ.get("APIFY_TOKEN", "").strip()
    if not token:
        raise SystemExit("Set APIFY_TOKEN first (free trial at https://apify.com/api_scope/career-site-ats-jobs-api)")

    split = lambda s: [x.strip() for x in s.split(",") if x.strip()]
    rows = search_ats_jobs(
        token=token,
        mode=args.mode,
        query=args.query,
        countries=split(args.countries),
        workplace_type=args.workplace,
        providers=split(args.providers),
        min_salary_usd=args.min_salary,
        only_with_salary=args.only_salary,
        only_with_email=args.only_email,
        only_running_google_ads=args.running_ads,
        posted_within_days=args.days,
        limit=args.limit,
        only_new=args.only_new,
        use_standby=not args.batch,
    )
    print(json.dumps(rows, indent=2, ensure_ascii=False))


if __name__ == "__main__":
    main()
