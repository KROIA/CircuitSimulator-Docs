# Puts the latest release of this repository into the download button on the Home page.
# Pages write @@LATEST_VERSION@@ and @@DOWNLOAD_URL@@; at build time they become the version
# ("Version 0.7.1") and the direct link to the Setup file of the latest GitHub release.
# The site is rebuilt on every published release (.github/workflows/deploy.yml), so the button
# stays current. Without network (local preview) the button links to the releases page.
import json
import os
import urllib.request

REPO = "KROIA/CircuitSimulator-Docs"
RELEASES_PAGE = f"https://github.com/{REPO}/releases/latest"

_release = {"version": "", "url": RELEASES_PAGE}


def _fetch_latest():
    request = urllib.request.Request(
        f"https://api.github.com/repos/{REPO}/releases/latest",
        headers={"Accept": "application/vnd.github+json", "User-Agent": "docs-build"},
    )
    token = os.environ.get("GITHUB_TOKEN")
    if token:
        request.add_header("Authorization", f"Bearer {token}")
    with urllib.request.urlopen(request, timeout=10) as response:
        data = json.load(response)
    version = str(data.get("tag_name", "")).lstrip("vV")
    url = RELEASES_PAGE
    for asset in data.get("assets", []):
        name = asset.get("name", "")
        if name.lower().endswith(".exe") and "setup" in name.lower():
            url = asset.get("browser_download_url", url)
            break
    return {"version": version, "url": url}


def on_config(config, **kwargs):
    global _release
    try:
        _release = _fetch_latest()
    except Exception:  # no release yet, no network, rate limit: fall back to the releases page
        _release = {"version": "", "url": RELEASES_PAGE}
    return config


def on_page_markdown(markdown, page, **kwargs):
    if "@@LATEST_VERSION@@" not in markdown and "@@DOWNLOAD_URL@@" not in markdown:
        return markdown
    german = page.file.src_uri.endswith(".de.md")
    fallback = "Neueste Version" if german else "Latest version"
    version = f"Version {_release['version']}" if _release["version"] else fallback
    return markdown.replace("@@LATEST_VERSION@@", version).replace("@@DOWNLOAD_URL@@", _release["url"])
