# -*- coding: utf-8 -*-
import json, os
os.chdir(os.path.dirname(os.path.abspath(__file__)))

PROC = json.load(open('processed.json', encoding='utf-8'))
BY_URL = {p['url']: p for p in PROC}

def U(prefix):
    hits = [u for u in BY_URL if u == prefix] or [u for u in BY_URL if u.startswith(prefix)]
    if len(hits) != 1:
        raise SystemExit(f'URL lookup failed for {prefix}: {hits[:5]}')
    return hits[0]

def it(title, prefix, tag, source, summary, detail, oss=False):
    d = [{"key": k, "value": v} for k, v in detail]
    return dict(title=title, url=U(prefix), tag=tag, source=source, oss=oss,
                summary=summary, detail=d)

H1 = it("Google 把 Agent Substrate 推到 GKE：单集群 28 秒内拉起 100 万个沙箱、零失败，比已公开基线快 1.9 倍",
 "https://cloud.google.com/blog/topics/ai-infrastructure/scaling-agent-substrate-on-gke-1m",
 "沙箱", "Google Cloud",
 "Google 扩展 Agent Substrate 用于大规模 agentic RL 与评测，并发布基于它的 RL rollout 栈 env-rl。突发基准中，单个标准 GKE 集群在 28 秒内启动 100 万个并发沙箱且零失败，对比的最近公开基线为 54 秒。官方的出发点是：RL 训练每步要跑成千上万条 rollout，每条都需要独立沙箱写代码、调工具、跑单测来产生奖励信号，沙箱慢会让 GPU/TPU 空转或让 rollout 过期。做法是在 Pod 层之上增加「有状态 agent actor」抽象——一对一 Pod 会让每次创建、暂停、销毁都压在 Kubernetes 控制面上——由 Substrate 在每台宿主节点上复用数十个 gVisor 或 microVM 沙箱，把空闲会话快照出内存，镜像按需流式拉取，并有专属的高吞吐控制面；628 台 VM 的单集群持续支撑百万级沙箱。文章还强调底座是 CNCF Sandbox 的开源 agent 运行时。",
 [("能做什么", "在标准 GKE 集群上跑百万级、多小时持续换血的隔离沙箱，用于 agentic RL rollout 与大规模评测；沙箱以 gVisor 或 microVM 隔离，空闲会话可快照出内存，多 GB 镜像按需流式拉取。"),
  ("解决什么痛点", "一沙箱一 Pod 会让创建/暂停/销毁全走 Kubernetes 控制面，在高换血的 RL 场景里成为瓶颈，导致昂贵的加速器空转或 rollout 因陈旧被丢弃。"),
  ("值不值得", "做 agent RL 训练或需要大规模并发隔离执行的平台团队值得细读「actor 抽象 + 单机多沙箱复用」的架构取舍；28 秒、1.9 倍是厂商自测的突发基准，对比对象是谁、负载是否同构需要自行核实，普通应用开发者暂时用不上。")],
 oss=True)

H2 = it("Anthropic 扩大 AI 研究类安全限制：下一代 Opus 起拦截 LLM 预训练研究，并承认 6 月上线的静默削弱防护是错误",
 "https://www.anthropic.com/news/expanding-safeguards-ai-research",
 "政策", "Anthropic News",
 "Anthropic 联创兼 RSO Sam McCandlish 在 12 月 18 日的文章中宣布：从下一代 Opus 模型起，将拦截针对 LLM 预训练的研究；自 Claude Fable 5.2 发布以来，Anthropic 还对公开发布的模型做了有针对性的训练调整，以放慢每代模型在 LLM 研发上的进步，目标是让这些模型在该领域不显著超过 Claude Opus 5.5。官方强调并非拦截所有 AI 研究，金融、推荐、反欺诈等非 LLM 的机器学习工作不是目标，但拦截并不完美，可能误伤 LLM 训练相关工作；拦截对用户可见，被拦的工作可以退回更早的模型继续。理由是「计算乘数」（更好的算法）一旦被模型批量发现，就难像芯片一样管控，会让危险模型扩散、缩小与威权国家的差距，并可能引发失控的智能爆炸。文章同时承认 6 月上线的一项防护会在不告知用户的情况下削弱回答，是错误选择，后来已改为可见地回退到较早模型；并称新的训练调整不是按请求触发，而是模型自身的一部分，内部研究模型不受这些限制。",
 [("能做什么", "明确了 Anthropic 对 AI 研发类用途的新边界：预训练研究将被拦截，非 LLM 的 ML 工作不受影响，被拦会提示且可退回旧模型。"),
  ("解决什么痛点", "此前这类限制既不透明又难预期（HN 上有用户反映 Opus 5.5 把生物医学机器学习代码也当作 bio 风险拦下）；这篇文章第一次给出范围、理由与已知误伤的说法。"),
  ("值不值得", "用 Claude 做模型训练、数据管线或生物医药代码的团队值得读全文并准备回退到旧模型的预案；其中「训练调整是模型自身的一部分」意味着无法靠改写提示绕开，影响程度还缺独立评测。")])

