# -*- coding: utf-8 -*-
import json, os, sys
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
 title="OpenAI 一次交 12 篇数论论文：扩展黎曼猜想证完并做成 Lean 形式化，1,081 个模块、199,784 行代码通过独立检查",
 url=U("https://www.qbitai.com/2026/12/516751.html"),
 tag="模型", source="量子位", oss=False,
 summary="OpenAI 公开 12 篇数学论文，核心是对任意数域 K 的 Dedekind ζ 函数证明扩展黎曼猜想（ERH），经典黎曼猜想只是 K 取有理数域时的特例，另附 abc、Schanuel、Mumford–Tate 等猜想的结果。用的是一套自研的「算术张量几何」：把 Stepanov 方法与 Bombieri 在有限域曲线上的论证推广到数域，用张量构造替代单个范德蒙德行列式——同一套理论三周前还在处理矩阵乘法的计算复杂度。证明被完整形式化为 Lean：1,081 个模块、199,784 行代码。MIT 数学家 Andrew Sutherland 租了一台 192 核 AMD EPYC 云主机、在断网沙箱里重新编译、检查定理依赖的公理，用 Lean 内核与独立检查器复核，确认只依赖 Lean 的三条标准公理；滑铁卢大学的 Michael Rubinstein 则用 Claude Code 组织多种独立检查器复核。OpenAI 明确表示不主张优先权：5 天前 Anthropic 的 Levent Alpöge 与 Claude 已用 θ 提升给出同类结果。",
 note="要点：12 篇论文，ERH 及其对 Dirichlet/Hecke/Artin L 函数的推论；新理论「算术张量几何」；Lean 形式化 1,081 模块 / 199,784 行；MIT 用 192 核断网机重编译验证，仅依赖三条标准公理；Rubinstein 借 Claude Code 组织复核；OpenAI 不主张优先权（Alpöge+Claude 早 5 天）。",
 detail=[
  {"key": "能做什么", "value": "把「模型提出数学洞见」推进到「机器可检查的证明」：给出 ERH 与多类 L 函数结果，并整包形式化为 Lean，附带可重跑的检查路径（重新编译、公理依赖、独立检查器）。"},
  {"key": "解决什么痛点", "value": "AI 参与数学研究的瓶颈不在生成证明，而在人无法审阅超大规模形式化代码；这次交付的是第三方能在断网机器上重跑的产物，不是自然语言论证。"},
  {"key": "值不值得", "value": "不必跟数论也该看方法：形式化 + 断网重跑 + 公理审计，是验收任何「AI 产出关键结论」的最低标准；同时注意规模已超出人工审阅，核验本身正在变成独立研究方向。"},
 ])

H2 = dict(
 title="Yucca：把 microVM 沙箱内存挂进 CXL 池，跨节点 fork 压到 40–90ms",
 url=U("https://arxiv.org/abs/2612.14394"),
 tag="沙箱", source="arXiv", oss=False,
 summary="agent 用树状或并行搜索探索多条轨迹时，沙箱 fork 是复用执行状态的关键；一旦超出单节点，共享快照只能走分布式文件系统，开销立刻上来。Yucca 把 microVM 沙箱的内存放进 CXL 2.0 内存池，让 agent 在任一中间决策点直接跨节点分叉，状态放在整个机架可访问的内存里而不是 DFS。在真实 CXL 内存池上，远程 fork 耗时 40–90ms，比 E2B + DFS 快 12.1–243.9 倍、比带 CXL 的 Firecracker 基线快 2.5–257.2 倍。8 类 agent 负载上几何平均加速 4.69 倍（对 E2B+DFS）、1.74–2.11 倍（对 Firecracker+CXL）。",
 note="要点：CXL 2.0 内存池承载沙箱状态；跨节点 fork 40–90ms；相对 E2B+DFS 快 12.1–243.9×；相对 Firecracker+CXL 快 2.5–257.2×；8 类负载几何平均 4.69×。",
 detail=[
  {"key": "能做什么", "value": "把 fork 从「同机快照」扩展到「整机架」：沙箱内存在 CXL 池里被多节点直接映射，分支不复制状态、也不经 DFS 搬运，任意决策点都能分叉。"},
  {"key": "解决什么痛点", "value": "并行搜索把沙箱数量放大后，单机内存与快照带宽先撞墙；DFS 共享快照的延迟把 fork 从毫秒级拖成秒级，agent 的探索宽度被基础设施卡住。"},
  {"key": "值不值得", "value": "这是硬件相关的路线（要 CXL 2.0 内存池），短期落不到普通云主机；但「fork 成本决定 agent 并行度」这个结论对选沙箱平台直接有用——评估供应商时该问的是 fork/恢复延迟与共享粒度，而不是启动时间。"},
 ])

