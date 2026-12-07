#!/usr/bin/env python3
"""Build briefing.json for issue 075 (2026-12-07). URLs are machine-copied from processed.json."""
import json, sys

proc = json.load(open('processed.json'))
by_url = {it['url']: it for it in proc}

def U(key):
    """Find the original processed URL whose pre-'?' part matches key."""
    for u in by_url:
        if u.split('?')[0] == key or u == key:
            return u
    raise SystemExit("URL not in processed.json: " + key)

def item(key, title, summary, detail, tag=None, source=None, oss=False):
    u = U(key)
    src = source or by_url[u].get('source')
    d = {"title": title, "url": u, "summary": summary,
         "detail": [{"key": "能做什么", "value": detail[0]},
                    {"key": "解决什么痛点", "value": detail[1]},
                    {"key": "值不值得", "value": detail[2]}]}
    if tag: d["tag"] = tag
    if src: d["source"] = src
    if oss: d["oss"] = True
    return d

Q = "https://www.qbitai.com/2026/12/"
IQ = "https://www.infoq.cn/article/"

hl = []

hl.append({
 "title": "MSRA 的 Freehand 把 Agent 脚手架拆到只剩一个 bash：同模型下分数高 5.1%，单任务成本砍 49%",
 "url": U(Q+"515599.html"),
 "source": "量子位",
 "summary": "微软亚洲研究院联合西交、浙大、复旦开源 Agent harness「Freehand」：面向模型的静态前缀只有约 0.35K token，只暴露一个 bash(command, timeout_s) 工具（默认 120 秒，可设 1 秒到 24 小时）、一份模型可自行编辑的本地记忆文件和一个每轮刷新开销的资源仪表盘，取消了长系统提示、几十个专用工具和固定阈值的上下文压缩。在 Terminal-Bench 4、Terminal-Bench Science、Agents' Last Exam、OSWorld 2.1、AutomationBench 五个基准上，对 GPT-6-astra、Claude Opus 5.5、Gemini 4 Carbon 三个前沿模型，11 组对比平均得分比 Codex / Claude Code / Gemini CLI 等官方 harness 高 5.1%，单任务平均成本从 7.34 降到 3.73（-49.2%）。同机同端点五路并行复测，平均每题 6.25 分钟，比对手快 17%~62%。消融显示增益主要来自卸掉写死的工作流提示与专用工具，而非模型本身。项目 MIT 协议、已上 PyPI，但没有内置沙箱与执行审批，命令以本地用户权限运行。",
 "note": "关键事实：静态前缀 0.35K token、单 bash 工具、可编辑记忆文件 + 开销仪表盘；五基准三模型 11 组对比 +5.1% 得分、成本 -49.2%、速度快 17%~62%；对照对象是 Codex / Claude Code / Gemini CLI 官方 harness 与 OpenCode、Pi、DeepSeek Harness。评测在隔离 Docker 与 QEMU/KVM 中完成，项目本身不提供沙箱。",
 "detail": [
  {"key": "能做什么", "value": "用约 0.35K token 的系统提示 + 单个 bash 工具 + 模型自编辑的 memory 文件替代「几千词规矩 + 几十个专用工具 + 外部上下文压缩」的常规脚手架；每轮打印 context/token/费用/耗时的仪表盘行，让模型自己决定何时清理上下文。评测覆盖终端操控、科学计算、高难知识工作、Ubuntu GUI 操控、端到端工作流五类。"},
  {"key": "解决什么痛点", "value": "现有 harness（Codex CLI、Claude Code、Gemini CLI、OpenCode、Pi）在模型看到任务前就预置了工作流、工具集与压缩阈值，对强模型来说是束缚，且每轮都要为静态前缀付 token；这正是 Sutton「苦涩的教训」在 agent 工程上的版本。"},
  {"key": "值不值得", "value": "值得读它的消融与评测设计，因为它直接反驳了「脚手架越厚越稳」的默认假设，对自建 agent/skill 体系有参考价值。限制：只测前沿模型，弱模型上保姆式提示仍有价值；无沙箱、无审批，落地必须自己套容器或 microVM；结论来自单一团队评测，长期复现待观察。"}
 ]})

