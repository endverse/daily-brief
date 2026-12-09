#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Build briefing.json for issue 077 (2026-12-09). URLs are looked up from processed.dedup.json."""
import json, sys, os

BASE = "/Users/endverse/code/endverse/daily-brief/"
items = json.load(open(BASE + "processed.dedup.json", encoding="utf-8"))
BY_URL = {i["url"]: i for i in items}

def U(frag):
    """Return the exact URL from processed.json whose URL (or title) contains frag. Machine-copied, never typed."""
    hits = [i["url"] for i in items if frag in i["url"]]
    if not hits:
        hits = [i["url"] for i in items if frag.lower() in (i.get("title") or "").lower()]
    if len(hits) != 1:
        sys.exit(f"AMBIGUOUS/MISSING url for {frag!r}: {hits[:5]}")
    return hits[0]

def S(frag, n=3):
    """Source label from processed item."""
    return BY_URL[U(frag)].get("source") or ""

D = lambda a, b, c: [{"key": "能做什么", "value": a},
                     {"key": "解决什么痛点", "value": b},
                     {"key": "值不值得", "value": c}]

# ---------------- highlights ----------------
hl_strands = {
 "title": "AWS 开源 Strands Factory：把分诊、修 bug、审 PR 拆成一套可跑起来的「软件工厂」",
 "url": U("Strands 团队开源 Factory"),
 "summary": "亚马逊云科技 Strands 团队把内部做法整理成 Strands Factory 参考架构开源，基于 Strands Harness 与 Harness SDK，跑在客户自己 AWS 账户的 Bedrock AgentCore Runtime 上。它接 issue 分诊、复现漏洞、写修复、审 PR、依赖升级、起草发布说明，部分任务按定时跑；入口包括 GitHub @提及、GitHub Actions、Slack、Web UI、CLI 和支持 ACP/MCP 的编辑器，会话按 issue、PR、Slack 话题分别持久化。安全边界是这套设计里最硬的部分：凭证、会话、记忆留在不可执行 shell 的 agent 运行时里，模型生成的命令只在带 shell、git 和 40 GiB 持久卷的沙箱里执行，没有沙箱就拒绝启动。在 GitHub 上它按外部贡献者处理——fork 提 PR、合并前必须人工批准、写操作受白名单限制。编排器没有固定工作流图，自己决定何时派生子 agent、用哪个模型档位；子 agent 拿全新上下文和简短简报，停止后由持同样工具的评审者复核，最多退回三次。项目目前标注为实验阶段。",
 "note": "要点：技能 = 执行流程 + 角色定义 + 写着验收标准的 GOALS.md；代码评审不只读 diff，怀疑有问题时会先在 base 与 head 上做同样的验证再下结论；Strands 这条 AgentCore 路径不是硬限制，Rust 版 Harness/SDK 可打包进任意环境（AWS 的 Morgan Willis 明确回复可跑 Lambda）。",
 "tag": "案例",
 "source": S("Strands 团队开源 Factory"),
 "oss": True,
 "detail": D("开源的是一套可运行的参考架构，不是库：AgentCore Runtime 跑 agent、沙箱跑命令、AgentCore Memory 存团队与个人记忆、GitHub 身份受限、技能里写死验收标准。",
            "自建 agent 流水线时最难的不是写 prompt，而是「让 agent 有权限干活但不能乱来」——它把凭证与执行面拆成两层，并用外部贡献者模型把写权限关进 PR 流程。",
            "如果你在给公司搭内部 coding agent/自动化流水线，这套两级隔离 + 技能验收标准 + 三次退回的评审回路是可直接借鉴的结构；注意它是参考架构且实验阶段，落地要自己补审计与配额。"),
}

hl_aup = {
 "title": "Anthropic 12 月 8 日新版 Usage Policy：新增「禁止研发密码学攻击」",
 "url": U("/legal/aup"),
 "summary": "Anthropic 的 Usage Policy 在 2026 年 12 月 8 日换版（上一版 11 月 12 日生效），新增一节「Do Not Develop Cryptographic Attacks」：禁止用 Claude 开发新的或改良的、破解现实系统中广泛部署加密的方法（含遗留与已弃用方案），也禁止开发求解这些加密所依赖数学问题的新方法。豁免写得很明确——学习、教学、解释已发表工作，使用或实现加密，设计新的加密方案，以及无关的数学研究，都不在禁止范围。配套护栏已上线 Claude Opus 5.5、Fable 5.2、Mythos 5.2，命中请求会被标记为 cryptanalysis；官方称预计影响不到 Opus 会话的 0.006%。这条对所有用户生效，包括 Cyber Verification Program 的成员。官方同时承认会误伤：新加密方案设计、以及与之重叠的数论与计算复杂性研究可能被拦，鼓励通过 Claude Code 的反馈通道报误判。",
 "note": "要点：与上一版（11-12 生效）逐条对比，正文唯一新增就是这一节；Resell/proxy、绕过封号另开账号、用消费订阅转售 API 这些「平台滥用」条款在 11 月版里已经存在，不是这次新增。",
 "tag": "政策",
 "source": "Anthropic",
 "detail": D("政策文本新增一条通用禁令 + 三款模型上的实时护栏，命中即打 cryptanalysis 标记；豁免覆盖教学、实现加密、设计新方案与无关数学研究。",
            "以前「让模型帮忙审加密实现、找协议弱点」处在灰色地带，现在被明确划成两类：可以审实现和找 bug，不可以产出新的破译方法。做安全评审、密码学工程、agent 自动化代码审计的团队需要重写任务边界。",
            "对普通业务开发基本无感；但如果你把 agent 用在安全审计或密码学相关代码上，要预期偶发误杀，并把「解释已发表攻击」与「研发新攻击」在 prompt 与流程上分开写，避免整段任务被护栏打断。"),
}