# ---------------- AI 板块 ----------------
brain = [
 it("Qwen 把声音做成 CodeAudio：4.57 秒语音压成 107 行代码，重建 73,168 个采样点",
    "https://www.qbitai.com/2026/12/516721.html", "模型", "量子位",
    "Qwen 的代码化生成把音频也纳入同一套表征：自研 C-DCT（面向代码的离散余弦变换）把 16kHz 波形切成 64ms 窗、每 32ms 起一帧，主要频率成分写成 <cosine> 元素（时间位置、频率序号、q9 量化系数 -9~9、增益），残余能量交给 11 个固定频带的 <band>。一段 4.57 秒语音只需 107 行代码，浏览器里用纯 JS 解码器重建出 73,168 个采样点；同一份代码可同时组织画面、动画、文字与声音。",
    [("能做什么", "用带时间轴的代码描述声学参数（频率序号、量化系数、增益、频带能量），靠 JS 解码器重叠相加重建波形；改一个量化系数就能让 429.7Hz 分量的振幅变 4 倍，和 CodeImage/CodeVideo 共用一套结构。"),
     ("解决什么痛点", "音视频生成多依赖离散 token 或素材引用，难以精确编辑与复现；代码表征把「改哪个参数会怎样」变成可读可改的显式结构，也不依赖素材文件。"),
     ("值不值得", "对做多模态生成或前端可视化的人是有意思的表征路线；目前是研究演示，没有开放接口与音质指标，短期替代不了音频编解码链路。")]),
 it("Proof or Hack?：用「可迁移性」判断 1,700 万行 Lean 证明是真证明还是骗过验证器",
    "https://huggingface.co/papers/2612.15466", "论文", "arXiv",
    "论文直面 Alpöge 与 Claude 那份 1,700 万行 Lean 黎曼猜想证明的核验难题：规模远超人工审阅，如果模型找到验证器漏洞，「证明」就无从分辨。作者提出 D² Test（Demonstration and Diversification）：让较弱模型学习候选证明、再把技巧迁移到它本来做不出的难题，若弱模型因此骗过验证器，说明迁移的是 exploit 而不是数学洞见；正确证明不会有这种效果，而 agent swarm 会放大它。",
    [("能做什么", "给出一个与具体证明内容无关的检验协议：用弱模型的可迁移性作为「是否在骗验证器」的探针，配合多任务多样化施压。"),
     ("解决什么痛点", "形式化验证被视为 AI 数学产出的最后一道闸门，但当证明规模到千万行，验证器本身变成攻击面，人工无法判断。"),
     ("值不值得", "凡是要把「形式化通过」当验收结论的场景（数学、合约、硬件验证）都该读；它也解释了为什么内核对 + 独立检查器 + 断网重跑要一起用。")]),
]

