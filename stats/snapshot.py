# Daily snapshot of the Setup download counts (GitHub keeps only running totals, no dates).
# Run by .github/workflows/download-stats.yml; writes stats/downloads.csv on the branch "stats".
# One row per day, repository, release and asset: date,repo,tag,asset,downloads (running total).
# Dates are local days (STATS_TZ, default Europe/Zurich). "--nightly" (the scheduled run, just after
# midnight local time) records the totals at the end of the day that just ended; it does nothing
# after 06:00 local time or when that day is already recorded (the second cron entry, DST).
# A run by hand records "today so far"; the nightly run later replaces that day's rows. A repository that can't be read
# (KROIA/CircuitSimulator once it is private) is skipped; its earlier rows stay.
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


def main(path, nightly):
    now = datetime.datetime.now(ZoneInfo(os.environ.get("STATS_TZ") or "Europe/Zurich"))
    if nightly and now.hour >= 6:
        print(f"skipped: {now:%H:%M} local time is not just after midnight")
        return
    today = (now.date() - datetime.timedelta(days=1) if nightly else now.date()).isoformat()
    rows = []
    if os.path.exists(path):
        with open(path, newline="", encoding="utf-8") as f:
            rows = list(csv.DictReader(f))
    if nightly and any(r["date"] == today and r.get("final") == "1" for r in rows):
        print(f"skipped: {today} is already recorded")
        return
    rows = [r for r in rows if r["date"] != today]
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
                    rows.append({"date": today, "repo": repo, "tag": release.get("tag_name", ""),
                                 "asset": name, "downloads": asset.get("download_count", 0),
                                 "final": "1" if nightly else "0"})
    rows.sort(key=lambda r: (r["date"], r["repo"], r["tag"], r["asset"]))
    os.makedirs(os.path.dirname(path) or ".", exist_ok=True)
    with open(path, "w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=FIELDS, restval="0")
        writer.writeheader()
        writer.writerows(rows)
    print(f"{path}: {sum(1 for r in rows if r['date'] == today)} rows for {today}")


if __name__ == "__main__":
    args = [a for a in sys.argv[1:] if a != "--nightly"]
    main(args[0] if args else "stats/downloads.csv", "--nightly" in sys.argv[1:])
