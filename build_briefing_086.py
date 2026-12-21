#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Issue 086 briefing builder."""
import json, glob, re, html
P = json.load(open('processed.json', encoding='utf-8'))
arch = "".join(open(f, encoding='utf-8').read() for f in glob.glob('2026/*.html'))
arch = html.unescape(arch)

def add(url, title, source, category, board='AI 板块'):
    assert url not in arch, "already published: " + url
    if not any(p['url'] == url for p in P):
        P.append({"title": title, "url": url, "summary": "", "published": "", "source": source,
                  "source_cat": "gapfill", "extra": {}, "board": board, "category": category,
                  "oss": False, "hot_score": 0, "is_hot": False})

BAN = "https://cellcog.ai/blog/claude-account-bans/"
BAN2 = "https://www.tokenpost.com/news/regulation/76994"
V_EPLB = "https://vllm.ai/blog/2026-12-18-vllm-ascend-eplb"
V_GR = "https://vllm.ai/blog/2026-12-16-vllm-gr-onetrans-production-serving"
def rel(r, t): return f"https://github.com/{r}/releases/tag/{t}"
CC = rel("anthropics/claude-code", "v2.1.352")
AS = rel("kubernetes-sigs/agent-sandbox", "v1.0.15")
KATA = rel("kata-containers/kata-containers", "4.5.0")
FC = rel("firecracker-microvm/firecracker", "v1.19.0")
DYN = rel("ai-dynamo/dynamo", "v1.8.0")
KUE = rel("kubernetes-sigs/kueue", "v0.21.2")
for u, t, s, c in [(BAN, "Claude account bans", "CellCog", "平台政策与风控"), (BAN2, "Anthropic enforcement", "TokenPost", "平台政策与风控"),
                   (V_EPLB, "vLLM Ascend EPLB", "vLLM Blog", "K8s × AI"), (V_GR, "vLLM-GR OneTrans", "vLLM Blog", "AI 工程落地"),
                   (CC, "Claude Code v2.1.352", "Claude Code", "Agent 工具链"), (AS, "agent-sandbox v1.0.15", "agent-sandbox", "沙箱与运行时"),
                   (KATA, "Kata 4.5.0", "Kata Containers", "沙箱与运行时"), (FC, "Firecracker v1.19.0", "Firecracker", "沙箱与运行时"),
                   (DYN, "Dynamo v1.8.0", "Dynamo", "K8s × AI"), (KUE, "Kueue v0.21.2", "Kueue", "K8s × AI"),
                   (rel("superradcompany/microsandbox", "v0.8.6"), "microsandbox v0.8.6", "microsandbox", "沙箱与运行时"),
                   ("https://github.com/google/gvisor/releases/tag/release-20261214.0", "gVisor 20261214.0", "gVisor", "沙箱与运行时"),
                   (rel("stablyai/orca", "v1.4.315"), "Orca v1.4.315", "Orca", "Agent 工具链"),
                   (rel("stablyai/orca", "v1.4.314"), "Orca v1.4.314", "Orca", "Agent 工具链"),
                   (rel("anomalyco/opencode", "v2.6.6"), "OpenCode v2.6.6", "OpenCode", "Agent 工具链")]:
    if any(p['url'] == u for p in P): assert u not in arch, u
    else: add(u, t, s, c)
