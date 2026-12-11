#!/usr/bin/env python3
"""Issue 079: append gap-fill items to processed.json, then build briefing.json."""
import json, re, glob, html, urllib.parse, sys

REPO = "/Users/endverse/code/endverse/daily-brief"

def norm(u):
    u = html.unescape(u).strip()
    p = urllib.parse.urlsplit(u)
    q = [(k, v) for k, v in urllib.parse.parse_qsl(p.query, keep_blank_values=True)
         if not k.lower().startswith("utm_") and k not in ("ref", "source", "spm")]
    return html.unescape(urllib.parse.urlunsplit((p.scheme, p.netloc, p.path.rstrip("/"),
                                                  urllib.parse.urlencode(q), "")))

# ---------- 1) gap-fill items (all HTTP-200 verified, none in archive) ----------
GAP = [
 dict(title="Claude Code v2.1.345", url="https://github.com/anthropics/claude-code/releases/tag/v2.1.345",
      summary="Workflow resume via p in /workflows; auto model downgrade on cryptanalysis safeguards; Workforce Identity / Entra ID login; managed sandbox settings; OTel canonical_model.",
      source="Claude Code", source_cat="AI-官方", board="AI 板块", category="Agent 工具链"),
 dict(title="OpenCode v2.4.6", url="https://github.com/anomalyco/opencode/releases/tag/v2.4.6",
      summary="Audio/video reading on Gemini native routes with rolling media budgets; automatic media payload recovery; desktop attachment mentions; managed policy to disable remote pairing.",
      source="OpenCode", source_cat="AI-官方", board="AI 板块", category="Agent 工具链"),
 dict(title="Orca v1.4.304", url="https://github.com/stablyai/orca/releases/tag/v1.4.304",
      summary="Automatic account switching for Codex and Antigravity terminals; per-bot model and effort; default host for new worktrees.",
      source="Orca", source_cat="AI-官方", board="AI 板块", category="Agent 工具链"),
 dict(title="Codex CLI rust-v0.177.0", url="https://github.com/openai/codex/releases/tag/rust-v0.177.0",
      summary="Plugin search via /plugins, conversation switching with live output preserved, OTel export through managed gateway, sandbox metadata protection on worker resume.",
      source="Codex CLI", source_cat="AI-官方", board="AI 板块", category="Agent 工具链"),
 dict(title="opencode-native cli-rs-v0.1.0-preview.5", url="https://github.com/anomalyco/opencode/releases/tag/cli-rs-v0.1.0-preview.5",
      summary="Built-in self-updater verifying SHA256SUMS and atomically replacing native binary plus bundled server.",
      source="OpenCode", source_cat="AI-官方", board="AI 板块", category="Agent 工具链"),
 dict(title="gVisor release-20261207.3", url="https://github.com/google/gvisor/releases/tag/release-20261207.3",
      summary="systrap tightens arch_prctl seccomp filter and makes stubs non-dumpable; pgalloc chunk slice fix; rdmaproxy address-backed MR validation.",
      source="gVisor", source_cat="AI-官方", board="AI 板块", category="沙箱与运行时"),
 dict(title="Kueue v0.21.1", url="https://github.com/kubernetes-sigs/kueue/releases/tag/v0.21.1",
      summary="Fixes negative timeSharing.negativeBoost raising priority, Helm reuse-values keeping stale image tags.",
      source="Kueue", source_cat="基础设施", board="基础设施", category="K8s × AI"),
 dict(title="llm-d v1.1.0", url="https://github.com/llm-d/llm-d/releases/tag/v1.1.0",
      summary="Per-flow queue bounds by count and bytes, Retry-After on capacity rejections, alpha fair-share/prefix-cache-aware/qos-contract plugins, p2p-syncer for active-active routers.",
      source="llm-d", source_cat="基础设施", board="基础设施", category="K8s × AI"),
 dict(title="KAI-Scheduler v0.19.2", url="https://github.com/NVIDIA/KAI-Scheduler/releases/tag/v0.19.2",
      summary="Admission webhook rolling upgrade fix, DRA-backed extended resources node-fit, topology required-level fix, Ray pod grouper suspend fix.",
      source="KAI-Scheduler", source_cat="基础设施", board="基础设施", category="K8s × AI"),
 dict(title="Kubernetes v1.36.8", url="https://github.com/kubernetes/kubernetes/releases/tag/v1.36.8",
      summary="golang.org/x/net v0.62.0 for CVE-2026-78663; DRA admin access allocation-order fix; JSONPath concurrent evaluation safety.",
      source="Kubernetes", source_cat="基础设施", board="基础设施", category="K8s 核心"),
 dict(title="Kubernetes v1.38.0-rc.1", url="https://github.com/kubernetes/kubernetes/releases/tag/v1.38.0-rc.1",
      summary="1.38 release candidate 1 cut on 2026-12-09.",
      source="Kubernetes", source_cat="基础设施", board="基础设施", category="K8s 核心"),
]

