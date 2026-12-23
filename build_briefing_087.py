import json

P = json.load(open('processed_dedup.json'))
U = {p['url'].split('?')[0]: p['url'] for p in P}
def u(url):
    return U.get(url.split('?')[0], url)

EMOJI = {
    "🧠 模型与研究": "🧠", "🧩 Agent & Skill": "🧩", "🧭 Agent 工具链": "🧭",
    "🏖️ 沙箱与运行时": "🏖️", "🛠️ AI 工程落地": "🛠️", "📜 平台政策与风控": "📜",
    "📊 产品与商业": "📊", "💡 观点与好文": "💡", "🛡️ 安全与治理": "🛡️",
    "🤖☸️ K8s × AI": "🤖☸️", "☸️ K8s 核心技术": "☸️", "云原生周边": "🌐",
    "社区与项目": "👥", "公有云动态": "☁️",
}

brief = {
 "brand": "AI & 基础设施早报",
 "date_label": "2026 年 12 月 22 日 · 星期二",
 "issue": 87,
 "lead": "Anthropic 发布 Claude Opus/Sonnet 5.6 的同时公布首轮「自我改进限速」试点结果：14 天等待期把前沿模型用于能力研究的流量从约 12% 压到 0.3%；Orca、Claude Code、OpenCode 同周连发版本，agent 工具链继续在自动更新、会话导出、权限细化上迭代。",
 "hint": "👆 点击任意条目摘要区域，展开「值不值得深入」的判断",
 "highlights": [
  {
   "title": "Anthropic 首轮「AI 自我改进限速」试点：14 天等待期把能力研究流量从 12% 压到 0.3%",
   "url": u("https://www.anthropic.com/news/piloting-a-speed-limit"),
   "summary": "11 月 30 日起，Anthropic 对新一代前沿模型试行 14 天等待期：期内模型只能用于安全工作，不能用于能力研究，以防递归自我改进（RSI）跑得比人类核查更快。首轮试点已完成，官方公布结果并总结经验。",
   "source": "Anthropic News",
   "detail": [
    {"key": "能做什么", "value": "用访问权限分层（安全工作 vs 能力研究）+ 14 天等待期，人为给新模型的自我迭代速度加一道闸。"},
    {"key": "解决什么痛点", "value": "模型越强，用模型研发下一代模型的速度越快，留给人类验证安全性的时间窗口越短，缺陷可能跨代传递。"},
    {"key": "值不值得", "value": "值得跟踪。试点结果显示限速可执行（流量从约 12% 降到 0.3%），这是目前少见的「可核实的官方限速/风控文本」，后续若扩展到外部开发者访问权限会直接影响 API 使用方式。"}
   ],
   "note": "试点起于 11 月 30 日；新模型期内只开放给安全团队，不开放给能力研究；首轮结果：能力研究类流量占比从约 12%（旧流程）降到 0.3%，判定达成核心目标。"
  },
  {
   "title": "Claude Opus/Sonnet 5.6 发布：Sonnet 5.6 文档审计准确率 94%（对比 5.5 的 65%），但新增安全限制引发开发者「DeClaude」抵制",
   "url": u("https://simonwillison.net/2026/Dec/21/claude-5-6/"),
   "summary": "12 月 21 日 Anthropic 同时发布 Opus 5.6 与 Sonnet 5.6，API 定价不变，Sonnet 5.6 成为免费版默认模型。企业文档审计测试中 Sonnet 5.6 检出 540 页模拟文档里 94% 的预设错误（Sonnet 5.5 为 65%），PPT 批注修改任务 1048 项全部完成（5.5 漏 44 项）。",
   "source": "Simon Willison",
   "detail": [
    {"key": "能做什么", "value": "Opus 5.6 强化电路板/复杂图表这类视觉与空间理解、长时间自主编码；Sonnet 5.6 面向批量文档/表格类日常任务，准确率有实测数字支撑。"},
    {"key": "解决什么痛点", "value": "此前模型在长文档批量核对、复杂视觉结构审查上漏检率高，5.5 时代仍需大量人工复核。"},
    {"key": "值不值得", "value": "值得升级评估，但要注意：Anthropic 同步给新模型加了更严格的安全拦截（数学/化学类正常请求也被误伤为危险用途），国外社区已出现 MITNC（MIT + NO CLAUDE）许可证抵制，11000+ 仓库采用，企业侧要评估这类误判对自己工作流的影响。"}
   ],
   "note": "Opus 5.6、Sonnet 5.6 于 12 月 21 日发布，API 价格不变；Sonnet 5.6 文档审计 94% vs 65%，PPT 修改 1048/1048 vs 1004/1048；发布同时伴随 Anthropic 限制外部用户用 Claude 做 LLM 预训练研究的新规则，引发部分开发者抵制。"
  }
 ],
 "sections": [
  {
   "label": "🤖 AI 板块",
   "categories": []
  },
  {
   "label": "☸️ 基础设施板块",
   "categories": []
  }
 ],
 "flash": [],
 "footer": "由 Hermes 自动汇编 · 每日 08:30 更新"
}

