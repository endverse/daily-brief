import json, urllib.request
NEW = [
 dict(title="Claude Code v2.1.336：企业管理员控制台的 hooks/状态栏下发，Retry Watchdog 可提前结束子 agent 等待", url="https://github.com/anthropics/claude-code/releases/tag/v2.1.336", source="GitHub Releases", category="Agent 工具链", summary="Anthropic 发布 Claude Code v2.1.336。企业管理员控制台设置的 hooks 与状态栏可直接下发到客户端；Bedrock/Mantle/Vertex Agent Platform/Foundry 连接支持自定义 base URL；新增 CLAUDE_CODE_RETRY_WATCHDOG_MAX_SUBAGENT_MODEL_LIMIT_WAIT_MS，让无人值守模式在额度用尽时直接结束子 agent 等待而不是睡到重置。"),
 dict(title="Orca v1.4.291：实验性自动换号，一个账号额度耗尽自动切下一个", url="https://github.com/stablyai/orca/releases/tag/v1.4.291", source="GitHub Releases", category="Agent 工具链", summary="Orca v1.4.291 加入实验性 Account order + 自动切换：某个 agent 用量耗尽时自动选下一个可用已保存账号。另有 bot 任务可转派给其他 bot/自己、有开放 PR 或活跃 worker 时禁止关闭条目、headless chat 在 orcad/orca serve 重启后继续运行。"),
 dict(title="opencode v2.4.4：HTTP hook 可伪造模型响应，工作区沙箱约束收紧", url="https://github.com/anomalyco/opencode/releases/tag/v2.4.4", source="GitHub Releases", category="Agent 工具链", summary="opencode v2.4.4 允许 session.http.request 插件 hook 直接设置 event.response 回答模型 HTTP 请求（可做自定义网关、mock、请求拦截）；新增 opencode://session/<id> 深链与按 ID 跳转会话；同时收紧工作区沙箱边界与按 OS 的路径大小写敏感性，ripgrep 升到 15.2.0。"),
 dict(title="Istio 1.31.5 安全补丁：xDS NACK 打挂 istiod（CVSS 8.6）、外部签名者 SAN 身份混淆（8.2）", url="https://github.com/istio/istio/releases/tag/1.31.5", source="GitHub Releases", category="K8s 核心", summary="Istio 1.31.5（12 月 2 日）修两枚高危：GHSA-r567-vfff-9c27（CVSS 8.6）未订阅类型的 xDS NACK 让 istiod 解引用 nil 并退出，无需凭据即可反复打挂控制面；GHSA-jjv7-h974-mjch（8.2）外部签名者复制 CSR SAN 时可用错编码 SAN 夹带第二个身份，istiod 会误认证为另一 service account。"),
 dict(title="Cilium 1.21.0-pre.5：ClusterNetworkPolicy 默认开启，新增 Network QoS CRD 与 HostPort 冲突检查", url="https://github.com/cilium/cilium/releases/tag/v1.21.0-pre.5", source="GitHub Releases", category="K8s 核心", summary="Cilium 1.21.0-pre.5 默认启用 Kubernetes ClusterNetworkPolicy 支持并由 operator 安装 CRD；新增 alpha 的 CiliumQoSMechanism/CiliumQoSClass/CiliumQoSPolicy 三个 CRD（--enable-qos 门控）；agent 默认检查 HostPort 与主机进程监听冲突并拒绝 Pod 创建。"),
 dict(title="Kueue v0.20.9：DRA 多扩展资源按节点独立评估，fairshare 抢占不再随机选同级 Cohort", url="https://github.com/kubernetes-sigs/kueue/releases/tag/v0.20.9", source="GitHub Releases", category="K8s × AI", summary="Kueue v0.20.9 修 DRA 相关回归：开启 KueueDRADeviceFeasibility 时，同时申请多个 DRA 扩展资源的 Pod 会被错误拒绝，现在按节点逐个扩展资源评估（与 kube-scheduler 一致）；fairshare 抢占改为按下一个候选排序打破同级 Cohort 平局，避免抢占更高优先级 Workload。"),
 dict(title="Qwen4-35B-A3B 开源当天进 vLLM：35B 总参/3B 激活、1M 上下文，单张 B300 出 514 tok/s", url="https://vllm.ai/blog/2026-12-04-qwen4-35b-a3b", source="vLLM Blog", category="模型与研究", summary="阿里 Qwen4 系列首个开源模型 Qwen4-35B-A3B 发布，vLLM 当天支持 NVIDIA Blackwell/Hopper、AMD MI350X/MI355X 与阿里平头哥真武 PPU。多模态 MoE：35B 总参、3B 激活，另有 20B N-gram embedding 与 2B MTP 模块，原生 1M token 上下文；单张 B300 上 FP8 权重单请求 514 tokens/s（SPEED-Bench 推荐采样）。"),
 dict(title="Amazon Ergo 1.1T MoE 进 vLLM：55B 激活、1M 上下文、DSpark 投机解码让单用户解码近 3 倍", url="https://vllm.ai/blog/2026-12-01-amazon-ergo", source="vLLM Blog", category="模型与研究", summary="Amazon Frontier Model Research 的 Ergo 是 1.1T 稀疏 MoE（每 token 激活 55B），262K 词表、1M token 上下文，面向长程推理与 agentic coding。vLLM 当天给出 GB300/GB200/B300/8×H200 配方；全局层与草稿层用选择性 FP8 KV cache，KV 容量近翻倍；8×B300 上默认 DSpark 把单用户解码提到近 3 倍、并发 256 时聚合吞吐 1.66×，自适应验证可到 1.89×。"),
 dict(title="OpenAI 12 月起把 ChatGPT 与 Codex 的额度合并成一份 token 配额", url="https://help.openai.com/en/articles/20001625-understanding-chatgpt-and-codex-usage-limits", source="OpenAI Help Center", category="平台政策与风控", summary="OpenAI 帮助中心（3 天前更新）确认：12 月起 Plus、Pro、Business 的用量额度在 ChatGPT 与 Codex 之间共用，按 token 计量；Instant chat 不占额度，高级模型与复杂任务消耗更多。Settings → Usage 里可看合并后的剩余量与重置时间，用尽可等待重置、升级或购买 credits。"),
]
for it in NEW:
    u=it["url"]
    try:
        req=urllib.request.Request(u, headers={'User-Agent':'Mozilla/5.0'})
        it["http"]=urllib.request.urlopen(req, timeout=25).status
    except Exception as e:
        it["http"]=str(e)[:60]
print([(x['http'],x['title'][:35]) for x in NEW])
items=json.load(open('processed_dedup.json'))
# drop story dup already published: KubeVirt CNCF 12-03 == issue 12-01
before=len(items)
items=[x for x in items if 'rebuilding-2500-vm-test-lab' not in x['url']]
print('dropped kubevirt', before-len(items))
items += NEW
json.dump(items, open('processed.json','w'), ensure_ascii=False, indent=1)
print('processed.json total', len(items))
