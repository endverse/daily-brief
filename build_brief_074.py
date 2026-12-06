#!/usr/bin/env python3
# Build briefing.json for issue 074 (2026-12-06). URLs are resolved from processed.json only.
import json

BASE = "/Users/endverse/code/endverse/daily-brief"
PROC = json.load(open(f"{BASE}/processed.json", encoding="utf-8"))
URLS = [p["url"] for p in PROC]


def U(key):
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
        d["detail"] = [{"key": r[0], "value": r[1]} for r in detail]
    return d


# ---------------------------------------------------------------- highlights
highlights = [
    {
        "title": "Google 发布 Agent Compute Engine：把凭据留在沙箱外，空闲微虚拟机挂起等唤醒",
        "url": U("infoq.cn/article/rgfVjeeVZC3SWmwoZyF3"),
        "summary": (
            "谷歌发布托管服务 Agent Compute Engine（ACE），在隔离微虚拟机里运行 AI agent，并带检查点能力可挂起、恢复执行环境。"
            "架构上把凭证、API key 与 OAuth refresh token 全部放在沙箱之外，请求统一由外部 Agent Gateway 认证后按需注入密钥，沙箱内即使被攻破也拿不到可复用的凭据。"
            "底层用写时复制（copy-on-write）共享内存在同一份 OS 模板上跑多个 agent，用快速 checkpoint/restore 暂停空闲 microVM，目标是同时压低空闲成本与恢复时延。"
            "编排 harness（大脑）完整跑在沙箱（双手）之外，只向沙箱派发明确指令并把输出流回，因此每次工具调用都能对上沙箱内预期计算，形成确定性审计轨迹。"
            "谷歌同时开源了 Kubernetes 原生运行时 Agent Substrate，沙箱生命周期独立于底层算力管理，空闲 agent 可挂起保状态再在可用 worker 上恢复；ACE 本身限定在谷歌云。"
            "InfoQ 转述的分析指出：ACE 尚未上线、启动时延/价格/密度都没公布，计划未来几个月进预览，公告里的数字其实都来自 Agent Substrate。"
        ),
        "note": (
            "要点：ACE = microVM 隔离 + 外部网关注入凭据 + 写时复制共享 OS + checkpoint/restore；"
            "harness 与沙箱严格分离以产出可审计轨迹；四类负载覆盖代码执行、交互式浏览 agent、持久化 Linux 工作区、大规模并行评测。"
            "Agent Substrate 是 K8s 原生、可跨集群移植的开源部分，ACE 是谷歌云托管版本；AWS Bedrock AgentCore 与 Azure Foundry Agent Service 是对位产品。"
        ),
        "detail": [
            ("能做什么", "微虚拟机级隔离 + 沙箱外凭据注入 + CoW 共享内存起多个 agent + 空闲挂起/秒级恢复；K8s 原生部分（Agent Substrate）按 actor 管生命周期，可跨集群移植。"),
            ("解决什么痛点", "长跑 agent 平台的三个真问题：沙箱里躺着的长期 token 一旦泄漏就是事故；空闲 agent 一直占着 microVM 烧钱；恢复会话要重建环境导致冷启动。ACE 分别用外置凭证、checkpoint 挂起、持久工作区对应。"),
            ("值不值得", "值得精读架构：与「按会话 actor 多路复用 + 空闲挂起」的沙箱演进方向一致，Agent Substrate 的 suspend/resume 与 actor 生命周期设计可直接对照常驻沙箱方案的资源浪费。限制是 ACE 未上线、无价格与启动数据，且锁定谷歌云。"),
        ],
    },
    {
        "title": "OpenAI 12 月起把 ChatGPT 与 Codex 的额度合并成一份 token 配额",
        "url": U("help.openai.com/en/articles/20001625"),
        "summary": (
            "OpenAI 帮助中心文档（3 天前更新）确认：从 12 月起，Plus、Pro、Business 套餐的用量额度在 ChatGPT 与 Codex 之间共用，计量单位从「消息条数」改成 token。"
            "Instant chat 不占额度，高级模型、长任务、Fast 模式以及 Codex 里的编程工作都计入同一份额度，复杂任务消耗更多。"
            "Settings → Usage 可以看到合并后的剩余额度与重置时间，用尽后可等待重置、升级套餐或购买 credits 继续用。"
            "社区侧的 codex#58530 记录了这次调整的争议：把 reasoning 与执行放在同一条工作流里的用户，会在长任务上更早撞到额度上限。"
        ),
        "note": (
            "要点：12 月起 Plus/Pro/Business 的 ChatGPT 与 Codex 共用一份 token 额度；Instant chat 不计入；"
            "Settings → Usage 显示合并剩余量与重置时间；用尽可等待、升级或买 credits。此前 11 月已先把 Chat 与 Work 界面合并，并向部分 Pro 用户灰度。"
        ),
        "detail": [
            ("能做什么", "把聊天、Codex 本地/云端任务、ChatGPT Work 与部分连接应用纳入同一 token 池，按模型与实际消耗扣减。"),
            ("解决什么痛点", "过去 Codex 与 ChatGPT 各自一套限额，同一份订阅在两处各剩一半、无法互相调剂；合并后额度可跨产品挪用，但也意味着聊天会挤占写代码的额度。"),
            ("值不值得", "对日常用 Codex 跑长任务的团队是实打实的成本变化：先记下 11 月的用量基线，12 月用同样任务对比，再决定要不要加 credits 或拆分账号——注意多账号/共享账号本身是风控重点，不建议用多开规避。"),
        ],
    },
]

