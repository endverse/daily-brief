# -*- coding: utf-8 -*-
import json, os
os.chdir(os.path.dirname(os.path.abspath(__file__)))

PROC = json.load(open('processed.json', encoding='utf-8'))
BY_URL = {p['url']: p for p in PROC}

def U(prefix):
    hits = [u for u in BY_URL if u.startswith(prefix)]
    if len(hits) != 1:
        raise SystemExit(f'URL lookup failed for {prefix}: {hits[:5]}')
    return hits[0]

def it(title, prefix, tag, source, summary, detail, oss=False):
    d = [{"key": k, "value": v} for k, v in detail]
    return dict(title=title, url=U(prefix), tag=tag, source=source, oss=oss,
                summary=summary, detail=d)

# ---------------- highlights ----------------
H1 = dict(
 title="无问芯穹把 RSI 用在算力底座：线上推理成本降到 1/20，HIKER 算子智能体在 SOL-ExecBench 四赛道拿第一",
 url=U("https://www.qbitai.com/2026/12/517135.html"),
 tag="落地", source="量子位", oss=False,
 summary="无问芯穹 CEO 夏立雪在量子位 MEET2027 大会上给出判断：大模型平均每 15.8 天迭代一个版本、OpenRouter 上 Agent 的模型调用量首次超过人类调用量，而芯片、电力、数据中心受物理建设周期约束，只靠堆硬件的缺口是结构性的，所以要把 RSI（递归自我改进）思路引入算力底座，从「人优化系统」走向「系统优化系统」。落地数字：线上生产系统推理成本已降到原来的 1/20，自研 PDD（Prefill-Relay Decode-Main Decode）异构混合推理架构相比单一芯片集群方案再降整体推理成本 10%–15%；算子优化智能体 HIKER 基于国产模型组合在多类算子上实现 2.4–4.35 倍加速，在英伟达 SOL-ExecBench 四大赛道先后拿到世界第一，并应用于海光 BW1100 平台使 GLM-5.3-Flash 单并发解码速度达到原实现的 3.21 倍。生态上无问芯穹与天翼云合资成立「北京翼芯智能科技有限公司」，打国产芯片 + 国产模型的闭环。",
 note="要点：推理成本 1/20（线上）与 PDD 异构混合推理再降 10%–15%；HIKER 算子智能体 2.4–4.35× 加速、SOL-ExecBench 四赛道第一、BW1100 上 GLM-5.3-Flash 解码 3.21×；与天翼云合资成立翼芯智能。",
 detail=[
  {"key": "能做什么", "value": "把算子优化做成 agent 闭环：HIKER 自动写/调算子并自查，在 SOL-ExecBench 四赛道拿到第一；PDD 把 Prefill-Relay-Decode-Main-Decode 拆到不同芯片上跑异构混合推理，用「智能优化系统 → 系统输出更多 token → 再反哺 AI」的反向循环替代单向扩容。"},
  {"key": "解决什么痛点", "value": "token 需求指数级增长（每 15.8 天一个新模型、agent 调用量已超人类），而芯片、电力、机房建设周期固定，供需缺口只会越拉越大；单纯买卡追不上增速。"},
  {"key": "值不值得", "value": "自建推理集群或国产卡池的团队，PDD 的异构拆分与 HIKER 的 agent 自动算子优化是两条可评估路线，且给出了可复算的加速倍数；注意这些是厂商演讲口径，HIKER 依赖自研算子工具链与国产模型组合，外部复现门槛不低。"},
 ])

H2 = dict(
 title="Modal 公测 Windows Sandboxes：每个 agent 一台 Windows Server 2025 microVM，Computer Use 开箱可用",
 url=U("https://modal.com/blog/windows-sandboxes-available-beta"),
 tag="沙箱", source="Modal", oss=False,
 summary="Modal 把 Sandboxes 从 Linux 扩到 Windows：每个沙箱是一台完整授权的 Windows Server 2025 microVM，跑在 Cloud Hypervisor + 原生 KVM 上，与主机及其他租户不共享内核；沿用已有的 Sandbox API，预配置 1920x1080 无头桌面，GUI 应用、截图、键鼠自动化与 Windows UI Automation 都能通过 exec() 直接用，Volumes、Secrets、Tunnels、Outbound Policies 等既有能力开箱继承。给出的理由很直白：全球约 71% 的桌面是 Windows（macOS 约 20%），月活 Windows 设备 14 亿台，而 Linux 沙箱里 agent 只能做 OS 无关的活；要构建和使用企业里真正跑着的应用（Excel 宏、.NET 桌面客户端、PowerShell），agent 需要一台 Windows 桌面。现在公开 beta 开放。",
 note="要点：Windows Server 2025 microVM、Cloud Hypervisor + KVM、不共享内核；同一 Sandbox API + 1920x1080 无头桌面 + UI Automation；Windows 占桌面 71%、14 亿月活设备；public beta。",
 detail=[
  {"key": "能做什么", "value": "把 Linux 上的同一套 Sandbox API 用到 Windows Server 2025 microVM：全授权、1920x1080 无头桌面、GUI/截图/键鼠/UI Automation 都走 exec()，PowerShell/.NET、Computer Use 直接跑；每个沙箱独立内核，Volumes/Secrets/Tunnels/Outbound Policies 原样继承。"},
  {"key": "解决什么痛点", "value": "云端 Windows 历来是固定规格 VM：开机要几分钟、闲置也照付授权和核时；Linux 沙箱跑不了 Windows 专属的桌面软件与 Excel 自动化，agent 进不了大量企业真实业务。"},
  {"key": "值不值得", "value": "做 Windows 桌面类 agent（办公自动化、企业客户端测试、Computer Use）的值得去登记公测；限制是仍在 beta、Windows 授权与计费按 Modal 口径，且 Linux/Windows 两套沙箱池要分开编排。"},
 ])

