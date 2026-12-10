# Light and dark pictures of the app. Pages link only the light file:
#
#   ![Alt text](../assets/media/light/simulation-flow.png){ width="600" }
#
# At build time each such image becomes two: the light one with #only-light and, when
# docs/assets/media/dark/<same name> exists, the dark one with #only-dark. Material shows only the
# one that matches the theme the visitor chose, so the toggle in the header switches the pictures.
# When the light file doesn't exist yet, the image shows the placeholder and a caption names the
# missing file, so a page can link a picture before the generator has made it (STYLE.md §7).
# Both files come from the app repo's DocMediaGenerator (planning/MEDIA.md).
import os
import re

from mkdocs.exceptions import PluginError

_IMAGE = re.compile(
    r"!\[(?P<alt>[^\]]*)\]\((?P<path>[^)\s]*?assets/media/light/(?P<name>[\w.-]+))\)(?P<attrs>\{[^}\n]*\})?"
)

_docs_dir = ""


def on_config(config, **kwargs):
    global _docs_dir
    _docs_dir = config["docs_dir"]


def _exists(theme, name):
    return os.path.isfile(os.path.join(_docs_dir, "assets", "media", theme, name))


def on_page_markdown(markdown, page, **kwargs):
    def replace(m):
        alt, path, name, attrs = m["alt"], m["path"], m["name"], m["attrs"] or ""
        if not alt.strip():
            raise PluginError(f"{page.file.src_uri}: the image {name} has no alt text.")
        if not _exists("light", name):
            prefix = path[: path.index("assets/media/light/")]
            # The caption keeps the indent of the image line, so it stays inside a content tab.
            line_start = markdown.rfind("\n", 0, m.start()) + 1
            indent = re.match(r"[ \t]*", markdown[line_start:]).group(0)
            return (
                f"![{alt}]({prefix}assets/images/placeholder.svg){attrs}\n"
                f"{indent}<figcaption>Image missing: media/{name}</figcaption>"
            )
        light = f"![{alt}]({path}#only-light){attrs}"
        if not _exists("dark", name):
            return f"![{alt}]({path}){attrs}"
        dark_path = path.replace("assets/media/light/", "assets/media/dark/")
        return f"{light}![{alt}]({dark_path}#only-dark){attrs}"

    return _IMAGE.sub(replace, markdown)
