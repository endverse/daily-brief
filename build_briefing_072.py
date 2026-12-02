#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Build briefing.json for issue 072 (2026-12-02). URLs are looked up from processed.json."""
import json

proc = json.load(open('processed.json'))
URLS = [it['url'] for it in proc]

def U(key):
    hits = [u for u in URLS if key in u]
    assert hits, f"URL not found in processed.json: {key}"
    return hits[0]

def D(can, pain, worth):
    return [{"key": "能做什么", "value": can},
            {"key": "解决什么痛点", "value": pain},
            {"key": "值不值得", "value": worth}]

hl = [
    {
        "title": "亚马逊开源 1.1T 参数 MoE 模型 Ergo：55B 激活、1M 上下文，Bedrock 上 400 token/s、$1/$3",
        "url": U("aboutamazon.com/amazon-ergo"),
        "summary": "Amazon Frontier Model Research 发布 Ergo，总参 1.1 万亿、每 token 激活 55B，256 个路由专家每 token 取 8 个加 1 个共享专家，1M token 上下文、128K 最长输出，以 Amazon Ergo Open-Weights License 开放权重，MXFP4 版本下载 626GB。官方基准 DeepSWE 74.2、FrontierSWE v2 31.5、Terminal-Bench 4.0 46.2、内部 FMR-Bench AI SWE 65.4，在自建 holdback 评测（零售到芯片设计的真实 Amazon 业务问题）上排所有开源权重模型第一，且评测数据未进训练。Bedrock 上 400+ 输出 token/s，价格 $1/百万输入、$0.03/百万缓存输入、$3/百万输出；Turbo 模式可到 2200 token/s，目前限量预览、定价未公布。SGLang 与 vLLM 第一天即支持，跑在 AWS Nitro 上并提供零数据留存。",
        "note": "要点：1.1T/55B 稀疏 MoE、1M 上下文、开放权重但自定义许可（非 Apache/MIT）；同价位对标闭源模型的成本是主要卖点；Terminal-Bench 46.2 明显低于 Kimi K3.1 Pro 的 63.3，长程 agent 任务的稳定性仍需自测。",
        "source": "Amazon",
        "tag": "开源模型",
        "oss": True,
        "detail": D(
            "1.1T 总参 / 55B 激活的 MoE，1M 上下文、128K 输出，权重以 MXFP4/MXFP8/BF16 三档放出，Bedrock 上按 $1/$3 计价并给 400+ tok/s。",
            "高质量开源权重模型的推理成本仍是落地瓶颈：同能力档位要么太大跑不动，要么便宜但 agent 长任务掉链子。Ergo 想用稀疏激活把「前沿能力」压到单机可部署的显存与单价。",
            "对自建推理栈的团队是最值得实测的一条：SGLang/vLLM 首日支持、626GB 权重可在 8 卡机上跑，能直接替换闭源 API 做成本对比；但自定义许可要法务过一遍，且 Terminal-Bench 落后 Kimi K3.1 Pro 一截，长程 agent 场景别直接照搬榜单。"
        ),
    },
    {
        "title": "Uber 合同修订智能体：审查时间降 20%、决策准确率 91%，关键是把「律师历史决策」而非规则库喂给 RAG",
        "url": U("infoq.cn/article/jPEVgYp84FdlYz3kpuTX"),
        "summary": "Uber 法务的合同修订 agent 集成在 Word 里，识别外部合作方的修改、判断意图、与法律政策比对，给出接受/拒绝/改写建议并附理由，平均合同审查时间缩短 20% 以上，AI 建议准确率 91%，最终仍由律师批准。第一代 2024 年初开发、2025 年试点，最初只从法律操作手册做 RAG，在语义检索准确率、谈判语气、以及示例未覆盖的场景上表现差；改法是加一层反馈闭环，记录律师的决策、推理过程与最终改后文本，让检索对象从「条款文本」变成「同类条款过去怎么处理」。运行时先用相似度+元数据把数千条历史交互压到约 20 个候选，再用第二个模型做相关性过滤，按可配置的 365 天半衰期做指数衰减加权，兼顾旧例与近期决策。",
        "note": "要点：架构是 React/TypeScript 的 Word 插件 + LangGraph 编排的 Python 后端，并行节点分别做意图识别、风险评估、政策查询；OpenSearch 存向量化的规则与历史反馈，Redis 存会话状态；确定性规则引擎在命中时覆盖模型建议，最后由校验步骤按检索到的规则检查回复。Uber 还在试 Claude Code、OpenCode 这类 agent 框架与 Skill 来编排多条 workflow。",
        "source": "InfoQ",
        "tag": "落地案例",
        "oss": False,
        "detail": D(
            "把「律师历史决策 + 推理 + 改后文本」作为检索语料，两阶段检索（向量召回 20 条 + 模型二次过滤）+ 365 天半衰期加权，再用确定性规则引擎兜底覆盖模型输出。",
            "企业知识库 RAG 的典型失败：文档写的是「应该怎样」，而真实业务要的是「上次这种情况我们怎么处理的」；纯规则引擎又覆盖不了新谈判场景。",
            "这是本期最值得抄的一份落地模板——检索「决策轨迹」而非「制度文本」，加规则引擎硬约束，人保留终审。金融合规、法务、风控这类高约束文本场景可直接类比；难点在历史决策数据的沉淀质量，冷启动阶段收益有限。"
        ),
    },
]

