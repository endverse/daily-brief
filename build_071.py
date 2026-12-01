import json
P = json.load(open('processed.json'))
def U(sub):
    for it in P:
        if sub in it['url']:
            return it['url']
    raise SystemExit('URL NOT FOUND: ' + sub)

def item(title, sub, summary, tag, source, detail, oss=False):
    oss = oss or source.startswith("GitHub")
    return {"title": title, "url": U(sub), "summary": summary, "source": source,
            "tag": tag, "oss": oss, "detail": [{"key": k, "value": v} for k, v in detail]}

# ---------------- highlights ----------------
highlights = [
 {"title": "Steve Yegge 亲手关掉多 Agent 工厂：一年 150 万美元账单、单日 300 次合并，最后退回极简 Wheelhouse",
  "url": U('mlLu4wpVJpdb2YYXL84r'),
  "summary": "前 Sourcegraph 工程负责人、架构师 Steve Yegge 在 Software Engineering Daily 复盘了这场「造神到拆庙」。2026 年元旦搭起的并发软件工厂 Gas Town 不追求单个 agent 聪明，而是把需求拆成分子链（Molecules）持久化在 Git 钩子里，实现「非确定性幂等」——agent 崩了，新实例查钩子即可接盘；再用事件循环强制「看到队列有活就开干（GUPP）」，配合终端总线让 agent 管 agent、自动合并冲突。巅峰期一天能向他的线上游戏稳定合并 300 项改动。",
  "note": "成本端：为喂饱 20 多个 24 小时轮询的常驻订阅，最后只剩一个账号有余额，按 API 用量折算一年约 150 万美元，长上下文里问一句「现在几点」约 11 美元。失控端：500 条防 AI 犯错的规则把 agent 团队逼成互相推诿的官僚机构，撤掉规则后又一天倾泻 300 个烂尾功能、被迫连夜回滚。人的端：简单活被 AI 干完后剩下的全是硬骨头，每天高强度对齐八小时要连睡十二小时。下半年他砍掉大部分自动化，退回 Beads 记忆图谱 + Obsidian + tmux 的 Wheelhouse，并专门做了强制 AI 休眠的「燃料停车场」，把机器速度降回人可消化的节奏。",
  "detail": [
   {"key": "能做什么", "value": "用 Git 做 agent 间共享状态（molecules 与钩子），事件循环驱动队列，终端总线做 agent 管 agent 与自动合并；单日 300 次改动合入线上游戏，说明吞吐确实做到了。"},
   {"key": "解决什么痛点", "value": "多 agent 并发的上下文失忆、代码冲突、以及「干完一步就等人批准」的停顿；作者的前提是承认单个 agent 是随时崩的临时工，靠任务工程化流转而非让模型变聪明。"},
   {"key": "值不值得", "value": "机制值得抄、结论值得记：150 万美元/年、20 多个订阅、500 条规则后官僚化，说明「全自动软件工厂」在当前成本结构下不划算；他收敛出的「持久记忆图谱 + 人类节奏」比原方案更接近可落地形态。"}]},
 {"title": "Anthropic 的格密码学结果落地：量子准多项式攻击只打结构化格，CIRG 称 NIST 标准仍安全",
  "url": U('cirg.org'),
  "summary": "11 月 30 日，21 位密码学家志愿组成的 Cryptography Incident Review Group（CIRG）发布对 Anthropic 11 月 16 日提交结果的初步评估。Anthropic 的核心声明是针对某些 module-lattice 问题（含部分 Ring-LWE / Module-LWE 版本）的量子准多项式时间算法，入口是这类标准所用的代数结构；对两类主流格密码的经典攻击没有任何改进，对非结构化格的量子攻击也无进展。CIRG 认为，Anthropic 报告里另有结果反而加强了非结构化格的后量子安全证据。",
  "note": "对 NIST 已标准化的 ML-KEM 与 ML-DSA，该攻击所需算力比已知最优攻击还高出极多（CIRG 直接用了「galactic」），而且依赖大规模量子计算，因此当下没有实用威胁；它的意义是渐近的——若这些标准按某种方式放大，量子安全性的增长速度会比此前认为的慢得多，且攻击很可能在近期被继续改进。针对网传「Claude 攻破 RSA-2048」，Scott Aaronson 与 CIRG 成员均表示没有实用破解证据，量子位也把这场传播归为 Anthropic 工程师转发 CIRG 链接引发的误读。",
  "detail": [
   {"key": "能做什么", "value": "给出针对结构化格（module lattice）的量子准多项式攻击，把渐近复杂度从指数级压到准多项式；同时把「结构化 vs 非结构化」的安全边际差异量化出来。"},
   {"key": "解决什么痛点", "value": "回答「AI 是否已经在拆现代密码」：明确区分理论渐近结果与现网可用攻击，并把代价量化到需要银河级算力 + 尚不存在的容错量子机。"},
   {"key": "值不值得", "value": "PQC 迁移不必因这条结果改计划，但长期选型要知道结构化格的安全增长假设被削弱、非结构化格反而被加强；值得读 CIRG 原文，不值得读「RSA 被破」的二手标题。"}]},
]

