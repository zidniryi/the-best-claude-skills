#!/usr/bin/env python3
"""Validate skills, names, links, and the plugin marketplace. Exit 1 on any error."""
from __future__ import annotations

import json
import re
import sys

from common import CATEGORIES, ROOT, SKILLS, frontmatter, read, skill_dirs

ALLOWED_KEYS = {"name", "description", "license", "compatibility", "metadata", "allowed-tools"}
SECTIONS = [
    "## Purpose", "## When to use", "## Instructions and workflow", "## Best practices",
    "## Example", "## Output format", "## Common mistakes", "## Limitations",
]
NAME_RE = re.compile(r"[a-z0-9]+(-[a-z0-9]+)*")
# Names of Claude Code built-in commands and skills; a clash hides one of the two.
BUILTIN_NAMES = {"code-review", "security-review", "review", "init", "simplify", "run", "loop", "schedule"}
LINK_RE = re.compile(r"\[[^\]]*\]\(([^)\s]+)\)")


def strip_code(text: str) -> str:
    text = re.sub(r"^```.*?^```", "", text, flags=re.S | re.M)
    return re.sub(r"`[^`\n]*`", "", text)


def anchors(text: str) -> set[str]:
    body = re.sub(r"^```.*?^```", "", text, flags=re.S | re.M)
    found = set()
    for heading in re.findall(r"^#{1,6}\s+(.+)$", body, re.M):
        slug = re.sub(r"[^\w\- ]", "", heading.strip().lower()).replace(" ", "-")
        found.add(slug)
    found.update(re.findall(r'<a (?:id|name)="([^"]+)"', body))
    return found


def check_skills(errors: list[str]) -> None:
    names: dict[str, str] = {}
    descriptions: dict[str, str] = {}
    for folder in sorted(SKILLS.glob("*/*")):
        if folder.is_dir() and not (folder / "SKILL.md").exists():
            errors.append(f"{folder.relative_to(ROOT)}: missing SKILL.md")
    for folder in skill_dirs():
        where = (folder / "SKILL.md").relative_to(ROOT).as_posix()
        try:
            meta, body = frontmatter(read(folder / "SKILL.md"))
        except ValueError as exc:
            errors.append(f"{where}: {exc}")
            continue
        name, description = meta.get("name", ""), meta.get("description", "")
        if folder.parent.name not in CATEGORIES:
            errors.append(f"{where}: unknown category {folder.parent.name!r}")
        if set(meta) - ALLOWED_KEYS:
            errors.append(f"{where}: unexpected keys {sorted(set(meta) - ALLOWED_KEYS)}")
        if name != folder.name:
            errors.append(f"{where}: name {name!r} does not match directory")
        if not NAME_RE.fullmatch(name) or len(name) > 64:
            errors.append(f"{where}: invalid name {name!r}")
        if "claude" in name or "anthropic" in name:
            errors.append(f"{where}: name uses a reserved word")
        if not 1 <= len(description) <= 1024 or "<" in description:
            errors.append(f"{where}: description must be 1-1024 characters without '<'")
        if "use " not in description.lower():
            errors.append(f"{where}: description should say when to use the skill")
        if name in BUILTIN_NAMES:
            errors.append(f"{where}: name {name!r} clashes with a Claude Code built-in")
        if name in names:
            errors.append(f"{where}: duplicate name, also in {names[name]}")
        if description in descriptions:
            errors.append(f"{where}: duplicate description, also in {descriptions[description]}")
        names[name], descriptions[description] = where, where
        # Headings inside code blocks (output templates) are not document sections.
        body = re.sub(r"^```.*?^```", lambda m: m.group().replace("\n## ", "\n.. "), body, flags=re.S | re.M)
        position = 0
        for section in SECTIONS:
            found = body.find(f"\n{section}\n", position)
            if found < 0:
                errors.append(f"{where}: missing or out-of-order section {section!r}")
                continue
            position = found + 1
            content = body[found + len(section) + 2:].split("\n## ")[0].strip()
            if len(content) < 20:
                errors.append(f"{where}: section {section!r} is nearly empty")
        if body.count("\n") > 500:
            errors.append(f"{where}: longer than 500 lines")


def check_links(errors: list[str]) -> None:
    for path in ROOT.rglob("*.md"):
        if ".git" in path.parts:
            continue
        text = read(path)
        for link in LINK_RE.findall(strip_code(text)):
            if re.match(r"[a-z]+:", link):
                continue
            target, _, anchor = link.partition("#")
            resolved = (path.parent / target).resolve() if target else path
            where = path.relative_to(ROOT).as_posix()
            if not resolved.exists():
                errors.append(f"{where}: broken link {link}")
            elif anchor and resolved.suffix == ".md" and anchor not in anchors(read(resolved)):
                errors.append(f"{where}: missing anchor {link}")


def check_marketplace(errors: list[str]) -> None:
    data = json.loads(read(ROOT / ".claude-plugin" / "marketplace.json"))
    listed = []
    for plugin in data["plugins"]:
        listed += [skill.removeprefix("./") for skill in plugin.get("skills", [])]  # external plugins list none
    actual = [folder.relative_to(ROOT).as_posix() for folder in skill_dirs()]
    if sorted(listed) != actual:
        errors.append("marketplace.json is out of date: run python scripts/build_index.py")


def main() -> int:
    errors: list[str] = []
    check_skills(errors)
    check_links(errors)
    check_marketplace(errors)
    for error in errors:
        print(f"ERROR {error}")
    print(f"{len(skill_dirs())} skills checked, {len(errors)} error(s)")
    return 1 if errors else 0


if __name__ == "__main__":
    sys.exit(main())