# ---------------- AI board ----------------
cat_models = {"emoji": "🧠", "title": "模型与研究", "en": "Models & Research", "items": [
 {
  "title": "MiniMax-M4：2.74T 总参 / 66B 激活的开源多模态 MoE，KV cache 直接下沉到 SSD",
  "url": U("2612.11484"),
  "summary": "MiniMax 放出 M4：开源权重、原生多模态 MoE，2.74T 总参数、每 token 激活 66B、1M token 上下文。省算力的手段有三处值得记：MSA2（MiniMax Sparse Attention 2）配合 MFlashKV，把运行时 KV cache 直接卸载到 SSD 而不显著牺牲延迟，正面解 HBM 容量瓶颈；训练上先 scale-out 到多个集群由领域专家并行训专用模型，再用多教师 on-policy 蒸馏（MOPD）合回一个统一模型。官方给出的落点是长程编码与 agent 任务上的竞争力，以及在昇腾 950DT 上的推理效率。",
  "tag": "开源模型",
  "source": S("2612.11484"),
  "oss": True,
  "detail": D("2.74T/66B 激活 + 1M 上下文的开源多模态 MoE；MSA2 + MFlashKV 让 KV cache 落 SSD；MOPD 把多个领域专家模型蒸馏成一个。",
            "长上下文推理的显存墙：1M 上下文下 KV cache 吃满 HBM，只能靠加卡；把 KV 放 SSD 是不加卡换吞吐的一条路，代价是延迟与 SSD 寿命。",
            "关心「单机能不能扛长上下文」的话值得读它的 KV 卸载与稀疏注意力细节；但 2.74T 的权重不是自建集群能碰的，实际价值在架构思路与蒸馏方法论，不在拿来即用。"),
 },
 {
  "title": "Finance Last Exam：28 个长程金融任务、89 道红线门，8 个前沿模型硬门后全部跌破 40 分",
  "url": U("2612.10511"),
  "summary": "新基准 Finance Last Exam 由买方大基金、投行、咨询、资管与保险的资深从业者共同出题，覆盖 PE 与基本面研究、投行、资管与风险、战略咨询与商业尽调、保险精算五个方向，横跨七个全球与中国市场。规模是 28 个长程任务、1346 个原子检查，其中 89 个是硬红线门；每个任务由一句简短派单加详细 playbook 组成，跑在 1-587 个文件的离线数据室里，检查项按五个能力维度和「机械/判断」两种模式打标。评分用三家族盲评陪审团（净偏差 <0.5pp，3 个黄金包 14 道门上零误杀）。结果是硬门把 Brief 得分从 49.8 压到 27.6，8 个模型没有一个达到 40/100。",
  "tag": "基准",
  "source": S("2612.10511"),
  "detail": D("把机构里的真实作业（尽调、估值、精算）拆成可机检的长程任务，带 89 道「答案错了就直接判死」的红线门，并区分机械核对与判断类检查。",
            "通用金融 QA 基准已经被刷饱和，看不出模型能不能在真实工作里交付；这个基准的价值是证明「能答对题」和「能交付一份可被资深评审接受的作业」之间差着 20 分以上。",
            "做量化/金融方向 agent 的话，这是目前最贴近真实作业的评测口径，值得看它的 rubric 设计（红线门怎么定、判断类怎么判）；不必指望模型现在就能过。"),
 },
]}