def cat(label, items):
    return {"label": label, "title": label, "emoji": label.split()[0], "items": items}

ai_cats = []
ai_cats.append(cat("🧠 模型与研究", [
 item("DMTP：让 MTP 出第一个 token、DFlash 并行补完，长上下文接受长度比 DFlash2 高 35.6%", 'papers/2611.37561',
      "并行块草稿的痛点是严格从左到右验证：首个候选被拒就丢掉整块；原生 MTP 首 token 准，但多步串行延迟高。DMTP 让原生 MTP 提第一个 token，并把它的隐状态以轻量残差注入 DFlash 的 token embedding，再让 DFlash 并行补完剩余块——相当于把整块右移一步，后续 token 更好预测。在 Qwen3.6-27B、Qwen3.6-35B-A3B、Qwen3.8-Next-120B 的短/长上下文基准上，长上下文接受长度比 DFlash2 最多高 35.64%，服务吞吐比 DFlash 高 17.10%–23.75%，多数负载超过原生 MTP，且与现有 MTP/DFlash 优化正交。",
      "推理优化", "Hugging Face",
      [("能做什么", "把「首 token 用 MTP、后续用并行 drafter」拼成一个协作式投机解码框架，用 MTP 隐状态条件化并行草稿。"),
       ("解决什么痛点", "投机解码接受率被首 token 卡住：并行块一拒全丢，纯 MTP 多步又串行。"),
       ("值不值得", "推理侧收益明确且与现网 drafter 正交，关注 vLLM/SGLang 投机解码调优的可以直接跟进；但只在三个 Qwen 模型上验证，工程化要自己补。")]),
 item("PocketRL：单张 RTX 5090 训 7B RLVR，8 小时 4.71 美元，显存降 84%", 'papers/2611.37942',
      "RLVR 的显存开销是后训练的主要瓶颈。PocketRL 用 QR 分解把每层梯度与优化器状态投影到由该层输入激活拟合的小基上（ActGRA），比随机投影保留更多梯度；再用 16 位权重 + 半个字节存舍入误差，避免小更新被抹掉，同一份权重直接用于推理。两项合起来把 7B 的 RL 训练显存降 84%：单卡 RTX 5090 不到 8 小时、4.71 美元训出一个有竞争力的 7B，27B 单步成本比同类代码库低 77% 以上，代码已开源。",
      "训练", "Hugging Face",
      [("能做什么", "低秩梯度/优化器投影 + 带误差位的 16 位权重，在消费级单卡上做 7B/27B 的 RLVR，训练与推理共用权重。"),
       ("解决什么痛点", "RLVR 显存大、成本高，小团队与个人基本做不起 7B 以上的 RL 后训练。"),
       ("值不值得", "想做内部小模型 RL 微调的话这是最低成本入口（一次 4.71 美元）；只在 7B/27B 文本任务上验证，长序列与多模态未覆盖。")]),
 item("让 LLM 写编译器生成权重：97% 的模型字节是语料统计表，perplexity 46.4 低于同参数模型", 'weights-as-code.pages.dev',
      "独立研究者 Youngseong Kim 让前沿 LLM 写一个编译器 P，把 31.8B token 的语料统计编译成 7.96 GiB 稀疏表——占模型存储字节的 97% 以上，全程没有一个梯度步；梯度下降只训上面一个 103M 参数网络。单卡 10B token 预训练后，held-out FineWeb-Edu 词级 perplexity 46.4，比同参数无表模型（52.1）低 11%，按标准参数缩放律约等于把网络放大 1.5 倍。外挂编辑层在 10,000 次 WikiBigEdit 上答对 99.9% 被编辑问题、97.4% 改写问法，98.2% 无关答案不变，每条事实 12 ms 且无需训练；对比之下微调与 LoRA 最多召回 36.3%、perplexity 破千。",
      "架构", "HN 471 分",
      [("能做什么", "「权重空间编程」：LLM 生成建表程序，冻结稀疏表承载语料知识，小网络学推理，知识更新走外挂编辑层。"),
       ("解决什么痛点", "知识更新必须重训/微调、灾难性遗忘、把事实硬塞进参数的低效。"),
       ("值不值得", "概念值得跟踪（知识高频变更场景尤其），但只有 103M 网络与词级指标，离生产 LLM 还很远。")]),
 item("Mistral 开源 Clipstral：1.2B 多模态 embedding，图像/视频/多语言文本同空间", 'mistral.ai/news/mistral-multimodal-embed',
      "Clipstral 是 Mistral 的 1.2B 开放权重多模态 embedding 模型，把图像、视频与多语言文本映射到同一向量空间，官方强调部署快、可自托管。对需要跨模态检索又不想把数据送闭源 API 的团队，这是少数可下载选项。",
      "多模态", "Mistral AI",
      [("能做什么", "统一图像/视频/文本的 embedding，支持本地部署。"),
       ("解决什么痛点", "多模态检索通常要拼 CLIP + 文本 embedding 两套模型，跨模态对齐与运维成本高。"),
       ("值不值得", "1.2B 规模适合自建检索；官方没给检索基准数字，建议先小规模 A/B 再定。")]),
]))