# ---------------------------------------------------------------- AI 板块
model_items = [
    item(
        "Qwen4-35B-A3B 开源当天进 vLLM：35B 总参/3B 激活、原生 1M 上下文，单张 B300 出 514 tok/s",
        "vllm.ai/blog/2026-12-04-qwen4-35b-a3b",
        "Qwen4 系列首个开源模型 Qwen4-35B-A3B 发布，vLLM 当天给出 day-0 支持：NVIDIA Blackwell/Hopper、AMD MI350X/MI355X，以及阿里平头哥真武 PPU。"
        "它是多模态 MoE，35B 总参、3B 激活，另有 20B N-gram embedding 与 2B MTP 模块，原生 1M token 上下文。"
        "单张 B300 上 FP8 权重单请求 514 tokens/s（SPEED-Bench 推荐采样），NVIDIA 与 ROCm 各有预置镜像，AMD 侧用 AITER kernel 并在加载时把路由专家量化到 MXFP4。",
        "vLLM Blog",
        oss=True,
        detail=[
            ("能做什么", "35B 总参只激活 3B 的稀疏 MoE + 20B N-gram embedding + 2B MTP 投机解码模块，原生 1M 上下文；day-0 覆盖 NVIDIA/AMD/平头哥三类卡。"),
            ("解决什么痛点", "开源侧一直缺「激活参数小、上下文长、还能在国产卡上跑」的多模态模型；MTP 模块内置意味着投机解码不用另配草稿模型。"),
            ("值不值得", "如果在集群里跑开源多模态，这是当前最省显存的一档；先看 514 tok/s 是单请求单卡数字，多并发要自己压测，AMD 路径依赖 AITER 成熟度。"),
        ],
    ),
    item(
        "Amazon Ergo 1.1T MoE 进 vLLM：55B 激活、1M 上下文，DSpark 让单用户解码近 3 倍",
        "vllm.ai/blog/2026-12-01-amazon-ergo",
        "Amazon Frontier Model Research 的 Ergo 是 1.1T 稀疏 MoE（每 token 激活 55B），262K 词表、1M token 上下文，面向长程推理与 agentic coding。"
        "架构上是 64 层（1 dense + 63 MoE，256 个非门控 ReLU² 专家、top-8 + 1 共享专家）、3:1 滑窗 512 与全局 NoPE 注意力，原生带 5 层 DSpark 投机解码草稿模型。"
        "vLLM day-0 给出 GB300/GB200/B300/单机 8×H200 配方：全局层与草稿层用选择性 FP8 KV cache 让 KV 容量近翻倍；8×B300 上默认 DSpark 把单用户解码提到近 3 倍、并发 256 时聚合吞吐 1.66×，自适应验证可到 1.89×。",
        "vLLM Blog",
        detail=[
            ("能做什么", "1.1T/55B 激活的 MoE 推理栈：自定义 DeepGEMM MegaMoE + Marlin kernel、选择性 FP8 KV cache、--draft-kv-pool 隔离滑窗草稿缓存、day-0 LoRA RL（SkyRL）。"),
            ("解决什么痛点", "超大 MoE 的显存被 KV cache 吃掉、单用户解码慢是通病；选择性 FP8 KV + 原生草稿模型分别打这两个点。"),
            ("值不值得", "硬件门槛很高（GB300/B300 级），对自建推理集群是「官方配方可抄」的参考；单机 8×H200 那档更接近现实，值得看它的并行配置与 KV 量化取舍。"),
        ],
    ),
]