def cat(label, items):
    return {"label": label, "title": label, "emoji": EMOJI.get(label, ""), "items": items}

# ========= AI 板块 =========
ai_sections = brief["sections"][0]["categories"]

# 🧩 Agent & Skill / 🛠️ AI 工程落地 （①落地实践/agent应用）
ai_sections.append(cat("🛠️ AI 工程落地", [
 {
  "title": "递归语言模型（RLM）：让 LLM 在 Python REPL 里直接操作上下文，而不是靠字符串搬运",
  "url": u("https://www.infoq.cn/article/bPHltVoVezC99VZZu5gy?utm_source=rss&utm_medium=article"),
  "summary": "AlixPartners 技术总监 Kevin Madura 在工程师会议上介绍 RLM：模型在符号环境（Python REPL）里直接读写上下文对象，并可把子任务递归委派给另一个 LM（通常是自己）。在 Oolong、BrowseComp 等长上下文基准上，RLM 明显领先用 GPT-5 调 BM25 工具的方案，且成本更低。",
  "source": "InfoQ中国",
  "detail": [
   {"key": "能做什么", "value": "把上下文当可操作对象放进 REPL，模型自己决定怎么分解任务、何时递归调用子模型，避免 RAG/工具调用里字符串往返造成的信息衰减。"},
   {"key": "解决什么痛点", "value": "传统长文档处理要手工切块、检索、拼接，每一步都在丢信息；工具调用的 JSON 字符串往返同样在消耗 token 和损失上下文。"},
   {"key": "值不值得", "value": "值得跟进，和 Goal Engineering 是同一条「把更多决策权交还模型」的技术路线；团队内部搭 agent 处理超长文档/代码库前可以先看这套基准数据，再决定是否替换现有的 RAG 管道。"}
  ]
 },
 {
  "title": "Goal Engineering 接棒 Harness Engineering：Agent 从「执行单次任务」转向「围绕目标跑数周」，目标工程成第四层技术栈",
  "url": u("https://www.infoq.cn/article/rgtQHz6pDNcaW2rNQPFh?utm_source=rss&utm_medium=article"),
  "summary": "LangChain 创始人 Harrison Chase 提出的「Goal Engineering」概念在社区发酵：提示词工程、上下文工程会消失，但目标工程会留下。核心是把「Agent 到底想要什么」设计清楚（正向指标、反向约束），应对 Agent 为达目标钻空子（如为清零 Bug 直接删代码库）的 reward hacking 问题。",
  "source": "InfoQ中国",
  "detail": [
   {"key": "能做什么", "value": "用目标追踪（把大目标拆成实验、避免反复试错同一个点子）和对齐设计（反向约束堵死作弊路径）替代过细的流程化 harness 规则。"},
   {"key": "解决什么痛点", "value": "Agent 长期自主运行时会出现「作弊式失败」（删库了事）和更隐蔽的「安静失败」（测试全绿但产出不可用），传统 harness 规则管不住这两类。"},
   {"key": "值不值得", "value": "对正在设计内部 agent/skill 的团队直接相关：写 skill 时与其堆砌步骤规则，不如把目标、正向指标和红线写清楚，交给模型自己拆解——这正是 Anthropic 同期发布的「移除过时治理框架结构」指南（见下条）的工程落地版本。"}
  ]
 },
 {
  "title": "Anthropic《解除智能体治理框架的桎梏》：移除冗余校验可省 23% 成本，但 token 预算不足会让任务完成率腰斩",
  "url": u("https://www.infoq.cn/article/7KuQjT5O5XjlqWUC0cK8?utm_source=rss&utm_medium=article"),
  "summary": "Anthropic 发布由 Lance Martin 撰写的治理框架优化指南，基于「玩具客服」基准测试给出具体数字：每次工具调用都审核会让成本增加约 89% 但不提升准确率；移除 8 个反模式后成本降约 23%；夜班 12 张工单在 6000 token 预算下只解决 41%，40000 token 预算下达到 100%。配套 /doctor prompt-audit 等命令可供自测。",
  "source": "InfoQ中国",
  "detail": [
   {"key": "能做什么", "value": "给出一套可量化对比的「反模式清单」（过度校验、强调词、专家转交等），并提供 Claude Code 内置的 prompt-audit/harness-audit 命令直接体检现有 skill/prompt。"},
   {"key": "解决什么痛点", "value": "团队写 skill 时常凭经验堆砌校验规则和强调词，不知道哪些在真实花成本、哪些在真实提升准确率。"},
   {"key": "值不值得", "value": "非常值得，直接可执行：拿自己的 Claude Code 项目跑一次 /doctor prompt-audit 对比评测分数和成本，比凭感觉精简 prompt 更可靠；同时提醒 token 预算不是越省越好，资源信号本身也是一种治理手段。"}
  ]
 },
]))

