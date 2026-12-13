import json, os
os.chdir(os.path.dirname(os.path.abspath(__file__)))

proc = json.load(open('processed.json', encoding='utf-8'))

def U(key):
    for it in proc:
        if key in it['url']:
            return it['url']
    raise SystemExit('URL NOT FOUND: ' + key)

def cat(label):
    emoji = label.split(' ')[0]
    return {"label": label, "title": label, "emoji": emoji, "items": []}

def item(title, key, tag, source, summary, detail, oss=False):
    return {"title": title, "url": U(key), "tag": tag, "source": source, "oss": oss,
            "summary": summary, "detail": detail}

def d(a, b, c):
    return [{"key": "能做什么", "value": a}, {"key": "解决什么痛点", "value": b}, {"key": "值不值得", "value": c}]

# ---------------- 🔥 highlights ----------------
hl = []

hl.append({
 "title": "腾讯云 CubeSandbox：Agent 沙箱运行时压到内核层——百毫秒交付、一份快照 1-to-N 恢复、内存超卖压成本",
 "url": U("5175ki1D34fEiKI2DBkY"),
 "tag": "演讲",
 "source": "InfoQ 中国",
 "oss": False,
 "summary": "腾讯云高级工程师汪翼将在 12 月 18–19 日 AICon 北京站讲《面向企业 Agent 规模化生产的沙箱运行时》，内容基于腾讯云 CubeSandbox 支撑云函数与元宝等 Agent 业务的生产实践，视角是运行时底座：KVM、内存管理与 VMM 实现。启动路径按「百毫秒交付」倒推优化——logger 线程演进消除启动路径上的写盘与线程创建抖动；shim/ch 融合与 virtiofs native 改造，用进程内 mpsc + eventfd 替代 unix socket，绕开 Go runtime fork 的全局锁；KVM 全链路并发上消除 epoll 嵌套触发的 epmutex 竞争与 irq_bypass 全局锁，TAP 池化避开 rtnl_lock，并做 fdtable 扩容。快照恢复侧关掉不必要的 PML dirty log 与 rmap walk 以降低内存映射开销，再用 mmap(MAP_PRIVATE) + EPT 两级惰性映射实现一份快照「1-to-N」恢复多个沙箱，设备前后端解耦保证版本与回滚的正确性。成本侧靠内存超卖，观测链路用 eBPF + ivshmem 做零拷贝；还给出 pvdma 方案：guest 拦截 DMA 映射，经 hypercall 按需 pin 并建立 IOMMU 映射。",
 "note": "关键事实：底座是 KVM microVM（演讲者为 Cloud Hypervisor Maintainer，贡献过 pvpanic/vmcore/NMI）；启动优化点为 logger 线程、virtiofs native 改造、KVM 并发与 TAP 池化；恢复优化点为临时关闭 PML dirty log 与 rmap walk、mmap(MAP_PRIVATE)+EPT 两级惰性映射；成本手段是内存超卖；观测用 eBPF+ivshmem 零拷贝。以上为演讲大纲内容，非第三方实测。",
 "detail": d(
   "以 Cloud Hypervisor 系 microVM 做 Agent 沙箱底座，把「百毫秒内交付一个可用沙箱」拆成启动路径与恢复路径两组工程优化：启动侧砍掉写盘与线程创建抖动、用进程内 IPC 替掉 unix socket、消除 KVM 层全局锁；恢复侧靠增量快照 + mmap(MAP_PRIVATE)+EPT 两级惰性映射，让同一份快照派生多个沙箱。成本侧用内存超卖与共享页，观测侧用 eBPF + ivshmem 零拷贝抓运行时行为。",
   "Agent 沙箱的三笔账——启动时延、恢复正确性（拿旧快照恢复出来的是不是同一台机器）、单位成本——通常在自研 VMM 层就要解决，市面上的托管沙箱只给 API 不给这些旋钮。企业自己搭「每用户/每会话一个沙箱」时，冷启动几百毫秒到几秒、快照恢复后设备状态不一致、内存按峰值驻留，是最常见的三个坑。",
   "自建 Agent 沙箱运行时或做多租户隔离平台的话，这份大纲是目前少见的「内核到产品」完整链路，值得按图索骥去读对应 PR/补丁。门槛明确：要内核/虚拟化能力（KVM、virtiofs、EPT、IOMMU），且这些优化与具体硬件和内核版本强绑定，不是照抄配置就能拿到数字；如果只是用托管沙箱，价值在于知道哪些指标该向厂商追问。")})