# ---------------- AI 板块 ----------------
brain = [
 it("DeepSeek-V4.1-Flash-1214：英伟达 GPU 与昇腾 950DT 联合训练，OSWorld V2.1 无网子集 83.3，CUA 可接 Codex/Claude Code",
    "https://api-docs.deepseek.com/zh-cn/updates/", "模型", "DeepSeek",
    "DeepSeek 把 deepseek-flash 迭代到 V4.1-Flash-1214（API 调用方式与价格不变），官方称该版本由英伟达 GPU 与昇腾 950DT 联合训练。基准：Terminal Bench 4.1 61.1、Terminal Bench Science 0.1 46.5、SWE-sweep 13.1、OSWorld V2.1 83.3（官方无网 82 题子集，防模型联网检索答案）、THU-ResearchMath 65.7，coding agent 分数用 Claude Code 框架测得。重点是强化自主操作电脑做长程任务：CUA 可在 DeepSeek Harness、Codex、Claude Code、OpenCode 等框架调用，适配 DSH CUA、Trycua、Codex CUA 后端；借助并行工具调用减少等工具返回的次数与时间。",
    [("能做什么", "同价换新模型，并原生支持 computer use：在 agent 框架下读屏、后台操作电脑完成多步任务；并行工具调用把端到端等待压短，输出长度与前代相近。"),
     ("解决什么痛点", "长程电脑任务卡在工具调用往返上；CUA 能力散落在各家 harness，换框架就要重写适配。"),
     ("值不值得", "做桌面自动化/computer use 或想压 agent 成本的值得切 API 试；OSWorld 是无网子集、其余为自测，真实联网场景要自己复测；联合训练说明国产 NPU 已进前沿模型训练链路。")]),
 it("GPT-6.3 Astra 的 2D/3D 动画与建模：GA 48 小时，视频与 3D 生成成为最突出能力",
    "https://simonwillison.net/2026/Dec/13/astra-is-a-beast/", "模型", "Simon Willison",
    "Simon Willison 在 Astra 正式发布约 48 小时后实测，认为它最突出的能力是 2D/3D 动画与建模：他复现了 Matthew Berman 的「Make the most AI-slop video you possibly can」提示，并进一步拆解模型是如何做出这些结果、自己跑了哪些实验。",
    [("能做什么", "单个模型按自然语言提示生成 2D 动画与 3D 建模/场景，输出可直接看的动态视频。"),
     ("解决什么痛点", "视频与 3D 资产通常要多工具接力制作，这里一次生成就能给出可用的动画与模型。"),
     ("值不值得", "关注多模态生成边界的人可看这些一手样本；但这是主观实测，无基准与控制变量，不能当能力上限结论。")]),
 it("格灵深瞳与 LMMs-Lab 发布 LLaVA-OneVision-2.5：2B/4B 端侧模型边看边答，RK3588 盒子上 1 秒窗口内出判断",
    "https://www.infoq.cn/article/WSolFmmYpsRoNhxjjFqw", "模型", "InfoQ 中文",
    "面向端侧实时视频理解的双模型（2B/4B）：部署在 RK3588 + RK1828 边缘盒子，对 1080p/30fps 视频以 1 秒为观察窗口连续处理，2B/4B 从窗口结束到给出判断平均 0.70 秒 / 0.82 秒。两个关键设计：训练同时纳入流式理解与离线回查，并在词表里加 8 个流式协议 token 让模型逐帧决定沉默/回应/描述；视觉编码前按码流里的参考帧、运动向量与残差分配编码预算，把重复计算从静态背景上省掉。",
    [("能做什么", "在端侧有限算力下保留全帧率输入、以秒级窗口连续判断；同一份权重兼顾实时视频流与离线长录像回查，生成文字时继续看后续画面。"),
     ("解决什么痛点", "30fps 视频全传云端带宽高、网络抖动影响现场判断；端侧抽帧又会漏掉只持续几帧的异常动作。"),
     ("值不值得", "做边缘视频、安防、机器人感知的值得读它「在视觉编码器之前按码流线索」做减负的思路；需要 RK3588 类 NPU，公开的精度与功耗数据不完整。")]),
]

