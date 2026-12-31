#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Issue 095: build Feishu card spec from briefing.json + locked template."""
import json, re

REPO = "/Users/endverse/code/endverse/daily-brief"
TPL = "/Users/endverse/code/endverse/skills/skills/workflows/daily-brief/templates/card-template.json"
b = json.load(open(f"{REPO}/briefing.json", encoding="utf-8"))
spec = json.load(open(TPL, encoding="utf-8"))

spec["chat_id"] = "oc_18845bcfeabb63caffa3e86c69a96d6e"
spec["header"]["subtitle"] = "2026年12月30日 · 星期三 · 第095期"
spec["cover_image"] = "/Users/endverse/daily_brief_cover.png"
spec["button"]["url"] = "https://endverse.github.io/daily-brief/2026/2026-12-30.html"

def first_sents(text, n=2):
    parts = re.split(r'(?<=。)', text)
    return "".join(parts[:n]).strip()

lines = []
for i, h in enumerate(b["highlights"], 1):
    lines.append(f"{i}. **{h['title']}**\n{first_sents(h['summary'], 2)}")
highlights = "\n\n".join(lines)

DISPLAY = {
 "🧠 模型与研究": "模型与研究",
 "📜 平台政策与风控": "平台政策与风控",
 "🧩 Agent & Skill": "Agent & Skill",
 "🧭 Agent 工具链": "Agent 工具链",
 "🏖️ 沙箱与运行时": "沙箱与运行时",
 "🛠️ AI 工程落地": "AI 工程落地",
 "📊 产品与商业": "产品与商业",
 "💡 观点与好文": "观点与好文",
 "🛡️ 安全与治理": "安全与治理",
 "🤖☸️ K8s × AI": "K8s × AI",
 "☸️ K8s 核心技术": "K8s 核心技术",
 "☸️ 云原生周边": "云原生周边", "云原生周边": "云原生周边",
}
GLANCE = {
 "模型与研究":"ZeroLattice：95B 模型单卡 5090 跑 2M 上下文",
 "Agent 工具链":"Orca 1.4.326–328：Threads V2、自定义 ACP agent",
 "沙箱与运行时":"gVisor 20261230.0 收紧 proc/sysfs/cgroup 挂载权限",
 "AI 工程落地":"EchoCUA：computer-use agent 端到端提速近半",
 "安全与治理":"MemResidue：agent 记忆会残留来源风险",
 "K8s × AI":"MatrixHub 内网缓存加速 vLLM 扩容加载",
}
g = []
n_items = 0
for s in b["sections"]:
    for c in s["categories"]:
        n_items += len(c["items"])
        name = DISPLAY[c["label"]]
        g.append(f"{c['emoji']} **{name}**：{GLANCE[name]}")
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
assert "2026/2026-12-30.html" in spec["button"]["url"]
assert "2026年12月30日 · 星期三 · 第095期" == spec["header"]["subtitle"]
json.dump(spec, open(f"{REPO}/spec.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
print("spec.json written; placeholders OK; footer OK")
print("count_line:", count_line)
print("highlights chars:", len(highlights), "| glance chars:", len(glance))