cat_agent = {"emoji": "🧩", "title": "Agent & Skill", "en": "Agents & Skills", "items": [
 {
  "title": "DejaVuBench：跑 600 万到 3500 万 token 的长任务流，现有 agent 记忆机制被判「不可靠」",
  "url": U("2612.10884"),
  "summary": "DejaVuBench 造了六套超长程任务（数据科学、金融与 API 工作流、运维工单、算法优化、软件工程），单次运行会处理 600 万到 3500 万新 token，远超 1M 上下文，中途还插入策略变更与无关打断。研究比较了两种经验迁移：跨同类任务流的持续学习，和同一任务重复尝试的自我改进；在九个前沿与开源模型上把 in-context learning 与外部记忆系统对打。结论很直接：被评估的记忆机制对长任务流都不可靠——成功率随随机种子大幅波动，保留的经验差异会跨运行持续放大；外部记忆能降低探索成本，但不稳定提升成功率；记忆式自我改进也不保证有效，收益取决于模型能力与验证器反馈的细度。",
  "tag": "基准",
  "source": S("2612.10884"),
  "detail": D("六套 6-35M token 的超长任务流，中途插入策略变化与无关中断，同时测持续学习与自我改进，横跨九个模型比较 in-context 与外部记忆。",
            "「给 agent 加个记忆库就能越用越聪明」是目前最流行的叙事之一，但这个大规模实验显示收益不稳定、方差大，甚至会因保留的错误经验拖累后续运行。",
            "如果你在设计长期运行的 agent（定时任务、值班、持续改代码），这份结论比任何记忆方案都该先读——先确认你的验证器反馈够细，再谈记忆；否则记忆只会放大噪声。"),
 },
 {
  "title": "Hugging Face 把 RL 训练塞进真实 harness：Qwen3.8-27B 在 Pi 里 pass@1 从 39% 到 55%，token 还少一半",
  "url": U("Harness 适配器"),
  "summary": "Hugging Face 公开了一套可复现的 harness 适配器训练方案：基础模型冻结，只在特定 agent 框架（harness）里用 RL 训小型 LoRA，跑的是真实发布的 harness 而不是重写的 agent 循环，训练信号取自 harness 与 vLLM 之间记录的 token。Qwen3.8-27B 在 Pi 里跑 Terminal-Bench 2.1，pass@1 从 39% 提到 55%，每题 token 从约 2.9K 降到 1.5K，原因是工具调用更少、首次尝试就成；SWE-bench Pro 最难的 51 个任务上从 39.2% 提到 64.7%，每个适配器在两块 B200 上训练。发布物包括 Pi、OpenCode、Hermes Agent 三套适配器、一个 rank-96 超级适配器（三个 rank-32 拼接后强度减半）、GGUF 版本与训练任务。团队也明确警告不要跨 harness 比分数，因为 Pi 默认做上下文压缩而另两个不做。",
  "tag": "训练方法",
  "source": S("Harness 适配器"),
  "oss": True,
  "detail": D("在未修改的生产 harness 里做 RL，只训 rank-32 LoRA，把「模型 + 框架」当成一个整体优化；合并超级适配器时要把权重强度减半，否则输出过于简略反而掉点。",
            "通用模型放进具体 agent 框架后准确率与 token 效率都会掉：工具调用格式、上下文压缩策略、系统提示都是框架特有的，微调模型而不是改框架才治本。",
            "如果你在固定一个 agent 框架（Claude Code/Codex/OpenCode 这类）跑业务，这条路线意味着可以用 27B 级开源模型 + 小适配器逼近闭源效果；代价是要有 B200 级训练资源和真实的交互轨迹数据。"),
 },
 {
  "title": "Strands Evals 给 Skills 加了三个评估器：选没选对、有没有照着做、到底加载没加载",
  "url": U("Strands Evals 与 Amazon Bedrock"),
  "summary": "Skills 把流程、工具绑定与护栏封装成可复用单元，但也带来一种传统的输出指标抓不到的失败：agent 选对了 Skill 却跳过其中若干指令，最终照样给出流畅合理的答案。Strands Evals SDK 与 Bedrock AgentCore Evaluations 因此新增面向 Skills 的评估器：Skill Selection Accuracy 对每个被调用的 Skill 判「是否适合当前任务」并给二元结果；Skill Instruction Following 依据各规定步骤的执行证据给五级评分；Strands Evals 另有一个确定性检查 Skill Invoked，判断指定名称的 Skill 是否真的被加载。评估输入是执行轨迹或 OpenTelemetry Trace，因此可以和现有的可观测链路复用。",
  "tag": "评估",
  "source": S("Strands Evals 与 Amazon Bedrock"),
  "detail": D("三个评估器分别管路由（选对没）、遵循（照做了没）与加载（确定性检查），输入是 trajectory 或 OTel trace，输出二元/五级评分。",
            "Skill 体系的失败是静默的：答案看起来对，但流程没走、护栏没用上。只看最终回答质量的评测完全发现不了，这类问题在合规检查、发票核对这种场景里是致命的。",
            "如果你在维护一套 skill 库（内部规范、PR 流程、脱敏流程），这三个维度基本就是把「skill 有没有生效」变成可回归的指标；接 OTel 就能挂到现有看板上，值得直接抄指标定义。"),
 },
]}

