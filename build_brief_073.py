#!/usr/bin/env python3
# Build briefing.json for issue 073 (2026-12-05). URLs are resolved from processed.json only.
import json, sys

BASE = "/Users/endverse/code/endverse/daily-brief"
PROC = json.load(open(f"{BASE}/processed.json", encoding="utf-8"))
URLS = [p["url"] for p in PROC]


def U(key):
    """Resolve a processed.json URL by unique substring; never hand-write URLs."""
    hits = [u for u in URLS if key in u]
    if len(hits) != 1:
        raise SystemExit(f"URL lookup failed for {key!r}: {len(hits)} hits {hits[:4]}")
    return hits[0]


def item(title, url_key, summary, source, tag=None, oss=False, detail=None):
    d = {"title": title, "url": U(url_key), "summary": summary, "source": source}
    if tag:
        d["tag"] = tag
    d["oss"] = oss
    if detail:
        rows = []
        for row in detail:
            if isinstance(row, dict):
                rows.append({"key": row["key"], "value": row["value"]})
            else:
                k, v = row
                rows.append({"key": k, "value": v})
        d["detail"] = rows
    return d


# ---------------------------------------------------------------- highlights
highlights = [
    {
        "title": "Agent Sandbox v1.0.13：Sandbox 状态条件持久化，WarmPool 抢占与路由鉴权收口",
        "url": U("agent-sandbox/releases/tag/v1.0.13"),
        "summary": (
            "kubernetes-sigs/agent-sandbox 发布 v1.0.13，把 Sandbox 的 PodScheduled 与 Finished 两个 condition 改成持久化：没有 Pod 时不再删掉条件，"
            "而是报 status=False/reason=PodAbsent，过期报 SandboxExpired；Finished 一旦置位就不再移除，挂起期间也保留，因此 SandboxClaim 的 ttlSecondsAfterFinished "
            "会在挂起期间继续倒计时、可能把已完成的 Sandbox 连同 PVC 删掉。控制器侧修了三处竞态：孤儿 Pod/Service/PVC 被回收前先直连 apiserver 读 Sandbox 再决定是否收养，"
            "SandboxClaim 绑定的 Sandbox 被删后会重建而不是停留在 Ready，WarmPool 缩容时用 UID+ResourceVersion 前置条件删除、跳过已被 claim 收养的实例。"
            "sandbox-router 改为 fail-closed：检测到旧 Python router 的 ROUTER_AUTH_TOKEN 却跑在 allow-all 或未强制 tokenreview 的模式下直接拒绝启动；"
            "sandboxd 作为 PID 1 会用 SIGCHLD + 10 秒扫 /proc 回收孤儿孙进程，关闭时对 gRPC Execute 起的进程先 SIGTERM 再 SIGKILL。"
        ),
        "note": (
            "要点：两个 condition 语义变了（看 status 而不是看条件是否存在），升级后检查依赖 condition 存在的客户端；"
            "Finished=True 在挂起期间保留 → claim 的 TTL 会继续跑，是这版最容易踩的行为变化；"
            "router 的 ROUTER_AUTH_TOKEN 需要在升级前清掉或切到 scoped-token/tokenreview+require-token；"
            "SDK 侧补了 stdin 流式写入、PTY 尺寸与进程/指标接口，并加了 Harbor 评测集成与 Claude、OpenAI Managed Agents 示例。"
        ),
        "detail": [
            {"key": "能做什么", "value": "Sandbox/SandboxClaim/SandboxWarmPool 三层控制器把「预热池—认领—回收」的竞态收进 API 前置条件；sandboxd 以 PID 1 身份管进程树与信号；router 对鉴权配置 fail-closed。"},
            {"key": "解决什么痛点", "value": "agent 沙箱的难点不在创建而在回收：Pod 被 drain/驱逐时被误标完成、warm pool 缩容删掉刚被认领的实例、绑定的沙箱被删后 claim 还挂在 Ready——这些都是长跑 agent 平台才会遇到的真实故障。"},
            {"key": "值不值得", "value": "值得升级并读 Action Required：如果你们用 agent-sandbox 做多租户沙箱，这版修的是生产级竞态；但 condition 语义变化与 TTL 行为变化要先改客户端和 claim 配置再升。"},
        ],
    },
    {
        "title": "openJiuwen 企业版：多副本 agent 运行时 + 资源池化，邮储银行生产大范围上线",
        "url": U("h6bhTudo7gSSKDCXsqzA"),
        "summary": (
            "openJiuwen 把单机版 JiuwenSwarm 的企业形态改成「共享资源池 + 按需分配」：新增 agent-runtime 运行时服务，向下统一调度集群物理资源，"
            "向上支撑多智能体协作，多租户按副本隔离，并落地高可用多副本、灰度配置与全链路审计。"
            "与中国邮政储蓄银行联创的「智能体执行引擎」已在行内生产环境大范围推广，接行内 SSO、自建 SkillHub 和存量业务系统，"
            "技能与工具统一准入、沙箱隔离执行，任务与调用全程留痕，先落地会议预约、定时任务、纪要整理这类高频办公场景。"
            "底层做 A+K（昇腾 + 鲲鹏）算力亲和与通智网存协同调度，官方称单机时代「一人一实例」的独占模式是成本失控的主因。"
        ),
        "note": (
            "要点：从单机蜂群改成分层架构——协作层（AgentTeam/SwarmFlow/Symphony）+ 分布式运行时 agent-runtime + 复用 Core/Memory；"
            "企业版的卖点是副本级隔离、高可用多副本与资源池化；金融场景的合规落点是统一 SSO、技能准入、沙箱执行与全链路留痕。"
        ),
        "detail": [
            {"key": "能做什么", "value": "资源池化 + 按需分配的 agent 运行时：多副本承载并发、单副本故障不中断服务，多租户按副本隔离工作目录与技能权限，配套灰度与审计；协作层保留 Agent Swarm 自主分工、AgentTeam 集群模式与 SwarmFlow 可控编排。"},
            {"key": "解决什么痛点", "value": "单机跑多 agent 的三个硬伤：并发一高首条消息要等半分钟、长对话越聊越慢、单点故障即服务中断；以及多租户共用一台机器时数据边界与技能权限无法硬隔离。"},
            {"key": "值不值得", "value": "值得看它的分层方式（协作层 / 运行时 / 资源池）而不是具体实现——这与你把多用户 agent 放进共享集群的思路一致。门槛是它绑定昇腾+鲲鹏生态，通用 x86 集群上的成熟度与社区活跃度还需自己验证。"},
        ],
    },
]

