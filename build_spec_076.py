#!/usr/bin/env python3
# Build spec.json for issue 076 from briefing.json + the locked card template.
import json

BASE = "/Users/endverse/code/endverse/daily-brief"
TPL = "/Users/endverse/code/endverse/skills/skills/workflows/daily-brief/templates/card-template.json"

brief = json.load(open(f"{BASE}/briefing.json", encoding="utf-8"))
spec = json.load(open(TPL, encoding="utf-8"))

# hand-written short leads for the card (sentence-boundary cuts would be too long)
LEADS = [
 "面向 Team/Enterprise 的一组 agent：Code Review 已 GA，PR Steward 只处理失败的 CI、冲突与评审反馈（先 Manual，要有人 @claude steward 才动），Claude Approvals 由默认分支的 .claude/approvals.yml 决定每条路径要几人签批、Claude 是批准、评论还是拦。边界很关键：seats: 1 可能等于没人看，seats: 0 能让 bot 的 PR 无人批准就合并；按 token 计费，无 ZDR/HIPAA/CMK。",
 "三赛道 25 支队 20 小时，必须以 Qoder 为核心工具。冠军把 macOS 审片播放器改成「帧级批注 → 同工程改时间线 → 播放器内复核」的 agent 闭环，再配 10 分钟一轮的缺陷轮询与 QBot 派单；亚军做 COBOL 到 Go 的等价迁移并用故障注入验验证机制。最硬的数字来自开幕式：某团队生成代码占比 >90%，但 21 天交付里编码+本地验证不到 1% 周期。",
]
hl = []
for i, h in enumerate(brief["highlights"]):
    hl.append(f"{i+1}. **{h['title']}**\n{LEADS[i]}")
highlights_block = "\n\n".join(hl)

GLANCE = [
    ("🧠", "模型与研究", "InfiX 209B/14B 百万美元预训练；LoopBench 给回环模型定刻度；MaxText 14M 上下文 MFU 70%"),
    ("🧩", "Agent & Skill", "Milletcode 把多 CLI agent 收进自托管工作台；微软优化器出配置、人批准上线"),
    ("🧭", "Agent 工具链", "Claude Code 339 跨账号续聊要确认；Orca 296 用 / 调 MCP skills"),
    ("🏖️", "沙箱与运行时", "gVisor 默认接管 OCI seccomp；E2B 单机 1,550 个加载沙箱"),
    ("🛠️", "AI 工程落地", "BigQuery data agent 配置进 Git；CNCF 评 8 个编码 harness"),
    ("🛡️", "安全与治理", "蚂蚁链纯哈希 zkVM：单块证明 3.7 秒、一张 5090 实时"),
    ("🤖☸️", "K8s × AI", "vLLM sleep 把整卡占用从 16,730 MiB 压到 3 MiB"),
    ("☸️", "K8s 核心技术", "containerd 2.4.3 修拉取误杀、默认拒 AF_ALG/AF_VSOCK"),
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
spec["button"]["url"] = "https://endverse.github.io/daily-brief/2026/2026-12-08.html"
spec["footer"] = "由 Hermes 自动汇编 · 每日 08:30 更新"

blob = json.dumps({k: v for k, v in spec.items() if k != "_comment"}, ensure_ascii=False)
leftover = [k for k in ("{date}", "{issue}", "{cover}", "{highlights}", "{glance}", "{count_line}", "{page_url}") if k in blob]
assert not leftover, leftover
assert "08:30" in spec["footer"]
assert spec["chat_id"] == "oc_18845bcfeabb63caffa3e86c69a96d6e"
assert "2026-12-08" in spec["button"]["url"]
assert spec["header"]["title"] == "📰 AI & 基础设施早报" and spec["header"]["template"] == "indigo"
assert len(spec["blocks"]) == 4 and spec["blocks"][1]["type"] == "hr"
json.dump(spec, open(f"{BASE}/spec.json", "w", encoding="utf-8"), ensure_ascii=False, indent=2)
print("spec ok | blocks:", len(spec["blocks"]), "| highlights:", len(brief["highlights"]), "| glance:", len(gl), "|", count_line)
