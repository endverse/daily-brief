import json, os, re, glob, urllib.request
from urllib.parse import urlsplit, parse_qsl, urlencode

os.chdir(os.path.dirname(os.path.abspath(__file__)))

def norm(u):
    u = u.replace('&amp;', '&').strip()
    s = urlsplit(u)
    q = [(k, v) for k, v in parse_qsl(s.query, keep_blank_values=True) if not k.lower().startswith('utm_')]
    return f"{s.scheme.lower()}://{s.netloc.lower()}{s.path.rstrip('/')}" + (("?" + urlencode(q)) if q else "")

arch = set()
for f in glob.glob('20*/*.html'):
    for h in re.findall(r'href="([^"]+)"', open(f, encoding='utf-8').read()):
        if h.startswith('http'):
            arch.add(norm(h))

GAP = [
 dict(title="Orca v1.4.309：飞书/Lark 连接器（扫码接入群聊，无需 Orca Cloud 登录）、编辑器代码导航与 Vim 模式",
      url="https://github.com/stablyai/orca/releases/tag/v1.4.309", source="Orca",
      published="2026-12-13", board="AI 板块", category="Agent 工具链", oss=True, hot_score=14,
      summary="Orca v1.4.309 把飞书/Lark 做成原生连接器：Bot 可在飞书群聊与话题里对话，飞书侧扫码即可接入、Lark 侧走自定义应用，连接器跑在本机或已配对主机上，不需要 Orca Cloud 登录。编辑器补上免配置的 Go to Definition / Find References / hover、跨语言 import 解析与 Vim 模式；所有 agent CLI 的更新收敛成侧栏一个 pill，模型选不到新模型时提示直接 run codex update。"),
 dict(title="Yucca：把 microVM 沙箱状态放进 CXL 内存池，跨节点 fork 40–90ms",
      url="https://arxiv.org/abs/2612.14394", source="arXiv", published="2026-12-09",
      board="AI 板块", category="沙箱与运行时", oss=False, hot_score=13,
      summary="Yucca 是面向 microVM 沙箱的内存管理系统，让 agent 的任一中间决策点都能直接 fork 出分支，并把状态通过 CXL 2.0 内存池跨节点共享，避免走分布式文件系统搬快照。在真实 CXL 内存池上测得远程 fork 40–90ms，比 E2B + DFS 快 12.1–243.9 倍、比带 CXL 的 Firecracker 基线快 2.5–257.2 倍；8 类 agent 负载几何平均加速 4.69 倍。"),
 dict(title="Uvac：按「内存曲线」预测调度 agent 沙箱，SLO 内吞吐 +43% 且零 OOM",
      url="https://arxiv.org/abs/2612.13915", source="arXiv", published="2026-12-08",
      board="AI 板块", category="沙箱与运行时", oss=False, hot_score=12,
      summary="Uvac 观察到 agent 沙箱的内存峰值短促、且能从历史执行与下一步工具调用部分预测，于是用预测的内存曲线指导放置，运行中按轮次回收内存并管理 CPU 争用。5 类 agent 负载上，在满足延迟 SLO 的前提下吞吐比最强基线高 43%，零 OOM kill，距「完美预测」的 oracle 只差 6%。"),
 dict(title="ForkTide：兄弟沙箱按 lineage 放置，8 个分支共享 128MiB 状态只落 44MiB 物理页",
      url="https://arxiv.org/abs/2612.01191", source="arXiv", published="2026-12-01",
      board="AI 板块", category="沙箱与运行时", oss=False, hot_score=11,
      summary="ForkTide 针对并行代码 agent 的「兄弟沙箱」问题：同源分支共享父状态，但并发编译/测试会挤在同一台机器的执行槽与存储队列上。它用 per-host fork broker 重建不可变祖先映射，让被驱逐再恢复的分支仍保持页共享，并用考虑 lineage 驻留与工具宽度干扰的多阶段放置器定价。4,320 次恢复的 Linux 实测中，8 个兄弟只映射 128MiB 跟踪状态的 44MiB 物理页，冷批就绪 15.03–27.73ms。"),
 dict(title="SnapClaw：把 agent 权限拆成「逐步最小权限」，防御成功率 43.6%→96.4%",
      url="https://arxiv.org/abs/2612.16134", source="arXiv", published="2026-12-10",
      board="AI 板块", category="安全与治理", oss=False, hot_score=12,
      summary="SnapClaw 指出 agent 平台普遍给的是「整任务持久权限」，间接提示注入可跨步骤串权。它用沙箱隔离 + 外部可信控制器，把多步 workflow 编译成不可变的逐步权限计划，每步只激活该步权限、换步前全部回收。140 个对抗任务 + 120 个良性任务上，防御成功率从 OpenClaw 的 43.6% 提到 96.4%。"),
 dict(title="Kubernetes v1.38（12 月 16 日）前瞻：kubelet 改由 CRI RuntimeConfig 取 cgroup driver，旧配置默认失效",
      url="https://kubezilla.io/kubernetes-v1-38-sneak-peek-changes/", source="Kubezilla",
      published="2026-12-12", board="基础设施", category="K8s 核心技术", oss=False, hot_score=12,
      summary="v1.38 定于 12 月 16 日发布。最可能咬到节点运维的是 cgroup driver：kubelet 改为通过 CRI RuntimeConfig 向容器运行时询问，kubelet 配置里的 cgroupDriver 字段被弃用且默认拒绝（除非开临时 LegacyCgroupDriverFallback），kubeadm 也不再默认 systemd；运行时若无法上报，kubelet 会在节点注册前退出。其余：移除 KUBECTL_*_WEBSOCKETS 环境变量（WebSocket 恒为首选、SPDY 兜底）、kuberc 的 name 字段废弃、cgroup v2 + LimitedSwap 下按 pod 级内存设置算 swap（request=limit 的 pod 完全不给 swap）。"),
 dict(title="KAI-Scheduler v0.19.2：准入 webhook 改滚动升级不再拒建 Pod，DRA 扩展资源可通过 node-fit",
      url="https://github.com/NVIDIA/KAI-Scheduler/releases/tag/v0.19.2", source="NVIDIA",
      published="2026-12-10", board="基础设施", category="K8s × AI", oss=True, hot_score=11,
      summary="NVIDIA KAI-Scheduler v0.19.2 修了升级期最疼的一处：operator 不再先删后建准入 webhook，而是滚动替换、新副本先服务，升级窗口内 pod 创建不再被拒。同时修了 DRA-backed 扩展资源的 node-fit 检查（普通 pod 不再被误判）、topology required level 在作业节点共享更低层域时提前满足、Ray pod grouper 读取不存在的 suspended 字段导致 PodGroup minMember 卡住 worker 的问题。"),
 dict(title="Kueue v0.20.10：修 Helm --reuse-values 复用旧镜像 tag、priority-booster 负值反向提权",
      url="https://github.com/kubernetes-sigs/kueue/releases/tag/v0.20.10", source="GitHub Releases",
      published="2026-12-10", board="基础设施", category="K8s × AI", oss=True, hot_score=6,
      summary="0.20 线补丁：Helm upgrade --reuse-values 不再沿用旧 release 的镜像 tag；priority-booster 的负 timeSharing.negativeBoost 会被拒绝启动而不是反向提权；SparkApplication 的模板 init container 纳入配额预留。"),
 dict(title="gVisor 20261207.3：收紧 arch_prctl seccomp 过滤，修 pgalloc 销毁 MemoryFile 时的 chunk 改写",
      url="https://github.com/gvisor/gvisor/releases/tag/release-20261207.3", source="GitHub Releases",
      published="2026-12-10", board="AI 板块", category="沙箱与运行时", oss=True, hot_score=6,
      summary="周更补丁三条：systrap 收紧 arch_prctl 的 seccomp 过滤并把 stub 设为 non-dumpable；pgalloc 在销毁 MemoryFile 时不再改写 chunk slice（#18382）；rdmaproxy 给 mlx5 CQ/PD 输出缓冲定尺寸。"),
]

proc = json.load(open('processed.json', encoding='utf-8'))
have = {it['url'] for it in proc}
added, skipped = [], []
for g in GAP:
    if g['url'] in have:
        skipped.append(('already', g['url'])); continue
    if norm(g['url']) in arch:
        skipped.append(('archived', g['url'])); continue
    try:
        r = urllib.request.urlopen(urllib.request.Request(g['url'], headers={'User-Agent': 'Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36'}), timeout=20)
        st = r.status
    except Exception as e:
        st = getattr(e, 'code', str(e))
    if st not in (200, 403, 429):
        skipped.append((f'http:{st}', g['url'])); continue
    rec = dict(g); rec['is_hot'] = False; rec['extra'] = {'gapfill': True}
    proc.append(rec); added.append(g['url'])

json.dump(proc, open('processed.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
print('added', len(added), 'skipped', len(skipped), 'total', len(proc))
for s in skipped: print(' skip', s)
# post-append re-check against archive
bad = [it['url'] for it in proc if norm(it['url']) in arch]
print('post-append archived hits:', len(bad))
for b in bad[:10]: print('  ', b)
