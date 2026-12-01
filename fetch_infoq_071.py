import re, html, json, subprocess, sys

urls = {
 51: "https://www.infoq.cn/article/xKUCY2MvJKSaJ4SkXkG7",
 52: "https://www.infoq.cn/article/9rHwTOq3gUfbc3fhTQPu",
 53: "https://www.infoq.cn/article/6OYcSDCVGrEKivY0Km1t",
 54: "https://www.infoq.cn/article/Mn5aBtCV3rEoEhvTZ1uN",
 57: "https://www.infoq.cn/article/lJcAxKUtnSLcCHuFVvcy",
 56: "https://www.infoq.cn/article/Ws4tf8iymkUQmM7GiUuV",
}
UA = 'Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/131.0 Safari/537.36'
items = json.load(open('processed_dedup.json'))
by = {}
for i in items:
    by[i['url'].split('?')[0]] = i
out = {}
for idx, u in urls.items():
    if idx >= len(items):
        print('skip', idx); continue
    real = items[idx]['url'].split('?')[0]
    raw = subprocess.run(['curl','-sSL','-A',UA,'--max-time','40', real], capture_output=True, text=True).stdout
    m = re.search(r'<article[^>]*>(.*?)</article>', raw, re.S)
    body = m.group(1) if m else raw
    paras = [html.unescape(re.sub(r'<[^>]+>','',p)).strip() for p in re.findall(r'<p[^>]*>(.*?)</p>', body, re.S)]
    paras = [p for p in paras if len(p) > 30]
    txt = '\n'.join(paras)
    out[idx] = txt
    print(f"===== [{idx}] {items[idx]['title']} len={len(txt)}")
    print(txt[:1800])
    print()
json.dump(out, open('infoq_071.json','w'), ensure_ascii=False)
