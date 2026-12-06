#!/usr/bin/env python3
# Build spec.json for issue 074 from briefing.json + the locked card template.
import json

BASE = "/Users/endverse/code/endverse/daily-brief"
TPL = "/Users/endverse/code/endverse/skills/skills/workflows/daily-brief/templates/card-template.json"

brief = json.load(open(f"{BASE}/briefing.json", encoding="utf-8"))
spec = json.load(open(TPL, encoding="utf-8"))

short = {
    "🧠 模型与研究": "模型与研究", "🧩 Agent & Skill": "Agent & Skill", "🧭 Agent 工具链": "Agent 工具链",
    "🏖️ 沙箱与运行时": "沙箱与运行时", "🛠️ AI 工程落地": "AI 工程落地", "📜 平台政策与风控": "平台政策与风控",
    "📊 产品与商业": "产品与商业", "💡 观点与好文": "观点与好文", "🛡️ 安全与治理": "安全与治理",
    "🤖☸️ K8s × AI": "K8s × AI", "☸️ K8s 核心技术": "K8s 核心技术", "云原生周边": "云原生周边",
    "社区与项目": "社区与项目", "公有云动态": "公有云动态",
}

hl = []
for i, h in enumerate(brief["highlights"], 1):
    sents = [x.strip() for x in h["summary"].split("。") if x.strip()]
    one = sents[0] + "。"
    if len(one) < 60 and len(sents) > 1:
        one += sents[1] + "。"
    hl.append(f"{i}. **{h['title']}**\n{one}")
highlights_block = "\n\n".join(hl)

GLANCE = [
    ("🧠", "模型与研究", "Qwen4-35B-A3B 与 Amazon Ergo 当天进 vLLM"),
    ("🧩", "Agent & Skill", "Datasette Agent 给 SQLite 加分析助手"),
    ("🧭", "Agent 工具链", "Claude Code 336、Orca 自动换号、opencode 改 hook"),
    ("🏖️", "沙箱与运行时", "microsandbox 开出 0.9 候选线，无 release 说明"),
    ("🛠️", "AI 工程落地", "金融 SAR 多 agent 与杭擎具身智能复盘"),
    ("📜", "平台政策与风控", "ChatGPT 与 Codex 12 月起合并 token 额度"),
    ("🛡️", "安全与治理", "Claude Code 把密钥写进 settings.local"),
    ("🤖☸️", "K8s × AI", "Kueue 0.20.9 修 DRA 评估与 fairshare 抢占"),
    ("☸️", "K8s 核心技术", "Istio 1.31.5 修 CVSS 8.6；Cilium 1.21-pre.5"),
]
present = {c["title"] for s2 in brief["sections"] for c in s2["categories"]}
gl = [f"{e} **{n}**：{g}" for e, n, g in GLANCE if n in {short[t] for t in present}]
glance_block = "\n".join(gl)

n_items = sum(len(c["items"]) for s in brief["sections"] for c in s["categories"]) + len(brief["highlights"])
n_cat = sum(1 for s in brief["sections"] for c in s["categories"] if c["items"])
count_line = f"共 {len(brief['highlights'])} 条重点 + {n_cat} 个板块 {n_items} 条精选 + {len(brief['flash'])} 条快讯 · 数据源覆盖 72 小时"

spec["chat_id"] = "oc_18845bcfeabb63caffa3e86c69a96d6e"
spec["header"]["subtitle"] = f"{brief['date_label']} · 第{brief['issue']:03d}期"
spec["cover_image"] = "/Users/endverse/daily_brief_cover.png"
spec["blocks"][0]["content"] = "**🔥 今日重点**\n\n" + highlights_block
spec["blocks"][2]["content"] = "**📌 今日看点**\n\n" + glance_block
spec["blocks"][3]["content"] = count_line
spec["button"]["url"] = "https://endverse.github.io/daily-brief/2026/2026-12-06.html"
spec["footer"] = "由 Hermes 自动汇编 · 每日 08:30 更新"

blob = json.dumps({k: v for k, v in spec.items() if k != "_comment"}, ensure_ascii=False)
leftover = [k for k in ("{date}", "{issue}", "{cover}", "{highlights}", "{glance}", "{count_line}", "{page_url}") if k in blob]
assert not leftover, leftover
assert "08:30" in spec["footer"]
assert spec["chat_id"] == "oc_18845bcfeabb63caffa3e86c69a96d6e"
assert "2026-12-06" in spec["button"]["url"]
assert spec["header"]["title"] == "📰 AI & 基础设施早报" and spec["header"]["template"] == "indigo"
json.dump(spec, open(f"{BASE}/spec.json", "w", encoding="utf-8"), ensure_ascii=False, indent=2)
print("spec ok | blocks:", len(spec["blocks"]), "| highlights:", len(brief["highlights"]), "| glance:", len(gl))
