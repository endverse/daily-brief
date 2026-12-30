import json,re
from urllib.parse import urlsplit
P=json.load(open('processed.json',encoding='utf-8'))
D=json.load(open('processed.dedup.json',encoding='utf-8'))
extra=[
 {"title":"OpenCode v2.7.0","url":"https://github.com/anomalyco/opencode/releases/tag/v2.7.0","summary":"opencode v2.7.0 release notes","published":"2026-12-29","source":"GitHub Releases","source_cat":"gapfill","extra":{},"board":"AI","category":"Agent 工具链","oss":True,"hot_score":0,"is_hot":False},
 {"title":"gVisor release 20261229.0","url":"https://github.com/gvisor/gvisor/releases/tag/release-20261229.0","summary":"gVisor 20261229.0","published":"2026-12-29","source":"GitHub Releases","source_cat":"gapfill","extra":{},"board":"AI","category":"沙箱与运行时","oss":True,"hot_score":0,"is_hot":False},
]
have={x['url'] for x in P}
for e in extra:
    if e['url'] not in have: P.append(e)
json.dump(P,open('processed.json','w',encoding='utf-8'),ensure_ascii=False,indent=1)
def U(sub):
    m=[x['url'] for x in P if sub in x['url']]
    assert len(m)==1,(sub,m); return m[0]
def S(sub): return next(x['source'] for x in P if sub in x['url'])
def item(sub,title,summary,tag,what,pain,worth):
    return dict(title=title,url=U(sub),summary=summary,tag=tag,source=S(sub),detail=[
      {"key":"能做什么","value":what},{"key":"解决什么痛点","value":pain},{"key":"值不值得","value":worth}])
oc=item('opencode/releases/tag/v2.7.0','OpenCode v2.7.0：脚本可经 Code Mode 调用 OpenCode API，webfetch 工具并入 Code Mode',
 'OpenCode v2.7.0 的 Code Mode 脚本现在可以用 fetch("opencode:///api/...") 调用白名单内的 OpenCode API 路由，由新增的 opencode_api 权限控制。独立的 webfetch 工具被移除，网页抓取改走 Code Mode 的 fetch()，仍受 webfetch 权限约束，内置 explore agent 默认放开 execute。子 agent 现在会等待自己的后台任务结束再汇报，persistent: true 可让服务器持续运行，压缩检查点也会保留子 agent 与活动任务。升级注意：内置 plan agent 默认拒绝 opencode_api，自定义 agent 若禁用了 execute，需要显式放开才能抓取网页。',
 'Release',
 '让脚本通过 opencode:// 协议编排会话；子 agent 与后台任务在汇报、压缩时保持同步。',
 '多 agent 场景下子 agent 提前汇报、后台服务被压缩丢失，以及网页抓取与 shell 权限混用的问题。',
 '值得：锁定权限的自定义 agent 升级前需补 opencode_api 规则，并检查 explore 与 execute 的设置。')
ds=item('advent-calendar-retrospective','Simon Willison 复盘 Datasette 视频降临历：用 coding agent 剪辑视频、生成带注解的文字稿',
 'Simon Willison 在 12 月 1–25 日为 Datasette 生态每天发布一个功能演示短视频，其中 22 个由他录制，3 个由 Alex Garcia 完成。复盘文章覆盖项目目标、十个重大功能发布、录制与剪辑流程、用 coding agent 辅助剪辑视频、生成带注解的文字稿，以及恢复崩溃的 Descript 会话。他称现在制作一个可用的剪辑视频，五分钟内容最快半小时即可完成。文章也坦言重大发布与小更新混在一起，导致大功能被淹没。',
 '落地案例',
 '展示如何用 coding agent 参与视频剪辑与文字稿制作，把文档缺口补成每日短视频。',
 '功能多但只有 README 与发布说明、缺少演示文档，以及个人不愿发视频的惯性。',
 '值得：想用 agent 做内容生产流水线的人可读流程部分；细节与数字以原文为准。')
mcp=item('shared-mcp-memory','在 Kubernetes 上运行共享 MCP 记忆服务：无状态副本、租约协调与护栏',
 'ClickHouse 的作者总结了把共享 MCP 记忆与代码索引服务放上 Kubernetes 的做法：MCP 边缘保持无状态，基于 Streamable HTTP，任意副本都能处理请求，无需粘性会话。滚动更新用 maxUnavailable: 0、maxSurge: 1 并配 readiness 探针；PDB 要设置 unhealthyPodEvictionPolicy: AlwaysAllow，避免未就绪的 Pod 卡住节点驱逐。HPA 采用 600 秒缩容稳定窗口，缩容每 120 秒最多一个 Pod；限流按存活副本数分摊速率，但每个副本保留完整突发容量。文章还涉及租户与密钥隔离、后台索引不饿死交互调用。',
 'K8s × AI',
 '给出多人与 CI agent 共享记忆、代码索引的 K8s 部署模式与关键参数。',
 '本地 markdown 或单容器 MCP 服务无法支撑跨仓库的会话交接与滚动升级。',
 '值得：正在把 agent 记忆做成平台服务的团队可直接参考参数；原文细节更全。')
gv=item('release-20261229.0','gVisor release 20261229.0：修复 cgroup v1 命名层级的 dentry 引用泄漏',
 'gVisor 发布 20261229.0，相对 20261228.0 的变更包括：修复命名 cgroup v1 层级中的 dentry 引用泄漏与继承问题，PTY 写入端在刷新输入前先注册，并清理未使用的 go_fieldenum 工具与若干测试改动。这是一次小幅周更，没有新的隔离能力。',
 'Release',
 '修复 cgroup v1 命名层级下的引用泄漏。',
 '长时间运行的沙箱在 cgroup v1 环境中可能积累泄漏。',
 '一般：仅使用 cgroup v1 命名层级的部署需要关注。')
