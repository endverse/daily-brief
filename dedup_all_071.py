#!/usr/bin/env python3
"""Full-archive dedup for issue 071: URL normalization + story-level title matching."""
import json, glob, re, html, unicodedata
from urllib.parse import urlsplit, parse_qsl, urlencode

def norm(u):
    u = html.unescape(u.strip())
    s = urlsplit(u)
    q = [(k, v) for k, v in parse_qsl(s.query, keep_blank_values=True) if not k.lower().startswith('utm_')]
    path = s.path.rstrip('/')
    return (s.scheme.lower(), s.netloc.lower().replace('www.', ''), path, urlencode(q))

arch_links = {}   # norm -> raw
arch_titles = []  # (title, url)
files = sorted(glob.glob('20*/*.html'))
for f in files:
    raw = open(f, encoding='utf-8', errors='ignore').read()
    for m in re.finditer(r'<a[^>]+href="([^"]+)"', raw):
        u = m.group(1)
        if u.startswith('http'):
            arch_links.setdefault(norm(u), u)
    for m in re.finditer(r'<h3[^>]*><a[^>]*href="([^"]+)"[^>]*>(.*?)</a></h3>', raw, re.S):
        t = re.sub(r'<[^>]+>', '', m.group(2))
        arch_titles.append((html.unescape(t).strip(), m.group(1)))
    for m in re.finditer(r'class="hl-title"[^>]*>(.*?)<', raw, re.S):
        pass

# also briefing.json urls
if glob.glob('briefing.json'):
    try:
        b = json.load(open('briefing.json'))
        for it in b.get('highlights', []):
            arch_links.setdefault(norm(it['url']), it['url'])
        for s in b.get('sections', []):
            for c in s.get('categories', []):
                for it in c.get('items', []):
                    arch_links.setdefault(norm(it['url']), it['url'])
        for it in b.get('flash', []):
            arch_links.setdefault(norm(it['url']), it['url'])
    except Exception as e:
        print('briefing read err', e)

print('archive files:', len(files), 'unique links:', len(arch_links), 'titles:', len(arch_titles))

STOP = set('the a an of for to in on and with via is are how why what new your our its this that from at as by or be it not you we they can will has have more than into using use'.split())

def toks(t):
    t = unicodedata.normalize('NFKC', t).lower()
    return set(w for w in re.findall(r'[a-z0-9][a-z0-9\.\+#\-]*', t) if w not in STOP and len(w) > 1)

def grams(t, n=3):
    t = re.sub(r'[^\u4e00-\u9fff]', '', unicodedata.normalize('NFKC', t))
    return set(t[i:i+n] for i in range(len(t)-n+1))

arch_tok = [(toks(t), grams(t), t, u) for t, u in arch_titles]

def match_title(title):
    ta, ga = toks(title), grams(title)
    best = None
    if len(ta) < 4:
        ta = set()
    for tb, gb, t2, u in arch_tok:
        if ta and tb:
            inter = len(ta & tb)
            j = inter / len(ta | tb)
            if inter >= 3 and j >= 0.6:
                best = (round(j, 2), t2, u)
                break
        if ga and gb:
            inter = len(ga & gb)
            j = inter / len(ga | gb)
            if inter >= 8 and j >= 0.55:
                best = (round(j, 2), t2, u)
                break
    return best

items = json.load(open('processed.json'))
kept, drop_url, drop_story = [], [], []
for it in items:
    if norm(it['url']) in arch_links:
        drop_url.append((it['title'][:70], it['url']))
        continue
    m = match_title(it['title'])
    if m:
        drop_story.append((it['title'][:70], m))
        continue
    kept.append(it)

print('\n== URL dup dropped:', len(drop_url))
for t, u in drop_url:
    print('  U', t, '|', u)
print('\n== STORY dup dropped:', len(drop_story))
for t, m in drop_story:
    print('  S', t, '<->', m[1][:60], m[0])

json.dump(kept, open('processed_dedup.json', 'w'), ensure_ascii=False, indent=1)
print('\nkept', len(kept), 'of', len(items))
from collections import Counter
print(Counter(x['category'] for x in kept).most_common())
