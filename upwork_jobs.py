from client import client

upwork_jobs = client.search({
    "engine": "upwork_jobs",
    "q": "Python Developer"
})

jobs = upwork_jobs.get("organic_results", [])

for job in jobs:
    print({
        "title": job.get("title"),
        "description": job.get("description"),
        "budget": job.get("hourly_budget"),
        "url": job.get("link")
    })