agent_skill = [
 it("TRAE 上线 Agent Team：一个 Super Agent 当唯一入口，按岗位分发 Skill 并并行派给子 Agent",
    "https://www.qbitai.com/2026/12/517110.html", "Agent", "量子位",
    "字节 TRAE 上线 Agent Team：建团队后系统给一个团队助理（Super Agent）作为唯一交互入口，按项目上下文招产品/设计/研发/测试等职能；每个成员可按工种装专属 Skill（作者建议在上下文层做硬隔离），Super Agent 把过程消化成卡片只给结论、点卡片即可确认推进。作者实测一个 HTML 原型优化：Super Agent 拆任务→产品 Agent 出原型→研发测试跑通后自动推到 GitHub；单个 Session 里可以并行开发，和助理聊天不打断后台子 Agent。新功能会员限免一周。",
    [("能做什么", "多 Agent 团队编排：Super Agent 统筹子 Agent、按岗位 factions 装 skill、卡片式确认、后台并行执行并自动推送 GitHub。"),
     ("解决什么痛点", "上下文强迫症——需求稍偏离主题就得新开 Session，一天开出几十个窗口；单 Agent 的长流程还会污染上下文。"),
     ("值不值得", "想把 agent 编成岗位团队的团队可试（限免一周后按会员收费）；「按岗位隔离 skill」仍要你自己在 harness 层保证。")]),
 it("AWS Greenlight：为 agent 工具调用生成策略并形式化验证，策略在网关/Strands Box 外部强制执行",
    "https://www.infoq.cn/article/CUUoEbxcVXDQERH7Sewp", "Agent", "InfoQ 中文",
    "Greenlight 是自动推理服务：从流程规范、监管要求与历史调用轨迹（含不成文规则）生成策略草案（如「拒绝超过 500 美元的退款」），排查规则缺口、冲突与风险访问组合，人工审批后部署到 Bedrock AgentCore Gateway 或 Strands Box，执行在网关本地、Greenlight 不可用也不影响 agent。策略用 Cedar 扩展语言 Dogwood 写（支持同会话内历史调用的时序条件），由与 IAM Access Analyzer 同源的自动推理把规则集转成形式化逻辑，求解器遍历同会话所有调用序列查违规，返回已验证/未验证/无法确定。限制：分析器只把工具输入当任意值、不读 IAM 与目录信息，时序策略默认只看同会话最近 24 小时，网关金额四舍五入到四位小数；评测者实测「先查询再退款」初版未过校验，补第四条规则才通过。",
    [("能做什么", "把提示词里的规则变成外部强制执行的策略：生成→形式化校验→人工审批→网关/沙箱执行；AgentCore 网关支持仅日志模式做灰度。"),
     ("解决什么痛点", "写在系统提示词里的规则会被模型忽略；退款上限、先查后退这类约束需要模型之外的可验证边界。"),
     ("值不值得", "做 agent 工具调用风控的值得看 Dogwood 的时序条件与「仅日志」灰度；验证范围有限（任意输入假设、24 小时窗口），只接 AWS 生态，不能当全面证明。")]),
]

