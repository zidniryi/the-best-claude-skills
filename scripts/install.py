#!/usr/bin/env python3
"""Copy skills into a Claude Code skills folder (which must be flat).

Examples:
  python scripts/install.py --list
  python scripts/install.py pull-request-review api-design
  python scripts/install.py --category seo-marketing --project ../my-app
  python scripts/install.py --pack web-agency
  python scripts/install.py --search wordpress slow
"""
from __future__ import annotations

import argparse
import shutil
import sys
from pathlib import Path

from common import CATEGORIES, frontmatter, read, skill_dirs

# Small sets for common jobs, so nobody has to install everything.
PACKS = {
    "web-agency": ["technical-seo-audit", "on-page-seo", "core-web-vitals", "landing-page-design",
                   "wordpress-performance", "wordpress-security-hardening", "business-proposal"],
    "developer": ["systematic-debugging", "pull-request-review", "test-strategy", "verify-before-done",
                  "sql-optimization", "secure-code-review", "commit-and-pr-writing"],
    "marketing": ["keyword-research", "seo-content-brief", "copywriting", "social-media-calendar",
                  "email-marketing", "marketing-reporting", "conversion-rate-optimization"],
    "small-business": ["business-proposal", "pricing-strategy", "bookkeeping-reconciliation",
                       "google-business-profile", "customer-support-triage", "contract-review"],
    "hr": ["job-description", "resume-screening", "structured-interview", "employee-onboarding",
           "performance-review"],
}


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("names", nargs="*", help="skill names to install")
    parser.add_argument("--category", choices=sorted(CATEGORIES), help="install a whole category")
    parser.add_argument("--pack", choices=sorted(PACKS), help="install a starter pack")
    parser.add_argument("--search", nargs="+", metavar="WORD", help="find skills by words in name or description")
    parser.add_argument("--project", type=Path, help="install into PROJECT/.claude/skills instead of ~/.claude/skills")
    parser.add_argument("--force", action="store_true", help="replace skills that already exist")
    parser.add_argument("--list", action="store_true", help="list available skills")
    args = parser.parse_args()

    skills = {folder.name: folder for folder in skill_dirs()}
    if args.list:
        for name, folder in sorted(skills.items(), key=lambda item: (item[1].parent.name, item[0])):
            print(f"{folder.parent.name:24} {name}")
        return 0

    if args.search:
        words = [word.lower() for word in args.search]
        for name, folder in sorted(skills.items()):
            description = frontmatter(read(folder / "SKILL.md"))[0]["description"]
            if all(word in f"{name} {description}".lower() for word in words):
                print(f"{name:34} {description.split(' Use this skill ')[0]}")
        return 0

    unknown = [name for name in args.names if name not in skills]
    if unknown:
        print(f"Unknown skill(s): {', '.join(unknown)}. Try --list.", file=sys.stderr)
        return 1
    wanted = [skills[name] for name in args.names]
    if args.category:
        wanted += [f for f in skills.values() if f.parent.name == args.category and f not in wanted]
    if args.pack:
        wanted += [skills[n] for n in PACKS[args.pack] if skills[n] not in wanted]
    if not wanted:
        parser.print_help()
        return 1

    base = (args.project or Path.home()) / ".claude" / "skills"
    base.mkdir(parents=True, exist_ok=True)
    for folder in wanted:
        target = base / folder.name
        if target.exists():
            if not args.force:
                print(f"skip     {folder.name} (exists, use --force)")
                continue
            shutil.rmtree(target)
        shutil.copytree(folder, target)
        print(f"install  {folder.name} -> {target}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
