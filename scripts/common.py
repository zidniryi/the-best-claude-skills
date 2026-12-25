"""Shared helpers. Standard library only."""
from __future__ import annotations

import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SKILLS = ROOT / "skills"

CATEGORIES = {
    "design": ("🎨", "Creative & Design"),
    "video-audio": ("🎬", "Video, Audio & Media"),
    "programming": ("💻", "Programming & Software Engineering"),
    "ai-agents": ("🤖", "AI & Agent Development"),
    "seo-marketing": ("📈", "SEO & Digital Marketing"),
    "cybersecurity": ("🔐", "Cybersecurity & Privacy"),
    "cloud-infrastructure": ("☁️", "Cloud & Infrastructure"),
    "crm-business": ("🤝", "CRM, Sales & Business"),
    "human-resources": ("👥", "HR & Recruitment"),
    "data-analytics": ("📊", "Data, Analytics & ML"),
    "product-docs": ("📝", "Product, Docs & Open Source"),
    "finance-legal": ("⚖️", "Finance & Legal"),
    "platforms": ("🧩", "Platforms: CMS, E-commerce, Web3, Games, No-Code"),
    "productivity-education": ("🎓", "Productivity, Education & Research"),
    "supply-chain": ("📦", "Supply Chain, Logistics & Manufacturing"),
    "real-estate-construction": ("🏗️", "Real Estate & Construction"),
    "travel-events": ("✈️", "Travel, Hospitality & Events"),
    "nonprofit-public": ("🌱", "Nonprofit & Public Sector"),
    "healthcare-admin": ("🏥", "Healthcare Administration"),
    "networking-it": ("🌐", "Networking & IT Administration"),
}


def frontmatter(text: str) -> tuple[dict[str, str], str]:
    """Parse the flat `key: value` frontmatter used in this repository."""
    match = re.match(r"\A---\n(.*?)\n---\n(.*)\Z", text, re.S)
    if not match:
        raise ValueError("missing or unterminated frontmatter")
    data: dict[str, str] = {}
    for line in match.group(1).splitlines():
        if not line.strip():
            continue
        key, sep, value = line.partition(":")
        if not sep or not re.fullmatch(r"[a-z-]+", key):
            raise ValueError(f"unsupported frontmatter line: {line!r}")
        value = value.strip()
        if value.startswith('"'):
            value = json.loads(value)
        elif ": " in value or value.startswith(("[", "{", "&", "*", "!", "|", ">", "'", "%", "@", "`")):
            raise ValueError(f"quote the value of {key!r}")
        data[key] = value
    return data, match.group(2)


def skill_dirs() -> list[Path]:
    return sorted(p.parent for p in SKILLS.glob("*/*/SKILL.md"))


def read(path: Path) -> str:
    return path.read_text(encoding="utf-8")