ai_cats.append(cat("🧩 Agent & Skill", [
 item("华为 openJiuwen Hyper-Agent：Agent 不再绑 Session，会话降级为调度资源", 'RAa7xcRsVBzcQhxEMIVi',
      "Hyper-Agent 的取舍是：Agent 是长期承接工作的主体，Session 变成底层调度资源，由系统负责会话分配、并发调度与上下文接续。SwarmEngine 支持单专家、专家团或多支专家团接力，进展用群聊、任务卡片与成果看板管理；同一个 Agent 可接入飞书、钉钉等 IM，在不同群里接需求并在授权范围内共享信息。InfoQ 的实测虚构了一家 AI 公司办 60 人线下沙龙，把技术洞察、策划审校、PPT 生产三个专家团结进一个项目群，一次性给全背景让系统自己排依赖，最终产出 V1.0 的 HTML 策划案。",
      "Agent 架构", "InfoQ 中国",
      [("能做什么", "跨 session、跨 IM 维护同一任务上下文，多专家团接力与群聊内协作，交付物用卡片与看板追踪。"),
       ("解决什么痛点", "办公场景跨飞书/钉钉/企微，人在平台之间当「上下文搬运工」，每开一个新会话都要重讲背景。"),
       ("值不值得", "「Agent 与 Session 解耦」这个判断和你们多用户沙箱 agent 的痛点直接对应，值得对照；但实测是厂商主导的 Demo，缺并发上限与失败率数据。")]),
 item("app-store-compliance：把 128 条审核拒绝模式做成 skill，提审前自检", 'github.com/mjmirza/app-store-compliance',
      "这个开源 skill 把 App Store 与 Google Play 常见的 128 种拒绝原因、隐私清单（privacy manifest）与 Data safety 检查整理成提交前 guard，让编码 agent 在提审前按清单核对自己的工程。本质是把「上架被拒」的经验固化成可复用检查项。",
      "Skill", "GitHub Trending",
      [("能做什么", "128 条拒绝模式 + 隐私清单/Data safety 校验，作为 agent skill 在提交前跑一遍。"),
       ("解决什么痛点", "上架被拒的原因散落在审核指南与踩坑帖里，只能靠人记。"),
       ("值不值得", "移动端团队可以直接试；规则是静态清单，覆盖不到新政策与业务逻辑错误。")]),
]))

