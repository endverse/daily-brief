#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Issue 080: build Feishu card spec from briefing.json + locked template."""
import json, re

REPO = "/Users/endverse/code/endverse/daily-brief"
TPL = "/Users/endverse/code/endverse/skills/skills/workflows/daily-brief/templates/card-template.json"
b = json.load(open(f"{REPO}/briefing.json", encoding="utf-8"))
spec = json.load(open(TPL, encoding="utf-8"))

spec["chat_id"] = "oc_18845bcfeabb63caffa3e86c69a96d6e"
spec["header"]["subtitle"] = "2026年12月12日 · 星期六 · 第080期"
spec["cover_image"] = "/Users/endverse/daily_brief_cover.png"
spec["button"]["url"] = "https://endverse.github.io/daily-brief/2026/2026-12-12.html"

def first_sents(text, n=2):
    parts = re.split(r'(?<=。)', text)
    return "".join(parts[:n]).strip()

lines = []
for i, h in enumerate(b["highlights"], 1):
    lines.append(f"{i}. **{h['title']}**\n{first_sents(h['summary'], 2)}")
highlights = "\n\n".join(lines)

GLANCE = {
 "🧠 模型与研究": "全开放 32B 摸到 IMO 奖牌线",
 "🧩 Agent & Skill": "Datasette 让 agent 拼 GraphQL 查询",
 "🧭 Agent 工具链": "Codex 默认 Astra；Crush 1.0 内置终端",
 "🏖️ 沙箱与运行时": "microsandbox：主机 keyring 托管凭据",
 "🛠️ AI 工程落地": "DoorDash 搜索成本 -98%；自写测试 3/4 失效",
 "📊 产品与商业": "Anthropic 路演：8.25 亿股、70–78 美元",
 "🤖☸️ K8s × AI": "vLLM Recipes 上 K8s，按卡型出 manifest",
 "☸️ K8s 核心技术": "Rook 1.20.11 修 5 个安全公告",
 "☸️ 社区与项目": "OTel 追踪 agent 工作流的打回重跑",
}
g = []
n_items = 0
for s in b["sections"]:
    for c in s["categories"]:
        n_items += len(c["items"])
        g.append(f"{c['emoji']} **{c['label'].split(' ', 1)[1]}**：{GLANCE[c['label']]}")
glance = "\n".join(g)
count_line = f"共 {len(b['highlights'])} 条重点 + {len(g)} 个板块 {n_items} 条精选 + {len(b['flash'])} 条快讯 · 数据源覆盖 72 小时"

spec["blocks"][0]["content"] = "**🔥 今日重点**\n\n" + highlights
spec["blocks"][2]["content"] = "**📌 今日看点**\n\n" + glance
spec["blocks"][3]["content"] = count_line

blob = json.dumps({k: v for k, v in spec.items() if k != "_comment"}, ensure_ascii=False)
left = re.findall(r'\{(date|issue|cover|highlights|glance|count_line|page_url)\}', blob)
assert not left, f"leftover placeholders: {left}"
assert "08:30" in spec["footer"], "footer must say 08:30"
assert spec["chat_id"] == "oc_18845bcfeabb63caffa3e86c69a96d6e"
assert "2026/2026-12-12.html" in spec["button"]["url"]
json.dump(spec, open(f"{REPO}/spec.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
print("spec.json written; placeholders OK; footer OK")
print("count_line:", count_line)
print("highlights chars:", len(highlights), "| glance chars:", len(glance))