agent_items = [
    item(
        "Datasette Agent：给 SQLite 加一个能画图、能标注数据缺口的分析 agent",
        "simonwillison.net/2026/Dec/5/datasette-agent",
        "Simon Willison 发布 Datasette Agent（Datasette Advent 第 4 天），一个面向 SQLite 数据的 AI 助手，可以探索表结构、跑查询并直接联动 Datasette Charts 出图。"
        "演示里 agent 被要求给图表加注释解释数据中的缺口，说明它不只是生成 SQL，还会把「为什么这里断了」写回可视化。"
        "agent.datasette.io 提供 GitHub 登录的预览实例（登录只为防滥用），可自行试用。",
        "Simon Willison",
        oss=True,
        detail=[
            ("能做什么", "自然语言 → SQL 查询 → 图表 → 图表注释的闭环，跑在 Datasette 的只读 SQLite 之上；预览实例可直接登录试用。"),
            ("解决什么痛点", "轻量数据分析通常卡在「会写 SQL 但不会画图、会画图但不会解释异常」；把三步收进一个 agent，适合临时排查一份 SQLite 数据。"),
            ("值不值得", "如果你常拿 SQLite 做日志/指标快查，这是可用的轻工具；但它是演示级项目，别指望接生产权限体系。"),
        ],
    ),
]

