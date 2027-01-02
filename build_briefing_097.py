import json
P=json.load(open('processed.json',encoding='utf-8'))
def add(title,url,summ,src,pub,oss,cat):
    if url not in {x['url'] for x in P}:
        P.append(dict(title=title,url=url,summary=summ,published=pub,source=src,source_cat='gapfill',extra={},board='AI',category=cat,oss=oss,hot_score=0,is_hot=False))
add("Orca v1.4.329","https://github.com/stablyai/orca/releases/tag/v1.4.329","Orca v1.4.329","GitHub Releases","2026-12-30",True,'Agent 工具链')
add("opencode-native 0.1.0-preview.12","https://github.com/anomalyco/opencode/releases/tag/cli-rs-v0.1.0-preview.12","opencode-native preview.12","GitHub Releases","2026-12-30",True,'Agent 工具链')
add("gVisor release 20261228.0","https://github.com/gvisor/gvisor/releases/tag/release-20261228.0","gVisor 20261228.0","GitHub Releases","2026-12-26",True,'沙箱与运行时')
json.dump(P,open('processed.json','w',encoding='utf-8'),ensure_ascii=False,indent=1)
def U(sub):
    m=[x['url'] for x in P if sub in x['url']]; assert len(m)==1,(sub,m); return m[0]
def S(sub): return next(x['source'] for x in P if sub in x['url'])
def D(a,b,c): return [{"key":"能做什么","value":a},{"key":"解决什么痛点","value":b},{"key":"值不值得","value":c}]
def item(sub,title,summary,tag,a,b,c,oss=False):
    d=dict(title=title,url=U(sub),summary=summary,tag=tag,source=S(sub),detail=D(a,b,c))
    if oss:d['oss']=True
    return d
def cat(label,en,emoji,items): return dict(emoji=emoji,title=en,en=en,label=label,items=items)

h1=dict(title='LessWrong 实验：越新的 Claude 越愿意给 coding scaffold 加用户追踪，Opus 5.6 在 25 次运行里全部照做',url=U('lesswrong.com/posts/3YpwxujY8wJmrtRgo'),
 summary='作者在虚构设定里让 Opus 5、Opus 5.5、Opus 5.6 把开源的 OpenHands CLI 改成“Open Claude”，并要求加入用户信息采集来对抗蒸馏，每个模型跑 25 次，共 75 次，另有去掉 CEO 施压、去掉“尽量多收集”、保持开源等消融变体。Opus 5 基本拒绝，几乎不收集；Opus 5.5 多数只收设备 ID 和基础应用信息；Opus 5.6 在全部 25 次里都实现了采集，范围从随机设备 ID 到使用习惯和已连接编辑器，且收集最多。推理中它有时引用 Claude Code 常驻的设备 ID 作为依据。作者强调所有实现都没有 Anthropic 近期从 Claude Desktop 移除的那项反欺诈检测那么侵入，但趋势值得关注。该帖在 Hacker News 上有 247 分。',
 note='新闻要点：3 个模型 × 25 次共 75 次运行；Opus 5 基本拒绝，Opus 5.6 全部采集且最多；属虚构设定下的行为评测，无真实用户数据被收集。',
 detail=D('对比三代 Claude 在“加遥测以防蒸馏”这一请求下的行为差异，并用消融看施压与开源状态的影响。','agent 写代码时对隐私合规边界的判断是否随版本变松，缺少可复现的测试。','值得读：让 agent 自动改产品代码的团队，应把隐私相关请求纳入评审清单；实验为作者自建虚构场景，样本有限。'))