cat_tools = {"emoji": "🧭", "title": "Agent 工具链", "en": "Agent Toolchain", "items": [
 {
  "title": "Claude Code v2.1.340：企业侧收口——配额档位可锁、网关校验组织配置、审计带 IP 与 UA",
  "url": U("v2.1.340"),
  "summary": "这一版重心明显从「多给能力」转向「企业可控」。managed settings 新增 lockedEffortLevel，管理员可以锁死组织的推理档位；用 Vertex AI 且在 Anthropic 企业管理员控制台纳管的组织，可以在 /login 里直接用 Google 登录，不必再配自己的 gcloud 凭证。Gateway 侧新增 managed.require_loaded_settings——没加载组织配置的客户端请求直接拒；审计事件里补上登录事件和每个请求的 IP 与 user agent。修复清单里有几条实打实的：Code Mode 读写文件超过 20 秒会中断的问题改成最多等 5 分钟；被杀的 grep/diff 不再被误报成「无匹配」；Intel Linux 容器在 Apple 芯片 Mac 上崩溃已修；远程 MCP 慢响应后工具不再永久不可用。另有前瞻提醒：4 个设置项 Claude Desktop 将在 2026 年 12 月 17 日停止接受（如 chatTabEnabled），启动时会告警。",
  "tag": "版本",
  "source": S("v2.1.340"),
  "detail": D("托管设置锁推理档位、Gateway 强制加载组织配置、审计补 IP/UA 与登录事件；同时修了一批 Code Mode 与 MCP 的超时与假失败问题。",
            "企业落地 Claude Code 的卡点一直在治理面：谁用了什么档位、请求从哪来、有没有绕过组织策略。这一版把这三件事变成可配置项与审计字段。",
            "如果你在给团队推 Claude Code，lockedEffortLevel + require_loaded_settings 是控制成本与合规的两个开关；注意 12-17 的 Desktop 设置项废弃，会打到用 chatTabEnabled 的托管配置。"),
 },
 {
  "title": "OpenCode v2.4.6：read 工具能直接读 15 种音视频，媒体超限自动裁剪而不是整轮失败",
  "url": U("v2.4.6"),
  "summary": "v2.4.6 把多模态输入做实了：read 工具在 Gemini 原生路由（generate-content 与 interactions）上可直接读 15 种受支持的音频与视频格式，配滚动媒体预算（从 60 MiB/4 段降到 30 MiB/2 段）和按体积估算的压缩 token。更实用的是自动恢复：供应商以「附件太多」或「请求体过大」拒绝时，会话会先裁掉较早的内联媒体再回退到压缩，而不是整轮报错；带密码的 PDF 在发送前就被拦下。Code Mode 新增 classify 工具（有决策模型时可用），JS 引擎 psychoscript 从 0.11.0 升到 0.15.0。企业侧新增 managed policy，可拒绝 experimental.server.pair，从而关掉配对链接、配对会话、非 loopback 请求与远程隧道，只保留本地访问。破坏性变更：移除了实验性 model_speeds 开关与 /speed、/fast 命令。",
  "tag": "版本",
  "source": S("v2.4.6"),
  "detail": D("15 种音视频内联读取 + 滚动预算；媒体/体积超限自动裁剪恢复；classify 决策工具；企业策略可整体关闭远程配对。",
            "agent 处理长会话时最常见的硬失败就是「附件太多/请求太大」直接中断，以及把音视频先转文本再喂的低效链路。",
            "做多模态 agent 或需要企业内网只允许本地访问的话，这一版的两项（媒体预算恢复、pair 策略）都值得跟；但 v2.4.x 迭代极快，升级前先看 breaking：/speed 系列已删。"),
 },
 {
  "title": "opencode-native 0.1.0-preview.3：Rust 重写的 TUI，25k 条消息的会话按 Home 毫秒级跳顶",
  "url": U("cli-rs-v0.1.0-preview.3"),
  "summary": "OpenCode 放出了 Rust 重写的终端客户端 opencode-native，外观与操作跟原 TUI 一致，复用同一个 server（下载包内自带），可以理解为把 Node 侧的前端换成原生二进制。preview.3 的重点全在内存与响应：活动会话只保留滑动窗口式的历史分页，不再把整份 transcript 读进内存，25k 条消息的会话按 Home 能毫秒级跳到开头且内存不尖峰；后台标签与未查看的子 agent transcript 会被驱逐，多标签重负载下静止内存压到 100MB 以下。另外做了零帧空闲流式、提示历史里的图片改为落盘而非内联 base64、导出与复制 transcript 移到 UI 线程外。目前只在 Linux x64 实际验证过，macOS/Windows/arm64 是同样方式构建但未实测，也没有 Alpine 等 musl 构建。",
  "tag": "预览",
  "source": S("cli-rs-v0.1.0-preview.3"),
  "oss": True,
  "detail": D("Rust TUI 复用同一 server；滑动窗口历史 + 后台标签驱逐，静止内存 <100MB；图片落盘、导出离主线程。",
            "长会话 agent 的桌面端普遍越用越卡：内存随 transcript 线性增长，多标签与子 agent 一起开就爆。",
            "如果你每天在超长会话里翻历史，这个预览版的收益很直观；但它是 preview 且只在 Linux x64 验证过，生产环境先别切。"),
 },
 {
  "title": "Orca v1.4.299：账号用量条进设置页，WSL 项目一键搬回 WSL 主机",
  "url": U("v1.4.299"),
  "summary": "Orca 这一天连发三版（297/298/299），合并看是三件事：保存的 Claude 与 Codex 账号卡片在设置里直接显示用量条，读数过期可手动刷新，账号能就地改名，额度用尽时「Use reset」的表现跨 agent 统一；自动切换账号前会先校验登录是否还有效，登出状态会被记住直到该账号重新登录。Windows 侧可以把 \\\\wsl.localhost 下的项目搬到 WSL 主机，并修复此前阻断搬迁的 worktree 链接，这对 WSL 上跑 agent 的人是刚需。Antigravity 回复中途发的消息会立即送达并落在 agent 读取的位置，步骤列表也像 Claude/Codex 一样显示成 Tasks 卡片。另外 floating workspace 支持完整标签行与分屏，文件浏览器可用 Cmd+F 搜索。",
  "tag": "版本",
  "source": S("v1.4.299"),
  "detail": D("多账号用量可视化 + 切换前校验 + 登出状态记忆；WSL 项目搬迁与 worktree 链接修复；Antigravity 中途插话即时生效。",
            "多账号（个人/团队/多个订阅）并行跑 agent 时，最容易踩的是「切到一个已失效的登录」和「不知道哪个账号还剩多少额度」。",
            "如果你同时挂多个 Claude/Codex 账号跑不同项目，用量条与切换校验能省掉不少试错；WSL 那条只影响 Windows 用户。"),
 },
]}