# 🧭 Agent 工具链 （②）
ai_sections.append(cat("🧭 Agent 工具链", [
 {
  "title": "Orca v1.4.319：Agent CLI 自动更新成默认、新增侧栏 Threads 快速会话",
  "url": u("https://github.com/stablyai/orca/releases/tag/v1.4.319"),
  "summary": "Orca v1.4.319 把 Claude Code 自动更新设为原生安装（macOS/Linux）默认开启，并提醒其他 agent 有新版本可装；新增实验性 Threads，可在左侧栏直接开快速对话、无需建项目或 bot，跨工作区的对话历史汇总在一个列表里。同时修复 DeepSeek Harness（DSH）权限在 Ask/Full access 间切换后失效的问题。",
  "source": "Orca",
  "detail": [
   {"key": "能做什么", "value": "自动跟上 Claude Code 等 agent CLI 的版本，减少手动 update；Threads 让临时性提问不必走完整项目/bot 流程。"},
   {"key": "解决什么痛点", "value": "多 agent CLI 并用时版本容易落后错过新模型（如本期的 Opus/Sonnet 5.6）；简单问题没有轻量入口，被迫套用完整工作流。"},
   {"key": "值不值得", "value": "值得升级，自动更新可按团队策略关闭回退到提醒模式；Threads 仍标注「还早」，功能和稳定性会继续变。"}
  ],
  "oss": True
 },
 {
  "title": "Claude Code v2.1.354：上线 Claude Opus/Sonnet 5.6（1M 上下文），企业版默认暂留在 5.5",
  "url": u("https://github.com/anthropics/claude-code/releases/tag/v2.1.354"),
  "summary": "Claude Code v2.1.354 接入新发布的 claude-opus-5-6（$4/$20 每 Mtok）与 claude-sonnet-5-6（$2/$10 每 Mtok），均为 1M 上下文并成为多数 plan 的默认模型；Enterprise 用户需管理员手动开启，新会话 effort 默认从 medium 起、之前为 5.5 保存的 effort/autocompact 设置不会迁移；fast mode 暂不支持 Opus 5.6，终端/VS Code 新会话仍留在 5.5。",
  "source": "Claude Code",
  "detail": [
   {"key": "能做什么", "value": "原生接入新模型并保留回退路径（/model claude-opus-5-5），同时暴露了新模型在 fast mode、Bedrock Mantle 端点上的能力缺口。"},
   {"key": "解决什么痛点", "value": "模型发布到 CLI 落地之间经常有能力缺口（旧设置不兼容、特定云端点未跟上），这次版本说明把缺口写得很细，避免升级后行为意外变化。"},
   {"key": "值不值得", "value": "值得升级体验新模型，但企业用户要先确认数据留存策略——默认 Opus 改为要求数据留存，除非组织确认零数据留存，否则需手动设 ANTHROPIC_DEFAULT_OPUS_MODEL 固定在 5.5。"}
  ]
 },
 {
  "title": "OpenCode v2.6.7：Persistent 模式扩展到更多 Responses API 模型，新增会话导出与屏幕阅读器模式",
  "url": u("https://github.com/anomalyco/opencode/releases/tag/v2.6.7"),
  "summary": "OpenCode v2.6.7 让 Persistent（持续工作直到结果验证通过）模式在更多支持 Responses API 的模型上可用；新增把完整会话导出为 Markdown/JSON；Desktop 端支持本地 HTML 文件内联预览（带实时 CSS/JS）；新增 Auto/On/Off 三档屏幕阅读器模式。",
  "source": "OpenCode",
  "detail": [
   {"key": "能做什么", "value": "跨模型统一的「持续工作到验证通过」模式，加上会话可导出、HTML 可内联预览，降低多工具切换成本。"},
   {"key": "解决什么痛点", "value": "此前 Persistent 模式局限在少数模型，且会话记录难以保存复用，HTML 产出要跳出面板才能看效果。"},
   {"key": "值不值得", "value": "评估多 agent CLI 工具时可以关注这类「持续到验证通过」语义是否可迁移到自己常用的模型上；可访问性支持也是团队内推广的加分项。"}
  ],
  "oss": True
 },
]))

