#!/usr/bin/env python3
"""Validate every skills/<name>/SKILL.md (the connector serves only skills that pass). Exit 1 on any problem."""
import re
import sys
from pathlib import Path

NAME = re.compile(r"[a-z0-9][a-z0-9-]{0,47}")
HANDLE = re.compile(r"@?[A-Za-z0-9](?:[A-Za-z0-9-]{0,38})")
PLACEHOLDER = {"your name", "member or team name", "name", "author", "tbd", "todo", "unknown", "anonymous"}
MAX = 60_000          # the connector refuses bigger skills
SECRET = re.compile(r"(sk-[A-Za-z0-9]{20,}|rk_live_|ghp_[A-Za-z0-9]{20,}|-----BEGIN [A-Z ]*PRIVATE KEY)")


def problems(skill: Path):
    md = skill / "SKILL.md"
    if not NAME.fullmatch(skill.name):
        yield "folder name must be lowercase letters, digits and dashes"
    if not md.is_file():
        yield "missing SKILL.md"
        return
    text = md.read_text()
    fm = re.match(r"---\n(.*?)\n---\n", text, re.S)
    if not fm:
        yield "SKILL.md must start with --- frontmatter ---"
        return
    meta = dict(re.findall(r"^(\w+):\s*(.+)$", fm[1], re.M))
    if meta.get("name", "").strip("\"'") != skill.name:
        yield f"frontmatter name must be '{skill.name}'"
    clean = lambda k: meta.get(k, "").strip("\"' ")
    if not clean("description"):
        yield "frontmatter needs description"
    if not clean("author") or clean("author").lower() in PLACEHOLDER:
        yield "frontmatter needs author: your real name (members see it next to the skill)"
    if not HANDLE.fullmatch(clean("github")):
        yield "frontmatter needs github: your GitHub username (who to ask about this skill)"
    if len(text.encode()) > MAX:
        yield f"SKILL.md is over {MAX // 1000} KB"
    if SECRET.search(text):
        yield "looks like it contains a secret key"


def main(root=Path(__file__).parent / "skills"):
    bad = 0
    for skill in sorted(p for p in root.iterdir() if p.is_dir()):
        for p in problems(skill):
            print(f"{skill.name}: {p}")
            bad += 1
    print("ok" if not bad else f"{bad} problem(s)")
    return 1 if bad else 0


if __name__ == "__main__":
    sys.exit(main())