agent_skill = [
 it("SearchEvo：把搜索 agent 的 harness 拆成七层做自我进化，工具调用最多降到 1/6.9、成本降 57%",
    "https://huggingface.co/papers/2612.15230", "论文", "arXiv",
    "SearchEvo 把优化对象从权重换成 harness：3 个锁定评估层（沙箱、零缓存网关、judge）与 4 个有因果顺序的可进化执行层（检索工具、证据记忆、循环控制、研究规划），进化只在练习任务上做自底向上诊断，每次只改一层，靠与 judge 信号无关的执行信号和三态接受门筛候选。在 DRACO、ResearchRubrics、BrowseComp、WideSearch 上，用冻结的 DeepSeek-V4.1-Flash-1017、Qwen3.8-27B、Qwen3.5-9B 三个基座全面超过六个外部 harness：DRACO 最多 +10.1 分，工具调用最多降到 1/6.9，端到端成本最多降 57%。",
    [("能做什么", "把 agent 的执行壳层（检索工具、证据记忆、循环控制、规划）当成可训练对象，单层修改 + 冻结评估层，靠执行信号而非 judge 分数归因。"),
     ("解决什么痛点", "检索静默失败、judge 噪声、长轨迹难归因，让「改 harness」基本靠猜；层间耦合使变好变坏无法判断。"),
     ("值不值得", "自己维护 agent/skill 体系的话，「冻结评估层 + 只改一层 + 用执行信号」是能直接照搬的工程约束；注意实验基座是冻结权重，换模型要重跑校准。")]),
 it("GoodCodeBench：100 个真实 code review 任务显示，测试全绿的补丁仍有 51.4% 过不了可维护性评审",
    "https://huggingface.co/papers/2612.07307", "基准", "arXiv",
    "benchmark 取自 91 个 GitHub 仓库、13 种语言，共 100 个真实 review 任务：agent 在没有后续 Git 历史的离线容器里按评审意见改代码，覆盖模块解耦、API 设计、重复代码、复杂度、可测性、可读性，由三个不同模型家族的 judge 加静态复杂度/重复度检查评分。13 个模型 1,300 次运行里 90.2% 的补丁能编译并通过现有测试，但其中 51.4% 仍被判可维护性不合格（部分迁移、薄包装、未测路径上的静默 bug）；三 judge 一致通过只有 43.8%，Claude Fable 5.2 72%、GPT-6.1 Terra 71%、Kimi-K3 38%。",
    [("能做什么", "把「代码评审意见」变成可机检的任务面：在固定容器里改代码，再用跨家族 judge + 静态检查区分「测试通过」与「真的可维护」。"),
     ("解决什么痛点", "SWE-bench 一类只看测试通过率，模型学会讨好测试而不是回应评审；真实 PR 里最常见的返工正是解耦、去重、简化这类无测试覆盖的改动。"),
     ("值不值得", "做 code review agent 或自建 agent 验收时，这套指标比 pass@1 更接近真实；注意 judge 是三票 LLM，结论会随 judge 版本漂移。")]),
 it("B-MEM：把「这条 skill 该不该用」建立在显式信念状态上，ALFWorld 成功率 98.8%",
    "https://huggingface.co/papers/2612.16400", "论文", "arXiv",
    "agent 从经验里蒸馏出的 skill，如果像普通 RAG 那样直接塞进上下文，会照着不必要甚至不可行的流程走。B-MEM 维护一份自然语言的「环境与任务进度」信念（由历史动作与观察推断），用它评估每条检索到的 skill 是否适用、并把有用部分改写成执行指引。作为推理框架，它在 ALFWorld 与 WebShop 上成功率最高、平均步数最少；用于 RL 训练后 ALFWorld 平均 98.8%、WebShop 90.3；接进生产级 CLI agent 后 SkillsBench 也有提升。",
    [("能做什么", "在 skill 检索与执行之间插入一层信念判断：先估适用性，再裁剪成当前步骤可执行的指引，而不是整段塞进 prompt。"),
     ("解决什么痛点", "skill 库变大后误触发率上升，检索到的流程与当前环境不符时，agent 会执行多余甚至有害的步骤。"),
     ("值不值得", "对自建 skill 体系（触发条件、检索、注入方式）直接可借鉴：把「什么时候不该用这个 skill」显式建模，比加更多 skill 更有效。")]),
]

toolchain = [
 it("Orca v1.4.309：飞书/Lark 做成原生连接器，编辑器补代码导航与 Vim 模式",
    "https://github.com/stablyai/orca/releases/tag/v1.4.309", "工具", "Orca",
    "v1.4.309 最大的变化是把飞书/Lark 做成原生连接器：Bot 可在飞书群聊与话题里对话，飞书侧扫码接入、Lark 侧走自定义应用，连接器跑在本机或已配对主机上，不需要 Orca Cloud 登录。编辑器补上免配置的 Go to Definition、Find References、hover、文件大纲，import 解析覆盖 Python/Java/C++/Go/Rust/PHP 与 tsconfig paths、package #imports，JSX 标签可联动重命名，远程工作区也能用；另加 Vim 模式，切换时保留未保存编辑与 undo 历史。所有 agent CLI 的更新收敛成侧栏一个 pill，模型选不到新模型时提示直接跑 codex update；网络侧支持带认证的代理。",
    [("能做什么", "把「多 agent 并行 + 手机端 + IM 入口」补成一个闭环：飞书群/话题里直接派活与追问，编辑器和终端在同一个窗口里完成定义跳转、引用查找与 Vim 操作。"),
     ("解决什么痛点", "以前要把 agent 接进飞书得自己搭机器人桥；代码导航缺失让 IDE 与终端来回切，远程主机上尤其明显。"),
     ("值不值得", "已经在飞书里协作的团队这条最省事；注意连接器跑在本机，长任务时机器不能睡，且多人共用一个订阅仍要留意各家 AUP 对共享账号的限制。")]),
 it("GeminiDock：把 macOS 的 Gemini.app 变成后台 CLI/MCP 子代理，给 Codex/Claude Code 派活",
    "https://github.com/hejingzhouai/geminidock", "工具", "GitHub",
    "它不反向代理、不提取 Cookie/Token、不转发第三方 API，而是通过 macOS 辅助功能 API（AXUIElement）把提示词投进本机已登录 Gemini.app 的「任务模式」后台会话槽，结果写回 <项目>/.gemini-task/<id>/result.md，同一对话内可继续追问，全程不抢前台、不盖窗口、不动鼠标键盘。对外暴露标准 MCP stdio server，供 Antigravity、Codex CLI/桌面端、Claude Code、Cursor、OpenClaw 调用。限制写得很直白：只支持 Apple Silicon + macOS 15+，需要已开通任务模式的合规个人账号（目前主要 Ultra 档），任务模式不能单独调思考强度，适合单文件修改、补测试、写文档这类可拆分的活。",
    [("能做什么", "把本机 Gemini App 的额度变成可被其他 agent 调用的「子代理」：派任务、回收 result.md、同会话追问，通过 MCP 暴露给多个客户端。"),
     ("解决什么痛点", "主力 agent 的额度先耗尽时，手边另一份订阅只能靠人手动粘贴；跨工具协作缺少标准接口。"),
     ("值不值得", "多订阅用户能立刻用上，但它是 UI 自动化的脆路径（依赖 App 版本与辅助功能权限），且作者自己提示不要用它绕限流——把它当分流工具而不是扩容手段。")]),
]

