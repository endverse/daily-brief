#!/usr/bin/env python3
"""Append gap-fill entries (verified 200) into processed.json + processed.dedup.json,
then re-check every appended URL against the full archive (pitfall: gap-fill skips URL dedup)."""
import json, re, glob, html
from urllib.parse import urlsplit, parse_qsl, urlencode

BASE = "/Users/endverse/code/endverse/daily-brief/"

GAP = [
 dict(title="vLLM v0.35.0", url="https://github.com/vllm-project/vllm/releases/tag/v0.35.0",
      source="GitHub Release", category="K8s × AI", score=15,
      summary="1709 commits from 571 contributors; Python 3.14 + CUDA 13.2 + ROCm 10.1 default images; Kimi K3.1 Pro / Thinking Machines Inkling 2 / DeepSeek-V4.1 onboarding; breaking: Mamba1 kernels and lm-format-enforcer removed."),
 dict(title="gVisor 20261207.0", url="https://github.com/gvisor/gvisor/releases/tag/release-20261207.0",
      source="GitHub Release", category="沙箱与运行时", score=15,
      summary="systemd containers run without --privileged; KVM vCPUs reserved for page table updates; overlay copy-up opens upper file O_RDWR for mmap; BenchmarkSandboxBoot via runsc CLI reports 6 boot phases; nvproxy registers NVIDIA 580.196.11."),
 dict(title="gVisor 20261207.1", url="https://github.com/gvisor/gvisor/releases/tag/release-20261207.1",
      source="GitHub Release", category="沙箱与运行时", score=8,
      summary="Cherry-pick seccomp fixes from master onto the 20261207 line."),
 dict(title="microsandbox v0.9.0-rc.2", url="https://github.com/superradcompany/microsandbox/releases/tag/v0.9.0-rc.2",
      source="GitHub Release", category="沙箱与运行时", score=10,
      summary="Fixes linux-jail-v1 supervisor bugs, diagnostics and docs."),
 dict(title="Claude Code v2.1.340", url="https://github.com/anthropics/claude-code/releases/tag/v2.1.340",
      source="GitHub Release", category="Agent 工具链", score=16,
      summary="managed settings gain lockedEffortLevel; Vertex AI orgs can sign in with Google via /login; Gateway adds managed.require_loaded_settings plus sign-in/IP/UA in audit events; ~30 fixes incl. Code Mode 20s file-op timeout raised to 5 min."),
 dict(title="OpenCode v2.4.6", url="https://github.com/anomalyco/opencode/releases/tag/v2.4.6",
      source="GitHub Release", category="Agent 工具链", score=16,
      summary="read tool handles 15 audio/video formats on Gemini native routes with rolling media budgets; sessions auto-trim inline media on provider rejections; new classify Code Mode tool; psychoscript 0.15.0; enterprise policy can deny experimental.server.pair."),
 dict(title="opencode-native 0.1.0-preview.3", url="https://github.com/anomalyco/opencode/releases/tag/cli-rs-v0.1.0-preview.3",
      source="GitHub Release", category="Agent 工具链", score=15,
      summary="Rust rewrite of the OpenCode TUI sharing the same server; sliding-window session history, eviction of background tabs, resting memory under 100 MB."),
 dict(title="Orca v1.4.299", url="https://github.com/stablyai/orca/releases/tag/v1.4.299",
      source="GitHub Release", category="Agent 工具链", score=14,
      summary="Saved Claude/Codex accounts show usage gauges in Settings with refresh and inline rename; WSL projects move onto the WSL host; Antigravity accepts mid-reply messages; floating workspace gets full tab rows and splits."),
 dict(title="Anthropic Usage Policy (effective Dec 8, 2026)", url="https://www.anthropic.com/legal/aup",
      source="Anthropic", category="平台政策与风控", score=17,
      summary="New section 'Do Not Develop Cryptographic Attacks' added in the Dec 8, 2026 revision (previous version effective Nov 12, 2026)."),
 dict(title="Anthropic updates usage policy to ban breaking of cryptography", url="https://www.computerworld.com/article/4258157/anthropic-updates-usage-policy-to-ban-breaking-of-cryptography.html",
      source="Computerworld", category="平台政策与风控", score=17,
      summary="Safeguards active on Claude Opus 5.5, Fable 5.2, Mythos 5.2; blocked requests flagged 'cryptanalysis'; expected to affect <0.006% of sessions on Opus; applies to Cyber Verification Program members too."),
]

def norm(u):
    u = html.unescape(u).strip()
    s = urlsplit(u)
    q = [(k, v) for k, v in parse_qsl(s.query, keep_blank_values=True) if not k.lower().startswith("utm_")]
    return f"{s.scheme.lower()}://{s.netloc.lower()}{(s.path.rstrip('/') or '/')}" + (("?" + urlencode(q)) if q else "")

arch = set()
for f in sorted(glob.glob(BASE + "2026/*.html")):
    raw = open(f, encoding="utf-8", errors="ignore").read()
    for h in re.findall(r'href="(https?://[^"]+)"', raw):
        arch.add(norm(h))

ready = []
for g in GAP:
    if norm(g["url"]) in arch:
        print("SKIP already archived:", g["title"])
        continue
    ready.append(g)

for path in (BASE + "processed.json", BASE + "processed.dedup.json"):
    items = json.load(open(path, encoding="utf-8"))
    have = {i["url"] for i in items}
    added = 0
    for g in ready:
        if g["url"] not in have:
            items.append(dict(g))
            added += 1
    json.dump(items, open(path, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    print(f"{path}: +{added} -> {len(items)}")