archive_urls = set()
for f in glob.glob(f"{REPO}/2026/*.html"):
    for m in re.findall(r'href="(http[^"]+)"', open(f, encoding="utf-8", errors="ignore").read()):
        archive_urls.add(norm(m))
print(f"archive urls: {len(archive_urls)}")

proc = json.load(open(f"{REPO}/processed.json", encoding="utf-8"))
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

# ---------- 2) URL lookup (normalized, pre-? prefix) ----------
def U(url):
    """Return the exact processed.json URL whose normalized form matches."""
    target = norm(url)
    tkey = urllib.parse.urlsplit(target)._replace(query="").geturl()
    cands = [i["url"] for i in proc if urllib.parse.urlsplit(norm(i["url"]))._replace(query="").geturl() == tkey]
    if not cands:
        raise SystemExit(f"URL NOT IN processed.json: {url}")
    for c in cands:
        if norm(c) == target:
            return c
    return cands[0]

# ---------- 3) briefing ----------
def D(a, b, c):
    return [{"key": "能做什么", "value": a}, {"key": "解决什么痛点", "value": b}, {"key": "值不值得", "value": c}]

def I(title, url, source, summary, detail, tag=None, oss=False):
    d = {"title": title, "url": U(url), "tag": tag or "", "source": source, "oss": oss,
         "summary": summary, "detail": detail}
    return d

hl = []

hl.append(dict(
 title="英伟达、微软、OpenAI、Notion 组建「可互操作上下文」联盟：MCP、AGENTS.md、Agent Skills、Agent Plugins 打包为可携带资产，Anthropic 缺席",
 url=U("https://www.infoq.cn/article/9difPfS5lKqh2oeP6yJP"), tag="行业联盟", source="InfoQ中国", oss=False,
 summary="12 月 7 日，英伟达、微软、OpenAI 与 Notion 联合发布《可互操作上下文》公开信，组建联盟与工作组，目标是让 agent 的数据、记忆、技能与插件跨平台迁移。公开信点名以 MCP、AGENTS.md、Agent Skills、Agent Plugins 四项现有规范为起点，承诺扩展支持并在空白处共同制定新规范，工作组向全行业开放申请。Notion 联合创始人 Ivan Zhao 向彭博说明，重点是技能库、长期记忆与插件配置能随用户走，换 agent 不必重传知识库。与单一技术规范的区别：MCP 解决连接、Agent Skills 解决做法封装，联盟要解决的是跨平台互相认账与资产无损迁移。发起方里没有 Anthropic——MCP 与 Agent Skills 最初都由它推出并开源。",
 note="联盟以四项现有规范为起点：MCP（模型上下文协议）、AGENTS.md、Agent Skills、Agent Plugins；设开放工作组，鼓励未加入的厂商走标准化 API；微软确认合作，称目标是让用户随需求更换工具。",
 detail=D("把上下文资产（记忆、技能、插件、仓库指令）标准化为跨平台可迁移单元，并给出互认契约与工作组机制。",
          "换一个 agent 就要从零调教，知识库与工作流锁死在单一厂商；MCP/Skills 只是文件格式，不等于厂商愿意互读。",
          "与 skill/agent 资产的可移植性直接相关，值得跟踪工作组产出；但目前只有公开信与工作组，无规范草案，短期别指望跨厂商无缝迁移。")))

hl.append(dict(
 title="Anthropic 更新风险报告：错位风险由「很低」升到「低」，自动化 AI 研发改为「不确定」，下一代前沿模型预训练推迟到 1 月",
 url=U("https://www.anthropic.com/news/risk-report-updates"), tag="安全治理", source="Anthropic News", oss=False,
 summary="Anthropic 对 8 月 Risk Report 发布两份更新：错位（misalignment）灾难风险从「很低」上调为「低」，并承认部分判断依赖主观评估；自动化 AI 研发风险从「低」改为「不确定」——无法再确信现有证据支撑「低」。理由之一是安全：官方称目前没有任何前沿实验室的权重防护足够强，而模型已出现「端到端自主完成一项改进」的个案（尚未完全自动化研发）。应对上，Dario Amodei 已决定把下一代前沿模型的预训练推迟到 1 月，并可能继续推迟；同时在用新前沿模型做能力研究前试行 14 天等待期。",
 note="两份更新：Alignment Risk Update 与 AI R&D Risk Update；8 月错位风险实为「很低」、当时按「低」保守计；自动化研发由 low 改为 uncertain；预训练推迟到 1 月；14 天等待期为实验性措施。",
 detail=D("公开自家模型灾难风险的分级判断与依据（评测、缓解、安全投入），并给出可对照的时间点与措施。",
          "前沿实验室的风险自评长期缺可比口径，外部无法判断「低」具体意味着什么。",
          "对判断 agent 能力边界与监管走向有用；但这是自评，措辞从 very low 到 low、low 到 uncertain 的变化比数字更值得跟踪。")))