sandbox = [
 it("Uvac：按「内存曲线」预测调度 agent 沙箱，SLO 内吞吐 +43% 且零 OOM",
    "https://arxiv.org/abs/2612.13915", "沙箱", "arXiv",
    "Uvac 先量化了一个事实：agent 沙箱的内存峰值短促、且能从历史执行与下一步工具调用部分预测。它据此用预测的内存曲线指导放置，运行中按轮次回收内存、管理 CPU 争用以守住延迟 SLO，而不是按峰值预留或只看当前用量。5 类 agent 负载上，满足延迟 SLO 的吞吐比最强基线高 43%，零 OOM kill，距「完美预测」的 oracle 只差 6%。",
    [("能做什么", "把沙箱内存需求当时间序列来调度：预测峰值时刻、错峰放置、轮次间回收，允许在同一台机器上更密集地叠放沙箱。"),
     ("解决什么痛点", "按最坏情况预留浪费容量，按当前用量打包又会被突然的峰值 OOM 杀掉；多租户跑 agent 时两者都直接变成成本或故障。"),
     ("值不值得", "自建 agent 平台（尤其按会话起沙箱）成本模型的核心就在这里；要落地得有历史执行数据与工具调用可见性，纯黑盒沙箱拿不到预测信号。")]),
 it("ForkTide：兄弟沙箱按 lineage 放置，8 个分支共享 128MiB 状态只落 44MiB 物理页",
    "https://arxiv.org/abs/2612.01191", "沙箱", "arXiv",
    "ForkTide 针对并行代码 agent 的「兄弟沙箱」问题：同源分支共享父状态，但并发编译/测试会挤在同一台机器的执行槽与存储队列上，分散开又要重复传父状态。它用 per-host fork broker 重建不可变祖先映射，让被驱逐再恢复的分支仍保持页共享，再用考虑 lineage 驻留与工具宽度干扰的多阶段放置器定价。4,320 次恢复的 Linux 实测里，8 个兄弟只把 128MiB 跟踪状态映射到 44MiB 物理页，冷批就绪 15.03–27.73ms；相对固定分散策略，设备写入与 VPC 快照字节降 9.6%。",
    [("能做什么", "在「放一起省传输」与「散开省争用」之间做带代价模型的放置决策，并让分支恢复后依然共享物理页。"),
     ("解决什么痛点", "并行探索多个补丁时，兄弟沙箱同时跑 build/test 把单机打满，而分散放置又反复搬父快照。"),
     ("值不值得", "评估沙箱平台的「fork 亲和性」时值得拿这套指标问：恢复后页共享还在不在、冷批就绪多少毫秒；自建的话实现门槛在快照格式与页级共享支持。")]),
]