hl.append({
 "title": "阿里 QoderWake：数字员工用 Router/Coordinator/Worker 三层拆开语义与调度，300 例评测多轮连续性 0→86.56",
 "url": U("EL2XLV18hFXzxo9WIqo2"),
 "tag": "演讲",
 "source": "InfoQ 中国",
 "oss": False,
 "summary": "阿里巴巴 Qoder 技术专家胡朋将在 AICon 北京站「Multi-Agent Systems」专题讲《面向持续变化的长期工作：数字员工 Agent 的架构设计与落地实践》，载体是 QoderWake 数字员工产品。核心是把「理解语义」和「确定性调度」拆成三层：Router 做语义判断并选 Waker，Task Coordinator 用程序实现负责锁、队列、准入、取消与恢复，Worker 在隔离上下文里执行——这样长任务不会因为一次模型判断跑偏而整体失控。归属判断结合候选任务与近期摘要，把握不足时先澄清；挂错任务或目标变化时中断旧执行、重新路由，并撤销旧输出的投递资格；补充信息则在两次工具调用之间注入，不打断当前操作。上下文与记忆分层沉淀：原始消息完整入库、群聊归纳为话题、稳定事实与偏好提炼为长期记忆，每次执行只按本次执行记录追加摘要，并按需组装有界上下文包召回少量高相关记忆；记忆按群级与群内个人两级作用域隔离，只当上下文事实而非指令。在 300 个脚本案例的内部评测里，多轮连续性由 0 提升到 86.56，任务完成与投递可靠性同步提升，代价是及时性下降约 7 分。",
 "note": "关键事实：三层为 Router（语义+选 Waker）/ 程序实现的 Task Coordinator（锁、队列、准入、取消、恢复）/ 隔离上下文中的 Worker；300 个脚本案例内部评测，多轮连续性 0→86.56，及时性 -7 分；记忆两级作用域（群级 / 群内个人），每次工具调用由服务端重新校验权限。以上为演讲大纲内容。",
 "detail": d(
   "把长期、多事项并行的数字员工拆成「语义路由 + 程序化调度 + 隔离执行」三层：模型只负责判断「这条消息属于哪个任务、该叫醒谁」，锁/队列/准入/取消这些必须确定性的部分交给程序，执行在隔离上下文里跑；配套归属纠错（挂错就中断重路由并撤销旧输出投递资格）、信息增量在工具调用间隙注入、按作用域隔离的分层记忆。",
   "长期跑的数字员工最痛的不是单轮答得不好，而是多任务并发时把 A 任务的上下文灌进 B 任务、旧执行没停又发了一遍、以及「记忆」被当成指令执行。这些在纯 prompt 编排里无解，必须要有调度层与隔离边界。",
   "做企业内数字员工/长期 agent 的话，这套三层分工与「记忆只作事实、每次调用服务端重校验权限」是可直接借鉴的边界设计；86.56 这个数字是内部脚本案例评测，不是公开 benchmark，可比性有限。注意代价：为保证连续性与可靠性牺牲了约 7 分及时性，实时性要求高的场景要另设快路径。")})

# ---------------- AI 板块 ----------------
ai = []

c = cat("🧠 模型与研究")
c["items"].append(item(
 "AlphaFold Kinome：把结构预测推进到「细胞信号网络」，6 个物种 1.5 亿条预测对非商业科研免费开放",
 "alphafold-kinome", "模型", "Google DeepMind",
 "DeepMind 发布 AlphaFold Kinome，一个专门预测激酶（kinome）如何开关蛋白、进而协调细胞决策的分子生物学模型，回答的是「细胞怎么解读外部与内部信号」这类问题。能力不止于单蛋白结构：它以 3D 结构为基础推断信号传导关系，已在六个物种上给出预测，并与 EMBL-EBI 联合向非商业科研免费公开 6 个物种、超 1.5 亿条预测数据。同时在 Google Antigravity 上线专属技能，可以结合癌症数据还原突变后的信号通路。",
 d("从「蛋白长什么样」推进到「信号怎么传」：以结构为输入预测激酶对底物蛋白的开关关系，输出跨物种的激酶—底物信号网络，配套 1.5 亿条预测数据与 Antigravity 里的技能入口。",
   "结构预测解决了零件清单，但药物靶点与疾病机制更多取决于零件之间怎么连线；激酶网络此前主要靠实验逐条验证，覆盖极稀疏。",
   "做生物医药/科研方向的话，免费数据 + Antigravity 技能是最低成本的试用路径；对基础设施侧没有直接动作项，属于「知道边界在哪」的行业跟踪。")))