ai_cats.append(cat("🧭 Agent 工具链", [
 item("Claude Code v2.1.333：mod API 铺开，/code-review 读仓库 REVIEW.md，workflow 可单停一个 agent", 'claude-code/releases/tag/v2.1.333',
      "v2.1.333 把「mod」（插件）能力大幅铺开：mod 可以画 UI（ui.render）、注册工具并声明 read-only / concurrency-safe / destructive / runs-code 等 traits、读写文件带 compare-and-set（fs.stat 返回 version，write/remove 可传 ifVersion）、用 session.load 在轮次之间 resume/clear/branch/rewind，还能读项目里别的已保存会话。日常使用侧：/code-review 现在跟随仓库默认分支根的 REVIEW.md；一个 workflow 里可以只停掉正在跑的某个 agent、其余继续；gateway 在用户触达 spend limit 时返回 429 并带 error_code: spend_limit_reached。mod 还能把自己的记录以 claude_code.plugin_event 写进 OTel。",
      "Release", "GitHub Releases",
      [("能做什么", "插件拿到接近一等公民的能力：UI 渲染点、会话读写与状态事件、工具注册与权限语义、文件与 KV 的乐观并发控制、HTTP 流式读取。"),
       ("解决什么痛点", "以前扩展只能靠 hook 旁路，做不了可恢复会话状态、并发安全写和自定义审批 UI，插件与宿主边界模糊。"),
       ("值不值得", "在 Claude Code 上做内部封装、审计或权限网关的团队，这批 API 是分水岭；纯使用者只需关心 REVIEW.md 与单 agent 停止两个功能。")]),
 item("Orca v1.4.283：桌面端按需加载降内存，PR 评审页重排，bots 重启后保留工具", 'orca/releases/tag/v1.4.283',
      "这一版主要是做减法：桌面端改为按需加载组件，减少终端回滚缓存与非活跃 worktree 的内存占用；PR 页面换成紧凑头部 + 文件工具栏 + 状态条，给 diff 留空间；bot 聊天在 Orca 重启或升级后保留工具，Needs you 把问题与回答收进一个面板。手机端可以 Edit computer 更新配对电脑能访问的服务器，也能搜索 provider 账号列表。发布说明还写明：按 Antigravity 团队的要求，移除了 Antigravity 用量检查。",
      "Release", "GitHub Releases",
      [("能做什么", "多 agent 编排桌面端（PR 评审、bot 群聊、多机配对）的内存与交互优化，bots 有了跨重启的工具状态。"),
       ("解决什么痛点", "多开 agent/worktree 后桌面内存膨胀、PR diff 被头部挤占、bot 重启丢工具配置。"),
       ("值不值得", "版本级迭代，但「bots 保留工具」意味着 bot 可以当常驻同事用；在意 Antigravity 账号风控的，也值得注意它按对方要求移除了用量检查。")]),
 item("OpenCode v2.4.3：Desktop 加 Automations 面板，Code Mode 里可调 agent() 与 llm()", 'opencode/releases/tag/v2.4.3',
      "Desktop 新增 Automations 视图：集中查看各服务器上的定时与事件驱动自动化、它们唤醒哪个会话，并可暂停/恢复/删除；同时加 11 套主题，并按 WCAG 2.2 校准全部 35 套主题的对比度。Core 侧，Code Mode 在 codemode_agents 开关后可调用 agent() 与 llm()（支持可选 JSON Schema 输出），Windows 机器 worker 在 machines 开关后可用；从 MCP 加载 skill 时按版本弹审批。另有 Claude Agent 子 agent 空闲即停、请求体 gzip、TUI 的 /find 会话内搜索（实验）。",
      "Release", "GitHub Releases",
      [("能做什么", "把「定时/事件触发 agent」做进桌面端，并把 agent 与模型调用变成 Code Mode 内的原语（带结构输出）。"),
       ("解决什么痛点", "自动化散在 cron 与脚本里、看不到哪个会话被唤醒；Code Mode 想复用子 agent 得绕路。"),
       ("值不值得", "自建 agent 编排的人可以评估；两个关键能力仍在 flag 后，属于提前看的阶段。")]),
]))