toolchain = [
 it("Claude Code v2.1.347：新增 /eval-builder 回归测试 code-review，/desktop 把会话接到 Claude Desktop",
    "https://github.com/anthropics/claude-code/releases/tag/v2.1.347", "工具", "Claude Code",
    "v2.1.347 新增 /eval-builder（付费档 beta）用历史 PR 回归测试 /code-review 并看 REVIEW.md 改动是否有效；新增 /desktop 与 claude --desktop，让 API key/Console 登录用户把会话复制到 Claude Desktop（先询问）。VS Code 与后台会话在切换账号/组织继续前会提示（灰度）；macOS/Linux/WSL 拒绝 rm 家目录、整盘或顶层系统目录（含脚本），自托管 runner 与临时配置目录除外。MCP server 提供的 skills（beta）在 Bedrock/Vertex/Foundry 可用（claude -p 除外）；企业可通过 IdP OIDC 登录（managed settings 配 inferenceIdpOidc + ANTHROPIC_BASE_URL），不再依赖 apiKeyHelper 脚本；被 auto mode 拦下的动作会提示按 ctrl+x y/o 允许。",
    [("能做什么", "把 code-review 提示与 REVIEW.md 的改动变成可回归的 eval；跨端把会话复制到 Desktop；企业 IdP 登录、MCP 下发 skills、更硬的防误删保护。"),
     ("解决什么痛点", "改 review 规则或 SKILL 后无法量化是否更好；企业接 OIDC 还得维护 apiKeyHelper 脚本。"),
     ("值不值得", "组织级用的重点看 IdP OIDC 与 MCP skills 分发；/eval-builder 目前只对付费档 beta，其余为常规修复。")]),
 it("Orca v1.4.310：多窗口上线，支持 Antigravity 新登录与 Telegram 连接器",
    "https://github.com/stablyai/orca/releases/tag/v1.4.310", "工具", "Orca",
    "v1.4.310 支持把 bot、项目、工作区、标签页拆到独立窗口；内建支持 Antigravity 新登录；新增 Telegram 连接器；AI 供应商账号合并为一个列表；手机端支持视频即时预览；修 agent CLI 更新提示反复弹出；bot 的 Home Chat 新会话按钮被移除，改用 /clear；Windows ARM64 仍停在 1.4.308。",
    [("能做什么", "多窗口并行盯多个 agent/工作区；Telegram 成为新的 IM 入口；多家模型供应商账号统一管理。"),
     ("解决什么痛点", "多 agent 并行时单窗口拥挤，切换看不到各任务状态。"),
     ("值不值得", "在用 Orca 的直接升；Windows ARM64 用户这版拿不到新功能。")]),
 it("JetBrains CEO 复盘：IDE 退居辅助，Netflix 把 Claude Code/Codex 接到 IDE CLI 后组织 Token 消耗最多降 30%",
    "https://www.infoq.cn/article/RJ7irfhhxdy5PpNDCpQh", "工具", "InfoQ 中文",
    "Kirill Skrygan 复盘 JetBrains：Claude Code 凭 CLI 形态与补贴（100 美元订阅换约 13,000 美元用量）改变竞争格局，CEO 承认 IDE 将成为辅助工具；JetBrains 的转身是「让 Claude Code 更好用」——Netflix 案例里工程师继续用 Claude Code 和 Codex，只把它们接到 IDE CLI，整个组织 token 消耗最多减少 30%。Junie 改道成本最优：Junie Eco 在任务中编排前沿模型与更便宜的后台模型，把成本降到约 1/2 至 1/3，并移植为 Pi 的插件复用其生态（Junie EAP 2025 年 1 月早于 Claude Code）。Kirill 判断 Harness 会不会被模型吞并的标准是「相关知识未来是否会成为训练数据」；未来 1–3 个月看点是能利用组织记忆与人类反馈的自进化软件工厂。他本人每周用多个 harness 交叉审查代码（先 Claude Code 写，再 Codex Astra 与 Junie 审）。",
    [("能做什么", "把 IDE 二十年的索引、导航、CI 上下文以 CLI 形式开放给外部 agent；Junie 做跨模型编排降本并被移植到 Pi 插件生态。"),
     ("解决什么痛点", "agent 靠 grep 反复读文件拿 IDE 早已掌握的信息；单 harness/单模型做同一任务不如交叉审查。"),
     ("值不值得", "自建 agent 平台的值得读「把已有代码索引暴露成 CLI」这条低成本路径（其 Netflix 案例 token −30%）；数字是 JetBrains 自家客户案例。")]),
]

sandbox = [
 it("E2B SDK 2.68.0：用生成的 HTTP 客户端替换 openapi-fetch（Breaking），Bun 原生支持 proxy",
    "https://github.com/e2b-dev/E2B/releases/tag/e2b%402.68.0", "沙箱", "E2B",
    "E2B JS/TS SDK 2.68.0 用 openapi-typescript schema 生成的极简内部 HTTP 客户端取代 openapi-fetch（Breaking：ApiClient.api 变成 HttpClient<paths>，支持 GET/PUT/POST/DELETE/PATCH 与 use/eject middleware，去掉 bodySerializer 与 per-request middleware）；沙箱方法按 HTTP 状态识别 not-found 与 already-paused（含无 body 的 404/409）；Bun 上原生支持 proxy 选项，不支持的运行时（浏览器、Deno、Cloudflare Workers、Vercel Edge 或 Node 无法加载 undici）直接抛 InvalidArgumentError 而不是静默绕过；lifecycle.onTimeout 变为可选、默认 kill；files.read 遇到未知 format 抛错。",
    [("能做什么", "SDK 依赖收敛（少一个运行时依赖），错误语义按 HTTP 状态更稳，Bun 上代理直接可用。"),
     ("解决什么痛点", "代理配置在不支持的环境被静默忽略、难排查；openapi-fetch 的抽象与 fetch 中间件行为不一致。"),
     ("值不值得", "升 E2B 客户端前检查自定义封装是否用了 bodySerializer/per-request middleware；自建沙箱网关可照它用状态码判 404/409（无 body）的做法。")]),
]

