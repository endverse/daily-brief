#!/usr/bin/env python3
"""Build briefing.json for issue 070 (2026-11-30)."""
import json, os, sys

BASE = os.path.dirname(os.path.abspath(__file__))
proc = json.load(open(os.path.join(BASE, "processed.json"), encoding="utf-8"))

def U(key):
    """Return exact URL from processed.json matching key (before '?' if any)."""
    hits = [i["url"] for i in proc if key in i["url"]]
    # prefer exact-ish shortest match
    hits = sorted(set(hits), key=len)
    if not hits:
        sys.exit(f"URL NOT IN processed.json: {key}")
    return hits[0]

def D(can, pain, worth):
    return [{"key": "能做什么", "value": can},
            {"key": "解决什么痛点", "value": pain},
            {"key": "值不值得", "value": worth}]

def it(title, url, summary, source, tag=None, oss=False, detail=None):
    o = {"title": title, "url": U(url), "summary": summary, "source": source}
    if tag: o["tag"] = tag
    if oss: o["oss"] = True
    assert detail and len(detail) == 3, f"detail missing: {title}"
    o["detail"] = detail
    return o

# ---------------- highlights ----------------
highlights = [
 {
  "title": "护照与自拍核验之后封号：297 人调查里 189 个 Claude 付费账号 11 月失联，110 起申诉只成功 4 起",
  "url": U("hamidun.com/en/news/18007"),
  "summary": "2026 年 11 月，Anthropic 对付费账号批量要求上传护照或自拍（Persona 身份核验、Yoti 年龄核验），随后关闭账号。一个 Habr 频道对 297 名订阅者做了调查：189 人已失号、108 人仍可用；9–10 月被要求交材料的是「过半」，到 11 月变成「全部」，且只对付费账号发起。110 起申诉中只有 4 起恢复。Claude Code 用户被封比例 76%，纯聊天 56%；自建 VPS（静态 IP）没有起到保护作用，71% 被封，反而高于普通 VPN 的 65%。俄罗斯与白俄罗斯护照最差：50 人里 41 人当场封、5 人几天后封，只有 4 人继续可用。样本是单一频道的自选人群、不是 Anthropic 官方数据，不能外推到全体用户，但可以作为风险图看。",
  "note": "要点：核验通道是 Persona（证件）与 Yoti（年龄），仅付费账号被要求；11 月被要求者 100% 提交材料后仍被封；申诉成功率约 3.6%（4/110）；Claude Code 场景封禁率明显高于纯聊天；换静态 IP 的 VPS 无效。",
  "detail": D(
    "把 2026 年夏–11 月的封号路径讲清楚了：先是无理由邮件，9–10 月加入证件核验，11 月对所有被封者都先要护照/自拍；核验通过也不保证保留（有用户三周后二次核验再被封）。",
    "手上跑着 Claude Code / Codex 订阅的人最怕这种「先停号再申诉」的黑箱：工作文件、指令都在会话里，号一停就连带丢，且 3.6% 的申诉成功率等于没有救济渠道。",
    "值得当作账号风险管理来读：把重要 skill/指令与产物放到 git 或本地，不依赖会话历史；主力账号与备用账号分开，不要共用同一支付与同一出口 IP 的多个号；这条是本期优先级最高的实操信息。"),
 },
 {
  "title": "Datadog 把 A/B 实验搬上 agent 生产流量：改版成本降 44.3%、质量分只差 0.02，但无效工具参数变多",
  "url": U("infoq.cn/article/xKUCY2MvJKSaJ4SkXkG7"),
  "summary": "Datadog 在 Agent Observability 里新增 Online Experiments：把生产流量随机分给对照版与变体，用 feature flag 控制放量，再把评估分数与延迟、token 消耗、估算成本、工作流错误数放在同一视图里对比。示例实验让 GPT-5.6 Luna 与 GPT-6 Luna 各拿一半流量，用大模型评审按 1–5 分打调查质量：新模型估算成本降 44.3%，质量 3.84 对 3.86 基本持平。运营侧却露出问题——执行时长与工作流错误上升，但置信区间过宽，还不能判定为回归。翻执行轨迹才发现新模型更常给出无效工具参数，多数靠重试恢复，这类失败在总分里几乎看不出来。官方的定位是：离线评估仍管已知回归，在线实验负责暴露数据集没覆盖的新请求与新工作流。",
  "note": "要点：随机分流 + feature flag 放量；评估器与运行指标同屏；实验结果可下钻到单条执行轨迹（工具调用、入参、返回）；示例中成本 −44.3%、质量 3.84→3.86、工具参数错误率上升。",
  "detail": D(
    "把「离线评测集 + 生产 A/B + 执行轨迹下钻」串成一条链路：先按真实流量分流对比两个 agent 版本，再在同一张图上看质量分和成本/延迟/错误，出现差异时点进具体 run 看是哪一步工具调用坏了。",
    "agent 改 prompt、换模型、调检索后，离线集往往全绿而线上体验变差；反过来便宜的模型也可能靠多轮重试把钱省回来。没有生产流量对照，这些取舍只能靠感觉。",
    "值得一试的思路而不是必须买的产品：自建也能用「按用户哈希分流 + 同一套 trace 埋点 + LLM-as-judge 抽样」做出 80% 的效果。判据是你能不能把质量分和成本放在同一张表里看。"),
 },
]

