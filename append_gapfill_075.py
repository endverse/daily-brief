#!/usr/bin/env python3
"""Issue 075 gap-fill: agent toolchain / sandbox / K8s x AI items, HTTP-checked then appended to processed.json."""
import json, ssl, urllib.request, glob, re, html, datetime

ctx = ssl.create_default_context(); ctx.check_hostname = False; ctx.verify_mode = ssl.CERT_NONE
UA = "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/131.0 Safari/537.36"

def status(u):
    for m in ("HEAD", "GET"):
        try:
            r = urllib.request.urlopen(urllib.request.Request(u, headers={"User-Agent": UA}, method=m), timeout=20, context=ctx)
            return r.status
        except urllib.error.HTTPError as e:
            if m == "GET":
                return e.code
        except Exception as e:
            if m == "GET":
                return str(e)[:40]
    return None

# archive URL set (normalized) so gap-fill can't re-introduce a published link
arch = set()
for f in glob.glob('20*/*.html'):
    raw = open(f, encoding='utf-8', errors='ignore').read()
    for m in re.finditer(r'href="(https?://[^"]+)"', raw):
        u = html.unescape(m.group(1))
        arch.add(re.sub(r'\?.*$', '', u).rstrip('/').lower())

NEW = [
 dict(title="OpenSandbox 1.3.1-rc.2：暂停恢复快 46%，execd 长流式输出不再把沙箱撑爆",
      url="https://github.com/opensandbox-group/OpenSandbox/releases/tag/release-1.3.1-rc.2",
      summary="阿里 OpenSandbox 的 1.3.1 第二个候选版：Firecracker dirty-page 跟踪默认开启，OverlayBD 内存快照改为增量分层；reconciler 轮询改成 100/250/500ms 退避，pause 墙钟从 2165ms 降到 1168ms（约 46%）。execd 去掉 Jupyter 流式历史的堆内累积，500k 帧实测堆内存从 91.35MiB 降到 1.26MiB、吞吐 +43%~56%。新增 [egress.scan_detection] 三档（off/detect/quarantine），把出口扫描采样与隔离策略收归管理员。",
      published="2026-12-06T00:00:00+00:00", source="GitHub", source_cat="AI-开源",
      board="AI 板块", category="沙箱与运行时", oss=True, hot_score=15, is_hot=False),
 dict(title="Agent Sandbox v1.0.13：PodScheduled/Finished 条件持久化，sandboxd 以 PID 1 回收孤儿进程",
      url="https://github.com/kubernetes-sigs/agent-sandbox/releases/tag/v1.0.13",
      summary="SIG-Apps 的 Kubernetes Agent Sandbox 发 v1.0.13：Pod 被 kubectl drain 删掉不再误标 Finished、不再触发 ttlSecondsAfterFinished；sandboxd 作为 PID 1 时靠 SIGCHLD + 10s 周期扫描回收孤儿孙进程，daemon 关闭时对 Execute 起的子进程先 SIGTERM 再 SIGKILL。sandbox-router 从旧 Python 版迁移时会 fail closed——检测到 ROUTER_AUTH_TOKEN 却用 allow-all/tokenreview 无强制 token 就拒绝启动。",
      published="2026-12-03T00:00:00+00:00", source="GitHub", source_cat="AI-开源",
      board="AI 板块", category="沙箱与运行时", oss=True, hot_score=14, is_hot=False),
 dict(title="Orca v1.4.292/293：一个文件夹装多个仓库当单项目，WSL 主机默认开启",
      url="https://github.com/stablyai/orca/releases/tag/v1.4.292",
      summary="Orca 292 加了多仓库源码管理视图：一个文件夹里的多个 repo 算一个项目，每个 workspace 为每个 repo 建 worktree，合并出统一的 PR/CI 徽章。WSL 主机转正默认开启，Gemini CLI 以终端/Chat/bot 三种形态回归（Gemini Code Assist 企业版、Vertex、付费 API key），新增 MiniMax M4 与 Qoder CLI CN。293 补齐大仓 worktree 删除速度、WSL 发行版停止状态显式提示与手机端终端输入顺序修复。",
      published="2026-12-06T00:00:00+00:00", source="GitHub", source_cat="AI-开源",
      board="AI 板块", category="Agent 工具链", oss=True, hot_score=13, is_hot=False),
 dict(title="MCP 官方 servers v2.7.0：一次修 32 个安全公告，其中 5 个 critical",
      url="https://github.com/modelcontextprotocol/servers/releases/tag/v2.7.0",
      summary="官方 MCP servers 仓库发 v2.7.0，修掉 32 个安全公告（5 critical / 11 high / 9 medium / 7 low），受影响包包含 filesystem 2.4.2、git 2026.12.5、memory 2.2.3、sequential-thinking 2.2.1、fetch/time 2026.12.5。critical 集中在 mcp-server-git：git_merge/git_branch 会执行仓库自身配置的 gpg.program，git_add 在非 160000 gitlink 模式下会跑子模块 filter 命令，稀疏索引不可展开时也能让子模块 filter driver 执行。",
      published="2026-12-05T00:00:00+00:00", source="GitHub", source_cat="AI-开源",
      board="AI 板块", category="安全与治理", oss=True, hot_score=13, is_hot=False),
 dict(title="LWS v1.1.0：DisaggregatedSet 支持百分比灰度，NVIDIA ComputeDomains 进 alpha",
      url="https://github.com/kubernetes-sigs/lws/releases/tag/v1.1.0",
      summary="LeaderWorkerSet v1.1.0 给多机推理铺路：DisaggregatedSet 能按组/切片做百分比灰度（maxConcurrentSlices 控并发），rollout 期间可 Immediate 提前扩容，subRoleScaleDelaySeconds 让多 subrole 池复用；新增 NVIDIA ComputeDomains alpha（AutoComputeDomain 自动注入 ResourceClaim）与 Volcano topology 注解。breaking：Helm/Kustomize 默认开启元数据保护，需要能创建 ValidatingAdmissionPolicy，kube-controller-manager 必须开 use-service-account-credentials。",
      published="2026-12-04T00:00:00+00:00", source="GitHub", source_cat="AI-开源",
      board="基础设施板块", category="K8s × AI", oss=True, hot_score=14, is_hot=False),
 dict(title="KAI-Scheduler v0.19.1：NUMA 组进调度模型，GPU 显存/算力份额可设上限",
      url="https://github.com/NVIDIA/KAI-Scheduler/releases/tag/v0.19.1",
      summary="NVIDIA KAI-Scheduler v0.19.1：把 Model Memory Manager 的 NUMA 组纳入调度并导出 Pod 级显存占用归属；NvFraction 模式下新增 gpu-memory.limit 与 gpu-fraction.limit 两个 fraction 上限。新增在节点上做 opt-in 抢占/回收，为 kubelet 延后的原地 resize 腾位；DRA admin access 的 GPU claim 不再计入 GPU 用量。",
      published="2026-12-01T00:00:00+00:00", source="GitHub", source_cat="AI-开源",
      board="基础设施板块", category="K8s × AI", oss=True, hot_score=12, is_hot=False),
 dict(title="containerd 2.3.8：修镜像拉取被误判无进度取消、推送鉴权失败挂死",
      url="https://github.com/containerd/containerd/releases/tag/v2.3.8",
      summary="containerd 2.3 LTS 线第八个补丁版：CRI 侧修「layer 正在解包却因无进度导致镜像拉取被取消」，分发侧修没实现 pull capability 的 registry host 被尝试拉取、以及 registry 鉴权失败时 push 无限挂起，存储侧修 content copy 把 -1 当未知尺寸拒绝的回归。",
      published="2026-12-03T00:00:00+00:00", source="GitHub", source_cat="云原生",
      board="基础设施板块", category="K8s 核心技术", oss=True, hot_score=9, is_hot=False),
 dict(title="Istio 1.30.9：老维护线回移 xDS NACK 打停 istiod 的 8.6 分漏洞",
      url="https://github.com/istio/istio/releases/tag/1.30.9",
      summary="Istio 1.30.9 把此前在 1.31.5/1.32.1 修掉的 ISTIO-SECURITY-2026-010 回移到 1.30 线：对未订阅类型的 xDS NACK 会让 istiod 解引用空 watched resource 后退出，15010 端口无需任何凭证即可重复打停控制面，影响配置分发、证书签发与注入/校验 webhook。",
      published="2026-12-02T00:00:00+00:00", source="GitHub", source_cat="云原生",
      board="基础设施板块", category="K8s 核心技术", oss=True, hot_score=9, is_hot=False),
 dict(title="Gemini CLI v0.73.0-preview.2",
      url="https://github.com/google-gemini/gemini-cli/releases/tag/v0.73.0-preview.2",
      summary="Gemini CLI 0.73 预览版的第二个构建，具体变更以 release 页为准。",
      published="2026-12-02T00:00:00+00:00", source="GitHub", source_cat="AI-开源",
      board="AI 板块", category="Agent 工具链", oss=True, hot_score=8, is_hot=False),
]

proc = json.load(open('processed.json'))
have = {it['url'] for it in proc}
added = 0
for it in NEW:
    base = re.sub(r'\?.*$', '', it['url']).rstrip('/').lower()
    if base in arch:
        print("SKIP(archive):", it['url']); continue
    if it['url'] in have:
        print("SKIP(dup):", it['url']); continue
    st = status(it['url'])
    print(st, it['url'])
    if st not in (200, 403, 429):
        print("  -> DROP, status", st); continue
    it['extra'] = {}
    proc.append(it); added += 1

json.dump(proc, open('processed.json', 'w'), ensure_ascii=False, indent=1)
print("appended", added, "total", len(proc))