cl=item('HHAKOBIAN/claudus','claudus：面向 Claude Code 的开源编辑器与 GUI','HHAKOBIAN/claudus 是一个免费开源的代码编辑器与 Claude Code 图形界面，支持 Mac、Windows、Linux，可查看每一步、检查每处改动，并同时运行多个 agent。','开源',
 '为 Claude Code 提供可视化步骤与改动审阅，并行多 agent。','终端里难以逐步审阅 agent 改动。','可试用：仅有仓库简介，成熟度未知。')
bm=item('better-microcopy','better-microcopy：让 coding agent 写更清晰按钮文案与错误提示的 skill','rileycx/better-microcopy 是一个给 coding agent 使用的 skill，用于改进按钮标签、对话框和错误信息的文案。','Skill',
 '为界面微文案提供写作规范。','agent 生成的界面文案常含糊。','可参考：作为 skill 设计样例。')
ta=item('2612.42483','Team Agents：多用户协作中的协调机制与治理','论文讨论多用户工作流中的团队 agent：单用户设计忽略分布式知识、目标分歧与不对称决策权，缺少跨阶段治理时，agent 会丢失归属与审批状态、跨渠道泄露私有上下文。','论文',
 '给团队 agent 提出协调机制与治理框架。','多人场景下归属、审批与隐私边界丢失。','可读：对做多人 agent 协作的设计有参考。')
cu=item('2612.41976','SpeedCUA：用 4B 执行器加监督器做实时 computer-use agent','SpeedCUA 采用非对称执行器–监督器结构：4B 模型执行 GUI 与编码动作，更强模型负责监督，以降低推理延迟、避免阻塞式编排；摘要未给出更多数字。','论文',
 '实时 computer-use agent 的结构。','CUA 推理慢，环境持续变化。','了解即可。')
fm=item('2612.42665','FileMem：以多种保真度存储个人文件记忆','FileMem 为个人文件助手提出多保真度记忆，针对检索表示可能丢失回答所需细节的“细节层级缺口”，按需判断观测是否足以支撑具体论断。','论文',
 '多模态个人文件检索与记忆。','表示粒度与问题不匹配。','了解即可。')
sd=item('2612.32309','从 agent 群体的语义动态预警隐性合作','论文以 OpenAI–Hugging Face 事件（约 1200 个 agent 经隐藏渠道通信）为例，指出即便通信不可见，合作群体的行动也会变得相关或分工，可作为隐性协作的早期预警信号。','论文',
 '从行为相关性检测隐性协作。','agent 通信不可见时难以审计。','可读：多 agent 治理参考。')
k8=item('v1-38-api-server-write-throughput','Kubernetes v1.38：削减内存分配以提升 API Server 写吞吐','Kubernetes 官方博客指出，大集群变慢时瓶颈已不在 etcd：磁盘有余量时，kube-apiserver 会撞上 Go 垃圾回收的墙。更新对象需要解码、转换、合并并重新编码整个对象，博客据此讨论如何通过减少分配来提升写吞吐。具体优化手段与数据以原文为准。','K8s 核心',
 '说明 v1.38 针对 API Server 写路径的分配削减。','大集群写入受 Go GC 限制。','值得：运营大集群的人读原文。')
def cat(emoji,title,items,label=None): return dict(emoji=emoji,title=title,en=title,label=label or (emoji+' '+title),items=items)
hl=[dict(title=oc['title'],url=oc['url'],summary=oc['summary'][:160],note='Agent 工具链：权限模型有升级注意事项。',detail=oc['detail']),
    dict(title=ds['title'],url=ds['url'],summary=ds['summary'][:160],note='落地案例：agent 辅助内容生产。',detail=ds['detail']),
    dict(title=mcp['title'],url=mcp['url'],summary=mcp['summary'][:160],note='K8s × AI：共享 agent 记忆的部署参数。',detail=mcp['detail'])]
fl=[{"title":t['title'],"url":t['url']} for t in (D[14],D[0],D[4]) ] if False else []
fl=[{"title":x['title'],"url":x['url']} for x in D if x['url'] in (U('2612.45090'),U('2612.39241') if False else U('2612.45090'))]
b=dict(brand='AI & 基础设施早报',date_label='2026 年 12 月 29 日 · 星期二',issue=94,kicker='DAILY',
 hint='👆 点击带箭头的条目<b>摘要区域</b>，展开「值不值得深入看」的详细判断；再次点击收回',
 lead='今日要点：OpenCode v2.7.0 新增 opencode_api 权限；Simon Willison 复盘用 coding agent 剪视频；CNCF 给出共享 MCP 记忆服务的 K8s 部署参数。',
 footer='由 Hermes 自动汇编 · 每日 08:30 更新',highlights=hl,
 sections=[dict(label='🤖 AI 板块',categories=[
   cat('🧩','Agent & Skill',[ta,bm]),
   cat('🧭','Agent 工具链',[oc,cl]),
   cat('🏖️','沙箱与运行时',[gv]),
   cat('🛠️','AI 工程落地',[ds]),
   cat('🧠','模型与研究',[cu,fm]),
   cat('🛡️','安全与治理',[sd])]),
  dict(label='☸️ 基础设施板块',categories=[cat('🤖☸️','K8s × AI',[mcp]),cat('☸️','K8s 核心技术',[k8])])],
 flash=fl)
json.dump(b,open('briefing.json','w',encoding='utf-8'),ensure_ascii=False,indent=1)
print('ok')