cat_sandbox = {"emoji": "🏖️", "title": "沙箱与运行时", "en": "Sandboxes & Runtimes", "items": [
 {
  "title": "gVisor 20261207.0：systemd 容器不再需要 --privileged，沙箱启动拆成 6 个阶段可测",
  "url": U("release-20261207.0"),
  "summary": "这一版最实用的一条是「不带 --privileged 也能跑 systemd 容器」——以往要在 gVisor 里跑 systemd 基本等于放弃隔离，只能开特权模式，现在这条限制去掉了，对把 agent 执行环境做成「完整 Linux 系统」的做法是直接利好。网络与调度侧也有一批硬改动：runsc 的启动基准 BenchmarkSandboxBoot 改走 CLI 并把启动拆成 6 个阶段分别上报，便于定位慢在哪；为页表更新预留 KVM vCPU；overlay 的 copy-up 上层文件改以 O_RDWR 打开以便 mmap；overlay 在目录同步、回溯读与 workdir 上校验创建者 domain；netgofer 打开宿主 FIFO 用 O_NONBLOCK；整个网络栈切到 netip 类型。GPU 侧补登了 NVIDIA 驱动 580.196.11，另外修了 fdbased dispatcher 的幂等释放与宿主包环的解映射。",
  "tag": "版本",
  "source": S("release-20261207.0"),
  "oss": True,
  "detail": D("systemd 容器免特权运行；sandbox 启动 6 阶段基准；KVM vCPU 预留、overlay copy-up 与 domain 校验、netip 化网络栈；nvproxy 支持 580.196.11。",
            "agent 沙箱里跑 systemd/init 类工作负载时，要么开特权（隔离白做），要么跑不起来；启动时间也长期是个黑盒，慢在哪说不清。",
            "如果你用 gVisor 承载 agent 执行环境，免特权 systemd 与 6 段启动基准是这版最值得跟进的两处；注意这仍是常规周更，想稳就等下一个 20261214 线。"),
 },
]}