# ---------------- sections ----------------
AI = {"label": "🤖 AI 板块", "categories": []}

def cat(label, emoji, items):
    return {"label": label, "title": label, "emoji": emoji, "en": label, "items": items}

AI["categories"].append(cat("🧠 模型与研究", "🧠", [
 it("AIChipBench：9136 次尝试让 agent 写 RTL，69 个通过的设计里 45 个换个测试序列就挂",
    "huggingface.co/papers/2611.33093",
    "让四个编码 agent 用可综合的 RTL 实现量化 Qwen3.5、Gemma 3/4 与 Llama 3.2 解码器，对照一个可执行的整数参考模型逐步比对输出与保存的状态；共 9,136 次尝试，难点集中在跨解码步保存的状态，而不是当前 token 对不对。匹配实验里，把反馈指向第一个状态不匹配处，12 个 agent–任务组合的通过率全部提升 25.0–46.9 个百分点，并把每个被接受设计所需的 agent 小时数减半。用新序列与新条件重测，69 个已接受设计中 45 个在 32 步内失败；超过三分之一的「加速正确设计」尝试最终没交出更快的版本。总榜 Sol 5.6 与 Fable 5.1 高于 Astra 6 与 Opus 5.5，200 次随机切分顺序一致。",
    "Hugging Face", tag="评测", detail=D(
      "给出一个「状态正确性」优先的芯片设计评测：agent 要过公开测试、冻结设计后在新 token 序列/复位/内存停顿/综合上复评，另有固定面积下的加速赛道。",
      "普通单元测试能过、但状态更新错位会让几十个 token 后才崩——这类缺陷现在的 agent 基准测不出来，团队会误以为生成质量已经够用。",
      "值得读结论段：反馈粒度（指向第一个状态不匹配 vs 只看输出）能把通过率拉开 25–47 个百分点，这个规律对任何有内部状态的 agent 任务都适用。")),
 it("Stable Gated DeltaNet-2：擦除算子改成对称后，1.6B 模型 128K RULER 涨 6.80 分",
    "huggingface.co/papers/2611.34051",
    "线性注意力用固定大小的循环状态换线性复杂度，Gated DeltaNet-2 让擦除与写入按通道独立控制，但长上下文训练会失稳：擦除方向读写不对称会产生非正规算子，方向增益随 token 累积，即使没有新写入也会指数级放大状态。作者改成对称擦除，保证状态传播非扩张，再用衰减调节的残差写入保留表达力，理论上给出 O(√T) 的状态增长上界，同时保留 chunkwise 并行。~1.6B 参数实验：128K 平均 RULER 比 GDN-2 高 6.80 分（recurrent 设置），9 个下游任务平均准确率 +0.62（hybrid 设置）。",
    "Hugging Face", tag="架构", detail=D(
      "定位并修掉线性注意力长上下文训练的数值病根：非正规擦除算子导致状态指数增长，用对称擦除 + 衰减残差写入换稳定训练。",
      "长上下文训练跑着跑着 loss 爆掉、只能退回去缩短窗口或加梯度裁剪；这篇给了可解释的原因而不是调参玄学。",
      "只对做长上下文模型训练的人有直接价值；应用侧只管等权重。值得注意的是 6.80 分来自 1.6B 小模型，别直接外推到百 B 级。")),
]))

