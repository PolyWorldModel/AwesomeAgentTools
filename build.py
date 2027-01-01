"""Render the GitHub directory. Run with --check for a read-only consistency test."""

from pathlib import Path
import argparse
import json
import posixpath
from urllib.parse import urlsplit

ROOT = Path(__file__).absolute().parent
SECTIONS = (
    "Coding agents",
    "Personal agents",
    "Software delivery",
    "Agent frameworks",
    "Browsers and devices",
    "Search and research",
    "MCP and app integrations",
    "Workflow automation",
    "Documents and data",
    "Retrieval and memory",
    "Inference and execution",
    "Evaluation and tracing",
    "Voice and media",
)
STACK = (
    "Build and test",
    "Application frameworks",
    "Storage and queues",
    "Hosting and networking",
    "Desktop utilities",
    "Hardware",
)
CHOICES = (
    (
        "Read a paper",
        "MinerU",
        "equations and tables in a PDF",
        "arXiv MCP",
        "sections from the original LaTeX",
    ),
    (
        "Browse the web",
        "Jina Reader",
        "text from one URL",
        "Agent Browser",
        "clicks and form interactions",
    ),
    (
        "Connect an app",
        "Composio",
        "existing connectors",
        "FastMCP",
        "your own Python functions",
    ),
    (
        "Remember context",
        "Mem0",
        "user preferences",
        "Graphiti",
        "relationships that change over time",
    ),
    (
        "Run generated code",
        "E2B",
        "managed sandboxes",
        "OpenSandbox",
        "self-hosted sandboxes",
    ),
    (
        "Investigate a failure",
        "Langfuse",
        "a trace of one run",
        "Promptfoo",
        "a repeatable regression test",
    ),
)


def link(t):
    return f"[{t['name']}]({t['url']})"


def slug(s):
    return s.lower().replace(" ", "-")


def validate(data):
    if set(data) != {"edition", "tools"}:
        raise ValueError("Expected edition and tools")
    names, urls = set(), set()
    for t in data["tools"]:
        if set(t) != {"name", "category", "entry", "url", "use"}:
            raise ValueError("Invalid tool fields")
        name, url = t["name"].casefold(), t["url"].casefold().rstrip("/")
        if not name or name in names or url in urls:
            raise ValueError(f"Duplicate or missing entry: {name}")
        names.add(name)
        urls.add(url)
        if (
            not url.startswith("https://")
            or not urlsplit(url).netloc
            or not t["use"].strip()
        ):
            raise ValueError(name)
        if any(c in t[k] for k in ("name", "url", "use", "entry") for c in "|\n\r<>"):
            raise ValueError(name)
        if not name.strip() or url != url.strip() or any(c.isspace() for c in url):
            raise ValueError(name)
        if t["category"] not in SECTIONS + STACK:
            raise ValueError(t["category"])
        if not t["entry"].strip() or (t["entry"] == "Supporting") != (
            t["category"] in STACK
        ):
            raise ValueError(name)
    if set(SECTIONS + STACK) != {t["category"] for t in data["tools"]}:
        raise ValueError("Missing section")


LANGUAGES = {"en": "English", "zh-CN": "简体中文", "ja": "日本語", "ko": "한국어"}
PAGES = "https://polyworldmodel.github.io/AwesomeAgentTools/"
DISCORD = "https://discord.gg/3MFVmUaV7B"


def doc_name(kind, lang):
    return kind + ".md" if lang == "en" else f"docs/i18n/{kind}.{lang}.md"


def filename(stem, lang, suffix):
    return stem + ("" if lang == "en" else "." + lang) + suffix


def switcher(kind, lang):
    return " · ".join(
        f"**{label}**"
        if key == lang
        else f"[{label}]({posixpath.relpath(doc_name(kind, key), posixpath.dirname(doc_name(kind, lang)) or '.')})"
        for key, label in LANGUAGES.items()
    )


def locale(lang, data):
    item = json.loads((ROOT / "i18n" / f"{lang}.json").read_text(encoding="utf-8"))
    labels = item["labels"]
    if lang != "en":
        names = {t["name"] for t in data["tools"]}
        if names != set(item["uses"]):
            raise ValueError(
                f"{lang}: missing or extra tools {names ^ set(item['uses'])}"
            )
        if any(
            not v.strip() or any(c in v for c in "|\n\r<>")
            for v in item["uses"].values()
        ):
            raise ValueError(f"{lang}: empty or invalid translation")
    return labels, item.get("uses", {})