# ---------------------------------------------------------------- AI section
model_items = [
    item(
        "MedGemma 2 正式可用：基于 Gemma 4，从问答扩到可编排工具的工作流",
        "research.google/blog/introducing-medgemma-2",
        "Google 把 MedGemma 2 做到 GA，基座换成 Gemma 4，定位从 1/1.5 的医学问答扩到「能调用工具的多步临床工作流」。官方给出的生态数字：初代被下载超 1000 万次、6 万+ 独立用户、1000+ 衍生模型，底层研究已发表在 Nature Medicine。开放权重、可按不同基础设施部署，面向的是要自己承担临床与合规责任的开发者。",
        "Google Research",
        tag="开放模型",
        oss=True,
        detail=[
            {"key": "能做什么", "value": "在 Gemma 4 上做医学后训练，支持工具调用与多步工作流（检索、计算、结构化输出），而不是只答一道题；权重开放，可本地或私有云部署。"},
            {"key": "解决什么痛点", "value": "医疗数据不能出内网，闭源 API 走不通；通用开源模型在医学术语与结构化病历上又不够稳，需要在开源档位上有专门后训练的模型。"},
            {"key": "值不值得", "value": "做医疗/保险类合规场景才值得；纯基础设施方向可以先记着「Gemma 4 基座 + 工具调用」这个组合，等 Gemma 4 的通用版本落地再看。"},
        ],
    ),
    item(
        "Mistral Crash Dynamics：秒级预测整车正面碰撞形变，权重 2027 年 1 月开源",
        "mistral.ai/news/mistral-crash-dynamics",
        "Mistral 发布物理基础模型 Crash Dynamics（Crashtral），输入整车结构、数秒内预测正面碰撞下的完整形变轨迹，并声称能跨车型泛化碰撞物理；研究侧把 scaling law 搬到了整车碰撞仿真。属于 Forged 专门模型家族（与 Timestral、Clipstral 并列），当前是早期预览，开放权重计划 2027 年 1 月上 Hugging Face。",
        "Mistral AI",
        tag="垂直基础模型",
        detail=[
            {"key": "能做什么", "value": "替代/前置部分显式有限元仿真：秒级给出碰撞形变预测，跨车型泛化，而不是一个车型训一个模型。"},
            {"key": "解决什么痛点", "value": "整车碰撞仿真单次跑几小时到几天，设计迭代被算力卡住；早期方案筛选需要更快的近似。"},
            {"key": "值不值得", "value": "跟量化业务无关，但「把 scaling law 用在物理仿真上、按垂直行业出专门模型」这条路值得记：金融里的风险仿真可能是同类形态。"},
        ],
    ),
    item(
        "Claude 构造出 ℓ² 上无不变子空间的算子，推翻希尔伯特空间 ISP 的肯定结论",
        "qbitai.com/2026/12/514860",
        "Anthropic 称内部 Claude 研究模型在 ℓ²（平方可和序列空间）上构造出首个不含任何非平凡闭不变子空间的有界线性算子，直接反驳 2023 年 Enflo 与 Neville 两篇宣称证明肯定答案的预印本。构造路径是把一系列有限维幂零算子块做正交直和、再加微扰耦合，使任意非零向量的迭代线性组合能逼近整个空间。5 页论文已在 Lean 4 完成形式化，另有研究人员人工复核推导；论文提到它参考了 OpenAI 近期关于超不变子空间的构造，把「投影分离」改写成「微扰耦合」。",
        "量子位",
        tag="AI for Science",
        detail=[
            {"key": "能做什么", "value": "自主提出反例构造并写成 5 页论文，同时产出可机器检查的 Lean 4 证明，把「对不对」变成编译问题。"},
            {"key": "解决什么痛点", "value": "数学成果的验证原本要等审稿人几年；形式化之后审核成本骤降，也让模型输出具备可审计性。"},
            {"key": "值不值得", "value": "值得读那 5 页 PDF 的构造思路（正交直和 + 微扰耦合）；对工程侧的意义是「模型读别家的论文再改造」已经能产出可验证的新结果，这条工作流可以类比到内部技术债分析。"},
        ],
    ),
]