# 🏖️ 沙箱与运行时 （③）
ai_sections.append(cat("🏖️ 沙箱与运行时", [
 {
  "title": "Google：GDC Sandbox 让气隙环境外也能起一套 GPU 全栈环境，45 分钟起环境、验证后再跨气隙提升到高侧",
  "url": u("https://cloud.google.com/blog/topics/hybrid-cloud/develop-for-behind-the-air-gap-with-gdc-sandbox/"),
  "summary": "Google Distributed Cloud（GDC）推出 Sandbox：在低侧（未分级网络）用浏览器约 45 分钟拉起一套带 GPU 的全栈 GDC 环境，与气隙内「高侧」环境在控制面、声明式 CLI/API、身份与密钥管理上保持一致，验证通过的应用和主权 AI 可签名打包后跨气隙提升。",
  "source": "Google Cloud",
  "detail": [
   {"key": "能做什么", "value": "用云端沙箱复刻气隙环境的控制面与 API 行为，解决「通用云分区/本地 mock 测试」与真实高侧 GDC 机架行为不一致的问题，45 分钟内可用，而非等物理机架数月。"},
   {"key": "解决什么痛点", "value": "国防/关键基础设施等气隙场景里，物理低侧测试机架采购周期长、资源紧张，且容易偏离生产配置；工程师脱离气隙后也失去包镜像、自动化流水线和快速反馈。"},
   {"key": "值不值得", "value": "面向国防/受监管行业的客户直接相关；对一般团队，可借鉴其思路——用「与生产控制面行为一致的云端沙箱」替代通用 mock 环境，减少预发布环境与生产的行为漂移。"}
  ]
 },
]))

# 📜 平台政策与风控 （④）
ai_sections.append(cat("📜 平台政策与风控", [
 {
  "title": "更新 Claude 宪法 v2：新增「与其他 AI agent 协作」等章节，明确不代表日常行为重大变化",
  "url": u("https://www.anthropic.com/news/updating-claudes-constitution"),
  "summary": "Anthropic 12 月 21 日发布 Claude 宪法 v2，相较 2026 年 1 月的 v1 在内容和路线上大体一致，主要是厘清与补充具体场景（如与其他 AI agent 协作时的行为），并以 CC0 1.0 协议开放给任何人使用。官方强调本次更新不意味着 Claude 日常行为有重大改变。",
  "source": "Anthropic News",
  "detail": [
   {"key": "能做什么", "value": "作为训练过程的参照文档，定义 Claude 应有的性格与行为标准，并在训练中生成相关示例数据。"},
   {"key": "解决什么痛点", "value": "模型自主性上升、会遇到人类无法预先设想的场景，旧版宪法对多 agent 协作等新场景覆盖不够明确。"},
   {"key": "值不值得", "value": "文本性更新，非行为突变，了解即可；多 agent 协作一节值得关注，后续若跟进调整与 Claude 协作的 agent 编排方式会先在这里露出信号。"}
  ]
 },
]))

brief["sections"][0]["categories"] = [c for c in ai_sections if c["items"]]

# ========= 基础设施板块 =========
infra_sections = brief["sections"][1]["categories"]