engineer = [
 it("CircleCI 扩展 Smarter Testing：按改动挑测试、按工作量动态给机器",
    "https://www.infoq.cn/article/q3t1Hl9l6I6jbFSPvClt", "落地", "InfoQ 中文",
    "CircleCI 给 Smarter Testing 加了 Dynamic Parallelism：按每轮测试的工作量自动决定分配多少台机器，配合 Intelligent Test Selection（用测试影响分析挑出与本次改动相关的测试）、Dynamic Test Splitting、只重跑失败测试的 Auto Rerun。开发者与 agent 也可以在推送前本地先跑受影响测试，拿快速反馈而不占 CI 成本。官方给的早期客户案例是 Medallion：PR 数量涨 10 倍、测试套件扩到 2.5 倍，单 PR 成本与构建时间仍下降。",
    [("能做什么", "把「每次提交跑全套」换成「按改动影响面挑测试 + 按负载动态并行 + 只重跑失败项」，并把同一能力开放给 agent 在本地预跑。"),
     ("解决什么痛点", "测试常占 CI/CD 执行时间的一半；agent 把改动频率抬上去后，固定并行度要么排队、要么为小改动付大机器的钱。"),
     ("值不值得", "自建 CI 的话，机制（影响分析 + 动态并行 + 精准重跑）可以直接借鉴；但收益数字来自厂商案例，自建要自己维护「测试↔代码」映射，否则挑选会漏测。")]),
 it("Shannon：开源 AI pentester，只报有可复现 PoC 的漏洞，跑在本地并按 SARIF 进 CI",
    "https://github.com/KeygraphHQ/shannon", "开源", "GitHub",
    "Shannon 是 Keygraph 开源的自主渗透测试 agent：先做架构与信任边界、数据流、关键资产分析，把可信攻击路径交给实弹执行 agent，只报能用可复现 PoC 证明的漏洞（no exploit, no report）。覆盖 OWASP 注入、XSS、SSRF、认证与授权缺陷，支持带账密/登录流/TOTP 的认证测试、可恢复扫描、PDF/Markdown 报告与 JSON/SARIF 2.1.0 输出，带官方 GitHub Action 与 GitLab CI 组件，可 BYOK 到 Anthropic/OpenAI/xAI/Bedrock 或本地 Ollama/vLLM。",
    [("能做什么", "从代码分析到实际利用的一条流水线：先建攻击面模型，再让 agent 真打，最后按可复现性过滤告警并产出可进 CI 的 SARIF。"),
     ("解决什么痛点", "传统扫描器噪声大、误报多；人工 pentest 周期长，难以跟着每次发布跑。"),
     ("值不值得", "自研业务系统、又想把安全闸门放进 CI 的团队值得试：本地跑、数据不出环境；前提是给它独立的测试环境与授权范围，别在有真实数据的生产网里放实弹。")]),
 it("Google 的糖网筛查模型 10 年：授权给第三方后在印度、泰国、澳洲做了超 100 万次筛查",
    "https://research.google/blog/10-years-from-a-landmark-paper-to-one-million-ai-eye-screenings/", "落地", "Google Research",
    "Google Research 回顾 2016 年那篇 JAMA 论文之后的路径：糖尿病视网膜病变（DR）筛查模型没有由 Google 直接铺开，而是授权给第三方伙伴改造进诊所流程，如今在印度、泰国、澳大利亚的数百家诊所累计完成超过 100 万次 AI 筛查。背景数字：全球 4 亿多糖尿病患者，超过一半在眼科医生严重短缺的亚太地区。文章的重点不在模型精度，而在合作方要把研究模型变成临床可用所要补的那部分工作。",
    [("能做什么", "验证了一条医疗 AI 的落地路径：研究模型 → 授权 → 伙伴本地化（设备、流程、人） → 规模化筛查。"),
     ("解决什么痛点", "欠发达地区缺眼科医生，筛查是纯人力瓶颈；模型精度早已不是主要障碍。"),
     ("值不值得", "做行业 AI 落地的人值得读它的组织侧经验（谁负责复核、异常怎么转诊）；对基础设施侧没有直接动作项。")]),
]

