#!/usr/bin/env python3
"""Issue 079 step2: full-archive dedup (URL-normalized + event-level)."""
import json, re, glob, html, urllib.parse, sys

REPO = "/Users/endverse/code/endverse/daily-brief"

def norm(u):
    if not u:
        return ""
    u = html.unescape(u)
    u = u.strip()
    p = urllib.parse.urlsplit(u)
    q = [(k, v) for k, v in urllib.parse.parse_qsl(p.query, keep_blank_values=True)
         if not k.lower().startswith("utm_") and k not in ("ref", "source", "spm")]
    u = urllib.parse.urlunsplit((p.scheme, p.netloc, p.path.rstrip("/"),
                                 urllib.parse.urlencode(q), ""))
    u = html.unescape(u)
    return u

# 1) archive hrefs + titles from all 2026/*.html
archive_urls, archive_titles = set(), []
for f in sorted(glob.glob(f"{REPO}/2026/*.html")):
    raw = open(f, encoding="utf-8", errors="ignore").read()
    for m in re.findall(r'href="(http[^"]+)"', raw):
        archive_urls.add(norm(m))
    for m in re.findall(r'<h3><a [^>]*>(.*?)</a></h3>', raw, re.S):
        t = re.sub(r"<[^>]+>", "", m).strip()
        if t:
            archive_titles.append(t)

print(f"archive files: {len(glob.glob(REPO + '/2026/*.html'))}, urls: {len(archive_urls)}, titles: {len(archive_titles)}")
assert len(archive_titles) > 500, "title extraction failed"

# 2) last issue briefing.json urls
try:
    bj = json.load(open(f"{REPO}/briefing.json", encoding="utf-8"))
    def walk_urls(o):
        if isinstance(o, dict):
            for k, v in o.items():
                if k in ("url", "source") and isinstance(v, str):
                    yield v
                else:
                    yield from walk_urls(v)
        elif isinstance(o, list):
            for i in o:
                yield from walk_urls(i)
    for u in walk_urls(bj):
        archive_urls.add(norm(u))
except FileNotFoundError:
    print("WARN: no briefing.json")

# 3) drop processed.json items by URL
proc = json.load(open(f"{REPO}/processed.json", encoding="utf-8"))
kept, dropped = [], []
seen_self = set()
for it in proc:
    u = norm(it.get("url", ""))
    key = urllib.parse.urlsplit(u)._replace(query="").geturl()
    if not u or u in archive_urls or key in seen_self:
        dropped.append((it.get("title", "?")[:70], "URL"))
    else:
        seen_self.add(key)
        kept.append(it)
print(f"URL dedup: {len(proc)} -> {len(kept)} (dropped {len(dropped)})")

# 4) event-level dedup: product/version keyword grep against archive titles
arch_blob = " || ".join(archive_titles)
def kw_of(title):
    kws = set()
    for m in re.findall(r'\b(?:v?\d+\.\d+(?:\.\d+)*[a-z0-9.-]*)\b', title):
        kws.add(m)
    for m in re.findall(r'\b[A-Z][A-Za-z0-9-]{2,}(?:\s[A-Z][A-Za-z0-9-]{2,})?\b', title):
        kws.add(m)
    return {k for k in kws if len(k) > 2}

kept2, dropped2 = [], []
for it in kept:
    t = it.get("title", "")
    kws = kw_of(t)
    hit = None
    for k in kws:
        # version tokens or distinctive names
        if re.match(r'^v?\d', k) or len(k) >= 5:
            if k in arch_blob:
                # require version match OR >=2 keyword hits in same archive title
                if re.match(r'^\d|^v\d', k):
                    hit = k
                    break
    if hit:
        dropped2.append((t[:70], hit))
    else:
        kept2.append(it)
print(f"event dedup (strict version-keyword): {len(kept)} -> {len(kept2)} (dropped {len(dropped2)})")
for t, k in dropped2:
    print(f"  EV-DROP [{k}] {t}")

json.dump(kept2, open(f"{REPO}/processed_dedup.json", "w", encoding="utf-8"),
          ensure_ascii=False, indent=1)
# category census
from collections import Counter
print(Counter(i.get("category", "?") for i in kept2))