TASKS = {
    "trip": {
        "goal": "Build a travel itinerary from flight and hotel confirmations.",
        "tools": {
            "Himalaya": "Read an available mailbox or a local Maildir.",
            "Google Workspace MCP": "Use an authorized Gmail connection.",
        },
        "deliver": "Sort by local time, cite the confirmations and omit duplicates, cancellations and superseded bookings.",
    },
    "video": {
        "goal": "Cut a standalone 30-second interview highlight with Chinese subtitles.",
        "tools": {
            "faster-whisper": "Transcribe locally and select a complete exchange by timestamp.",
            "Whisper": "Transcribe speech and locate complete thoughts with timestamps.",
            "FFmpeg": "Trim the selected interval and add timed subtitles.",
        },
        "deliver": "Review the transcript, translate if necessary, and verify clip length, speech and subtitle timing.",
    },
    "orders": {
        "goal": "Compare store orders by sales channel for two weeks.",
        "tools": {
            "DuckDB": "Combine CSV exports and aggregate comparable weeks by sales channel."
        },
        "deliver": "Check duplicates and cancellations. Report channel deltas, the largest drop and the reconciled total.",
    },
    "web": {
        "goal": "Diagnose an unresponsive submit button.",
        "tools": {
            "Chrome DevTools MCP": "Compare click and submit events with the outgoing request and response."
        },
        "deliver": "Use a test form. Distinguish a missed click, a missing request and an HTTP error. Report the observed evidence.",
    },
}


def task_labels(lang):
    return json.loads((ROOT / "i18n" / f"{lang}.json").read_text(encoding="utf-8"))[
        "tasks"
    ]


def agent_manifest(data):
    manifest = {
        "name": "AwesomeAgentTools",
        "edition": data["edition"],
        "purpose": "Choose a tool for a specific step in the user's task.",
        "catalog": "catalog.json",
        "languages": {lang: f"i18n/{lang}.json" for lang in LANGUAGES},
        "lookup": [
            "Read catalog.json relative to this file. No installation is needed to look up tools.",
            "Look up the task key in the language file under tasks by title, request or keyword. Follow the matching tasks entry in this file. Apply it to the user's inputs, not the illustrated result.",
            "Match the task to a category and use. Check entry for a compatible interface and url for the official project. Supporting entries are infrastructure or equipment.",
            "For a localized description, look up uses[tool.name] in the requested language file. English descriptions are in the catalog.",
        ],
        "use": [
            "Prefer a tool already available to the user. If one is missing, use the task examples below or search the full catalog. Recommend the best fit for the input, desired output and constraints.",
            "Check availability and requirements before use. A listing does not install a tool or grant access. Ask before installing, authorizing access or incurring a charge.",
            "If the task is to get work done, use available authorized tools and verify the result. If the task is to choose a tool, give a brief reason and its official URL.",
            "If asked to learn the repository, verify that a sample entry can be read. Do not claim future recall unless the host supports it and the reference was saved with permission.",
        ],
        "tasks": TASKS,
        "examples": [
            {
                "task": task,
                "options": [
                    {"when": left_use, "tool": left},
                    {"when": right_use, "tool": right},
                ],
            }
            for task, left, left_use, right, right_use in CHOICES
        ],
    }
    return json.dumps(manifest, indent=2, ensure_ascii=False) + "\n"


def render(data):
    validate(data)
    names = {tool["name"] for tool in data["tools"] if tool["category"] in SECTIONS}
    for task in TASKS.values():
        if not set(task["tools"]) <= names:
            raise ValueError(task["tools"])
    result = {"agent.json": agent_manifest(data)}
    for lang in LANGUAGES:
        tasks = task_labels(lang)
        if set(tasks) != set(TASKS) or any(
            not all(t.get(k) for k in ("title", "request", "result", "keywords"))
            for t in tasks.values()
        ):
            raise ValueError(f"{lang}: incomplete task translations")
        for key, task in tasks.items():
            if set(task["steps"]) != set(TASKS[key]["tools"]):
                raise ValueError(f"{lang}: inconsistent tools for {key}")
        labels, uses = locale(lang, data)
        if lang == "en":
            keys = set(labels)
        if set(labels) != keys or not all(x.strip() for x in labels.values()):
            raise ValueError(f"{lang}: incomplete labels")
        result.update(render_language(data, lang, labels, uses))
    return result