ai_cats.append(cat("🏖️ 沙箱与运行时", [
 item("E2B 2.67：暂停沙箱可设保留期，回环端口可按需不暴露", 'e2b-dev/E2B/releases/tag/e2b%402.67.0',
      "e2b 2.67 加了两项都直接对着生产问题的能力。一是 lifecycle.pausedRetentionMs：沙箱暂停后最多保留多久，超时未使用即删除；创建时可设，之后可用 setPausedRetention() 修改（对已暂停的沙箱也生效），sandbox info 与列表会返回 pausedExpiresAt。二是 exposeLocalhostPorts（Python 为 expose_localhost_ports）：设为 false 时，只监听 127.0.0.1 / localhost / ::1 的服务不再能通过沙箱 URL 访问，监听所有接口的服务不受影响，需要 envd 0.12.0 以上构建的模板。",
      "沙箱", "GitHub Releases",
      [("能做什么", "给暂停态加 TTL 与过期时间字段；把只该本机访问的服务从公网沙箱 URL 上摘掉。"),
       ("解决什么痛点", "暂停的沙箱永久保留、白占存储与配额；沙箱 URL 把调试端口暴露到外部。"),
       ("值不值得", "对用 E2B 做多租户 agent 执行的人是刚需级小改动，可以替掉自建清理 Job；注意到期即删，恢复路径要能接受 404。")]),
]))

ai_cats.append(cat("🛠️ AI 工程落地", [
 item("Snowflake Chartify：把 15 条图表规则交给 Agent，再单独校验「真正画出来的图」", 'Xaz0JDCXJEyAdoCu2ahF',
      "作者把多年做图经验、五本可视化书与一篇设计论文提炼成 15 条规则，做成 Snowflake Cortex Agent 驱动的 Streamlit 应用 Chartify：Agent 查 Snowflake 数据，按规则选图型、排序与配色，并调用工具自查，失败还有一次修改机会。最有价值的教训来自一次「Agent 完全做对」——它建议按营收降序排列，但渲染代码按字母序画了出来，说明校验必须覆盖应用实际交给渲染器的配置，而不只是 Agent 的推荐。应用因此加了 Evaluation 选项卡，直接检查渲染结果。",
      "Case Study", "InfoQ 中国",
      [("能做什么", "规则化图表决策 + 数据驱动自检 + 渲染结果校验，形成「推荐—验证—渲染」闭环。"),
       ("解决什么痛点", "AI 生成的图表常常「代码能跑但图没用」，决策质量无法验收。"),
       ("值不值得", "「规则当判据 + 校验最终产物」这套模式能平移到报告、PPT、配置等生成式交付；代码开源可跑。")]),
 item("Google Cloud：给 ADK 的 NL2SQL 数据 agent 设计自定义评估指标", 'designing-custom-evaluation-metrics-in-adk',
      "企业 NL2SQL 从单次查询翻译演进成自主数据 agent 后，ADK 内置指标不够用：既要看 SQL 能否执行、结果是否正确，也要看多轮里有没有选对表、有没有遵守业务口径。文章给出在 ADK 里实现自定义 metric 的结构，以及在 CI 里做回归的做法。",
      "评测", "Google Cloud",
      [("能做什么", "在 ADK 里写自定义 evaluator，把「结果对不对」「口径对不对」「多轮工具选择」拆成可回归的指标。"),
       ("解决什么痛点", "NL2SQL agent 的失败多是语义与口径错误而非语法错误，通用指标测不出来。"),
       ("值不值得", "做企业数据 agent 的可以参考它的指标拆法；文章偏框架说明，阈值要自己定。")]),
]))