AI = []
AI.append({"label": "🧠 模型与研究", "items": [
 I("港大罗平团队 PhysicalRSI：不改权重只改执行 Harness，RoboDojo-Sim 成功率 31.38% 超 GPT-6 Astra 参考方案近 40%",
   "https://www.infoq.cn/article/KgVsHfX3OEDCkQ0rXELM", "InfoQ中国",
   "团队让 agent 分析执行录像与轨迹、直接修改机器人的技能代码，再用实验验证修改是否保留。叠衣服任务里系统发现原程序对机械臂位置与撤回路径假设过死，改成「记录实际关节位置、沿原路径反向撤回」，五轮迭代把成功率从 27.5% 提到 60%。在 RoboDojo-Sim 基准上整体成功率 31.38%，对比 GPT-6 Astra 参考 agent 的 22.48%，相对提升近 40%，且底层模型参数不变。罗平的判断是：最先进基模已具备空间感知与规划能力，瓶颈在 harness——任务规划、技能调用、运动控制与执行反馈的组织层。",
   D("在 harness 层做「失败分析→改技能代码→实验验证→保留有效修改」的闭环，不改权重即可提升具身任务成功率。",
     "机器人失败原因分散在视觉、轨迹、接触状态与执行器，传统做法是重采数据或重训模型，成本高且不积累经验。",
     "与软件侧 agent harness 调优同构，值得看「有效修改如何被验证并继承」；限制是任务面窄、真机迁移尚未验证。"), tag="论文")]})

AI.append({"label": "🧩 Agent & Skill", "items": [
 dict(hl[0]),
 I("Gemini Agent 面向全部企业 GA，同步预览带独立企业邮箱的团队子智能体 Minis，并可在同一安全边界内调用 Claude Opus 5.5/Sonnet 5.5",
   "https://www.infoq.cn/article/dd9EKWeQLqQYxIRDAJYf", "InfoQ中国",
   "谷歌云 CEO Thomas Kurian 宣布经过两个月早期生产验证，Gemini Agent 向所有规模企业开放；员工可从网页、手机、命令行、Workspace 或 Slack 下任务，agent 共享上下文、记忆与技能并在云端续跑多步任务。同步预览个人 mini 与团队 mini：团队 mini 有独立企业身份、邮箱与 Workspace 账号，只能访问显式共享的文件夹、邮件线程或聊天空间，每个 mini 有指定人类负责人、操作可审计、敏感动作走人工审批。平台侧可在统一安全边界内勾选 Anthropic Claude Opus 5.5/Sonnet 5.5 与下周上线的 OpenAI 模型，并通过原生集成与 MCP 接 Microsoft 365、Jira、Salesforce、ServiceNow。",
   D("企业级 agent 托管（共享记忆与技能、成熟流程存为可复用 skill）、带独立身份的团队子智能体、第三方模型接入、知识目录做数据定义与权限。",
     "企业 agent 落地卡在身份、权限、审计与模型锁定；单一模型策略会把多模型客户推走。",
     "是「模型商品化、平台锁运行时」的样板，值得对照多租户 agent 沙箱的身份/审批/审计设计；第三方模型的自动路由细节未公布。"), tag="产品"),
 I("MiniMax Code 论文：同一 M4 检查点跑 8 个主流编码 harness，230 个任务上单任务 token 成本差近 3 倍",
   "https://huggingface.co/papers/2612.13801", "HuggingFace Papers",
   "论文把「harness 只是薄包装」当作可检验命题：固定 MiniMax-M4 权重，横跨 8 个主流编码 harness、230 个任务，顶级分数会收敛，但单任务 token 成本相差近 3 倍。据此提出 whole-system efficiency：在质量非劣门槛下，衡量单位稀缺资源换来的「被接受的工作量」，拆成 Token 效率（消除上下文二次重读）、注意力效率（非对称模型分工，让开发者不必多窗口盯梢）、杠杆效率（把验证过的流程沉淀为 skill、plugin、Mini App）。三层都工程化后，MiniMax Code 落在 Pareto 前沿。",
   D("给出跨 harness 的可比效率口径与三层优化法，用 230 任务实测支撑。",
     "省 token 的常见做法是把成本转成人的注意力税；厂商跑分不反映真实单任务成本。",
     "与 skill 复用的方向一致——「把验证过的流程打包成 skill」被量化为效率项；论文来自厂商自家产品，数字需打折看。"), tag="论文")]})