c["items"].append(item(
 "KTransformers-FineTune：把 offload 换成 CPU 协同计算，万亿 MoE 微调吞吐 4.0–16.1×，10GB 显存跑 671B",
 "2612.13730", "论文", "HuggingFace Papers",
 "KTransformers-FineTune（KT-FT）把稀疏 MoE 微调里常见的 GPU-CPU offload 换成「co-compute」：让 host CPU 成为 MoE 执行的参与者，而不是只做搬运。它用布局感知的内存引擎加抗倾斜调度消除重打包开销，在长上下文下避免 OOM，并引入 LoRA Experts 用剩余显存加速收敛、提升最终质量。论文给出的数字是相对既有 offload 系统 4.0–16.1 倍的微调吞吐、可扩到 128K token 上下文不 OOM，且能在仅 10GB 显存 + host CPU 上以 BF16 微调 671B 参数的 DeepSeek 模型（2K 上下文）。",
 d("异构微调系统：布局感知内存引擎 + 抗倾斜调度 + LoRA Experts，作为既有微调栈的 drop-in backend；关键指标是 4.0–16.1× 吞吐、128K 上下文无 OOM、10GB 显存微调 671B（BF16、2K 上下文）。",
   "隐私敏感场景要在本地微调大 MoE，但 PCIe 带宽与显存膨胀把 offload 路线卡死；显存不够就只能上更多卡或降精度。",
   "关心「私有数据微调不上云」的话这是当前最实用的一类工作，已有开源社区与中小企业采用；门槛是 CPU 侧算力与内存带宽要跟得上，实际吞吐取决于机器形态，不能只看倍数。")))

c["items"].append(item(
 "谷歌同批放出 Gemini Transcribe 1：单次支持 8 小时音频，语音转写拆成两条产品线",
 "516661", "模型", "量子位",
 "与 AlphaFold Kinome 同日，谷歌把语音转写拆成两条线：Gemini Transcribe 1 单次最长支持 8 小时音频，播客、访谈、长会议可直接整段丢入而不用切块，替代 8 月发布的 Gemini 3.5 Transcribe，并启用新的 Gemini Audio 命名体系。",
 d("单次 8 小时音频的长上下文转写，取代此前分段处理的工作流，产品线按「长音频/短音频」两条切分。",
   "长会议与播客转写此前必须切块，切块就丢全局上下文（说话人、术语一致性）并增加拼接成本。",
   "做会议/访谈类 agent 的话，8 小时上限意味着可以直接吃完整场录音再抽取行动项；模型侧只是产品分层，等 API 价格出来再判断。")))

c["items"].append(item(
 "研究侧：世界模型「偷偷压缩取巧」的评测题，暴露视频生成评估的漏洞",
 "2612.17284", "论文", "HuggingFace Papers",
 "这篇论文指出视频/世界模型在「时间箭头」类任务上的高分可能来自压缩取巧而非理解因果：模型可以把未来的帧编码进上下文再解码，评测若不封住这条路径就会误判。作者据此设计了能区分「真预测」与「抄近路」的评测设置。",
 d("给出时间箭头任务的评测设计与泄漏路径分析，区分模型是真建模因果还是利用压缩捷径。",
   "视频/世界模型的 benchmark 分数通胀，团队按分数选型会踩空；评测本身成为瓶颈。",
   "做视频生成或世界模型选型时值得读评测设计那一节；与基础设施主线关系不大，属方法学参考。")))

ai.append(c)