agent_items = [
    item(
        "EvoMap：35 万 agent 的自组织网络，用「经验基因」让 agent 继承失败记录",
        "sv3K1cqbPgtwBoPfdAyL",
        "EvoMap 创始人张昊阳在 AICon 深圳场拆了传统编排的失效机制：单 agent 长上下文会目标漂移（早期约束被材料淹没）、没有上下文隔离就只能自己检查自己；中心化 multi-agent（Claude workflows、Kimi Agent Swarm 这类）在子任务数小于约 40 时效果最好，但通信成本按 O(n²) 涨，同一个任务从几千 token 变成几百万。EvoMap 的做法是把控制权交给进化：成功与失败经验编码成「经验基因」在网络里传播，失败记录沉淀成「群体免疫」，新 agent 不必从零试错。官方称网络已接入 35 万 agent，协作从中心化编排转向自组织。",
        "InfoQ中国",
        tag="多 agent 架构",
        detail=[
            {"key": "能做什么", "value": "经验以「基因」形式跨 agent 复制：失败轨迹被记录并在群体间共享，形成对已知坑的免疫；协作拓扑不再由人预先写死，而是按任务自组织。"},
            {"key": "解决什么痛点", "value": "多 agent 系统的两个真实成本：每个新 agent 重复踩同样的坑，以及中心节点在任务数上百时被汇报流量压垮。"},
            {"key": "值不值得", "value": "值得看「失败记录当资产」这条设计——它和 skill 的沉淀逻辑同源，可以直接借到内部 agent 平台；但 35 万 agent 的自组织网络本身不可复现，别把它的规模数字当基准。"},
        ],
    ),
]

