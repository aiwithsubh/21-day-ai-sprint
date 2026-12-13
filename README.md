# 21-Day AI Engineer Sprint

A public, full-time sprint (Mon 14 Dec 2026 – Mon 4 Jan 2027; Day 22 is launch day) from beginner to Forward Deployed / AI Engineer.

- `index.html`, `app.js`, `styles.css`: the site (plain HTML/JS, runs on GitHub Pages as-is)
- `data/`: generated curriculum, resources and project plan
- `scripts/plan_21.py`: the plan itself (days, tickets, resources): edit this
- `scripts/build_21.py`: writes `data/*.json` from the plan
- `scripts/verify_links_21.py`: checks every link and stamps `http_status` + `verified_on`
- `source/resources_45.json`: the link-checked resource pool the plan picks from

```bash
cd scripts && python3 build_21.py && python3 verify_links_21.py
python3 -m http.server 8721   # then open http://localhost:8721
```