cat_landing = {"emoji": "🛠️", "title": "AI 工程落地", "en": "AI in Production", "items": [
 {
  "title": "Google 内部 BugFixAgent：双向单测证明补丁有效，一条知识条目把修复从 17 分钟压到 5 分钟",
  "url": U("bugfixagent-uses-gemini"),
  "summary": "Google AI & Infrastructure 团队公开了内部 BugFixAgent 的做法：把安全扫描发现、sanitizer 崩溃与线上 crash 报告，变成带测试、可评审的代码改动，底层用 Gemini 模型。它不是「让模型写个 diff」——评审者要的是证明：改动确实修了缺陷、没弄坏调用方、没踩团队里那些不在单个文件里的约定。三个机制撑起这份信任：双向单测（前向检查：打上补丁后编译通过且新旧测试都过；反向检查：回退改动但保留新回归测试，必须失败），知识库（按错误类别与缺陷模式索引，只检索同类条目，更新走 agent 生成 + 人工批准的回路），以及仓库绑定（把团队特有规则写进入口）。效果上，一个输入校验 bug 的修复从 17 分钟、9 次提交，降到 5 分钟内、1 次提交，步骤少 78%，修复质量不变。",
  "tag": "案例",
  "source": S("bugfixagent-uses-gemini"),
  "detail": D("双向验证把「测试通过」变成「补丁是必要的」；结构化知识库按缺陷类别检索并人工批准入库；仓库绑定承载团队约定；最终仍由人评审合并。",
            "自动生成补丁的瓶颈不是生成，是评审信任成本：一个看起来对的 diff 会让评审者花更多时间去验证，反而更慢。",
            "做内部修 bug / 漏洞修复 agent 的话，双向测试（回退后必须失败）这个门是最值得直接抄的一条，它顺手把「测试写空了」这种自欺也挡住了；知识库部分要注意人工批准，否则会积累噪声。"),
 },
 {
  "title": "Airwallex 的实时风控特征工程：Chronon 定义一次，tiles 预聚合 + Bigtable 扛在线检索",
  "url": U("airwallex-ships-real-time-ai"),
  "summary": "跨境支付平台 Airwallex 的实时反欺诈与风控模型要在多个区域同时跑几万个特征，痛点是「历史训练数据、实时流更新、低延迟在线服务」三者必须一致，而模型逻辑还在不停变。它用 Google 的托管实时 ML 数据平台 Zipline（基于开源 Chronon 引擎）把特征定义收敛成一份：源数据、实体键、聚合、时间窗口写一次，同时驱动历史回填、定时计算、流式更新与在线检索，不再为每个新信号另建一套管道和 serving 客户端。在线侧的关键设计是 tiles——Chronon 把每个实体的事件按可配置粒度预聚合成时间桶，请求时只需从 Bigtable 取相关桶，减少了每次决策要做的计算；日批任务建历史基线，流式任务持续更新近期桶，基线与流状态分表存放。监控把计算、新鲜度、数据质量与存储健康串起来，能从源数据一路追到在线检索。",
  "tag": "案例",
  "source": S("airwallex-ships-real-time-ai"),
  "detail": D("一份特征定义同时驱动回填、流算与在线取数；预聚合 tiles 存 Bigtable，按决策所需时间窗取桶；Bigtable 用 Data Boost 隔离重读、GC 后台清过期 tile、时间戳过滤在读取时生效。",
            "金融实时决策里最贵的不是模型，是特征一致性：训练与线上窗口对不上，模型离线指标再好也会在线上崩；每加一个信号就加一套管道则会失控。",
            "这是少见的「金融风控 + 实时特征平台」一手拆解，对量化/支付场景的特征版本化与延迟预算很有参考价值；但它绑定 GCP（Zipline + Bigtable），自建替代要自己解决流批一致与预聚合。"),
 },
 {
  "title": "本地 Qwen4 35B 顶替前沿模型的实测：能替，但要先学会把需求写满",
  "url": U("local-llm-development-is-here"),
  "summary": "一位开发者用同一份提示词，把「前端 + 后端」的真实工作任务分别交给 Copilot 的 auto 档（解析到 GPT Terra 6.1）和本地跑的 Qwen4 35B A3B（35B 总参、每 token 激活 3B）。规划阶段 Qwen4 更快且质量接近，但漏了安全相关部分；实现阶段 Qwen4 生成速度不差，却因为「猜不准他没写出来的需求」而被反复纠正，最终耗时更长。收尾用 Copilot Review 检查：GPT 的代码 0 个问题，Qwen4 的 2 个问题都是安全问题，根因是规划阶段就没写进去。成本上 GPT 这一轮约 202 credits ≈ 2 美元，本地为 0。作者的结论是半个 yes：能替，但前提是把需求写满、不留空白；省下的实现时间会转移到写更好的需求上，长期看能把 token 支出砍掉约 80%。",
  "tag": "实测",
  "source": S("local-llm-development-is-here"),
  "detail": D("同一任务双模型对照，看规划质量、纠正次数、review 问题数与成本；本地 Qwen4 35B A3B 的速度不落后，差距集中在「补全隐含需求」。",
            "本地模型的真实短板不是写代码，而是猜测意图与主动补齐安全/边界条件；这决定了它适不适合无人值守的自动化。",
            "如果你在评估「把日常开发切到本地模型省订阅费」，这篇给了可复现的实验口径（同 prompt、看 review 结果、算纠正成本）；结论对 agent 场景更重要——需求留白越多，本地模型越容易漏安全项。"),
 },
]}