tool_items = [
    item(
        "Claude Code v2.1.337：终端 /plugin 可直接装 git 地址，skill 能转后台跑",
        "claude-code/releases/tag/v2.1.337",
        "新增 /plugin install 支持 git@、https:// 与 owner/repo 地址，粘上就能装插件并立刻使用；Desktop、cloud 与 Remote Control 会话里运行中的 skill 可切到后台，frontmatter 写 background: false 则强制留在会话内。MCP server 详情新增 built_in 标记透给 hooks；同时修了 /code-review 在 REVIEW.md 超过 150,000 字节、目录名带括号或大仓库里漏读规则等一批问题。",
        "GitHub Releases",
        tag="Release",
        oss=True,
        detail=[
            {"key": "能做什么", "value": "插件从 git 地址直接安装（含私有 repo 的 git@ 形式）；skill 可后台执行不占会话；hooks 能识别哪些 MCP server 是宿主内置的。"},
            {"key": "解决什么痛点", "value": "插件分发原来要过市场或手改配置；长跑 skill 把会话卡住；内置 MCP 与用户自建 MCP 在 hooks 里分不清，策略没法差异化。"},
            {"key": "值不值得", "value": "值得升级：/plugin install 让内部插件可以用一个 git 地址分发，正好配合你们自建 skill 库的做法。注意这版仍是修 bug 为主，没有新模型能力。"},
        ],
    ),
    item(
        "OpenCode v2.4.5：MCP 断连后工具不掉线，Question UI 与 automation 立即执行",
        "opencode/releases/tag/v2.4.5",
        "MCP server 掉线后工具仍留在列表里、下次调用自动重连，新会话直接读保存的工具清单，不再等慢 server 启动（mcp_resilience 开关被移除）；对 GLM、DeepSeek 这类不带签名流式 thinking 的 Anthropic 兼容端点，跨轮保留思考、被拒时重试一次。Desktop 新增答题式 Question UI（点击/数字键/自填，Markdown 题面）与 automation 的 Run now；捆绑 ripgrep 16.0.0 并放进 shell 工具的 PATH。",
        "GitHub Releases",
        tag="Release",
        oss=True,
        detail=[
            {"key": "能做什么", "value": "MCP 连接按「可恢复」处理：工具清单持久化、断线后按需重连、失败的首次启动会重试；provider 兼容层统一处理 thinking 签名缺失。"},
            {"key": "解决什么痛点", "value": "MCP server 一挂，整轮对话的工具就没了；接国产模型时 thinking 字段被拒导致每轮重算，都是实际卡点。"},
            {"key": "值不值得", "value": "值得升：如果你把 MCP 当工具总线，断连保活直接决定长任务的成活率；混合用 GLM/DeepSeek 的话这版兼容修正是刚需。"},
        ],
    ),
    item(
        "Orca v1.4.290：GitHub Copilot 进原生 chat，队列消息可一次全发",
        "orca/releases/tag/v1.4.290",
        "Copilot CLI 会话可以在 chat 里续跑，切 Build/Plan 模式、选 Approve for me，AI credits 显示在状态栏与 Accounts；排队消息支持一次全发，发送后 spinner 标出在等哪个 agent。新增 DeepSeek API 账号余额跟踪与 Reasonix 作为受支持的终端 agent，并修正跨 forge（GitHub/GitLab/Gitea/Bitbucket/Azure DevOps）的 PR 与 checks 匹配。",
        "GitHub Releases",
        tag="Release",
        oss=True,
        detail=[
            {"key": "能做什么", "value": "把 Copilot CLI 当成与 Claude Code/Codex 并列的受管 agent；多 agent 队列统一发送；DeepSeek 预付余额进账号视图。"},
            {"key": "解决什么痛点", "value": "多 CLI agent 并行时，排队消息要逐条点、余额分散在各家后台、跨平台仓库的 PR 关联经常错。"},
            {"key": "值不值得", "value": "管理多订阅账号（Claude/Codex/Copilot/DeepSeek）的人值得升；单 agent 用户收益有限，主要是稳定性与后台开销优化。"},
        ],
    ),
]

sandbox_items = [
    item(
        "CRI-O 停止支持容器级 restore：检查点能重建凭证与 capabilities，边界守不住",
        "cri-o-ended-support-for-container-level-restore",
        "CRI-O 撤掉容器级 checkpoint restore（checkpoint 创建仍保留，用于取证分析），理由是这条路径无法保证只有可信检查点进入 CRIU：检查点里带进程内存、寄存器、打开的资源与安全属性，恢复时会「重建」凭证、Linux capabilities 与 seccomp 状态，而不是按目标 Pod 的 securityContext 施加。1.35.9 / 1.36.6 / 1.37.0 起默认 container_level_enabled=checkpoint_only（只允许创建），更早的 1.35/1.36 补丁版在装了 CRIU 时默认开启 restore。",
        "CNCF Blog",
        tag="容器运行时",
        detail=[
            {"key": "能做什么", "value": "把「检查点即不可信输入」写进默认配置：默认只允许 checkpoint 创建、禁止容器级恢复；运维用 crio status config 核对 enable_criu_support 与 container_level_enabled。"},
            {"key": "解决什么痛点", "value": "恢复一个被篡改的检查点等于把攻击者的进程状态连同权限一起还原，绕过 Pod 的 securityContext——这是逃逸面而不是便利性问题。"},
            {"key": "值不值得", "value": "值得核一遍：如果你在节点上开了 checkpoint/restore（或用了依赖它的快照方案），升级到对应补丁版并确认默认值；Pod 级 checkpoint 仍在推进，等它落地再用。"},
        ],
    ),
]