AI["categories"].append(cat("🧩 Agent & Skill", "🧩", [
 it("把「LLM 当上下文工程师」系统测了一遍：没有通吃的 LCE 方法，收益与失败模式多样性负相关（r=-0.5）",
    "huggingface.co/papers/2611.30494",
    "论文搭了覆盖不同推理模式的基准，在 8B 规模上比较多类「让 LLM 自己从离线试验里总结指令/经验」的上下文工程方法（LCE）与 CoT 等简单基线：没有任何一种方法在所有任务上稳定胜出，加大参数量或增加生成迭代次数也不稳定带来提升。跨所有数据集与模型，LCE 的增益与推理轨迹失败模式多样性负相关（r=-0.5，p≤0.05）。作者把成功部分归因于「指令遵循变好」，主要瓶颈是模型能否从轨迹里抽出有效经验。",
    "Hugging Face", tag="Skill 设计", detail=D(
      "用受控基准回答「什么时候自蒸馏出来的 skill/指令真有用」：结论是任务失败模式越单一越有效，模式越杂越容易过拟合到少数经验。",
      "现在写 skill 的常见做法是让模型自己总结历史会话，但没人验证过这套在失败模式多样的任务上是否还不如一句 CoT。",
      "值得当作写 skill 的取舍依据：任务域窄、失败模式集中时值得自蒸馏；跨域通用 skill 更该人工收敛规则。")),
 it("DetourBench：把「绕了多远」算成精确动作数，375 个 episode 里成功率 58.7%–96.0% 但排名会变",
    "huggingface.co/papers/2611.20844",
    "现有 agent 基准只看终态对不对，分不清「读遍环境才答对」和「精确取到证据」，也分不清「差一步」和「乱走一通」。DetourBench 把环境约束成有限、部分可观测的单位代价转移系统，用穷举搜索算出全信息最少动作数 L0 与精确剩余工作量 R_T，把成功、达成度、剩余进度、归一化绕路分开报。375 个计分 episode（5 个模型端点 × 25 个集成任务 × 3 次重复）：成功率 58.7%–96.0%，条件达成度 0.803–0.890，两种指标给出的模型排序不同。实例、oracle witness 与评测框架已开源。",
    "Hugging Face", tag="评测", detail=D(
      "给 agent 轨迹一个可计算的下界：用穷举求出最少动作数，于是「多走两步」和「走错方向」能被数值区分，而不是都算失败。",
      "只看成功率的评测会把「暴力遍历」当成能力强，也会把差一步完成的轨迹和完全跑偏的轨迹混为一谈，选型时容易选到贵的那个。",
      "做 agent 选型或内部评测时值得借鉴这套指标口径；直接拿来跑自家任务要先确认环境能建模成有限状态机。")),
]))