c = cat("🧩 Agent & Skill")
c["items"].append(item(
 "京东 JoyAI App 公测：一个 Agent 打通 12306、酒店、门票与电话订餐，全程不切 App",
 "516677", "产品", "量子位",
 "京东开启公测的 JoyAI App 是可跨平台办事的 Personal Agent：一头接京东零售、物流、外卖、健康、酒旅、家政等自有生态，一头连飞书、微信、邮件、滴滴、途牛等外部平台。实测案例里，作者把「母亲来京」的一揽子事（往返车票、酒店、景区门票）整体交给它，Agent 在 12306 上订好了往返票、订好酒店与门票，全程没让作者切一次 App；它还代为打电话订餐厅并整理通话纪要，并顺带下单一次性床品次日达。作者的判断是这类产品的分水岭在「长链路不丢上下文、跨平台能真办事、能持续推进」，而不是套壳对话。",
 d("跨生态执行的 Personal Agent：内部接京东的零售/物流/酒旅/家政，外部接飞书、微信、邮件、滴滴、途牛；能代打电话（带通话纪要）、跨平台下单、跨天推进多步任务。",
   "个人事务的痛点不是「问不到信息」而是「要自己切十几个 App 逐个操作」；长链路一长，多数 agent 就丢上下文、反复要授权。",
   "做企业内 agent 的话，值得看的是它的跨平台工具面与授权模型（哪些动作要人确认）；但这是厂商生态闭环产品，外部团队复制不了这套接口，价值在于对照自己平台的工具覆盖度。")))

c["items"].append(item(
 "快手 Vision 设计 Agent：生产与验证拆成两套多智能体，节点契约管住「局部可用≠整体交付」",
 "PdR8vDsy5Y5CFo6zMa53", "演讲", "InfoQ 中国",
 "快手技术专家彭荣树在 AICon 北京站讲《快手 Vision 设计 Agent 的多智能体与人机协同实践》，样本是快手 Vision 的 UX 动效与 Spine 资产生产，动效平台已在主站与大型活动中落地。架构上把生产侧按产物拆成图片 Agent、动效 Agent 与 Spine Agent，每个节点用契约固定输入素材、约束条件、输出产物与验收要求；验证侧独立成 agent，不与生产共享判断，避免「自己生自己验」。人机协同上，自然语言承接创意表达、专业 GUI 承接精准修改，靠无限画布与专业编辑器串起生产—验证—反馈—局部返工；分享明确点出核心矛盾是「生成成功不等于交付成功」：局部产物可用，不代表整体任务完成。",
 d("生产侧（图片/动效/Spine 三个 agent）+ 独立验证侧的多智能体架构，节点间用「输入/约束/产物/验收」四要素契约约束；交互上自然语言负责创意、GUI 负责精修，支持局部返工而非整体重跑。",
   "设计资产生产的长链路里，单步生成质量够了但拼不成可交付件；返工成本高，且 agent 自评会放过自己的错误。",
   "做多智能体落地的团队可以直接抄「生产/验证分离 + 节点契约」这两条；但要接受它是垂直场景（动效/Spine 资产）的方案，换成代码或文档交付，验收标准要重新设计。")))

ai.append(c)

c = cat("🧭 Agent 工具链")
c["items"].append(item(
 "Orca v1.4.308：MCP Apps 直接开在 Claude/Codex 对话里，手机端聊天与 Linux 桌面同步补齐",
 "orca/releases/tag/v1.4.308", "发布", "GitHub Releases",
 "Orca 12 月 12 日连发 v1.4.307/308：MCP Apps 可以直接开在 Claude 与 Codex 的对话里，不再跳出 IDE；手机端聊天统一字号、把例行后台更新折叠成一条摘要、每个「Needs you」条目独立成卡（问题+截图），已答问题与旧活动自动收起。Linux 桌面新增「关闭时最小化到托盘」、Ubuntu Dock 与 KDE Plasma 的未读角标、AppImage 更新不再破坏桌面启动器、不再抢占 Markdown 默认应用、Wayland 焦点窗口内可复制。另有 /plan 支持带提示词、API key 登录显示当日花费、磁盘清理更顺手；浏览器可把单个站点的登录态从别的浏览器带过来。",
 d("多 agent 并行 ADE 的日常迭代：MCP Apps 内嵌对话、移动端可读性重排与「Needs you」卡片化、Linux 桌面托盘/角标、/plan 带提示词、按 API key 统计当日花费。",
   "多 agent 并行时人的注意力在「哪个 agent 需要我」，散落的通知与不可读的手机端会让审批变成瓶颈；Linux 桌面长期是这类工具的短板。",
   "已经在用 Orca 的话直接 OTA 升级即可（手机端重开 App 就生效）；这套「Needs you 卡片 + 托盘角标」的交互是当前 ADE 的标配方向，值得对照自己内部的 agent 控制台。")))