tool_items = [
    item(
        "Claude Code v2.1.336：管理员控制台的 hooks 与状态栏直接下发，Retry Watchdog 可提前结束子 agent 等待",
        "claude-code/releases/tag/v2.1.336",
        "v2.1.336 把 Anthropic 企业管理员控制台里的 hooks 与状态栏配置直接下发到客户端，Bedrock、Mantle、Vertex Agent Platform、Foundry 四类连接都支持自定义 base URL，并新增 IdP 登录 Bedrock 代理的 `/gateway-sign-in/callback` 流程。"
        "无人值守场景补了 `CLAUDE_CODE_RETRY_WATCHDOG_MAX_SUBAGENT_MODEL_LIMIT_WAIT_MS`：额度触顶时子 agent 不再睡到重置，可提前结束等待；`BASH_DEFAULT_BACKGROUND_TIMEOUT_MS` 单独放宽后台 shell 超时，不动前台。"
        "mod API 拿到 `$.process.open`（长驻子进程）与 `view.isScrolledBack`，插件侧新增 `bin/` 目录校验（claude.ai 拒收这类插件，`--strict` 直接失败）。"
        "修了一串生产级卡顿：几千行 diff 的编辑冻结、worktree 会话退出卡 10 分钟、`git status` 极慢时子 agent 与 `/clear` 各等 30 秒、HTTP MCP server 变更通知流不确认导致工具晚 25 秒出现。"
        "上一版 v2.1.335 另加了 `claude mcp add --web`（把远程 MCP 作为 claude.ai connector 加进来，付费计划可用）与 `/claude-api harness-audit`——扫描为旧模型写的 harness 代码（循环上限、子 agent、上下文管理）并以 diff 形式提修改建议。",
        "GitHub Releases",
        detail=[
            ("能做什么", "企业管理员控制台集中下发 hooks/状态栏/base URL，客户端按组织策略生效；新增 retry/watchdog 与后台超时的细粒度环境变量；harness-audit 把「旧模型时代的脚手架」变成可评审的 diff。"),
            ("解决什么痛点", "多团队共用 Claude Code 时，策略靠人肉同步 .claude 配置；长任务在额度边界上会白等几小时；升级模型后旧的循环上限与提醒注入反而拖低效果——这三件都被这版正面处理。"),
            ("值不值得", "值得升级，尤其是有企业控制台或跑无人值守 agent 的团队；先看 `allowedAdminConsoleOrgUUIDs` 与 `forceLoginOrgUUID` 的差别（前者仍允许 API key/token），再决定用哪个锁定组织。"),
        ],
    ),
    item(
        "Orca v1.4.291：实验性自动换号，一个账号额度耗尽自动切下一个",
        "orca/releases/tag/v1.4.291",
        "Orca v1.4.291 在 Experimental 里加入 Account order 与自动切换：勾选后某个 agent 用量耗尽时，Orca 自动挑下一个可用的已保存账号继续跑。"
        "Bot 侧支持把条目转派给别的 bot 或自己，并在条目还有开放 PR、活跃 worker 或等待时禁止关闭；Home Chat 折叠后台更新，只把需要人处理的事顶上来。"
        "性能上减少了终端、daemon、worktree 列表与 git 检查的重复工作，headless chat 在 macOS/Linux 上可以挺过 orcad / orca serve 重启。",
        "GitHub Releases",
        detail=[
            ("能做什么", "多账号按序自动切换 + bot 任务转派 + headless 会话跨重启存活 + 终端/worktree 重复工作削减；另有聊天内回复单条消息、字号到 28px。"),
            ("解决什么痛点", "多 agent 并行时最常见的停摆是某个订阅额度先耗尽，整条流水线等重置；自动换号把这一步变成无感。"),
            ("值不值得", "对同时跑多个订阅的重度用户是刚需功能，但要注意：自动换号只解决「额度」，多账号本身仍在各家 AUP 的风控范围内，别把共享/代充账号混进来。"),
        ],
    ),
    item(
        "opencode v2.4.4：HTTP hook 可直接伪造模型响应，工作区沙箱约束收紧",
        "opencode/releases/tag/v2.4.4",
        "opencode v2.4.4 允许 `session.http.request` 插件 hook 设置 `event.response` 直接回答模型 HTTP 请求，可用来做自定义网关、mock 与请求拦截。"
        "新增 `opencode://session/<id>` 深链与命令面板里按 session ID 跳转，跨 server 也能定位；设置面板可弹成独立窗口并跨窗口实时同步。"
        "安全侧收紧 workspace sandbox confinement 与按 OS 的路径大小写敏感性，并新增 `experimental.tool.auto` / `experimental.permission.save` 托管策略动作。",
        "GitHub Releases",
        detail=[
            ("能做什么", "插件层在 HTTP 边界改写模型请求/响应；会话深链与跨 server 跳转；托管策略可控制自动工具与权限保存。"),
            ("解决什么痛点", "接自建网关或做回归测试时，过去只能改源码；现在 hook 就能拦。多 server 场景下找会话一直靠翻列表，深链解决协作与复现。"),
            ("值不值得", "用 opencode 做二次开发或接内部网关的值得跟；只当日常 CLI 用的，收益主要是沙箱收紧与稳定性修复。"),
        ],
    ),
]

sandbox_items = [
    item(
        "microsandbox 开出 v0.9.0-rc.1：仓库改名后的第一条 0.9 候选线",
        "microsandbox/releases/tag/v0.9.0-rc.1",
        "superradcompany/microsandbox（原 microsandbox/microsandbox）打了 v0.9.0-rc.1 的 tag，是 0.8.4 之后 0.9 线的第一个候选版。"
        "该 tag 在 GitHub 上没有对应的 release 对象（`releases/tags/v0.9.0-rc.1` 返回 404），也没有 release notes，因此具体改了什么目前无法核实。"
        "参照 0.8.x 的节奏，这条线此前一直在做运行时隔离档位与主机文件访问收紧（0.8.2 加可选隔离档位、0.8.3 修 Windows 共享盘 TLS 私钥）。",
        "GitHub Releases",
        oss=True,
        detail=[
            ("能做什么", "0.9 线首个候选 tag，仓库已迁到 superradcompany 命名空间；具体能力要等正式 release notes。"),
            ("解决什么痛点", "microsandbox 的定位是轻量 microVM 沙箱跑 agent，0.8 线在补隔离档位与主机文件访问的安全边界。"),
            ("值不值得", "先不进生产：rc 且无变更说明，等 0.9.0 正式版的 release notes 再评估是否替换现有沙箱方案。"),
        ],
    ),
]

