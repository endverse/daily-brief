import urllib.request, re, html, json, datetime, glob
REPOS = [
 # ② agent toolchain
 "anthropics/claude-code","anomalyco/opencode","stablyai/orca","openai/codex",
 "google-gemini/gemini-cli","sst/opencode",
 # ③ sandbox/runtime
 "e2b-dev/E2B","e2b-dev/infra","daytonaio/daytona","superradcompany/microsandbox",
 "gvisor/gvisor","kata-containers/kata-containers","firecracker-microvm/firecracker",
 # K8s x AI / core
 "kserve/kserve","kubernetes-sigs/kueue","vllm-project/vllm","ai-dynamo/dynamo",
 "NVIDIA/k8s-dra-driver-gpu","kubernetes/kubernetes","cilium/cilium","istio/istio",
 "projectcalico/calico","containerd/containerd","envoyproxy/envoy","rook/rook",
 "kubernetes-sigs/gateway-api","kubernetes-sigs/lws","volcano-sh/volcano","NVIDIA/KAI-Scheduler",
 "sgl-project/sglang","moby/buildkit","kubernetes-sigs/kubeflow","kubeflow/trainer",
 "langgenius/dify","browser-use/browser-use","modelcontextprotocol/servers",
]
raw_arch = "\n".join(open(f,encoding='utf-8',errors='ignore').read() for f in glob.glob('20*/*.html'))
arch_urls = set()
for m in re.finditer(r'href="(https?://[^"]+)"', raw_arch):
    u = html.unescape(m.group(1))
    arch_urls.add(re.sub(r'\?.*$','',u).rstrip('/').lower())
arch_tags = set(re.findall(r'/releases/tag/([^"\'<>?]+)', raw_arch))
out=[]
for r in REPOS:
    try:
        req=urllib.request.Request(f"https://github.com/{r}/releases.atom", headers={'User-Agent':'Mozilla/5.0'})
        x=urllib.request.urlopen(req, timeout=25).read().decode('utf-8','ignore')
    except Exception as e:
        print("ERR", r, e); continue
    ents = re.findall(r'<entry>(.*?)</entry>', x, re.S)[:6]
    for e in ents:
        t = re.search(r'<title>(.*?)</title>', e, re.S)
        u = re.search(r'<link[^>]+href="(.*?)"', e)
        d = re.search(r'<updated>(.*?)</updated>', e)
        if not (t and u): continue
        title=html.unescape(t.group(1)).strip(); url=u.group(1).strip(); dt=(d.group(1)[:10] if d else '')
        tag = url.rsplit('/tag/',1)[-1]
        seen = (tag.lower() in {a.lower() for a in arch_tags}) or re.sub(r'\?.*$','',url).rstrip('/').lower() in arch_urls
        out.append(dict(repo=r,title=title,tag=tag,date=dt,url=url,seen=seen))
json.dump(out, open('atom_075.json','w'), ensure_ascii=False, indent=1)
for o in out:
    if not o['seen']:
        print(f"{o['date']}  {'NEW ':4} {o['repo']:38} {o['tag'][:30]:30} | {o['title'][:60]}")
print('--- total', len(out), 'unseen', sum(1 for o in out if not o['seen']))