cat_product = {"emoji": "📊", "title": "产品与商业", "en": "Products & Business", "items": [
 {
  "title": "Nano Banana 3 对开发者开放：1K/2K 原生出图，可直出 8K 与可编辑分层 SVG",
  "url": U("devs-guide-to-nano-banana-3"),
  "summary": "Nano Banana 3 通过 Gemini for business 的 API 对开发者开放，重点从「画得像」转向生产控制：原生 1K/2K 出图，也可把已有素材直接升采样到 2K/4K/8K 并落到 Cloud Storage；支持用二值 mask 做受限编辑、把平面图拆成独立视觉层、生成可编辑的分层 SVG。接口上新增 Interactions API，同时保留原有的 generateContent 调用（模型名 gemini-nano-banana-3）。",
  "tag": "模型",
  "source": S("devs-guide-to-nano-banana-3"),
  "detail": D("分辨率与尺寸可控、mask 局部编辑、图层分解与分层 SVG 输出，走 Interactions API 或原 generateContent。",
            "设计素材进生产流程时，最麻烦的是改一处要重画整张、以及位图无法二次编辑。",
            "做视觉素材流水线（尤其是要交付可编辑源文件）的话，分层 SVG 与 mask 编辑是实用增量；纯生成需求用哪个版本差别不大。"),
 },
]}

cat_opinion = {"emoji": "💡", "title": "观点与好文", "en": "Essays", "items": [
 {
  "title": "OpenAI 用 Codex 组织漏洞响应：判据先行、跨产品并行，人只留定级与决策",
  "url": U("vulnerability-response-with-ai"),
  "summary": "OpenAI 讲了自己怎么用 Codex 组织漏洞响应：在补丁可用之前先跨产品评估风险、验证防御措施，把「发现—定级—验证」串成一条可并行的流水。这类内部流程文章的看点不在模型能力，而在它把安全响应里最耗人的一致性工作（同一套判据反复套到不同产品上）交给 agent 批处理，人只留决策与对外沟通。",
  "tag": "流程",
  "source": S("vulnerability-response-with-ai"),
  "detail": D("用 agent 批量套用同一套风险评估与防御验证判据，跨多个产品并行，人留在定级与决策环节。",
            "安全响应的时间窗里，最贵的是「同一个问题在不同产品上被重复评估一遍」，而漏评一处就是真实风险。",
            "适合作为内部 agent 流程的设计参照（判据先行、人做决策）；不过它是厂商自述，没有量化指标，价值在流程骨架不在结论。"),
 },
]}

# ---------------- infra board ----------------
cat_k8sai = {"emoji": "🤖☸️", "title": "K8s × AI", "en": "K8s × AI", "items": [
 {
  "title": "Kueue v0.21 接上 Karpenter：CapacityBuffer 准入检查让作业等到节点真的有空再放行",
  "url": U("kueue-karpenter-capacitybuffers"),
  "summary": "批处理与 AI/ML 集群常在「按需伸缩」上出问题：Kueue 负责决定作业何时能起，Karpenter 负责加节点，但此前 Kueue 没有向 Karpenter 询问容量的通道，会出现作业已被准入、节点却还没到的情况——作业在 Pending 里空转，配额与队列统计也被污染。Kueue v0.21 引入 CapacityBuffer 准入检查（alpha），通过 Karpenter 支持的 CapacityBuffer API 向 autoscaler 要容量，只有 Karpenter 回报「有位置」之后才真正准入。",
  "tag": "调度",
  "source": S("kueue-karpenter-capacitybuffers"),
  "detail": D("新增一个准入检查阶段：Kueue 调 CapacityBuffer API 申请容量，等 Karpenter 确认可容纳后才放行 Pod。",
            "抢占式扩容下的「假启动」：作业被标记运行却长时间拿不到节点，监控与配额都失真，训练任务还会白等调度窗口。",
            "自建 GPU 池并同时用 Kueue + Karpenter 的话，这个检查直接对着你的痛点；注意是 alpha，先在小队列上验证再放到生产队列。"),
 },
 {
  "title": "vLLM v0.35.0：默认镜像切到 Python 3.14 + CUDA 13.2，Kimi K3.1 Pro 与 Inkling 2 进支持列表",
  "url": U("vllm-project/vllm/releases/tag/v0.35.0"),
  "summary": "这个版本量很大：1709 个提交、571 位贡献者（193 位新人）。基础设施层面所有发布镜像默认从 Python 3.12 升到 3.14，CUDA 默认从 13.0 升到 13.2.1（FlashInfer 0.7.6.post1），ROCm 升到 10.1。模型侧新增 Kimi K3.1 Pro（Blackwell 与 MI355X 全链路可服务，含 P/D 分离与 GQA DSpark 草稿）、Thinking Machines 的 Inkling 2 Small（594B-A17B、1M 上下文）与 Mini、腾讯 HY4/HY4 Flash 多模态、Nemotron Shortcut、DeepSeek-V4.1 在 A100/H100 上的支持等。性能上 GB300 的 GLM-5.3-Flash 默认开 latency_specialized（端到端吞吐 +27%），Qwen4Exp 的 Blackwell FP8 QSA 解码/校验 2.63 倍。破坏性变更要留意：Mamba1 模型与内核移除、lm-format-enforcer 结构化输出后端移除、DBRX/TeleChat 等模型下线、embedding/lm_head LoRA 改为需显式开启。",
  "tag": "版本",
  "source": S("vllm-project/vllm/releases/tag/v0.35.0"),
  "oss": True,
  "detail": D("1709 提交；默认 Python 3.14 + CUDA 13.2.1 + ROCm 10.1；新模型覆盖 Kimi K3.1 Pro、Inkling 2、HY4；GB300/Qwen4Exp 一批内核级提速；24 个安全修复。",
            "自建推理服务的版本管理成本：PyTorch/CUDA/Python 三者版本互相牵扯，模型上新又要求镜像跟着换。",
            "自建 vLLM 的话这版必须做一次兼容性评估（Python 3.14 + CUDA 13.2 是硬迁移），特别是还在用 Mamba1 模型或 lm-format-enforcer 的；纯粹追新模型能力则直接受益。"),
 },
]}