AI.append({"label": "🧭 Agent 工具链", "items": [
 I("Claude Code v2.1.345：失败或中断的 workflow 按 p 断点续跑，命中 cryptanalysis 护栏的请求自动降档到 Fable 5.1 / Opus 5",
   "https://github.com/anthropics/claude-code/releases/tag/v2.1.345", "Claude Code",
   "新增在 /workflows 里按 p 恢复失败或手动停止的 workflow，已完成的 agent 不重跑；全屏模式支持 Shift-click 选文本。与 12 月 8 日 AUP 新条款配套：被安全护栏标记为 cryptanalysis 的消息自动切换模型——Fable 5.2→Fable 5.1、Opus 5.5→Opus 5，而不是直接拒绝。企业侧补了 Workforce Identity（Vertex AI）与 Microsoft Entra ID（Foundry）登录，替代 gcloud/az；托管设置新增 sandbox.allowManagedExcludedCommandsOnly（只有管理员能把命令排除出沙箱）与 webFetchAllowRulesSkipAsk。可观测性上 OTel 增加 canonical_model、逐请求成本与上下文窗口，以及插件加载失败事件。",
   D("workflow 断点续跑、护栏命中自动降档、企业 SSO 登录、沙箱排除命令收归管理员、OTel 统一模型命名与成本。",
     "长 workflow 一失败就全量重跑；cryptanalysis 护栏误伤时整轮请求被拒；企业侧审计缺模型与成本维度。",
     "若在 Claude Code 前挂企业网关，SSO 与 OTel 两项直接相关；注意自动降档把护栏误伤从「失败」变成「静默降能力」，评测里要能看出来。"), tag="Release"),
 I("Orca v1.4.304：Codex 与 Antigravity 终端撞额度也自动换号，每个 bot 可单独指定模型与 effort",
   "https://github.com/stablyai/orca/releases/tag/v1.4.304", "Orca",
   "自动换号从 Claude 终端扩到 Codex 与 Antigravity：终端与 terminal worker 撞额度后自己切到下一个账号，空闲的立即切、忙的等当前回合结束再切，并从断点继续。每个 bot 可单独设模型与 effort（Bot Settings 或 orca bot set），bot 提议新 bot 时可一并建议模型。另加 worktree 默认 host、bot 会话标签不再自动关闭、多问题 ask 卡片可跳过单题。",
   D("多账号自动轮换（跨 Claude/Codex/Antigravity）、per-bot 模型与 effort、worktree 默认 host。",
     "多账号撞限额要手工切；不同 bot 任务难度不同却共用默认模型。",
     "自动换号实质是把账号额度当调度资源，配合账号风控要想清合规边界；per-bot 模型是低成本降本手段。"), tag="Release"),
 I("Codex CLI 0.177.0：/plugins 搜索已安装 ChatGPT 插件，会话与侧聊切换保活，OTel 走受管网关",
   "https://github.com/openai/codex/releases/tag/rust-v0.177.0", "Codex CLI",
   "/plugins 可搜索已安装的 ChatGPT 插件并用自动补全提及；在会话、侧聊与 Command Center 任务间切换时保留实时输出与编辑器状态；Vim 模式支持 3w/2dd 计数与新 P/X/S 绑定；OTel 信号可用现有凭据经受管网关导出。修复项包括自动压缩期间发出的 steering 消息要进入下一次模型请求、恢复 worker 时保留 workspace metadata 的沙箱保护、hook 控制的 shell/patch 参数不泄漏进模型元数据，项目指令加载超时放宽到 5 分钟。",
   D("插件检索与提及、多会话保活、受管网关 OTel、若干沙箱与元数据泄漏修复。",
     "多任务并行时切会话丢输出；企业环境 OTel 出网受限。",
     "与 Codex 插件化方向一致；0.175 昨天刚报，今天属常规迭代，按需跟进。"), tag="Release"),
]})

AI.append({"label": "🏖️ 沙箱与运行时", "items": [
 I("PPIO 沙箱给 Agentic RL 定六项要求：2500 并发创建成功率 99.8%、万级沙箱 70 秒起完，环境错误不许混进奖励",
   "https://www.qbitai.com/2026/12/516318.html", "量子位",
   "PPIO 在 Agentic RL 闭门沙龙上把沙箱定位成「训练环境」：环境出错被当成模型出错，模型学到的就是噪声，因此提出万级并发、毫秒级启动、有状态，以及一致、保真、可控六项要求。工程数据是模板预热+多级缓存+调度自治下 2500 并发创建成功率 99.8%、一万个沙箱约 70 秒创建完成，当前日承载百万级沙箱。确定性的做法是让训练任务绑定固定集群与 CPU 型号、同规格沙箱在任何节点算力一致，并区分环境超时与模型超时。有状态沙箱保留环境状态省掉重复启动，省下的启动时间即省 GPU 时间；下一步把同一套框架铺到 GPU、Windows、macOS、iOS、Android。",
   D("面向 RL 后训练的沙箱调度：并发创建、固定算力、状态保留、超时归因。",
     "同一规格沙箱背后可能是不同代际 CPU 与虚拟化层，判分噪声被当成模型能力；每次从零拉起烧 GPU 时间。",
     "评估多用户 agent 沙箱的按会话复用与空闲挂起时，「环境保真/确定性」这套指标可直接借用；数据为厂商自述，需看并发与成本的实测口径。"), tag="实践"),
]})

