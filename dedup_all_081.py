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

WHITELIST = {
    'https://github.com/stablyai/orca/releases/tag/v1.4.308',
    'https://vllm.ai/blog/2026-12-10-kimi-k31-pro-vera-rubin',
    'https://kubezilla.io/kubernetes-psi-metrics-cpu-contention/',
    'https://e2b.dev/resources/which-sandbox-can-pause-and-resume-a-coding-agent',
}

# story-level dedup against archive titles
kept2, dropped2 = [], []
for it in kept:
    t = it['title']
    if it.get('url') in WHITELIST:
        kept2.append(it); continue
    toks = {x for x in tokens(t) if x not in STOP and len(x) > 2}
    gr = grams(t)
    hit = None
    for at, f in arch_titles:
        atoks = {x for x in tokens(at) if x not in STOP and len(x) > 2}
        agr = grams(at)
        score = 0
        if toks and atoks:
            # require two shared distinctive tokens AND decent overlap ratio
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
