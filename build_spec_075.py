#!/usr/bin/env python3
# Build spec.json for issue 075 from briefing.json + the locked card template.
import json

BASE = "/Users/endverse/code/endverse/daily-brief"
TPL = "/Users/endverse/code/endverse/skills/skills/workflows/daily-brief/templates/card-template.json"

brief = json.load(open(f"{BASE}/briefing.json", encoding="utf-8"))
spec = json.load(open(TPL, encoding="utf-8"))

# hand-written short leads for the card (sentence-boundary cuts would be too long)
LEADS = [
 "静态前缀只要约 0.35K token、只给一个 bash 工具和一份模型可自编辑的记忆；三个前沿模型、五个基准、11 组对比下来，平均比 Codex / Claude Code / Gemini CLI 的官方 harness 高 5.1% 分，单任务成本从 7.34 降到 3.73，同机复测还快 17%~62%。消融显示增益来自「卸掉写死的工作流提示与专用工具」。项目 MIT、已上 PyPI，但无内置沙箱与审批。",
 "模型不再逐次调用 Bash/Read/Edit，而是写一段 JavaScript 并行编排内置工具，只回传需要的输出；需 v2.1.323+ 与环境变量开启，支持范围排除 -p、Agent SDK、VS Code、桌面端、Bedrock 与网关。实测上下文减 20%~25%、大任务 token 减 37%、成本降 19% 但不更快。注意权限语义变了：自动模式下钩子只审整段脚本，且看不到运行时算出的值。",
]
hl = []
for i, h in enumerate(brief["highlights"]):
    hl.append(f"{i+1}. **{h['title']}**\n{LEADS[i]}")
highlights_block = "\n\n".join(hl)

GLANCE = [
    ("🧠", "模型与研究", "Anthropic 公开 loss 曲线；面壁 15B 端侧拿奥数金牌"),
    ("🧩", "Agent & Skill", "agent 记忆的苦涩教训：少写规则，多留原始轨迹"),
    ("🧭", "Agent 工具链", "Orca 292 多仓库当单项目，Gemini CLI 回归"),
    ("🏖️", "沙箱与运行时", "OpenSandbox 暂停快 46%，流式输出不再撑爆沙箱"),
    ("🛠️", "AI 工程落地", "Vercel Board 让多 agent 共享任务租约"),
    ("💡", "观点与好文", "本地模型已够用；LLM 界面的十几种坏味道"),
    ("🛡️", "安全与治理", "MCP servers 一次修 32 个公告，5 个 critical"),
    ("🤖☸️", "K8s × AI", "LWS 1.1 灰度与 ComputeDomains；KAI 加 NUMA"),
    ("☸️", "K8s 核心技术", "containerd 2.3.8 修拉取误杀与 push 挂死"),
]
def strip_emoji(t):
    return t.split(" ", 1)[1] if " " in t else t

present = {strip_emoji(c["title"]) for s2 in brief["sections"] for c in s2["categories"]}
gl = [f"{e} **{n}**：{g}" for e, n, g in GLANCE if n in present]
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
spec["button"]["url"] = "https://endverse.github.io/daily-brief/2026/2026-12-07.html"
spec["footer"] = "由 Hermes 自动汇编 · 每日 08:30 更新"

blob = json.dumps({k: v for k, v in spec.items() if k != "_comment"}, ensure_ascii=False)
leftover = [k for k in ("{date}", "{issue}", "{cover}", "{highlights}", "{glance}", "{count_line}", "{page_url}") if k in blob]
assert not leftover, leftover
assert "08:30" in spec["footer"]
assert spec["chat_id"] == "oc_18845bcfeabb63caffa3e86c69a96d6e"
assert "2026-12-07" in spec["button"]["url"]
assert spec["header"]["title"] == "📰 AI & 基础设施早报" and spec["header"]["template"] == "indigo"
assert len(spec["blocks"]) == 4 and spec["blocks"][1]["type"] == "hr"
json.dump(spec, open(f"{BASE}/spec.json", "w", encoding="utf-8"), ensure_ascii=False, indent=2)
print("spec ok | blocks:", len(spec["blocks"]), "| highlights:", len(brief["highlights"]), "| glance:", len(gl), "|", count_line)