def render_language(data, lang, labels, uses):
    def tr(key):
        return labels[key]

    def target(kind):
        return posixpath.basename(doc_name(kind, lang))

    prefix = "" if lang == "en" else "../../"
    url = PAGES if lang == "en" else PAGES + filename("index", lang, ".html")
    catalog = (
        "catalog.json" if lang == "en" else PAGES + filename("catalog", lang, ".json")
    )
    contents_id = slug(tr("Contents"))
    by_name = {t["name"]: t for t in data["tools"]}
    tools = sorted(by_name.values(), key=lambda t: t["name"].casefold())
    groups = {
        cat: [t for t in tools if t["category"] == cat] for cat in SECTIONS + STACK
    }
    count = sum(len(groups[c]) for c in SECTIONS)
    support = len(tools) - count

    def jump(cat):
        return f"[{tr(cat)}](#{slug(tr(cat))})"

    def sections(cats):
        blocks = []
        for cat in cats:
            block = [f"## {tr(cat)}", ""]
            for t in groups[cat]:
                marker = "" if cat in STACK else f" · `{t['entry']}`"
                use = uses.get(t["name"], t["use"])
                block.append(f"- **{link(t)}**{marker} — {use}")
            blocks.append(
                "\n".join(block) + f"\n\n[↑ {tr('Contents')}](#{contents_id})"
            )
        return "\n\n".join(blocks)

    contents = "\n".join(
        f"- **{tr(label)}** · " + " · ".join(map(jump, SECTIONS[a:b]))
        for label, a, b in (
            ("Build", 0, 4),
            ("Connect", 4, 8),
            ("Retrieve", 8, 10),
            ("Run", 10, 13),
        )
    )
    index = "\n".join(f"- {jump(cat)} ({len(groups[cat])})" for cat in STACK)
    rows = "\n".join(
        f"| {tr(task)} | {link(by_name[a])}{tr('for')}{tr(why)} | {link(by_name[b])}{tr('for')}{tr(other)} |"
        for task, a, why, b, other in CHOICES
    )
    tasks = task_labels(lang)
    examples = "\n".join(
        f"| [{tasks[key]['title']}]({url}?task={key}#index) · {tasks[key]['request']} | {tasks[key]['result']} |"
        for key in TASKS
    )
    readme = f"""[![Awesome Agent Tools — {tr("edition").format(year=data["edition"])}]({prefix}site/cover.svg)]({url})

{switcher("README", lang)} · [Discord]({DISCORD})

{tr("summary").format(count=count, categories=len(SECTIONS))}

{tr("searchTitle")}　[{url}]({url}#index)

## {tr("tryTasks")}

| {tr("taskHeading")} | {tr("outcome")} |
| --- | --- |
{examples}

## {tr("how")}

{tr("send")}

> {tr("request")}
>
> [https://github.com/PolyWorldModel/AwesomeAgentTools](https://github.com/PolyWorldModel/AwesomeAgentTools)

{tr("firstRun")}

{tr("access")}

## {tr("Contents")}

- [{tr("Choose by task")}](#{slug(tr("Choose by task"))})
{contents}
- **{tr("Stack")}** · [{tr("Libraries, infrastructure and devices")} ({support})]({target("STACK")})

## {tr("Choose by task")}

| {tr("Task")} | {tr("Start here")} | {tr("Also consider")} |
| --- | --- | --- |
{rows}

{sections(SECTIONS)}

---

[{tr("agentLink")}]({prefix}agent.json) · [{tr("JSON catalog")}]({catalog}) · [{tr("Contribute")}]({target("CONTRIBUTING")})
"""
    stack = f"""{switcher("STACK", lang)}

# {tr("Supporting stack")}

[{tr("Back to Awesome Agent Tools")}]({target("README")})

{tr("Libraries, infrastructure and devices for developing and running agents.")}

## {tr("Contents")}

{index}

{sections(STACK)}
"""
    return {doc_name("README", lang): readme, doc_name("STACK", lang): stack}


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--check", action="store_true")
    args = parser.parse_args()
    data = json.loads((ROOT / "catalog.json").read_text(encoding="utf-8"))
    for filename, body in render(data).items():
        path = ROOT / filename
        if args.check:
            if path.read_text(encoding="utf-8") != body:
                raise SystemExit(f"Out of date: {filename}")
        else:
            path.parent.mkdir(parents=True, exist_ok=True)
            path.write_bytes(body.encode("utf-8"))
    print(f"OK · {len(data['tools'])} unique entries")
