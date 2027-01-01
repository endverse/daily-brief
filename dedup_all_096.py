import json, re, glob, os
from urllib.parse import urlsplit, parse_qsl, urlencode

os.chdir(os.path.dirname(os.path.abspath(__file__)))

def norm(u):
    u = u.replace('&amp;', '&').strip()
    s = urlsplit(u)
    q = [(k, v) for k, v in parse_qsl(s.query, keep_blank_values=True) if not k.lower().startswith('utm_')]
    path = s.path.rstrip('/')
    return f"{s.scheme.lower()}://{s.netloc.lower()}{path}" + (("?" + urlencode(q)) if q else "")

archives = sorted(glob.glob('20*/*.html'))
arch_urls = {}
arch_titles = []
for f in archives:
    raw = open(f, encoding='utf-8').read()
    for h in re.findall(r'href="([^"]+)"', raw):
        if h.startswith('http'):
            arch_urls.setdefault(norm(h), f)
    for t in re.findall(r'<h3><a [^>]*>(.*?)</a></h3>', raw, re.S):
        t = re.sub(r'<[^>]+>', '', t)
        t = re.sub(r'\s+', ' ', t).strip()
        if t:
            arch_titles.append((t.lower(), f))
print('archive files:', len(archives), 'urls:', len(arch_urls), 'titles:', len(arch_titles))

# also include the previous briefing.json (may hold links that never made it into h3/flash scraping)
if os.path.exists('briefing.json'):
    try:
        prev = json.load(open('briefing.json', encoding='utf-8'))
        n0 = len(arch_urls)
        for sec in prev.get('sections', []):
            for cat in sec.get('categories', []):
                for it in cat.get('items', []):
                    if it.get('url'):
                        arch_urls.setdefault(norm(it['url']), 'prev-briefing')
        for it in prev.get('highlights', []) + prev.get('flash', []):
            if it.get('url'):
                arch_urls.setdefault(norm(it['url']), 'prev-briefing')
        print('prev briefing added urls:', len(arch_urls) - n0)
    except Exception as e:
        print('prev briefing skip:', e)

def tokens(s):
    return set(re.findall(r'[a-z0-9][a-z0-9\.\-]+', s.lower()))

def grams(s):
    s = re.sub(r'[^a-z0-9\u4e00-\u9fff]', '', s.lower())
    return set(s[i:i+3] for i in range(max(0, len(s)-2)))

STOP = {'the','and','for','with','from','that','this','you','are','how','why','what','new','v','a','to','of','in','on','is','it'}

items = json.load(open('processed.json', encoding='utf-8'))
kept, dropped = [], []
for it in items:
    u = norm(it.get('url', ''))
    if u in arch_urls:
        dropped.append((it['title'][:70], 'url:' + arch_urls[u]))
        continue
    kept.append(it)

# story-level dedup against archive titles
kept2, dropped2 = [], []
for it in kept:
    t = it['title']
    toks = {x for x in tokens(t) if x not in STOP and len(x) > 2}
    gr = grams(t)
    hit = None
    for at, f in arch_titles:
        atoks = {x for x in tokens(at) if x not in STOP and len(x) > 2}
        agr = grams(at)
        if toks and atoks:
            common = toks & atoks
            score = len(common) / min(len(toks), len(atoks))
            if len(common) >= 3 and score >= 0.6:
                hit = (at, f, 'tok', round(score, 2)); break
        if gr and agr:
            s2 = len(gr & agr) / min(len(gr), len(agr))
            if s2 >= 0.75 and min(len(gr), len(agr)) >= 6:
                hit = (at, f, 'ngram', round(s2, 2)); break
    if hit:
        dropped2.append((t[:70], hit))
    else:
        kept2.append(it)

print('after url dedup:', len(kept), 'dropped:', len(dropped))
print('after story dedup:', len(kept2), 'dropped:', len(dropped2))
for d in dropped2:
    print('  -', d[0], '||', d[1][1], d[1][2], d[1][3])

from collections import Counter
print('cats:', Counter(i['category'] for i in kept2))
json.dump(kept2, open('processed.dedup.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
json.dump(dropped, open('dropped.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
