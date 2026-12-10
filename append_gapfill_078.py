import json, os, urllib.request, ssl, re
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

# 1) normalize openai.com URLs to trailing-slash canonical form (still machine-copied from processed.json)
proc=json.load(open('processed.json',encoding='utf-8'))
changed=0
for it in proc:
    u=it['url']
    if u.startswith('https://openai.com/') and not u.endswith('/') and '?' not in u:
        it['url']=u+'/'; changed+=1
print('openai trailing-slash normalized:',changed)

GAP = [
 ("anthropics/claude-code","v2.1.341","https://github.com/anthropics/claude-code/releases/tag/v2.1.341","Agent 工具链"),
 ("stablyai/orca","v1.4.302","https://github.com/stablyai/orca/releases/tag/v1.4.302","Agent 工具链"),
 ("anomalyco/opencode","v2.5.0","https://github.com/anomalyco/opencode/releases/tag/v2.5.0","Agent 工具链"),
 ("openai/codex","0.175.0","https://github.com/openai/codex/releases/tag/rust-v0.175.0","Agent 工具链"),
 ("google-gemini/gemini-cli","v0.73.0","https://github.com/google-gemini/gemini-cli/releases/tag/v0.73.0","Agent 工具链"),
 ("gvisor/gvisor","20261207.2","https://github.com/gvisor/gvisor/releases/tag/release-20261207.2","沙箱与运行时"),
 ("kserve/kserve","v0.22.0-rc1","https://github.com/kserve/kserve/releases/tag/v0.22.0-rc1","K8s × AI"),
 ("ai-dynamo/dynamo","v1.7.1","https://github.com/ai-dynamo/dynamo/releases/tag/v1.7.1","K8s × AI"),
 ("kubernetes/kubernetes","v1.37.4","https://github.com/kubernetes/kubernetes/releases/tag/v1.37.4","K8s 核心技术"),
 ("rook/rook","v1.21.4","https://github.com/rook/rook/releases/tag/v1.21.4","K8s 核心技术"),
]

arch=set()
for f in __import__('glob').glob('2026/*.html'):
    for h in re.findall(r'href="([^"]+)"', open(f,encoding='utf-8').read()):
        if h.startswith('http'): arch.add(h.split('?')[0].rstrip('/'))

existing={it['url'] for it in proc}
added=0
for repo,tag,url,cat in GAP:
    if url in existing:
        print('SKIP already in processed:',url); continue
    if url.split('?')[0].rstrip('/') in arch:
        print('SKIP in archive:',url); continue
    s=st(url)
    print(s, url)
    if s!=200:
        print('  !! not 200, skipped'); continue
    proc.append({"title":f"{repo} {tag}","url":url,"summary":"","published":"2026-12-09T00:00:00+00:00",
                 "source":"GitHub Releases","source_cat":"官方发布","extra":{},"board":"",
                 "category":cat,"oss":True,"hot_score":12,"is_hot":False})
    existing.add(url); added+=1

print('added',added,'total',len(proc))
json.dump(proc,open('processed.json','w',encoding='utf-8'),ensure_ascii=False,indent=1)

# re-run full-archive URL check on everything
bad=[it['url'] for it in proc if it['url'].split('?')[0].rstrip('/') in arch]
print('processed urls still matching archive:',len(bad))
for b in bad[:10]: print('  DUP',b)