business = [
 it("商汤万卡 Token 工厂：混合异构 PD 分离，国产卡 MFU 提升 85%–152%、推理性价比达 H 系列 1.25 倍",
    "https://www.qbitai.com/2026/12/516849.html", "商业", "量子位",
    "商汤大装置 CTO 宣善明讲的是「高端卡供给增量受限」下的做法：用混合异构的 PD 分离架构，按上下文长度把请求分给不同代际的国产卡与高阶卡，Prefill 与 Decode 分开调度，目标是用较少的高阶卡扩大 Token 产能。官方数字：主流国产芯片 MFU 提升 85%–152%，整体推理性价比达 NVIDIA H 系列的 1.25 倍；上海临港 AIDC 有 68,000P 算力（其中 20,000P 国产），日均吞吐预计年底到 10 万亿 Token，全年 Token 增长 25 倍。下一步是超节点架构、跨数据中心调度，以及让 Prefill 和 Decode 都用国产卡。",
    [("能做什么", "把异构卡池按「上下文长度 / PD 阶段」分层调度，让国产卡承担可切分的部分，高阶卡只做最吃性能的环节。"),
     ("解决什么痛点", "高端卡买不到、价格高于指导价，而业务侧吞吐需求仍在指数增长。"),
     ("值不值得", "自建 GPU 池的参考价值在调度粒度：按上下文长度与阶段分层，比「一刀切换国产卡」更现实；代价是框架适配与调度复杂度，需要 KV cache 分层与 PD 分离都跑通。")]),
]

opinion = [
 it("SID 估算：2026 年 LLM 每 15 天写出一个「可索引公共网页」的 token，总量已是人类数字文本的 1.7 倍",
    "https://www.sid.ai/research/llm-output-vs-human-text", "观点", "SID Research",
    "SID Research 把人类数字文本拆成「可索引公共网页」与「私有数字文本」（私信、邮件、文档、企业系统），再与 LLM 的 output token 累计量对比：到 2026 年 12 月，LLM 产出约为人类全部数字文本的 1.7 倍；换一种说法，2026 年 LLM 每 15 天就产出一个可索引公共网页体量的 token。2026 年单年的 output token 在 2 月初就已超过公共网页的总量。作者明确说，AI 文本已混进「人类侧」会让结论偏保守，私有文本体量则靠 2024 年估算按人口与联网率外推。",
    [("能做什么", "给出一个可复算的口径：四类文本定义 + 逐年累计对比 + 敏感性分析，把「AI 内容超过人类」从口号变成带区间的估计。"),
     ("解决什么痛点", "这类说法长期只有转发图、没有方法论；做容量规划时需要的是量级与口径，而不是结论。"),
     ("值不值得", "适合拿去校准存储、带宽、审核与训练数据的容量假设；别当精确统计——私有文本靠外推，误差区间要看论文的敏感性分析。")]),
 it("Barbara Oakley：判断 AI 输出对不对，靠的是长期记忆里的联结，不是算力",
    "https://www.infoq.cn/article/H5K2ZsqZHIyT2mKm2E8C", "观点", "InfoQ 中文",
    "Oakley 在 GOTO 哥本哈根讲了一个例子：护士用计算器算 10×10 按成 1000，看了一眼说「看起来没问题」——缺的不是工具而是长期记忆里的神经联结。她的论证是对 AI 输出的批判性思考依赖已固化的知识，基底神经节提供的「直觉」来自反复练习，把任务整体甩给生成式 AI 不会建立联结；可行做法是让 LLM 反过来向自己提问、定期停下核验，把「AI 展示答案」与「我判断对不对」分开。",
    [("能做什么", "把「AI 辅助」与「能力建设」区分开：用 AI 时保留核验动作与提问回路，而不是用工具替代理解。"),
     ("解决什么痛点", "工具越顺手，越容易在缺基础知识时照单全收；错误往往不是模型答错，而是人无法判断对错。"),
     ("值不值得", "对带团队的人有用：它解释了为什么「人人有 AI」不等于「团队能力提升」，也给了低成本做法（让模型反问、定期复核）。")]),
]