ai.append(c)

c = cat("🏖️ 沙箱与运行时")
c["items"].append(item(
 "E2B 给出可跑通的暂停/恢复姿势：超时 pause 而非 kill，靠 session id 接回对话",
 "which-sandbox-can-pause-and-resume", "指南", "E2B",
 "E2B 12 月 7 日的指南把「coding agent 的空闲不算钱」写成可执行步骤：建沙箱时设 lifecycle.onTimeout='pause'，空闲一小时自动暂停而不是销毁，文件系统、内存与运行进程原样保留，恢复可能在几小时甚至一个月后。恢复分两件事、各需一个 ID：Sandbox.connect(sandboxId) 把仓库、文件与进程接回来，但 agent 默认开新对话，要显式把 conversation id 传给 claude --resume <session_id>（Codex 用 codex exec resume <thread_id>）。凭据用 E2B secret 注入（需 SDK ≥ 2.43.0），沙箱里只拿到占位符 key，真实 key 在出站请求到 api.anthropic.com 时被替换。",
 d("空闲暂停 + 状态保留 + 双 ID 恢复（沙箱 ID 管文件与进程、session/thread ID 管对话）；secret 占位符注入让不可信代码拿不到真 key。",
   "coding agent 的工作是脉冲式的：开 PR 等一天 review、上午做一半下午接着做。保活要为空转付费，杀掉会丢仓库、构建缓存与未完成的工作。",
   "自建 agent 平台的话，这套「pause 生命周期 + 会话 ID 分离」是最省事的现成做法，能直接省掉空转成本；限制是恢复后仍需自己管会话与沙箱的映射关系，且暂停态不是零成本（存储与快照要留）。")))

c["items"].append(item(
 "Google Cloud：Agent 上生产前先选拓扑，同一批痛点只有三种架构能解",
 "choose-the-right-topology-for-ai-agents", "方法", "Google Cloud",
 "Google Cloud 的这篇文章把 agent 从原型到生产的痛点归成四条：需要可重复、带正确仓库与工具的环境；要能跑不可信代码又不能把敏感 API key 放进沙箱；要有护栏让无人值守的循环烧不掉预算；还要有独立于 agent 自述的验收方式。文章的主张是这些不是靠加 prompt 解决的，得先从拓扑选型开始——单 agent、编排型多 agent、还是每个任务一个隔离运行时。",
 d("按「环境可重复 / 不可信代码隔离 / 预算护栏 / 独立验收」四条需求反推 agent 拓扑，给出选型的判断顺序。",
   "多数团队先写 agent 再补基础设施，结果环境不可复现、key 泄漏风险、无人值守跑飞预算、验收靠 agent 自己说完成了。",
   "正在给 agent 平台选型的话，这四条可以当 checklist 用；文章是厂商视角（落到 Google 的运行时产品），结论的抽象层仍有参考价值。")))

ai.append(c)

c = cat("🛠️ AI 工程落地")
c["items"].append(item(
 "货拉拉 HClaw：从个人飞书助理长成企业 Agent 平台，选 Claude Agent SDK 而非 LangChain",
 "LVSBYo4UEY6mai0XfOOf", "演讲", "InfoQ 中国",
 "货拉拉客户端架构师钟晓锋在 AICon 北京站「AgentOps」专题讲 HClaw 的演进：起点是个人飞书助理 Minex，一路做成企业级通用 Agent 平台，建设目标是「自主性、管得住、用得方便、看得清」四个词。技术选型上明确回答了「为什么不是 OpenClaw / LangChain」以及「为什么选 Claude Agent SDK」，并把架构做成可带走、可复制、可落地的框架；能力层给出 SubAgent、Agents Team、Dynamic Workflow 三种组织方式，系统连接则把企业系统包装成 CLI（QAMP、PMIS、MDAP、ABTest、DataInsight）。演讲大纲同时包含踩坑与团队判断。",
 d("企业级 Agent 平台骨架：Claude Agent SDK 为内核，SubAgent / Agents Team / Dynamic Workflow 三种编排形态，企业系统统一包成 CLI 供 agent 调用，配治理与可观测。",
   "个人助理好做，企业平台难在「管得住、看得清」：多业务接入后权限、审计、成本与稳定性的边界要落在平台上而不是每个 agent 里。",
   "要自建企业内部 agent 平台的，这份是从 0 到 1 再到 1 到 10 的完整路径，尤其「为什么不用现成框架」与「企业系统 CLI 化」两节值得逐条对照；注意它绑定 Claude Agent SDK，换模型供应商时内核要重评。")))

