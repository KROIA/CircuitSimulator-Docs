# Snapshot of the Setup download counts (GitHub keeps only running totals, no dates).
# Run by .github/workflows/download-stats.yml (every 6 hours, and by hand); writes stats/downloads.csv on the branch "stats".
# One row per day, repository, release and asset: date,repo,tag,asset,downloads (running total),final.
# Dates are local days (STATS_TZ, default Europe/Zurich). Every run records the totals now for its local day and replaces
# that day's earlier rows, so each day keeps the value of its last run. Rows of earlier days are marked final = 1.
# GitHub starts scheduled runs late (often by hours), so the script no longer depends on the time of day it runs at.
# A repository that can't be read (KROIA/CircuitSimulator once it is private) is skipped; its earlier rows stay.
import csv
import datetime
import json
import os
import sys
import urllib.request
from zoneinfo import ZoneInfo

REPOS = ["KROIA/CircuitSimulator-Docs", "KROIA/CircuitSimulator"]
FIELDS = ["date", "repo", "tag", "asset", "downloads", "final"]   # final: 1 = end of day, 0 = so far


def releases(repo):
    request = urllib.request.Request(
        f"https://api.github.com/repos/{repo}/releases?per_page=100",
        headers={"Accept": "application/vnd.github+json", "User-Agent": "download-stats"},
    )
    token = os.environ.get("GITHUB_TOKEN")
    if token:
        request.add_header("Authorization", f"Bearer {token}")
    with urllib.request.urlopen(request, timeout=30) as response:
        return json.load(response)


def main(path):
    today = datetime.datetime.now(ZoneInfo(os.environ.get("STATS_TZ") or "Europe/Zurich")).date().isoformat()
    rows = []
    if os.path.exists(path):
        with open(path, newline="", encoding="utf-8") as f:
            rows = list(csv.DictReader(f))
    for r in rows:
        if r["date"] < today:
            r["final"] = "1"
    kept = [r for r in rows if r["date"] != today]
    fresh = []
    for repo in REPOS:
        try:
            data = releases(repo)
        except Exception as error:  # private, rate limit, network
            print(f"skipped {repo}: {error}")
            continue
        for release in data:
            if release.get("draft"):
                continue
            for asset in release.get("assets", []):
                name = asset.get("name", "")
                if name.lower().endswith(".exe"):
                    fresh.append({"date": today, "repo": repo, "tag": release.get("tag_name", ""),
                                  "asset": name, "downloads": asset.get("download_count", 0), "final": "0"})
    if not fresh:
        print("no repository could be read; nothing changed")
        return
    rows = kept + fresh
    rows.sort(key=lambda r: (r["date"], r["repo"], r["tag"], r["asset"]))
    os.makedirs(os.path.dirname(path) or ".", exist_ok=True)
    with open(path, "w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=FIELDS, restval="0")
        writer.writeheader()
        writer.writerows(rows)
    print(f"{path}: {sum(1 for r in rows if r['date'] == today)} rows for {today}")


if __name__ == "__main__":
    args = [a for a in sys.argv[1:] if not a.startswith("--")]   # "--nightly" of older workflow files is ignored
    main(args[0] if args else "stats/downloads.csv")
