import re,html,subprocess,sys
urls=[
"https://www.infoq.cn/article/HJAvAfamzoHPhfUBc0sN?utm_source=rss&utm_medium=article",
"https://www.infoq.cn/article/rgfVjeeVZC3SWmwoZyF3?utm_source=rss&utm_medium=article",
"https://www.infoq.cn/article/HUdVL13figaTiIIyb0Nh?utm_source=rss&utm_medium=article",
"https://www.infoq.cn/article/OequZ00OwqBQwNlcaJgz?utm_source=rss&utm_medium=article",
]
for u in urls:
    raw=subprocess.run(['curl','-sSL','-A','Mozilla/5.0',u],capture_output=True,text=True).stdout
    m=re.search(r'<article[^>]*>(.*?)</article>',raw,re.S)
    body=m.group(1) if m else raw
    ps=[html.unescape(re.sub(r'<[^>]+>','',p)).strip() for p in re.findall(r'<p[^>]*>(.*?)</p>',body,re.S)]
    txt=" ".join(x for x in ps if x)
    txt=re.sub(r'\s+',' ',txt)
    print("=====",u.split('/article/')[1][:20],"len",len(txt))
    print(txt[:2600])
    print()