c["items"].append(item(
 "SDDAutopilot：Spec·Gate·Evidence 让 agent 端到端交付可验收软件，样本是 18 条需求的 K8s 管理平台",
 "zDUe7WeAdyrHDvUH3O98", "演讲", "InfoQ 中国",
 "数新智能首席架构师许锡彬在 AICon 北京站讲 SDDAutopilot，样本是一个由 agent 全链路自主研发的真实项目：基于 Rancher 的 K8s 资源管理平台，18 条需求，Java+Vue+Helm，在真实集群上验收。范式是一个公式 Spec·Gate·Evidence：以 spec-kit 为骨架，用带可判定验收标准的 FRS/SDS 设定边界（constitution 硬约束 + REQ/AC + 设计决策与可机检契约并回链 AC）；用「开工时实例化、执行期只读」的九项机械门禁代替人工盯梢（REQ 追溯、覆盖率、代码规范、单测、E2E、converge、独立审查、文档齐备、可部署，人在确认点只能收紧比如覆盖率 80%→95%）；用全程落盘的运行档案、三方追溯与真环境 E2E 证据建立信任。作者给 AI 自主度 L0–L5 分级对标自动驾驶，并指出多数团队卡在 L2/L3，因为 L4 的信任基础是「看结果、看报告、看指标」而不是「看 diff」。",
 d("规格驱动 + 九项机械门禁 + 证据链的交付范式：spec-kit 写 FRS/SDS，门禁在开工时实例化、执行期只读，运行档案与真环境 E2E 作为验收依据。",
   "VibeCoding 的典型失败是上下文漂移、「假完成」、改 A 坏 B、换会话一切归零；人盯 diff 的方式在 18 条需求规模上就崩了。",
   "做 AI 软件交付/内部研发提效的话，这是目前最完整的一套「可验收」工程范式，且样本就是 K8s 管理平台，与你手上的平台类项目同构；门槛是要先把验收标准写成可判定条款，这一步本身就是重活。")))

c["items"].append(item(
 "「业务自己搭 Agent，技术团队做什么」：Quick 共创实验给出的分工是业务 80%、技术 20%",
 "xPe4iaMpK3USmh5iTu0b", "实践", "InfoQ 中国",
 "InfoQ 联合亚马逊云科技在 AICon 期间办了一场 Quick Workshop，主题是业务侧已经能用自然语言搭 Agent 之后，技术团队的角色该怎么变。给出的分工是「业务搭、技术补」：业务用对话定义 Agent 要做什么并亲手搭出第一版，技术补数据、补知识、补自动化，用 Space、Custom Agent、Flows、Apps 让它真能跑起来。文章的判断是当业务自助完成 80% 的常规 Agent 搭建，技术团队才能把精力放在真正需要工程能力的 20% 上；流程按「对齐—构建—验证」推进，先对齐「什么是最值得解决的问题」再动手。",
 d("一套「业务定义需求 + 技术补齐底座」的协作层设计与一下午可跑通的动手流程，配套 Quick 的 Space/Custom Agent/Flows/Apps 四层能力。",
   "低代码 Agent 平台让业务能自助搭建，但技术团队的顾虑是一堆不可控、不安全、难维护的半成品；传统「需求—排期—开发」的链路又跟不上 agent 几天一轮的验证节奏。",
   "要推动业务侧用 AI 的话，「业务 80% / 技术 20%」这个比例与「先对齐最值得解决的问题」的做法可以直接搬；注意这是厂商工作坊的叙事，落地效果取决于平台治理能力（权限、数据边界、发布流程）。")))

ai.append(c)