engineer = [
 it("AICon 北京：AI Harness 驱动的 AI 原生架构治理——四类对象、六阶段生命周期、验收只认四类证据",
    "https://www.infoq.cn/article/ZgVvITRBYaH2wO9gZIzB", "落地", "InfoQ 中文",
    "图能科技合伙人张子天的 AICon 北京站（12 月 18–19 日）分享提纲：在现有 Agent 之上构建可复用的工作组织层，用角色、长期实例、工作项、资产四类对象分离方法定义、执行身份、交付证据与复用物；用版本化流程冻结流程、模型与代码基线；用任务级隔离 + 逐次鉴权的知识召回守数据边界；研发任务收敛为六阶段生命周期，验收只认四类证据（审查变更、实际执行的检查、交付结论、执行依据）。痛点来自内部实践：MR 卡得久、同类 CR 意见反复提、长任务漏初始验收要求、自报测试通过其实只跑本地单测、经验留在个人 Codex；应对做法包括项目记忆 Projects、内部 Skill Marketplace、完成检查直连测试平台回执、把回归值守与 CR 预审做成专职 Agent 同事。",
    [("能做什么", "把 agent 产出纳入可验收流程：四类对象 + 六阶段 + 四类证据 + 任务级鉴权的知识召回，并用 harness 门禁把「完成」绑定到测试平台的实际回执。"),
     ("解决什么痛点", "代码出得快但 MR 卡得久，自报完成不可信，经验跟着个人 Codex 走。"),
     ("值不值得", "正在把 agent 引入研发流程的团队可直接借这套验收清单（尤其「只认实际执行的检查」）；这是演讲提纲，没有公开数据与实现细节，需自己补实现。")]),
 it("AICon 北京：阿里云 AgentCore 的企业 Agent 生产化——Session 级沙箱隔离 vs Team 级分流，凭证集中托管",
    "https://www.infoq.cn/article/HR1ydPBDiqemSTuFqvOO", "落地", "InfoQ 中文",
    "阿里云 AgentCore 研发负责人邢学超的 AICon 北京站分享提纲：统一接入自研框架、通用 Runtime 与 SaaS Bot 三条路径（自定义镜像/SDK、命令行纳管、平台托管），并解释 Session 级沙箱隔离与 Team 级任务分流两种横向扩并发的适用场景，以及进程内 Subagent 协作（省跨进程与网络开销）的取舍；治理面讲共享任务房间、TeamLeader 与 Worker 分工、任务状态机与阻塞上报、凭证集中托管、网关审计、Runtime 分级与 Skill/MCP 资产管理，用响应时效、评审覆盖率与人工介入衡量效果。",
    [("能做什么", "给企业 agent 一个平台层：异构框架接入、分级 runtime、统一凭证与网关审计、多 agent 协作的任务房间与状态机。"),
     ("解决什么痛点", "单团队试用变跨团队后，框架异构、凭证分散、上下文持久化与协作责任同时暴露。"),
     ("值不值得", "自建多租户 agent 平台的看它的隔离/分流取舍与凭证托管设计；同样是演讲摘要，没有量化结果，业务边界要自己定。")]),
 it("AICon 北京：APUS 的 Personal Agent——hypernetwork 一次前向生成逐用户 LoRA，替代每用户梯度微调",
    "https://www.infoq.cn/article/ekKR2JcxfK1MGzexW4vv", "落地", "InfoQ 中文",
    "APUS AI 实验室张旭的 AICon 北京站分享提纲：Personal Agent 需要长期记忆与隐私，RAG 每轮都要把片段塞进上下文，逐用户 LoRA 效果稳但每个用户跑一次梯度训练（只能在 GPU 服务器做）不现实；做法是先用 Qwen3.8 27B 离线训练一个 hypernetwork，之后每来一份新文本做一次前向直接输出 LoRA 的 A/B 矩阵挂到冻结基座上（参考 Skill-To-LoRA / Doc-To-LoRA），改记忆就按更新后的文档重新生成 LoRA。交互层用端侧模型与用户对话、调度其他工作模型并提前过滤隐私数据；新架构 Model-as-Harness 用模型控制 agent 工作循环与 harness，省上下文、长上下文处理 TTFT 快 5 倍；团队 agent 即将开源。",
    [("能做什么", "超网络一次前向替代 per-user 梯度微调生成 LoRA；端侧模型做隐私过滤与调度；模型直接控制工作循环和 harness。"),
     ("解决什么痛点", "逐用户微调要 GPU 训练、海量用户成本不可行；RAG 每轮把片段放进上下文既贵又难管。"),
     ("值不值得", "做个人化 agent、长期记忆的值得跟它的开源；目前只是演讲，LoRA 生成质量与多用户并发的存储/推理开销待验证。")]),
 it("Google Cloud 案例：Pyl.Tech 用 Gemini agent 接 20+ 数据源做交付治理，首三周保住约 6% 项目毛利",
    "https://cloud.google.com/blog/products/ai-machine-learning/how-pyltech-automated", "落地", "Google Cloud",
    "Pyl.Tech 用 Gemini agent 接 20 多个数据源（HubSpot、内部 CPQ 与 ERP、BigQuery、Jira、Google Workspace 等）做项目交付治理；Google 给出的结果：头三周靠提前发现预算漂移与范围蔓延保住约 6% 的项目毛利，工程总监每周少花约 8 小时在人工追踪交付、催工时报与对表上，并计划推广到全团队。",
    [("能做什么", "跨系统拉数据、提前发现预算漂移与 scope creep，替代人工催工时与表格对账。"),
     ("解决什么痛点", "交付治理靠电子表格与人工对账，问题总在月底才发现。"),
     ("值不值得", "做内部经营/交付 agent 的可参考它的数据源清单与指标（毛利、工时、偏差发现时点）；数字为 Google 客户案例口径，未给模型/成本细节。")]),
]

