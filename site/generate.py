"""Build the localized Pages directory from the catalog and Markdown files."""

import argparse
import html
import json
from pathlib import Path
import posixpath
import re
import shutil
import sys

import markdown
from markdown.extensions.toc import TocExtension, slugify_unicode

SITE = Path(__file__).absolute().parent
ROOT = SITE.parent
sys.path.insert(0, str(ROOT))
from build import (  # noqa: E402
    CHOICES,
    DISCORD,
    LANGUAGES,
    PAGES,
    SECTIONS,
    TASKS,
    task_labels,
    STACK,
    doc_name,
    filename,
    locale,
    render,
    switcher,
)

DOCUMENTS = {
    "README": "README",
    "Supporting stack": "STACK",
    "Contributing": "CONTRIBUTING",
}


def document(source, name, lang):
    body = markdown.markdown(
        source,
        extensions=["tables", "fenced_code", TocExtension(slugify=slugify_unicode)],
    )

    def url(match):
        attr, path = match.groups()
        if path.startswith("https://"):
            return f'{attr}="{path}" target="_blank" rel="noopener noreferrer"'
        if path.startswith("#"):
            return match[0]
        target = posixpath.normpath(posixpath.join(posixpath.dirname(name), path))
        if target == "site/cover.svg":
            return 'src="cover.svg"'
        if target in ("catalog.json", "agent.json"):
            return f'href="{target}"'
        for code in LANGUAGES:
            for key, kind in DOCUMENTS.items():
                if target == doc_name(kind, code):
                    if code == lang:
                        return f'href="{target}"'
                    return f'href="{filename("index", code, ".html")}#{kind}"'
        raise ValueError(f"Unresolved document link {name}: {path}")

    return re.sub(r'(href|src)="([^"]+)"', url, body)


def generate_language(out, data, generated, lang):
    labels, uses = locale(lang, data)
    docs = {}
    for title, kind in DOCUMENTS.items():
        name = doc_name(kind, lang)
        text = (ROOT / name).read_text(encoding="utf-8")
        if name in generated and generated[name] != text:
            raise ValueError(f"{name} is stale. Run python build.py first.")
        if not text.split("\n\n")[1 if kind == "README" else 0].startswith(
            switcher(kind, lang)
        ):
            raise ValueError(f"Missing language links in {name}")
        docs[title] = document(text, name, lang)

    docs["Credits"] = (
        f"<h1>{labels['credits']}</h1><p>{labels['design']} · "
        '<a href="https://www.contentarchitecture.dev/">The Content Architecture</a> '
        + ("by " if lang == "en" else "· ")
        + "Edoardo Lunardi.</p>"
    )
    for family in ["Geist", "GeistMono"]:
        license_file = SITE / "fonts" / (family + "-LICENSE.txt")
        license_text = html.escape(license_file.read_text(encoding="utf-8"))
        docs["Credits"] += f"<h2>{family}</h2><pre>{license_text}</pre>"

    local = {
        "edition": data["edition"],
        "tools": [
            {
                **t,
                "category": labels[t["category"]],
                "use": uses.get(t["name"], t["use"]),
            }
            for t in data["tools"]
        ],
    }
    count = sum(t["category"] in SECTIONS for t in data["tools"])
    choices = [
        [labels[task], a, labels[why], b, labels[other]]
        for task, a, why, b, other in CHOICES
    ]
    catfile = filename("catalog", lang, ".json")
    home = PAGES if lang == "en" else PAGES + filename("index", lang, ".html")
    links = {doc_name(kind, lang): title for title, kind in DOCUMENTS.items()}
    links.update(
        {PAGES: "index", "catalog.json": "json", PAGES + catfile: "json", home: "index"}
    )
    links[home + "#index"] = "index"
    translations = {code: task_labels(code) for code in LANGUAGES}
    scenarios = {}
    for key, details in TASKS.items():
        links[home + f"?task={key}#index"] = "task-" + key
        words = []
        for translation in translations.values():
            task = translation[key]
            words.extend([task["title"], *task["keywords"]])
        scenarios[key] = {
            "title": translations[lang][key]["title"],
            "tools": list(details["tools"]),
            "steps": translations[lang][key]["steps"],
            "terms": list(dict.fromkeys(words)),
        }
    payload = [
        local,
        [labels[x] for x in SECTIONS],
        [labels[x] for x in STACK],
        choices,
        docs,
        links,
        labels,
        catfile,
        scenarios,
    ]
    page = (SITE / "index.html").read_text(encoding="utf-8")
    values = dict(count=count, categories=len(SECTIONS), year=data["edition"])
    options = "".join(
        f'<option value="{filename("index", code, ".html")}" lang="{code}"'
        + (" selected" if lang == code else "")
        + f">{label}</option>"
        for code, label in LANGUAGES.items()
    )
    page = (
        page.replace("@DISCORD@", DISCORD)
        .replace("@OPTIONS@", options)
        .replace("@LANG@", lang)
    )
    page = re.sub(
        r"@([a-zA-Z0-9]+)@",
        lambda m: html.escape(
            str(
                {
                    "COUNT": count,
                    "YEAR": data["edition"],
                    "STACK": len(data["tools"]) - count,
                    **labels,
                }[m[1]]
            ).format(**values)
        ),
        page,
    )
    page = page.replace(
        "DATA_HERE", json.dumps(payload, ensure_ascii=False).replace("<", r"\u003c")
    )
    (out / filename("index", lang, ".html")).write_bytes(page.encode("utf-8"))
    (out / catfile).write_bytes(
        (json.dumps(local, ensure_ascii=False, indent=2) + "\n").encode("utf-8")
    )


def generate(out):
    if out.absolute() in (SITE, ROOT):
        raise ValueError("Choose a separate output directory for the built website.")
    data = json.loads((ROOT / "catalog.json").read_text(encoding="utf-8"))
    generated = render(data)
    out.mkdir(exist_ok=True, parents=True)
    (out / "i18n").mkdir(exist_ok=True)
    for lang in LANGUAGES:
        generate_language(out, data, generated, lang)
        shutil.copyfile(ROOT / "i18n" / f"{lang}.json", out / "i18n" / f"{lang}.json")
    if (ROOT / "agent.json").read_text(encoding="utf-8") != generated["agent.json"]:
        raise ValueError("Run python build.py to update agent.json.")
    shutil.copyfile(ROOT / "agent.json", out / "agent.json")
    for name in ("cover.svg", "app.js", "style.css"):
        shutil.copyfile(SITE / name, out / name)
    shutil.copytree(SITE / "fonts", out / "fonts", dirs_exist_ok=True)
    print(f"Built {out} in {len(LANGUAGES)} languages.")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", type=Path, default=ROOT / "_site")
    args = parser.parse_args()
    generate(args.output)