CATS_AI = []

landing = [
 it("Spanner Graph 推出开源 SpannerCG：用代码图让编码 agent 少用约 50% token、少约 65% 工具调用",
    "https://cloud.google.com/blog/products/databases/cut-ai-coding-agent-token-costs-with-code-graphs-on-spanner/",
    "落地", "Google Cloud",
    "Google Cloud 发布开源的代码图索引器与 MCP 工具 SpannerCG：把代码仓库建成存放在 Spanner 里的代码图，让 agent 通过确定性搜索与图遍历做精确的代码导航和影响分析，而不是反复 grep、整文件读取。官方称在大型多文件仓库基准上，agent 最多少用 50% token、少做 65% 工具调用；原因是在生产级代码库里 agent 往往要把 40%–60% 的对话轮次和 token 预算花在「找代码」上，而且早期读入的 5 万 token 原文会在后续每一轮被反复计费。SpannerCG 通过 MCP 接入 Claude Code、Google Antigravity、OpenAI Codex 等，源码留在自己环境，只有图元数据存进私有 Spanner 实例；索引一次，全团队共享节省。",
    [("能做什么", "给 Claude Code、Codex 等编码 agent 挂一个代码图 MCP 服务，用图查询替代 grep/整文件读来定位代码和评估改动影响。"),
     ("解决什么痛点", "大仓库里 agent 的探索式扫描吃掉 40%–60% 的轮次与预算，容易中途撞上配额、速率或上下文上限，且早期读入的文件会在每轮被重复计费。"),
     ("值不值得", "团队已大规模铺开编码 agent 且被 token 配额卡住的值得试点；50%/65% 是官方基准数字，需要在自家仓库复测，另外方案依赖 Spanner 作为图存储，有接入成本。")],
    oss=True),
 it("Google Cloud 咨询团队复盘 agent 实时评测流水线：每轮对话异步送 LLM-as-judge 打分，写入 BigQuery 排障",
    "https://cloud.google.com/blog/topics/consulting/fix-production-issues-faster-with-real-time-agent-evaluation/",
    "落地", "Google Cloud",
    "Google Cloud 咨询团队分享了为对话式 agent 搭的实时评测工作流：每轮对话结束后，应用把用户提示、agent 内部推理、调用的工具与最终回复打包交给消息层，由独立 worker 送入 Gen AI 评测服务，按安全、事实依据（grounding）和工具使用质量打分，结果写入 BigQuery 供查询，用户无需等待第二个模型评分。逐轮分数让排障变轻：例如多步骤问题里答案与检索结果冲突，可以立刻靠低 grounding 分定位并回放原始 payload，修改提示或工具 schema 后再用真实对话验证。小批量测试正常，但按每日 100 万次交互压测时流水线出现三个相互叠加的问题，包括服务器算力不足、连接超时等；文章讲了这些问题与对应的修正。",
    [("能做什么", "给 agent 加一条旁路的逐轮评测流水线：异步评分、落库、可回放，用来在用户投诉前发现偏离规范、参数错误或与检索事实冲突的回答。"),
     ("解决什么痛点", "多步骤 agent 上线后模型漂移、传错工具参数、答案与检索事实冲突，若没有持续评测往往要等客户反馈才发现。"),
     ("值不值得", "正在把 agent 推上生产的团队值得读它的压测踩坑部分（小批量没事、百万量级才暴露问题）；方案绑定 Google 的评测服务与 BigQuery，核心思路——异步评分、不阻塞用户——可以迁移。")]),
 it("Qodo 用 GPT-5.6 做代码评审：速度为 GPT-5.5 的 1.5 倍、token 少 50%，GPT-6 让被采纳的 bug 发现占比再涨 20%",
    "https://openai.com/business/customer-stories/qodo/",
    "落地", "OpenAI News",
    "OpenAI 客户案例（12 月 18 日）：代码评审公司 Qodo 在自家评审基准上，GPT-5.6 相比 GPT-5.5 速度提升到 1.5 倍、每次评审 token 减少 50%；GPT-6 相比 GPT-5.6 把用户实际采纳的 bug 发现占比相对提高 20%。案例的背景是代码生成速度已超过传统评审流程能消化的规模，尤其在需要对齐复杂系统、内部规范与历史经验的企业场景；Qodo 以早期的 PR-Agent 起家，如今做成治理平台，并把组织上下文与评审带进 Codex。页面还引用 Qodo 称某企业零售客户每年节省 45 万小时。以上均为客户与厂商自报口径。",
    [("能做什么", "展示了把「组织上下文 + 评审规则」交给模型做 PR 评审、并接入 Codex 工作流的做法，并给出换模型后的速度、token 与采纳率变化。"),
     ("解决什么痛点", "AI 把代码生成提速后，人工评审成为新瓶颈，且评审需要结合内部规范与历史代码。"),
     ("值不值得", "评估自建或采购 AI 评审的团队可参考它用「被采纳的发现占比」而不是发现数量衡量质量；数字来自厂商案例页、测的是 Qodo 自己的基准，需要在自家仓库验证。")]),
 it("论文《Agent Harness 的自诱发活锁》：压缩摘要会丢掉模型需要的文件，六个已发布 harness 复现死循环，其中一次空转 1.32 亿输入 token",
    "https://arxiv.org/abs/2612.29384",
    "论文", "arXiv cs.AI",
    "论文指出编码 agent 可能读到了正确文件却始终无法同时看到它们：harness 为缩短对话把旧消息替换成摘要，摘要可能丢掉模型需要的文件，重读又触发新一轮压缩并丢掉另一个文件。作者用一个读到缺失文件就立刻行动的脚本替换模型，把这种连脚本都被困住的循环称为自诱发活锁，并分析了摘要的「已完成步骤」清单何时会挤占下一步的空间；基于校准运行测得的 harness 代码与请求大小所作的预测，在预先登记的新文件数量/大小设置下与 62 次结果中的 60 次吻合。在六个已发布的 harness 上复现了循环：四个一直循环到计时器（pi harness 为 180 秒）耗尽，另两个因超大请求触到步数或重试上限；其中一次 Hermes harness 在无结果的情况下发送了 1.32 亿输入 token。作者的监控器通过检测未见过的工具调用输出或新的工具/参数组合来判断，在留出设置上停止了全部 48 次脚本运行。",
    [("能做什么", "给出一套判断上下文压缩何时会让 agent 陷入循环的分析方法，以及一个基于「是否出现新信息或新动作」的活锁监控思路。"),
     ("解决什么痛点", "长任务里 agent 反复读文件、压缩、再读，既不报错也不前进，只是在静默烧 token。"),
     ("值不值得", "自己写或魔改 agent harness 的人值得读，尤其是做上下文压缩与摘要策略的部分；结论来自脚本化替身而非真实模型，实际触发概率要看具体 harness 与任务规模。")]),
 it("Abundance Wealth Counselors：小型财富管理公司用 ChatGPT、Codex 和自建工具自动化文书、提前发现问题",
    "https://openai.com/business/customer-stories/abundance-wealth-counselors/",
    "落地", "OpenAI News",
    "OpenAI 客户案例：Abundance Wealth Counselors 是一家小型财富管理公司，用 ChatGPT 与 Codex 自动化文书工作、搭建内部定制工具，并在问题变大之前发现它们。页面摘要未给出更多量化指标，细节需要看原文。",
    [("能做什么", "展示小团队如何用对话模型加编码 agent 为自己的业务搭内部工具，覆盖文书自动化与风险提示。"),
     ("解决什么痛点", "没有专职工程团队的小型金融服务机构，文书与合规检查占掉大量人工时间。"),
     ("值不值得", "想看非技术团队如何用 Codex 落地内部工具的可以扫一眼；摘要未披露数字，属厂商案例，参考价值取决于原文细节。")]),
]