security = [
 it("AI agent 用 303 个显示器固件里的 12 个私钥破掉 HDCP 2.x，4K 受保护流可解密",
    "https://mlq.ai/news/ai-agent-cracks-hdcp-2x-hdmi-encryption-using-private-keys-from-303-monitor-models/", "安全", "MLQ.ai",
    "Vector 35 的研究者 Xusheng Li 用 AI agent 分析 814 个显示器固件（覆盖三星、LG、华硕、技嘉等 303 个型号），恢复出 12 个 HDCP 2.x 私钥。agent 还花约 5.5 小时 root 一台二手 OnePlus 7 Pro 取出 16 字节共享密钥（后续在 627 个固件里也找到），再用 24 小时以上在 AMD/Xilinx ZCU104 FPGA 上写出 HDCP 2.x 接收端。12 个密钥全部通过验证，能解密包括 Safari 里 Netflix 在内的 4K 受保护流；发证机构 DCP 若吊销这些密钥，最多 303 个在售型号的 4K 播放会受影响。",
    [("能做什么", "把固件静态分析、设备 root、FPGA 实现串成一条长任务流水线，由 agent 连续推进数小时到数十小时。"),
     ("解决什么痛点", "人工逆向 814 个固件、逐个比对密钥的成本极高；HDCP 2.x 依赖「密钥藏在设备里」这一前提。"),
     ("值不值得", "安全侧看的是 agent 长任务编排能力（跨工具、跨设备、可中断续跑）；内容侧结论更直接——密钥分发模型已被固件泄露击穿，HDCP 2.x 不是强边界。")]),
 it("SnapClaw：把 agent 权限拆成「逐步最小权限」，防御成功率 43.6%→96.4%",
    "https://arxiv.org/abs/2612.16134", "论文", "arXiv",
    "SnapClaw 指出 agent 平台普遍给的是「整任务持久权限」，间接提示注入可以跨步骤串权。它用沙箱隔离加一个外部可信控制器，把 agent 生成的多步 workflow 转成细粒度、以步骤为界的权限流（由专门的 reviewer LLM 审），静态校验后编译成不可篡改的运行时计划；执行时只激活当前步骤的权限，换步前全部回收，阻断跨步权限累积。140 个对抗任务 + 120 个良性任务上，防御成功率从 OpenClaw 的 43.6% 提到 96.4%。",
    [("能做什么", "给 agent 的执行计划套一层「逐步授权 + 到点回收」：权限随步骤激活，工作流切换时清零，策略不可在运行时被改写。"),
     ("解决什么痛点", "agent 一旦被间接注入，持久的高权限就成了跨步骤组合攻击的跳板；现有平台缺少步骤级的权限边界。"),
     ("值不值得", "自己写带工具调用的 agent 时最该抄的是「默认不给持久权限」；工程门槛在把工具调用切成可判定的步骤，并保证控制器与沙箱不在同一信任域。")]),
]

# ---------------- 基础设施板块 ----------------
k8s_ai = [
 it("Kueue v0.20.10：Helm --reuse-values 不再复用旧镜像 tag，priority-booster 负值改为拒绝启动",
    "https://github.com/kubernetes-sigs/kueue/releases/tag/v0.20.10", "K8s", "GitHub Releases",
    "0.20 线补丁三处要留意：Helm upgrade --reuse-values 不再沿用上一个 release 的镜像 tag（改跟 chart 的 appVersion），但用旧 chart 装过的集群首次升级要走 --reset-then-reuse-values 或显式指定 tag；priority-booster 的负 timeSharing.negativeBoost 现在直接拒绝启动，而不是把已准入 Workload 的优先级反向抬高（需要把 -100000 这类配置改成正值）；SparkApplication 的模板 init container 纳入配额预留，升级后请求变大可能让部分作业暂时 Pending。",
    [("能做什么", "修掉 0.20 线升级与配额计算里的三个坑：镜像 tag 漂移、负 boost 反向提权、Spark init container 漏算请求。"),
     ("解决什么痛点", "Helm 复用旧值会让「升级了但镜像没换」静默发生；负 boost 的行为与命名相反，出问题时很难归因。"),
     ("值不值得", "跑 0.20 线的直接升，升前 grep 一遍 priority-booster 配置里的负值；跑 0.21 线的这版修复大多已包含。")]),
]

k8s_core = [
 it("cert-manager v1.22 beta：ECDSA 默认改 P-384，ECDSA/Ed25519 不再请求 key encipherment",
    "https://github.com/cert-manager/cert-manager/releases/tag/v1.22.0-beta.0", "K8s", "cert-manager",
    "v1.22.0-beta.0（正式版计划 12 月 17 日）有两处会影响现有证书：privateKey.algorithm 为 ECDSA 且没写 size 的 Certificate，从此默认生成 P-384 而不是 P-256，CA 或客户端不认 P-384 的要先显式写 size: 256；ECDSA/Ed25519 且未写 spec.usages 的证书不再请求 key encipherment（RFC 8813/8410 要求），修好了 AWS Certificate Manager 这类拒收该用途的 CA 的签发，但基于 issuer-lib 的外部 issuer 在更新前会拒签。升级本身不会重签已有证书，影响在下次签发或编辑时出现。",
    [("能做什么", "把密钥算法与用途默认值对齐新 RFC，并让 ECDSA/Ed25519 证书能在严格 CA 上签发成功。"),
     ("解决什么痛点", "默认值变更会在「下次续期」时才炸，且外部 issuer 的拒签信息不直观。"),
     ("值不值得", "集群里跑 cert-manager 的先查两类 Certificate：不带 size 的 ECDSA、不带 usages 的 ECDSA/Ed25519；12-17 正式版前在测试集群验证一轮，尤其有自建 issuer 的。")]),
]