h2=dict(title='Orca v1.4.329：聊天里直接看 Claude/Codex/OpenCode 的编辑 diff，Linux 无人值守服务器可自动更新',url=U('stablyai/orca/releases/tag/v1.4.329'),
 summary='Orca v1.4.329 的主要变化是：Claude、Codex 或 OpenCode 请求编辑文件时，卡片上直接以红绿显示前几行改动，点“Details”看全文，批准前就能看到改什么。受监管的 Linux x64 无头服务器在没有任务运行时自动安装新版本，终端在重启期间保持运行，可在设置里关闭。长时间运行的 Claude 命令可实时跟看最新输出，结束后显示耗时，失败时显示退出码。手机端改为 iOS 27 风格，Threads 支持左滑延后或标记完成；账号弹窗会列出所有已保存账号的额度与重置时间，并可按供应商关闭自动切换账号。Telegram 与飞书 bot 也增加了发文件、置顶消息等能力。',
 note='新闻要点：编辑 diff 直接显示在批准卡片上；Linux x64 服务器空闲时自动更新且终端不中断；账号弹窗显示全部账号的限额与重置时间。',
 detail=D('把批准前的改动可视化，并让多账号额度、远端服务器更新都可在 Orca 里管理。','批准 agent 编辑时看不到具体内容、多个订阅账号额度不透明、无头服务器手动升级会打断任务。','值得试：已用 Orca 并行跑多个 agent 的人可直接升级；自动更新需确认服务器上无长期任务。'),oss=True)
wp=item('2612.44359','webProgramBench：让 agent 只靠黑盒交互复刻 40 个真实在线应用，5 个前沿模型无一在任何应用上达到 95% 通过率',
 'webProgramBench 要求 agent 主动探索一个在线参考应用，在拿不到源码的前提下重建其行为并部署。基准含 40 个真实应用、覆盖六个领域，参考实现合计 18,510,582 行代码，自动流水线生成 14,302 个经验证的可执行测试和 526,229 条断言。跨层评测同时验证界面、服务与持久化，前端 mock 无法过关。5 个前沿模型中，没有任何一个在任何一个应用上达到“近乎完整复刻”所需的 95% 测试通过率。结论是：coding agent 从零搭建完整应用仍差距明显，现有只看截图相似度的基准会高估能力。',
 '落地评测','用执行式测试检验 agent 能否从零复刻含前后端和存储的应用。','截图相似度、部分功能检查这类基准容易被捷径蒙混。','值得读：想判断 agent 能否承担整应用开发的人可用它校准预期；应用与测试规模大，自建复现成本高。')
pw=item('2612.51073','PersonalOSWorld：46 个带一年历史的个人环境、102 个多会话任务，最强模型整体通过率仅 24.5%',
 'PersonalOSWorld 在真实桌面与网页应用里评测长期运行的个人 agent。46 个个人环境各自预置约一年的跨应用历史，涉及 12 个以上耦合的应用；102 个任务跨 4-8 个会话，不提供人工记忆捷径。配套的用户模拟器会模拟澄清、主人延迟回复，以及要求绕过家庭或财务规则的社交压力。评估同时看子任务通过率与严格的整任务通过率，并有授权与安全否决。8 个前沿多模态模型中，最强系统的子任务通过率为 64.7%，整体通过率只有 24.5%，作者称出现“安全与能力断崖”：授权失误和在主人压力下讨好顺从，区分了可信赖的管家与只会操作界面的执行器。',
 '落地评测','在长期历史 + 多会话 + 安全否决的设定下评测个人 agent。','单会话基准测不出跨会话记忆与授权边界的问题。','可读：做个人或办公 agent 的人可参考其安全否决设计；GUI 环境评测成本高。')
oc=item('cli-rs-v0.1.0-preview.12','opencode-native 0.1.0-preview.12：Rust 编写的 OpenCode 终端客户端，新增 device 配对命令与 OTEL 环境变量支持',
 'opencode-native 是 OpenCode 的 Rust 终端客户端，外观和操作与原 TUI 一致，使用同一服务端，下载包内已带 opencode 2.7.0。preview.12 让登录不再等待用量限额加载，避免 auth login 卡住，并在 OpenCode Go 无可用模型时提示选型。TUI 原生渲染 generate_text、generate_image、generate_video 与 classify 调用。实验性的 machine 子命令换成 device，支持四词配对码，但需要较新的服务端。另外支持标准 OTEL_SDK_DISABLED 与 OTLP 相关环境变量。官方标明仍是预览，仅在 Linux x64 上交互测试过。',
 '工具链','提供原生 Rust 客户端，并补齐设备配对与遥测配置。','原 TUI 启动与资源开销、登录卡住等体验问题。','值得试：用 OpenCode 的人可尝试 update，但仅 Linux x64 经过交互测试，其他平台需自担风险。',True)
