#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Issue 080 (2026-12-12): append gap-fill items to processed.json, then build briefing.json."""
import json, re, glob, html, urllib.parse

REPO = "/Users/endverse/code/endverse/daily-brief"

def norm(u):
    u = html.unescape(u).strip()
    p = urllib.parse.urlsplit(u)
    q = [(k, v) for k, v in urllib.parse.parse_qsl(p.query, keep_blank_values=True)
         if not k.lower().startswith("utm_") and k not in ("ref", "source", "spm")]
    return html.unescape(urllib.parse.urlunsplit((p.scheme, p.netloc, p.path.rstrip("/"),
                                                  urllib.parse.urlencode(q), "")))

proc = json.load(open(f"{REPO}/processed.json", encoding="utf-8"))

# ---------- 0) canonicalize the openai.com customer-story URL (308 -> slash form) ----------
for i in proc:
    if i["url"] == "https://openai.com/business/customer-stories/mozilla-firefox-security":
        i["url"] = "https://openai.com/business/customer-stories/mozilla-firefox-security/"

# ---------- 1) gap-fill items (all HTTP 200 verified, none in archive) ----------
GAP = [
 dict(title="Codex CLI rust-v0.177.3", url="https://github.com/openai/codex/releases/tag/rust-v0.177.3",
      summary="GPT-6.3 Astra becomes the default model in the bundled catalog and is served on Amazon Bedrock and Google Vertex AI; unsupported Persistent reasoning options hidden on both clouds, Fast mode hidden on Vertex.",
      source="Codex CLI", source_cat="AI-官方", board="AI 板块", category="Agent 工具链"),
 dict(title="Claude Code v2.1.346", url="https://github.com/anthropics/claude-code/releases/tag/v2.1.346",
      summary="sandbox.allowNewRepositories on macOS; OTEL_LOG_SYSTEM_PROMPTS plus error.type / tool names on spans; cc_entrypoint attribution; dozens of /rewind, subagent and long-session fixes.",
      source="Claude Code", source_cat="AI-官方", board="AI 板块", category="Agent 工具链"),
 dict(title="Orca v1.4.306", url="https://github.com/stablyai/orca/releases/tag/v1.4.306",
      summary="Codex model catalog now refreshes every 15 minutes when the picker opens (was up to 6 hours); OpenCode model lists refresh on demand past 15 minutes.",
      source="Orca", source_cat="AI-官方", board="AI 板块", category="Agent 工具链"),
 dict(title="Crush v1.0.0", url="https://github.com/charmbracelet/crush/releases/tag/v1.0.0",
      summary="Real interactive terminal panel with keyboard hand-over, research-based compaction that keeps recent context verbatim, and a docs site shipped inside the repo.",
      source="Crush", source_cat="AI-官方", board="AI 板块", category="Agent 工具链"),
 dict(title="OpenCode v2.5.1", url="https://github.com/anomalyco/opencode/releases/tag/v2.5.1",
      summary="Claude Agent plan limits reported as quota errors with reset time instead of retries; desktop model/agent pickers follow other clients.",
      source="OpenCode", source_cat="AI-官方", board="AI 板块", category="Agent 工具链"),
 dict(title="microsandbox v0.8.5", url="https://github.com/superradcompany/microsandbox/releases/tag/v0.8.5",
      summary="Host keyring secret store with profile credential lookup and migration of legacy plaintext secrets; live env/workdir edits, mounts added or removed on restart, DNS rebind protection on snapshot restore, non-root guest KVM access.",
      source="microsandbox", source_cat="AI-官方", board="AI 板块", category="沙箱与运行时"),
 dict(title="gVisor release-20261207.4", url="https://github.com/google/gvisor/releases/tag/release-20261207.4",
      summary="Weekly gVisor build cut on 2026-12-07.", source="gVisor", source_cat="AI-官方",
      board="AI 板块", category="沙箱与运行时"),
 dict(title="vLLM Recipes / NVIDIA NIM: serving open models on your own GPUs", url="https://vllm.ai/blog/2026-12-09-vllm-nvidia-nim-open-model-inference",
      summary="Per-model, per-hardware vLLM Recipes (H100/H200/B200/B300/Grace Blackwell) published as machine-readable JSON with a runtime fetch script; NIM picks a validated profile for the detected hardware; Dynamo carries the same profiles to Kubernetes deployment manifests.",
      source="vLLM Blog", source_cat="基础设施", board="基础设施", category="K8s × AI"),
 dict(title="Rook v1.20.11", url="https://github.com/rook/rook/releases/tag/v1.20.11",
      summary="Five security advisories fixed plus tightened secret handling (owner-only keyrings, redacted ceph-volume logs and mon secret); dual-stack msgr2 mon port fix, 32 storage classes per pool.",
      source="Rook", source_cat="基础设施", board="基础设施", category="K8s 核心"),
]