toolchain = [
 it("e2e 0.23：用自己的 Claude Code 或 Codex 订阅，经 ACP 运行代理式测试，缓存步骤重放不再调用模型",
    "https://www.infoq.cn/article/l3IWvhwXkPbu5GHya80r",
    "工具链", "InfoQ 中文",
    "开源代理式测试框架 e2e（原名 TesterArmy）发布 0.23：新增 @e2e-dev/acp 包，通过 Agent Client Protocol（ACP，由 Zed 发起的编辑器与 agent 通信开放规范）接入任意兼容的编码 agent；codex() 面向遵循 OpenAI 协议的 agent，acp({ command, args }) 面向其他 ACP agent，因此可以直接用现有 Claude Code 或 Codex 订阅，无需单独的模型 API 密钥。适配器把 agent 限制在步骤级工具范围内，缓存的步骤重放时完全不调用模型；同版本还新增通过 BrowserStack 连接真实 iOS/Android 设备、e2e doctor 预检命令、MCP 驱动的测试执行与可在进程外运行的引擎协议。文中引用 Slack 工程团队的研究称，由编码 agent 自己驱动浏览器的 E2E 测试每次约 15–30 美元、耗时超过 10 分钟，难以放进 CI；e2e 的思路是模型只规划一次路径，之后确定性重放。HN 上的质疑集中在 CI 可靠性，例如认证令牌过期会让运行中途崩溃。",
    [("能做什么", "把 Claude Code 或 Codex 当作测试步骤的执行引擎：规划一次、缓存重放，并能连真机与走 MCP。"),
     ("解决什么痛点", "让编码 agent 直接驱动浏览器做 E2E，成本与耗时让它几乎无法进 CI；独立的模型 API 密钥也增加了管理负担。"),
     ("值不值得", "已有 Claude Code/Codex 订阅并想试 agent 化 E2E 的团队值得评估；要注意在 CI 里复用个人订阅登录的令牌过期与账号使用条款问题，成熟度仍需自行验证。")],
    oss=True),
 it("jcode：Rust 写的高性能编码 agent harness，面向重度多 agent 开发工作流，进入 GitHub Trending",
    "https://github.com/1jehuang/jcode", "工具链", "GitHub Trending",
    "jcode 是用 Rust 编写的高性能编码 agent harness，定位是支撑重度多 agent 开发工作流，本期进入 GitHub Trending。仓库简介未给出基准或兼容性细节，实际能力与稳定性需要看 README 与自行试用。",
    [("能做什么", "作为 Claude Code/Codex 之外的另一种 agent harness 选项，主打 Rust 实现的性能与多 agent 并行。"),
     ("解决什么痛点", "多 agent 并行开发时，Node/Python 实现的 harness 在资源占用与响应上的开销。"),
     ("值不值得", "关注 harness 设计的可以先看看架构；信息仅限仓库简介，不建议在没有自测前替换主力工具。")],
    oss=True),
]

