import json
P=json.load(open('processed.json'))
ORCA="https://github.com/stablyai/orca/releases/tag/v1.4.321"
if not any(p['url']==ORCA for p in P):
    P.append({"title":"Orca v1.4.321","url":ORCA,"summary":"Customizable sidebar sections, draggable terminal panes","published":"2026-12-23T00:00:00+00:00","source":"Orca Releases","source_cat":"AI-官方","extra":{},"board":"AI 板块","category":"Agent 工具链","oss":True,"hot_score":10,"is_hot":False})
    json.dump(P,open('processed.json','w'),ensure_ascii=False,indent=1)
U={p['url'].split('?')[0]:p['url'] for p in P}
def u(x):
    assert x.split('?')[0] in U,x
    return U[x.split('?')[0]]
def D(a,b,c):return [{"key":"能做什么","value":a},{"key":"解决什么痛点","value":b},{"key":"值不值得","value":c}]
EM={"🧠 模型与研究":"🧠","🧩 Agent & Skill":"🧩","🧭 Agent 工具链":"🧭","🏖️ 沙箱与运行时":"🏖️","🛠️ AI 工程落地":"🛠️","📜 平台政策与风控":"📜","📊 产品与商业":"📊","💡 观点与好文":"💡","🛡️ 安全与治理":"🛡️","🤖☸️ K8s × AI":"🤖☸️","☸️ K8s 核心技术":"☸️"}
def cat(l,items):return {"label":l,"title":l,"emoji":EM[l],"items":items}