落地_items = [
    item(
        "把不确定的 LLM 装进金融级生产：SAR 报告多 agent 系统的工程做法",
        "infoq.cn/article/HJAvAfamzoHPhfUBc0sN",
        "这篇文章以可疑活动报告（SAR）为例，给出把非确定性 LLM 组件塞进受监管流程的完整设计：多 agent 分工（数据查询规划、数据重排序、报告起草、事实核查）+ 基于案件证据构建的知识图谱做 grounding。"
        "关键约束是「没证据就不写」：数据查询规划 agent 发现所需数据不存在时，必须停止自动化并向人报「上下文不足」，而不是围绕缺口编一份读起来很顺的报告。"
        "LLM 评判器本身也不确定，所以要固定其版本，并配确定性的事实核查工具去校验姓名、日期、金额；模型、提示词、策略、检索配置与审核人操作全部版本化，保证可观测与可回退。"
        "文章明确这是对比传统设计与 AI 设计的示例架构，不对应任何真实金融机构；成本侧给了一个粗算口径——每起案件人力成本 50 美元，可疑活动比例上升时线性放大。"
        "对受监管行业更可复用的一点是「人在回路」的位置：agent 只产出初稿，审核与提交仍由人完成，系统目标写的是吞吐、单案成本与报告缺陷率，而不是「替代人」。",
        "InfoQ 中国",
        detail=[
            ("能做什么", "多 agent + 知识图谱 grounding + 确定性核查工具 + 版本化（模型/提示词/策略/检索）+ HITL 审核的参考架构，含「证据不足即拒答」的硬约束。"),
            ("解决什么痛点", "金融流程里 LLM 的两大风险是编造与不可复现：报告读起来通顺但事实错、同一输入两次结果不同无法审计。这套设计把随机性圈在可控范围内而不是假装消除。"),
            ("值不值得", "值得作为 AI-native 转型的合规范式：先定义「哪些陈述必须有可追溯证据」，再谈 agent 分工；注意文中数字是示例，落地要自己测每案成本与缺陷率。"),
        ],
    ),
    item(
        "杭擎智能把 agent 接进工业机器人：记忆落到数据库，两个场景先跑两个月",
        "infoq.cn/article/gR8h8g0pDgycSMZLE4MJ",
        "杭擎智能（杭州，江苏汇博机器人投资）把 OceanBase 的 PowerContext 与 seekdb 接进机器人系统，探索「Agent 能不能真正用到机器人上」，已经跑了两个多月。"
        "他们的判断是光有上下文窗口扛不住长期记忆：机器人一天产生图像、点云、关节轨迹、任务日志，需要独立存储并且可查询、可校验，哪些技能能复用、哪些坑踩过一次不该再踩，都要能从库里召回。"
        "落地选了两个初级场景——工业分拣与养老巡房，工业侧对稳定性要求 99.99%，明确「不能带着频繁 bug 上线」；具身模型（VLA 出动作、世界模型做预演）仍被认为必要。"
        "架构上让 agent 贯穿感知、规划、控制：把机器人能力编成可执行 pipeline，用执行反馈诊断问题、改代码或逻辑，推理时按需调用 VLA、世界模型或传统机理模型。",
        "InfoQ 中国",
        detail=[
            ("能做什么", "以 PowerContext 做机器人与数据库之间的桥：按规则把经历写入 seekdb（结构化+向量+时序），按技能、执行反馈、上下文维度召回；agent 负责编排 pipeline 并用执行反馈迭代。"),
            ("解决什么痛点", "具身 agent 的瓶颈不在单次推理，而在跨天跨月的经验沉淀；纯上下文窗口成本高且不可校验，落库后才能做「这个技能上次失败过」这类判断。"),
            ("值不值得", "对做 agent 平台的人，这是一份少见的一手落地复盘（含失败边界与 99.99% 的工业约束），可直接对照你们「agent 记忆该放哪」的设计；但它是探索阶段，别当成成熟方案。"),
        ],
    ),
]

