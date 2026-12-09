# NOTES

1. `normalize_city` aliased only lowercase input, so "Bangalore" came back as "Bangalore". It now lowercases before the alias lookup, then title-cases.
2. `min_years` returned the last number in the string, so "0-2 yrs" read as 2 and every fresher post was dropped. It now returns the smallest number ("0-2 yrs" -> 0, "1-3 years" -> 1, "5+ years" -> 5).
3. `dedupe` compared company/title/city case-sensitively, so "Data Analyst"/"Pune" and "DATA ANALYST"/"pune" both survived. The key is lowercased now; tracking params never mattered once url left the key.
4. Added `search(jobs, city=None, role_contains=None, fresher_only=True)`: fresher feed by default, city matched after alias + case normalisation, title substring match, newest first by `posted_on`.
5. Added `server.py` (standard library only): `GET /jobs?city=Pune&q=analyst` returns `{count, jobs}`. `python3 server.py`, no dependencies.
6. Built the frontend track too: `index.html` is one mobile-first page (city filter + search box, newest first) that applies the same rules in the browser, so it deploys as a static page.
7. Threw away: a Flask/FastAPI dependency (the stdlib server is enough for one endpoint) and an early idea of keying dedupe on url with utm params stripped.
8. AI used: yes, an AI coding assistant wrote the fixes, the endpoint and the page from the brief; prompts are pasted in the form.
