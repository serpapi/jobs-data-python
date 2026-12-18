import pandas as pd
from client import client


def get_jobs(engine, query, location=None):
    params = {
        "engine": engine,
        "q": query
    }

    # Each search engine uses a different parameter for location
    if location:
        if engine == "indeed_jobs":
            params["l"] = location
        elif engine in ["google_jobs", "glassdoor_jobs"]:
            params["location"] = location

    # Run the search
    results = client.search(params)

    # Google Jobs, Glassdoor, and Indeed use jobs_results.
    # Upwork uses organic_results.
    result_key = "organic_results" if engine == "upwork_jobs" else "jobs_results"
    jobs = results.get(result_key, [])

    all_jobs = []

    for job in jobs:
        job_data = {
            "source": engine,
            "title": job.get("title"),
            "company": job.get("company_name"),
            "location": job.get("location"),
            "salary": None,
            "description": None,
            "url": None
        }

        if engine == "google_jobs":
            job_data.update({
                "salary": job.get("detected_extensions", {}).get("salary", "Not Available"),
                "description": job.get("description", "Not Available"),
                "url": job.get("share_link", "Not Available")
            })

        elif engine == "glassdoor_jobs":
            job_data.update({
                "salary": job.get("salary", "Not Available"),
                "description": job.get("snippet", "Not Available"),
                "url": job.get("link", "Not Available")
            })

        elif engine == "indeed_jobs":
            job_data.update({
                "salary": job.get("salary", "Not Available"),
                "description": job.get("snippet", "Not Available"),
                "url": job.get("link", "Not Available")
            })

        elif engine == "upwork_jobs":
            job_data.update({
                "salary": job.get("hourly_budget", "Not Available"),
                "description": job.get("description", "Not Available"),
                "url": job.get("link", "Not Available")
            })

        all_jobs.append(job_data)

    return all_jobs


def get_company_info(company_name):
    results = client.search({
        "engine": "google",
        "q": f"{company_name} official website company information"
    })

    organic_results = results.get("organic_results", [])

    if organic_results:
        first_result = organic_results[0]

        return {
            "company_website": first_result.get("link"),
            "company_summary": first_result.get("snippet")
        }

    return {
        "company_website": None,
        "company_summary": None
    }


if __name__ == "__main__":
    searches = [
        ("google_jobs", "Software Engineer", "New York, NY"),
        ("glassdoor_jobs", "Software Engineer", "New York, NY"),
        ("indeed_jobs", "Software Engineer", "New York, NY"),
        ("upwork_jobs", "Python Developer", None)
    ]

    all_jobs = []

    for engine, query, location in searches:
        jobs = get_jobs(engine, query, location)
        print(f"{engine}: {len(jobs)} results found")
        all_jobs.extend(jobs)

    # Convert all results into a DataFrame
    df = pd.DataFrame(all_jobs)

    print(df.head())

    # Enrich the dataset with company information
    companies = df["company"].dropna().unique()

    company_data = {}

    for company in companies:
        company_data[company] = get_company_info(company)

    df["company_website"] = df["company"].map(
        lambda name: company_data.get(name, {}).get("company_website")
    )

    df["company_summary"] = df["company"].map(
        lambda name: company_data.get(name, {}).get("company_summary")
    )

    # Export results to CSV
    df.to_csv(
        "job_listings.csv",
        index=False
    )

    print("Job listings exported successfully!")