policy_items = [
    item(
        "额度合并之后：Codex 用户的用量基线要怎么重记",
        "help.openai.com/en/articles/11369540",
        "OpenAI 的 Using Codex with your ChatGPT plan 文档同步说明：使用共享额度的计划里，Codex、ChatGPT Work、ChatGPT for Excel 与 Workspace Agents 共用同一份额度与 credit 池。"
        "这与 12 月起的 Plus/Pro/Business 合并是同一条政策的两个面：Codex 不再是独立配额，而是从计划的 token 池里扣。"
        "codex#58530 的讨论给出的应对是先建立基线——记录 11 月同类任务的 token 消耗，12 月后用同样任务复测。",
        "OpenAI Help Center",
        detail=[
            ("能做什么", "明确哪些功能吃同一份额度：Codex 本地/云端任务、Work、Excel、Workspace Agents 都计入；Instant chat 不计。"),
            ("解决什么痛点", "过去按「消息条数」估算用量，合并后按 token 计，长上下文任务的实际消耗与直觉差很远。"),
            ("值不值得", "值得花十分钟读一遍并记基线；如果团队重度用 Codex 跑长任务，12 月的第一批账单会明显不同于 11 月。"),
        ],
    ),
]

security_items = [
    item(
        "Claude Code 的「不再询问」把密钥写进了仓库：1122 + 1160 个，GitGuardian 复核到 31088 个",
        "infoq.cn/article/OequZ00OwqBQwNlcaJgz",
        "Apiiro 发现 Claude Code 为支持「Yes, and don't ask again」会把批准过的 shell 命令写成永久权限规则，落到 `.claude/settings.local.json`，而命令文本里常夹带凭证。"
        "他们在该文件里检出 1122 个密钥，又在 git 历史、被提交的 settings.json 与仓库里的 agent 聊天记录中找到 1160 个，共 63 个组织受影响，类型包括云 API key、生产密码、npm token。"
        "问题在于 Claude Code 只把该文件加进开发者的全局 gitignore，不会写进仓库 .gitignore；换机器克隆、文件夹后来才入仓、或文件已被别人提交过，保护就失效——某些情况下它甚至会自己提交这个文件。"
        "GitGuardian 复核在公开 GitHub 仓库的 `.claude/settings.local.json` 里找到 31088 个密钥，其中 5343 个检测时仍有效，另有 613 个在 Docker Hub 镜像里；gitleaks/TruffleHog 因为密钥嵌在命令文本里而漏报。",
        "InfoQ 中国",
        detail=[
            ("能做什么", "定位了一条具体的泄露链路：命令审批 → 权限规则持久化 → 本地 json → 被提交/被克隆扩散；并给出处置：git rm --cached、写进仓库 .gitignore、轮换所有出现过的凭证。"),
            ("解决什么痛点", "团队里 agent 权限配置的扩散不受代码评审约束，密钥扫描器又只认常见格式，导致「配置即泄露」没人发现。"),
            ("值不值得", "值得今天就查一遍所有仓库有没有 `.claude/settings.local.json`；另外把「不要在命令里内联密钥、改用环境变量引用」写进团队 agent 使用规范。"),
        ],
    ),
]

# ---------------------------------------------------------------- 基础设施
k8sai_items = [
    item(
        "Kueue v0.20.9：DRA 多扩展资源改成按节点独立评估，fairshare 抢占不再随机挑同级 Cohort",
        "kueue/releases/tag/v0.20.9",
        "Kueue v0.20.9 修了 DRA 相关回归：开启 KueueDRADeviceFeasibility 时，同时申请多个 DRA 扩展资源的 Pod 会被错误拒绝，现在按节点逐个扩展资源独立评估（节点可分配量或 DRA 设备），与 kube-scheduler 行为对齐。"
        "fairshare 抢占过去在同 share 值的兄弟 Cohort 之间随机选目标，可能抢到更高优先级的 Workload 或在下一轮多抢一个，现在按「已在驱逐 → 最低优先级 → 最近准入」的顺序打破平局。"
        "另修 MultiKueue 两个配额悬挂：worker 集群 kubeconfig 读不到时 Workload 永久占用配额（改为 workerLostTimeout 后重试），以及在 manager 侧正被驱逐的 Workload 仍被提名到 worker。",
        "GitHub Releases",
        detail=[
            ("能做什么", "DRA 设备可行性与 kube-scheduler 对齐、fairshare 抢占确定性化、MultiKueue 配额不再悬挂。"),
            ("解决什么痛点", "GPU 集群里同时用 device plugin 与 DRA 发布同一类资源时，Pod 会被误判不可调度；多集群队列一旦配额悬挂，整条训练队列就堵住。"),
            ("值不值得", "跑 Kueue + DRA 的应该跟；纯 gang 调度没开 DRA 的，收益主要在 fairshare 抢占的确定性。"),
        ],
    ),
]