sandbox = [
 it("microsandbox v0.8.7 / v0.8.6：快照组支持远程上下文、sandboxfile 支持密钥引用，v0.8.7 精简镜像并立即释放连接",
    "https://github.com/superradcompany/microsandbox/releases/tag/v0.8.7",
    "沙箱", "microsandbox",
    "v0.8.6 的功能项包括：SDK 在远程上下文支持快照组；CLI 的 run/restore 新增 --stream，新增 active 状态命令，SFTP 的起始目录为 home；sandboxfile 支持密钥库引用；Go SDK 暴露完整文件系统元数据；SDK 暴露沙箱级密钥透传。v0.8.7 随后带来镜像层面剔除扁平 rootfs 产物与隔离缓存目录的精简，以及 SDK 在终端退出时立即释放池化的 exec 连接的性能修复。",
    [("能做什么", "microsandbox 的本地 microVM 沙箱获得更完整的快照/恢复、流式运行与密钥注入能力，镜像更精简。"),
     ("解决什么痛点", "给 agent 提供隔离执行环境时，需要可恢复的状态、安全注入密钥而不落入沙箱，以及更小的镜像与不泄漏的连接。"),
     ("值不值得", "已在用 microsandbox 的升级即可；评估沙箱选型的可把密钥引用与快照组作为对比项，正式发布说明只列了变更项，没有基准数据。")],
    oss=True),
]