ai_cats.append(cat("📜 平台政策与风控", [
 item("Antigravity 配额争议：自定义 Agent 耗配额 4 倍是「有意设计」，账号误封靠舆论恢复", 'vVGey0MX14ae87Yev4Pk',
      "开发者 mascarenhas 在 Antigravity CLI 仓库提 Issue #1890：升级到 1.5.17 后，自定义 Agent 的五小时与每周配额消耗是 1.5.16 的 4 倍，默认 Agent 不变。他用一行指令、不挂任何工具的自定义 Agent 做对照，按 API 等值成本折算：旧版约 6 美元对应 1 个百分点配额，新版约 1.5 美元就吃掉同样配额。项目协作者回复「This is intentional, not a regression」——自定义 Agent、插件 Agent 及其子 Agent 按更高权重计费，建议改用 AGENTS.md / GEMINI.md / Skills；Issue 随后被关闭，收到 547 个点踩。同期另一名开发者整个 Google 账号被停用、引发数百万次围观，最终账号恢复，Google 承认是风控误判。",
      "配额", "InfoQ 中国",
      [("能做什么", "揭示 AI 编程工具把同一份 token 按「调用来源」差别定价，以及账号误判的申诉现实路径（舆论压力）。"),
       ("解决什么痛点", "用户无法预估配额消耗与账号可用性，成本与准入都不可控。"),
       ("值不值得", "给团队采购/分配 AI 编程额度的人应当知道：把自定义 Agent 换成 AGENTS.md/Skills 可省 4 倍配额；同时别把关键流程押在单一账号上。")]),
]))

ai_cats.append(cat("📊 产品与商业", [
 item("中国电信天翼云与无问芯穹合资公司揭牌，主打国产推理引擎", 'qbitai.com/2026/11/513872.html',
      "双方成立合资公司，以国产推理引擎为底座做国产化推理服务，瞄准政企与国产算力适配场景。目前只有揭牌信息，没有性能与客户数据。",
      "国产算力", "量子位",
      [("能做什么", "把国产芯片 + 国产推理引擎打包成推理服务对外提供。"),
       ("解决什么痛点", "国产卡生态碎片化，推理栈适配与调优成本高。"),
       ("值不值得", "关注国产算力落地的可以留意，现在信息量还不足以判断。")]),
]))

ai_cats.append(cat("💡 观点与好文", [
 item("Dario Amodei《We Must Pace the Frontier, Part 2》：风险大小是可选择的，不是掷骰子", 'darioamodei.com/post/we-must-pace-the-frontier-part-2',
      "文章延续他 2016 年以来的判断：AI 的风险取决于构建者的选择与治理它的社会，而不是一个固定的随机灾难概率；因此主张主动控制前沿的推进节奏，并给出对应的政策与行业自律路径。HN 讨论 337 分、665 条评论。",
      "观点", "Dario Amodei",
      [("能做什么", "把「AI 风险 = 固定概率」换成「风险 = 设计与治理的函数」，据此论证放慢与协调前沿推进。"),
       ("解决什么痛点", "公共讨论常在末日论与加速论之间摆，缺少可操作的中间框架。"),
       ("值不值得", "读它是为了理解 Anthropic 的政策动作与 IPO 后的立场；技术细节少，观点密度高。")]),
 item("Simon Willison：code-driven 插图比图像模型出的图更好用", 'simonwillison.net/2026/Nov/28/code-driven-ai-illustrations',
      "他指出 2026 下半年前沿模型在视觉推理与「设计」上明显变强：让文本模型直接写 SVG / HTML / 3D 代码出图，比图像模型更实用——因为产物是代码，可以继续精确编辑，不用跟「文本进、图像出」的随机性较劲。文中用 Gemini 4 Neon 做了一张 1970 年代风格的海报，并记录了反复迭代的过程。",
      "观点", "Simon Willison",
      [("能做什么", "用代码而不是像素表达视觉产物，得到可编辑、可 diff、可复用的图。"),
       ("解决什么痛点", "图像模型改一处要整张重生成，风格漂移且不可控。"),
       ("值不值得", "做文档、架构图、宣传物料的人可以立刻用；复杂写实图仍不如专用图像模型。")]),
]))

