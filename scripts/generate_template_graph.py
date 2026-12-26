#!/usr/bin/env python3
"""Update the README Mermaid graph from publicly declared synchronizer edges."""

import json
import os
import re
from pathlib import Path
from urllib.error import HTTPError
from urllib.parse import quote
from urllib.request import Request, urlopen

OWNER = "disafronov"
START = "<!-- TEMPLATE-GRAPH:START -->"
END = "<!-- TEMPLATE-GRAPH:END -->"
NAME = re.compile(r"[A-Za-z0-9-]+/[A-Za-z0-9_.-]+")
SYNC = re.compile(r"template_sync(?:-.+)?|update_list-sync")


def fetch(url):
    headers = {"Accept": "application/vnd.github+json", "User-Agent": "template-graph"}
    token = os.environ.get("GH_TOKEN")
    if token and url.startswith("https://api.github.com/"):
        headers["Authorization"] = f"Bearer {token}"
    with urlopen(Request(url, headers=headers), timeout=30) as response:
        return response.read().decode("utf-8")


def public_repositories():
    page = 1
    while True:
        result = json.loads(fetch(
            f"https://api.github.com/users/{OWNER}/repos?type=owner&per_page=100&page={page}"
        ))
        if not isinstance(result, list):
            raise ValueError("Unexpected GitHub API response")
        yield from result
        if len(result) < 100:
            break
        page += 1


def references(content):
    values = [
        line.strip() for line in content.splitlines()
        if line.strip() and not line.lstrip().startswith("#")
    ]
    if any(not NAME.fullmatch(value) for value in values):
        raise ValueError("Invalid repository reference in public synchronizer config")
    return values


def collect():
    edges = set()
    found = 0
    for repo in public_repositories():
        name = repo["name"]
        if (repo["private"] or repo["fork"] or repo["archived"]
                or name == "template_sync-template"
                or not SYNC.fullmatch(name)):
            continue
        found += 1
        base = f"https://api.github.com/repos/{OWNER}/{quote(name)}/contents"
        def read_config(path):
            response = json.loads(fetch(f"{base}/{path}"))
            import base64
            return base64.b64decode(response["content"]).decode("utf-8")
        sources = references(read_config("template.repo"))
        consumers = references(read_config("repos.list"))
        if len(sources) != 1 or not consumers:
            raise ValueError(f"Invalid configuration: {name}")
        source = sources[0]
        for consumer in consumers:
            if consumer != source and consumer != repo["full_name"]:
                edges.add((source, consumer, name))
    if not found or not edges:
        raise ValueError("No public synchronizers or propagation edges found")
    return edges


def render(edges):
    nodes = sorted({item for source, target, _ in edges for item in (source, target)})
    sources = {source for source, _, _ in edges}
    ids = {name: f"n{i}" for i, name in enumerate(nodes)}
    lines = ["\`\`\`mermaid", "flowchart LR"]
    for name in nodes:
        # Node labels come from validated repository identifiers, not arbitrary Markdown.
        label = name.removeprefix(f"{OWNER}/")
        cls = "template" if name in sources else "receiver"
        lines.append(f'    {ids[name]}["{label}"]:::{cls}')
        lines.append(f'    click {ids[name]} "https://github.com/{name}"')
    for source, target, synchronizer in sorted(edges):
        lines.append(f'    {ids[source]} -->|"{synchronizer}"| {ids[target]}')
    lines.extend([
        "    classDef template fill:#dbeafe,stroke:#2563eb,color:#1e3a8a,stroke-width:2px",
        "    classDef receiver fill:#f3f4f6,stroke:#9ca3af,color:#111827",
        "\`\`\`",
    ])
    return "\n".join(lines)


def main():
    path = Path("README.md")
    original = path.read_text(encoding="utf-8")
    if original.count(START) != 1 or original.count(END) != 1:
        raise ValueError("Exactly one template graph marker pair is required")
    before, remainder = original.split(START, 1)
    _, after = remainder.split(END, 1)
    generated = render(collect())
    updated = before + START + "\n" + generated + "\n" + END + after
    if updated != original:
        path.write_text(updated, encoding="utf-8")


if __name__ == "__main__":
    main()
