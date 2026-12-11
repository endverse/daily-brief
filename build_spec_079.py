#!/usr/bin/env python3
"""Issue 079: build Feishu card spec from briefing.json + locked template."""
import json, re, copy

REPO = "/Users/endverse/code/endverse/daily-brief"
TPL = "/Users/endverse/code/endverse/skills/skills/workflows/daily-brief/templates/card-template.json"
b = json.load(open(f"{REPO}/briefing.json", encoding="utf-8"))
spec = json.load(open(TPL, encoding="utf-8"))

spec["chat_id"] = "oc_18845bcfeabb63caffa3e86c69a96d6e"
spec["header"]["subtitle"] = "2026年12月11日 · 星期五 · 第079期"
spec["cover_image"] = "/Users/endverse/daily_brief_cover.png"
spec["button"]["url"] = "https://endverse.github.io/daily-brief/2026/2026-12-11.html"

def first_sents(text, n=2):
    parts = re.split(r'(?<=。)', text)
    return "".join(parts[:n]).strip()

lines = []
for i, h in enumerate(b["highlights"], 1):
    lines.append(f"{i}. **{h['title']}**\n{first_sents(h['summary'], 2)}")
highlights = "\n\n".join(lines)

GLANCE = {
 "🧠 模型与研究": "港大 PhysicalRSI 只改 Harness，基准成功率超参考方案近 40%",
 "🧩 Agent & Skill": "四巨头组「可互操作上下文」联盟；Gemini Agent 企业 GA",
 "🧭 Agent 工具链": "Claude Code 护栏命中自动降档；Orca 跨 Codex 自动换号",
 "🏖️ 沙箱与运行时": "PPIO：2500 并发创建 99.8%，环境错误不许混进奖励",
 "🛠️ AI 工程落地": "Yelp 重指 EBS 卷搬 1000 TiB 进 EKS，零停机",
 "🛡️ 安全与治理": "Anthropic 风险评级上调；GitLab 向所有实例注入隐藏指令",
 "🤖☸️ K8s × AI": "llm-d v1.1 队列限界 + Retry-After；KAI/kueue 补丁",
 "☸️ K8s 核心技术": "1.36.8 修 CVE 与 DRA bug；KWOK 成平台 CI 底座",
 "☸️ 云原生周边": "Linkerd 联邦锚轮换；遥测管道本身成攻击面",
}
g = []
n_items = 0
for s in b["sections"]:
    for c in s["categories"]:
        n_items += len(c["items"])
        g.append(f"{c['emoji']} **{c['label'].split(' ',1)[1]}**：{GLANCE[c['label']]}")
glance = "\n".join(g)
count_line = f"共 {len(b['highlights'])} 条重点 + {len(g)} 个板块 {n_items} 条精选 + {len(b['flash'])} 条快讯 · 数据源覆盖 72 小时"

spec["blocks"][0]["content"] = "**🔥 今日重点**\n\n" + highlights
spec["blocks"][2]["content"] = "**📌 今日看点**\n\n" + glance
spec["blocks"][3]["content"] = count_line

# assertions
blob = json.dumps({k: v for k, v in spec.items() if k != "_comment"}, ensure_ascii=False)
left = re.findall(r'\{(date|issue|cover|highlights|glance|count_line|page_url)\}', blob)
assert not left, f"leftover placeholders: {left}"
assert "08:30" in spec["footer"], "footer must say 08:30"
assert spec["chat_id"] == "oc_18845bcfeabb63caffa3e86c69a96d6e"
assert "2026/2026-12-11.html" in spec["button"]["url"]
json.dump(spec, open(f"{REPO}/spec.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
print("spec.json written; placeholders OK; footer OK")
print("count_line:", count_line)
print("highlights chars:", len(highlights), "| glance chars:", len(glance))
