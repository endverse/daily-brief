#!/usr/bin/env python3
"""Gap-fill: poll releases.atom for agent-tooling / sandbox / K8s repos, filter last N days."""
import re, sys, json, subprocess, datetime, urllib.request, html

DAYS = 16
cutoff = datetime.datetime.now(datetime.timezone.utc) - datetime.timedelta(days=DAYS)

REPOS = {
 "agent-tool": ["openai/codex", "anthropics/claude-code", "google-gemini/gemini-cli",
                "anomalyco/opencode", "stablyai/orca", "cursor/cursor",
                "cline/cline", "block/goose", "All-Hands-AI/OpenHands",
                "google-antigravity/antigravity", "google-labs-code/stitch-skills"],
 "sandbox": ["e2b-dev/E2B", "daytonaio/daytona", "superradcompany/microsandbox",
             "google/gvisor", "kata-containers/kata-containers",
             "firecracker-microvm/firecracker", "apple/container",
             "lima-vm/lima", "microvm-nix/microvm.nix", "nanovms/nanos"],
 "k8s-ai": ["kubernetes-sigs/kueue", "llm-d/llm-d", "kserve/kserve",
            "ai-dynamo/dynamo", "NVIDIA/k8s-dra-driver-gpu", "sgl-project/sglang",
            "volcano-sh/volcano", "NVIDIA/gpu-operator", "kubernetes-sigs/lws",
            "ray-project/kuberay", "kubeflow/trainer"],
 "k8s-core": ["cilium/cilium", "projectcalico/calico", "containerd/containerd",
              "envoyproxy/envoy", "istio/istio", "kubernetes/kubernetes",
              "moby/buildkit", "rook/rook", "kubernetes-sigs/gateway-api"],
}

def fetch(url):
    req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0 Hermes"})
    with urllib.request.urlopen(req, timeout=25) as r:
        return r.read().decode("utf-8", "ignore")

out = []
for grp, repos in REPOS.items():
    for repo in repos:
        try:
            raw = fetch(f"https://github.com/{repo}/releases.atom")
        except Exception as e:
            print(f"!! {repo}: {e}")
            continue
        entries = re.findall(r"<entry>(.*?)</entry>", raw, re.S)
        drawn = 0
        for e in entries[:6]:
            t = re.search(r"<title>(.*?)</title>", e, re.S)
            u = re.search(r'<link[^>]*href="([^"]+)"', e)
            d = re.search(r"<updated>(.*?)</updated>", e)
            if not (t and u and d):
                continue
            try:
                dt = datetime.datetime.fromisoformat(d.group(1).replace("Z", "+00:00"))
            except Exception:
                continue
            if dt < cutoff:
                continue
            drawn += 1
            out.append({"grp": grp, "repo": repo, "tag": html.unescape(t.group(1)).strip(),
                        "url": u.group(1), "date": dt.strftime("%Y-%m-%d")})
        print(f"{repo}: {drawn} in window")

out.sort(key=lambda x: x["date"], reverse=True)
json.dump(out, open("gapfill_atom.json", "w"), ensure_ascii=False, indent=1)
print(f"\n=== {len(out)} candidates ===")
for o in out:
    print(f"{o['date']} [{o['grp']}] {o['repo']} :: {o['tag'][:70]}")