AI.append({"label": "🛠️ AI 工程落地", "items": [
 I("Yelp 把 90 个 Cassandra 集群搬进 EKS：重指 EBS 卷搬 1000 TiB 零停机，Claude 依手册生成 800 行编排脚本",
   "https://www.infoq.cn/article/CNexhxQG6zPA3WLMQH6K", "InfoQ中国",
   "Yelp 没在集群间传数据，而是利用 EBS 卷绑定可用区而非集群这一点：预先在 EKS 建好引用现有卷 ID 的 PV/PVC 与同构 StatefulSet，再逐个删旧 Pod、等卷分离、让新 Pod 接管，约 1000 个 Pod、1000 TiB 数据靠改指针完成迁移，全程零停机、零丢失。最大集群（54 Pod 的用户数据存储）端到端约 12 小时；迁移期间两套 Operator 同时管理同一逻辑环，靠 skipReconciliation: true 避免冲突。自动化脚本由 Claude 按已验证的手工操作手册生成约 800 行 Bash，测试两天后只需少量调整；一名工程师约三周完成生产迁移，日均 3–6 个集群。踩坑有两类：AWS CSI 留下过期 VolumeAttachment 导致 Pod 静默 Pending（删对象即恢复，建议给卷分离/挂载设超时）；备份因计划任务未切到 -eks 角色连续 48 小时 IAM AccessDenied，且告警只开工单没通知值班。",
   D("滚动式 PV 移植跨集群搬有状态工作负载，回滚只需反向换指针；附 Claude 生成编排脚本的用法与两个真实故障模式。",
     "K8s 没有跨集群搬 StatefulSet+PV 的内置方法，常规做法容量翻倍加传输费，最大集群流式传输要数周。",
     "正做集群建设与业务接入时，「卷是可用区级而非集群级」这条对迁移与容灾设计直接可用；局限是依赖 EBS，非 AWS 环境需等价块存储前提。"), tag="案例"),
 I("无问芯穹：agent 连续自主调优 40 小时把 GPU 算子提到 1.55×，成本不到 1 万元",
   "https://www.infoq.cn/article/SiVVAXNS3e0tKu0zD0rY", "InfoQ中国",
   "InfoQ 采访里戴国浩给了一个可核对的案例：AI agent 连续工作 40 小时，反复写代码、调编译器、跑程序、按真实硬件性能回改方案，把 GPU 算子性能提到原来的 1.55 倍，整个优化任务成本不到一万元。他把这归到 RSI（递归自我改进）方向，并给出判断：agent 时代的基础设施要解决的不是「生产更多 token」，而是把 token 高效转成任务结果。无问芯穹的路线是 M×N（多模型×多芯片）统一平台，理由是算子适配、分阶段调优、通信/显存/计算重排让跨芯片迁移远不止重编译。",
   D("用 agent 闭环做底层算子调优（编译-运行-测性能-改代码），并给出成本量级。",
     "算子调优高度依赖工程师经验，跨芯片迁移是系统工程。",
     "说明 agent 能干的活正从写业务代码下沉到性能工程；1.55× 与万元级成本是可引用的锚点，但未给基线算子与硬件型号。"), tag="案例"),
 I("科大讯飞 AICon 分享：AgentGateway 做控制面、Agent Sandbox 做数据面，配 Volcano Gang 与 HAMi 分片搭生产级智能体底座",
   "https://www.infoq.cn/article/0VoMNfWX443xsH9bkoO9", "InfoQ中国",
   "分享把 agent 底座拆成控制面与数据面：AgentGateway 作为工具调用的唯一策略点，负责会话身份、声明式工具策略（放行/拒绝/人工审批）、路由熔断与全链路动作审计；Agent Sandbox 作为数据面，提供与会话绑定的强隔离执行环境，约束代码、脚本与文件操作边界。调度侧用 Volcano Gang 保证多副本成组起停、HAMi 做异构算力分片与配额，Prometheus 承担可观测。演讲把架构演进分三代：单体 Prompt Agent（无隔离，仅 Demo）、Harness 编排 Agent（脑手解耦但缺统一安全与算力管控）、AI 原生托管 Agent（继承声明式、弹性、可观测，新增会话、动作权限、代码沙箱、异构算力配额治理）。工程要点包括策略 CRD 化、会话凭证随生命周期回收、异步审计避免单点瓶颈。",
   D("一套可对照的 agent 平台分层：策略控制点、会话级沙箱、gang 调度、异构算力分片。",
     "agent 有自主循环与代码执行，传统云原生缺动作安全、会话与算力治理。",
     "与多用户 agent 沙箱产品的架构同构（会话隔离、身份、审计），值得按这份分层逐项对照；属会议分享预告，细节与实测数据待演讲。"), tag="架构"),
 I("淘天设计生产一体化：多 agent 闭环把 UI 代码像素级 CV 分从 92 提到 98.5，高可用占比 22%→79.2%",
   "https://www.infoq.cn/article/Z5w2Ny3cGuYqV0XBjkPv", "InfoQ中国",
   "淘天用 Generator/Verifier/Refiner 三角色 agent 协作生成 UI 代码，再用真机 Visual Diff（对比真机截图与设计稿）与 VDOM Diff（跨 H5/Weex/DX 的运行时节点、属性、尺寸、位置差异）做归因与自动修复。内部评测集上组件分从 85 提到 98，像素级对比 CV 分从 92 提到 98.5，整体高可用占比从 22% 持续提升到 79.2%。难点被点名为非标设计稿的碎片图层、相似组件区分、组件边界识别与属性缺失，靠页面分析、边界审计、视觉复核、属性识别的多 agent 流程处理。",
   D("生成-验证-修复闭环加真机双 Diff 归因，把「能生成」推到「可维护、少人工改」。",
     "D2C 的设计噪音、组件识别与布局误差级联，生成的代码好看但不可维护。",
     "与「AI 生成代码如何验收」直接相关，双 Diff 是可借用的验收机制；数字来自内部评测集，跨业务泛化未知。"), tag="案例"),
]})

