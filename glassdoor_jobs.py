from client import client

glassdoor_jobs = client.search({
    "engine": "glassdoor_jobs",
    "q": "Software Engineer",
    "location": "New York, NY"
})

jobs = glassdoor_jobs.get("jobs_results", [])
for job in jobs:
    print({
        "title": job.get("title"),
        "company": job.get("company_name"),
        "location": job.get("location"),
        "description": job.get("snippet"),
        "url": job.get("link"),
        "salary": job.get("salary")
    })