hl.append({
 "title": "Claude Code 加「代码模式」：模型改写成 JavaScript 编排工具调用，大任务 token 少 37%、成本低 19%",
 "url": U(IQ+"HUdVL13figaTiIIyb0Nh"),
 "source": "InfoQ 中国",
 "summary": "Anthropic 给 Claude Code 加了实验性 Code Mode：不再逐次发起 Bash/Read/Edit 调用，而是由模型写一段 JavaScript 驱动内置工具，脚本内可并行跑命令、把结果传给下一次调用、只回传模型需要的输出。默认关闭，需 v2.1.323+ 并设 CLAUDE_CODE_EXPERIMENTAL_CODE_MODE=1，仅支持原生交互式终端、Opus/Sonnet/Haiku 5.5 与 Fable 5.2，不支持 -p、Agent SDK、VS Code 面板、桌面端、Bedrock、网关和零数据保留组织。权限模型的关键变化：脚本内每次调用仍过拒绝/询问规则与 PreToolUse 钩子，但自动模式下分类器是在脚本运行前审查整个脚本，看不到运行时算出的值，一次 git push 会以 cd 'app' && git push 形式送进钩子。一位用户八次交互对比测得上下文减 20%~25%，大任务 token 减 37%、成本降 19% 但不更快，小任务反而更贵。",
 "note": "关键事实：Code Mode = 模型写 JS 编排工具；需 v2.1.323+ 与环境变量开启；同步执行最长 10 分钟、自动/绕过模式可后台跑到 2 小时；支持范围排除 -p、Agent SDK、VS Code、桌面端、Bedrock、网关与 ZDR；实测大任务 token -37%、成本 -19%，小任务成本上升；Anthropic 此前「用代码执行 MCP」的案例把 token 从 15 万降到 2000。",
 "detail": [
  {"key": "能做什么", "value": "把「一次工具调用 → 读全量结果 → 再决定」的循环换成一个脚本：脚本里并行跑 rg、跑测试、按需重试，只把过滤后的结果返回模型窗口；生成的脚本留在会话记录里可回看，对话中仍显示每次调用与 diff。"},
  {"key": "解决什么痛点", "value": "多文件批量编辑、需要过滤的大结果搜索、多个独立命令这类任务，传统逐调用模式会把大量中间输出灌进上下文，既贵又挤掉有效上下文。"},
  {"key": "值不值得", "value": "值得在自己的 agent 工作流里试，尤其是有批量改仓库 + 测试闭环的场景。但注意权限语义变了：自动模式下钩子只审整段脚本、且看不到运行时值，现有 PreToolUse 白名单可能需要重写；实验特性随时可能被改或移除，别把它写进关键自动化。"}
 ]})

cats = []
def cat(label, items):
    cats.append({"label": label, "title": label, "emoji": label.split()[0], "items": items})