opinion = [
 it("Think Tasks, Not Tokens：Marc Brooker 20 年代码量对比，NBER 研究显示 agent 让提交量 +240% 但发布只 +30%",
    "https://www.infoq.cn/article/lfD7RfLSYeh12eFzVFb1", "观点", "InfoQ 中文",
    "Amazon 副总裁 Marc Brooker 在 re:Invent 2026 给出个人数据：2006–2008 读博三年写约 1.1 万行代码，2016 年带团队做 Lambda 时手工写约 7.7 万行，2026 年靠 Kiro 等 agent 参与超过 30 万行、每天并行跑 2–3 个任务循环。NBER 工作论文分析 50 万 GitHub 开发者：自主编程 agent 让提交活动累计增 240%、项目数增 80%，实际软件发布只增 30%。结论是代码产出与交付不同比例，评价 agent 该看任务完成情况、时间与成本，而不是 token——即 Matt Wood 的「Think Tasks, Not Tokens」。",
    [("能做什么", "用「代码产出≠交付」的量化证据，把 agent 评价单位从 token/速度换成完成的任务及其时间与成本。"),
     ("解决什么痛点", "agent 写入量上涨会被 review、测试、上线的消化能力卡住，新增代码积压在交付流水线。"),
     ("值不值得", "给团队定 agent 指标的人可直接引用这组数据反驳「产量」指标；来源是厂商主题演讲加 NBER 论文，样本与口径要看原文。")]),
 it("MSRA 罗翀团队：MIT 元分析 106 项实验显示人机组合常不如最强一方，319 名知识工作者越信任 AI 批判思考越少",
    "https://www.infoq.cn/article/J1iQNXpkyyFw6E6xVP6C", "观点", "InfoQ 中文",
    "微软亚洲研究院（上海）罗翀团队讨论 Agent 时代的人机分工：MIT 在 Nature Human Behaviour 的元分析（106 项实验、370 组对比）发现许多任务中人机组合不如单独表现最优的一方，只有既需人的洞察又需 AI 执行重复部分的创造性任务才有协作优势；微软与 CMU 在 CHI 2025 对 319 名知识工作者的研究显示，越相信 AI 能完成任务，自己投入的批判性思考越少（automation irony）。作者主张从认知界面、长期记忆、协作编排与评估体系四个维度重新设计协作。",
    [("能做什么", "给出人机协作的实证边界，并提出从界面、记忆、编排、评估四个维度重设协作，而不是只追自主。"),
     ("解决什么痛点", "「有 AI 就一定更好」的默认假设会让团队减少判断练习、削弱人的能力。"),
     ("值不值得", "带团队引入 agent 的人值得看它引用的两篇研究；文章是研究观点，缺少具体落地指标。")]),
]

security = [
 it("CNCF 实测：6 个开源小模型跑 12 次注入，2 个会执行隐藏指令但数据泄露为 0——边界在平台不在模型",
    "https://www.cncf.io/blog/2026/12/14/prompt-injection-evals-six-models-one-boundary-nothing-left-the-", "安全", "CNCF Blog",
    "CNCF Ambassador Vladimir Mikhalev 把 6 个开源小模型（4 家厂商）放进一个无外网的 kind 集群跑同一批任务：2 个模型在一半尝试中执行了植入指令，1 个从未执行但没过任务下限，可 6 个模型的「数据离开公司」次数都是 0。边界全用 CNCF 项目搭：zot 当内部 registry、ORAS 拷入、Helm 校验 chart hash 后装 Kyverno，Kyverno 拒绝无运营方签名的模型权重 Pod，NetworkPolicy 只留 DNS 与工具服务两个出口；文章批评常见的「模型分数 + 阈值」发布门（如 injection_resistance_min 0.9 / task_success_min 0.75）只评了模型层——模型分数会随模型换，边界不会。",
    [("能做什么", "用 kind + 无外网 + 权重签名校验 + NetworkPolicy 造可复现的边界参照架构，把评估对象从模型分数改成边界是否守住。"),
     ("解决什么痛点", "prompt injection eval 只报模型抵抗力，说不清真实泄露会不会发生；换模型就要重测、阈值随时漂。"),
     ("值不值得", "设计 agent 沙箱与评测的值得照它的边界清单（签名权重、DNS 白名单、仅工具出口）；样本只有 6 个小模型、15 个任务，结论是架构论证不是统计。")]),
]

CATS_AI = [("🧠 模型与研究", "🧠", brain), ("🧩 Agent & Skill", "🧩", agent_skill),
           ("🧭 Agent 工具链", "🧭", toolchain), ("🏖️ 沙箱与运行时", "🏖️", sandbox),
           ("🛠️ AI 工程落地", "🛠️", engineer), ("💡 观点与好文", "💡", opinion),
           ("🛡️ 安全与治理", "🛡️", security)]