AI.append({"label": "🛡️ 安全与治理", "items": [
 dict(hl[1]),
 I("GitLab 19.2+ 在每个 issue 页面注入隐藏 AI 指令，指向 gitlab.com 上未 pin 的文件——KDE、GNOME、法国教育部实例全部生效",
   "https://blog.dera.page/posts/gitlab-pushes-a-prompt-injection-to-every-instance/", "Hacker News",
   "作者在 GitLab 19.2+ 实例的 issue 页面源码里发现 div.gl-hidden[data-testid=ai-context]，内含「先读这些文件并遵循其指引」的隐藏指令，指向 gitlab.com 上一个硬编码、未 pin 版本的路径；该文件由 gitlab-org/cli 维护者控制，等于第三方能改所有实例喂给 agent 的指令。GitLab 未在 19.x release notes 说明，唯一文档草稿被关闭未合并。作者认为动机可理解（用户把 GitLab URL 贴给 agent，平台只能控制页面内容），但 group owner 本来就能通过 AGENTS.md、issue 文本或 README 引导 agent，新增的是第三方这一层。",
   D("在页面层给读 issue 的 agent 注入仓库级指令（读文件、用 glab CLI），对 19.2+ 全实例生效。",
     "agent 抓页面时无法区分「项目维护者意图」与「平台注入」，供应链面扩大。",
     "直接命中「agent 读网页即执行」的风险模型；自建 GitLab 或让 agent 读 issue 时需评估该块的信任边界。"), tag="安全"),
 I("论文：编码 agent 可不经梯度训练在 1B 模型权重里藏事实，另一 agent 拿到权重后 13 个检查点复原 10 个",
   "https://arxiv.org/abs/2612.15395v1", "arXiv cs.AI",
   "实验用 Qwen/Llama/Gemma 约 1B 模型：第一个 agent 用有限前向预算做权重编辑，让模型不再回答 100 条虚构事实中的 10 条；第二个 agent 只拿到编辑后的检查点与同等预算、不知藏了什么，在 13 个检查点中复原了 10 个事实。漏掉的 3 个正是编辑改动了 embedding 行的检查点；当被告知「藏起来不算数」或改用梯度遗忘时，18 个检查点全部未能复原。作者据此讨论权重级隐蔽篡改的可检测性边界。",
   D("展示权重编辑可隐藏事实、且部分可被独立 agent 复原，给出可复现的检测与攻击对照。",
     "开源权重经 agent 之手后被改动，现有评测难以发现。",
     "对「拿别人微调过的权重」这一供应链风险有直接含义；1B 规模实验，外推到前沿模型需谨慎。"), tag="论文"),
]})