infra_cats = []
infra_cats.append(cat("🤖☸️ K8s × AI", [
 item("GKE 上的 agent 治理：每个 agent 一个身份，策略按名字写而不是按 Pod IP", 'govern-ai-agents-for-gke-with-agent-gateway',
      "Google 把 Gemini 平台的 agent 治理落到 GKE：每个打了标签的 agent 通过 Agent Identity 拿到独立身份并自动注册进 Agent Registry，策略可按 agent、MCP server、tool 的名字来写，而不是按 Pod IP。治理分三段——集群外客户端访问（ingress，preview）、agent 出集群访问（egress，preview）、集群内东西向（gated preview），都由 Agent Gateway 执行，基于 GKE ambient networking 无 sidecar 抓流量，并用基于 Pod 身份的 mTLS 加密。Model Armor 检查 prompt、响应与工具载荷（提示注入、数据外泄），也支持接自有策略引擎；被治理的请求带 agent 上下文入日志，并生成指标与 trace。",
      "Agent 治理", "Google Cloud",
      [("能做什么", "agent 级身份 + 注册表 + 内容策略 + 无 sidecar 的南北向与东西向网关，把「谁能调哪个 agent、哪个 agent 能调哪个 tool」变成可声明策略。"),
       ("解决什么痛点", "L3/L4 策略分不清一次工具调用是读还是删；agent 在运行时才决定调什么，部署期锁不住。"),
       ("值不值得", "这是多租户 agent 平台最缺的一层，和你们在评估的沙箱/网关互补；但 ingress/egress 仍是 preview、东西向 gated，且绑定 GKE 与 Gemini 平台。")]),
 item("CNCF：把 Falco 告警变成 GitLab MR——AI agent + Kyverno 的运行时修复闭环", 'from-runtime-alert-to-merge-request',
      "方案用 Falco 捕 syscall 与 K8s 审计事件，AI agent 读告警并补上工作负载上下文（哪个 workload、怎么部署、这行为是否正常），定位到让它得以发生的那份配置；修复不是改正在跑的 Pod，而是写成 Kyverno 策略 + 加固后的 manifest，由确定性工具在活集群上验证，最后以 GitLab MR 交人审。合并后 Kyverno 准入控制会拦住同类配置再次上线。作者明确反对全自动应用修复（误解风险与可解释性不足），坚持 human-in-the-loop；机器与人的每一步决策都留在 Git 与数据库里，便于 NIS2 / DORA 合规。",
      "运行时安全", "CNCF Blog",
      [("能做什么", "告警 → 上下文 → 根因配置 → policy 与 manifest → 验证 → MR 的流水线，把一次性修补变成可复用策略。"),
       ("解决什么痛点", "运行时告警排队、修 Pod 不修配置导致复发、修复游离在 GitOps 流程之外。"),
       ("值不值得", "和「agent 接 K8s 的安全边界」高度相关，且给出了清晰权限划分（AI 分析、确定性工具验证、人批准）；可以在现有 GitLab/Argo 流程里试点。")]),
 item("Ray on GKE 可观测性：K8s 事件进 Ray Dashboard，TPU 上按需抓 XLA trace", 'ray-on-gke-observability',
      "Google 与 Anyscale、社区一起补了四块：Ray Dashboard 里直接看 Pod 调度、驱逐与 OOM kill；节点与 GPU 硬件故障自动转发到受影响的 Ray 集群；在 Cloud TPU 上对运行中的 Ray worker 按需做 JAX profiling，并在托管 XProf 里看 XLA trace；默认输出结构化 Ray 日志。目标是 RayActorError 这类故障能一次判断是代码、Pod 还是卡的问题。",
      "可观测性", "Google Cloud",
      [("能做什么", "把 K8s 平台事件与硬件故障接进 Ray 的观测面，并打通 TPU profiling。"),
       ("解决什么痛点", "排障要在 Ray Dashboard、kubectl、Cloud Logging 之间来回切。"),
       ("值不值得", "在 GKE 上跑 Ray 的团队直接受益；自建 K8s 可参考它的事件桥接设计。")]),
]))

