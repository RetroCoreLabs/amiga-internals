#!/usr/bin/env python3
"""Writes src/docs-site/mkdocs.yml: the page tree of the site, made from the files in src/docs.

Run from anywhere:   python3 src/eng/gen_nav.py          (writes the file)
                     python3 src/eng/gen_nav.py --check  (fails when the file is behind the pages)

Rules:
 - Only files git knows (tracked, or new and not ignored) become pages.
 - A page's name in the tree is its first "# " heading.
 - Sections come in the order of SECTIONS; a folder not named there comes after them, by name.
 - Inside a folder: index.md first (shown as "Overview"), then pages by name, then sub-folders.
"""
import os
import subprocess
import sys

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))
DOCS = os.path.join(ROOT, "src", "docs")
OUT = os.path.join(ROOT, "src", "docs-site", "mkdocs.yml")

# The order of the top of the tree. The two views come first: by machine, then by chip.
SECTIONS = ["machines", "chipsets", "chips", "components", "expansion", "file-formats", "software", "reference", "about"]


def pages():
    out = subprocess.run(["git", "-C", ROOT, "ls-files", "--cached", "--others", "--exclude-standard", "src/docs"],
                         check=True, capture_output=True, text=True).stdout
    found = []
    for line in out.splitlines():
        if line.endswith(".md") and os.path.exists(os.path.join(ROOT, line)):
            found.append(line[len("src/docs/"):])
    return sorted(found)


def title(rel):
    with open(os.path.join(DOCS, rel), encoding="utf-8") as f:
        for line in f:
            if line.startswith("# "):
                return line[2:].strip()
    sys.exit("no '# ' heading in src/docs/" + rel)


def quote(text):
    return '"' + text.replace('"', '\\"') + '"'


def emit(tree, prefix, depth, lines):
    pad = "  " * depth
    files = sorted(k for k, v in tree.items() if v is None)
    folders = sorted(k for k, v in tree.items() if v is not None)
    if depth == 1:
        folders = [s for s in SECTIONS if s in folders] + [s for s in folders if s not in SECTIONS]
    if "index.md" in files:
        files.remove("index.md")
        name = "Home" if depth == 1 else "Overview"
        lines.append(pad + "- " + quote(name) + ": " + prefix + "index.md")
    for name in files:
        lines.append(pad + "- " + quote(title(prefix + name)) + ": " + prefix + name)
    for name in folders:
        index = prefix + name + "/index.md"
        label = title(index) if "index.md" in tree[name] else name
        lines.append(pad + "- " + quote(label) + ":")
        emit(tree[name], prefix + name + "/", depth + 1, lines)


def build():
    tree = {}
    for rel in pages():
        node = tree
        parts = rel.split("/")
        for part in parts[:-1]:
            node = node.setdefault(part, {})
        node[parts[-1]] = None
    lines = ["# Written by src/eng/gen_nav.py from the files in src/docs. Do not edit; run the script.",
             "INHERIT: mkdocs.base.yml", "nav:"]
    emit(tree, "", 1, lines)
    return "\n".join(lines) + "\n"


def main():
    text = build()
    if "--check" in sys.argv:
        old = open(OUT, encoding="utf-8").read() if os.path.exists(OUT) else ""
        if old != text:
            sys.exit("src/docs-site/mkdocs.yml is behind the pages: run python3 src/eng/gen_nav.py")
        return
    with open(OUT, "w", encoding="utf-8") as f:
        f.write(text)


if __name__ == "__main__":
    main()
