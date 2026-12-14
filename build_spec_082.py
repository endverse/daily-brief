#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Issue 082: build Feishu card spec from briefing.json + locked template."""
import json, re

REPO = "/Users/endverse/code/endverse/daily-brief"
TPL = "/Users/endverse/code/endverse/skills/skills/workflows/daily-brief/templates/card-template.json"
b = json.load(open(f"{REPO}/briefing.json", encoding="utf-8"))
spec = json.load(open(TPL, encoding="utf-8"))

spec["chat_id"] = "oc_18845bcfeabb63caffa3e86c69a96d6e"
spec["header"]["subtitle"] = "2026年12月14日 · 星期一 · 第082期"
spec["cover_image"] = "/Users/endverse/daily_brief_cover.png"
spec["button"]["url"] = "https://endverse.github.io/daily-brief/2026/2026-12-14.html"

def first_sents(text, n=2):
    parts = re.split(r'(?<=。)', text)
    return "".join(parts[:n]).strip()

lines = []
for i, h in enumerate(b["highlights"], 1):
    lines.append(f"{i}. **{h['title']}**\n{first_sents(h['summary'], 2)}")
highlights = "\n\n".join(lines)

DISPLAY = {
 "🧠 模型与研究": "模型与研究",
 "🧩 Agent & Skill": "Agent & Skill",
 "🧭 Agent 工具链": "Agent 工具链",
 "🏖️ 沙箱与运行时": "沙箱与运行时",
 "🛠️ AI 工程落地": "AI 工程落地",
 "📊 产品与商业": "产品与商业",
 "💡 观点与好文": "观点与好文",
 "🛡️ 安全与治理": "安全与治理",
 "K8s × AI": "K8s × AI",
 "K8s 核心技术": "K8s 核心技术",
 "云原生周边": "云原生周边",
}
GLANCE = {
 "模型与研究": "Qwen 把声音压成 107 行代码",
 "Agent & Skill": "SearchEvo 七层拆 harness，成本 -57%",
 "Agent 工具链": "Orca 1.4.309：飞书原生连接器",
 "沙箱与运行时": "Uvac 预测内存曲线，吞吐 +43%",
 "AI 工程落地": "CircleCI 按改动挑测试；Shannon 只报 PoC",
 "产品与商业": "商汤异构混推：国产卡 MFU +85~152%",
 "观点与好文": "LLM 每 15 天写一个「公共网页」",
 "安全与治理": "HDCP 2.x 被固件私钥破掉",
 "K8s × AI": "Kueue 0.20.10 修镜像 tag 漂移",
 "K8s 核心技术": "cert-manager 1.22：ECDSA 默认 P-384",
 "云原生周边": "Prometheus 3.17 修开放重定向",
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
assert "2026/2026-12-14.html" in spec["button"]["url"]
json.dump(spec, open(f"{REPO}/spec.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
print("spec.json written; placeholders OK; footer OK")
print("count_line:", count_line)
print("highlights chars:", len(highlights), "| glance chars:", len(glance))