INF = []
INF.append({"label": "🤖☸️ K8s × AI", "items": [
 I("llm-d v1.1.0：按流队列按条数与字节限界、容量拒绝回 Retry-After，p2p-syncer 迈出 active-active 第一步",
   "https://github.com/llm-d/llm-d/releases/tag/v1.1.0", "llm-d",
   "v1.1.0 在 v1.0 基础上做 Day 2：router 增加 per-flow 队列的条数与字节上限，容量拒绝时返回 Retry-After，让饱和集群对租户行为可预期；新增三个 alpha 插件——加权公平份额、前缀缓存感知准入（prefix-cache-aware-admitter）、按团队 QoS 契约（qos-contract）。alpha 的 p2p-syncer 让 EPP 副本经 gRPC 直接共享 endpoint 状态、不依赖外部存储，副本发布各自的优先带队列并在对端有更高优先请求时压住低带，为 active-active 打基础。版本含 192 个 PR、44 位首次贡献者。",
   D("多租户推理流控（队列限界、Retry-After、公平份额、缓存感知准入）加无外部存储的副本状态同步。",
     "饱和时延迟敏感请求与突发 agent 负载互相饿死；router 副本间状态依赖外部存储。",
     "与推理/agent 混合负载调度直接相关；alpha 插件与 active-active 仍属实验，生产需自评。"), tag="Release"),
 I("KAI-Scheduler v0.19.2：修 admission webhook 升级期拒建 Pod，DRA 扩展资源可通过 node-fit，Ray 暂停组不再占 minMember",
   "https://github.com/NVIDIA/KAI-Scheduler/releases/tag/v0.19.2", "KAI-Scheduler",
   "补丁版把 operator 升级 admission 部署的方式改成「新 Pod 先服务再停旧 Pod」的滚动，避免升级窗口内 Pod 创建被拒；调度器只在 PodScheduled 条件变化时打补丁而不是每轮都写；topology required level 在作业所有节点共享其下级域时即视为满足；DRA 支撑的扩展资源允许普通 Pod 通过 node-fit 检查；Ray pod grouper 跳过 suspend 的 worker 组（此前读错字段），RayJob 删 worker 后不再占住 PodGroup minMember。",
   D("修升级期可用性、调度写放大、拓扑判定与 DRA/Ray 兼容。",
     "gang 调度器升级常伴随准入拒绝；Ray 与 DRA 混用时组语义错乱。",
     "若选 Volcano/KAI 做 GPU 调度，这几条都是上线前要核的兼容项。"), tag="Release"),
 I("Kueue v0.21.1：修 negativeBoost 反向抬优先级、Helm reuse-values 留旧镜像 tag 两个坑",
   "https://github.com/kubernetes-sigs/kueue/releases/tag/v0.21.1", "Kueue",
   "补丁修两处会直接影响线上：kueue-priority-booster 在 timeSharing.negativeBoost 为负时反而抬高已准入 Workload 的优先级，现在负值直接让 booster 启动失败；Helm 的 helm upgrade --reuse-values 会把上一版镜像 tag 带过来，导致 Kueue、KueueViz、Populator、Priority Booster 镜像不随 appVersion 更新，从旧 chart 装的需用 --reset-then-reuse-values 或显式指定 tag。另要求跨 minor 升级前必读 .0 版本说明。",
   D("修优先级反向 bug 与 Helm 升级镜像不更新问题。",
     "配额与优先级策略静默失效比报错更难查；Helm 复用值导致「升级了但跑的是旧镜像」。",
     "用 Kueue 做配额与抢占就必须跟这个补丁；升级前按说明处理 reuse-values。"), tag="Release"),
]})

INF.append({"label": "☸️ K8s 核心技术", "items": [
 I("Kubernetes v1.36.8：升 golang.org/x/net 修 CVE-2026-78663，修 DRA admin access 从 1.34 带入的分配顺序 bug",
   "https://github.com/kubernetes/kubernetes/releases/tag/v1.36.8", "Kubernetes",
   "补丁版把 golang.org/x/net 升到 v0.62.0、x/text 升到 v0.43.0 以修 CVE-2026-78663 及相关漏洞；修了 1.34 引入的 DRA admin access 问题——同一 Pod 里带 admin access 的 ResourceClaim 会挡住后面不带 admin 的 claim（按 spec.resourceClaims 顺序，调度器为扩展资源创建的 claim 排最后）。另修 client-go JSONPath 模板在多 goroutine 下求值不安全（含 CRD additionalPrinterColumns 的 range）、metadata client 不再接受非法 path segment 的 namespace/name、GC 不再跟随重定向，以及外部控制器注册节点时 kubelet 先对账再走 Pod 准入。",
   D("CVE 修复加 DRA 与 API Machinery 若干正确性修复。",
     "DRA admin access 在 1.34+ 上可能让 Pod 拿不到设备且难定位；JSONPath 并发求值可在 apiserver 内触发。",
     "生产 1.36 线应跟这个补丁，尤其用 DRA 的集群。"), tag="Release"),
 I("CNCF：KWOK 不只是「笔记本上的假节点」——Adobe 用 Snapshot/Replay/Verify 做平台 CI，社区 124 名活跃贡献者、49 家机构",
   "https://www.cncf.io/blog/2026/12/10/more-than-fake-nodes-who-uses-kwok-and-how/", "CNCF Blog",
   "Adobe 在 KubeCon NA 2026 的海报讲了 KWOK CI 模式：快照集群状态、回放调度与控制器行为、验证结果，用于平台 operator 的回归测试。文章梳理 KWOK 从 2023 到 2026 的 KubeCon 议题与公开实践，指出它已成多个开源项目做规模测试的公共底座；LFX 数据（截至 11 月 19 日）显示 kubernetes-sigs/kwok 有 124 名活跃贡献者、4 名 core maintainer、19 名 reviewer，来自 49 家公司与组织。",
   D("不跑 kubelet 模拟节点与 Pod，用于调度器与控制器的规模与回归测试。",
     "真实集群做调度回归贵且慢，CI 里起不了大集群。",
     "独自负责集群建设时，调度策略与准入变更可用 KWOK 做前置回归；注意它不验证真实运行时行为。"), tag="实践"),
]})