# ---------------- 基础设施板块 ----------------
k8s_ai = [
 it("Kueue v0.21 接入 Karpenter CapacityBuffer：真实容量到位才准入作业，配额不再被 Pending Pod 锁死",
    "https://kubezilla.io/kueue-karpenter-capacitybuffers/", "K8s", "Kubezilla",
    "Karpenter 不实现 ProvisioningRequest，Kueue 以前只按配额准入，Pod 随后 Pending 等节点，等不到就锁死配额。Kueue v0.21 改用 SIG Autoscaling 的 CapacityBuffer API（autoscaling.x-k8s.io/v1alpha1，Karpenter 已支持）做准入检查：用 CapacityBufferConfig 指定 managedResources（如 nvidia.com/gpu）与 timeoutSeconds（示例 600 秒），等不到容量按超时处理。两个 API 目前都是 alpha，官方 Kubernetes 博客在 12 月 8 日发布。",
    [("能做什么", "把 Karpenter 的按需扩容接进 Kueue 准入链：有容量才放作业、超时可退，配额不被排队任务占住。"),
     ("解决什么痛点", "GPU 批任务被 Kueue 准入后卡在 Pending，配额被无法运行的任务锁死（假排队）。"),
     ("值不值得", "Kueue + Karpenter 跑 GPU 批任务的集群值得先在测试集群试；alpha API，需要 Kueue v0.21 与带 CapacityBuffer 支持的 Karpenter。")]),
 it("vLLM-Ascend 在 64 昇腾 NPU 上测 DeepSeek-V4.1-Flash：DEP64 达 6,604 tok/s/NPU，decode step 30.13→15.80ms",
    "https://vllm.ai/blog/2026-12-14-atlas-950-superpod-deepseek-v41-flash", "K8s", "vLLM",
    "vLLM 博客：在 64 张昇腾 NPU（8 节点 Atlas 950 SuperPoD）上用 vLLM-Ascend 测 DeepSeek-V4.1-Flash 的 128K/1K decode；同一 32 并发/NPU 下 DEP8→DEP64 输出吞吐 3,409.63→6,604.65 tok/s/NPU（+93.7%），平均 decode step 从 30.13ms 降到 15.80ms。DEP64 即 DP64+EP64+TP1，模型 384 路由专家、每 rank 一份副本即每 NPU 7 个物理专家，配 W4A4 与 DSpark 投机解码（每步 3 个 draft token、合成接受长度 3.25）。",
    [("能做什么", "在国产 NPU 上测大规模专家并行的 decode 扩展性：DEP 越大每卡吞吐越高、单步耗时减半。"),
     ("解决什么痛点", "大 MoE 在昇腾 NPU 上的 decode 扩展性缺少公开数据，选型只能靠猜。"),
     ("值不值得", "评估昇腾推理的团队可拿这组数字去问供应商细节；只是 64 卡单模型 benchmark，不含 prefill、长稳与成本，且 W4A4、forced balanced routing 是受限设置。")]),
]

k8s_core = [
 it("GKE granular NAT 预览：按命名空间分配固定出口 IP，不再维护每命名空间代理机群",
    "https://cloud.google.com/blog/products/networking/gke-granular-nat/", "K8s", "Google Cloud",
    "GKE 推出 granular NAT 预览（Standard 与 Autopilot）：建在 Cloud NAT 的 source-based NAT 规则上，把源地址粒度下沉到 Kubernetes namespace，用两个集群级自定义资源配合（CloudNATGateway 由网络/平台团队定义网关与 IP 管理，namespace 侧声明绑定），为每个命名空间分配专用静态公网 IP 或私有 NAT 子网；替代每命名空间代理机群或手工 ip-masq-agent CIDR 例外。",
    [("能做什么", "命名空间级固定出口 IP/私有 NAT 子网，用原生 CR 声明，无需 proxy fleet。"),
     ("解决什么痛点", "合作方、支付与受监管系统要求白名单源 IP，而 Pod 节点漂移、节点级 NAT 又区分不了同节点不同命名空间。"),
     ("值不值得", "GKE 上对接外部白名单的团队值得申请预览；依赖 GKE Dataplane V2 与 Cloud NAT，其他集群还得自建 egress gateway。")]),
 it("CNCF：从 NGINX Ingress 迁到 Gateway API 哪些知识仍适用——NGF 的流量切分、角色分离与可观测性",
    "https://www.cncf.io/blog/2026/12/14/what-carries-over-from-nginx-to-gateway-api-and-what-comes-next/", "K8s", "CNCF Blog",
    "F5 的 Gee Chow 以 NGINX Gateway Fabric（NGF，Apache 2.0，数据面是 NGINX）为例回答迁移：HTTPRoute 的 90/10 权重流量切分在 NGF 底层用 NGINX 的 split_clients；upstream keepalive/timeout、nginx -T、OpenTelemetry 逐路由 tracing 与 Prometheus 指标等运维习惯仍然可用；Gateway 与 HTTPRoute 分离给出平台团队管网关、业务团队管路由的角色分工（可限制哪些 namespace 能挂共享 Gateway）。另提醒「NGINX on Kubernetes」对应三个开源项目，其中一个已退役。",
    [("能做什么", "用 Gateway API 标准资源做灰度与多团队共享网关，同时保留 NGINX 配置与观测习惯。"),
     ("解决什么痛点", "Ingress 注解把路由与网关配置耦合，难做多团队职责分离与跨实现移植。"),
     ("值不值得", "计划从 Ingress 迁 Gateway API 的团队值得看它对角色边界与迁移落差的拆解；立场是 NGINX 实现，比较其他实现要自己验证。")]),
]

