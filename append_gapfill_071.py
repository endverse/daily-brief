import json
items = json.load(open('processed_dedup.json'))
base = {
 "published": "2026-11-30T00:00:00+00:00",
 "source_cat": "Gap-fill", "extra": {}, "board": "AI 板块", "oss": True, "hot_score": 0, "is_hot": False,
}
new = [
 dict(base, title="Claude Code v2.1.333：mod API 成型，/code-review 读 REVIEW.md，workflow 可单停一个 agent",
      url="https://github.com/anthropics/claude-code/releases/tag/v2.1.333",
      summary="Release notes: REVIEW.md support in /code-review, stop one agent of a workflow, gateway spend_limit_reached error code, and a large batch of mod API additions (ui.render, session.load, tool traits, fs compare-and-set).",
      source="GitHub Releases", category="Agent 工具链"),
 dict(base, title="Orca v1.4.283：桌面端按需加载降内存，PR 页重排，bots 跨重启保留工具",
      url="https://github.com/stablyai/orca/releases/tag/v1.4.283",
      summary="Reduce background work on desktop, compact PR header + files toolbar + status strip, bot chats retain tools across restart/update, Edit computer to update paired servers; Antigravity usage checking removed per the Antigravity team.",
      source="GitHub Releases", category="Agent 工具链"),
 dict(base, title="OpenCode v2.4.3：Desktop 加 Automations 面板，Code Mode 支持 agent()/llm()",
      url="https://github.com/anomalyco/opencode/releases/tag/v2.4.3",
      summary="Automations in Desktop view scheduled and event-driven automations across servers; 11 new themes with WCAG 2.2 contrast; agent()/llm() with optional JSON Schema output in Code Mode behind codemode_agents flag; native Windows machine worker behind machines flag.",
      source="GitHub Releases", category="Agent 工具链"),
 dict(base, title="E2B 2.67：暂停沙箱保留期 + 可选只暴露回环端口的开关",
      url="https://github.com/e2b-dev/E2B/releases/tag/e2b%402.67.0",
      summary="Adds lifecycle.pausedRetentionMs (paused sandbox retention, set on create and changeable on paused sandboxes via setPausedRetention) and exposeLocalhostPorts=false to keep loopback-only services unreachable through sandbox URLs; requires envd 0.12.0+ templates.",
      source="GitHub Releases", category="沙箱与运行时"),
 dict(base, title="microsandbox v0.8.4：load 支持 --materialize，修多架构 digest 与快照清理",
      url="https://github.com/superradcompany/microsandbox/releases/tag/v0.8.4",
      summary="Feature: msb load --materialize. Fixes: accept multi-platform index digest pins, release checkpoint-store objects after snapshot removal, non-root access to fuse/tun, scope HTTP authority checks to hostname-admitted flows.",
      source="GitHub Releases", category="沙箱与运行时"),
]
have = {x['url'] for x in items}
items.extend([n for n in new if n['url'] not in have])
json.dump(items, open('processed.json', 'w'), ensure_ascii=False, indent=1)
print('total', len(items))
from collections import Counter
print(Counter(x['category'] for x in items).most_common())