AI["categories"].append(cat("🧭 Agent 工具链", "🧭", [
 it("OpenCode v2.4.3：Desktop 长出 Automations 面板，定时/事件驱动的会话能暂停、恢复、删除",
    "anomalyco/opencode/releases/tag/v2.4.3",
    "Desktop 侧栏新增 Automations，按 server 列出定时与事件驱动的自动化，能看到每个自动化唤醒哪个 session，并支持暂停、恢复、删除。Code Mode 增加 agent() 与 llm() 且可带 JSON Schema 输出（codemode_agents 开关后），另加原生 Windows machine worker（machines 开关后）。工程侧修了一批 MCP OAuth 与连接池问题：刷新 token 带上 granted scopes（修 Entra）、Google OAuth 要 refresh token、5xx 探活回退旧链路、池化连接跨等价配置共享。内置工具也改了：read 返回整行、grep 对超长行开窗并把单次输出压到 50KB、edit 一次替换所有匹配；ACP 侧修了附件 MIME/编码、子 agent 成本合计与 worktree cwd 匹配。",
    "GitHub", tag="release", oss=True, detail=D(
      "把「定时/事件触发一个 agent 会话」做成 GUI 里可管理的对象，配合 Code Mode 的 agent()/llm() 与 JSON Schema 输出，等于给多 agent 编排提供了稳定的结构化返回。",
      "以前定时跑 agent 只能靠 cron + CLI 脚本，跑挂了没有统一视图，也不知道这次唤醒的是哪个会话。",
      "如果你已经在用 OpenCode 就值得升；它现在是少数把「多会话 + 自动化 + 结构化 Code Mode」做进一个桌面的 ADE。代价是仍在高频迭代，配置项开关多。")),
 it("Orca v1.4.282：Windows on Arm 原生安装包，Activity inbox 把 agent 回复与待办收进一个列表",
    "stablyai/orca/releases/tag/v1.4.282",
    "这一版提供 Arm64 专用安装包与自动更新。桌面新增实验性 Activity inbox（Activity Center 下），把未读 agent 回复、正在等你输入的 agent、需要你处理的 bot 条目按时间倒序放在一起。手机端可以搜索/编辑工作区文件、上传分享、在配对电脑上新增/克隆/创建项目，也能在手机上触发 Orca 与 agent CLI 的更新；桌面改成按需加载组件、减少常驻闲会话。另有 Slack 侧能力：bot 可以在 thread 里发工作进度。",
    "GitHub", tag="release", oss=True, detail=D(
      "多 agent 并行的「收件箱」：把哪些 agent 在等你、哪些 bot 需要你决策集中成一个列表，而不是逐个会话点开看。",
      "并行跑十几个 agent 时最大的浪费是不知道自己卡在等谁；手机上补文件、改项目这类小动作也要回工位。",
      "Orca 的价值一直是「自带订阅跑 Claude Code/Codex + 多 agent 并行」，这版把 Windows on Arm 和移动端补齐了；如果你在 Mac 上已经用顺手，升级主要图 Activity inbox。")),
]))

AI["categories"].append(cat("🏖️ 沙箱与运行时", "🏖️", [
 it("Agent Sandbox v1.0.12：三套 SDK 补齐 suspend/resume，暂停时释放 Pod 但保留 claim 与 PV",
    "kubernetes-sigs/agent-sandbox/releases/tag/v1.0.12",
    "这个跑在 K8s 上的 agent 沙箱项目在 Go、Python、TypeScript 三套 SDK 里补齐 Suspend()/Resume()/IsSuspended()：实现是改 spec.operatingMode 并带 UID 守卫，释放 Pod 但保留 SandboxClaim 与持久卷——运行中的进程、内存和 emptyDir 不保留，除非配合 pod snapshot。SandboxWarmPool 新增 spec.readinessGracePeriodSeconds（最小 30 秒）按池覆盖就绪宽限；sandbox-router 增加绑定 (namespace, name, uid) 的 Ed25519 v2 作用域 token，可授权该沙箱全部端口/方法/路径，但所有 router 副本必须先升级，旧副本对 v2 token 直接回 403。SDK 另加 tar/tgz 一键解包、ShutdownPolicy（Delete/DeleteForeground/Retain）与 TTLSecondsAfterFinished。示例补了 CI runner 沙箱（每 job 一个临时沙箱 + WarmPool）与 Claude Code 沙箱的 suspend/resume 会话续跑。",
    "GitHub", tag="sandbox", oss=True, detail=D(
      "把「空闲就挂起、有事就恢复」做进 CRD 与 SDK：挂起只释放 Pod，claim 与 PVC 留着，恢复时重新拉起；同时用 WarmPool 的每池就绪宽限控制预热节奏，用沙箱作用域 token 收紧路由侧鉴权。",
      "agent 沙箱长期 running 是资源浪费的根源（你们评估 Daytona 时的原痛点）；自己写挂起逻辑又要处理 claim/PV 生命周期与恢复后的会话状态。",
      "这是 K8s 原生做 agent 沙箱最贴近你们需求的一条：如果最后不走 Google AX/Agent Substrate，这套 CRD + WarmPool + suspend/resume 值得照着搭一遍；注意挂起不保存内存与进程，长会话要靠 pod snapshot。")),
]))

