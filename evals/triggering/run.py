#!/usr/bin/env python3
"""Do skills still trigger with every category installed? Needs the `claude` CLI and uses your quota.

Each line of cases.tsv is: expected category/skill (alternatives split by |, - for none), tab, request.
Misses are rerun with only the expected category installed, to separate wording from crowding.
"""
import concurrent.futures as cf
import json
import pathlib
import shutil
import subprocess
import tempfile

HERE = pathlib.Path(__file__).resolve().parent
D = pathlib.Path(tempfile.mkdtemp(prefix="triggering-"))
(D / "work").mkdir()
for cat in sorted((HERE.parents[1] / "skills").iterdir()):
    if cat.is_dir():
        plugin = D / "plugins" / cat.name
        shutil.copytree(cat, plugin / "skills", ignore=shutil.ignore_patterns("README.md"))
        (plugin / ".claude-plugin").mkdir()
        (plugin / ".claude-plugin" / "plugin.json").write_text(
            json.dumps({"name": cat.name, "description": cat.name, "version": "1.0.0"}))
cases = [line.split("\t") for line in (HERE / "cases.tsv").read_text().splitlines() if line]
allp = sorted((D/"plugins").iterdir())
def run(i, model, plugins, tag):
    args = ["claude","-p",cases[i][1],"--model",model,"--setting-sources","","--strict-mcp-config",
            "--no-session-persistence","--tools","Skill","--max-turns","2","--output-format","stream-json","--verbose"]
    for p in plugins: args += ["--plugin-dir", str(p)]
    out = subprocess.run(args, cwd=D/"work", capture_output=True, text=True, stdin=subprocess.DEVNULL, timeout=300).stdout
    skills, cost, ok = [], 0, False
    for l in out.splitlines():
        try: j = json.loads(l)
        except ValueError: continue
        if j.get("type") == "assistant":
            skills += [c["input"].get("skill","") for c in j["message"]["content"] if c.get("type")=="tool_use" and c["name"]=="Skill"]
        if j.get("type") == "result": cost, ok = j.get("total_cost_usd",0), j.get("subtype") in ("success","error_max_turns") and not j.get("api_error_status")
    r = dict(i=i, model=model, tag=tag, expect=cases[i][0], prompt=cases[i][1], skills=skills, cost=cost, ok=ok)
    with open(D/"results.jsonl","a") as f: f.write(json.dumps(r)+"\n")
    return r
def hit(r):
    got = [s.replace(":","/") for s in r["skills"]]
    if r["expect"] == "-": return not [s for s in got if "/" in s]
    return any(g in r["expect"].split("|") for g in got)
with cf.ThreadPoolExecutor(4) as ex:
    res = [f.result() for f in [ex.submit(run,i,m,allp,"all") for m in ("haiku","sonnet") for i in range(len(cases))]]
    misses = [r for r in res if r["expect"]!="-" and not hit(r)]
    iso = [f.result() for f in [ex.submit(run,r["i"],r["model"],[D/"plugins"/r["expect"].split("/")[0]],"one") for r in misses]]
for m in ("haiku","sonnet"):
    a=[r for r in res if r["model"]==m and r["expect"]!="-"]; u=[r for r in res if r["model"]==m and r["expect"]=="-"]
    o=[r for r in iso if r["model"]==m]
    print(m, "target", sum(map(hit,a)), "/", len(a), "| any skill", sum(bool(r["skills"]) for r in a), "| unrelated loaded nothing", sum(map(hit,u)), "/", len(u),
          "| misses rerun with one category:", sum(map(hit,o)), "/", len(o), "| errors", sum(not r["ok"] for r in res+iso if r["model"]==m))
for r in res+iso:
    if not hit(r): print(r["tag"], r["model"], r["expect"], "->", r["skills"] or "none")
print("cost", round(sum(r["cost"] for r in res+iso),3))
print("raw results:", D / "results.jsonl")
