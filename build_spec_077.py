#!/usr/bin/env python3
# Build spec.json for issue 077 from briefing.json + the locked card template.
import json

BASE = "/Users/endverse/code/endverse/daily-brief"
TPL = "/Users/endverse/code/endverse/skills/skills/workflows/daily-brief/templates/card-template.json"

brief = json.load(open(f"{BASE}/briefing.json", encoding="utf-8"))
spec = json.load(open(TPL, encoding="utf-8"))

LEADS = [
 "亚马逊云科技 Strands 团队把内部做法整理成 Strands Factory 参考架构开源，基于 Strands Harness 与 Harness SDK，跑在客户自己 AWS 账户的 Bedrock AgentCore Runtime 上。安全边界是这套设计里最硬的部分：凭证、会话、记忆留在不可执行 shell 的 agent 运行时，模型生成的命令只在带 shell、git 和 40 GiB 持久卷的沙箱里执行，没有沙箱就拒绝启动。",
 "Anthropic 的 Usage Policy 在 2026 年 12 月 8 日换版，新增一节「Do Not Develop Cryptographic Attacks」：禁止用 Claude 开发新的或改良的、破解现实系统中广泛部署加密的方法，也禁止开发求解其安全所依赖数学问题的新方法。豁免覆盖教学、解释已发表工作、实现加密与设计新加密方案；护栏已上线 Opus 5.5、Fable 5.2、Mythos 5.2，命中标记为 cryptanalysis，官方估影响 <0.006% 的 Opus 会话。",
]
hl = []
for i, h in enumerate(brief["highlights"]):
    hl.append(f"{i+1}. **{h['title']}**\n{LEADS[i]}")
highlights_block = "\n\n".join(hl)

GLANCE = [
    ("🧠", "模型与研究", "MiniMax-M4 把 KV 卸到 SSD；金融长程基准硬门跌破 40 分"),
    ("🧩", "Agent & Skill", "超长任务流下记忆不可靠；HF 在真 harness 里训 LoRA"),
    ("🧭", "Agent 工具链", "Claude Code 锁配额档位；opencode 原生端内存 <100MB"),
    ("🏖️", "沙箱与运行时", "gVisor 免特权跑 systemd，启动拆 6 段可测"),
    ("🛠️", "AI 工程落地", "双向单测换评审信任；Airwallex 特征只定义一次"),
    ("📊", "产品与商业", "Nano Banana 3 开放 API，可出 8K 与分层 SVG"),
    ("💡", "观点与好文", "Codex 组织漏洞响应，人只留定级与决策"),
    ("🤖☸️", "K8s × AI", "Kueue 等 Karpenter 确认容量再准入；vLLM 0.35 切 Python 3.14"),
    ("☁️", "云原生周边", "运行时归属三分法，决定 CVE 补丁节奏"),
]

def strip_emoji(t):
    return t.split(" ", 1)[1] if " " in t else t

present = {c["title"].strip() for s2 in brief["sections"] for c in s2["categories"]}
present |= {strip_emoji(t) for t in present}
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
spec["button"]["url"] = "https://endverse.github.io/daily-brief/2026/2026-12-09.html"
spec["footer"] = "由 Hermes 自动汇编 · 每日 08:30 更新"

blob = json.dumps({k: v for k, v in spec.items() if k != "_comment"}, ensure_ascii=False)
leftover = [k for k in ("{date}", "{issue}", "{cover}", "{highlights}", "{glance}", "{count_line}", "{page_url}") if k in blob]
assert not leftover, leftover
assert "08:30" in spec["footer"]
assert spec["chat_id"] == "oc_18845bcfeabb63caffa3e86c69a96d6e"
assert "2026-12-09" in spec["button"]["url"]
assert spec["header"]["title"] == "📰 AI & 基础设施早报" and spec["header"]["template"] == "indigo"
assert len(spec["blocks"]) == 4 and spec["blocks"][1]["type"] == "hr"
json.dump(spec, open(f"{BASE}/spec.json", "w", encoding="utf-8"), ensure_ascii=False, indent=2)
print("spec ok | blocks:", len(spec["blocks"]), "| highlights:", len(brief["highlights"]), "| glance:", len(gl), "|", count_line)
