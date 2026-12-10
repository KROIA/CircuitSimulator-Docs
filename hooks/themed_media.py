# Light and dark pictures of the app, in the page's language. Pages link only the English light file:
#
#   ![Alt text](../assets/media/light/simulation-flow.png){ width="600" }
#
# At build time each such image becomes two: the light one with #only-light and, when the dark file
# with the same name exists, the dark one with #only-dark. Material shows only the one that matches
# the theme the visitor chose, so the toggle in the header switches the pictures.
# A German page (page.de.md) takes assets/media/de/light|dark/<name> when the German light file
# exists (the app with its German UI), else the English pictures.
# When the English light file doesn't exist yet, the image shows the placeholder and a caption names
# the missing file, so a page can link a picture before the generator has made it (STYLE.md §7).
# All files come from the app repo's DocMediaGenerator (planning/MEDIA.md).
import os
import re

from mkdocs.exceptions import PluginError

_IMAGE = re.compile(
    r"!\[(?P<alt>[^\]]*)\]\((?P<path>[^)\s]*?assets/media/light/(?P<name>[\w.-]+))\)(?P<attrs>\{[^}\n]*\})?"
)
_LIGHT = "assets/media/light/"

_docs_dir = ""


def on_config(config, **kwargs):
    global _docs_dir
    _docs_dir = config["docs_dir"]


def _exists(folder, name):
    return os.path.isfile(os.path.join(_docs_dir, *folder.split("/"), name))


def _language(page):
    # Suffix layout of mkdocs-static-i18n: page.de.md is German, page.md English.
    m = re.search(r"\.([a-z]{2})\.md$", page.file.src_uri)
    return m.group(1) if m else "en"


def on_page_markdown(markdown, page, **kwargs):
    lang = _language(page)

    def replace(m):
        alt, path, name, attrs = m["alt"], m["path"], m["name"], m["attrs"] or ""
        if not alt.strip():
            raise PluginError(f"{page.file.src_uri}: the image {name} has no alt text.")
        prefix = path[: path.index(_LIGHT)]
        if not _exists("assets/media/light", name):
            # The caption keeps the indent of the image line, so it stays inside a content tab.
            line_start = markdown.rfind("\n", 0, m.start()) + 1
            indent = re.match(r"[ \t]*", markdown[line_start:]).group(0)
            caption = "Bild fehlt" if lang == "de" else "Image missing"
            return (
                f"![{alt}]({prefix}assets/images/placeholder.svg){attrs}\n"
                f"{indent}<figcaption>{caption}: media/{name}</figcaption>"
            )
        base = "assets/media"
        if lang != "en" and _exists(f"assets/media/{lang}/light", name):
            base = f"assets/media/{lang}"
        light = f"{prefix}{base}/light/{name}"
        if not _exists(f"{base}/dark", name):
            return f"![{alt}]({light}){attrs}"
        dark = f"{prefix}{base}/dark/{name}"
        return f"![{alt}]({light}#only-light){attrs}![{alt}]({dark}#only-dark){attrs}"

    return _IMAGE.sub(replace, markdown)
