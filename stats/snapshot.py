# Daily snapshot of the Setup download counts (GitHub keeps only running totals, no dates).
# Run by .github/workflows/download-stats.yml; writes stats/downloads.csv on the branch "stats".
# One row per day, repository, release and asset: date,repo,tag,asset,downloads (running total).
# Running it twice on one day replaces that day's rows. A repository that can't be read
# (KROIA/CircuitSimulator once it is private) is skipped; its earlier rows stay.
import csv
import datetime
import json
import os
import sys
import urllib.request

REPOS = ["KROIA/CircuitSimulator-Docs", "KROIA/CircuitSimulator"]
FIELDS = ["date", "repo", "tag", "asset", "downloads"]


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
    today = datetime.date.today().isoformat()
    rows = []
    if os.path.exists(path):
        with open(path, newline="", encoding="utf-8") as f:
            rows = [r for r in csv.DictReader(f) if r["date"] != today]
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
                                 "asset": name, "downloads": asset.get("download_count", 0)})
    rows.sort(key=lambda r: (r["date"], r["repo"], r["tag"], r["asset"]))
    os.makedirs(os.path.dirname(path) or ".", exist_ok=True)
    with open(path, "w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=FIELDS)
        writer.writeheader()
        writer.writerows(rows)
    print(f"{path}: {sum(1 for r in rows if r['date'] == today)} rows for {today}")


if __name__ == "__main__":
    main(sys.argv[1] if len(sys.argv) > 1 else "stats/downloads.csv")