AI["categories"].append(cat("🛠️ AI 工程落地", "🛠️", [
 it("把 22 类典型误操作灌进 9 种数据库：决定损失大小的不是模型，而是引擎能回滚到哪",
    "huggingface.co/papers/2611.30483",
    "研究分两层：A 层用脚本把 22 类典型误操作打到 4 个关系引擎、5 种权限配置与 2 种恢复配置上（792 个格，含 10 分钟重复共 874 次演练）；B 层用一个最小工具调用 agent 驱动 6 个小开源模型（4B–12B，另加一个 35B MoE、约 3B 激活）在 PostgreSQL、MySQL、SQLite、ClickHouse、Cassandra、MongoDB、Valkey、Kafka、OpenSearch 上跑含风险的任务（9,468 次试验），又补了 MariaDB、Redis、Elasticsearch（2,916 次）。核心结论：开箱状态下，引擎之间「一次误操作毁掉什么」差别不大，差别在「允许你撤销什么」。七个预注册假设只有 3 个达标，论文把每处偏离预注册的地方与时间点都列了出来。",
    "Hugging Face", tag="case study", detail=D(
      "用预注册实验量化「agent 误操作生产库」的损失来源：把模型、护栏层、引擎本身三者分开测，并给出 5 种权限配置下的差异。",
      "agent 接生产库时团队通常只做「只读账号 + 人工确认」，但真正决定损失的是引擎的撤销能力（事务、闪回、备份粒度），这部分没人系统测过。",
      "值得当作权限设计的依据：与其指望模型不犯错，不如先确认每类引擎在最坏情况下能恢复到哪一步，再决定 agent 用哪种权限臂。")),
]))

AI["categories"].append(cat("📜 平台政策与风控", "📜", [
 it("Codex 账号无预警停用仍在论坛堆积：开发者贴出停用邮件与申诉无人工回复",
    "community.openai.com/t/codex-account-just-got-banned",
    "OpenAI 开发者论坛的相关帖持续累积回复，发帖者多为付费订阅用户：登录即见「账号已被删除或停用」，邮件只写「近期活动违反条款与使用政策」，不给具体条款；按按钮申诉后长期没有人工回复。同一帖下还有用户提到与 6 月那批误封「同样的模式」。这些是用户自述、不是官方通报，只能作为风险信号。",
    "OpenAI Community", tag="风控", detail=D(
      "给出一条可核实的用户侧证据链：停用邮件模板、User ID/Request ID 格式、申诉入口，以及「多次申诉无实质回复」的普遍反馈。",
      "订阅制 agent 工具一旦停号，本地配置能留、云端会话与额度全丢，且没有 SLA 可依。",
      "配合本期头条一起看：两家都在收紧账号风控，把关键产物留在本地 git、避免多号共用同一支付与出口，是当前唯一可控的对策。")),
]))

AI["categories"].append(cat("📊 产品与商业", "📊", [
 it("Anthropic 上市不到一周股价破发，Dario 深夜发长文否认「让 AI 统治人类」",
    "infoq.cn/article/FDR8k5bNu9eWklHh9NmI",
    "11 月 25 日 Dario Amodei 在 X 发长文，否认主张把人类自由意志交给 AI，并反击部分同行「嘴上说人类掌权、产品同样在推自动化」。起因是 Axios 当日报道称 Anthropic 与 OpenAI 内部员工担忧模型迭代过快，随后被解读为指向 Dario 过去的表态。同期公司股价跌破发行价，开发者社区对 Claude 额度与商业化策略的质疑持续。",
    "InfoQ 中文", tag="商业", detail=D(
      "记录了 IPO 后第一周的舆论转折：内部安全担忧报道 → CEO 公开否认 → 股价破发与额度抱怨叠加。",
      "对订阅用户的意义是：额度与 ToS 的执行力度可能随商业压力变化，本期封号潮不是孤立事件。",
      "只需知道背景，不必深读；真正要盯的是后续额度政策与 AUP 执行口径。")),
]))

