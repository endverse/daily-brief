#!/usr/bin/env python3
# Build spec.json for issue 078 from briefing.json + the locked card template.
import json

BASE = "/Users/endverse/code/endverse/daily-brief"
TPL = "/Users/endverse/code/endverse/skills/skills/workflows/daily-brief/templates/card-template.json"

brief = json.load(open(f"{BASE}/briefing.json", encoding="utf-8"))
spec = json.load(open(TPL, encoding="utf-8"))

LEADS = [
 "DigitalOcean 把 MicroVM 转正式可用：Firecracker 让每个 agent 会话跑在自己的内核上，空闲（比如等人审批）时自动暂停并保留状态，恢复毫秒级、暂停期间不计费；API key 走网络路径注入而不落进 VM，支持检查点复用预配环境与失败工作流自动恢复。",
 "OpenAI 披露与 Mazda 的合作：把设计仿真规范写成 Codex skills，Astra 自主在 NX 里改形、用 HyperMesh 划网格、跑碰撞与 OpenFOAM 仿真并按结果迭代；crash can 在仿真里吸能接近 2 倍，前脸板 24 小时试几十版、局部压损降 12.8%，整车复算却总阻力反升，于是改成 16 个 agent 分 4 队并行优化。",
]
hl = []
for i, h in enumerate(brief["highlights"]):
    hl.append(f"{i+1}. **{h['title']}**\n{LEADS[i]}")
highlights_block = "\n\n".join(hl)

GLANCE = [
 ("🧠", "模型与研究", "agent 4 小时搜出部署专用量化，比 NVFP4 快 1.23×；昇腾 910B 上视频快 66×"),
 ("🧩", "Agent & Skill", "无标准答案也能长技能；AWS 把数据字典做成 agent 可查图谱"),
 ("🧭", "Agent 工具链", "Claude Code 网关短 token 入口；Orca 撞额度自动切账号"),
 ("🏖️", "沙箱与运行时", "Kitesurf 每页一个 Dynamic Worker，CDP 兼容 Puppeteer"),
 ("🛠️", "AI 工程落地", "Perplexity 从 Slack 触发 Codex，直接吐 PR"),
 ("📊", "产品与商业", "OpenAI 实测中位查询 0.33 Wh、机房耗水 0.002 mL"),
 ("💡", "观点与好文", "LLM 生成 UI 的异味清单，可粘给 agent 跑审计"),
 ("🛡️", "安全与治理", "两家披露测试模型时发现现用密码学的数学弱点"),
 ("🤖☸️", "K8s × AI", "KServe 加 SGLang 运行时；Dynamo 更新不再掐 prefill"),
 ("☸️", "K8s 核心技术", "1.37.4 等三线补丁修 DRA admin access；Rook 修四个 GHSA"),
]

def strip_emoji(t):
    return t.split(" ", 1)[1] if " " in t else t

present = {c["title"].strip() for s2 in brief["sections"] for c in s2["categories"]}
present |= {strip_emoji(t) for t in present}
gl = [f"{e} **{n}**：{g}" for e, n, g in GLANCE if n in present]
glance_block = "\n".join(gl)

n_items = sum(len(c["items"]) for s in brief["sections"] for c in s["categories"])
n_cat = sum(1 for s in brief["sections"] for c in s["categories"] if c["items"])
count_line = f"共 {len(brief['highlights'])} 条重点 + {n_cat} 个板块 {n_items} 条精选 + {len(brief['flash'])} 条快讯 · 数据源覆盖 72 小时"

spec["chat_id"] = "oc_18845bcfeabb63caffa3e86c69a96d6e"
spec["header"]["subtitle"] = f"{brief['date_label']} · 第{brief['issue']:03d}期"
spec["cover_image"] = "/Users/endverse/daily_brief_cover.png"
spec["blocks"][0]["content"] = "**🔥 今日重点**\n\n" + highlights_block
spec["blocks"][2]["content"] = "**📌 今日看点**\n\n" + glance_block
spec["blocks"][3]["content"] = count_line
spec["button"]["url"] = "https://endverse.github.io/daily-brief/2026/2026-12-10.html"
spec["footer"] = "由 Hermes 自动汇编 · 每日 08:30 更新"

blob = json.dumps({k: v for k, v in spec.items() if k != "_comment"}, ensure_ascii=False)
leftover = [k for k in ("{date}", "{issue}", "{cover}", "{highlights}", "{glance}", "{count_line}", "{page_url}") if k in blob]
assert not leftover, leftover
assert "08:30" in spec["footer"]
assert spec["chat_id"] == "oc_18845bcfeabb63caffa3e86c69a96d6e"
assert "2026-12-10" in spec["button"]["url"]
assert spec["header"]["title"] == "📰 AI & 基础设施早报" and spec["header"]["template"] == "indigo"
assert spec["header"]["icon"] == "myai_colorful"
assert len(spec["blocks"]) == 4 and spec["blocks"][1]["type"] == "hr"
json.dump(spec, open(f"{BASE}/spec.json", "w", encoding="utf-8"), ensure_ascii=False, indent=2)
print("spec ok | blocks:", len(spec["blocks"]), "| highlights:", len(brief["highlights"]), "| glance:", len(gl), "|", count_line)
