# job-feed-starter

A small Python job feed. `jobfeed/feed.py` cleans `data/jobs.json` (325 fictional posts) into a fresher-only feed.

```bash
pip install pytest
pytest -q                 # 3 tests, all passing
python3 server.py         # JSON API on http://localhost:8000
```

API: `GET /jobs?city=Pune&q=analyst&fresher_only=true` -> `{"count": n, "jobs": [...]}`, newest first.
Page: `index.html` (also served at `/` by `server.py`) is the mobile-first feed with a city filter and a search box.

See `NOTES.md` for what was broken and what changed.
