from client import client

indeed_jobs = client.search({
    "engine": "indeed_jobs",
    "q": "Software Engineer",
    "l": "New York, NY"
})

jobs = indeed_jobs.get("jobs_results", [])
for job in jobs:
    print({
        "title": job.get("title"),
        "company": job.get("company_name"),
        "location": job.get("location"),
        "salary": job.get("salary"),
        "description": job.get("description"),
        "url": job.get("link")
    })
