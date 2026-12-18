from client import client

google_jobs = client.search({
    "engine": "google_jobs",
    "q": "Software Engineer",
    "location": "New York, NY"
})

jobs = google_jobs.get("jobs_results", [])
for job in jobs:
    print({
        "title": job.get("title"),
        "company": job.get("company_name"),
        "location": job.get("location"),
        "description": job.get("description"),
        "url": job.get("share_link"),
        "salary": job.get("detected_extensions", {}).get("salary", "")
    })