sections = []

# ---------- AI 板块 ----------
ai_cats = []

ai_cats.append({
    "label": "🧠 模型与研究", "title": "🧠 模型与研究", "emoji": "🧠",
    "items": [
        {
            "title": "Claude 内部研究版连发 4 篇格密码论文：量子准多项式时间攻破结构化格，385 个定理全过 Lean 验证",
            "url": U("qbitai.com/2026/12/514115.html"),
            "summary": "一个未公开的内部研究版 Claude 在没有人类预设定理的情况下，在格密码方向做出四项理论结果，385 个定理全部通过 Lean 形式化验证，Anthropic 在 11 月 16 日先把草案交给外部密码学家评估，今天才开源。核心是一条能在准多项式时间攻破特定「结构化格」（整数格、模格，含 Ring-LWE、Module-LWE、Module-SIS、NTRU 上的最短向量问题）的量子算法。",
            "source": "量子位", "tag": "AI for Science", "oss": False,
            "detail": D(
                "模型自主提出并证明定理、再用 Lean 做机器验证，形成「猜想—证明—形式化检查」的闭环；跳过了人类先给定理这一步。",
                "AI 做数学的瓶颈一直是「生成的证明不可信」；把 Lean 验证接进流程，才有可审计的正确性。",
                "方向上值得关注：这是「模型产出可验证科研成果」的少数硬案例。但密码学家把这类结果叫「银河级算法」——渐近复杂度惊人、常数项大到现实尺寸跑不动，对现用 NIST 标准暂无实用威胁，别当成安全事件读。"
            ),
        },
        {
            "title": "Mistral Voxtral Transcribe 3：53 种语言、Small 版基于 Mistral Small 4，Mini 版 60 分钟音频 $0.003/分钟",
            "url": U("mistral.ai/news/voxtral-transcribe-3-tech-deep-dive"),
            "summary": "Voxtral Transcribe 3 与 Realtime 3 两支模型同时发布，转写与说话人分离（diarization）都做到 SOTA，语言覆盖扩到 53 种（含 22 种 EU 官方语言与多种低资源亚洲/印度语系）。Small 版基于 Mistral Small 4，Mini 版基于 Ministral 3B，后者可处理 60 分钟音频、价格 $0.003/分钟；两支都支持 keyphrase 与自由文本的 context biasing，用于注入领域词汇。Mistral 同时开源了多语言文本归一化器，并指出既有 diarization 指标只看时间对齐的缺陷，改用基于转写内容的指标。",
            "source": "Mistral", "tag": "语音", "oss": False,
            "detail": D(
                "端到端训练的「双向音频编码器 + MLP adapter + LM 解码器」，Realtime 版换因果编码器（SwiGLU/RMSNorm/GQA），并提供 end-of-turn 检测供 agent 用。",
                "会议转写、客服质检的真实痛点是长音频成本与专有名词错认；按分钟计价 + context biasing 直接压这两项。",
                "需要自建语音链路的可以拿 Mini 版做基线，$0.003/分钟的性价比在长音频批处理上有优势；但中文等低资源语种的实际 WER 仍要自己测，官方只说「覆盖 53 种」。"
            ),
        },
    ],
})