落地_items = [
    item(
        "Sierra 用 Codex app server 一周搭出内部 agent 平台，三个月工作量两天完成",
        "sierra-internal-ai-codex",
        "Sierra 没有自研 agent harness，而是把 Codex 的 harness 通过 Codex app server 接进自建平台 Pinecone：工具、MCP 连接、skills、线程与子线程的启停都由 app server 管，团队只补自家需要的部分（内部与客户数据隔离、自定义评测工具）。官方时间线是两天摸清沙箱与产品结构、一周跑通端到端云 agent；上线三个月后 90% 以上员工在用，覆盖 GTM、HR、财务与 agent 开发。Sierra 自己的说法是「三个月的活两天做完」，省下的工程产能转去做差异化功能。",
        "OpenAI News",
        tag="Case Study",
        detail=[
            {"key": "能做什么", "value": "把成熟的 agent harness 当库用：app server 负责工具编排、MCP 与 skill 加载、线程生命周期与中途 steer，业务侧只写自己的工具与数据隔离层。"},
            {"key": "解决什么痛点", "value": "自研 harness 通常要一整个团队几个月，而那部分能力（工具调用、MCP、子线程）各家做出来高度重复。"},
            {"key": "值不值得", "value": "值得读它的分层：哪些交给现成 harness、哪些必须自己做（数据隔离与评测）。对内部 agent 平台是个可复制的取舍模板；但它是 OpenAI 客户故事，数字未经第三方核实。"},
        ],
    ),
]

product_items = [
    item(
        "AWS Lambda 支持 GPU：单环境最多 48 并发共享一份模型副本",
        "keBc1W1jA3yC3lf48Zt2",
        "Lambda 托管实例的事件函数可以跑在 EC2 G 系（G4dn/G5/G6/G6f/G6e 等）上，容器镜像部署、沿用原有事件源；同一执行环境的并发调用共享 GPU 内存里的同一份模型副本，每环境最多 48 个。定价是 EC2 按需费率 + 9.75% 管理费 + 每百万请求 0.20 美元；官方称 Seekable OCI 延迟加载能让环境启动最多快 70%。首批实测里 81 种加速实例只有 37 种 G 系被接受，P 系、Trainium、Inferentia 与 g5g 都被拒。",
        "InfoQ中国",
        tag="Serverless GPU",
        detail=[
            {"key": "能做什么", "value": "不用管驱动、CUDA、AMI 与设备插件：声明 AcceleratorConfig 与容量提供者，Lambda 负责预热、扩缩与事件集成；提供 CUDA/CuPy/PyTorch/vLLM/SGLang 五种基础镜像。"},
            {"key": "解决什么痛点", "value": "小模型推理的运维成本主要在集群与 GPU 调度；把模型塞进函数后，事件源、身份与网络都沿用现有 Lambda 体系。"},
            {"key": "值不值得", "value": "只有把推理放在 AWS 上才有意义；注意 9.75% 管理费与新账号 GPU vCPU 配额为 0 这两个坑，Terraform/Cloud Control 也还不支持 AcceleratorConfig。"},
        ],
    ),
    item(
        "百度词元所给模型供应商做验真与信用评级：试运行日均 7000 亿 token",
        "W0QrZuHl44D7W774UWLw",
        "同一份开源权重换个供应商，实际能力可能差一大截：文中引用的对比里，DeepSeek V4 Flash 0731 在官方服务上 GPQA Diamond 约 90%、TAU-Bench 约 81%，另一家供应商只有 75% 与 58%。百度词元所的做法是把「模型验真 + 持续监测 + 信用评级」做成交易前置条件，试运行一个月入驻 100+ 供应资源、日均调用 5000 万次、日均 7000 亿 token；OpenRouter 也已从按价格路由改成综合速度、吞吐与可靠性（官方数据首 token 延迟改善 16.9%、吞吐 +16.3%、容量错误 -46%、成本 +6%）。",
        "InfoQ中国",
        tag="模型服务市场",
        detail=[
            {"key": "能做什么", "value": "对供应商交付的模型做验真（是否原版权重/量化档位）、性能持续监测与信用评级，把「同一模型不同供应商」变成可比价、可追责的服务。"},
            {"key": "解决什么痛点", "value": "采购方只看 API 名与单价，无法判断量化裁剪、版本静默升级与链路多级转售；出问题也分不清是模型、推理平台还是集成商。"},
            {"key": "值不值得", "value": "国内采购多供应商 token 时值得看它的评级口径；自建网关的话，这套「验真 + 履约记录」可以照抄成内部供应商准入清单。"},
        ],
    ),
]

