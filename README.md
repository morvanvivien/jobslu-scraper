# How to Scrape Jobs.lu: Luxembourg Job Postings (Offres d'emploi, Stellenangebote) with Employer, Town, Contract, Hours, Salary Line and Full Text (Jobs.lu API)

> **Run it now, no code: [jobs-lu-jobs-scraper on the Apify Store](https://apify.com/bibian/jobs-lu-jobs-scraper)** &nbsp;|&nbsp; $0.002 per job posting ($2.00 per 1,000) &nbsp;|&nbsp; no login, no browser, no proxy to set up

Jobs.lu scraper: jobs in Luxembourg, offres d'emploi and Stellenangebote from jobs.lu with the employer, town, contract, working hours, the salary line and the full text, by keyword or URL, as JSON, CSV or Excel, with no login. [Jobs.lu](https://en.jobs.lu/Jobs.aspx) is a Luxembourg job board: according to the Actor's documentation it listed about 1,150 postings on 11 December 2026 (29 list pages of 40), from banks, fund administrators, retailers, industry, schools and recruitment agencies, in French, German, English and Luxembourgish, with the Belgian, French and German border areas. The site shows its postings as a searchable list, not as a file you can download. This guide shows how to export them as a clean dataset instead of writing a scraper: one row per posting with the employer and its jobs.lu page, the town, the sectors, the contract type and the working hours, the salary as numbers when the employer states one, the date, the employer's own application page when there is one, and the full text. It filters by keyword, town, category, area, contract type, working hours, employer or agency and date, or reads any search address copied from the site. It uses a free-to-try Apify Actor, from the console or from code, with nothing to configure.

Searches this page answers: Jobs.lu scraper, Jobs.lu API, jobs.lu scraper, Luxembourg jobs dataset, Luxembourg job postings data, offres d'emploi Luxembourg, Stellenangebote Luxemburg, how to scrape Jobs.lu, jobs in Luxembourg City data, cross-border jobs Luxembourg, IT jobs in Luxembourg, banking jobs in Luxembourg, monitor new Luxembourg jobs daily.

## What you get from the Jobs.lu scraper

- **Filter like on the site, or paste a search.** Type keywords (a job title, a skill or an employer: `data engineer`, `comptable`, `Cactus`) and a town (`Kirchberg`, `Esch-sur-Alzette`, `Bertrange`, `Luxembourg`), pick categories (the 41 of the site), areas, contract types, working hours or employers only, or paste the address of any search on jobs.lu (`https://en.jobs.lu/Jobs.aspx`, a category page such as `https://en.jobs.lu/it_programming_jobs.aspx`, in any language of the site). Several keywords in one run are read in turn and merged without duplicates. With nothing typed in, the run reads the newest postings of the whole site.
- **The salary as numbers, when the employer states it.** `salaryMin` and `salaryMax` are numbers with `salaryCurrency` and `salaryPeriod`, read from the free-text payment line (in French, German or English), and the line as the employer wrote it stays in `salaryText`. "Not communicated", "selon experience" and the like leave every salary field empty: nothing is estimated.
- **The full text, on by default.** With **Include full descriptions** the Actor opens the page of each posting and adds the text as plain text, the contract type, the working hours, the payment line, the sectors and the employer's own application page. It costs one more request per posting.
- **The cross-border view.** The site files its postings under Luxembourg, the Belgian province of Luxembourg, Lorraine, Saarland, Rheinland-Pfalz and abroad. `regions` on each row says which, and `country` says where the place is.
- **A daily watch that charges only for what is new.** Tick `onlyNew` and schedule the Actor: each run delivers, and bills, only the postings no earlier run of that search delivered.
- **No contact data.** Phone numbers, e-mail addresses and the names of contact persons are removed from the texts, an employer that is a private individual is left out, and the application form of the pages is never read. Only job postings are collected: never CVs or candidates.

Export the dataset as JSON, CSV or Excel, or read it through the Apify API. A real sample (the first five postings of a live run on 17 December 2026, 00:38 UTC, the long texts shortened to 300 characters, no personal data) is in [`sample-output.json`](sample-output.json). It comes from the input of `examples/run.js`: IT and programming jobs located in Luxembourg.

## Output fields

The unified job fields (the same names as the other job scrapers in this series, following schema.org `JobPosting`) come first; the jobs.lu fields come after them. The fields marked * need **Include full descriptions**.

| Field | What it is |
|---|---|
| `id`, `sourceId`, `source` | Stable identifier (`jobs.lu:<number>`), the number of the posting on the site, and `jobs.lu`; the same from one run to the next |
| `url`, `title` | The public page of the posting and its title as the employer wrote it |
| `companyName`, `confidentialCompany`, `companyUrl` | The employer as the site shows it and its page on jobs.lu (the page of the account that posted the advert: a recruitment agency or a group entity can differ from the name); `null` with `confidentialCompany: true` when the site hides the employer or its name reads like a private individual |
| `locationLabel`, `city`, `country` | The place as the site writes it (`Bertrange, Luxembourg`, `Kirchberg`, `Mamer (LU)`), the town, and `LU` or the country the place names for the postings abroad |
| `remote` | `remote` or `hybrid` when the title or the place says so, else `unknown`: the site has no remote flag |
| `employmentType`* | `full_time`, `part_time`, `contract`, `freelance`, `internship`, `apprenticeship`, `temporary` (Interim) or `unknown`, from the contract type and the hours |
| `contractTypes`*, `workingHours`* | The contract types and the hours as the site writes them (`["Permanent"]`, `["Full Time", "Part Time"]`) |
| `salaryMin`*, `salaryMax`*, `salaryCurrency`*, `salaryPeriod`*, `salaryBasis`*, `salaryText`* | Numbers read from the payment line when it states a figure, the period, `gross` or `net` when the text says so, and the line as the employer wrote it; all empty otherwise |
| `datePosted` | The date the site shows: "Last updated" on the page, or the date of the list. The site sorts by it, and an employer who renews a posting moves it back to the top |
| `industry`*, `sectors`*, `regions`* | The first sector the posting is filed under, every sector, and every area (`Luxembourg`, `France-Lorraine`...) |
| `description`* | The text of the posting as plain text, with its line breaks and bullets |
| `applyUrl`* | The employer's own application page when the posting has one |
| `searchUrl`, `scrapedAt` | The pasted address the posting came from, and the extraction time |
| `validThrough`, `experienceLevel`, `skills`, `region`, `postalCode` | Part of the common schema; jobs.lu publishes none of them, so they stay empty |

Five real rows from the test run (IT and programming jobs located in Luxembourg; the titles are French, German or English, as the employers wrote them):

| Title | Employer | Place | Contract | Hours | Salary | Last updated |
|---|---|---|---|---|---|---|
| IT-Spezialist / Systemadministrator (m/w/d) | Möbel Alvisse | Leudelange | Permanent | Full time | not stated | 2026-12-16 |
| Senior Software Engineer - ESST SA | BDO Luxembourg | Niederanven | Permanent | Full time | not stated | 2026-12-16 |
| Expert technico/fonctionnel Solutions RH - SAP (H/F) | Groupe Cactus S.A. | Windhof | Permanent | Full time | not stated | 2026-12-16 |
| Conseiller Innovation | Chambre des Métiers du Grand-Duché de Luxembourg | Kirchberg | Permanent | Full time | not stated | 2026-12-16 |
| Stage IT Business Analyst | Groupe Cactus S.A. | Bertrange | Traineeship / Apprenticeship | Full time | not stated | 2026-12-16 |

Three of the five rows carry `applyUrl`, the employer's own application page. None of the five states a salary, and none of the ten rows of the test did: see the notes below.

## Use cases

- **Watch who is hiring in Luxembourg.** The employer, the town, the sectors, the contract and the date of every posting, newest first. Finance, IT, retail, construction, healthcare, public sector: one dataset.
- **Follow the cross-border job market.** `regions` and `country` on every row, for Luxembourg, the Belgian province of Luxembourg, Lorraine, Saarland and Rheinland-Pfalz.
- **Benchmark salaries in euros.** `salaryMin`, `salaryMax`, `salaryCurrency` and `salaryPeriod` on the postings that state a figure, with the line as written in `salaryText`.
- **Feed a job alert or an aggregator.** A stable `id`, the date (`datePosted`), the posting page (`url`) and the employer's application page (`applyUrl`) on every row, and `onlyNew` so each scheduled run only pays for fresh postings.
- **Copy a search from the site.** Open jobs.lu, pick a category or type a keyword, copy the address bar into **Search URLs** and get what the page lists.

## Input

| Field | What it does |
|---|---|
| `searchUrls` | Search pages of jobs.lu, in any language of the site: `https://en.jobs.lu/Jobs.aspx` (every posting), `https://en.jobs.lu/it_programming_jobs.aspx` (a category), `https://fr.jobs.lu/banking-belgium_province_of_luxembourg_jobs.aspx` (a category in an area) and `https://en.jobs.lu/Jobs.aspx?Keywords=data&Categories=14&Regions=1&hours=FullTime`. The keyword, category, area, working hours, recruiter and contract types of the address are applied; the page number and tracking parameters are dropped; any other parameter is named in the log and left out. |
| `keywords` | A job title, a skill or an employer: `accountant`, `data engineer`, `Cactus`. The site searches the title and the text of the posting and keeps the postings that match any of the words. Several searches at once: separate them with a comma (`data engineer, comptable`). Postings are written in French, German, English or Luxembourgish: try the word in the language of the employer. |
| `location` | Keeps the postings whose place names this town as the site shows it: `Kirchberg`, `Esch-sur-Alzette`, `Bertrange`, `Luxembourg`. Several: separate them with a comma. The site itself only filters by area; this filter reads the place of each posting. |
| `categories` | The 41 categories of the site, as codes: `it_programming`, `banking`, `accountancy_finance`, `sales`, `healthcare_childcare_nursing`, `warehouse_logistics_shipping`, `work_experience_internship`... Each one is read as its own search; a posting in several categories is saved once. |
| `regions` | `luxembourg`, `belgium_province_of_luxembourg`, `france_lorraine`, `allemagne_saarland`, `allemagne_rheinland_pfalz` or `abroad`. Each one is read as its own search. |
| `contractTypes` | `permanent`, `contract`, `freelance`, `internship`, `apprenticeship` or `interim`, as the employer chose it on the site. |
| `hours` | `any`, `full_time` or `part_time`. A posting open to both is kept by either choice. |
| `recruiters` | `any`, `employers` only, or `agencies` only. |
| `postedWithinDays` | Keeps the postings the site shows as published or updated in the last N days (1 = today and yesterday). The list is newest first, so the run stops at the first page of older postings. `0` for no limit. |
| `maxItems` | The run stops once this many postings are saved (default 50, at most 5,000). |
| `onlyNew` | For scheduled runs: skip postings an earlier run of this same search already delivered. The memory is a key-value store in your own Apify account. |
| `includeDescriptions` | On by default: add the text of each posting, the contract type, the hours, the payment line and the sectors. It costs one more request per posting. Off: much faster, and the title, employer, town and date are still there. |

The fields make a search of their own when you fill them in next to a pasted address; they do not narrow it. The town and the number of days apply to every search of the run.

Ready-to-copy inputs. The first one was run on the Apify cloud on 17 December 2026 (00:38 UTC, with `maxItems` at 10, 1 GB of memory): it is the input of `examples/run.js` and `examples/run.py`. The others come from the Actor's documentation and were not run for this guide.

IT and programming jobs located in Luxembourg, with the full text of each posting. The test returned 10 postings in 14 seconds (the Python example, started 90 seconds later, returned the same 10 in 13 seconds), at $0.0225 at the free-plan price (one start event and 10 postings). All 10 carried the IT / Programming sector (6 of them as the first one, which `industry` shows, and 4 as a later one), from 7 employers (Groupe Cactus S.A. has three of them and BDO Luxembourg two), all in Luxembourg and all updated on 16 December; 9 `full_time` and 1 `apprenticeship`; 3 of the 10 were also filed under border areas; 6 came with an employer's application page, and every one came with its text (about 1,600 to 7,700 characters). None stated a salary. The Actor peaked at 201 MB of memory in the first test and 74 MB in the second.

```json
{
  "categories": ["it_programming"],
  "regions": ["luxembourg"],
  "maxItems": 100
}
```

Accountants and fund accountants, in the three languages of the site, with the full text:

```json
{
  "keywords": "comptable, accountant, buchhalter",
  "maxItems": 100
}
```

Internships and student jobs updated this week:

```json
{
  "contractTypes": ["internship", "apprenticeship"],
  "postedWithinDays": 7,
  "maxItems": 100
}
```

Every posting of the site as a dataset, without the full text (the Actor's documentation counts about 6 minutes):

```json
{
  "maxItems": 1200,
  "includeDescriptions": false
}
```

## Three ways to use it

### 1. Apify console, no code

1. Open [the Actor page](https://apify.com/bibian/jobs-lu-jobs-scraper) and click **Try for free** (a free Apify account is enough). The form is already filled with the jobs.lu list and 50 postings, with the full text.
2. Add keywords, a town, categories, areas, a contract type or working hours, or paste a jobs.lu search address, then click **Start**.
3. When the run finishes, open the **Output** tab, then **Export** as CSV, Excel or JSON.
4. For a daily watch, open **Schedules**, create a daily schedule for the Actor, and tick **Only new results**.

### 2. Apify API with JavaScript

Nothing to install: Node 18 or later has `fetch`.

```bash
export APIFY_TOKEN="your token from Apify console, Settings, Integrations"
node examples/run.js
```

```js
// Minimal example: run the jobs-lu-jobs-scraper Actor on the Apify API and print five job postings.
// Usage: APIFY_TOKEN=... node run.js   (Node 18 or later, no dependency: it uses the built-in fetch)
const token = process.env.APIFY_TOKEN;
if (!token) {
    console.error('Set the APIFY_TOKEN environment variable first.');
    process.exit(1);
}

const API = 'https://api.apify.com/v2';
const ACTOR = 'bibian~jobs-lu-jobs-scraper'; // the API writes owner~name
const headers = { Authorization: `Bearer ${token}`, 'Content-Type': 'application/json' };

// IT and programming jobs located in Luxembourg, with the full text of each posting (the Actor opens the page of each one). Ten postings keep this test short and cheap: raise maxItems for a real export.
const input = {
    categories: ['it_programming'],
    regions: ['luxembourg'],
    maxItems: 10,
};

async function api(path, options = {}) {
    const response = await fetch(`${API}${path}`, { headers, ...options });
    if (!response.ok) {
        throw new Error(`Apify API answered ${response.status} for ${path}: ${(await response.text()).slice(0, 200)}`);
    }
    return response.json();
}

async function main() {
    // 1024 MB is plenty: the Actor opens no browser. Each GB of run memory is one start event.
    let { data: run } = await api(`/acts/${ACTOR}/runs?memory=1024`, { method: 'POST', body: JSON.stringify(input) });
    console.log(`Run ${run.id} started`);

    // The API holds each of these requests for up to 60 seconds while the run is going.
    const finished = ['SUCCEEDED', 'FAILED', 'ABORTED', 'TIMED-OUT'];
    while (!finished.includes(run.status)) {
        ({ data: run } = await api(`/actor-runs/${run.id}?waitForFinish=60`));
    }
    if (run.status !== 'SUCCEEDED') {
        throw new Error(`Run ${run.id} ended with status ${run.status}`);
    }

    const jobs = await api(`/datasets/${run.defaultDatasetId}/items?clean=true&limit=5`);
    console.log(`${jobs.length} job postings`);
    for (const job of jobs) {
        // The salary is a number only when the employer's payment line states a figure; it stays null otherwise ("Not communicated", "selon experience"...).
        const pay = job.salaryMin ? `${job.salaryMin}-${job.salaryMax ?? '?'} ${job.salaryCurrency}/${job.salaryPeriod}` : 'pay not stated';
        const posted = job.datePosted ? job.datePosted.slice(0, 10) : 'date not stated';
        console.log(`${job.title} | ${job.companyName ?? 'employer hidden'} | ${job.locationLabel ?? 'place not stated'} | ${job.employmentType} | ${pay} | updated ${posted}`);
    }
}

main().catch((error) => {
    console.error(error.message);
    process.exitCode = 1;
});
```

The same file is [`examples/run.js`](examples/run.js). If you prefer a client library, the official `apify-client` package does the start and the wait in one call.

### 3. Apify API with Python

```bash
pip install requests
export APIFY_TOKEN="your token from Apify console, Settings, Integrations"
python examples/run.py
```

```python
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
```

The same file is [`examples/run.py`](examples/run.py). Never put your token in the code: read it from the `APIFY_TOKEN` environment variable as above. On Windows, the file switches the console output to UTF-8, because titles carry French and German letters that the default code page may not print.

## Pricing

Pay per result: **$0.002 per job posting** ($2.00 per 1,000 postings), plus a start fee of $0.0025 per GB of run memory, with no monthly subscription. These are the free-plan prices; the higher paid Apify plans get lower ones (the price list the API returned goes down to $0.0016 per posting, $1.60 per 1,000, and $0.002 per GB; the Store page shows the one for your plan). Platform usage is part of that price. A run that saves 100 postings costs about $0.20 plus the start fee. The Actor's default memory is 4 GB, which counts four start events ($0.01) when you start it from the console without changing it; the API examples above ask for 1 GB, one start event, and the test runs peaked at 201 MB and 74 MB, because the Actor opens no browser. Apify's free plan includes monthly credits, enough to try it. Prices are those the Apify API returned when this guide was written (17 December 2026); the [Store page](https://apify.com/bibian/jobs-lu-jobs-scraper) is the reference.

## Limits and honest notes

- **Most postings state no salary.** The Actor's documentation counts about one posting in eight with a figure (6 of the first 50 on 11 December 2026), and none for the others: employers write "Not communicated", "selon experience" or nothing, and the Actor never invents a number. None of the 10 test rows had one. When the text writes no period, the size of the amount decides it (under 150 an hour, 1,000 to 15,000 a month, over 20,000 a year); a figure between those ranges is left without a period.
- **`datePosted` is a "last updated" date.** jobs.lu shows one date per posting, the day it was last updated, and sorts its list by it. An employer who renews a posting moves it back to the top: all 10 test rows were dated 16 December. Use **Only new results** to follow what is new.
- **French, German or English, never translated.** Each employer writes in its own language, and the site's keyword search matches any of the words in the title and the text, so try the word in the language of the employer (`comptable, accountant, buchhalter`).
- **`remote` is almost always `unknown`.** The site has no remote or hybrid flag: the Actor reads the title and the place only, and all 10 test rows said `unknown`.
- **The category filter keeps a posting that carries the category among its sectors.** In the test all 10 postings carried IT / Programming, but only 6 as the first sector (`industry`): read `sectors` when you need a strict match.
- **An area filter returns postings in Luxembourg.** The site files a posting under every area it is open to, so a job in Luxembourg is often shown for the border areas too: 3 of the 10 test rows listed several areas in `regions`.
- **Empty fields.** `validThrough`, `experienceLevel`, `skills`, `region` and `postalCode` are never published by the site. `city` is empty when the place is an area (`Nord du Luxembourg`) or a country.
- **A moving list.** Postings updated the same day come in no fixed order, so while a long run reads, a posting can show up twice (it is saved once) and one can slip between two pages until the next run. An expired posting answers 404 and is skipped.
- **Speed.** The list gives 40 postings per page at one request per second; with the full text, one more request per posting. The Actor's documentation gives about a minute for 50 postings and about 20 minutes for the whole site; 10 postings took 13 to 14 seconds in the two tests.
- **No browser, no proxy of yours.** The Actor reads the site's public pages with plain requests and climbs to the Apify proxies by itself if the site ever refuses it; a block is reported, not passed for "no results".
- **Private persons are left out.** An employer that reads like a private individual is not delivered under its name; the Actor's documentation says a posting whose employer is named as an individual (`Monsieur ...`, `Frau ...`) is not put out at all.
- **Contacts.** Phone numbers, e-mail addresses and contact names that an employer writes in a text are removed on a best-effort basis: a name in a sentence with no contact word around it cannot be told from any other proper noun. The five rows of the sample were checked by hand and by pattern, and hold none.
- **Credit.** Jobs.lu is a site of its own operator. The `url` field is the link to the posting on the site.
- This is an unofficial tool, not affiliated with jobs.lu. Check the site's terms and the laws that apply to your use of the data, for example the GDPR.

## FAQ

**Do I need an account, cookies or a proxy?**
No. The Actor reads publicly visible postings, with no login.

**Can I scrape a single search I made on the site?**
Yes: paste the address of the results page (`jobs.lu/Jobs.aspx?...` or a `<category>_jobs.aspx` page, in any language of the site) into `searchUrls`. Employer pages, a single posting, the log-in and the pages of candidates are refused with a message.

**Why do most rows have no salary?**
About one posting in eight states a figure. The columns stay empty for the others rather than guess.

**Why is `datePosted` a "last updated" date?**
The site shows one date per posting, the day it was last updated, and an employer who renews a posting moves it back to the top. Use `onlyNew` to follow what is new.

**Why do I get French, German and English titles?**
Each employer writes the posting in its own language. Nothing is translated.

**Why is `companyName` empty on some rows?**
The employer is hidden, or its name reads like a private individual. The row says `confidentialCompany: true`.

**Why does an area filter return postings in Luxembourg?**
The site files a posting under every area it is open to. `regions` on each row lists them, and `country` says where the place is.

**Can I contact the employer through the data?**
No contact person, e-mail address or phone number is collected. Open the posting `url`, or the employer's own application page in `applyUrl`, to apply.

**Does it return candidates or CVs?**
Never. Only the public job postings are read.

**Which formats can I export?**
JSON, CSV, Excel, XML, HTML table or RSS, from the dataset page or through the API, or integrations such as Google Sheets, webhooks and Zapier.

## Related Actors

- [EURES Jobs Scraper: All EU/EEA Countries](https://apify.com/bibian/eures-jobs-scraper): live job vacancies from EURES, the European Union's official job portal covering all EU and EEA countries, with title, country, region, work schedule, publication date and occupation tags.
- [France Jobs Scraper · 8 Boards, One Schema](https://apify.com/bibian/france-jobs-scraper): France jobs from 8 boards (Free-Work, Welcome to the Jungle, HelloWork, Meteojob, France Travail, Emploi Territorial, Choisir le Service Public and Qapa) in one run, one schema, deduplicated across sources, no login.
- [Germany Jobs Scraper · 6 Boards, One Schema](https://apify.com/bibian/germany-jobs-scraper): Germany jobs from 6 German job boards in one run (Arbeitsagentur, StepStone, Stellenanzeigen, Meinestadt, jobs.de and Arbeitnow), one schema, deduplicated, no login.

## Feedback

Need another site, filter or field? Open an issue in the Issues tab of the Actor on Apify and say what you need: requests are read, and the most asked ones are built next.