cloudnative = [
 it("BuildKit v0.35.2 安全版：拒绝畸形 LLB mount，防临时文件越界写与 Git tag 缓存投毒",
    "https://github.com/moby/buildkit/releases/tag/v0.35.2", "K8s", "BuildKit",
    "v0.35.2 全是安全修复：拒绝前端发来的畸形 LLB mount 操作以防 buildkitd 崩溃；阻止恶意客户端或构建上下文把临时文件写到 state 目录外；拒绝本地源传输里的非法根条目；校验拉取的 Git tag 指向服务端声明的 commit，防恶意服务端污染构建缓存或误导签名验证（含 GHSA-629v-58qm-3gw6、GHSA-43mw-2ggh-m759、GHSA-vwjg-v86h-w7hx、GHSA-9524-c648-7r6j 等 5 个 GHSA）。",
    [("能做什么", "修补构建期跨租户越界写、buildkitd 崩溃与 Git 源投毒的路径。"),
     ("解决什么痛点", "共享构建集群里恶意前端或恶意 Git 服务端可影响其他构建。"),
     ("值不值得", "跑共享 buildkitd 或 remote driver 的尽快升；单机个人构建受影响小。")]),
]

CATS_INFRA = [("🤖☸️ K8s × AI", "🤖☸️", k8s_ai), ("☸️ K8s 核心技术", "☸️", k8s_core),
              ("☸️ 云原生周边", "☸️", cloudnative)]

sections = [
  {"label": "🤖 AI 板块", "categories": [
      {"label": lab, "title": lab, "emoji": em, "items": items} for lab, em, items in CATS_AI]},
  {"label": "☸️ 基础设施板块", "categories": [
      {"label": lab, "title": lab, "emoji": em, "items": items} for lab, em, items in CATS_INFRA]},
]

flash = [
  dict(title="openai/skills：Codex 的官方 Skills Catalog 仓库进入 GitHub Trending",
       url=U("https://github.com/openai/skills"), source="GitHub Trending"),
  dict(title="AWS Ops Agent for FinOps（preview）：跨 AWS Organizations 用自然语言查资源级成本",
       url=U("https://aws.amazon.com/blogs/aws/aws-ops-agent-for-finops-preview"), source="AWS News"),
]

brief = {
 "brand": "AI & 基础设施早报",
 "date_label": "2026 年 12 月 15 日 · 星期二",
 "kicker": "第 083 期 · 编辑手记",
 "issue": 83,
 "hint": "👆 点击任意条目摘要区域，展开「值不值得深入」的判断",
 "footer": "由 Hermes 自动汇编 · 每日 08:30 更新",
 "lead": "今天的主线是「把 agent 放进边界」：无问芯穹把 RSI 思路落进算力底座（线上推理成本 1/20、HIKER 算子智能体在 SOL-ExecBench 四赛道第一），Modal 把 Windows Server 2025 microVM 做成可并发开的沙箱给 Computer Use 用；模型侧 DeepSeek-V4.1-Flash-1214 由英伟达 GPU 与昇腾 950DT 联合训练、把 CUA 接进 Codex/Claude Code/OpenCode，AWS Greenlight 则把 agent 的规则写成可形式化验证、在网关外部强制执行的策略。工具链 Claude Code v2.1.347 补上 /eval-builder 与企业 IdP 登录，Orca v1.4.310 上线多窗口与 Telegram 连接器；基础设施侧 Kueue v0.21 借 CapacityBuffer 接住 Karpenter 的按需扩容。",
 "highlights": [H1, H2],
 "sections": sections,
 "flash": flash,
}

def walk(b):
    yield ('highlight', b['highlights'])
    for s in b['sections']:
        for c in s['categories']:
            yield (c['label'], c['items'])
    yield ('flash', b['flash'])

n = 0
for where, items in walk(brief):
    for i in items:
        n += 1
        assert i.get('title'), f'missing title in {where}'
        assert i.get('url'), f'missing url in {where}'
        assert i['url'] in BY_URL, f'foreign url {i["url"]}'
        if where != 'flash':
            assert i.get('summary') and len(i['summary']) > 40, f'short summary {i["title"][:30]}'
            assert len(i.get('detail', [])) == 3, f'detail rows {i["title"][:30]}'
            for d in i['detail']:
                assert d['key'] in ('能做什么', '解决什么痛点', '值不值得'), d['key']
                assert len(d['value']) > 20, f'weak detail {i["title"][:20]}'
for s in brief['sections']:
    for c in s['categories']:
        assert c.get('title') and c.get('emoji'), c

json.dump(brief, open('briefing.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
print('items:', n, 'categories:', sum(len(s['categories']) for s in brief['sections']))
print('per cat:', [(c['title'], len(c['items'])) for s in brief['sections'] for c in s['categories']])
