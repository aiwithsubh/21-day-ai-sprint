"""Check every resource and Exercism link; write http_status + verified_on into data/resources.json.

YouTube links are checked through YouTube's oEmbed endpoint (a removed or private video fails there).
Run: python3 scripts/verify_links_21.py
"""

import json
import urllib.error
import urllib.parse
import urllib.request
from concurrent.futures import ThreadPoolExecutor
from datetime import date
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
HEADERS = {"User-Agent": "Mozilla/5.0 (Macintosh) link-check", "Accept-Language": "en"}


def status(url):
    if "youtube.com/watch" in url:
        url = "https://www.youtube.com/oembed?format=json&url=" + urllib.parse.quote(url, safe="")
    try:
        req = urllib.request.Request(url, headers=HEADERS)
        with urllib.request.urlopen(req, timeout=30) as resp:
            return resp.status
    except urllib.error.HTTPError as error:
        return error.code
    except Exception as error:  # timeouts, DNS, TLS
        return f"error: {error.__class__.__name__}"


def main():
    res_path = ROOT / "data" / "resources.json"
    resources = json.loads(res_path.read_text())
    days = json.loads((ROOT / "data" / "curriculum.json").read_text())["days"]
    urls = sorted({r["url"] for r in resources} | {d["exercism"]["url"] for d in days if d.get("exercism")})

    with ThreadPoolExecutor(max_workers=8) as pool:
        results = dict(zip(urls, pool.map(status, urls)))

    today = date.today().isoformat()
    for r in resources:
        r["http_status"] = results[r["url"]]
        r["verified_on"] = today
    res_path.write_text(json.dumps(resources, indent=1, ensure_ascii=False))

    bad = {u: s for u, s in results.items() if s != 200}
    print(f"{len(urls) - len(bad)}/{len(urls)} links return 200")
    for u, s in bad.items():
        print(f"  {s}  {u}")


if __name__ == "__main__":
    main()