uber=u("https://www.infoq.cn/article/iJjwo0ADasjXiAthrzyi")
kyv=u("https://www.cncf.io/blog/2026/12/23/fighting-maintainer-fatigue-in-kyverno-automation-first-ai-second-and-an-openshell-sandbox-around-it-all/")
b={
"brand":"AI & 基础设施早报","date_label":"2026 年 12 月 23 日 · 星期三","issue":88,
"lead":"今天的主线是「怎么让 agent 做的事可验证、可隔离」：Uber 用双盲 A/B 加调用链审计验证 agent 技能是否真有效，Kyverno 把维护者用的 AI agent 关进 OpenShell 沙箱；Orca 发布 v1.4.321，Google DeepMind 披露内置的 agent 安全监督机制，Kubernetes v1.38 新增 Pod 级 PID 上限，正好给 agent 沙箱补上一道 fork 炸弹防线。",
"hint":"👆 点击任意条目摘要区域，展开「值不值得深入」的判断",
"highlights":[
{"title":"Uber 验证智能体技能：双盲对比下「查询数据仓库」技能胜率 87%，不用技能时工具报错多 6 倍","url":uber,"source":"InfoQ 中文",
 "summary":"Uber 在隔离环境里让同一组提示词分别带技能和不带技能运行，由不知情的评审选出更优输出；「查询数据仓库」技能的回答胜率为 87%。不带技能时工具调用多 13%、工具报错是带技能的 6 倍、耗时增加 31%。因为模型会迭代，团队还会逐段删除技能指令再测，确认每一段是否仍在起作用。除质量对比外，Uber 还单独审计调用链：看智能体调用了哪个版本的技能、顺序是否合规，以及是智能体主动选用还是用户指定。",
 "detail":D("把「技能是否有效」当成可实验的问题：隔离环境 A/B（带技能 vs 不带）+ 盲评，再用指令消融和调用链审计验证流程是否被真正遵循；技能经 CI 准入与分层发布，核心技能平台强管控、领域技能由团队自治。","团队写了很多 skill 却没有证据证明它们让 agent 更好：只看输出可能是模型自己做对的，也无法确认 agent 是否按流程走。","值得深入。做法本身不依赖 Uber 的内部平台，A/B + 消融 + 调用链审计可以直接套到自己的 skill 库上；使用记录不含提示词或文件内容，隐私面也干净。限制：需要一套可重复的隔离评测环境和足够的测试提示词，成本主要在评测集建设。"),
 "note":"评测在隔离环境运行，不在开发者笔记本上，以暴露本地路径、缓存文档、系统工具带来的隐性依赖；技能开发者能看到成本、延迟、错误等指标，使用记录不含提示词和文件内容。"},
{"title":"Kyverno 用「自动化优先、AI 其次」应对维护者疲劳：333 个开放 PR 里 133 个被标为可评审，AI agent 关进 OpenShell 沙箱","url":kyv,"source":"CNCF Blog",
 "summary":"Kyverno 有 333 个开放 PR 和 534 个开放 issue，维护者要反复判断「PR 是否就绪、是否重复、合并顺序」。他们分三层处理：第 0 层是 CodeRabbit、Copilot 评审加 AGENTS.md；第 1 层是不用模型、不带密钥的 GitHub Actions，给 PR 自动打 ready-for-review、needs-author-action、merge-conflicts、stale 等标签，同样的提示评论已发过 815 次；第 2 层是 Kyverno Assistant，先确定性地算出项目完整上下文再交给模型，并整体运行在 CNCF 项目 OpenShell 沙箱里。issue 侧 519/534 已归入五个评审队列，新 issue 由 12 月 1 日上线的 GitHub Agentic Workflow 分流。",
 "detail":D("分层治理：规则类工作用无模型的 Actions 解决，只有分流用一个受限 agent；确定性脚本先挖出关联 PR、首个包含修复的版本、重复 issue，再让模型做判断；agent 整体放进 OpenShell 沙箱运行。","AI 让提 PR 变便宜，维护者的判断成为瓶颈；同时读取公开 issue 的 agent 可能被一条精心构造的评论带偏，直接跑在维护者机器上又贴着 SSH 密钥、云凭证和有合并权限的 GitHub token。","值得深入。它同时覆盖「AI 落地」和「agent 隔离」两件事，且有具体数字（815 次提示、133/333 可评审、519/534 入队）。限制：文中沙箱部分是机制层面的描述，具体策略与时延开销需要看 kyverno/assistant 与 OpenShell 文档。"),
 "note":"数据来自 CNCF 博客（LFX 导师文章）：Kyverno 为 CNCF 毕业项目；PR 标签与提醒由无模型的可复用 GitHub Actions 完成，issue 分流由 GitHub Agentic Workflow 在 12 月 1 日上线。"}],
"sections":[
{"label":"🤖 AI 板块","categories":[
 cat("🧭 Agent 工具链",[
  {"title":"Orca v1.4.321：可自定义侧栏分区、终端 pane 可跨标签拖拽且保留会话，bot 侧聊天可命令行批量关闭","url":u(ORCA),"source":"Orca Releases","oss":True,
   "summary":"v1.4.320/321 让左侧栏的 Projects、Bots、Threads 分区可显示、隐藏和调整大小，终端 pane（包括标签里唯一的 pane）可拖到同一工作区的其他终端标签，会话、聊天和草稿一起保留。开启 Auto-switch（Beta）后，切换宿主账号时可就地继续被用量限制中断的聊天和终端，并保留 worker 分配。v1.4.321 新增 `orca bot chats close <chat-id>` 一次最多关闭 100 个侧聊天，历史保留且可用 open 重新打开；侧栏的 worker 行会显示 Claude、Codex、Antigravity 等所运行 agent 的图标。此外还有浏览器标签和 HTML 预览的触控板双指缩放，以及 bot 在 Telegram、Discord、飞书/Lark 群里退出会话的能力。",
   "detail":D("多 agent 并行工作台的日常体验迭代：界面分区可配置、终端会话可跨标签迁移，账号切换时能接续被限额打断的会话，bot 侧聊天可批量清理。","同时开多个 agent 会话后侧栏拥挤、会话被限额打断后要手动重来、聊天列表越积越多。","如果已在用 Orca 并开多个 worker，值得升级：账号自动切换接续是实打实的省事功能，但仍标 Beta；Windows ARM64 本次仍停在 1.4.317。")}]),
 cat("🏖️ 沙箱与运行时",[
  {"title":"E2B Python SDK 2.68.1：去掉 packaging 与 wcmatch 依赖，升级 connectrpc 0.14.0","url":u("https://github.com/e2b-dev/E2B/releases/tag/%40e2b%2Fpython-sdk%402.68.1"),"source":"E2B Releases","oss":True,
   "summary":"补丁版本去掉了 packaging（envd 版本检查改用内置的小型 Version）和 wcmatch（模板文件 glob 改用 .dockerignore 匹配器）两个依赖，并把 connectrpc 升到 v0.14.0、protobuf-py 升到 v0.7.0 后重新生成 envd Connect 桩代码。行为变化只有一处：复制源命中被忽略目录时，现在仍会带上被 `!` 规则重新包含的路径。同批发布的 code-interpreter-python 2.11.16 与 acp-python 0.1.5 随之更新依赖。",
   "detail":D("精简 E2B Python SDK 的依赖树，并修正模板构建时 .dockerignore 的取反规则匹配。","依赖越少，嵌入自家 agent 平台时冲突越少；模板 glob 与 Docker 的 .dockerignore 语义不一致会让构建结果出乎意料。","仅在用 E2B Python SDK 构建模板、且依赖 `!` 重新包含规则时需要关注；纯补丁，不涉及隔离机制，不值得深入。")}]),
 cat("🛠️ AI 工程落地",[
  {"title":"Agent 跑通第 1 次只要 40 分钟，跑对第 100 次要过三关：知识时效、权限隔离、失败恢复","url":u("https://www.infoq.cn/article/77M7GGdtXu717JMItGma"),"source":"InfoQ 中文",
   "summary":"文章以 12 月 18 日 AICon 北京站上业务与技术人员 40 分钟用 Amazon Quick 搭出 Agent 的工作坊为引子，指出 demo 碰不到的三个问题。一是第 100 次时资料是否还是最新，例如 HR 改了休假政策、Agent 仍引用旧手册；二是换人提问时是否只看到该看的数据，例如一线销售不应问出只有经理可见的客户记录；三是流程跑到一半出错能否接着跑，例如 CRM 已写入而邮件超时，重跑会产生重复待办。结论是选题阶段就要同时考虑业务价值与可维护性，业务负责定义规则，技术负责基础设施。",
   "detail":D("把 agent 规模化落地的失败点归纳为知识更新、数据权限、流程幂等/可恢复三类，并讨论业务与技术的分工。","demo 阶段容易成功，上线后才暴露知识过期、越权读取和重跑产生副作用。","值得作为落地检查清单读：三类问题具体且贴近企业场景。但文章偏经验归纳，没有给出量化指标，且以 Amazon Quick 为背景。")}]),
 cat("🧩 Agent & Skill",[
  {"title":"NVIDIA/NOCA：面向桌面、浏览器与终端工作流的开源 computer-use agent 与 CLI，运行在隔离的目标机器上","url":u("https://github.com/NVIDIA/NOCA"),"source":"GitHub Trending","oss":True,
   "summary":"NVIDIA Open Computer Agent（NOCA）是一个 computer-use agent 加 CLI，覆盖桌面、浏览器和终端三类工作流，并强调操作发生在隔离的目标机器上，而不是用户本机。",
   "detail":D("通过 CLI 驱动 agent 在隔离的目标机器上完成桌面、浏览器、终端操作。","computer-use agent 直接操作本机的风险高，需要把执行环境与控制端分离。","值得在做 agent 隔离时参考其「控制端与目标机分离」的形态；README 级信息有限，成熟度和指标未知。")},
  {"title":"kalil0321/reverse-api-engineer：把任意网站逆向成带类型的 API 客户端，可配合 Claude Code、Codex、Cursor、OpenCode","url":u("https://github.com/kalil0321/reverse-api-engineer"),"source":"GitHub Trending","oss":True,
   "summary":"项目目标是把任意网站逆向成带类型的 API 客户端，并声明可与 Claude Code、Codex、Cursor 与 OpenCode 配合使用。",
   "detail":D("让编码 agent 分析网站请求并生成带类型的 API 客户端。","没有公开 API 的网站集成需要手工抓包和写客户端。","使用前需确认目标站点的服务条款与授权；仅有项目简介，效果和稳定性未验证。")}]),
 cat("🧠 模型与研究",[
  {"title":"ChatGPT for Financial Services 升级到 GPT-6.3 Astra：金融推理、金融搜索、公司筛选和数据源扩展","url":u("https://openai.com/index/chatgpt-financial-services-updates/"),"source":"OpenAI News",
   "summary":"OpenAI 更新面向金融行业的 ChatGPT，换用 GPT-6.3 Astra，官方列出的改进包括更强的金融推理、更好的金融搜索、公司筛选工具和扩充的金融数据。",
   "detail":D("在 ChatGPT 金融版里提供金融推理、搜索、公司筛选和更多数据。","通用模型在金融研究场景缺少数据源和筛选工具。","官方页未给基准数字；若做金融场景 agent，可对比其数据与筛选能力，暂不必深入。")},
  {"title":"DeepSWE-Pro：227 个任务、94 个仓库、22 种语言，衡量编码 agent 在相互依赖需求下的长程任务","url":u("https://arxiv.org/abs/2612.37611v1"),"source":"arXiv cs.AI",
   "summary":"DeepSWE-Pro 在 DeepSWE 基础上加入以相互依赖需求为中心的仓库级任务，共 227 个原创任务、94 个仓库、22 种语言。研究关注 agent 的满足率如何随工程要求和任务结构变化，以及哪些需求即使通过多数功能检查也仍未满足。",
   "detail":D("提供更难的长程仓库级软件工程基准，并分析未满足的需求类型。","现有基准常在功能检查通过后就判成功，掩盖了相互依赖需求的失败。","评估选型 coding agent 时可参考其任务设计；具体各模型得分摘要未给出。")}]),
 cat("🛡️ 安全与治理",[
  {"title":"Google DeepMind 披露内置安全监督 agent：混合规则与 AI 推理，攻击成功率比纯 AI 监控低 4 倍","url":u("https://deepmind.google/blog/bringing-real-time-security-oversight-to-ai-agents/"),"source":"Google DeepMind",
   "summary":"该安全监督 agent 在自主 agent 行动之前检查多步工作流中的实际动作：常规操作静默放行，检测到的威胁会被自动拦截，发送数据到陌生站点、删除未保存内容等高风险动作会暂停等待批准或直接阻止。官方称对外部开源攻击框架直接攻击时，攻击成功次数比纯 AI 监控少 4 倍，第三方评估里约少 3 倍。它已保护谷歌内部数千万次真实开发者操作，并开始在 Antigravity 的 Auto 模式（先覆盖运行命令和访问链接）与 Gemini 应用的代码执行中向个人用户推出。",
   "detail":D("把规则代码与安全工具和选择性 AI 推理结合，在 agent 动作执行前做检查：放行、拦截或要求批准。","静态规则应付不了开放任务，单独的 AI 监控器自己也可能被注入欺骗。","值得借鉴「规则 + 选择性 AI」的分层思路，尤其是高风险动作转人工批准的设计；数据为厂商自测与第三方评估，且未开源。")},
  {"title":"OpenAI 更新安全案例（safety cases）做法：用于决定训练运行是否启动或暂停","url":u("https://openai.com/index/openai-safety-cases-update/"),"source":"OpenAI News",
   "summary":"OpenAI 说明他们用安全案例来决定启动或暂停一次训练运行，并解释团队如何评估对齐、隔离（containment）和监控三个方面。",
   "detail":D("用结构化的安全论证决定训练是否继续。","前沿训练运行需要明确的停止依据。","偏治理流程，没有可直接落地的技术细节；了解即可。")}]),
 cat("💡 观点与好文",[
  {"title":"Boris Cherny：Claude Code 团队的路线图从 4-6 个月缩到 1 个月，直至放弃长期路线图，近乎 100% 代码由 Claude 写","url":u("https://simonwillison.net/2026/Dec/23/boris-cherny/"),"source":"Simon Willison",
   "summary":"Boris Cherny 称 Claude Code 2025 年 2 月发布时，Claude 只写了 Anthropic 合并代码的个位数百分比；15 个月后超过 80%，现在接近 100%，他本人已一年多没有手写代码。团队第一份路线图用了 4-6 个月完成，后一份 2-3 个月，再后来 1 个月，如今已放弃长期路线图。这是本人自述，未经第三方核实。",
   "detail":D("提供一个 AI 原生团队的自述节奏：代码占比与规划周期的变化。","判断「AI 到底改变了研发流程多少」缺少一手数据点。","可作观点参考；数据为自述，不宜当作行业基准。")}]),
]},
{"label":"☸️ 基础设施板块","categories":[
 cat("☸️ K8s 核心技术",[
  {"title":"Kubernetes v1.38 Alpha：Pod 级 PID 上限 spec.resources.limits.pids，只能收紧、不能超过节点 podPidsLimit","url":u("https://kubernetes.io/blog/2026/12/23/kubernetes-v1-38-per-pod-pid-limits/"),"source":"Kubernetes Blog",
   "summary":"此前只能通过 kubelet 的 podPidsLimit 给节点上所有 Pod 设同一个 PID 上限。v1.38 在开启 PerPodPIDLimit feature gate 后，可在 Pod 上写 spec.resources.limits.pids，kubelet 取 Pod 值与节点值中较小者；例如节点 4096、Pod 512，则 cgroup 的 pids.max 为 512。Pod 请求值高于节点上限时会被截到节点值并产生 PIDLimitCapped 警告事件；pids 只有 limit，不支持 requests。官方以 AI agent 沙箱这类运行不受信代码的 Pod 作为典型受益场景。",
   "detail":D("允许单个 Pod 声明自己的 PID 上限，节点 podPidsLimit 仍是管理员设定的天花板。","一个节点值要么放太松让不可信负载有 fork 炸弹空间，要么收太紧饿死监控、日志、mesh 代理等基础设施 Pod。","对自建 agent 沙箱的集群值得关注：给沙箱 Pod 单独收紧 PID 很实用；但目前是 Alpha，需要手动开 feature gate，不宜上生产。")}]),
]}],
"flash":[
 {"title":"Moonshot 发布 Kimi K3.2 Flash 文档：1M token 上下文、支持工具调用与视觉输入；文档页注明平台尚未开放，需联系销售","url":u("https://platform.kimi.ai/docs/guide/kimi-k3-2-flash-quickstart")},
 {"title":"Boris Cherny 长文《We are entering the software singularity》：把编程分成机器码、高级语言、提示 AI 三个时代，用「摩擦」衡量成本","url":u("https://borischerny.com/ai/2026/12/21/software-singularity.html")},
 {"title":"InfoQ：AI 智能体时代的架构即代码，FINOS CALM 的实践启示","url":u("https://www.infoq.cn/article/INArW2rW1RWsE5JAmUQX?utm_source=rss&utm_medium=article")},
 {"title":"CNCF：Remediating CVEs across the stack，多层 Kubernetes 环境连续出现 CVE 时的识别、测试与补丁落地","url":u("https://www.cncf.io/blog/2026/12/23/remediating-cves-across-the-stack/")}],
"footer":"由 Hermes 自动汇编 · 每日 08:30 更新"}
n=0
for s in b['sections']:
  for c in s['categories']:
    for it in c['items']:
      assert it['title'] and it['summary'] and it.get('detail');n+=1
for h in b['highlights']:assert h['title'] and h['summary'] and h['detail'] and h['note']
print('items',n,'hl',len(b['highlights']),'flash',len(b['flash']))
json.dump(b,open('briefing.json','w'),ensure_ascii=False,indent=1)