ai_cats.append({
    "label": "🧩 Agent & Skill", "title": "🧩 Agent & Skill", "emoji": "🧩",
    "items": [
        {
            "title": "微软亚研杨一帆：SkillOpt 只改 Skill 不够，要把 Harness 提炼成「内核」让 agent 自己改，最后用 agent 训练下一代模型",
            "url": U("infoq.cn/article/v7090quJBfSSgYkqXKNU"),
            "summary": "微软亚洲研究院高级研究员杨一帆复盘了自进化 agent 的研究路径：SkillOpt 让 agent 自己迭代外部脚手架，把通用 agent 快速适配到具体任务，单改 Skill 很快很轻；但实测发现光改 Skill 无法把完整复杂工作流稳定沉淀下来——很多产品逻辑写死在代码里，于是走向 HarnessOpt，提出 Harness Kernel，把庞大 Harness 代码仓库提炼成 SkillOpt 能改的形式，让 agent 逐步调整整个 Harness，优化对象从单个 Markdown 文件扩到代码仓库与多文件实现。再往上一层是用高度适配的外部 Harness 让前沿模型主导训练下一代模型：观察训练指标、结合执行轨迹诊断、提出训练方案并验证。他认为剩下的瓶颈是「科研品味」——从「更擅长完成任务」到「更擅长发现有价值的问题」。",
            "source": "InfoQ", "tag": "agent 自进化", "oss": False,
            "detail": D(
                "三级递进：SkillOpt 改 Skill → HarnessOpt 改 Harness 代码（Harness Kernel 做可改写的抽象层）→ agent 参与模型训练与评估闭环，经验要能进入记忆与工作流才算闭环。",
                "现在多数 agent「能改自己」但改完不进步：改动无法验证、经验不可迁移、方向没人判断。缺的是闭环里的评估与品味，不是生成能力。",
                "对自己维护 skill/脚手架的人最直接的一条：把「可改写的边界」设计出来，比堆 prompt 有效。但 Harness Kernel 这类抽象要工程投入，且目前仍是研究阶段，别指望开箱即用。"
            ),
        },
        {
            "title": "AWS 把 Agent 规模化拆成三件事：AgentCore 的 microVM 会话、Gateway 收敛集成、A2A 编排",
            "url": U("infoq.cn/article/KLWAP1ueDfRiiSuN23lX"),
            "summary": "AWS 用四周实战课把「Agent 从试点到生产」拆成工程问题：AgentCore Harness 把 agent loop 做成托管能力，声明模型/Prompt/工具/Skill/执行限制即可跑，已有 LangGraph、CrewAI、LlamaIndex、Strands 代码的团队可直接部署到 AgentCore Runtime，配置超出表达能力时可导出成 Strands Python 代码继续改（Gateway 工具、托管 Memory 等配置不自动迁移）。Runtime 以独立 microVM 隔离每个会话，会话最长跑 8 小时，托管会话存储可在同一 Session ID 下保留文件系统，计算回收后代码与依赖不用重建。集成侧用 AgentCore Gateway 把 10 个 agent × 5 套系统的 50 组点对点连接压成 10+5，Lambda、OpenAPI、既有 MCP Server、SaaS 连接器统一暴露为 MCP 工具。",
            "source": "InfoQ", "tag": "生产化", "oss": False,
            "detail": D(
                "三层拆分：构建（Harness 配置 → 导出代码）、运行（每会话独立 microVM、8 小时上限、会话文件系统持久化）、接入（Gateway 统一 MCP 化 + Memory/Knowledge Base 分权 + A2A 做 agent 间协作）。",
                "agent 数量一多，接入与运维成本指数上升；点对点集成、会话状态丢失、跨 agent 协作没有标准协议，是三处最常见的返工点。",
                "拿来当生产架构的对照清单最有用，尤其「50 组连接 → 10+5」这个量化。自建的话 microVM 隔离与 8 小时会话这两条可以直接映射到现有的沙箱方案；缺点是强绑 Bedrock 生态。"
            ),
        },
    ],
})

