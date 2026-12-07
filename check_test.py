from jobfeed.feed import load, fresher_feed, search

jobs = load("data/jobs.json")

print("Total jobs:", len(jobs))

freshers = fresher_feed(jobs)

print("Fresher jobs:", len(freshers))

pune_jobs = search(
    jobs,
    city="Pune"
)

print("Pune fresher jobs:", len(pune_jobs))

analyst_jobs = search(
    jobs,
    city="Pune",
    role_contains="analyst"
)

print("Pune analyst jobs:", len(analyst_jobs))

print("\nLatest matching jobs:")

for job in analyst_jobs[:5]:
    print(
        job["title"],
        job["company"],
        job["city"],
        job["posted_on"]
    )