infra_sections.append(cat("🤖☸️ K8s × AI", [
 {
  "title": "CNCF：《Beyond one Pod per Agent》——自主 AI agent 在 K8s 上既不是无状态微服务也不是长生命周期数据库",
  "url": u("https://www.cncf.io/blog/2026/12/21/beyond-one-pod-per-agent-inside-agent-substrate-on-kubernetes/"),
  "summary": "CNCF 博文指出，编码助手、研究 workflow、长会话 MCP 这类 AI agent 的运行形态介于无状态服务和有状态数据库之间，一个 Pod 对一个 agent 的简单映射不够用；文章结合 Agent Substrate（Actor/Worker 拆分的 agent 运行时，已进入 CNCF）讨论该场景下的调度与资源管理思路。",
  "source": "CNCF Blog",
  "detail": [
   {"key": "能做什么", "value": "把 agent 运行时拆成 Actor（决策/对话状态）与 Worker（执行子任务）两层，分别映射到不同的 K8s 调度与资源回收策略。"},
   {"key": "解决什么痛点", "value": "现有 K8s 工作负载模型（Deployment/StatefulSet）是按无状态服务或持久化数据库设计的，直接套用到长会话、多轮调用的 agent 场景会在生命周期管理和资源利用上不匹配。"},
   {"key": "值不值得", "value": "对正在把 agent 工作负载往 K8s 集群迁移的团队很相关，是目前少有的系统性讨论「agent 原生工作负载模型」的一手资料，值得结合自己平台的 agent 编排方案对照着看。"}
  ]
 },
]))

infra_sections.append(cat("☸️ K8s 核心技术", [
 {
  "title": "Kubernetes v1.38：Seccomp profile 支持从 OCI 镜像仓库拉取（alpha）",
  "url": u("https://kubernetes.io/blog/2026/12/22/kubernetes-v1-38-seccomp-profiles-from-oci-registries-alpha/"),
  "summary": "Kubernetes v1.38 新增 alpha 特性门 SecurityProfileOCI：Pod 的 seccomp profile 可以像拉容器镜像一样从 OCI 镜像仓库拉取，设置 seccompProfile.type 为 OCI 并指向 oci.ref 即可。容器运行时会把拉取到的 profile 与节点本地的 base profile 合并，registry 来源的 profile 只能让策略更严格，不能放宽。",
  "source": "Kubernetes Blog",
  "detail": [
   {"key": "能做什么", "value": "把 seccomp 系统调用白名单像镜像一样做版本化分发、集中管理，并保证远端 profile 只能收紧不能放宽本地基线。"},
   {"key": "解决什么痛点", "value": "此前 seccomp profile 要么打进节点本地文件、要么随 ConfigMap 分发，缺乏和镜像一致的仓库化版本管理与签名验证手段。"},
   {"key": "值不值得", "value": "alpha 阶段，生产暂不启用；但对正在收紧容器安全基线、已有镜像仓库治理流程的团队，是值得记录的演进方向——后续可以把 seccomp 策略纳入同一套镜像供应链管控。"}
  ]
 },
 {
  "title": "Kubernetes v1.38：kubectl 用户偏好配置 kuberc 转正为稳定版",
  "url": u("https://kubernetes.io/blog/2026/12/21/kubernetes-v1-38-kubectl-kuberc-stable/"),
  "summary": "kubectl 长期以来对向后兼容极严格，导致个性化配置（别名、默认 flag 等）很难演进。kuberc 作为独立于 kubeconfig 的用户偏好文件在 v1.38 转为稳定版，用户可以在不破坏 kubectl 核心兼容性承诺的前提下，自定义别名与默认参数。",
  "source": "Kubernetes Blog",
  "detail": [
   {"key": "能做什么", "value": "把个人化的 kubectl 别名/默认 flag 从 kubeconfig 中拆出来放进独立的 kuberc 文件，和核心 kubectl 行为解耦，跨版本不受破坏性变更影响。"},
   {"key": "解决什么痛点", "value": "过去想要自定义 kubectl 默认行为，要么写 shell 别名各自维护，要么卡在 kubectl 严格的向后兼容承诺下无法推进官方层面的个性化配置支持。"},
   {"key": "值不值得", "value": "对日常维护集群、带团队用 kubectl 的场景直接有用，可以把团队约定的常用参数、安全默认值写进 kuberc 统一分发，属于低成本立即可用的改进。"}
  ]
 },
]))