infra_cats.append(cat("☸️ K8s 核心技术", [
 item("2500 台测试 VM 从 vSphere 迁到 KubeVirt：靠 KubeVirtBMC 保住每个 IPMI 端点", 'leaving-vsphere-behind',
      "一个约 10 个团队自有 vSphere 集群（约 300 台主机、约 2500 台测试 VM）在 vSphere 转订阅制后，把测试实验室整体重建在 K8s 上：KubeVirt 跑 VM、Metal3 走 IPMI 供给、cert-manager 与 Helm 管证书与安装、Forklift 负责搬 VM。最容易漏的是出带外管理：原来 VirtualBMC 把 IPMI 翻译成 vCenter 操作，只迁 VM 会让每个 BareMetalHost 失去 BMC 端点；KubeVirtBMC 为每台 VM 生成虚拟 BMC（IPMI lanplus，也支持 Redfish），于是可以按批切割、原地迁移，BMC 的创建与生命周期也进了声明式模型。",
      "虚拟化", "CNCF Blog",
      [("能做什么", "用 KubeVirt + KubeVirtBMC + Metal3 + Forklift 复刻 vSphere 的「IPMI 管 VM」体验，测试流程不用改。"),
       ("解决什么痛点", "虚拟化订阅涨价；以及 VM 迁移最容易漏掉的带外管理链路断裂。"),
       ("值不值得", "评估 vSphere 替代或自建测试云的一手案例（2500 VM 规模）；但作者匿名，无性能与故障数据。")]),
]))

flash = [
 {"title": "microsandbox v0.8.4：msb load 支持 --materialize，修多架构 digest 与快照清理", "url": U('microsandbox/releases/tag/v0.8.4')},
 {"title": "物原科技 TensorOrbit：10 秒生成物理世界模拟器，给具身智能做自进化训练场", "url": U('qbitai.com/2026/11/513865')},
 {"title": "Simon Willison 写了个 Week Progress：把 Claude Code 的百分比配额换算成周节奏", "url": U('simonwillison.net/2026/Nov/30/week-progress')},
 {"title": "范式智能开源 Phai-A1 / Phai-M1，权重上 Hugging Face 与 ModelScope", "url": U('qbitai.com/2026/11/513820')},
]

brief = {
 "brand": "AI & 基础设施早报",
 "date_label": "2026 年 12 月 1 日 · 星期二",
 "issue": 71,
 "kicker": "DAILY",
 "hint": "👆 点击任意条目<b>摘要区域</b>，展开「值不值得深入」的三维判断；再次点击收起",
 "lead": "今天的主线是「成本与边界」。Steve Yegge 用一年 150 万美元的账单亲手关掉自己造的多 Agent 工厂，把「任务工程化」的价值和「全自动」的天花板同时摆上桌；Anthropic 的格密码学结果由 CIRG 给出正式评估，量子准多项式攻击打在结构化格上、对 NIST 标准暂无实用威胁。工具链三连更（Claude Code 的 mod API、Orca 减内存、OpenCode 加 Automations），沙箱侧 E2B 终于给暂停实例加了保留期，正好对着「沙箱常驻烧钱」。",
 "highlights": highlights,
 "sections": [
   {"label": "🤖 AI 板块", "categories": ai_cats},
   {"label": "☸️ 基础设施板块", "categories": infra_cats},
 ],
 "flash": flash,
 "footer": "由 Hermes 自动汇编 · 每日 08:30 更新",
}

json.dump(brief, open('briefing.json', 'w'), ensure_ascii=False, indent=1)

# assertions
n = 0
for h in brief['highlights']:
    assert h['title'] and h['summary'] and h['url'], h
    n += 1
for s in brief['sections']:
    for c in s['categories']:
        assert c['title'] and c['emoji']
        for it in c['items']:
            assert it['title'] and it['summary'] and it['url'], it
            assert len(it['detail']) == 3, it['title']
            n += 1
print('items', n, 'flash', len(brief['flash']))
print('urls ok:', all(any(it['url'] == p['url'] for p in P) for h in brief['highlights'] for it in [h]))
