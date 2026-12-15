# -*- coding: utf-8 -*-
import json, os, re, glob, urllib.request
from urllib.parse import urlsplit, parse_qsl, urlencode
os.chdir(os.path.dirname(os.path.abspath(__file__)))

def norm(u):
    u = u.replace('&amp;', '&').strip()
    s = urlsplit(u)
    q = [(k, v) for k, v in parse_qsl(s.query, keep_blank_values=True) if not k.lower().startswith('utm_')]
    return f"{s.scheme.lower()}://{s.netloc.lower()}{s.path.rstrip('/')}" + (("?" + urlencode(q)) if q else "")

arch = {norm(h) for f in glob.glob('20*/*.html') for h in re.findall(r'href="([^"]+)"', open(f, encoding='utf-8').read()) if h.startswith('http')}
proc = json.load(open('processed.json', encoding='utf-8'))
have = {i['url'] for i in proc}

EXTRA = [
 dict(title="Claude Code v2.1.347", url="https://github.com/anthropics/claude-code/releases/tag/v2.1.347",
      summary="Claude Code v2.1.347：新增 /eval-builder（付费档 beta）用历史 PR 回归测试 /code-review，新增 /desktop 与 claude --desktop 把会话复制到 Claude Desktop（先询问），VS Code 与后台会话在切换账号/组织前提示，macOS/Linux/WSL 拒绝 rm 家目录与磁盘根，MCP server 的 skills 在 Bedrock/Vertex/Foundry 可用（beta），企业可用 IdP OIDC 登录。",
      published="2026-12-14", source="Claude Code", source_cat="Agent工具链-官方", extra={'gapfill': True},
      board="AI", category="Agent 工具链", oss=False, hot_score=15, is_hot=False),
 dict(title="Orca v1.4.310", url="https://github.com/stablyai/orca/releases/tag/v1.4.310",
      summary="Orca v1.4.310：多窗口上线（bot/项目/工作区/标签页可拆到独立窗口），支持 Antigravity 新登录，新增 Telegram 连接器，AI 供应商账号统一列表，手机端视频即时预览；Windows ARM64 仍停在 1.4.308。",
      published="2026-12-14", source="Orca", source_cat="Agent工具链-官方", extra={'gapfill': True},
      board="AI", category="Agent 工具链", oss=False, hot_score=14, is_hot=False),
 dict(title="OpenCode v2.5.1", url="https://github.com/anomalyco/opencode/releases/tag/v2.5.1",
      summary="OpenCode v2.5.1：桌面端 tab strip 不再对每个标签做重复工作；composer 的模型/agent 选择器跨客户端同步；Claude Agent plan 限额按 quota 错误报出重置时间而不是重试；OpenAI 结构化拒绝归为内容过滤；修 Code Mode 子调用记录与输入 schema 修复。",
      published="2026-12-10", source="OpenCode", source_cat="Agent工具链-官方", extra={'gapfill': True},
      board="AI", category="Agent 工具链", oss=True, hot_score=13, is_hot=False),
 dict(title="E2B e2b@2.68.0", url="https://github.com/e2b-dev/E2B/releases/tag/e2b%402.68.0",
      summary="E2B JS/TS SDK 2.68.0：用 openapi-typescript schema 生成的极简内部 HTTP 客户端替换 openapi-fetch（Breaking：ApiClient.api 类型与 middleware 语义变化）；沙箱方法按 HTTP 状态识别 404/409（含无 body）；Bun 原生支持 proxy 选项，不支持的运行时直接抛 InvalidArgumentError；onTimeout 默认 kill；files.read 拒绝未知 format。",
      published="2026-12-14", source="E2B", source_cat="沙箱-官方", extra={'gapfill': True},
      board="AI", category="沙箱与运行时", oss=True, hot_score=13, is_hot=False),
 dict(title="microsandbox v0.9.0-rc.2", url="https://github.com/superradcompany/microsandbox/releases/tag/v0.9.0-rc.2",
      summary="microsandbox v0.9.0-rc.2：修 Linux jail-v1 的问题、诊断与文档（supervisor），为 0.9.0 的 RC 版本。",
      published="2026-12-08", source="microsandbox", source_cat="沙箱-官方", extra={'gapfill': True},
      board="AI", category="沙箱与运行时", oss=True, hot_score=9, is_hot=False),
 dict(title="gVisor 20261207.4", url="https://github.com/gvisor/gvisor/releases/tag/release-20261207.4",
      summary="gVisor release-20261207.4：20261207 线上的单条 cherry-pick 补丁版本。",
      published="2026-12-12", source="gVisor", source_cat="沙箱-官方", extra={'gapfill': True},
      board="AI", category="沙箱与运行时", oss=True, hot_score=9, is_hot=False),
 dict(title="BuildKit v0.35.2", url="https://github.com/moby/buildkit/releases/tag/v0.35.2",
      summary="BuildKit v0.35.2 安全修复：拒绝前端构造的畸形 LLB mount 操作（防 buildkitd 崩溃）、阻止恶意客户端/构建上下文把临时文件写出 state 目录、校验拉取到的 Git tag 指向服务端声明的 commit 防缓存投毒（GHSA-629v-58qm-3gw6 等 5 个 GHSA）。",
      published="2026-12-10", source="BuildKit", source_cat="云原生-官方", extra={'gapfill': True},
      board="基础设施", category="云原生周边", oss=True, hot_score=11, is_hot=False),
 dict(title="Kueue 接入 Karpenter CapacityBuffer：配额准入要等真实容量", url="https://kubezilla.io/kueue-karpenter-capacitybuffers/",
      summary="Kueue v0.21 新增 CapacityBuffer 准入检查：通过 K8s SIG Autoscaling 的 CapacityBuffer（autoscaling.x-k8s.io/v1alpha1）与 CapacityBufferConfig（managedResources: nvidia.com/gpu、timeoutSeconds），让 Karpenter 启动的算力先被确认可用再让作业进入，避免 Kueue 只按配额准入后 Pod 长期 Pending 并锁死配额；两 API 均为 alpha。",
      published="2026-12-14", source="Kubezilla", source_cat="K8s-AI", extra={'gapfill': True},
      board="基础设施", category="K8s × AI", oss=False, hot_score=14, is_hot=False),
 dict(title="Kubernetes 与 Docker Sandboxes（sbx）：三种跑 AI agent 的方式", url="https://kubezilla.io/kubernetes-docker-sandboxes-sbx/",
      summary="Docker Sandboxes（sbx）为每个 AI coding agent 起独立 microVM（自带内核、文件系统、网络与私有 Docker daemon），文章给出三种与 Kubernetes 结合的用法：沙箱内 kind/k3d 起一次性集群练手、项目目录挂载后跑 sbx run claude --name k8s-lab、用 sbx policy 控制访问；无需 Docker Desktop。",
      published="2026-12-14", source="Kubezilla", source_cat="K8s-AI", extra={'gapfill': True},
      board="基础设施", category="K8s × AI", oss=True, hot_score=13, is_hot=False),
 dict(title="vLLM 让 GPU 在 sleep 时把显存还给训练器：16,730 MiB 降到 3 MiB", url="https://vllm.ai/blog/2026-12-07-sleep-whole-gpu",
      summary="vLLM 与 NVIDIA、阿里云合作，在 colocated RL 场景把 DeepSeek-V4.1-Flash（DP4EP4，GB300 节点）sleep 时最忙 GPU 的占用从 16,730 MiB 降到 3 MiB：level-1 sleep 把权重放主机内存并丢弃 KV cache；首个周期后 sleep 3–6 s、wake 4–7 s，精度不变，重启则要重新加载权重 135–175 s 并重放 118 个 CUDA graph。",
      published="2026-12-07", source="vLLM", source_cat="K8s-AI", extra={'gapfill': True},
      board="基础设施", category="K8s × AI", oss=False, hot_score=14, is_hot=False),
 dict(title="Modal Windows Sandboxes 公测：每个沙箱一台 Windows Server 2025 microVM，Computer Use 开箱可用", url="https://modal.com/blog/windows-sandboxes-available-beta",
      summary="Modal 上线 Windows Sandboxes 公测：每个沙箱是一台完整授权的 Windows Server 2025 microVM，跑在 Cloud Hypervisor + 原生 KVM 上，与主机及其他租户不共享内核；沿用 Linux Sandbox API，预配置 1920x1080 无头桌面，GUI 应用、截图、鼠标键盘自动化与 Windows UI Automation 都能通过 exec() 直接用，Volumes/Secrets/Tunnels/Outbound Policies 等既有能力开箱继承。",
      published="2026-12-14", source="Modal", source_cat="沙箱-官方", extra={'gapfill': True},
      board="AI", category="沙箱与运行时", oss=False, hot_score=15, is_hot=False),
 dict(title="vLLM-Ascend 在 64 NPU Atlas 950 SuperPoD 上评测 DeepSeek-V4.1-Flash", url="https://vllm.ai/blog/2026-12-14-atlas-950-superpod-deepseek-v41-flash",
      summary="vLLM-Ascend 在 64 张昇腾 NPU（8 节点、Atlas 950 SuperPoD）上跑 DeepSeek-V4.1-Flash 的 128K/1K decode：DEP64（DP64+EP64+TP1）下 32 并发/NPU 达 6,604.65 output tok/s/NPU，DEP8 为 3,409.63（+93.7%），平均 decode step 从 30.13 ms 降到 15.80 ms；模型 384 路由专家、每 rank 一份副本即每 NPU 7 个物理专家，配 W4A4 与 DSpark 投机解码。",
      published="2026-12-14", source="vLLM", source_cat="K8s-AI", extra={'gapfill': True},
      board="基础设施", category="K8s × AI", oss=False, hot_score=13, is_hot=False),
]
added = []
for g in EXTRA:
    if g['url'] in have or norm(g['url']) in arch:
        print('skip', g['url']); continue
    try:
        st = urllib.request.urlopen(urllib.request.Request(g['url'], headers={'User-Agent': 'Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36'}), timeout=20).status
    except Exception as e:
        st = getattr(e, 'code', str(e))
    if st not in (200, 403, 429):
        print('http fail', st, g['url']); continue
    proc.append(g); added.append(g['url'])
json.dump(proc, open('processed.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
print('added', len(added), 'total', len(proc))