# 🧠 模型与研究
cat("🧠 模型与研究", [
 item(Q+"515539.html",
  "Anthropic 公开历代 Claude 预训练 loss 曲线：今年多数模型训练算力低于 10²⁶ FLOPs",
  "Anthropic 联合创始人 Jared Kaplan 公开了 2022 年至今两家公司主要模型的预训练 loss 曲线，包含三个尚未发布的内部模型，并用 AECI 综合能力指数把多基准折算到同一尺度。数据给出的反例很直接：GPT-4o 与 o1 的 loss 都约 0.904，能力分却从 127 涨到 142.5；o3 loss 只降到 0.902，得分到 149；而以扩预训练规模为卖点的 GPT-4.5 loss 更低（0.876），得分只有 137。Claude 3.5/3.6/3.7 Sonnet 的 loss 几乎不变，得分 130/133/140。Kaplan 同时披露今年发布的绝大多数模型训练算力低于 10²⁶ FLOPs，部分远低于该门槛——而多个美国监管方案正是拿这个量级当触发安全审查的界线。",
  ["给出跨代际的预训练 loss 与统一口径能力分对照，并首次披露单次训练算力量级（多数 <10²⁶ FLOPs）。",
   "业界长期把「预训练 loss / 单次训练算力」当能力与监管代理指标，后训练 RL 与推理期计算让这两个指标明显失准。",
   "值得一看的是那张对照表和 10²⁶ FLOPs 这个数字，它直接关系到「合规门槛是否还有效」这类判断；曲线本身来自厂商自评口径，跨公司比较仍需保留怀疑。"]),
 item(Q+"515458.html",
  "面壁 MiniCPM5-15B-A2.5B：15B 总参 2.5B 激活，CMO 拿 123/126、IMO 32/42",
  "面壁智能发布端侧稀疏 MoE 模型 MiniCPM5-15B-A2.5B：总参 15B、每 token 激活 2.5B，主打手机与 PC 本地运行。CMO 2026 官方评测中在 4.5 小时/天的无人干预赛制下拿到 123/126，仅次于全场唯一满分的选手；IMO 2026 得 32/42，高出金牌线 3 分；IMO-ProofBench 64.1 分，同表其余模型最高 35.8。数学+代码+工具调用合计平均 64.4，在 11 款模型中排第一，AA-Index 11 分、居 20B 以下第一。实测在 M4 Pro / 24GB 上用 llama.cpp 跑 4-bit 量化版，配合 OpenCode 能在本地修 Python 排班 bug 并补回归测试。",
  ["15B 总参 / 2.5B 激活的端侧 MoE，给出 IMO、CMO、IMO-ProofBench 三项硬成绩与 20B 以下 AA-Index 第一。",
   "端侧模型长期在长链数学证明上明显落后云端旗舰，导致本地化方案只能处理轻任务。",
   "值得关注的是「本地 24GB 内存可跑 + 证明能力接近金牌」这个组合，对数据不能出内网的金融场景有现实意义；但 4-bit 量化后的实际稳定性、长上下文与工具调用成功率仍需自测。"]),
])

# 🧩 Agent & Skill
cat("🧩 Agent & Skill", [
 item("https://hatchery.build/blog/the-bitter-lesson-for-agent-memory",
  "《The bitter lesson for agent memory》：别急着给 agent 写记忆规则，先让它有足够的检索与上下文",
  "这篇在 HN 拿到 500+ 分的文章把 Sutton 的「苦涩的教训」套到 agent 记忆层：主流做法是人工设计记忆分类、写入时机、遗忘策略，但作者认为这些先验会随模型变强而失效，真正可扩展的是「原始轨迹全存 + 让模型自己决定读什么」。文章用作者在生产 agent 上的观察支撑论点：加规则短期提升明显，但每次换模型都要重调，而简单的全量记录 + 检索在强模型上直接反超。",
  ["论证 agent 记忆应尽量少人工规则，用原始轨迹存储 + 检索替代人工分类与遗忘策略。",
   "自建 agent 的记忆层往往越写越复杂，换模型就失效，维护成本高。",
   "值得读它的问题框架，和 Freehand「卸掉脚手架」的结论互为印证；但它是观点文，缺可复现基准，落地前要用自己的任务集验证。"]),
])

# 🧭 Agent 工具链
cat("🧭 Agent 工具链", [
 item("https://github.com/stablyai/orca/releases/tag/v1.4.292",
  "Orca v1.4.292/293：一个文件夹多仓库当单项目，WSL 主机转正、Gemini CLI 回归",
  "Orca 292 加了多仓库源码管理视图：一个装着多个 repo 的普通文件夹可以当一个项目，每个 workspace 为每个 repo 建 worktree，合并出统一的 Source Control 视图与 PR/CI 徽章。WSL 主机从实验转默认开启（Windows），Gemini CLI 以终端/Chat/bot 三种形态回归，限定 Gemini Code Assist Standard/Enterprise、Vertex AI 与付费 API key 用户；同时新增 MiniMax M4（MiniMax Code）与 Qoder CLI CN 支持，自动换号进入 Beta 并带冷却。293 是补丁：大仓 worktree 删除不再等后台 Git 扫描、WSL 发行版停止时显式标 Distro stopped、Android 手机端终端输入顺序与退格修复。",
  ["多 repo 单项目视图 + 每 repo 独立 worktree、WSL 主机默认开启、Gemini CLI/MiniMax/Qoder 接入、自动换号 Beta。",
   "同时维护前后端多个仓库时，agent 的 worktree、PR 与 CI 状态分散；Windows 上 WSL 里的开发环境一直算实验特性。",
   "值得升级，尤其是一个需求横跨多仓库的场景。注意自动换号仍是 Beta，多账号策略要自己确认合规边界。"]),
])

