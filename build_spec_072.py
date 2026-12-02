#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Build spec.json for issue 072 from briefing.json + the locked card template."""
import json, re, shutil

TPL = "/Users/endverse/code/endverse/skills/skills/workflows/daily-brief/templates/card-template.json"
shutil.copyfile(TPL, "spec.json")
spec = json.load(open("spec.json"))
b = json.load(open("briefing.json"))

date_label = b["date_label"]                      # 2026 年 12 月 2 日 · 星期三
issue = f'{b["issue"]:03d}'

# highlights block: numbered bold title + summary (first sentence subset)
hl_lines = []
for i, h in enumerate(b["highlights"], 1):
    hl_lines.append(f"{i}. **{h['title']}**\n{h['summary']}")
highlights = "\n\n".join(hl_lines)

# glance: per category, emoji + bold label + one-line hook
glance_lines = []
for sec in b["sections"]:
    for c in sec["categories"]:
        items = c["items"]
        if not items:
            continue
        hook = items[0]["title"]
        hook = hook.split("：")[0] if len(hook) > 40 else hook
        glance_lines.append(f"{c['emoji']} **{c['title'].replace(c['emoji']+' ', '')}** — {hook}")
glance = "\n".join(glance_lines)

n_hl = len(b["highlights"])
n_all = sum(len(c["items"]) for s in b["sections"] for c in s["categories"])
n_cat = sum(1 for s in b["sections"] for c in s["categories"])
count_line = f"共{n_hl}条重点 + {n_all}条精选（{n_cat}个板块）+ {len(b['flash'])}条快讯 · 数据源覆盖72小时"

page_url = f"https://endverse.github.io/daily-brief/2026/2026-12-02.html"

subs = {
    "{date}": date_label,
    "{issue}": issue,
    "{cover}": "/Users/endverse/daily_brief_cover.png",
    "{highlights}": highlights,
    "{glance}": glance,
    "{count_line}": count_line,
    "{page_url}": page_url,
}

def fill(o):
    if isinstance(o, str):
        for k, v in subs.items():
            o = o.replace(k, v)
        return o
    if isinstance(o, list):
        return [fill(x) for x in o]
    if isinstance(o, dict):
        return {k: fill(v) for k, v in o.items()}
    return o

spec = fill(spec)
spec["chat_id"] = "oc_18845bcfeabb63caffa3e86c69a96d6e"
json.dump(spec, open("spec.json", "w"), ensure_ascii=False, indent=1)

raw = open("spec.json").read()
body = json.dumps({k: v for k, v in spec.items() if k != "_comment"}, ensure_ascii=False)
left = re.findall(r"\{[a-z_]+\}", body)
assert not left, f"leftover placeholders: {left}"
assert "08:30" in spec["footer"]
assert spec["chat_id"] == "oc_18845bcfeabb63caffa3e86c69a96d6e"
assert "2026/2026-12-02.html" in spec["button"]["url"]
print("spec ok · placeholders none · chat_id", spec["chat_id"])
print("count_line:", count_line)
print("subtitle:", spec["header"]["subtitle"])