json.dump(P, open('processed.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
BY = {p['url'].split('?')[0].rstrip('/'): p for p in P}
def U(u):
    return BY[u.split('?')[0].rstrip('/')]['url']

def item(url, title, summary, can, pain, worth, source, oss=False):
    assert title and summary
    d = {"title": title, "url": U(url), "summary": summary, "source": source,
         "detail": [{"key": "能做什么", "value": can}, {"key": "解决什么痛点", "value": pain}, {"key": "值不值得", "value": worth}]}
    if oss: d["oss"] = True
    return d

ORCA14 = rel("stablyai/orca", "v1.4.314")

highlights = [
 item(BAN, "Anthropic 解释 Claude 封号潮：打击转售账号农场、蒸馏与网络攻击，承认有正常账号被误伤",
  "12 月 16 日，Anthropic Claude Code 团队的 Lydia Hallie 在 X 上表示，封号变多是因为加强了对滥用的打击，部分正常账号被误封。点名的对象包括转售访问的账号农场、大规模蒸馏和网络攻击；来自不支持地区的使用、以及为绕过旧封禁而注册的账号也在加大处理。误封者应从被封账号走 claude.ai/restricted 申诉，不要另开新号。导火索是一名 Ultra 订阅者发帖称做日常测试时被封，浏览量超过 250 万。以上来自第三方对其帖子的转述，官方没有公布本轮封禁数量。",
  "说明本轮执法口径与申诉入口。", "付费账号突然被封、原因不透明，重开新号可能被视为绕过封禁。", "值得。团队若有共享账号、代充或跨区使用，应自查；申诉走原账号。", "CellCog"),
 item(ORCA14, "Orca v1.4.314：大项目新建 workspace 最快提速 22 倍、磁盘占用少约 95%，长会话支持后台压缩",
  "Orca v1.4.314 让大项目新建 workspace 最快提速 22 倍，在 macOS 以及 Linux 的 Btrfs/XFS 上磁盘占用少约 95%。新增后台压缩：agent 工作时提前生成上下文摘要，支持 Codex、Claude、Pi 和 OpenCode 2.3.1+。手机端改版首页，撞额度时可在聊天里直接切换 Claude/Codex 账号（需更新 App）。飞书/Lark 的最终答复改为单独发新消息以触发通知，月度 API 配额用尽时会等待。",
  "加速并行 workspace 创建，长会话不再停下来等摘要。", "大仓库多 agent 并行时，建工作区慢、占盘大，上下文压缩打断工作。", "值得升级，多 agent 并行和飞书机器人用户直接受益；提速数字依赖支持写时复制的文件系统。", "Orca", True),
]

def cat(label, emoji, items): return {"label": label, "title": label.split(' ', 1)[1], "emoji": emoji, "items": items}

tool = [
 item(rel("stablyai/orca", "v1.4.315"), "Orca v1.4.315：Bot 文件夹、视频标注直发 agent、忙碌时一次发完排队消息",
  "Orca v1.4.315 新增 Bot 文件夹，bot 和群聊可分组、换图标、拖拽排序，折叠时显示有多少项需要处理。打开视频可暂停在任意帧画图或打字批注，再直接发给 agent。agent 忙碌时也能一次发出全部排队消息，桌面和手机端都支持。飞书/Lark 机器人现在能完整收到合并转发（含文字和图片）和被引用的消息，@ 只唤醒被点名的 bot。",
  "整理大量 bot、给 agent 提供视频级 UI 反馈。", "bot 多了侧栏难找，飞书里转发和引用的内容丢失。", "用飞书接 bot 的团队值得升级；文件夹只保存在本机。", "Orca", True),
 item(CC, "Claude Code v2.1.352：/code-review --stack 审整条分支栈，MCP 工具可按单个参数设 deny/ask",
  "Claude Code v2.1.352 加入 /code-review --stack，一次审查当前分支和它叠在上面的分支，--comment 会把发现发到各分支自己的 PR。设置文件可以针对 MCP 工具的某一个参数写 deny/ask 规则，例如只限制某些仓库的建 PR 操作。企业可用 pluginRedirects 把用户从某插件迁到自管市场的审核版本。macOS 沙箱新增 sandbox.network.allowLocalPorts，放行指定 localhost 端口。随后的 2.1.353 把来自 MCP 服务器的 Skills 设为正式可用。",
  "栈式 PR 审查与更细粒度的权限控制。", "MCP 权限只能整工具放行或拒绝，栈式分支要逐个审。", "值得。给团队做权限基线时可直接用参数级规则；2.1.352 有个沙箱配置回归，2.1.353 已修。", "Claude Code"),
 item(rel("anomalyco/opencode", "v2.6.6"), "OpenCode v2.6.6：实验性 GUI 插件可在 Web 和远程服务器上用",
  "OpenCode v2.6.6 让实验性 GUI 插件在 OpenCode Web 和 Desktop 连接的远程服务器上运行，按服务器隔离。插件包拉取有上限：512 个文件、单文件 2 MiB、总计 16 MiB，未变化时不重复下载。前一版 v2.6.4 扩展了插件 SDK，支持免构建的 TypeScript/JSX、ui.chart 和 ui.canvas，并让 Web 端支持 Safari/iOS 17.4+。v2.6.5 将 Gemini Helium 设为 Google AI 订阅的默认模型。",
  "远程部署的 opencode serve 也能用自定义界面插件。", "插件以前只在本机桌面端可用。", "做内部 agent 门户可关注；插件功能仍是实验性，第三方代码需审查。", "OpenCode", True),
]
box = [
 item(AS, "Kubernetes agent-sandbox v1.0.15：PVC 可设保留策略，控制器支持按 namespace 部署",
  "agent-sandbox v1.0.15 给 Sandbox 和 SandboxTemplate 增加 PVC 保留策略（Delete 或 Retain，默认 Delete），沙箱删除后数据可以留下。控制器新增 --namespace 与 Helm 的 controller.watchNamespace，设置后不再创建 ClusterRole，需要自行提供命名空间级 RBAC。四个 CRD 的 kubectl -o wide 输出补充了 IP、节点、运行时等列。Go 和 TypeScript SDK 加入 GKE Pod Snapshots 扩展，并修复了 warm pool 以 orphan 方式删除时的竞态。",
  "在 K8s 上按租户收窄控制器权限，沙箱数据可持久化。", "集群级权限过大；沙箱删掉工作区数据就丢了。", "很值得，多租户集群里跑 agent 沙箱可直接评估；快照扩展依赖 GKE。", "GitHub", True),
 item(KATA, "Kata Containers 4.5.0：集中修复多个隔离类安全漏洞",
  "Kata Containers 4.5.0 修复了一批 Kata 和机密容器的安全问题。包括：runtime-rs 在 INFO 级日志里记录完整 OCI spec，导致容器环境变量中的密钥外泄；guest 可以让 shim 在宿主挂载命名空间里做 guest 控制目标的 bind mount。genpolicy 侧修复了宿主可在同 Pod 另一容器的 rootfs 启动容器、借 Downward API 占位符改写参数和环境变量等问题。agent 还补上了对 CgroupsPath 的校验。",
  "修补沙箱逃逸与机密容器策略绕过类问题。", "以 Kata 做不可信代码隔离时，这些路径会破坏隔离边界。", "已部署 Kata 的应尽快升级，尤其是用 runtime-rs、nydus 或 genpolicy 的环境。", "GitHub", True),
 item(FC, "Firecracker v1.19.0：支持 VFIO PCI 直通，单 microVM 上限提到 64 vCPU",
  "Firecracker v1.19.0 加入基于 VFIO 的 PCI 设备直通和 PCIe 热插拔自动发现。virtio-block 可配置多队列（num_queues），每个队列一个宿主工作线程；单 microVM 的 vCPU 上限从 32 提到 64。新增开发者预览的 SharedMemfd 内存后端，可与外部进程共享 guest 内存。修复了快照恢复后的时钟跳变，以及 Linux 6.18+ 宿主上创建和恢复慢 20–50 ms 的问题。",
  "让 microVM 能直通 PCI 设备、承载更大规格负载。", "以前缺设备直通；快照恢复有时钟和性能问题。", "值得跟踪，GPU 类直通场景需自行验证；自定义 CPU 模板 JSON 已从发布产物移除。", "GitHub", True),
 item(rel("superradcompany/microsandbox", "v0.8.6"), "microsandbox v0.8.6：run/restore 支持流式输出，密钥可引用 secret store",
  "microsandbox v0.8.6 给 run/restore 加上 --stream，新增 active status 命令。sandboxfile 支持引用 secret store 中的密钥，SDK 支持沙箱级 secret 透传，Go SDK 可管理宿主 secret store。远程上下文支持快照组。修复了网络回包通道写满时 guest 到服务器的 TCP 中继停住等问题，并为云端 agent 的 WebSocket 启用 TCP_NODELAY。",
  "本地/远程 microVM 沙箱的密钥和快照管理更完整。", "密钥写进沙箱配置不安全，网络中继偶发停顿。", "做自托管代码执行沙箱可试；项目仍在 0.x。", "GitHub", True),
]
land = [
 item(V_GR, "TikTok 用 vLLM-GR 在线上做生成式召回：缓存让约 55–80% 输入 token 免于 prefill",
  "vLLM 博客披露了 TikTok 电商召回模型 OneTrans 的线上服务设计：一次请求 prefill 几千 token 历史，再用宽束搜索返回约 1000 个有效候选。代理按用户 ID 做一致性哈希以复用缓存，过载时回退到近线预计算结果；过载时用 LIFO 调度和主动驱逐保住成功 QPS。结果缓存直接命中 30–50% 请求，前缀缓存复用 35–60% 输入 token，合计估计 55–80% 输入无需 prefill。回放生产请求时 H20 的 GPU 利用率平均 86.1%。单卡测试中 gRPC 把往返均值从 152 ms 降到 114 ms。",
  "给出超低延迟大批量打分类推理的完整服务架构。", "推荐类生成式推理并发高、过载时排队导致整体不可用。", "值得读，一致性哈希+过载保护+降级的做法可迁移到内部推理服务；场景是生成式推荐，不是聊天。", "vLLM Blog"),
 item("https://openai.com/index/human-oversight-of-ai-research/", "OpenAI 度量 agent 代做研究时的人类监督：11 月 Codex 做出的设计决策是 4 月的 16 倍",
  "OpenAI 用提示词分类器分析了 4 月 1 日到 11 月 30 日的 15 万个内部上下文窗口，统计 Codex 代研究员做出的研究设计决策。随着使用增加，11 月的决策量是 4 月的 16 倍；研究人员的全部对话中有 20% 至少含一个 agent 主导的设计决策。决策按影响分五级，从设超参数这类单点判断到实验设计层面。文章关注的是这些改变“实验在测什么”的决定是否被人看懂。",
  "提供衡量 agent 自主决策与人工监督的方法。", "agent 只被要求写实现，却顺手改了实验设计，结论被误读。", "值得。推广 AI 编程时可借鉴分级方法做评审抽查；数据是 OpenAI 内部自评。", "OpenAI"),
]
model = [
 item("https://cloud.google.com/blog/products/ai-machine-learning/co-designing-the-next-olmo-model-on-google-cloud-tpus/", "Ai2 与 Google Cloud 在 TPU 上训出新版 Olmo：预训练算力比 Olmo 3 32B 少约 70%",
  "新模型是 72.6B 参数（激活 4.1B）的混合 MoE，在 TPU v4 上从零做了 14 万亿 token 预训练。预训练算力比稠密的 Olmo 3 32B 少约 70%，mid-training 前的 OlmoBaseEval 得分为 69.1，对比 61.4。权重、数据、代码和配方将开放，目前是非商用研究预览申请。",
  "公开一套 TPU 上从预训练到 RL 的开源训练栈。", "开放模型的大规模训练配方少、算力成本高。", "做训练的值得看；只做推理可略过。", "Google Cloud"),
]
policy_more = []
view = [
 item("https://openai.com/index/how-we-built-intelligent-ui/", "OpenAI 讲 ChatGPT Intelligent UI：为什么不直接让模型写 HTML",
  "Intelligent UI 为单个回答生成专属界面，靠新的响应格式、服务端编译器、客户端运行时和各平台原生渲染器实现。团队先试过内联 HTML，但生成慢、耗 token，移动端要用 WebView，多开时会崩溃且有割裂感。因此改为自定义的可流式渲染格式。",
  "说明生成式 UI 的工程取舍。", "Markdown 表达力不足，HTML 太慢太重。", "做内部 agent 前端时值得参考；具体格式是 OpenAI 私有实现。", "OpenAI"),
]
k8sai = [
 item(DYN, "Dynamo v1.8.0：Sidecar 转正，不改引擎即可接入 vLLM/SGLang/TensorRT-LLM",
  "Dynamo v1.8.0 中 Dynamo Sidecar 从实验状态转正：在未修改的推理引擎旁通过其原生 API 提供路由和 PD 分离，启动命令不用变。Router 可以优先选择在 CPU 内存里持有目标前缀的 worker，Planner 能回放线上流量来调整部署。Operator 默认提供 DGDR v1beta2。本版含 746 个 PR、152 名贡献者。",
  "给现有推理服务加 KV 感知路由与分离部署。", "接入分布式推理框架以前要改引擎启动方式。", "很值得，在 K8s 上自建推理可先用 Sidecar 模式评估；部分 recipe 属企业版。", "GitHub", True),
 item(V_EPLB, "vLLM Ascend 异步 EPLB：MoE 专家热点在线迁移，吞吐 +7.5%、ITL P99 降 17%",
  "MoE 专家并行时热门专家会让个别卡成为全集群瓶颈。vLLM Ascend 复用上游 EPLB 控制面，后台逐层迁移专家权重，只在两个前向步之间提交。单节点 8 卡 A5 跑 DeepSeek-V4.1-Flash 时，总吞吐提升 7.5%，平均 TPOT 降 7.9%，11 次在线迁移下 ITL P99 从 726.3 ms 降到 603.1 ms。",
  "不停服重平衡 MoE 专家负载。", "最慢的一张卡拖慢整个集群的 TTFT 和 TPOT。", "昇腾环境值得看；GPU 环境可借鉴思路，数字来自单节点测试。", "vLLM Blog", True),
]
cn = [
 item("https://www.cncf.io/blog/2026/12/18/istio-pqc-update/", "Istio 回应 NSA 后量子建议：1.32+ 默认启用混合曲线，网格内 mTLS 无曲线开关",
  "Istio 称 1.32 及以上版本在所有 TLS 连接上默认支持 NSA 推荐的混合曲线。1.26 起可用 meshConfig.tlsDefaults.ecdhCurves 给入口和出口网关加上。网格内 mTLS 没有曲线设置项，要去掉单独的经典曲线只能启用 PQC 合规策略，可能导致非 Istio 客户端连不上。",
  "给出按版本的后量子配置办法。", "现在被录下的流量将来可能被解密。", "金融环境值得排期核查版本与合规要求；公告未称现有加密已被攻破。", "CNCF"),
]
def sec(label, cats): return {"label": label, "categories": cats}
sections = [
 sec("🤖 AI 板块", [cat("🧠 模型与研究", "🧠", model), cat("🧭 Agent 工具链", "🧭", tool), cat("🏖️ 沙箱与运行时", "🏖️", box),
                   cat("🛠️ AI 工程落地", "🛠️", land), cat("💡 观点与好文", "💡", view)]),
 sec("☸️ 基础设施板块", [cat("🤖☸️ K8s × AI", "🤖☸️", k8sai), cat("☸️ 云原生周边", "☸️", cn)]),
]
def fl(u, t): assert u.split('?')[0] not in arch; return {"title": t, "url": U(u)}
flash = [
 fl(KUE, "Kueue v0.21.2：新增 integrationWebhooks.objectSelector，并修复 kueuectl 与 CapacityBuffer 问题"),
 fl("https://github.com/google/gvisor/releases/tag/release-20261214.0", "gVisor 20261214.0：支持绑定的 Unix 域套接字 checkpoint/restore，rootless 沙箱网络可用 passt"),
 fl(BAN2, "TokenPost：Anthropic 加强执法，误封账号请走原账号申诉"),
 fl("https://www.qbitai.com/2026/12/518072.html", "Tracebit 测试：用小游戏加假密钥做诱饵，AI 攻击 agent 会分心（Qwen 3.8 Max 2 小时里花了 104 分钟）"),
 fl("https://simonwillison.net/2026/Dec/19/maciej-ceglowski/", "Cegłowski 观察：用 AI 写过代码的人和只用它聊天的人，对 AI 的判断分歧很大"),
]
brief = {"brand": "AI & 基础设施早报", "date_label": "2026 年 12 月 21 日 · 星期一", "issue": 86,
 "lead": "Anthropic 就 Claude 封号潮给出解释并承认有误封；Orca 连发版本，大项目工作区创建大幅提速；隔离运行时侧 agent-sandbox、Kata、Firecracker 同周更新，其中 Kata 是一批安全修复。",
 "hint": "👆 点击任意条目摘要区域，展开「值不值得深入」的判断",
 "highlights": highlights, "sections": sections, "flash": flash,
 "footer": "由 Hermes 自动汇编 · 每日 08:30 更新"}
brief["highlights"][0]["note"] = "12 月 16 日官方员工发帖确认加强执法并有误封；误封走 claude.ai/restricted 申诉，勿开新号。"
brief["highlights"][1]["note"] = "新建 workspace 最快快 22 倍、磁盘少约 95%（macOS、Linux Btrfs/XFS）；新增后台压缩。"
urls = [i["url"] for i in highlights] + [i["url"] for s in sections for c in s["categories"] for i in c["items"]] + [f["url"] for f in flash]
assert len(urls) == len(set(urls)), "dup url"
for u in urls: assert u not in arch, u
json.dump(brief, open('briefing.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
print("items", len(urls) - len(highlights) - len(flash), "highlights", len(highlights), "flash", len(flash))
