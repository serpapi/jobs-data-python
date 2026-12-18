# jobs-data-python

Code examples for scraping job listings from Google Jobs, Glassdoor, Indeed, and Upwork with [SerpApi](https://serpapi.com) and Python, then enriching them with company information and exporting everything to CSV.

## Setup

```bash
pip install -r requirements.txt
cp .env.example .env   # then add your SerpApi key
```

Get your API key from your [SerpApi Dashboard](https://serpapi.com/manage-api-key).

## Scripts

| File | What it does |
| --- | --- |
| `client.py` | Loads `SERPAPI_API_KEY` from `.env` and creates the SerpApi client |
| `google_jobs.py` | Job listings from the [Google Jobs API](https://serpapi.com/google-jobs-api) |
| `glassdoor_jobs.py` | Job listings from the Glassdoor Jobs API |
| `indeed_jobs.py` | Job listings from the Indeed Jobs API |
| `upwork_jobs.py` | Freelance projects from the Upwork Jobs API |
| `combine_jobs.py` | Combines all four sources, enriches with company info from Google Search, and exports `job_listings.csv` |

Run any script with `python <file>.py`, for example:

```bash
python combine_jobs.py
```

SerpApi also offers integrations in other languages: https://serpapi.com/integrations