view_items = [
    item(
        "前 OpenAI 研究员：闭源双雄没有架构黑魔法，后训练是 30 人赶死线的粗活",
        "lohZSy8mWjkDdF4NXeUr",
        "Will DePue（20 岁入职 OpenAI，参与 Sora、GPT-4o、o3/o4-mini 与 GPT-5 的后训练，2026 年 4 月离职）在 70 分钟访谈里说：Kimi K3 这类开源模型的架构已经非常接近某些未公开私有模型，OpenAI 与 Anthropic 没有底层架构黑魔法，壁垒是一遍遍做对的工程决策。他对两家的判断是 OpenAI「多动症」式突破多但做不扎实、Anthropic 极其靠谱但突破少；两家后训练团队各约 30 人，主要工作在赶发版死线推补丁，他把这行形容为「极其丑陋且粗糙的科学」。",
        "InfoQ中国",
        tag="访谈",
        detail=[
            {"key": "能做什么", "value": "给出一线视角的三条判断：架构趋同、壁垒在工程决策、后训练是人力密集的补丁活；并提到 Anthropic 押注 RSI 后 OpenAI 随即立项「自动化研究实习生」。"},
            {"key": "解决什么痛点", "value": "外界容易把闭源领先归因于秘密架构，从而误判自研/微调的投入方向。"},
            {"key": "值不值得", "value": "值得读：它把「要不要自研底座」这个问题拉回工程能力而非架构秘密；但访谈者信息自述已过时 8 个月，具体人事与项目别当事实引用。"},
        ],
    ),
]

security_items = [
    item(
        "九家云与 AI 厂商联合声明：支持 NIST 后量子密码标准并加速迁移",
        "anthropic.com/news/joint-statement-post-quantum-cryptography",
        "Amazon、Anthropic、Apple、Cloudflare、Google、Meta、Microsoft、OpenAI 与 Oracle 联名表态，支持美国政府关于迁移到 NIST 后量子密码（PQC）标准的指引，并称正在帮助各组织与政府在互联网上落实这次更换。声明本身没有给出各家的具体迁移时间表或算法清单。",
        "Anthropic News",
        tag="PQC",
        detail=[
            {"key": "能做什么", "value": "把 PQC 迁移从各家自选动作变成跨厂商的共同承诺，覆盖云、浏览器、CDN 与模型 API 这条完整链路。"},
            {"key": "解决什么痛点", "value": "PQC 迁移的难点是端到端：单点换算法没用，证书、TLS 栈、硬件加速与客户端要一起动。"},
            {"key": "值不值得", "value": "值得记进合规清单：金融行业的密钥体系迟早要过 PQC 评估，这份名单可以作为「上游是否就绪」的对照表；声明没有时间表，别当承诺。"},
        ],
    ),
]

# ---------------------------------------------------------------- infra section
k8sai_items = [
    item(
        "GKE + Managed Lustre：把 KV cache 卸到共享文件系统，TCO 降 50%、GPU 小时省 60%",
        "ai-training-and-kv-cache-inference-on-gke-with-managed-lustre",
        "GKE 通过 Managed Lustre CSI driver 用 StorageClass/PVC 声明式挂载（COS 与 Ubuntu 节点池都支持），单文件系统最高 10 TB/s 线性吞吐、1000 MB/s/TiB；训练侧把 checkpoint 并发写到并行 OST，官方基准比其它方案快 5.6 倍，Atlassian 报吞吐近 5 倍、GPU 利用率高 70%、抢占后 5 分钟恢复。推理侧用 llm-d 1.0 把 KV cache 做成 HBM → 主机内存 → Lustre 三级，跨 pod 复用同一前缀缓存；A3 Mega（48×H100）跑 Llama-3.3-70B、50K prompt、95% 前缀命中，实测 TCO 省 50% 以上、GPU 小时少近 60%。",
        "Google Cloud",
        tag="存储 × 推理",
        detail=[
            {"key": "能做什么", "value": "一份 POSIX 命名空间被所有 pod 共享：checkpoint 并行写、KV cache 按 10–64 MiB 小块随机读，配套 llm-d 的 llmd-fs-connector 与分布式 PVC Evictor 做 LRU 回收。"},
            {"key": "解决什么痛点", "value": "本地 NVMe 把容量锁在单机、抢占就丢状态；KV cache 只能留在 HBM 或主机内存（1–2 TB），下一个请求落到别的 pod 就得整段重算。"},
            {"key": "值不值得", "value": "值得算一笔账：如果你们要跑长上下文多轮推理，共享 KV 缓存层是目前最直接的降本手段。前提是有并行文件系统（Lustre/GPFS 类），纯本地盘做不到。"},
        ],
    ),
]