# 🏖️ 沙箱与运行时
cat("🏖️ 沙箱与运行时", [
 item("https://github.com/opensandbox-group/OpenSandbox/releases/tag/release-1.3.1-rc.2",
  "OpenSandbox 1.3.1-rc.2：暂停恢复从 2165ms 降到 1168ms，长流式输出不再撑爆沙箱",
  "阿里 OpenSandbox 的 1.3.1 第二个候选版，核心是把 Firecracker 的 dirty-page 跟踪在 OverlayBD 非 RootfsOnly 恢复路径上默认打开，内存快照改成增量分层（Diff dump + 分层 _snapfiles），Full 模式也跳过稀疏零页。配合 reconciler 把固定 1 秒轮询换成 100/250/500ms 的短退避，bare-metal ACK 实测 pause 墙钟从 2165ms 降到 1168ms（约 46%）。execd 删掉了 Jupyter 流式输出在堆内的历史累积，500k 帧 / 约 50MiB 场景下堆内存从 91.35MiB 降到 1.26MiB，流式吞吐 +43%~56%，直接消掉长输出把沙箱 cgroup OOM 杀掉的问题。安全侧新增管理员级 [egress.scan_detection] 三档（off/detect/quarantine）与 Classic Egress 私 CA 快照信任。",
  ["增量分层内存快照 + 短退避轮询把 pause 提速约 46%；execd 流式堆内存 O(1)；出口扫描检测与隔离改为管理员策略，quarantine 模式下对 Kubernetes pause/resume 返回 409 防止 Pod 替换丢规则。",
   "高频创建/挂起 agent 沙箱时，快照耗时与长流式输出的内存增长是两个主要成本与稳定性来源；出口管控长期依赖租户自报的允许列表。",
   "如果自建 agent 执行面，这版的 pause 数据与 execd 修复值得对照自己的沙箱实现；仍是 rc，Classic Egress 的私 CA 快照是 breaking 变更，先看升级说明再动。"]),
])

# 🛠️ AI 工程落地
cat("🛠️ AI 工程落地", [
 item(IQ+"XmvfSmNkTp214EKmZA4g",
  "Vercel Board：人类与多个编码 agent 共用一块无界面看板，v0 软件工厂靠它合并了过半 PR",
  "Vercel 发布实验性的 Vercel Board：一块无界面的消息看板，让 Claude Code、Codex、Pi、OpenCode、eve、fx、Mastra、LangChain 在同一套工作流里协作。任务是有状态的线程，worker 领取即获得最长 5 分钟的租约、必须主动续期，两个 worker 抢同一任务时一个成功、另一个以 task_claimed 失败；任务可声明依赖，互不依赖的并行跑。开发者与 agent 通过 CLI 或 JS SDK 读写，agent 用 --as 或 BOARD_PROFILE 命名自己但沿用操作者凭证；部署在 Vercel 的 watcher 可在新回复或标签变化时唤醒运行。Vercel 称已用 Board 重建 v0 的软件工厂，该工厂现在合并了超过 50% 的 PR。官方同时警告：Board 的权限模型不覆盖同步过去的 Slack/GitHub/Linear 内容，私有 Slack 频道同步到开放频道会被整个团队读到。",
  ["headless 看板 + 5 分钟租约认领 + 任务依赖 + CLI/SDK + Slack/GitHub/Linear 双向或单向同步，agent 可用 sandboxPolicy() 获得受限 Board 权限而不把凭证塞进沙箱。",
   "多 agent 并行时缺少共享任务状态：谁领了什么、做到哪、失败后回到哪，靠人肉协调；这正是「>50% PR 由 agent 合并」的前提条件。",
   "值得研究它的租约与依赖设计——这是多 agent 协同里最容易踩坑的部分。但它仍是 Vercel 团队内部性质的实验设施，权限模型有明确缺口，跨团队用要先想清楚谁能读频道。"]),
 item("https://cloud.google.com/blog/topics/consulting/catch-ai-brand-safety-risks/",
  "Google Cloud FDE 团队的 AI agent 上线清单：品牌与合规风险要在开工前定，不要留到最后",
  "Google Cloud 前向部署工程（FDE）团队把给企业客户上线面向消费者的 AI agent 时反复遇到的问题整理成指南：品牌与风险边界要在项目早期确定而不是收尾时补；要明确承认模型系统的能力边界，把必须确定性的部分交给规则代码而不是模型；并给出识别风险、设定优先级与建立评审流程的具体做法。这是少见的从交付方视角写的 agent 上线踩坑总结。",
  ["从 FDE 交付视角列出消费级 AI agent 的品牌与合规风险清单，强调早期定义 + 确定性控制兜底。",
   "企业做 agent 时风险评审常常滞后于开发，上线前才发现品牌口径、内容边界与系统能力不匹配。",
   "适合当上线评审的检查表用；内容偏治理与流程，技术机制不深，不要期待架构细节。"]),
])