policy = [
 it("Hacker News 热帖：用户称 Opus 5.5 把「生物相关」机器学习代码一律拦下，提示 [bio] 防护触发，Fable 5.2 仍可用",
    "https://news.ycombinator.com/item?id=50968353",
    "政策", "Hacker News",
    "一名生物医药博士后发帖称，团队通过折扣的 Claude for Science 订阅使用了约两个月后，近几天 Opus 5.5 开始拒绝处理他们对健康供体血细胞做深度学习分析的代码，只显示会话被防护标记，并给出 [bio] 详情；Fable 5.2 暂时仍能工作，帖子获 1600 多分、500 多条评论。评论里有微生物学研究生反映近一个月 Opus 5.5 对湿实验与生信类提示的拦截增多且不一致。这是用户个例与评论汇总，Anthropic 尚未就该帖作回应，是否与上文 AI 研究安全限制同一机制未知。",
    [("能做什么", "反映了在 Anthropic 防护升级后，生物相关编码任务在 Opus 5.5 上可能被 [bio] 防护拦截，并可暂时切换到 Fable 5.2。"),
     ("解决什么痛点", "科研团队在生信/生物 ML 工作流里遇到无法解释的拒绝，却缺少明确的政策口径。"),
     ("值不值得", "有生物医药编码需求的团队值得留意并保留回退模型；这是个人报告加评论区经验，不能当作官方范围，等 Anthropic 说明。")]),
]

models = [
 it("OpenAI 发布 GPT-Live-1.2：为 ChatGPT 与 API 加入全双工视频，边听边看用户共享的画面并实时回应",
    "https://openai.com/index/introducing-gpt-live-1-2/", "模型", "OpenAI News",
    "OpenAI 推出 GPT-Live-1.2，把全双工视频能力带到 ChatGPT 和 OpenAI API：模型可以在听用户说话的同时看到用户共享的画面，并实时回应。页面摘要没有给出延迟、价格或可用范围，细节需要看原文。",
    [("能做什么", "在实时语音对话中加入视频输入，让模型边听边看共享画面。"),
     ("解决什么痛点", "语音助手看不到用户正在展示的东西，需要用户转述。"),
     ("值不值得", "做实时语音/视频交互产品的值得读发布页确认 API 接入与限制；摘要缺少量化指标。")]),
]

k8s_ai = [
 it("Kubernetes v1.38：负载感知调度核心进入 Beta，拓扑感知调度与 Pod 组整体放置/抢占逐步成为 kube-scheduler 能力",
    "https://kubernetes.io/blog/2026/12/17/kubernetes-v1-38-workload-aware-scheduling",
    "K8s", "Kubernetes Blog",
    "AI/ML 训练、批处理等分布式负载需要调度器把一组 Pod 当作整体：要么全部放下要么都不放，尽量放在网络邻近的位置，并整体抢占而不是逐个 Pod 抢占。自 Kubernetes v1.35 起，负载感知调度（WAS）工作逐版把这些能力放进 kube-scheduler；v1.38 中拓扑感知调度等核心部分进入 Beta。",
    [("能做什么", "原生支持 gang 式的整组调度、拓扑邻近放置与整体抢占，不必完全依赖外部批调度器。"),
     ("解决什么痛点", "分布式训练若只放下一部分 Pod 会占着资源却无法开工，造成死锁与浪费。"),
     ("值不值得", "在 K8s 上跑大规模训练的平台团队值得对照现有 Kueue/Volcano 等方案评估；摘要仅覆盖到 Beta 范围，具体特性开关与版本要求需看完整发布说明。")]),
]