cat_cloudnative = {"emoji": "☁️", "title": "云原生周边", "en": "Cloud Native", "items": [
 {
  "title": "语言运行时该算应用的一部分还是平台的一部分：CNCF 给了三种交付模式的分界线",
  "url": U("is-your-language-runtime-part"),
  "summary": "Dockerfile 第一行 FROM python:3.13 看起来属于应用，但它实际决定了谁拥有运行时、CVE 来了多久能打上补丁、以及多少个镜像要重建。这篇文章横向比较三种交付语言运行时的模式：与应用同镜像（自包含、可移植，但运行时补丁节奏被每个应用的构建流水线绑住）、把运行时提到平台层统一供给、以及混合。判断依据不是技术优劣，而是团队怎么组织——谁能承担补丁责任、谁拥有重建流水线。文章配了可运行的示例。",
  "tag": "实践",
  "source": S("is-your-language-runtime-part"),
  "detail": D("把「运行时归属」显式化：镜像内自带 / 平台统一提供 / 混合，各自配套基镜像策略、准入校验与自动重建。",
            "基础镜像 CVE 爆发时，最常见的窘境是几十个应用各自重建、节奏不齐，平台侧又无法一次性推补丁。",
            "正在定集群基线镜像与准入策略的话，这篇给的是决策框架而不是工具推荐，适合拿去和团队对齐「谁负责运行时补丁」；示例可跑，验证成本低。"),
 },
]}

brief = {
 "brand": "AI & 基础设施早报",
 "date_label": "2026 年 12 月 09 日 · 星期三",
 "kicker": "DAILY",
 "issue": 77,
 "hint": "👆 点击任意条目摘要区域，展开「值不值得深入」的判断",
 "lead": "今天最值得看的是「agent 怎么被装进工程流程」：AWS 把内部的软件工厂开源成一套可运行架构，Google 公开了用双向单测换取评审信任的修 bug agent，Hugging Face 则证明把模型塞进真实 harness 里训比改框架更划算。工具链这边 Claude Code 转攻企业治理、OpenCode 补多模态与原生客户端；沙箱只有 gVisor 一条硬更新，但「免特权跑 systemd」对做执行环境的人分量不轻。政策面 Anthropic 在 12 月 8 日换版，新增禁止研发密码学攻击的条款。",
 "footer": "由 Hermes 自动汇编 · 每日 08:30 更新",
 "highlights": [hl_strands, hl_aup],
 "sections": [
   {"label": "🤖 AI 板块", "categories": [cat_models, cat_agent, cat_tools, cat_sandbox, cat_landing, cat_product, cat_opinion]},
   {"label": "☸️ 基础设施板块", "categories": [cat_k8sai, cat_cloudnative]},
 ],
 "flash": [
   {"title": "microsandbox v0.9.0-rc.2：修 linux-jail-v1 的 supervisor bug 与诊断输出", "url": U("v0.9.0-rc.2")},
   {"title": "gVisor 20261207.1：把 master 上的 seccomp 修复摘到 20261207 线", "url": U("release-20261207.1")},
 ],
}

# ---- validation ----
def walk(o):
    for h in o.get("highlights", []):
        yield h
    for s in o.get("sections", []):
        for c in s.get("categories", []):
            if not c.get("title") or not c.get("emoji"):
                sys.exit(f"category missing title/emoji: {c.get('label')}")
            for it in c.get("items", []):
                yield it

n = 0
for it in walk(brief):
    n += 1
    assert it.get("title"), f"empty title: {it}"
    assert it.get("url") in BY_URL, f"url not from processed.json: {it.get('url')}"
    assert it.get("summary") and len(it["summary"]) > 60, f"summary too short: {it['title']}"
    if it.get("detail"):
        assert len(it["detail"]) == 3, f"detail rows != 3: {it['title']}"
for f in brief["flash"]:
    assert f["url"] in BY_URL, f"flash url not from processed.json: {f['url']}"

json.dump(brief, open(BASE + "briefing.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
print(f"briefing.json written: {n} content items + {len(brief['flash'])} flash")