ai_cats.append({
    "label": "🧭 Agent 工具链", "title": "🧭 Agent 工具链", "emoji": "🧭",
    "items": [
        {
            "title": "Claude Code v2.1.334：/model 加搜索框、缓存写入按 5m/1h 分档计价、/code-review 支持目录级 REVIEW.md",
            "url": U("claude-code/releases/tag/v2.1.334"),
            "summary": "模型列表超过 25 个时 /model 出现搜索框，可按名称与模型 ID 匹配，按 ↓ 后用 s 与数字键选择；Windows Arm 增加 /desktop 与 claude --desktop。计费侧在 modelPricing 里新增 cacheWrite5m、cacheWrite1h 以及 Haiku 5.5 的 longPrompt，gateway 的 pricing.overrides 同步支持 cache_write_5m、cache_write_1h、long_prompt，旧键仍可用。/code-review 支持目录级 REVIEW.md，本地评审也会读取变更目录上层的 REVIEW.md。/config 新增 Auto-compact 窗口行，可直接看到并改 /autocompact 设定的阈值。",
            "source": "GitHub Releases", "tag": "release", "oss": True,
            "detail": D(
                "把缓存写入按时长拆成两档计价键，意味着网关侧可以按 5 分钟/1 小时缓存分别计成本；REVIEW.md 从仓库根下沉到目录级，多团队仓库能各自定评审规则。",
                "企业网关想算准 agent 成本，过去拿不到 cache write 分档；大 monorepo 的评审规则过去只能全仓一套。",
                "重度用 Claude Code + 自建网关的值得跟；只是小版本迭代，没有能力跃迁，普通用户升级即可。"
            ),
        },
        {
            "title": "AWS 给编码 agent 补交付链路：Amplify 重做、Kiro Crew 团队共享、AWS Emulator 本地模拟",
            "url": U("aws.amazon.com/blogs/aws/aws-builds-new-paths-from-idea-to-app-for-developers"),
            "summary": "re:Invent 上 AWS 把「从想法到上线」整条链路重做了一遍：新版 AWS Amplify 承担现代 Web 应用部署，Kiro Crew 让团队共享同一套 agent 上下文与配置，AWS Emulator 在本地模拟云服务，Lambda Web Functions 让 Web 框架直接跑成函数。账号侧支持用 GitHub/Google/Apple/Amazon 登录，注册时自动建好 organization，项目可一键配置并按 $20/月起设花费上限，IAM role manager 默认开启。",
            "source": "AWS", "tag": "开发链路", "oss": False,
            "detail": D(
                "把编码 agent 的输出接到托管部署（Amplify）、团队协作（Kiro Crew）、本地模拟（Emulator）三个环节，减少「agent 写完还要人肉上云」的断点。",
                "agent 能写代码之后，瓶颈前移到部署、环境一致性与团队共享配置；本地模拟缺失导致 agent 无法自验。",
                "用 AWS 且已上 Kiro 的团队可以直接评估；纯自建 CI/CD 的收益有限，Emulator 这类工具的保真度也要实测。"
            ),
        },
    ],
})

ai_cats.append({
    "label": "🏖️ 沙箱与运行时", "title": "🏖️ 沙箱与运行时", "emoji": "🏖️",
    "items": [
        {
            "title": "CNCF Sandbox 新项目 OpenShell：把 agent 关进沙箱、凭据留在外面，策略变更先做形式化验证",
            "url": U("cncf.io/blog/2026/12/01/building-secure-ai-agent-infrastructure-with-openshell"),
            "summary": "OpenShell 是 CNCF Sandbox 项目，核心主张是「安全控制属于 agent 运行的基础设施，不能靠 agent 自律」。设计上把 agent 工作负载与执行进程彻底分离：agent 跑在隔离沙箱里，被视为不可信，直连外网被阻断；它只能通过受控通道与可信的 OpenShell Supervisor 通信，由 Supervisor 施加内核级系统调用限制、按策略检查网络请求、代理凭据，并把放行的流量转发出去；Gateway 作为控制面管理沙箱生命周期。安全事件统一用 OCSF 结构化输出，覆盖网络放行/拒绝决策、进程生命周期、策略变更与安全发现。策略演进时，agent 可以提议扩大自己的权限，但内置形式化验证保证提议不会超出运维设定的上限，最终决定权仍在人。",
            "source": "CNCF", "tag": "agent 隔离", "oss": True,
            "detail": D(
                "双层结构：不可信沙箱 + 可信 Supervisor（seccomp 级 syscall 限制、网络策略、凭据代理）+ 控制面 Gateway；策略变更走形式化验证，OCSF 事件可直接喂 SIEM。",
                "常见做法是把 API key 放进 agent 环境变量、靠 prompt 约束行为，一旦 agent 被注入就等于凭据与网络全失守；权限扩张也没有可验证的边界。",
                "做多租户 agent 平台的最该看这个模型——「凭据不落在 agent 侧」+「策略变更可证明不越界」这两条正好对上金融场景的审计要求；但项目刚进 Sandbox，成熟度与生态扩展（Extensions）都还早。"
            ),
        },
    ],
})

