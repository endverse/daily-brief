import json, os, re, glob, urllib.request
from urllib.parse import urlsplit, parse_qsl, urlencode
os.chdir(os.path.dirname(os.path.abspath(__file__)))

def norm(u):
    u = u.replace('&amp;', '&').strip()
    s = urlsplit(u)
    q = [(k, v) for k, v in parse_qsl(s.query, keep_blank_values=True) if not k.lower().startswith('utm_')]
    return f"{s.scheme.lower()}://{s.netloc.lower()}{s.path.rstrip('/')}" + (("?" + urlencode(q)) if q else "")

arch = {norm(h) for f in glob.glob('20*/*.html') for h in re.findall(r'href="([^"]+)"', open(f, encoding='utf-8').read()) if h.startswith('http')}
proc = json.load(open('processed.json', encoding='utf-8'))
have = {i['url'] for i in proc}

EXTRA = [
 dict(title="cert-manager v1.22.0-beta.0", url="https://github.com/cert-manager/cert-manager/releases/tag/v1.22.0-beta.0",
      summary="cert-manager v1.22 beta：ECDSA 证书默认从 P-256 改为 P-384，ECDSA/Ed25519 不再请求 key encipherment（RFC 8813/8410），外部 issuer 未更新前会拒签。",
      published="2026-12-10", source="cert-manager", source_cat="云原生-官方", extra={'gapfill': True},
      board="基础设施", category="K8s 核心技术", oss=True, hot_score=11, is_hot=False),
 dict(title="Prometheus 3.17.0", url="https://github.com/prometheus/prometheus/releases/tag/v3.17.0",
      summary="Prometheus 3.17.0：随 Go 1.26.10 修 CVE-2026-111943，/graph 兼容重定向的开放重定向漏洞修复；PromQL 新增 bitand/bitor/bitxor，Remote-Write 2.0 增加 mode 协商。",
      published="2026-12-11", source="Prometheus", source_cat="云原生-官方", extra={'gapfill': True},
      board="基础设施", category="云原生周边", oss=True, hot_score=10, is_hot=False),
]
added = []
for g in EXTRA:
    if g['url'] in have or norm(g['url']) in arch:
        print('skip', g['url']); continue
    try:
        st = urllib.request.urlopen(urllib.request.Request(g['url'], headers={'User-Agent': 'Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36'}), timeout=20).status
    except Exception as e:
        st = getattr(e, 'code', str(e))
    if st not in (200, 403, 429):
        print('http fail', st, g['url']); continue
    proc.append(g); added.append(g['url'])
json.dump(proc, open('processed.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
print('added', len(added), 'total', len(proc))
