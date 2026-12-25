#!/usr/bin/env python3
"""Generate docs/index.html, a searchable single-page catalog."""
import json

from common import CATEGORIES, ROOT, frontmatter, read, skill_dirs

PAGE = """<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>The Best Claude Skills: __TOTAL__ free Claude Code skills</title>
<meta name="description" content="Free, open-source Claude Code skills for coding, SEO, design, video, security, DevOps, HR and CRM. Search __TOTAL__ skills and install what you need.">
<link rel="canonical" href="https://zidniryi.space/the-best-claude-skills/">
<meta property="og:type" content="website">
<meta property="og:title" content="The Best Claude Skills">
<meta property="og:description" content="Free, open-source Claude Code skills for coding, SEO, design, video, security, DevOps, HR and CRM. Search __TOTAL__ skills and install what you need.">
<meta property="og:url" content="https://zidniryi.space/the-best-claude-skills/">
<meta property="og:image" content="https://zidniryi.space/the-best-claude-skills/cover.png">
<meta name="twitter:card" content="summary_large_image">
<link rel="icon" href="icon.svg" type="image/svg+xml">
<style>
:root { color-scheme: dark; --bg: #12141c; --card: #1a1d28; --line: #2b3040; --muted: #9aa3b8; --accent: #22c3a6; --accent2: #7c5cff; }
* { box-sizing: border-box; }
body { font: 16px/1.5 system-ui, "Segoe UI", sans-serif; margin: 0; background: radial-gradient(900px 420px at 15% -10%, #2a2160 0, transparent 70%), radial-gradient(700px 380px at 100% 0, #0f4a42 0, transparent 70%), var(--bg); color: #ffffff; min-height: 100vh; }
main { max-width: 1120px; margin: 0 auto; padding: 40px 20px; }
h1 { margin: 0; }
h1 img { display: block; max-width: 100%; height: auto; margin-left: -20px; }
.lead { color: var(--muted); font-size: 18px; margin: 12px 0 24px; }
input { font: inherit; width: 100%; padding: 16px 20px; border-radius: 14px; border: 1px solid var(--line); background: #0e1017; color: inherit; }
input:focus { outline: 2px solid var(--accent2); }
.chips { display: flex; flex-wrap: wrap; gap: 8px; margin: 16px 0; }
.chips button { font: inherit; font-size: 13px; color: inherit; background: var(--card); border: 1px solid var(--line); border-radius: 99px; padding: 5px 12px; cursor: pointer; }
.chips button[aria-pressed="true"] { background: var(--accent); border-color: var(--accent); color: #06211c; font-weight: 600; }
ul { list-style: none; padding: 0; display: grid; grid-template-columns: repeat(auto-fill, minmax(300px, 1fr)); gap: 12px; }
li { background: var(--card); border: 1px solid var(--line); border-top: 3px solid var(--accent2); border-radius: 14px; padding: 16px; }
li:nth-child(even) { border-top-color: var(--accent); }
li a { font-weight: 650; font-size: 17px; color: inherit; text-decoration: none; }
li a:hover { text-decoration: underline; }
li p { margin: 8px 0 0; font-size: 14px; color: #cbd1e0; }
.star { display: inline-flex; align-items: center; gap: 8px; margin: 0 0 20px; padding: 8px 16px; border-radius: 99px; border: 1px solid var(--line); background: var(--card); color: inherit; font-weight: 600; text-decoration: none; }
.star:hover, .star:focus-visible { border-color: var(--accent); }
.star b { border-left: 1px solid var(--line); padding-left: 10px; color: var(--accent); }
.muted { color: var(--muted); font-size: 13px; }
@media (max-width: 640px) { .chips { flex-wrap: nowrap; overflow-x: auto; padding-bottom: 6px; } .chips button { flex: none; } }
</style>
</head>
<body>
<main>
<h1><img src="logo.svg" width="570" height="200" alt="The Best Claude Skills: practical skills for real work"></h1>
<p class="lead">__TOTAL__ skills in __NCAT__ categories. Say what you need, find the skill.</p>
<a class="star" href="https://github.com/zidniryi/the-best-claude-skills">★ Star on GitHub <b id="stars" hidden></b></a>
<input id="q" type="search" placeholder="Try: wordpress slow" aria-label="Search skills">
<div class="chips" id="chips" role="group" aria-label="Category"></div>
<p class="muted" id="count" role="status"></p>
<ul id="list"></ul>
</main>
<script>
const SKILLS = __DATA__;
const CATEGORIES = __CATEGORIES__;
const q = document.getElementById("q"), chips = document.getElementById("chips");
let category = "";
const list = document.getElementById("list"), count = document.getElementById("count");
const owner = location.hostname.endsWith(".github.io") ? location.hostname.split(".")[0] : "";
// Opened from a clone: link to local files. Served on a custom domain: link to GitHub.
const repo = owner ? `${owner}/${location.pathname.split("/")[1]}` : "zidniryi/the-best-claude-skills";
const base = location.protocol === "file:" ? "../" : `https://github.com/${repo}/blob/main/`;
const el = (tag, text, cls) => Object.assign(document.createElement(tag), { textContent: text, className: cls || "" });
function render() {
  const words = q.value.toLowerCase().split(/\\s+/).filter(Boolean);
  const hits = SKILLS.filter(s => (!category || s.c === category) &&
    words.every(w => `${s.n} ${s.t} ${s.d} ${CATEGORIES[s.c]}`.toLowerCase().includes(w)));
  count.textContent = `${hits.length} of ${SKILLS.length} skills`;
  list.replaceChildren(...hits.map(s => {
    const li = el("li", ""), a = el("a", s.t);
    a.href = `${base}skills/${s.c}/${s.n}/SKILL.md`;
    li.append(a, el("div", `${CATEGORIES[s.c]} · ${s.n}`, "muted"), el("p", s.d));
    return li;
  }));
}
function select(key) {
  category = key;
  for (const b of chips.children) b.setAttribute("aria-pressed", b.dataset.key === key);
  render();
}
for (const [key, label] of [["", "All"], ...Object.entries(CATEGORIES)]) {
  const n = key ? SKILLS.filter(s => s.c === key).length : SKILLS.length;
  const b = el("button", `${label} ${n}`);
  b.type = "button";
  b.dataset.key = key;
  b.addEventListener("click", () => select(key));
  chips.append(b);
}
// Live star count; the button still works if GitHub is unreachable or rate limited.
fetch("https://api.github.com/repos/zidniryi/the-best-claude-skills")
  .then(r => r.ok ? r.json() : Promise.reject())
  .then(repo => {
    const stars = document.getElementById("stars");
    stars.textContent = repo.stargazers_count.toLocaleString("en");
    stars.hidden = false;
  })
  .catch(() => {});
const params = new URLSearchParams(location.search);
q.value = params.get("q") || "";
q.addEventListener("input", render);
select(params.get("category") || "");
</script>
</body>
</html>
"""


