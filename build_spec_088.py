#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Issue 088: build Feishu card spec from briefing.json + locked template."""
import json, re

REPO = "/Users/endverse/code/endverse/daily-brief"
TPL = "/Users/endverse/code/endverse/skills/skills/workflows/daily-brief/templates/card-template.json"
b = json.load(open(f"{REPO}/briefing.json", encoding="utf-8"))
spec = json.load(open(TPL, encoding="utf-8"))

spec["chat_id"] = "oc_18845bcfeabb63caffa3e86c69a96d6e"
spec["header"]["subtitle"] = "2026年12月23日 · 星期三 · 第088期"
spec["cover_image"] = "/Users/endverse/daily_brief_cover.png"
spec["button"]["url"] = "https://endverse.github.io/daily-brief/2026/2026-12-23.html"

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
 "☸️ 云原生周边": "云原生周边",
}
GLANCE = {
 "Agent 工具链": "Orca v1.4.321：侧栏分区可定制、终端 pane 跨标签拖拽、bot 聊天批量关闭",
 "沙箱与运行时": "E2B Python SDK 2.68.1 精简依赖",
 "AI 工程落地": "Agent 跑第 100 次的三关：知识时效、权限隔离、失败恢复",
 "Agent & Skill": "NVIDIA NOCA 开源 computer-use agent；reverse-api-engineer",
 "模型与研究": "ChatGPT 金融版升级 GPT-6.3 Astra；DeepSWE-Pro 长程编码基准",
 "安全与治理": "DeepMind 安全监督 agent：攻击成功率比纯 AI 监控低 4 倍；OpenAI 安全案例",
 "观点与好文": "Boris Cherny：Claude Code 路线图从 4-6 个月缩到 1 个月",
 "K8s 核心技术": "K8s v1.38 Alpha：Pod 级 PID 上限 limits.pids",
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
assert "2026/2026-12-23.html" in spec["button"]["url"]
assert "2026年12月23日 · 星期三 · 第088期" == spec["header"]["subtitle"]
json.dump(spec, open(f"{REPO}/spec.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
print("spec.json written; placeholders OK; footer OK")
print("count_line:", count_line)
print("highlights chars:", len(highlights), "| glance chars:", len(glance))