ai_cats.append({
    "label": "🛠️ AI 工程落地", "title": "🛠️ AI 工程落地", "emoji": "🛠️",
    "items": [
        {
            "title": "中能拾贝刘勇：大模型能抽取概念却还原不了设备结构，工业 AI 落地要补的是「知识工程 + 停止给结论的边界」",
            "url": U("infoq.cn/article/gQQWDPeW6fLWds9YVzhx"),
            "summary": "中能拾贝团队最初想让大模型从技术文档里自动抽取设备、部件、测点及关系，构建知识模型，结果发现模型能提取概念和候选关系，却难以只凭文本还原真实设备结构，甚至会生成错误关联——因为现场事实分散在设备台账、KKS 编码、测点清册、图纸和业务系统里，同型号设备在不同电站的配置与运行方式也不一样。团队因此改路线：大模型只做抽取与建模辅助，再由工业模型、结构化数据与专业校验确认。职责切分是——异常先由状态监测与专业算法识别，CyberwIME 工业模型引擎关联设备/测点/工况/知识，agent 调专业能力分析并给处置建议，专业人员复核，业务编排衔接工单检修，最后用监测数据与执行反馈验证效果。",
            "source": "InfoQ", "tag": "工业落地", "oss": False,
            "detail": D(
                "明确分工：LLM 负责意图理解、知识关联、任务组织与解释；实时采集、设备控制、异常检测、特征计算、专业诊断仍留在 OT 系统、专业算法与规则引擎。",
                "工业现场的问题跨设备、跨系统、跨专业，现有专家系统只能执行预定义任务；直接上大模型又会编造设备关系，且建议不能直接变成操作。",
                "做重资产/工业侧 agent 的可以照这套边界抄：先建结构化底座，模型只做组织与解释，并明确「什么情况下停止给结论」。对纯软件场景参考价值一般。"
            ),
        },
    ],
})

ai_cats.append({
    "label": "📊 产品与商业", "title": "📊 产品与商业", "emoji": "📊",
    "items": [
        {
            "title": "OpenAI 与 AWS 在 re:Invent 扩大合作：把前沿模型接进企业安全与生产环境",
            "url": U("openai.com/index/openai-aws-reinvent-2026"),
            "summary": "两家在 re:Invent 宣布扩大合作，方向是帮企业强化网络防御并把 AI 推进生产环境，属渠道与基础设施层面的合作而非新模型发布。同期 Amazon 主推自家 Ergo 与 Bedrock 生态，OpenAI 的模型则以合作方身份进入 AWS 的企业通道。",
            "source": "OpenAI", "tag": "合作", "oss": False,
            "detail": D(
                "把 OpenAI 模型接入 AWS 的企业采购与安全体系，强调网络防御与生产落地两个场景。",
                "企业采购多模型时最烦的是分别走两套合同、两套安全评估；云厂商通道能省掉一部分。",
                "对选型影响有限，属于商业面消息；真正要看的是后续 Bedrock 上模型可用性与定价是否同步。"
            ),
        },
    ],
})

ai_cats.append({
    "label": "💡 观点与好文", "title": "💡 观点与好文", "emoji": "💡",
    "items": [
        {
            "title": "Simon Willison 再上 Lenny 播客：编码被解决之后，剩下的能力是「知道什么值得做」",
            "url": U("simonwillison.net/2026/Nov/29/lennys-podcast"),
            "summary": "这是 Simon Willison 今年第二次上 Lenny Rachitsky 的播客（11 月 16 日录制），主题是过去十二个月 coding agent 普及后软件工程发生了什么变化。被问到还需要不需要资深工程师时，他的回答是：判断「什么可能被做出来、什么值得做」这类能力仍然稀缺，而这恰恰是 agent 最不擅长的部分。",
            "source": "Simon Willison", "tag": "观点", "oss": False,
            "detail": D(
                "从「写代码」转向「判断做什么」的能力盘点，基于一年真实使用 coding agent 的经验，不是预测。",
                "团队上 agent 后最常见的困惑是：产出变快了，但方向判断与验收没跟上，返工反而更多。",
                "适合作为团队内部分享材料；观点类内容，没有具体方法或数据，别指望能直接落成流程。"
            ),
        },
    ],
})

