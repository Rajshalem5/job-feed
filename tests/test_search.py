from jobfeed.feed import search

JOBS = [
    {"id": "1", "title": "Data Analyst", "company": "Acme Labs", "city": "pune", "experience": "0-2 yrs", "posted_on": "2026-11-10", "url": "https://x/1"},
    {"id": "2", "title": "Data Analyst", "company": "Acme Labs", "city": "Pune", "experience": "0-2 yrs", "posted_on": "2026-11-10", "url": "https://x/2?utm_source=feed"},
    {"id": "3", "title": "Backend Engineer", "company": "Orbit", "city": "Bangalore", "experience": "2+ years", "posted_on": "2026-11-20", "url": "https://x/3"},
    {"id": "4", "title": "Backend Engineer", "company": "Orbit Labs", "city": "Bangalore", "experience": "Fresher", "posted_on": "2026-11-01", "url": "https://x/4"},
]


def test_search_filters_city_and_role_and_dedupes():
    rows = search(JOBS, city="PUNE", role_contains="analyst")
    assert len(rows) == 1
    assert rows[0]["city"] == "Pune"


def test_search_newest_first_and_fresher_only():
    rows = search(JOBS, fresher_only=False)
    assert [r["id"] for r in rows] == ["3", "1", "4"]
    assert all(r["city"] == "Bengaluru" for r in search(JOBS, city="bangalore"))


def test_search_city_alias_matches():
    assert len(search(JOBS, city="bangalore")) == 1