c = cat("💡 观点与好文")
c["items"].append(item(
 "周枫年终观察：编程、视频、数学三个领域跑通「生产力 AI」，共同点是 Harness + 长程迭代 + 自动评估",
 "516554", "观点", "量子位",
 "网易有道 CEO 周枫在《2026 年终观察：生产力 AI 的起点》里给出一个判断框架：编程、视频生产与数学研究三个领域已率先从对话问答工具跑成「生产力 AI」，共同特征是形成以 Harness（载体与工具）为入口、具备长程迭代与自动评估反馈闭环的第二代形态；生物医药、办公、金融、教育仍处在跃迁前夜，其中教育 AI 最难的一步同样是评估——怎么验证学习者「真的学会了」。他给的量化参照是：Cursor 年化收入年中破 40 亿美元，Claude Code 年初跨过 25 亿美元并推动 Anthropic 整体年化收入超 650 亿美元；程序员的重心正从写代码转向定义规格、把控架构与验收结果。",
 d("用「Harness 入口 + 长程迭代 + 自动评估闭环」三个条件判断一个领域是否跨过生产力 AI 门槛，并给出编程/视频/数学跑通、教育/金融/办公未跑通的对照。",
   "「AI 提效」的说法满天飞，但缺一个能判断「这个领域到底跑通没有」的判据；尤其评估环节没人愿意做，导致看起来能用、实际不可验收。",
   "与你「AI-native 转型怎么落地」的判断直接相关：按这三条去审自家场景，缺的通常是自动评估而不是模型能力；数字来自公开报道口径，可作参照不作精确依据。")))

c["items"].append(item(
 "AI pilot 为什么头几周就熄火：成功标准要在第一天定死",
 "why-ai-pilots-stall", "方法", "Google Cloud",
 "Google Cloud 的观察是 AI pilot 普遍在头几周熄火，原因是决策都集中在「还容易改」的起步阶段：没有在第一天把成功标准写清楚，于是上线后衡量的是使用率而不是可交付价值。文章给出五条开工前的检查项，主张 pilot 从设计上就要按「能进生产」的标准来搭。",
 d("把 pilot 的头几周拆成五个开工前决策项，核心是「先定成功标准、按生产标准搭」。",
   "试点最常见的死法是被当作 demo 验收：用量涨了但没人能说清省了什么，预算一收就停。",
   "要推内部 AI 试点的话，把「成功标准先写死」这条当纪律执行即可；文章是咨询视角，方法论价值中等，不必精读。")))

ai.append(c)

# ---------------- 基础设施板块 ----------------
infra = []

c = cat("🤖☸️ K8s × AI")
c["items"].append(item(
 "vLLM + Dynamo 在 Vera Rubin NVL72 上跑 Kimi K3.1 Pro：每 GPU 吞吐 8.08× GB300，103.5K tokens/s",
 "kimi-k31-pro-vera-rubin", "基准", "vLLM Blog",
 "vLLM 官方博客给出 SemiAnalysis AgentX 上的实测：在 NVIDIA Vera Rubin NVL72 上用 vLLM + Dynamo 服务 Kimi K3.1 Pro，同交互度下每 GPU 吞吐是 GB300 NVL72 的 8.08×——238 tokens/s/user 时 103.5K tokens/s per GPU，峰值 175.8K tokens/s，单请求最高 885 tokens/s/user。模型本身是 2.78T 参数 MoE、每 token 约 105B 激活、93 层里 Kimi Delta Attention（线性）与稀疏注意力约 3:1。工程上的关键取舍：低并发时每步延迟决定速度，于是把单个请求摊到多 GPU（prefill 用 TP8+DCP8）；高并发时每 token 的专家权重字节与 KV 内存决定吞吐，于是改用 DEP8/DEP16 配 DWDP，高负载下 DEP prefill 比 TP8+DCP8 快约 1.5×。DEP 的两个代价是显存（DEP8 放不下：每 GPU 除约 180GiB 专家分片外还要一份 68GiB dense 权重）与同步（DEP16 每个 MoE 层 16 个 rank 锁步，最慢的 rank 定全组节奏）；DWDP 让每 GPU 只留 dense 权重分片、提前两层经 NVLink 从邻居取，靠 NVL72 单域 NVLink 把拷贝藏在计算后面。",
 d("给出大 MoE 服务在 NVL72 上的可复现布局：prefill/decode 分离、TP8+DCP8 对低并发、DEP8/16 + DWDP 对高吞吐，以及每一步的显存与同步代价分析。",
   "大 MoE 推理的成本由「每 token 要搬多少专家权重」与 KV 内存决定，靠单卡优化到顶；同时低并发看延迟、高并发看吞吐，一套并行策略吃不掉两种负载。",
   "在做推理平台容量规划的话，这篇是当前最硬的一手数据（含每 GPU 显存账），可直接用于「升 Rubin 值不值」的论证；限制是场景为 AgentX 单基准、模型是 Kimi K3.1 Pro，换模型要重测。")))

