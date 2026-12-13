import json, os, urllib.request, ssl
os.chdir(os.path.dirname(os.path.abspath(__file__)))
ctx = ssl.create_default_context(); ctx.check_hostname=False; ctx.verify_mode=ssl.CERT_NONE
UA='Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36'

def st(u):
    for m in ('HEAD','GET'):
        try:
            r=urllib.request.urlopen(urllib.request.Request(u,headers={'User-Agent':UA},method=m),timeout=20,context=ctx)
            return r.status
        except Exception as e:
            c=getattr(e,'code',None)
            if c: return c
    return 'ERR'

GAP = [
 ("Orca v1.4.308：MCP Apps 直接开在 Claude/Codex 对话里，手机端聊天重排","https://github.com/stablyai/orca/releases/tag/v1.4.308",
  "Orca v1.4.308（2026-12-12）把 MCP Apps 嵌进 Claude 与 Codex 对话、手机端聊天统一字号与卡片式布局、Linux 桌面加系统托盘与 dock 未读角标，并新增 /plan 带提示词、API key 登录的当日花费显示与磁盘清理。","GitHub Releases","Agent 工具链",True),
 ("vLLM + Dynamo 在 Vera Rubin NVL72 上跑 Kimi K3.1 Pro：每 GPU 吞吐 8.08× GB300","https://vllm.ai/blog/2026-12-10-kimi-k31-pro-vera-rubin",
  "vLLM 官方博客给出 SemiAnalysis AgentX 上的实测：单 GPU 103.5K tokens/s（交互 238 tokens/s/user）、峰值 175.8K tokens/s，相对 GB300 NVL72 同交互度下每 GPU 吞吐 8.08×；优化包括 DEP8/16 + DWDP 与 prefill/decode 分离布局。","vLLM Blog","K8s × AI",False),
 ("用 PSI 看 CPU 争抢：利用率 100% 不等于节点有病","https://kubezilla.io/kubernetes-psi-metrics-cpu-contention/",
  "Kubezilla 拆解 K8s 官方 12 月 1 日博客的 PSI 实验：用 kind 造出\"忙但健康\"与\"忙且排队\"两种节点，读 /proc/pressure/cpu 的 some/full 与 avg10/avg60/avg300 才能区分。","Kubezilla","K8s 核心技术",False),
 ("E2B：让 coding agent 的沙箱超时暂停而不是销毁，靠 session id 续上对话","https://e2b.dev/resources/which-sandbox-can-pause-and-resume-a-coding-agent",
  "E2B 指南（2026-12-07）给出可跑通的姿势：Sandbox.create 时设 lifecycle.onTimeout='pause'，空闲一小时自动暂停不计计算费，Sandbox.connect(sandboxId) 恢复文件系统与进程，再用 claude --resume <session_id> / codex exec resume <thread_id> 接回对话；Anthropic key 作为 E2B secret 只以占位符进沙箱。","E2B","沙箱与运行时",False),
 ("Codex 0.177.4","https://github.com/openai/codex/releases/tag/rust-v0.177.4","patch 版本，changelog 仅有 compare 链接。","GitHub Releases","Agent 工具链",True),
 ("opencode-native 0.1.0-preview.6","https://github.com/anomalyco/opencode/releases/tag/cli-rs-v0.1.0-preview.6","opencode 的 Rust 原生 CLI 预览版继续迭代。","GitHub Releases","Agent 工具链",True),
 ("gVisor 20261207.4","https://github.com/gvisor/gvisor/releases/tag/release-20261207.4","单条 cherry-pick：只在 listen 时 watch bound Unix socket（#17170）。","GitHub Releases","沙箱与运行时",True),
]

proc=json.load(open('processed.json',encoding='utf-8'))
have={p['url'] for p in proc}
added=0
for title,url,summary,source,cat,oss in GAP:
    code=st(url)
    print(code, url)
    if code not in (200,403):
        print('  skip (status)'); continue
    if url in have:
        print('  already'); continue
    proc.append({'title':title,'url':url,'summary':summary,'published':'2026-12-12T00:00:00+00:00',
                 'source':source,'source_cat':'补搜','extra':{},'board':'AI 板块' if cat not in ('K8s × AI','K8s 核心技术') else '基础设施板块',
                 'category':cat,'oss':oss,'hot_score':12,'is_hot':False})
    have.add(url); added+=1
json.dump(proc,open('processed.json','w',encoding='utf-8'),ensure_ascii=False,indent=1)
print('appended',added,'total',len(proc))
