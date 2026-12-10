import json, re, glob, os, urllib.request, subprocess
os.chdir(os.path.dirname(os.path.abspath(__file__)))

REPOS = [
 # agent toolchain
 'anthropics/claude-code','anomalyco/opencode','stablyai/orca','openai/codex',
 'google-gemini/gemini-cli','charmbracelet/crush',
 # sandbox / runtime
 'e2b-dev/e2b','daytonaio/daytona','superradcompany/microsandbox','gvisor/gvisor','kata-containers/kata-containers',
 # k8s x ai
 'ai-dynamo/dynamo','kubernetes-sigs/kueue','kserve/kserve','vllm-project/vllm','NVIDIA/k8s-dra-driver-gpu','sgl-project/sglang',
 # k8s core
 'kubernetes/kubernetes','cilium/cilium','containerd/containerd','kubernetes-sigs/gateway-api','istio/istio','rook/rook','envoyproxy/envoy',
]

def norm(u):
    from urllib.parse import urlsplit, parse_qsl, urlencode
    u = u.replace('&amp;','&').strip()
    s = urlsplit(u)
    q=[(k,v) for k,v in parse_qsl(s.query,keep_blank_values=True) if not k.lower().startswith('utm_')]
    return f"{s.scheme.lower()}://{s.netloc.lower()}{s.path.rstrip('/')}" + (("?"+urlencode(q)) if q else "")

arch=set()
for f in glob.glob('2026/*.html'):
    for h in re.findall(r'href="([^"]+)"', open(f,encoding='utf-8').read()):
        if h.startswith('http'): arch.add(norm(h))

out=[]
for r in REPOS:
    url=f'https://github.com/{r}/releases.atom'
    try:
        raw=urllib.request.urlopen(urllib.request.Request(url,headers={'User-Agent':'Mozilla/5.0'}),timeout=25).read().decode('utf-8','ignore')
    except Exception as e:
        print('ERR',r,e); continue
    entries=re.findall(r'<entry>(.*?)</entry>',raw,re.S)
    for e in entries[:6]:
        t=re.search(r'<title>(.*?)</title>',e,re.S); l=re.search(r'<link[^>]*href="([^"]+)"',e)
        d=re.search(r'<updated>(.*?)</updated>',e)
        if not(t and l): continue
        u=l.group(1); tag=t.group(1).strip()
        out.append({'repo':r,'tag':tag,'url':u,'date':d.group(1)[:10] if d else '','dup':norm(u) in arch})
json.dump(out,open('atom_078.json','w',encoding='utf-8'),ensure_ascii=False,indent=1)
for o in out:
    print(('DUP ' if o['dup'] else 'NEW '),o['date'],o['repo'],o['tag'])