k8s_core_items = [
    item(
        "Istio 1.31.5 安全补丁：一个 xDS NACK 就能打挂 istiod（CVSS 8.6），外部签名者可夹带第二个身份（8.2）",
        "istio/istio/releases/tag/1.31.5",
        "Istio 1.31.5（12 月 2 日）修两枚高危。GHSA-r567-vfff-9c27（CVSS 8.6）：对一条从未订阅过的类型发 xDS NACK，会让 istiod 解引用 nil 的 watched resource 并退出；15010 端口无需凭据、15012 只需任意 workload identity，反复打即可让控制面持续不可用，连带证书签发、注入与校验 webhook 全部中断。"
        "GHSA-jjv7-h974-mjch（CVSS 8.2）：当 Istio 使用会把 CSR SAN 复制进签发证书的外部签名者时，workload 可以拿到「真实身份 + 错编码 SAN 里夹带的第二个身份」的证书，istiod 会误把它认证成另一个 service account。"
        "两条路径（state-of-the-world 与 delta ADS）都已修，升级即完事，无需改配置。",
        "GitHub Releases",
        detail=[
            ("能做什么", "修控制面 DoS 与身份混淆两类问题：NACK 不再导致 nil 解引用退出；外部签名者的 SAN 编码被严格校验。"),
            ("解决什么痛点", "istiod 是单点：它挂掉不只是配置不下发，证书也签不出来、sidecar 注入与校验 webhook 一起失效，集群内新 Pod 直接起不来。"),
            ("值不值得", "所有 1.31.x 集群应立即升到 1.31.5；用外部签名者（如 cert-manager + 自定义 CA）的尤其要看第二条。"),
        ],
    ),
    item(
        "Cilium 1.21.0-pre.5：ClusterNetworkPolicy 默认开启，加 Network QoS CRD 与 HostPort 冲突拒绝",
        "cilium/cilium/releases/tag/v1.21.0-pre.5",
        "Cilium 1.21.0-pre.5 默认启用 Kubernetes ClusterNetworkPolicy 支持，并由 operator 安装对应 CRD；同时新增 alpha 的三个 QoS CRD（CiliumQoSMechanism / CiliumQoSClass / CiliumQoSPolicy），由 `--enable-qos` 门控。"
        "agent 现在默认检查 HostPort 与主机进程监听是否冲突，被占用就拒绝创建 Pod（可用 `cni.checkHostPortConflict` 关掉）——这条会改变现有「HostPort 随便写」的部署行为。"
        "另有几处运维相关：多池 IPAM 暴露按池/按族的 IP 与 CIDR block 指标；`spec.ipam.max-above-watermark` 弃用（1.22 移除，改用 `pre-allocate`）；Hubble HTTP 指标可带 path 标签但需用模板限定基数；默认关闭原生设备上的 packet tracing 以降 CPU。",
        "GitHub Releases",
        detail=[
            ("能做什么", "集群级网络策略（ClusterNetworkPolicy）默认可用、QoS CRD 起步、HostPort 冲突在 CNI 层拦截、多池 IPAM 可观测。"),
            ("解决什么痛点", "多租户集群里 HostPort 冲突往往表现为「Pod 起来了但端口被别的进程占着」的诡异故障；IPAM 多池缺指标则让地址耗尽只能靠猜。"),
            ("值不值得", "pre 版本不建议上生产，但 HostPort 检查与 ClusterNetworkPolicy 默认开启是升级 1.21 前必须评估的行为变化；多池 IPAM 指标对大规模集群值得提前规划。"),
        ],
    ),
]