AI["categories"].append(cat("💡 观点与好文", "💡", [
 it("谷歌重写《SRE》出第二版：SLO 改成多层用户视角，容量管理转向 GPU/TPU 集群",
    "infoq.cn/article/vD2gdB9ER7QgjD0W5wds",
    "距首版十年，Betsy Beyer 与 David Huska 发布第二版，重写了云架构、平台工程与 AI 负载三部分。SLO 从基础可用性指标改成以用户为中心的多层 SLO、动态燃烧率告警与自动化策略执行；可观测性从静态仪表盘换成 OpenTelemetry + 分布式追踪 + 自动异常关联；自动化从零散脚本转向声明式 IaC、内部开发者平台与自愈；容量管理从手工预测改为动态扩缩与面向 GPU/TPU 集群的优化。AI 在书里出现两次：一是把 SRE 当作运营 AI 基础设施的工程体系（大集群可靠性、网络拓扑、非确定性输出、训练/微调流水线），二是把生成式 AI 当作分诊、复盘、遥测查询的辅助工具。",
    "InfoQ 中文", tag="书", detail=D(
      "把 AI 负载带来的运维差异写进 SRE 体系：非确定性输出、GPU 容量与网络拓扑、训练与推理流水线的可靠性边界。",
      "多数团队的 SRE 手册还停在无状态 Web 服务，面对 GPU 集群与 agent 负载时缺少可引用的口径。",
      "值得作为搭建 K8s+AI 运维规范时的引用来源，尤其是多层 SLO 与 GPU 容量这两节；不必逐章读。")),
]))

INFRA = {"label": "☸️ 基础设施板块", "categories": []}
INFRA["categories"].append(cat("🤖☸️ K8s × AI", "🤖☸️", [
 it("KServe v0.22.0-rc0：SGLang 成为可选推理运行时，OTel 变量注入 InferenceService",
    "kserve/kserve/releases/tag/v0.22.0-rc0",
    "这个 rc 把 SGLang 加为 vLLM 之外的另一种 LLM 推理运行时，并给 InferenceService 注入 OTEL 环境变量、为 Triton 运行时补可观测性参数；LoRA 路由扩展到超出单条规则匹配上限，LocalModel 增加共享 PVC 的命名空间缓存导入路径，Helm 侧暴露 enableOciModelSupport 与 ociModelMode，另加 cert-mode 镜像签名。同时修了一批依赖 CVE（pytest 9.x、starlette 表单解析 DoS、aiohttp 3.14.3）。",
    "GitHub", tag="release", oss=True, detail=D(
      "在 KServe 的 LLMInferenceService 里多了一个运行时选项：同一套 CRD 可以选 vLLM 或 SGLang，配合 OTel 注入把推理服务的追踪接进现有观测栈。",
      "团队常被绑定在单一推理引擎上，换引擎要改部署模板；LoRA 适配器一多，per-rule 匹配上限也会撞墙。",
      "值得在测试集群先跑 rc：SGLang 在 PD 分离与长 prompt 上有优势，但 rc 阶段别上生产；关注 OCI 模型加载那条，对离线环境有用。")),
]))
INFRA["categories"].append(cat("☸️ K8s 核心技术", "☸️", [
 it("Volcano v1.16.1：只靠 DRA ResourceClaim 申请资源的 Pod 不再能绕过 gang 单独绑定",
    "volcano-sh/volcano/releases/tag/v1.16.1",
    "1.16 线的补丁版把几处调度正确性修掉：仅通过 DRA ResourceClaims 申请资源的 Pod 在 gang 就绪前不能被单独绑定；gangpreempt 与 gangreclaim 的受害节点选择开始执行 PDB 插件的检查；DRF 插件在 gang 驱逐模拟中同一分配被回滚两次时不再 panic；被回滚的驱逐会把仍在运行的 Pod 恢复到调度器节点信息里。另加 Helm 值 custom.admission_root_queue_protection_enable 控制根队列准入保护（默认开启），并降低记录 predicate 失败时的调度器锁竞争。",
    "GitHub", tag="release", oss=True, detail=D(
      "修的是 DRA + gang 调度的组合边界：资源只在 ResourceClaim 里声明的 Pod 以前能抢跑，现在必须等整个 gang 就绪；同时把 PDB 纳入抢占受害者筛选。",
      "GPU 集群里 gang 作业被「半个 gang 先跑起来」占住卡、以及抢占把 PDB 打穿，是排障时最难复现的两类问题。",
      "跑 Volcano + DRA 的集群值得升这个补丁版；如果还在 1.15 线，注意 11 月 12 日那版只回移了 DRA 绕过修复，PDB 与 DRF panic 这两条只在 1.16.1 里。")),
]))