sections.append({"label": "🤖 AI 板块", "categories": ai_cats})

# ---------- 基础设施板块 ----------
infra_cats = [
    {
        "label": "🤖☸️ K8s × AI", "title": "🤖☸️ K8s × AI", "emoji": "🤖",
        "items": [
            {
                "title": "微软 Ignite 2026：Foundry 开放权重模型与 agent 可直接部署进自有 AKS，Agent Sandbox 升级到虚拟机级隔离",
                "url": U("infoq.cn/article/pCC6pesrYxWGuG0xVO1N"),
                "summary": "Ignite 2026 的主线是「在生产环境跑 agent」。与 K8s 直接相关的几条：客户可把 Foundry 的开放权重模型和 agent 部署到自己的 AKS 集群；Agent Sandbox 扩展为对 agent 生成的代码提供虚拟机级隔离；Agent Grid 对 agent、模型、工具、服务之间的交互施加统一策略；Flex 节点让 AKS 集群能扩到 Azure 之外的服务器。基础设施侧，Cobalt 200 虚拟机 GA（台积电 3nm、132 个 Neoverse V3 核，14 个区域上线，对比 Cobalt 100 CPU 性能最多 +50%，Azure Boost 网络 +15%、远程存储 IOPS +20%），托管 GPU 节点池 GA（GB200/GB300 与混合 MIG 预览），AKS 上的 Kata CoCo 机密容器进入预览。",
                "source": "InfoQ", "tag": "云厂商", "oss": False,
                "detail": D(
                    "把模型托管、agent 运行时隔离（VM 级）、跨 agent 统一策略、集群算力扩展（Flex 节点）四件事同时下沉到 AKS 层面；托管 GPU 节点池把驱动/device plugin/监控的运维收走。",
                    "自建 GPU 集群最痛的是驱动与 device plugin 的版本矩阵，以及 agent 执行代码的隔离强度——容器级隔离对不可信代码不够。",
                    "自建 K8s 的可以直接对照：托管 GPU 节点池的思路（把驱动运维收归平台）与 Agent Sandbox 的 VM 级隔离都值得抄；但这些都是 Azure 专有实现，落地要看是否愿意绑 AKS。"
                ),
            },
            {
                "title": "Kueue v0.21.0 正式版：CRD 移除 v1beta1、DRA 优先设备列表与「按容量」配额双双升 Beta 默认开",
                "url": U("kueue/releases/tag/v0.21.0"),
                "summary": "这是一个必须读 upgrade notes 的版本：Kueue CRD 彻底移除 v1beta1，升级前要跑 hack/migrate-to-v1beta2.sh 并从 CRD 的 status.storedVersions 里删掉 v1beta1，否则 CRD 更新直接被拒。DRA 侧两项升 Beta 并默认开启：KueueDRAIntegrationPrioritizedList 会在每个备选都有设备时用 CEL 选择器校验 firstAvailable 请求，consumable capacity 配额允许 DeviceClass 的容量维度使用独立配额资源，并在请求取整导致多计费时上报。新增 FairSharingPreemptWithinClusterQueueFallback（Beta，默认开）：最终公平性检查拒绝抢占目标时，只用本 ClusterQueue 内允许抢占的 Workload 重试。Helm chart 新增 managerConfig.structuredOverrides，可不复制整份配置只覆盖字段。",
                "source": "GitHub Releases", "tag": "调度", "oss": True,
                "detail": D(
                    "DRA 从「按张数分 GPU」走到「按设备容量维度分」，优先设备列表让 firstAvailable 请求能表达偏好；多集群侧新增 DynamicQuotaOrchestrator 的容量提供者，可汇总各 worker ClusterQueue 的配额。",
                    "GPU 异构集群里按卡数配额会浪费显存：MIG/共享卡场景需要按容量核算；跨集群配额过去只能靠 MultiKueueManagerQuotaAutomation，已被弃用。",
                    "正在用 Kueue 管 GPU 队列的，这个版本值得排一次升级窗口（v1beta1 移除是硬门槛）；还在评估阶段的，可以直接从 v1beta2 API 起步，避免二次迁移。"
                ),
            },
        ],
    },
    {
        "label": "☸️ 云原生周边", "title": "☸️ 云原生周边", "emoji": "☸️",
        "items": [
            {
                "title": "GKE 网络诊断进预览：Network Services Monitoring 把应用信号与底层网络关联起来",
                "url": U("cloud.google.com/blog/products/networking/network-services-monitoring-gke-network-diagnostics"),
                "summary": "GKE 服务掉连接或超时时，排查常在应用负责人与网络管理员之间来回踢皮球。Network Services Monitoring（Next '26 已预告，现进入预览）面向 GKE ambient 组网，把应用侧信号与底层网络状态关联，用于 sidecarless 服务网格与 agent 负载的场景。",
                "source": "Google Cloud", "tag": "可观测性", "oss": False,
                "detail": D(
                    "在 GKE ambient 网络模型下提供应用—网络联合诊断视图，减少跨团队的定位切换。",
                    "sidecarless 之后网络路径不再有 sidecar 可抓，传统排查手段失效，故障归因变难。",
                    "用 GKE + ambient 的团队可以申请预览试用；自建集群没有对应能力，思路可借鉴（把网络策略决策与应用 trace 对齐）。"
                ),
            },
        ],
    },
]

