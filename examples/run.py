"""Minimal example: run the jobs-lu-jobs-scraper Actor on the Apify API and print five job postings.

Usage: APIFY_TOKEN=... python run.py   (pip install requests)
"""
import os
import sys

import requests

token = os.environ.get("APIFY_TOKEN")
if not token:
    sys.exit("Set the APIFY_TOKEN environment variable first.")

API = "https://api.apify.com/v2"
ACTOR = "bibian~jobs-lu-jobs-scraper"  # the API writes owner~name
HEADERS = {"Authorization": f"Bearer {token}"}

# Titles carry French and German letters (é, è, ü, ä, ö) that the Windows console code page may not print: write UTF-8.
sys.stdout.reconfigure(encoding="utf-8")

# IT and programming jobs located in Luxembourg, with the full text of each posting (the Actor opens the page of each one). Ten postings keep this test short and cheap: raise maxItems for a real export.
run_input = {
    "categories": ["it_programming"],
    "regions": ["luxembourg"],
    "maxItems": 10,
}


def api(path, **kwargs):
    response = requests.request(headers=HEADERS, url=f"{API}{path}", timeout=90, **kwargs)
    response.raise_for_status()
    return response.json()


# 1024 MB is plenty: the Actor opens no browser. Each GB of run memory is one start event.
run = api(f"/acts/{ACTOR}/runs?memory=1024", method="POST", json=run_input)["data"]
print(f"Run {run['id']} started")

# The API holds each of these requests for up to 60 seconds while the run is going.
while run["status"] not in ("SUCCEEDED", "FAILED", "ABORTED", "TIMED-OUT"):
    run = api(f"/actor-runs/{run['id']}?waitForFinish=60", method="GET")["data"]
if run["status"] != "SUCCEEDED":
    sys.exit(f"Run {run['id']} ended with status {run['status']}")

jobs = api(f"/datasets/{run['defaultDatasetId']}/items?clean=true&limit=5", method="GET")
print(f"{len(jobs)} job postings")
for job in jobs:
    # The salary is a number only when the employer's payment line states a figure; it stays None otherwise ("Not communicated", "selon experience"...).
    if job.get("salaryMin"):
        pay = f"{job['salaryMin']}-{job.get('salaryMax') or '?'} {job.get('salaryCurrency')}/{job.get('salaryPeriod')}"
    else:
        pay = "pay not stated"
    posted = (job.get("datePosted") or "date not stated")[:10]
    print(f"{job['title']} | {job.get('companyName') or 'employer hidden'} | {job.get('locationLabel') or 'place not stated'} | {job.get('employmentType')} | {pay} | updated {posted}")