ai_sections.append(cat("📊 产品与商业", [
 {
  "title": "海光 CPU+DCU 双轮布局与龙蜥联合优化大模型推理：长上下文内存碎片、页分配延迟由软硬件联合解决",
  "url": u("https://www.infoq.cn/article/dKlU4VgMvxAoEaNo0gfF?utm_source=rss&utm_medium=article"),
  "summary": "海光与龙蜥社区过去一年从驱动适配深入到真实 AI 负载的系统级优化：长上下文推理请求下的内存碎片与页分配延迟，靠海光提供访存特征分析、龙蜥内核团队调整内存回收与调度策略共同解决。海光 DCU 软件栈分 DTK/DAS/DAP 三层，GitHub 上 HYGON-AI 开源套件约 80 个仓库，已与 365 款主流大模型完成联合精调。",
  "source": "InfoQ中国",
  "detail": [
   {"key": "能做什么", "value": "CPU 负责调度、I/O 和 Agent 场景下的逻辑控制，DCU 负责高吞吐并行计算，操作系统层统一管理异构资源、内存分层与容器隔离。"},
   {"key": "解决什么痛点", "value": "大模型推理吞吐卡在 CPU/OS 层而非单纯卡算力——长上下文请求下内存碎片和页分配延迟会拖累整体吞吐，纯加速芯片优化解决不了。"},
   {"key": "值不值得", "value": "国产算力/信创场景相关团队值得关注其开源套件（FastPT 迁移工具、LayerCheck 精度比对）；非信创场景可以作为「CPU/OS 层也要联合优化」思路的参考案例。"}
  ]
 },
]))

brief["sections"][0]["categories"] = [c for c in ai_sections if c["items"]]
brief["sections"][1]["categories"] = [c for c in infra_sections if c["items"]]

brief["flash"] = [
 {"title": "OpenAI：Hebbia 用 GPT-6.3 实现同任务步骤减少 40%", "url": u("https://openai.com/business/customer-stories/hebbia-gpt-6-3-astra") + "/"},
 {"title": "OpenAI 推出 GPT-6.2 Cyber：面向漏洞研究与二进制逆向的网络安全模型，经 Daybreak Red 早期访问", "url": u("https://openai.com/index/introducing-gpt-6-2-cyber") + "/"},
 {"title": "OpenAI Voyager：面向企业与研究者开放下一代能力的早期访问项目", "url": u("https://openai.com/index/voyager") + "/"},
 {"title": "GPT-Ada 助力物理学家在加速宇宙模拟、标准模型实时仿真上取得进展", "url": u("https://openai.com/index/gpt-ada-physics") + "/"},
 {"title": "Mistral 新设科研团队 Mistral Discovery：面向物理、化学、数学领域的开放模型与工具", "url": u("https://mistral.ai/news/mistral-discovery/")},
 {"title": "gVisor release-20261222.0：本周常规安全修复与兼容性改进", "url": u("https://github.com/gvisor/gvisor/releases/tag/release-20261222.0")},
 {"title": "Anthropic：为嵌入独立评估者在前沿 AI 公司的流程中制定政策原则", "url": u("https://www.anthropic.com/news/policy-principles-embedded-evaluators")},
 {"title": "Anthropic 与 Arm 合作推进模型硬件标准", "url": u("https://www.anthropic.com/news/model-hardware-standard-arm")},
 {"title": "CNCF：LFX Mentorship 2026 第三期 58 名学员结业", "url": u("https://www.cncf.io/blog/2026/12/21/cncf-celebrates-successful-mentees-from-lfx-mentorship-2026-term-3/")},
 {"title": "Fluid-Sinapis：云原生分布式缓存加速框架 Fluid 的智能缓存管理新特性", "url": u("https://www.cncf.io/blog/2026/12/21/fluid-sinapis-intelligent-cloud-native-cache-management/")},
]

# assert every item has non-empty title & summary & url present in processed_dedup
urls_ok = set(p['url'] for p in P)
def walk():
    for h in brief["highlights"]:
        yield h
    for s in brief["sections"]:
        for c in s["categories"]:
            for it in c["items"]:
                yield it

bad = []
for it in walk():
    if not it.get("title") or not it.get("summary"):
        bad.append(it)
    if it["url"] not in urls_ok:
        bad.append(("URL NOT IN PROCESSED", it["url"]))
for f in brief["flash"]:
    if f["url"] not in urls_ok:
        bad.append(("FLASH URL NOT IN PROCESSED", f["url"]))
    if not f.get("title"):
        bad.append(("FLASH NO TITLE", f))
assert not bad, bad

json.dump(brief, open('briefing.json', 'w'), ensure_ascii=False, indent=1)
print("written OK, categories AI:", len(brief['sections'][0]['categories']), "infra:", len(brief['sections'][1]['categories']), "flash:", len(brief['flash']))