def embed(value):
    """JSON that is safe inside a script element."""
    return json.dumps(value, ensure_ascii=False).replace("<", "\\u003c")


def main():
    skills = []
    for d in skill_dirs():
        text = read(d / "SKILL.md")
        meta = frontmatter(text)[0]
        title = next((l[2:].strip() for l in text.splitlines() if l.startswith("# ")), d.name)
        summary = meta["description"].split(" Use this skill ")[0]
        trigger = meta["description"][len(summary):].replace(" Use this skill before answering whenever someone ", "")
        skills.append({"n": d.name, "c": d.parent.name, "t": title, "d": f"{summary} For when someone {trigger}" if trigger else summary})
    labels = {k: f"{v[0]} {v[1]}" for k, v in CATEGORIES.items()}
    page = PAGE.replace("__DATA__", embed(skills)).replace("__CATEGORIES__", embed(labels)).replace("__TOTAL__", str(len(skills))).replace("__NCAT__", str(len(labels)))
    logo = read(ROOT / "assets" / "logo.svg")
    (ROOT / "docs" / "logo.svg").write_text(logo, encoding="utf-8", newline="\n")
    # Tab icon: the card stack from the logo, without the wording.
    defs = logo[logo.index("<defs>"):logo.index("</defs>") + len("</defs>")]
    mark = logo[logo.index('<rect x="24"'):logo.index("</g>")]
    icon = f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="-4 -4 128 136">\n  {defs}\n  {mark}</svg>\n'
    (ROOT / "docs" / "icon.svg").write_text(icon, encoding="utf-8", newline="\n")
    (ROOT / "docs" / "index.html").write_text(page, encoding="utf-8", newline="\n")
    print(f"site: {len(skills)} skills")


if __name__ == "__main__":
    main()
