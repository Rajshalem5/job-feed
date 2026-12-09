"""Tiny job feed for freshers. Read data/jobs.json, clean it, and filter it."""
import json, re

CITY_ALIASES = {"bangalore": "Bengaluru", "gurgaon": "Gurugram", "delhi": "New Delhi", "navi mumbai": "Mumbai"}

def load(path="data/jobs.json"):
    with open(path) as f:
        return json.load(f)

def normalize_city(city):
    c = (city or "").strip()
    if c.lower() in CITY_ALIASES:
        return CITY_ALIASES[c.lower()]
    return c.title()

def min_years(experience):
    """Smallest number of years a post accepts. 'Fresher'/'Internship' = 0."""
    e = (experience or "").lower()
    if "fresher" in e or "intern" in e:
        return 0
    nums = re.findall(r"\d+", e)
    return min(int(n) for n in nums) if nums else None

def is_fresher(job):
    """A post is for freshers if it accepts 0 or 1 years."""
    y = min_years(job.get("experience"))
    return y is not None and y <= 1

def dedupe(jobs):
    """Remove the same post listed twice (same company + title + city, ignoring case)."""
    seen, out = set(), []
    for j in jobs:
        k = (
            (j.get("company") or "").strip().lower(),
            (j.get("title") or "").strip().lower(),
            (j.get("city") or "").strip().lower(),
        )
        if k not in seen:
            seen.add(k)
            out.append(j)
    return out

def fresher_feed(jobs):
    return [dict(j, city=normalize_city(j.get("city"))) for j in dedupe(jobs) if is_fresher(j)]

def search(jobs, city=None, role_contains=None, fresher_only=True):
    """Filter the feed. Newest posts first.

    city          exact city after alias/case normalisation ("pune" == "Pune" == "PUNE")
    role_contains case-insensitive substring of the job title
    fresher_only  True: only posts that accept 0-1 years (default), False: everything
    """
    if fresher_only:
        items = fresher_feed(jobs)
    else:
        items = [dict(j, city=normalize_city(j.get("city"))) for j in dedupe(jobs)]

    if city:
        want = normalize_city(city).lower()
        items = [j for j in items if (j.get("city") or "").lower() == want]

    if role_contains:
        needle = role_contains.strip().lower()
        items = [j for j in items if needle in (j.get("title") or "").lower()]

    return sorted(items, key=lambda j: j.get("posted_on") or "", reverse=True)
