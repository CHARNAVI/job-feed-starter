
import json
import re

CITY_ALIASES = {
    "bangalore": "Bengaluru",
    "gurgaon": "Gurugram",
    "delhi": "New Delhi",
    "navi mumbai": "Mumbai",
}


def load(path="data/jobs.json"):
    with open(path, encoding="utf-8") as f:
        return json.load(f)


def normalize_city(city):
    if not city:
        return ""

    city = " ".join(city.strip().lower().split())

    return CITY_ALIASES.get(city, city.title())


def min_years(experience):
    if not experience:
        return None

    experience = experience.lower()

    if "fresher" in experience or "intern" in experience:
        return 0

    numbers = re.findall(r"\d+(?:\.\d+)?", experience)

    if not numbers:
        return None

    lowest = min(float(number) for number in numbers)

    return int(lowest) if lowest.is_integer() else lowest


def is_fresher(job):
    years = min_years(job.get("experience", ""))
    return years is not None and years <= 1


def dedupe(jobs):
    seen = set()
    result = []

    for job in jobs:
        key = (
            job.get("company", "").strip().casefold(),
            job.get("title", "").strip().casefold(),
            normalize_city(job.get("city", "")).casefold()
        )

        if key not in seen:
            seen.add(key)
            result.append(job)

    return result


def fresher_feed(jobs):
    freshers = [job for job in jobs if is_fresher(job)]

    return [
        dict(job, city=normalize_city(job.get("city", "")))
        for job in dedupe(freshers)
    ]


def search(jobs, city=None, role_contains=None, fresher_only=True):
    results = list(jobs)

    if fresher_only:
        results = [job for job in results if is_fresher(job)]

    results = dedupe(results)

    if city:
        target_city = normalize_city(city).casefold()

        results = [
            job for job in results
            if normalize_city(job.get("city", "")).casefold() == target_city
        ]

    if role_contains:
        query = role_contains.strip().casefold()

        results = [
            job for job in results
            if query in job.get("title", "").casefold()
        ]

    results = [
        dict(job, city=normalize_city(job.get("city", "")))
        for job in results
    ]

    results.sort(
        key=lambda job: job.get("posted_on", ""),
        reverse=True
    )

    return results