# 💡 观点与好文
cat("💡 观点与好文", [
 item("https://www.potluria.com/blog/local-models-are-good-enough-now",
  "《Local models are good enough now》：本地模型在多数日常任务上已跨过可用线",
  "作者以自己的实际使用为样本，主张开源/本地模型在代码补全、文本处理、日常问答这类任务上已经够用，代价是放弃一部分最难的推理能力，换来数据不出本机、无速率限制与可预测的成本。文章给出了具体的模型与硬件搭配以及哪些任务仍必须上云端旗舰的边界判断。",
  ["给出「本地可跑」与「必须上云」的任务分界，附具体模型/硬件组合与成本对比。",
   "很多团队默认所有任务都要走云端 API，实际大部分请求并不需要旗舰模型。",
   "值得当作选型参考，尤其在有数据合规约束的场景；但它是个人经验，缺少统一基准，结论要按自己的任务分布重测。"]),
 item("https://gist.github.com/birep/bb865b2799d3f86d55fde62d7911afbb",
  "《LLM UI smells》：LLM 产品界面里的十几种坏味道",
  "这份在 HN 拿到 600+ 分的长文清单把 LLM 应用界面常见的反模式逐条列出并给出改法：假装流式、把不确定性藏起来、没有中断与回滚、把 token 用量当装饰、错误态只给一句「出错了」、把 agent 的中间步骤全糊成一句「思考中」等，每条都对应到具体的交互与信息展示缺陷。",
  ["以「坏味道」清单形式列出 LLM 界面的典型反模式与对应改法。",
   "LLM 产品的错误、延迟与不确定性远超传统 UI，照搬传统交互范式会放大焦虑与不信任。",
   "如果要做 agent 的管理面或对话界面，这份清单可以直接当评审项；它不涉及后端机制。"]),
])

# 🛡️ 安全与治理
cat("🛡️ 安全与治理", [
 item("https://github.com/modelcontextprotocol/servers/releases/tag/v2.7.0",
  "MCP 官方 servers v2.7.0：一次修 32 个安全公告，5 个 critical 全在 git server",
  "modelcontextprotocol/servers 发 v2.7.0，修掉 32 个安全公告（5 critical / 11 high / 9 medium / 7 low），涉及 filesystem 2.4.2、git 2026.12.5、memory 2.2.3、sequential-thinking 2.2.1、fetch/time 2026.12.5 等包。critical 集中在 mcp-server-git：git_merge 与 git_branch 会执行仓库自身配置的 gpg.program，git_add 在 gitlink 模式不是 160000 时会跑子模块 filter 命令，稀疏索引不可展开时同样能让子模块 filter driver 执行——即克隆一个恶意仓库、让 agent 执行一次 merge 或 add 就可能触发任意命令。",
  ["一次性修复跨多个官方 server 的 32 个公告，critical 都属于「仓库可控配置 → 任意命令执行」这一类。",
   "agent 直接操作 git 仓库时，仓库里的 .gitmodules、gpg.program、稀疏索引都是攻击面，而 agent 恰恰会无差别执行这些操作。",
   "凡是在沙箱或 CI 里跑 mcp-server-git 的都该立刻升级到 2026.12.5；这也说明 MCP server 自身要当作不可信代码对待，不能只靠模型侧的策略约束。"]),
])