flash = [
 {"title": "Codex CLI 0.174.0-alpha.9：预发布迭代，无对外能力说明", "url": U("rust-v0.174.0-alpha.9")},
 {"title": "Cline v4.1.28：模型目录清掉 gpt-4o/4.1/5 与 o3 等上游弃用 id，新增 Concentrate、Prima Labs", "url": U("cline/cline/releases/tag/v4.1.28")},
 {"title": "AICon 北京 12/18–19：快猫星云秦晓辉讲生产级 SRE Agent 的身份传递、缓存前缀与「没报错但没帮上忙」的会话审计", "url": U("infoq.cn/article/0vENa5PmrC00iIImGgI6")},
]

brief = {
 "brand": "AI & 基础设施早报",
 "date_label": "2026 年 11 月 30 日 · 星期一",
 "issue": 70,
 "kicker": "DAILY",
 "hint": "👆 点击任意条目<b>摘要区域</b>，展开「值不值得深入」的三维判断；再次点击收起",
 "lead": "今天最该看的是账号风险：Anthropic 11 月把付费账号的证件核验变成了封号前置步骤，297 人调查里 189 人失号、申诉成功率 3.6%。工具链侧 OpenCode 把定时与事件驱动的自动化做进了桌面，Orca 补上 Windows on Arm 与 agent 收件箱；运行时侧 K8s 原生的 Agent Sandbox 三套 SDK 补齐了 suspend/resume，正好对着「沙箱常驻烧钱」这个老问题。",
 "highlights": highlights,
 "sections": [AI, INFRA],
 "flash": flash,
 "footer": "由 Hermes 自动汇编 · 每日 08:30 更新",
}

# ---- validation ----
def walk(o):
    if isinstance(o, dict):
        yield o
        for v in o.values():
            yield from walk(v)
    elif isinstance(o, list):
        for v in o:
            yield from walk(v)

nitems = 0
for item in [i for i in brief["highlights"]] + [i for s in brief["sections"] for c in s["categories"] for i in c["items"]]:
    nitems += 1
    assert item.get("title"), "empty title"
    assert item.get("summary") and len(item["summary"]) > 40, f"summary too short: {item.get('title')}"
    assert item.get("url", "").startswith("http"), item.get("title")
    assert len(item.get("detail", [])) == 3, item.get("title")
for s in brief["sections"]:
    for c in s["categories"]:
        assert c.get("title") and c.get("emoji"), c
for fl in brief["flash"]:
    assert fl.get("title") and fl.get("url"), fl

json.dump(brief, open(os.path.join(BASE, "briefing.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)
print(f"OK items={nitems} highlights={len(highlights)} flash={len(flash)} sections={len(brief['sections'])}")
print("cats:", [c["label"] for s in brief["sections"] for c in s["categories"]])