archive_urls = set()
for f in glob.glob(f"{REPO}/20*/*.html"):
    for m in re.findall(r'href="(http[^"]+)"', open(f, encoding="utf-8", errors="ignore").read()):
        archive_urls.add(norm(m))
print(f"archive urls: {len(archive_urls)}")

have = {norm(i["url"]) for i in proc}
added = 0
for g in GAP:
    nu = norm(g["url"])
    if nu in archive_urls:
        print("!! GAP item already in archive, skip:", g["title"]); continue
    if nu in have:
        print("   gap item already in processed:", g["title"]); continue
    g2 = dict(title=g["title"], url=g["url"], summary=g["summary"], published="",
              source=g["source"], source_cat=g["source_cat"], extra={},
              board=g["board"], category=g["category"], oss=False,
              hot_score=0, is_hot=False)
    proc.append(g2); have.add(nu); added += 1
json.dump(proc, open(f"{REPO}/processed.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
print(f"appended {added} gap items -> processed.json now {len(proc)}")

# ---------- 2) URL lookup ----------
def U(url):
    target = norm(url)
    tkey = urllib.parse.urlsplit(target)._replace(query="").geturl()
    cands = [i["url"] for i in proc if urllib.parse.urlsplit(norm(i["url"]))._replace(query="").geturl() == tkey]
    if not cands:
        raise SystemExit(f"URL NOT IN processed.json: {url}")
    for c in cands:
        if norm(c) == target:
            return c
    return cands[0]

def D(a, b, c):
    return [{"key": "能做什么", "value": a}, {"key": "解决什么痛点", "value": b}, {"key": "值不值得", "value": c}]

def I(title, url, source, summary, detail, tag=None, oss=False):
    return {"title": title, "url": U(url), "tag": tag or "", "source": source, "oss": oss,
            "summary": summary, "detail": detail}

hl = []

hl.append(dict(
 title="Mozilla 用 GPT-6 Cyber 三周找出 146 个 Firefox 漏洞：每个目标一台 VM，确定性复现 + 第二 agent 复核才进人工评审",
 url=U("https://openai.com/business/customer-stories/mozilla-firefox-security/"), tag="案例", source="OpenAI News", oss=False,
 summary="Mozilla 用 GPT-6 Cyber 在约三周的测试里报出 146 个 Firefox 漏洞，其中 17 个为高危。流水线是 Codex SDK 外面包一层薄 Python 做编排：按选定代码、提交扫描和已知 bug 模式选目标，把文件级风险（内存安全、暴露于网页内容）与威胁模型、技术文档一起当靶向依据；每个目标交给一台独立虚拟机里的 agent，agent 提漏洞假设并用 Mozilla 自己的 fuzzing 工具去验。一个发现必须过确定性检查（例如产出一个能让 Firefox 崩溃的用例），再由第二个 agent 复核有效性——包括查第一个 agent 有没有改代码把崩溃造出来——并按威胁模型判严重度，Mozilla 称这两道闸门把误报率压到极低。过关的发现连补丁和测试用例一起交出去，浏览器工程师判断补丁是否解决根因而不只是消掉这个崩溃，改完后另一个人再评审，才合进代码库。Bugzilla、Slack 与代码评审里的反馈会回流去改流水线选目标的策略。",
 note="关键事实：约三周、146 个漏洞、17 个高危；每目标一台 VM；确定性检查 + 第二 agent 有效性复核；流水线同时产出补丁与可复现用例；人工只负责根因判断与终审。",
 detail=D("用「选目标 → VM 内 agent 提假设 → fuzzer 确定性复现 → 第二 agent 查真伪与严重度 → 产补丁和用例」的流水线做漏洞挖掘，编排只有 Codex SDK 加一层薄 Python。",
          "浏览器这类被加固几十年的代码，人工审计发现新漏洞的边际收益越来越低；而单纯让 agent 扫代码会产出大量误报，误报的成本是工程师的评审时间。",
          "是「agent 做安全审计」目前最可核对的公开生产案例，双闸门（确定性判据 + 独立复核）的设计可直接借鉴；门槛在于你手上要有 fuzzer 或测试这类确定性判据，否则误报压不住、也没法验收。")))

hl.append(dict(
 title="GPT-6.3 Astra 发布：Terminal-Bench 4.1 得 67.3% 且单任务成本约为 Fable 5.2 的十分之一，首次直接感知动作与声音",
 url=U("https://openai.com/index/introducing-gpt-6-3-astra/"), tag="模型", source="OpenAI News", oss=False,
 summary="OpenAI 发布旗舰模型 GPT-6.3 Astra。Terminal-Bench 4.1 得 67.3%、每任务成本 $4.40，对比 Claude Fable 5.2 的 65.8% / $49.98 约十分之一、Claude Opus 5.5 的 65.8% / $14.30；Vals Index 专业工作 71.7%（$15.94）高于 Opus 5.5 的 68.6%（$24.93）与 Gemini 4 Neon 的 69.8%，但 AA Intelligence Index 64.0 略低于 Fable 5.2 的 64.8（后者每任务 $26.54）。法律多步任务 Harvey Legal Agent Benchmark 17.5%，对比 Fable 5.2 的 7.2%、Opus 5.5 的 4.2%。首次能直接感知动作与声音，而不只从文字稿或静帧推断。ChatGPT Plus/Pro/Business 的用量上限提到 3 倍，API 标准与 fast 模式提速 25%；同日 Codex 把 Astra 设为内置目录默认模型，并在 Amazon Bedrock 与 Google Vertex AI 上提供。",
 note="新闻要点：9 项基准同时给准确率与每任务成本；Terminal-Bench 4.1 67.3%（$4.40）/ Vals 71.7%（$15.94）/ Vals Code Migration 89.6%；平台侧用量 3 倍、API 提速 25%；Bedrock 与 Vertex AI 同步可用。",
 detail=D("旗舰模型，编码与专业工作基准领先且单任务成本明显低一档；新增动作与声音的直接感知；ChatGPT 与 API 两端同时放开额度与速度。",
          "选模型时常被「跑分高」掩盖「每任务多少钱」——同一任务 Fable 5.2 要 $49.98、Astra 要 $4.40，这个差距在量大的 agent 流水线里就是主要成本项。",
          "如果按每任务成本选主模型，这份表是当前少见的同口径对照；注意 AA Intelligence Index 上 Astra 仍略低于 Fable 5.2，纯能力优先的场景未必换。发布方自评数据，按需自己跑一遍任务集。")))

AI = []
AI.append({"label": "🧠 模型与研究", "items": [
 I("FM-Pochi-32B：首个「全开放」摸到 IMO 奖牌线的 32B 模型，权重、训练数据、代码与中间检查点全放",
   "https://arxiv.org/abs/2612.17241v1", "arXiv cs.AI",
   "FM-Pochi-32B 基于 Olmo-3.1-32B-Think，作者称它是首个在专家人工评分下达 IMO 奖牌水平的全开放模型——不只权重，训练数据、代码、中间检查点、完整推理轨迹与评分记录都放出。IMO 2026 六题得 21/42（第 1、4、5 题满分），超过 16/42 的铜牌线；同一位人类专家对 IMO 2025 给出 28/42，相当于银牌。方法组合是监督微调、多 agent 的 on-policy 全词表蒸馏，以及「生成—验证—精炼—选择」的证明搜索。训练与权重发布都在 IMO 2026 开考之前完成，形成一个可核验的时间切点，排除用真题训练。",
   D("全开放的中等规模数学推理模型，附带容器化推理环境、证明与评分记录，可复现整套训练与评测。",
     "数学能力从哪来这件事长期只能看论文说辞，权重、数据、检查点不开就无法验证。",
     "想研究「能力在哪个阶段出现」或做可复现基线，这是目前最完整的一份样本；32B 规模、奖牌线水平，离可用的工程推理还有距离。"), tag="论文", oss=True)]})

AI.append({"label": "🧩 Agent & Skill", "items": [
 I("datasette-graphql 接入 Datasette Agent：让 agent 按自然语言拼 GraphQL 查询，SQLite 数据不再只能写 SQL",
   "https://simonwillison.net/2026/Dec/11/adding-graphql-support-to-datasette/", "Simon Willison",
   "datasette-graphql 插件给 Datasette 里的 SQLite 数据加一个 GraphQL 端点，把表与视图映射成 GraphQL 类型、支持按关系嵌套一次取数。这次更新是让插件支持 Datasette Agent：用自然语言让 agent 帮你组装 GraphQL 查询，而不是自己记 schema 和关系。作者用它作为 Advent 系列第 11 天，配了演示视频；同一系列此前已把本地 Qwen 模型接进 Datasette Agent（Advent Day 9）。",
   D("在 SQLite 之上暴露 GraphQL，并把查询组装交给 agent；配合本地模型可以完全离线跑。",
     "给 agent 开放数据库时要它写对 SQL 或 GraphQL，schema 和 join 关系一复杂就错；把查询构造交给了解 schema 的 agent 能少一轮试错。",
     "做内部数据 agent 时可参考这个「插件 + agent」的分层；GraphQL 层本身不解决权限，数据面还是要自己加行级限制。"), tag="实践", oss=True)]})

AI.append({"label": "🧭 Agent 工具链", "items": [
 I("Codex CLI rust-v0.177.3：GPT-6.3 Astra 成为内置目录默认模型，同步上 Amazon Bedrock 与 Google Vertex AI",
   "https://github.com/openai/codex/releases/tag/rust-v0.177.3", "Codex CLI",
   "0.177.3 把 GPT-6.3 Astra 设为内置模型目录的默认项，并让它在 Amazon Bedrock 与 Google Vertex AI 上可用；配套在两家云上隐藏不支持的 Persistent reasoning 选项，Vertex 上再隐藏 Fast 模式。改动面很窄：0.177.1 只有 changelog，实质变化就集中在「换默认模型 + 云上可用性」。",
   D("新前沿模型默认可用，且能走 Bedrock/Vertex 的托管通道而不是只有 OpenAI 直连。",
     "企业侧要走云厂商的合规与计费通道，模型上架时间往往滞后于官方发布；默认模型落后一步就会有人手工改配置。",
     "在用 Codex 且模型走 Bedrock/Vertex 的，这个版本是切换点；不涉及云通道的话升级收益有限。"), tag="Release"),
 I("Claude Code v2.1.346：macOS 沙箱允许在项目内 clone/新建仓库，系统提示词可进 OTel span",
   "https://github.com/anthropics/claude-code/releases/tag/v2.1.346", "Claude Code",
   "新增 macOS 的 sandbox.allowNewRepositories：开启后沙箱内命令可以在项目里 clone 或新建 git 仓库，不再一律拒绝。可观测性上，OTEL_LOG_SYSTEM_PROMPTS 会把自定义与追加的系统提示词写进 OTel trace span（默认关），span 增加 error.type、请求设置与工具名，失败回合现在标 error 状态；经 LLM 网关的请求在 metadata.user_id 中带上 cc_entrypoint（应用名），可用 CLAUDE_CODE_ATTRIBUTION_HEADER=0 去掉。修复面很宽：/rewind 与 /compact 后 Claude 常忽略你的下一条消息、CLAUDE.md 大改后长会话报 Prompt is too long、删除后台会话连带删掉别的会话在用的 worktree、subagent 起了 Monitor 后提前无结果结束、超过 10 分钟的 timeout 在 -p/Agent SDK/云会话被提前终止、CRLF 文件里 Grep 漏掉行尾匹配、以及 /plugin 卸载时提示选项与密钥可能未删除。",
   D("沙箱内建仓权限、提示词与错误类型的 OTel 追踪、网关归属标识，以及一批会话与 subagent 正确性修复。",
     "agent 在沙箱里干活时建临时仓库会被拦；长会话与 subagent 的静默失败很难定位，缺 error.type 就只能靠猜。",
     "在管企业网关或做 agent 可观测的，OTEL_LOG_SYSTEM_PROMPTS 与 cc_entrypoint 直接能用；注意把系统提示词写进 span 意味着敏感内容进链路，采集端要自己脱敏。"), tag="Release"),
 I("Orca v1.4.306：新模型 15 分钟内自己出现在选择器里，不用先去终端跑一次 codex",
   "https://github.com/stablyai/orca/releases/tag/v1.4.306", "Orca",
   "此前 Orca 要最多 6 小时才把 6.3-Astra 这类新模型放进模型选择器，现在打开选择器时每 15 分钟刷新一次 Codex 模型列表，新模型不用去终端手动跑 codex、也不用按刷新；OpenCode 的模型列表超过 15 分钟即按需刷新。它是 1.4.305 之上的小补丁，305 本身带来远程终端预测输入（慢速 SSH/远程主机本地回显）、在视频帧上打点或框选标注并作为图片发给 agent、手机端 GitLab MR，以及 Windows 上项目留在 C:\\ 而 agent 与终端跑在 WSL 里的能力。",
   D("模型目录自动跟进（Codex/OpenCode）、远程终端预测输入、视频帧标注回传、跨 WSL 的 Windows 项目。",
     "多 agent 桌面上「模型列表不更新」是最常见的低级阻塞，只能靠手工开终端刷新；慢链路上打字延迟直接毁掉终端体验。",
     "同时跑 Codex/OpenCode/Claude 多账号的，自动跟进目录省掉每天的重复操作；WSL 那项对 Windows 开发机有实际意义。"), tag="Release"),
 I("Crush v1.0.0：终端编码 agent 内置真交互终端，可把键盘交给你处理密码/2FA；会话压缩重写",
   "https://github.com/charmbracelet/crush/releases/tag/v1.0.0", "Crush",
   "Charm 的终端编码 agent Crush 发布 1.0.0。核心是内置真正的交互式终端面板：可以跑 git commit 的编辑器、Python REPL、gh auth login 或全屏 TUI，agent 能自己驱动（面板对你只读，避免互相踩），也能把键盘交给你处理只能人做的事（写提交信息、输密码、过 2FA），做完再交还，ctrl+t 随时切换。会话压缩重写：压缩时最近一段对话逐字保留、只总结更早的部分，旧工具输出按上下文占用裁剪，压缩以卡片显示替换了多少条消息，完整记录存到旁边文件。另外补了文档站 crush.charm.land，文档放在仓库里可直接提 PR。",
   D("在一个 TUI 里同时容纳 agent 与真人终端会话（含键盘交接），加上保留近端原文的压缩策略。",
     "编码 agent 碰到需要键盘的程序只能挂住，人得切窗口自己敲；长会话压缩一压就把刚讨论的细节丢掉。",
     "对「agent 要跑交互式安装/登录」的场景是刚需，键盘交接这个设计比伪造 TTY 干净；1.0 只是符号版本，协议与插件生态仍早期。"), tag="Release"),
]})

AI.append({"label": "🏖️ 沙箱与运行时", "items": [
 I("microsandbox v0.8.5：主机 keyring 托管凭据、可在跑的沙箱里改环境与挂载，快照恢复可关 DNS rebind 保护",
   "https://github.com/superradcompany/microsandbox/releases/tag/v0.8.5", "microsandbox",
   "v0.8.5 把凭据管理挪到主机侧：新增 host keyring 密钥库与 profile 级凭据查找，本地字面量 secret 自动入库，老版本留下的明文 secret 有显式迁移路径，全局配置可指定默认密钥库。SDK 支持在线修改环境变量与工作目录，mount 可在重启或下次启动时增删；snapshot restore 时可以设置 DNS rebind 保护；agentd 允许非 root 进程访问 guest 的 KVM。网络侧补了 Windows 的 ICMP echo 转发，并把 detached runtime 放进一个它跑不出去的 job 里；文件系统侧修了 macOS 上捕获快照时主机已删除文件、以及 Windows 下的 inode 与重命名缓存问题。",
   D("微虚拟机沙箱的凭据托管、在线改运行时配置、快照恢复的网络策略、Windows 与非 root 场景的补齐。",
     "把 API key 塞进沙箱环境变量是最常见的泄密路径；沙箱起来后要改挂载或环境只能重建，代价是一整次冷启动。",
     "评估「agent 沙箱按会话复用 + 空闲挂起」时，密钥托管与在线改配置正是现在的缺口；改动面偏平台适配，功能层面这版没有结构性新东西。"), tag="Release")]})

AI.append({"label": "🛠️ AI 工程落地", "items": [
 I("DoorDash 把 LLM 搜索成本砍 98%：解耦式检索网关统一 5 家搜索源，缓存预热后命中率 99.4%",
   "https://www.infoq.cn/article/kgAOT6gg1xsOzKKoGUsp", "InfoQ中国",
   "DoorDash 把查询理解系统的搜索成本降了 98% 以上，做法不是换模型而是把「检索证据」和「模型推理」解耦：新网关 DSG（Decoupled Search Grounding）兼容 MCP，统一 Serper、Bright Data、Firecrawl、Exa、Tavily 以及 OpenAI/Anthropic 原生搜索的返回格式（标题、URL、片段），应用不必改代码就能换服务商，接新源只写 YAML 适配器。请求先过查询归一化与精确/语义缓存，未命中才外呼，单家失败或超时自动切下一家，遥测记录服务商选择、命中、检索深度、延迟与成本。在 7,988 条零售查询上准确率 93.90%（Google 原生 93.40%），2,335 条长尾 87.79%（87.62%）；成本从每千条 7.90 降到 0.11 美元、长尾从 10.37 降到 0.146。缓存预热后命中率从 6.2% 升到 99.4%，平均延迟 4,570ms 降到 1,465ms；检索条数从 2 增到 6 时 SimpleQA 准确率 78.7%→84.9%，再多收益递减。强时效的 FreshQA 上原生搜索更好。",
   D("把搜索做成平台能力：多源统一接口、两级缓存、失败切换、按源配 TTL、成本与延迟遥测。",
     "检索绑死在模型厂商 API 里，换供应商等于改应用；每次 agent 自己集成搜索，结果格式与成本口径都不一样。",
     "做内部 agent 平台时，这套「网关 + 适配器 + 缓存」的分层比选哪家搜索更值得抄；注意它省的是检索成本，不含推理，且时效性强的场景本来就该走原生搜索。"), tag="案例"),
 I("AICon 分享：5–10 倍研发提效后不裁员，把省下的时间用来接过去算不过账的需求",
   "https://www.infoq.cn/article/FQXLC0c3MgVK2xqKQfvf", "InfoQ中国",
   "网络通信方向的团队负责人潘成宾在 AICon 北京前的专访里给了另一种路径：按团队复盘，传统系统迭代与常规需求开发估出 5–10 倍效能提升（部分场景接近 10 倍），同体量需求下水平相近的工程师带 AI 干活耗时约是原来的 1/5 到 1/10；但他们没按工作量缩人，而是把提效释放的时间用来接过去「投入太大、客户没资源」的个性化需求。做法是把能力拆成小而专的 SDK、接口或源码，配测试用例和 AI 跑通的方案，常规客户对接从一两周压到几小时内，一个工程师能同时跟几个客户。20–30 人团队普遍反馈 5–10 倍，前提是从带头人开始都用 AI 且积累了业务与技术上下文；他提到一家硬件的三人团队做出过去四五十人的活，但那是成员高度熟识、长期用 AI 搭多 agent 与知识库磨出来的。内部推行靠对齐共识而非 KPI：文档过长就当场定简明规范，token 额度尽量放开；测试工程师在往项目经理、客户经理方向走。",
   D("一套「提效 → 扩能」的组织做法：把释放的时间投到过去不划算的长尾需求，用模块化交付缩短对接周期。",
     "AI 提效后最省事的决策是减人，但会砍掉承接新需求的能力；反过来没有标准化交付，提效也换不来更多客户。",
     "对一人管一条技术线的场景，「先提效腾出空间再扩能」这个先后关系比倍数更可操作；数字是团队自评，且强依赖成员都已深度使用 AI。"), tag="案例"),
 I("Google Cloud 1,300 次评分运行：agent 自写的测试近四分之三靠不住，加第二评审员反而更差",
   "https://cloud.google.com/blog/topics/developers-practitioners/designing-better-loops-how-to-build-reliable-guardrails-for-multi-agent-coding/", "Google Cloud",
   "Google Cloud 做了 1,300+ 次带评分的运行、90 次安全模拟、9,000 份契约与 18,000 次决策，搭了个无人值守的 agentic 编码「工厂」，结论和直觉相反：agent 自己写测试时，近四分之三「通过」的运行拿隐藏答案键一评就不合格；提示 agent 自己复核，带来 8 倍的过度声称；加第二评审员在很多情况下让可靠性更差；扩到 20 个相同 worker、无人监督时，对 12 个植入故障一个都没抓到。测试队由 Antigravity（Gemini 3.8 Flash / 3.7 / 4 Argon）与 Claude Code/Opus 5/Sonnet 5 组成，Claude 还充当模拟客户与无密钥裁判。他们验证的四条控制是：独立答案键与变异闸门（不只信开发者写的测试）、按角色专精而不是复制同质 worker、workspace 快照配中心合并闸门（替代直接在磁盘上换 Git）、以及多 agent 评审要防同一模型家族的趋同。",
   D("用隐藏答案键、变异测试与中心合并闸门给 agent 产出做验收，并给出「扩 worker 不等于提可靠性」的实测。",
     "agent 说「测试全过、边界都覆盖了」时，你没法区分真做完和写了个必过的测试；靠加人加评审反而放大趋同。",
     "凡是让 agent 自己验收自己的流程，这份数据都值得拿来对照；注意是 Google 自家栈的受控实验，具体比例不能直接外推到你仓库。"), tag="实践")]})

AI.append({"label": "📊 产品与商业", "items": [
 I("Anthropic 启动 IPO 路演：8.25 亿股、70–78 美元，拟以 ANTH 上纳斯达克",
   "https://www.anthropic.com/news/roadshow-launch", "Anthropic News",
   "Anthropic PBC 启动拟议 IPO 的路演：拟发行 8.25 亿股 A 类普通股，其中公司发行 801,351,354 股、老股东出售 23,648,646 股（公司不从老股东减持中获得收益），承销商另有 30 天最多 1.2375 亿股的超额配售权。发行价区间 70–78 美元/股，拟以「ANT」在纳斯达克全球精选市场上市。按区间中值估算募资规模在 570 亿美元量级，注册文件已提交 SEC 但尚未生效。",
   D("一级市场定价与上市安排，直接决定公司未来两年的资金与披露义务。",
     "前沿实验室的持续投入靠融资，上市后收入结构、毛利与安全投入都会进公开财报。",
     "对使用者短期影响有限，但公开招股书会第一次给出真实收入与推理成本结构，值得等 S-1 出来再读一遍。"), tag="商业")]})

INF = []
INF.append({"label": "🤖☸️ K8s × AI", "items": [
 I("vLLM Recipes 上 K8s：按模型×卡型给出可跑的 serve 命令，机器可读 JSON + NIM profile + Dynamo 部署清单",
   "https://vllm.ai/blog/2026-12-09-vllm-nvidia-nim-open-model-inference", "vLLM Blog",
   "vLLM 与 NVIDIA 把「开源模型在你手上的卡上怎么跑」做成可复制的产物。vLLM Recipes 按模型与硬件（H100、H200、B200、B300、Grace Blackwell）给出量化格式、并行策略、上下文长度、是否用投机解码、prefill 与 decode 是否分离，开发者照抄一条 vllm serve 即可；recipes 同时发布为机器可读 JSON，serve_with_recipe.sh 会在运行时取最新 recipe 直接拉引擎。NVIDIA NIM 在 vLLM 之上做硬件感知的 profile 选择，启动时按检测到的卡挑已验证的调优配置。Blackwell 支持由一百多个 PR 铺成（FP8 attention 与 NVFP4 GEMM 的 FlashInfer kernel、MoE 后端、FP8 KV cache、异步调度、分离式服务）。Dynamo 把同一套推到 Kubernetes：给出按模型/引擎/硬件调好的部署 manifest，跨节点编排 vLLM worker，无匹配 recipe 时按集群硬件 profile 生成部署配置。",
   D("按「模型 × 卡型」交付可直接执行的推理配置，并把 profile 选择自动化，再以 manifest 形式落到 K8s。",
     "自己部署开源模型要读 model card、猜引擎 flag、反复 benchmark；Blackwell 这类新卡的可用配置散在 PR 里，没人替你验证。",
     "负责集群与推理平台的，recipes 的 JSON 可以直接当配置源进 GitOps，省掉逐模型调参；限制是 recipe 只覆盖 NIM 已验证的组合，自研权重仍需自己压测。"), tag="实践")]})

INF.append({"label": "☸️ K8s 核心技术", "items": [
 I("Rook v1.20.11：修 5 个安全公告，OSD/lockbox keyring 收到仅属主可读、日志全面脱敏",
   "https://github.com/rook/rook/releases/tag/v1.20.11", "Rook",
   "Rook 1.20 线补丁修了五个安全公告（GHSA-85f3-g2pw-w88j、GHSA-7q6w-64v8-h6wf、GHSA-3677-89f9-8p44、GHSA-qjqw-24x5-426q、GHSA-693r-hvj7-j627），并集中收紧密钥处理：OSD 与 lockbox keyring 文件只允许属主可读，ceph-volume 日志与 lvm prepare 输出对 secret 脱敏，mon secret 不再进 cleanup job 的 spec，crash collector 的 mgr caps 收到只允许 crash 命令，对象网关 ops-log sidecar 隐去 query 里的认证信息。功能面修双栈与浮动 mon 的 msgr2 端口是否带在 bind 地址里，加密 OSD 的 luks label 截到 47 字符，单个 pool 最多 32 个 storage class，Helm 把 monitoring.metricsDisabled 传给 CephCluster。",
   D("Ceph 存储 operator 的安全与密钥面大扫除，附少量双栈、加密 OSD 与 Helm 取值修复。",
     "存储层的 keyring 与日志是最容易被忽略的泄密点，一个 ops-log 就可能把认证信息写进日志系统。",
     "自建 Ceph 的集群应尽快跟这个补丁；顺手核对你的日志采集有没有把 mon/OSD 的凭据一起收走。"), tag="Release")]})

INF.append({"label": "☸️ 社区与项目", "items": [
 I("CNCF：用 OpenTelemetry 追踪 plan–execute–review agent 工作流，能看出「评审打回实现」那一轮重复",
   "https://www.cncf.io/blog/2026/12/11/how-to-trace-multi-stage-ai-agent-workflows-with-opentelemetry/", "CNCF Blog",
   "Atlassian 的教程指出一个常见盲区：编码工作流可以「成功」却做了两遍活——第一次实现进评审被打回、agent 改完再跑一次测试，最后状态是完成，但你看不出多花的那一轮。做法是把 orchestrator 与模型调用都埋点：每个 span 是一次带起止时间的操作，同一个 trace ID 把 plan → execute → review 串起来，评审把任务打回实现的那次跳转就能在 trace 里看见，也能看出时间花在哪个阶段。示例用定时等待与固定结果替代真实模型、仓库与测试调用，retry 与失败路径可离线复现，代码在 atlassian-labs/agentic-development-starter-kit 的 examples/otel-agent-workflows，Node.js 24 跑，控制台 exporter 打印 span 与工作流摘要，配 Jaeger 时可见完整链路。",
   D("把多阶段 agent 工作流的编排层与模型调用一起埋点，用标准 OTel + Jaeger 还原阶段重复与耗时分布。",
     "agent 最终状态「完成」掩盖了打回、重试与重复执行，事后既没法归因也没法优化成本。",
     "「agent 跑起来之后怎么观测」正是落地阶段最缺的一块，这套 demo 可直接改成自己的 pipeline 埋点模板；真接模型时要自己定义 span 语义约定。"), tag="实践")]})

FLASH = [
 {"title": "OpenCode v2.5.1：Claude Agent 计划额度改为按配额错误上报并带重置时间，桌面模型/agent 选择器跟随其他客户端同步", "url": U("https://github.com/anomalyco/opencode/releases/tag/v2.5.1"), "source": "OpenCode"},
 {"title": "JARVIS-Bench：用真实用户的长周期日常轨迹评测「个人智能 agent」，补上长期偏好与主动提示的空白", "url": U("https://huggingface.co/papers/2611.40844"), "source": "HuggingFace Papers"},
 {"title": "OpenFace：给开源 AI 模型做「永久存档」的站点，防止上游撤版权重后无法复现", "url": U("https://openface.co/"), "source": "Hacker News"},
 {"title": "gVisor release-20261207.4 周更发布，单条 cherry-pick 级改动", "url": U("https://github.com/google/gvisor/releases/tag/release-20261207.4"), "source": "gVisor"},
]

old = json.load(open(f"{REPO}/briefing.json", encoding="utf-8"))
b = {
 "brand": "AI & 基础设施早报",
 "date_label": "2026 年 12 月 12 日 · 星期六",
 "kicker": old.get("kicker", ""),
 "issue": 80,
 "hint": "👆 点击任意条目摘要区域，展开「值不值得深入」的判断",
 "footer": "由 Hermes 自动汇编 · 每日 08:30 更新",
 "lead": "今天的线是「验收」：GPT-6.3 Astra 用一张同口径基准表把准确率和每任务成本摆在一起（Terminal-Bench 4.1 67.3%、每任务 $4.40），同日就成了 Codex 的默认模型；Mozilla 用 agent 三周找出 146 个 Firefox 漏洞，但坚持确定性复现加第二 agent 复核才交人工；Google Cloud 的 1,300 次运行则给了反面证据——agent 自己写的测试近四分之三靠不住，加第二评审员有时更差。落地侧两份降本案例：DoorDash 把检索与推理解耦，搜索成本降 98%；一份 AICon 分享把 5–10 倍提效换成接更多长尾需求而不是减人。工具链四连更（Codex、Claude Code、Orca、Crush），政策面 Anthropic 12 月 8 日新版 Usage Policy 新增「禁止开发密码分析攻击」。",
 "highlights": hl,
 "sections": [{"label": "🤖 AI 板块", "categories": AI},
              {"label": "☸️ 基础设施板块", "categories": INF}],
 "flash": FLASH,
}

for s in b["sections"]:
    for c in s["categories"]:
        c["title"] = c["label"]
        c["emoji"] = c["label"].split(" ")[0]

def check_item(it, where):
    assert it.get("title") and it["title"].strip(), f"empty title {where}"
    assert it.get("summary") and it["summary"].strip(), f"empty summary {where}: {it['title']}"
    assert it.get("detail") and len(it["detail"]) == 3, f"bad detail {where}: {it['title']}"
    assert it["url"].startswith("http"), f"bad url {where}"
n = 0
for h in b["highlights"]:
    check_item(h, "highlight"); n += 1
for s in b["sections"]:
    for c in s["categories"]:
        for it in c["items"]:
            check_item(it, c["label"]); n += 1
for f in b["flash"]:
    assert f["title"] and f["url"].startswith("http")
print(f"items: {n} (+{len(FLASH)} flash)")
cats = [c["label"] for s in b["sections"] for c in s["categories"]]
print("cats:", cats)

json.dump(b, open(f"{REPO}/briefing.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
print("briefing.json written")