sections = [
 {"label": "🤖 AI 板块", "categories": cats},
]

k8s_cats = []
def kcat(label, items):
    k8s_cats.append({"label": label, "title": label, "emoji": label.split()[0], "items": items})

kcat("🤖☸️ K8s × AI", [
 item("https://github.com/kubernetes-sigs/lws/releases/tag/v1.1.0",
  "LWS v1.1.0：DisaggregatedSet 支持百分比灰度，NVIDIA ComputeDomains 进 alpha",
  "LeaderWorkerSet v1.1.0 把多机推理的发布能力补上：DisaggregatedSet 可以按组或切片做百分比灰度，maxConcurrentSlices 限制同时更新的切片数，scaleUpDuringRollout: Immediate 允许在批次等就绪时先扩容量，subRoleScaleDelaySeconds 让多 subrole 池复用整组。新增 LWS topology placement（spec.placementPolicy）与 Volcano PodGroup 的软/硬拓扑约束，以及 alpha 的 NVIDIA ComputeDomains（AutoComputeDomain 自动注入 ResourceClaim）。破坏性变更：Helm/Kustomize 默认开启元数据保护，要求安装者能创建 ValidatingAdmissionPolicy，且 kube-controller-manager 必须开启 use-service-account-credentials，否则 LWS Pod 创建会被拒绝。",
  ["DisaggregatedSet 灰度/并发上限/提前扩容、LWS 拓扑放置与 Volcano 拓扑、NVIDIA ComputeDomains alpha、默认开启的元数据保护。",
   "多机推理（prefill/decode 分离）在滚动更新时很难控制影响面，缺灰度与容量底线的表达能力；LWS 的 label/annotation 也长期可被误改。",
   "做 K8s 上的大模型推理部署值得跟进，灰度与 Immediate 扩容正是生产缺的那块。升级前务必确认 ValidatingAdmissionPolicy 权限与 controller-manager 凭证模式，这是会直接把 Pod 创建卡住的变更。"]),
 item("https://github.com/NVIDIA/KAI-Scheduler/releases/tag/v0.19.1",
  "KAI-Scheduler v0.19.1：NUMA 组进调度模型，GPU 显存与算力份额可分别设上限",
  "NVIDIA KAI-Scheduler v0.19.1 把 Model Memory Manager 的 NUMA 组纳入调度决策，并导出 Pod 级观测到的显存归属；NvFraction 模式下新增 gpu-memory.limit 与 gpu-fraction.limit 两个 fraction 上限，可以分别约束显存与算力份额。新增在节点上 opt-in 的抢占/回收，为 kubelet 延后的原地 resize 腾出空间；DRA admin access 的 GPU claim 不再被计入 GPU 用量，修正了配额虚高。",
  ["NUMA 组感知调度、显存/算力份额双上限、为原地 resize 让路的节点级抢占、DRA admin claim 不再占配额。",
   "GPU 共享场景里显存和算力是两种不同资源，只用一种 fraction 表达会让调度失真；NUMA 亲和性缺失也会吃掉实际吞吐。",
   "同时用 KAI-Scheduler 和 GPU 分片的话，这版值得升级，尤其是 DRA 配额虚高那条会直接影响装箱率。仍是 0.19，生产用建议先在测试集群验证抢占行为。"]),
])

