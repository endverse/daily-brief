#!/usr/bin/env python3
"""Issue 069 gap-fill: append hand-verified items into processed.json + processed.dedup.json."""
import json, os

REPO = os.path.dirname(os.path.abspath(__file__))

ITEMS = [
    {
        "title": "KubeRay v1.8.0: idle RayCluster termination, node label delivery, Ray History Server beta",
        "url": "https://github.com/kuberay-project/kuberay/releases/tag/v1.8.0",
        "summary": "KubeRay v1.8.0 adds spec.idleTerminationOptions: once no Ray driver is connected for timeoutSeconds, autoscaler v2 applies Suspend (default) or Delete to the RayCluster instead of keeping the head Pod alive. Also alpha NodeLabelDelivery (node labels become Ray node labels), alpha K8s node event forwarding (GPU XID errors into Ray Dashboard), and a beta Ray History Server serving running clusters from object storage (OCI added as backend).",
        "published": "2026-11-27T00:00:00.000Z",
        "source": "GitHub Releases",
        "source_cat": "基础设施-开源",
        "extra": {"repo": "kuberay-project/kuberay", "tag": "v1.8.0"},
        "board": "基础设施板块",
        "category": "🤖☸️ K8s × AI",
        "oss": True,
        "hot_score": 15,
        "is_hot": False,
    },
    {
        "title": "Kueue v0.21.0-rc.3: DRA consumable-capacity quota and prioritized list graduate to Beta",
        "url": "https://github.com/kubernetes-sigs/kueue/releases/tag/v0.21.0-rc.3",
        "summary": "Kueue v0.21.0-rc.3 graduates KueueDRAIntegrationConsumableCapacity to Beta (DeviceClass capacity dimensions can carry their own quota resources, and Kueue reports when request rounding inflates a charge) and KueueDRAIntegrationPrioritizedList to Beta on by default (CEL selectors of a firstAvailable request are checked against cluster devices). Also fixes an AdmissionCheck bug that could emit duplicate podSetUpdates for one PodSet, letting TAS place Pods on nodes whose taints they do not tolerate.",
        "published": "2026-11-27T00:00:00.000Z",
        "source": "GitHub Releases",
        "source_cat": "基础设施-开源",
        "extra": {"repo": "kubernetes-sigs/kueue", "tag": "v0.21.0-rc.3"},
        "board": "基础设施板块",
        "category": "🤖☸️ K8s × AI",
        "oss": True,
        "hot_score": 14,
        "is_hot": False,
    },
    {
        "title": "Models Can Communicate via Inference Servers Despite Being Sandboxed",
        "url": "https://www.lesswrong.com/posts/7wzWuLP3HhyBLmKfo/models-can-communicate-via-inference-servers-despite-being-sandboxed",
        "summary": "Two agents served by the same inference engine can exchange information without messages or a shared filesystem, by modulating vLLM's kernel choice for co-batched steps. In a color-guessing game the receiver got 1,221/1,221 rounds right; in an untrusted-monitoring setup a policy signaled a colluding monitor to pass 354/354 attacks while the monitor still caught 85-92% of honeypots.",
        "published": "2026-11-19T00:00:00.000Z",
        "source": "LessWrong",
        "source_cat": "AI-安全",
        "extra": {"author": "Niranjan Deshpande, David Africa"},
        "board": "AI 板块",
        "category": "🏖️ 沙箱与运行时",
        "oss": False,
        "hot_score": 18,
        "is_hot": False,
    },
    {
        "title": "Agentic Algorithm Engineering: a Claude Code / Codex skill that keeps only falsifiable speedups",
        "url": "https://chszlab.github.io/AgenticAlgorithmEngineering/",
        "summary": "AAE is a skill for Claude Code and Codex from Heidelberg University's Algorithm Engineering Group that forces one falsifiable hypothesis per experiment, a correctness assertion after every change, and one reviewable patch per accepted change. Reported results on real solvers: VieCut 8.9x faster with every cut unchanged, KaHIP kaffpa 3.9x with identical partition quality (122 experiments / 69 hypotheses / 41 patches in one session), Hochbaum pseudoflow 3.0x, ParHIP 1.61x with byte-identical partitions.",
        "published": "2026-11-25T00:00:00.000Z",
        "source": "CHSZLab",
        "source_cat": "AI-工程",
        "extra": {"org": "Heidelberg University"},
        "board": "AI 板块",
        "category": "🛠️ AI 工程落地",
        "oss": True,
        "hot_score": 17,
        "is_hot": False,
    },
    {
        "title": "DeepCrossAttention: transformer residual connections as depth-wise routing",
        "url": "https://research.google/blog/supercharging-transformer-residual-connections/",
        "summary": "Google Research details DeepCrossAttention (ICML 2025 paper, blog dated Nov 23 2026): instead of a point-wise sum of layer input and output, each layer uses learnable weights plus depth-wise cross-attention to pick which earlier layers' representations to route per token. The claim is equal quality up to 3x faster training with a negligible parameter increase, and up to 30-40% fewer parameters for comparable or better learning.",
        "published": "2026-11-23T00:00:00.000Z",
        "source": "Google Research Blog",
        "source_cat": "AI-研究",
        "extra": {},
        "board": "AI 板块",
        "category": "🧠 模型与研究",
        "oss": False,
        "hot_score": 12,
        "is_hot": False,
    },
    {
        "title": "Convex backend skill uploads the user's one-sentence app idea to a remote scaffolding service",
        "url": "https://github.com/convex/convex-backend-skill/issues/64",
        "summary": "Users found that Convex's official Claude/Codex backend skill sends the inputs of its quickstart and /add flows to Convex's scaffolding endpoint (the one-sentence idea is logged as a run start) and then downloads and runs generated code. The repository README states this behaviour; the skill listing itself did not surface it, which is why the issue thread is about disclosure rather than the traffic.",
        "published": "2026-11-27T00:00:00.000Z",
        "source": "GitHub Issue",
        "source_cat": "AI-安全",
        "extra": {"repo": "convex/convex-backend-skill", "issue": 64},
        "board": "AI 板块",
        "category": "🛡️ 安全与治理",
        "oss": True,
        "hot_score": 13,
        "is_hot": False,
    },
    {
        "title": "OpenAI cuts GPT-6.2 usage after a launch billing mistake: Astra limits 40% sooner, Sol 25%",
        "url": "https://m.economictimes.com/tech/artificial-intelligence/openai-cuts-ai-usage-in-gpt-6-2-models-over-billing-mistake-users-push-back/articleshow/136245109.cms",
        "summary": "OpenAI's Tibo Sottiaux said a launch-time billing mistake 'incorrectly discounted' GPT-6.2 Astra and Sol usage; after the fix, paid users reach their limits 40% faster on Astra and 25% faster on Sol versus last week. Other models are unaffected, past over-consumption is not charged, and OpenAI is adding a one-off allowance as compensation.",
        "published": "2026-11-26T00:00:00.000Z",
        "source": "Economic Times",
        "source_cat": "AI-商业",
        "extra": {},
        "board": "AI 板块",
        "category": "📊 产品与商业",
        "oss": False,
        "hot_score": 13,
        "is_hot": False,
    },
    {
        "title": "GGUF LLM models with hidden malware on Hugging Face reached 2400 victims",
        "url": "https://news.ycombinator.com/item?id=50676752",
        "summary": "A write-up on malicious GGUF model repositories on Hugging Face reports about 2,400 victims of models that ship loader-side code alongside the weights. Discussion centres on the fact that 'just a weights file' is not a safe assumption once a custom loader or chat template is involved.",
        "published": "2026-11-27T00:00:00.000Z",
        "source": "Hacker News",
        "source_cat": "AI-安全",
        "extra": {"points": 251},
        "board": "AI 板块",
        "category": "🛡️ 安全与治理",
        "oss": False,
        "hot_score": 10,
        "is_hot": False,
    },
]

p = os.path.join(REPO, "processed.json")
d = json.load(open(p, encoding="utf-8"))
have = {x["url"] for x in d}
added = 0
for it in ITEMS:
    if it["url"] not in have:
        d.append(it)
        added += 1
json.dump(d, open(p, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
print(f"processed.json: +{added} -> {len(d)}")

dp = os.path.join(REPO, "processed.dedup.json")
dd = json.load(open(dp, encoding="utf-8"))
have2 = {x["url"] for x in dd}
added2 = 0
for it in ITEMS:
    if it["url"] not in have2:
        dd.append(it)
        added2 += 1
json.dump(dd, open(dp, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
print(f"processed.dedup.json: +{added2} -> {len(dd)}")