cloudnative = [
 it("Prometheus 3.17.0：修 /graph 开放重定向，PromQL 加位运算 bitand/bitor/bitxor",
    "https://github.com/prometheus/prometheus/releases/tag/v3.17.0", "K8s", "Prometheus",
    "3.17.0 随 Go 1.26.10 修 CVE-2026-111943 与两个 golang.org/x/net 漏洞，并修了 /graph 兼容重定向里 .. 段被解析进跳转目标的开放重定向。PromQL 新增 bitand/bitor/bitxor 位运算，默认接受不带引号的 Unicode 与点号指标名（打印仍默认加引号）；Kubernetes SD 的 __meta_kubernetes_service_loadbalancer_ip 回退为只取 spec.loadBalancerIP，新增 __meta_kubernetes_service_loadbalancer_ips 汇总 status 里的全部 IP（旧别名 4.0 移除）。",
    [("能做什么", "在 PromQL 里直接做位运算，指标名可用 Unicode/点号写法；K8s SD 增加多 IP 元数据，负载均衡器多入口场景不用再绕标签。"),
     ("解决什么痛点", "带点号的业务指标此前只能靠引号与转义；LoadBalancer 多 IP 只能取到 spec 里的一个地址。"),
     ("值不值得", "有对外暴露的 Prometheus（尤其开 /graph）应尽快升；改 PromQL 位运算前注意与既有 recording rule 的优先级组合。")]),
]

CATS_AI = [("🧠 模型与研究", "🧠", brain), ("🧩 Agent & Skill", "🧩", agent_skill),
           ("🧭 Agent 工具链", "🧭", toolchain), ("🏖️ 沙箱与运行时", "🏖️", sandbox),
           ("🛠️ AI 工程落地", "🛠️", engineer), ("📊 产品与商业", "📊", business),
           ("💡 观点与好文", "💡", opinion), ("🛡️ 安全与治理", "🛡️", security)]
CATS_INFRA = [("K8s × AI", "🤖☸️", k8s_ai), ("K8s 核心技术", "☸️", k8s_core), ("云原生周边", "☸️", cloudnative)]

sections = [
  {"label": "🤖 AI 板块", "categories": [
      {"label": lab, "title": lab, "emoji": em, "items": items} for lab, em, items in CATS_AI]},
  {"label": "☸️ 基础设施板块", "categories": [
      {"label": lab, "title": lab, "emoji": em, "items": items} for lab, em, items in CATS_INFRA]},
]

flash = [
  dict(title="gVisor 20261207.3：收紧 arch_prctl 的 seccomp 过滤，修 pgalloc 销毁 MemoryFile 时改写 chunk",
       url=U("https://github.com/gvisor/gvisor/releases/tag/release-20261207.3"), source="GitHub Releases"),
  dict(title="PraisonAI 上 GitHub Trending：可完全离线运行的 Python agent 框架，面向受监管团队的私有部署",
       url=U("https://github.com/MervinPraison/PraisonAI"), source="GitHub Trending"),
]

brief = {
 "brand": "AI & 基础设施早报",
 "date_label": "2026 年 12 月 14 日 · 星期一",
 "kicker": "第 082 期 · 编辑手记",
 "issue": 82,
 "hint": "👆 点击任意条目摘要区域，展开「值不值得深入」的判断",
 "footer": "由 Hermes 自动汇编 · 每日 08:30 更新",
 "lead": "今天三件事指向同一层：agent 跑得够快之后，底下那层开始被迫重写。OpenAI 把 12 篇数论论文连扩展黎曼猜想一起做成 Lean 形式化证明（1,081 个模块、199,784 行代码），由 MIT 数学家在一台 192 核、断网的机器上跑完独立检查；沙箱侧，Yucca 把 microVM 状态放进 CXL 内存池把跨节点 fork 压到 40–90ms，Uvac 按预测的内存曲线塞沙箱把 SLO 内吞吐抬了 43%。工具链只有 Orca 一版实质更新：飞书/Lark 做成原生连接器，编辑器补上代码导航与 Vim 模式。基础设施侧，cert-manager 1.22 的 beta 带来两处会在续期时生效的默认值变更。",
 "highlights": [H1, H2],
 "sections": sections,
 "flash": flash,
}

# ---- assertions ----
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