kcat("☸️ K8s 核心技术", [
 item("https://github.com/containerd/containerd/releases/tag/v2.3.8",
  "containerd 2.3.8：修镜像拉取被误判无进度而取消、推送鉴权失败挂死",
  "containerd 2.3 LTS 线第八个补丁版，全是 bugfix：CRI 侧修「layer 正在解包却因无进度被判定超时、镜像拉取被取消」；分发侧修没有 pull capability 的 registry host 仍被尝试拉取，以及 registry 鉴权失败时 push 无限挂起；存储侧修 content copy 把 -1 当未知尺寸拒绝的回归。",
  ["三条修复分别对应拉取超时误杀、registry capability 误用、push 挂死与 content copy 尺寸回归。",
   "大镜像在慢网络下解包时间长，容易被判无进度而整次拉取失败；私有 registry 鉴权异常时镜像推送会永久卡住。",
   "属于该打的补丁版，无破坏性变更，LTS 线运维直接跟进即可。"]),
])

sections.append({"label": "☸️ 基础设施板块", "categories": k8s_cats})

flash = []
def F(key, title):
    flash.append({"title": title, "url": U(key), "source": by_url[U(key)].get('source')})

F("https://github.com/istio/istio/releases/tag/1.30.9", "Istio 1.30.9：老线回移 xDS NACK 打停 istiod 的 8.6 分漏洞")
F("https://github.com/google-gemini/gemini-cli/releases/tag/v0.73.0-preview.2", "Gemini CLI v0.73.0-preview.2 预览构建")
F("https://hy.tencent.ai/research/hymath?langVersion=en", "腾讯混元 HyMath：把开源模型做成数学家可用的研究助手（HN 745 分）")

brief = {
 "brand": "AI & 基础设施早报",
 "kicker": "DAILY",
 "date_label": "2026 年 12 月 7 日 · 星期一",
 "issue": 75,
 "hint": "👆 点击任意条目<b>摘要区域</b>，展开「值不值得深入」的三维判断；再次点击收起",
 "lead": "今天两条主线都在拆脚手架。MSRA 的 Freehand 把 agent harness 砍到只剩约 0.35K token 前缀和一个 bash，用三个前沿模型、五个基准证明比 Codex / Claude Code / Gemini CLI 的官方 harness 平均高 5.1% 分、单任务成本低 49%；Anthropic 则从产品侧做同一件事——Claude Code 的代码模式让模型写一段 JavaScript 来编排工具，大任务 token 少 37%。运行时侧，阿里 OpenSandbox 把沙箱暂停从 2165ms 压到 1168ms、修掉流式输出把沙箱撑爆的问题；K8s 侧 LWS v1.1.0 给多机推理补上百分比灰度与拓扑放置。模型侧值得看的是 Anthropic 公开的预训练 loss 曲线：今年多数模型单次训练算力低于 10²⁶ FLOPs，而后训练与推理期计算让这个旧指标明显失准。平台政策今日无变更。",
 "highlights": hl,
 "sections": sections,
 "flash": flash,
 "footer": "由 Hermes 自动汇编 · 每日 08:30 更新",
}

# ---- assertions ----
assert brief["footer"].endswith("08:30 更新")
def walk(it, where):
    assert it.get("title"), (where, it.get("url"))
    assert it.get("summary"), (where, it.get("title"))
    assert len(it.get("detail", [])) == 3, (where, it.get("title"))
    for d in it["detail"]:
        assert d["value"].strip(), (where, it["title"], d["key"])
    assert it["url"] in by_url, ("foreign url", it["url"])

for h in brief["highlights"]:
    walk(h, "hl")
    assert h.get("note")
n_items = 0
for s in brief["sections"]:
    for c in s["categories"]:
        assert len(c["items"]) > 0
        for it in c["items"]:
            walk(it, c["label"]); n_items += 1
for f in brief["flash"]:
    assert f.get("title") and f["url"] in by_url
n_items += len(brief["flash"]) + len(brief["highlights"])

json.dump(brief, open("briefing.json", "w"), ensure_ascii=False, indent=1)
print("items:", n_items, "| sections:", [c["label"] for s in brief["sections"] for c in s["categories"]])