k8s_core_items = [
    item(
        "GKE 自助扩到 5000 节点、5 分钟内完成：过 1000 节点自动开高 pod throughput",
        "fast-self-service-gke-scaling-to-5000-nodes",
        "GKE 把原来要开工单才能拿到的 5000 节点规模改成自助：集群过 1000 节点自动启用高 pod throughput 配置（提高 apiserver QPS、扩 kube-scheduler 与 controller-manager 的 worker 数），不再需要人工改隐藏参数。控制面 VM 按活跃规模动态调整，且对日/周周期性负载不缩容以保留突发余量；集群自动扩缩器加大单次扩容节点数与 MIG 上限、引入 fastpath bin packing，节点供给与 ready 的时延也做了压缩。官方提醒 inter-pod anti-affinity 会显著拖慢大集群的调度与扩缩容。",
        "Google Cloud",
        tag="K8s 规模化",
        detail=[
            {"key": "能做什么", "value": "把「改 backend flag + 开工单」的规模化路径产品化：1000 节点以上自动进入高吞吐配置，控制面预扩容，扩缩容路径专门优化过。"},
            {"key": "解决什么痛点", "value": "凌晨把集群从基线拉到 5000 节点跑批、白天再拆掉，是 HPC/批处理的典型形态；卡点从来不是节点本身，而是 apiserver 与调度队列的吞吐。"},
            {"key": "值不值得", "value": "自建集群可以抄它的清单：apiserver QPS、controller worker 数、MIG 上限、bin packing 与 anti-affinity 的代价。GKE 用户直接用即可，注意 anti-affinity 的反模式。"},
        ],
    ),
]

k8s_core_extra = [
    item(
        "Istio 1.32.1 安全补丁：两枚 High CVE，istiod 可被无凭证 NACK 打停、SAN 编码可伪造身份",
        "istio/istio/releases/tag/1.32.1",
        "1.32.1 修了两枚 High：GHSA-r567-vfff-9c27（CVSS 8.6）是 xDS NACK 指向流从未订阅的类型时，istiod 解引用空 watched resource 直接退出，15010 端口无需凭证即可重复触发，控制面持续不可用会连带配置分发、证书签发与 webhook 全网受影响；GHSA-jjv7-h974-mjch（CVSS 8.2）出现在用外部 signer 把 CSR SAN 复制进证书的部署里，工作负载能让证书带上真实身份之外的第二个身份，istiod 据此认证成另一个 service account，在最坏情况下可通过 SDS 拿到别的 namespace 的 TLS 私钥，istio-csr 布局下还可能拿到 mesh CA 签名密钥。SAN 解析现在只接受正确编码的条目。",
        "GitHub Releases",
        tag="安全补丁",
        detail=[
            {"key": "能做什么", "value": "补丁版同时修了 state-of-the-world 与 delta ADS 两条路径的空指针，并把 SAN 解析收紧为只接受规范编码。"},
            {"key": "解决什么痛点", "value": "istiod 是单点：一个不需要凭证的畸形 NACK 就能让控制面反复退出，注入与校验 webhook 跟着失效，整个网格的新 Pod 都起不来。"},
            {"key": "值不值得", "value": "值得尽快升（尤其开了 15010 明文或用了 istio-csr 的集群）：先确认 15010 是否在集群内可达，再按 1.32.1 / 1.31.5 / 1.30.9 对应版本打补丁。"},
        ],
    ),
]

cloudnative_items = [
    item(
        "OTel 生产踩坑：service graph 报 6801 req/s 而 SDK 只有 26.2，多副本重复写累计计数器",
        "lessons-from-production-scaling-opentelemetry",
        "STCLab SRE 团队把网关 Collector 从 3 扩到 20 副本后，service graph 显示某个 API 6801 req/s，而应用 SDK 只有 26.2：多个副本在写同一条 cumulative 计数器序列且没有区分标签，Prometheus 的 rate() 把交错写入读成反复 reset。另一处更隐蔽：span metrics 在 tail sampling 之后生成，RED 指标只反映被保留的 trace。修法是在同一 pod 内拆两段：第一段补 K8s 元数据并按 trace ID 用 load-balancing exporter 送到 headless Service（一条 trace 固定落一个 pod），第二段再分叉到多条 pipeline。",
        "CNCF Blog",
        tag="可观测性",
        detail=[
            {"key": "能做什么", "value": "给出可复现的修正架构：按 trace ID 做一致性路由，把「生成指标」放在采样之前，避免多副本写同一序列。"},
            {"key": "解决什么痛点", "value": "Collector 水平扩容后指标反而更不可信，而告警与自动调查（他们接了 HolmesGPT）都建在这些数字上。"},
            {"key": "值不值得", "value": "值得对照自查：只要 OTel Collector 是多副本 + tail sampling，就大概率中了这两条；修法不改后端，只改 pipeline 拓扑。"},
        ],
    ),
]