sections.append({"label": "☸️ 基础设施板块", "categories": infra_cats})

flash = [
    {"title": "SGLang 打出 v1.0.0 标签：release 说明只有一句 Bump v1.0，完整 changelog 待补", "url": U("sglang/releases/tag/v1.0.0")},
    {"title": "E2B 2.67.1 补丁：修 2.67 发布后的 SDK 与 CLI 小问题", "url": U("e2b%402.67.1")},
    {"title": "gVisor 20261123.2：在 20261123 线上再补一次 cherry-pick", "url": U("release-20261123.2")},
    {"title": "Astral 的 Python 类型检查器 ty 发布 1.0：OpenAI 内部迁移后中位提速 24 倍、峰值内存降 73%", "url": U("simonwillison.net/2026/Dec/1/ty/")},
    {"title": "Google Antigravity 加科学文献定制：把论文转成数据集并核验引用", "url": U("deepmind.google/blog/scientific-data-curation-citation-verification-with-google-antigravity")},
    {"title": "Orca v1.4.286：工作区侧栏悬停不再抖动，群聊 bot 路由与 RRULE 小写兼容", "url": U("orca/releases/tag/v1.4.286")},
]

brief = {
    "brand": "AI & 基础设施早报",
    "date_label": "2026 年 12 月 2 日 · 星期三",
    "issue": 72,
    "kicker": "DAILY",
    "hint": "👆 点击任意条目<b>摘要区域</b>，展开「值不值得深入」的三维判断；再次点击收起",
    "lead": "今天两条主线都指向「agent 的运行底座」。一条是模型侧：亚马逊把 1.1 万亿参数、55B 激活的 Ergo 开放权重放出，1M 上下文、Bedrock 上 $1/$3，开源权重第一次在这个档位上给出可对比的单价。另一条是工程侧：Uber 把合同审查 agent 的准确率做到 91%、审查时间降 20%，靠的不是更大的模型，而是把「律师历史决策」当检索语料再加一层确定性规则兜底；CNCF Sandbox 的 OpenShell 则把「凭据不落在 agent 侧、策略变更先做形式化验证」写成了运行时模型。工具链与调度侧是常规节奏：Claude Code v2.1.334 细化缓存计价，Kueue v0.21.0 正式移除 v1beta1 并把 DRA 容量配额推上 Beta。",
    "highlights": hl,
    "sections": sections,
    "flash": flash,
    "footer": "由 Hermes 自动汇编 · 每日 08:30 更新",
}

# assertions
for h in brief["highlights"]:
    assert h["title"] and h["summary"] and h["url"]
for s in brief["sections"]:
    for c in s["categories"]:
        assert c["title"] and c["emoji"]
        for it in c["items"]:
            assert it.get("title"), it
            assert it.get("summary"), it
            assert it.get("url") in URLS, it["url"]
            assert len(it["detail"]) == 3
for f in brief["flash"]:
    assert f["url"] in URLS, f["url"]

json.dump(brief, open("briefing.json", "w"), ensure_ascii=False, indent=1)
n = len(brief["highlights"]) + sum(len(c["items"]) for s in brief["sections"] for c in s["categories"]) + len(brief["flash"])
print("items:", n, "flash:", len(brief["flash"]))