# ---------------------------------------------------------------- flash
flash = [
    {"title": "Gemini CLI v0.72.0 稳定版：A2A server 强制 bearer token 并校验输入", "url": U("gemini-cli/releases/tag/v0.72.0"), "source": "GitHub"},
    {"title": "Kubernetes v1.38.0-rc.0 切出", "url": U("kubernetes/releases/tag/v1.38.0-rc.0"), "source": "GitHub"},
    {"title": "datasette-llm 0.2a0：Datasette 的 LLM 插件继续迭代", "url": U("datasette-llm/"), "source": "Simon Willison"},
    {"title": "Datasette in WebAssembly：Datasette Lite 继续演进", "url": U("2026/Dec/4/datasette-lite"), "source": "Simon Willison"},
]


def cat(label, items):
    emoji = label.split(" ")[0]
    return {"label": label, "title": label, "emoji": emoji, "items": items}


brief = {
    "brand": "AI & 基础设施早报",
    "kicker": "DAILY",
    "date_label": "2026 年 12 月 6 日 · 星期日",
    "issue": 74,
    "hint": "👆 点击任意条目<b>摘要区域</b>，展开「值不值得深入」的三维判断；再次点击收起",
    "lead": (
        "今天的主线是「agent 运行时的信任边界」。谷歌 Agent Compute Engine 把凭证、harness 与沙箱彻底分层，"
        "空闲 microVM 挂起而不是常驻，与「按会话 actor 多路复用 + 空闲挂起」这类沙箱演进方向一致；它的价值在于把「沙箱里不能有长期凭证」落成了具体的架构约束。"
        "工具链三连发：Claude Code v2.1.336 把企业策略下发与无人值守超时补齐，Orca 加了自动换号，opencode 允许插件在 HTTP 层改写模型响应。"
        "落地上有两份少见的一手复盘：金融 SAR 报告的多 agent 系统怎么用知识图谱 grounding + 确定性核查压住 LLM 的随机性，以及杭擎智能把 agent 记忆落到数据库再进工业机器人。"
        "政策侧，OpenAI 12 月起把 ChatGPT 与 Codex 的额度合并成一份 token 配额，Codex 用户需要重记用量基线。"
        "模型侧 Qwen4-35B-A3B 与 Amazon Ergo 都在发布当天进了 vLLM。"
    ),
    "highlights": highlights,
    "sections": [
        {"label": "🤖 AI 板块", "categories": [
            cat("🧠 模型与研究", model_items),
            cat("🧩 Agent & Skill", agent_items),
            cat("🧭 Agent 工具链", tool_items),
            cat("🏖️ 沙箱与运行时", sandbox_items),
            cat("🛠️ AI 工程落地", 落地_items),
            cat("📜 平台政策与风控", policy_items),
            cat("🛡️ 安全与治理", security_items),
        ]},
        {"label": "☸️ 基础设施板块", "categories": [
            cat("🤖☸️ K8s × AI", k8sai_items),
            cat("☸️ K8s 核心技术", k8s_core_items),
        ]},
    ],
    "flash": flash,
    "footer": "由 Hermes 自动汇编 · 每日 08:30 更新",
}

all_items = list(highlights)
for s in brief["sections"]:
    for c in s["categories"]:
        all_items += c["items"]
for it in all_items:
    it["detail"] = [{"key": d[0], "value": d[1]} if not isinstance(d, dict) else d for d in it["detail"]]
for it in all_items:
    assert it.get("title"), f"empty title: {it}"
    assert it.get("url") and it["url"] in URLS, f"url not from processed.json: {it.get('url')}"
    assert it.get("summary") and len(it["summary"]) > 40, f"weak summary: {it['title']}"
    assert it.get("detail") and len(it["detail"]) == 3, f"bad detail: {it['title']}"
    for d in it["detail"]:
        assert d["key"] in ("能做什么", "解决什么痛点", "值不值得"), f"bad key {d['key']}"
        assert d["value"].strip()
for f in flash:
    assert f["url"] in URLS, f["url"]

json.dump(brief, open(f"{BASE}/briefing.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
print(f"OK issue={brief['issue']} items={len(all_items)} flash={len(flash)} cats={sum(len(s['categories']) for s in brief['sections'])}")