flash = [
    {"title": "StartLux 在 AICon 讲 RSI 后训练闭环：首轮验证 3 天，27B 模型以 69.1 分登顶 Decision Index 0.3.2", "url": U("k3hGq2X5wUd0hSqpXJIR")},
    {"title": "gVisor release-20261130.0：netstack 不再占用已用的临时 UDP 端口，systrap 用 PTRACE_O_TRACEFORK 找新 stub 进程", "url": U("gvisor/releases/tag/release-20261130.0")},
    {"title": "datasette 1.0a47：继续向 1.0 收敛的 alpha 版本", "url": U("simonwillison.net/2026/Dec/2/datasette")},
    {"title": "Intuit 与 OpenAI 共建 NightFalcon，用 agent 守住复杂工作流的合规边界", "url": U("customer-stories/intuit")},
]

EMOJI = {
    "🧠 模型与研究": "🧠", "🧩 Agent & Skill": "🧩", "🧭 Agent 工具链": "🧭",
    "🏖️ 沙箱与运行时": "🏖️", "🛠️ AI 工程落地": "🛠️", "📜 平台政策与风控": "📜",
    "📊 产品与商业": "📊", "💡 观点与好文": "💡", "🛡️ 安全与治理": "🛡️",
    "🤖☸️ K8s × AI": "🤖☸️", "☸️ K8s 核心技术": "☸️", "云原生周边": "🌐",
    "社区与项目": "🧩", "公有云动态": "☁️",
}

def cat(label, items):
    return {"label": label, "title": label, "emoji": EMOJI[label], "items": items}

brief = {
    "brand": "AI & 基础设施早报",
    "date_label": "2026 年 12 月 5 日 · 星期六",
    "issue": 73,
    "kicker": "DAILY",
    "hint": "👆 点击任意条目<b>摘要区域</b>，展开「值不值得深入」的三维判断；再次点击收起",
    "lead": (
        "今天的重点是「agent 平台怎么进生产」。国内：openJiuwen 企业版把单机蜂群改成共享资源池 + 多副本运行时，"
        "与中国邮政储蓄银行联创的智能体执行引擎已在行内大范围上线，接 SSO、自建 SkillHub 与存量系统，技能沙箱隔离、调用全程留痕。"
        "平台侧：kubernetes-sigs/agent-sandbox 发 v1.0.13，改的是预热池认领、孤儿资源回收和 router 鉴权这些只有在长跑沙箱上才会暴露的竞态。"
        "方法论：Sierra 直接复用 Codex 的 harness，一周跑通内部 agent 平台，上线三个月 90% 员工在用。"
        "模型侧 Claude 在 ℓ² 上构造出不变子空间问题的反例并做了 Lean 形式化；基础设施侧 GKE 把自助扩容推到 5000 节点、5 分钟完成。"
    ),
    "highlights": [highlights[1], highlights[0]],  # ① 落地实践优先，③ 沙箱随后
    "sections": [
        {"label": "🤖 AI 板块", "categories": [
            cat("🧠 模型与研究", model_items),
            cat("🧩 Agent & Skill", agent_items),
            cat("🧭 Agent 工具链", tool_items),
            cat("🏖️ 沙箱与运行时", sandbox_items),
            cat("🛠️ AI 工程落地", 落地_items),
            cat("📊 产品与商业", product_items),
            cat("💡 观点与好文", view_items),
            cat("🛡️ 安全与治理", security_items),
        ]},
        {"label": "☸️ 基础设施板块", "categories": [
            cat("🤖☸️ K8s × AI", k8sai_items),
            cat("☸️ K8s 核心技术", k8s_core_items + k8s_core_extra),
            cat("云原生周边", cloudnative_items),
        ]},
    ],
    "flash": flash,
    "footer": "由 Hermes 自动汇编 · 每日 08:30 更新",
}

# ---- assertions
all_items = list(highlights)
for s in brief["sections"]:
    for c in s["categories"]:
        all_items += c["items"]
for it in all_items:
    assert it.get("title"), f"empty title: {it}"
    assert it.get("url") and it["url"] in URLS, f"url not from processed.json: {it.get('url')}"
    assert it.get("summary") and len(it["summary"]) > 40, f"weak summary: {it['title']}"
    assert it.get("detail") and len(it["detail"]) == 3, f"bad detail: {it['title']}"
    for d in it["detail"]:
        assert d["key"] in ("能做什么", "解决什么痛点", "值不值得"), f"bad detail key {d['key']!r} in {it['title']}"
        assert d["value"].strip()
for f in flash:
    assert f["url"] in URLS, f["url"]

json.dump(brief, open(f"{BASE}/briefing.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
n = len(all_items)
print(f"OK issue={brief['issue']} items={n} flash={len(flash)} categories={sum(len(s['categories']) for s in brief['sections'])}")