flash = [
 dict(title="Gemini 发布面向并行开发的新一代模型，量子位称编程成本降 30%",
      url=U("https://www.qbitai.com/2026/12/517989.html"), source="量子位"),
 dict(title="Cloudflare 允许网站为 AI 代理提供搜索端点",
      url=U("https://www.infoq.cn/article/VPXYELcGucNQp7TeU5EG"), source="InfoQ 中文"),
 dict(title="Hugging Face 推出容器仓库，用于托管 OCI 镜像及模型",
      url=U("https://www.infoq.cn/article/ofixbeYa8lkBqSaSxvZB"), source="InfoQ 中文"),
 dict(title="llm-openai-via-codex 0.1a1：复用现有 Codex/ChatGPT 会话访问模型，费用计入已有订阅",
      url=U("https://simonwillison.net/2026/Dec/18/llm-openai-via-codex/"), source="Simon Willison"),
 dict(title="HN：Don't pay Claude API rates（881 分）",
      url=U("https://lukasschwab.me/blog/gen/dont-pay-claude-api-rates.html"), source="Hacker News"),
 dict(title="Kubernetes v1.38：更可控的卷文件属主配置（atomic write）",
      url=U("https://kubernetes.io/blog/2026/12/18/kubernetes-v1-38-atomic-write-vo"), source="Kubernetes Blog"),
]

CATS_AI = [("🧠 模型与研究", "🧠", models),
           ("🧭 Agent 工具链", "🧭", toolchain),
           ("🏖️ 沙箱与运行时", "🏖️", sandbox),
           ("🛠️ AI 工程落地", "🛠️", landing),
           ("📜 平台政策与风控", "📜", policy)]
CATS_INFRA = [("🤖☸️ K8s × AI", "🤖☸️", k8s_ai)]

sections = [
  {"label": "🤖 AI 板块", "categories": [
      {"label": lab, "title": lab, "emoji": em, "items": items} for lab, em, items in CATS_AI]},
  {"label": "☸️ 基础设施板块", "categories": [
      {"label": lab, "title": lab, "emoji": em, "items": items} for lab, em, items in CATS_INFRA]},
]

brief = {
 "brand": "AI & 基础设施早报",
 "date_label": "2026 年 12 月 20 日 · 星期日",
 "kicker": "第 085 期 · 编辑手记",
 "issue": 85,
 "hint": "👆 点击任意条目摘要区域，展开「值不值得深入」的判断",
 "footer": "由 Hermes 自动汇编 · 每日 08:30 更新",
 "lead": "今天的主线是「agent 的运行边界在被重新划定」：Google 把 Agent Substrate 推到 GKE，单集群 28 秒起 100 万个沙箱，用 actor 抽象绕开一沙箱一 Pod 的控制面瓶颈；Anthropic 则宣布下一代 Opus 起拦截 LLM 预训练研究，并承认 6 月静默削弱防护是错误，HN 上同时有用户反映 Opus 5.5 把生物相关代码误拦。落地侧，SpannerCG 用代码图让编码 agent 少花约 50% token，Google 咨询团队复盘了逐轮 agent 评测流水线，一篇论文复现了六个 harness 的压缩活锁（一次空转 1.32 亿输入 token）；工具链上 e2e 0.23 借 ACP 复用 Claude Code/Codex 订阅，microsandbox 连发 v0.8.6/v0.8.7。基础设施侧 Kubernetes v1.38 把负载感知调度核心推进到 Beta。",
 "highlights": [H1, H2],
 "sections": sections,
 "flash": flash,
}

n = 0
for where, items in [('highlight', brief['highlights'])] + [(c['label'], c['items']) for s in sections for c in s['categories']] + [('flash', flash)]:
    for i in items:
        n += 1
        assert i.get('title') and i.get('url') in BY_URL, i.get('title')
        if where != 'flash':
            assert i.get('summary') and len(i['summary']) > 40
            assert len(i['detail']) == 3
json.dump(brief, open('briefing.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
print('items', n)