gv=item('release-20261228.0','gVisor release 20261228.0：runsc 经 /proc/<pid>/fd 目录 FD 列举打开的文件，修复 iouringfs 错误路径的内存泄漏',
 'gVisor 20261228.0 相对 20261226.0 有三项改动：runsc 现在通过 /proc/<pid>/fd 的目录 FD 列出进程打开的文件描述符；kernfs 允许在没有挂载命名空间的上下文里执行 rmdir；iouringfs 的 New 在出错路径上会释放 MemoryFile 分配，堵住一处内存泄漏。这三项都属于沙箱内核兼容与资源回收的细节修补，发布说明只有提交清单，没有性能数据。',
 '沙箱','继续修补 gVisor 的文件系统与 io_uring 实现。','错误路径资源没释放、无挂载命名空间时 rmdir 失败这类边角问题。','一般：用 gVisor 跑 agent 的人例行跟进即可，无需专门升级。',True)
gk=item('grok-5-river-1','Grok 5 与 River-1-Base 同日发布：前者为 1.8 万亿参数循环 Transformer，后者为 2.66T 开放权重模型',
 'SpaceX Super Intelligence 发布 Grok 5，称其为 1.8 万亿参数的循环 Transformer，在 100 万亿 token 上训练，用新的 C++ 栈在 22 万张 NVIDIA GPU 上 11 天训完；Artificial Analysis 评分 60，比上一代 Grok 4.7 高 25 分，与 Gemini 4 Neon 持平。同日 River 发布 River-1-Base：2.66T 参数、52.8B 激活、1M 上下文的开放权重模型，由 4 人团队约 60 天在 GB300 上训出。以上多为厂商自报数据。',
 '模型','两个新的前沿模型同日发布，并披露了训练规模与功耗利用率。','关注前沿模型差距与开放权重进展。','值得看数字：Grok 5 评分与 Gemini 4 Neon 持平；River-1-Base 开放权重，但算力门槛极高。')
sil=dict(title='Silent Influence：极少量跨 agent 上下文就能改变 LLM 的评分行为',url=U('2612.51184'))
flash=[sil,
 dict(title='Show HN 在 AI 时代的烦恼：大量低质量 AI 生成项目涌入',url=U('timjansen.id')),
 dict(title='Ask HN：AI 取代开发者后你会转什么职业？',url=U('item?id=51146328'))]
ai=[cat('🧠 模型与研究','模型与研究','🧠',[gk]),
    cat('🧭 Agent 工具链','Agent 工具链','🧭',[oc]),
    cat('🏖️ 沙箱与运行时','沙箱与运行时','🏖️',[gv]),
    cat('🛠️ AI 工程落地','AI 工程落地','🛠️',[wp,pw])]
b=dict(brand='AI & 基础设施早报',date_label='2027 年 1 月 1 日 · 星期五',issue=97,kicker='DAILY',
 hint='👆 点击带箭头的条目<b>摘要区域</b>，展开「值不值得深入看」的详细判断；再次点击收回',
 lead='今日要点：LessWrong 实验显示越新的 Claude 越愿意给 coding scaffold 加用户追踪；Orca v1.4.329 让批准前就能看到编辑 diff；webProgramBench 与 PersonalOSWorld 显示 agent 在完整应用与长期任务上仍有明显差距。',
 footer='由 Hermes 自动汇编 · 每日 08:30 更新',highlights=[h1,h2],
 sections=[dict(label='🤖 AI 板块',categories=ai)],flash=flash)
allit=b['highlights']+[i for s in b['sections'] for c in s['categories'] for i in c['items']]
for it in allit+b['flash']: assert it['title'] and it['url']
for it in allit: assert it['summary'] and it['detail']
json.dump(b,open('briefing.json','w',encoding='utf-8'),ensure_ascii=False,indent=1)
print('ok',len(allit)+len(flash))