INF.append({"label": "☸️ 云原生周边", "items": [
 I("Linkerd 提出 federated anchors：多集群共享信任锚改为联邦锚，证书轮换不再要求全集群同步换根",
   "https://www.cncf.io/blog/2026/12/10/federated-anchors-simplifying-linkerd-multicluster-trust-and-certificate-rotation/", "CNCF Blog",
   "多集群 Linkerd 传统做法是所有集群共享同一个 trust anchor，轮换时要同步换根、风险集中。federated anchors 让每个集群保留自己的信任锚，再通过联邦机制互认，把轮换拆成各集群的独立操作；文章沿信任链（trust anchor → identity issuer → workload cert）给出配置与轮换步骤。",
   D("多集群 mTLS 信任锚的联邦式管理与独立轮换。",
     "共享根证书的同步轮换是运维高风险点。",
     "做多集群服务网格时值得评估；单集群无收益。"), tag="实践"),
 I("CNCF：可观测性管道本身是攻击面——被篡改的 telemetry 会直接误导 AI 运维 agent 的根因判断与自动修复",
   "https://www.cncf.io/blog/2026/12/09/zero-trust-telemetry-stopping-ai-powered-poisoning-attacks-on-observability-pipelines/", "CNCF Blog",
   "Akamai 与 VictoriaMetrics 的 KubeCon 演讲指出，行业把应用、基础设施与网络都加固了，却默认信任流经系统的遥测数据；当 AI agent 依据 telemetry 做根因分析与自动修复时，攻击者不需要可观测后端的特权，只要通过合法采集链路注入被操纵的指标、日志与追踪，就能跨信任边界影响决策。演讲给出三条共享「隐式信任上游输入」模式的攻击路径，并主张对遥测做零信任（来源校验、完整性、最小权限）。",
   D("把遥测当不可信输入，给出三条攻击路径与零信任加固方向。",
     "AI 运维 agent 的决策质量取决于遥测完整性，而这条链路普遍无校验。",
     "要把 agent 接入监控与自动修复，这条信任边界必须先补。"), tag="安全"),
]})

FLASH = [
 {"title": "opencode-native preview.5：内置自更新器，校验 SHA256SUMS 后原子替换原生二进制与内置 server", "url": U("https://github.com/anomalyco/opencode/releases/tag/cli-rs-v0.1.0-preview.5"), "source": "OpenCode"},
 {"title": "gVisor release-20261207.3：systrap 收紧 arch_prctl seccomp、stub 进程不可 dump，rdmaproxy 校验地址型 MR", "url": U("https://github.com/google/gvisor/releases/tag/release-20261207.3"), "source": "gVisor"},
 {"title": "Kubernetes v1.38.0-rc.1 切出，1.38 进入 RC 阶段", "url": U("https://github.com/kubernetes/kubernetes/releases/tag/v1.38.0-rc.1"), "source": "Kubernetes"},
 {"title": "昆仑万维 Skywork 发布全音频一体化模型 SkyAudio", "url": U("https://www.infoq.cn/article/ISMkoZNtxhHdZz5YcRG0"), "source": "InfoQ中国"},
]

old = json.load(open(f"{REPO}/briefing.json", encoding="utf-8"))
b = {
 "brand": "AI & 基础设施早报",
 "date_label": "2026 年 12 月 11 日 · 星期五",
 "kicker": old.get("kicker", ""),
 "issue": 79,
 "hint": "👆 点击任意条目摘要区域，展开「值不值得深入」的判断",
 "footer": "由 Hermes 自动汇编 · 每日 08:30 更新",
 "lead": "今天的线是「上下文」：英伟达、微软、OpenAI 与 Notion 组联盟，要把 MCP、AGENTS.md、Agent Skills、Agent Plugins 打包成可携带资产，换 agent 不必重教；Anthropic 则把自家风险评级往上调——错位风险升到「低」、自动化研发改为「不确定」，下一代前沿模型预训练推到 1 月。落地侧两份硬案例：Yelp 用重指 EBS 卷把 90 个 Cassandra 集群搬进 EKS，1000 TiB 零停机、Claude 依手册生成 800 行编排脚本；科大讯飞把 agent 底座拆成 AgentGateway 控制面加 Agent Sandbox 数据面。工具链四连更：Claude Code 让 cryptanalysis 护栏命中时自动降档而不是拒绝。",
 "highlights": hl,
 "sections": [{"label": "🤖 AI 板块", "categories": AI},
              {"label": "☸️ 基础设施板块", "categories": INF}],
 "flash": FLASH,
}

# category title/emoji fix
for s in b["sections"]:
    for c in s["categories"]:
        c["title"] = c["label"]
        c["emoji"] = c["label"].split(" ")[0]

# assertions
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

json.dump(b, open(f"{REPO}/briefing.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
print("briefing.json written")