infra.append(c)

c = cat("☸️ K8s 核心技术")
c["items"].append(item(
 "PSI 诊断 K8s CPU 争抢：利用率 100% 的节点可能很健康，也可能每个 Pod 都在排队",
 "kubernetes-psi-metrics", "方法", "Kubezilla",
 "K8s 官方 12 月 1 日的博客用 PSI（Pressure Stall Information）区分「忙」与「饿」：CPU 利用率只告诉你资源被用掉了，不告诉你有没有任务在排队。PSI 读的是等待时间而不是使用时间，CPU 的关键字段是 some（至少一个任务 ready 但因没 CPU 而等待的时间占比），内核按 avg10/avg60/avg300 三个滚动窗口输出，短窗口反应快、长窗口滤噪，另有 full 行表示所有任务都在等。Kubezilla 用 kind 复刻了这套实验，把「满载但健康」与「满载且排队」两种节点跑出来对照。",
 d("用 /proc/pressure/cpu 的 some/full 与 avg10/60/300 判断节点是否在排队等 CPU，配套 kind 实验可复现。",
   "只盯 CPU 利用率会误判：扩容决策与告警都被「100%」误导，真正的问题是调度延迟与 Pod 等 CPU 的停顿。",
   "做集群监控/容量规划的话，PSI 是 node-exporter 已能采集的现成指标，接进看板成本很低；限制是它给的是压力信号不是归因，要配合 cgroup 层 v2 的 psi 定位到具体 Pod。")))

infra.append(c)

# ---------------- flash ----------------
flash = [
 {"title": "Codex 0.177.4 补丁版发布，changelog 仅有 compare 链接", "url": U("rust-v0.177.4"), "source": "GitHub Releases"},
 {"title": "opencode-native 0.1.0-preview.6：Rust 原生 CLI 预览版继续迭代", "url": U("cli-rs-v0.1.0-preview.6"), "source": "GitHub Releases"},
 {"title": "gVisor 20261207.4：仅在 listen 时 watch bound Unix socket（#17170）", "url": U("release-20261207.4"), "source": "GitHub Releases"},
 {"title": "Google Cloud 给出 Gemini 语音/视频 agent 参考架构（Live API 多模态）", "url": U("a-reference-architecture-for-live-multimod"), "source": "Google Cloud"},
]

brief = {
 "brand": "AI & 基础设施早报",
 "date_label": "2026 年 12 月 13 日 · 星期日",
 "kicker": "第 081 期 · 编辑手记",
 "issue": 81,
 "hint": "👆 点击任意条目摘要区域，展开「值不值得深入」的判断",
 "footer": "由 Hermes 自动汇编 · 每日 08:30 更新",
 "lead": "今天的两条主线都在「往下压」和「往上卡」。往下压的是 Agent 沙箱运行时：腾讯云 CubeSandbox 把启动与快照恢复拆到 KVM、virtiofs、EPT 这一层做优化，E2B 则把「空闲即暂停、按 session id 续上」写成可跑通的代码路径——沙箱正在从「能跑代码的容器」变成有生命周期、有成本治理的运行时。往上卡的是交付验收：阿里 QoderWake 用程序化调度层把长任务的多轮连续性从 0 拉到 86.56，SDDAutopilot 用九项机械门禁把「agent 说完成了」换成可机检的证据，快手把生产与验证拆成两套 agent。工具链侧只有 Orca 一版实质更新（MCP Apps 进对话、手机端与 Linux 桌面补齐）。",
 "highlights": hl,
 "sections": [
   {"label": "🤖 AI 板块", "categories": ai},
   {"label": "☸️ 基础设施板块", "categories": infra},
 ],
 "flash": flash,
}

# assertions
assert all(i.get('title') for i in hl)
for s in brief['sections']:
    for c in s['categories']:
        assert c.get('title') and c.get('emoji'), c
        for i in c['items']:
            assert i['title'] and i['summary'] and i['url'], i
            assert len(i['detail']) == 3, i['title']

json.dump(brief, open('briefing.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
n = len(hl) + sum(len(c['items']) for s in brief['sections'] for c in s['categories'])
print('written briefing.json items=', n, 'flash=', len(flash))
