import json
P=json.load(open('processed.json'))
P.append({'title':'Docker picks microVMs as the agent boundary','url':'https://www.startuphub.ai/ai-news/artificial-intelligence/2026/docker-picks-microvms-as-the-agent-boundary','summary':'Docker Sandboxes microVM','published':'2026-12-22T00:00:00Z','source':'StartupHub','source_cat':'沙箱','board':'AI 板块','category':'沙箱与运行时','oss':False})
P.append({'title':'gVisor release-20261226.0','url':'https://github.com/gvisor/gvisor/releases/tag/release-20261226.0','summary':'gVisor weekly','published':'2026-12-25T00:00:00Z','source':'gVisor Releases','source_cat':'沙箱','board':'AI 板块','category':'沙箱与运行时','oss':True})
json.dump(P,open('processed.json','w'),ensure_ascii=False,indent=1)
def U(k):
    m=[x['url'] for x in P if k in x['url']]; assert len(m)==1,(k,m); return m[0]
def D(a,b,c): return [{"key":"能做什么","value":a},{"key":"解决什么痛点","value":b},{"key":"值不值得","value":c}]
def it(k,title,src,summary,detail,**kw):
    return dict(title=title,url=U(k),source=src,summary=summary,detail=detail,**kw)
boris=it('53f1kVyZty9TVfMJLMFO','Claude Code 创始人 Boris Cherny 公开 12 项最新工作流：任务上云、Auto 模式、verify Skill 与周度 Routines','InfoQ 中文',
 'Boris Cherny 在 12 月 24 日于 X 公开 12 项 Claude Code 用法，帖子浏览量超过 350 万。他半年前把全部工作迁到云端，Claude 可连续运行数小时到数周，不再受笔记本常开、多份仓库副本与本地编译卡死的限制。他用 Claude Code Projects 让主智能体协调多个子 Agent，只在需要人工时才介入；Auto 模式由另一个 Claude 判断工具调用是否放行。他建议写一个 verify Skill 放进 .claude/skills/，让 Claude 用 iOS 模拟器、Chrome 扩展或 Docker 环境自己端到端验证成果，并把清理死代码、修复不稳定测试、优化 CI 等维护任务设成每周 Routines。给任务只交代目标和验收口径，不逐步限定动作；同时接入 GitHub、Datadog、Slack、BigQuery 等 MCP，并把 docs/PRODUCT.md、docs/DESIGN.md 等产品原则写进仓库。',
 D('给出一套可照抄的云端 agent 工作法：Projects 并行、Auto 模式减少确认、verify Skill 自验证、Routines 定期维护、MCP 补足上下文。','单人同时盯多个会话、本地资源被占满、每步都要点确认，以及 agent 自己无法确认改动是否真的可用。','值得细读：verify Skill 与「把原则写进仓库」两点可直接落到自己的 agent 流程；但路线图取消、代码近 100% 由 AI 完成是 Anthropic 内部语境，不能直接套用。'),
 tag='AI 落地实践')
ada=it('SvWcFIumwMF1QyuHVjx3','OpenAI 推出 Voyager 合作计划，向部分企业开放内部模型 GPT-Ada','InfoQ 中文',
 '12 月 21 日 OpenAI 发布 Voyager 前沿合作计划，向 AMD、Shopify、Epic Games 等少数企业与机构开放内部模型 GPT-Ada。官方展示：从书面规格设计 64 位乱序 RISC-V 内核，90% 的设计满足全部要求并超过参考内核；在 SemiAnalysis 的 GDPx 芯片设计测试中得 37.1 分，Claude Fable 5.2 为 15.6 分。用 GPT-Ada 驱动的多智能体改写 Kimi K3.1-Pro 的 GPU 内核后，AMD MI355X 的单位美元推理产出超过运行最佳公开实现的 GB300 NVL72，同等流量的硬件投入可从 1 亿美元降至 2800 万美元。',
 D('GPT-Ada 能自主协调多个 agent 重写 GPU 内核、调度计算，并在芯片设计等长链条任务上给出可验证结果。','存量硬件的软件优化空间过去要靠大量底层工程师，现在可用模型规模化挖掘。','值得跟踪：数据来自 OpenAI 自测（经 SemiAnalysis 验证），模型暂不公开，且比较对象是「深度优化软件 vs 公开实现」，不能直接推出旧卡更划算。'),
 tag='大模型')
G={'brand':'AI & 基础设施早报','date_label':'2026 年 12 月 26 日 · 星期六','issue':91,
 'lead':'今天的主线是「agent 的运行方式在变」：Claude Code 创始人公开云端并行、verify Skill 与周度 Routines 的完整工作流；Docker、E2B、Vercel 都把 agent 放进 Firecracker microVM；GitHub 发布代理主机协议，让会话在编辑器、手机与云之间续跑。模型侧，蚂蚁开源 Ling-3.3-flash，OpenAI 以 Voyager 计划小范围开放 GPT-Ada。',
 'hint':'👆 点击任意条目摘要区域，展开「值不值得深入」的判断',
 'highlights':[dict(boris,note='要点：12 月 24 日公开 12 项工作流；Anthropic 内部 Claude 合并代码占比接近 100%，路线图周期从 6 个月缩到 1 个月后取消；核心做法是云端运行、verify Skill、周度 Routines 与 MCP 上下文。'),
  dict(ada,note='要点：12 月 21 日发布；GPT-Ada 暂只向 AMD、Shopify、Epic Games 等企业与研究机构开放；GDPx 芯片设计得分 37.1，硬件预算最低降至原来的 28%。')],
 'footer':'由 Hermes 自动汇编 · 每日 08:30 更新'}
for h in G['highlights']: h.pop('source',None) if False else None
cats=[
('🧠 模型与研究','🧠',[
 it('2OXBHwpRX0p9QPiGV1Te','蚂蚁百灵开源 Ling-3.3-flash：5600 亿 MoE、激活 250 亿、100 万上下文','InfoQ 中文',
  '12 月 26 日开源的原生多模态模型，MoE 总参数 5600 亿、每 Token 激活 250 亿，支持 100 万 Token 上下文。Artificial Analysis 智能指数从上一代 30 分升到 41 分，单任务平均输出 Token 由 26.7 万降到 19.5 万（约 -27%）。AutomationBench-AA v1.5 平均目标完成度 78.7%，Terminal-Bench 4.1 得 61.1%，已适配平头哥真武芯片。',
  D('开源 Flash 级多模态 MoE，面向长时间 agent 任务，带 Token 用量下降的数据。','agent 场景下模型质量、Token 成本与响应速度需要同时兼顾。','值得关注：评测多为官方与 AA 数据，上述排名为发布时自述；5600 亿总参数本地部署门槛高。'),oss=True),
 it('2612.41450','RSIBench：agent 能否改进自己的 harness？Claude Opus 5 在留出任务上提升 8.33 个百分点','HuggingFace Papers',
  'RSIBench 让 agent 用任务轨迹修改开源 Pi harness、权重固定，只有训练任务变好才替换，并在留出任务上评估。7 个模型、100 个任务覆盖 Terminal、环境学习、软件工程与科学四类。Claude Opus 5 的 RSI lift 为 +8.33pp，GPT-5.5 仅 +0.55pp 且在 Science 留出任务上下降 8.33pp。',
  D('提供「harness 自我改进」的留出集评测方法，量化跨领域迁移。','自我改进常只在训练任务上有效，缺少泛化评估。','对做 agent harness 的人有参考价值；仍是论文级结果，任务规模仅 100。'))]),
('🧭 Agent 工具链','🧭',[
 it('GeEhzOEaxCUVyulsa04K','GitHub 推出代理主机协议 AHP：让 agent 会话在编辑器、手机与云之间续跑','InfoQ 中文',
  'AHP 是开放协议，把 agent 会话与单个客户端解耦，解决扩展内运行的 agent 在编辑器关闭或重启后停止的问题。协议用 URI 标识通道，必需 root、session、chat，可选终端、MCP 扩展与 OpenTelemetry；客户端发有序操作，主机作为状态权威广播更新，断网后重放队列。GitHub 基于 Copilot SDK 做了 TypeScript 的 VS Code 主机与 Rust 的云端主机，库已提供 Rust、TypeScript、Kotlin、Swift、.NET、Go 版本。',
  D('定义 agent 会话的共享状态与通道协议，多端可接入同一会话。','agent 生命周期被编辑器窗口绑死，手机、云端无法接续。','值得读规范：和 Orca 这类多端 agent 工作台思路相近；目前主要服务 Copilot 生态。'),oss=True)]),
('🏖️ 沙箱与运行时','🏖️',[
 it('docker-picks-microvms','Docker Sandboxes 以 microVM 取代容器作为 agent 边界，E2B、Vercel Sandbox 同样用 Firecracker','StartupHub',
  'Docker Sandboxes 让每个 AI agent 运行在 microVM 而不是容器里，E2B 与 Vercel Sandbox 也是每个会话一个 Firecracker microVM。Docker 的理由是「LLM 自己决定安全边界不是安全模型，边界必须来自基础设施」，因为同节点容器共用一个内核，runc CVE-2019-5736、CVE-2024-21626 都曾导致逃逸。文中给出 Firecracker 在 125 毫秒内启动 Linux guest、开销低于 5 MiB 的指标，并提到 Kubernetes SIG Apps 的 Agent Sandbox 用预热池做亚秒启动，可插拔 gVisor 或 Kata。',
  D('梳理 container→gVisor→Kata→Firecracker 的隔离层级，并说明为何 agent 需要硬件级边界。','agent 运行时自己决定装什么、删什么，共享内核的容器隔离不够。','值得读：做 agent 沙箱选型时可作对照；文章为二手综述，指标引自 Firecracker 官方宣称。'))]),
('🛠️ AI 工程落地','🛠️',[
 it('sholto-douglas','Anthropic 的 Sholto Douglas：5.6 最聪明但对规则过度谨慎，需定期清理它自建的规则','Simon Willison',
  'Sholto Douglas 称 5.6 最聪明，但对规则、法律与护栏过于偏执，是内部生产力的最大阻碍。他的建议是定期清理模型给自己写的规则，并让它检查是否对随口提到的约束过度遵守。',
  D('给出使用新模型时的具体维护动作：清理自建规则、检查过度遵守。','长期运行的 agent 会累积规则，反而限制自身表现。','值得一看，但只是一条内部引述，尚无量化数据。')),
 it('GKI','x','x','x',[]) if False else it('2612.41406','Memory in the Last Place：为 coding agent 设计「最后一位」记忆规则，限制坏记忆的损害','arXiv cs.AI',
  '研究指出：给 coding agent 检索历史 issue 记录作记忆，不合适的记录会让它在本可独立解决的任务上失败。方法是 agent 先不带记忆尝试，只有全部尝试都未通过测试时，才在干净上下文中放入一条记录做最后一次尝试，并带预付损失账户。',
  D('把记忆放在流程最后一步，并设损失上限。','记忆检索的负面影响缺少逐次运行的保证。','思路可借鉴；是论文，需自行验证效果。')),
 it('titrNZLFJDES6FWC4VKj','GitLab 19.6：Duo /goal 长任务、工作区子智能体与 MCP 工具三级权限','InfoQ 中文',
  'GitLab 19.6 在 Agentic Chat 引入 /goal，工作区子智能体正式可用，定时自动化（Beta）可从 15 分钟到每月运行。管理员可对单个 MCP 工具设 Always Allow、Always Ask、Always Deny，并有 MCP 操作审计事件；Code Review Flow 可批准或提修改，但不取代人工审批。Rapid Diffs 把首个文件显示时间从 4.5 秒降到 1.5 秒。',
  D('把长任务、子智能体、定时流程与 MCP 权限治理放进同一平台。','agent 权限与行为难以审计。','值得看其 MCP 三级权限设计；多项为 Beta 且限 Premium/Ultimate。'))]),
]
secs=[]
ai=[]
for lab,em,items in cats:
    for i in items:
        i['url']=i['url']
    ai.append({'label':lab,'title':lab,'emoji':em,'items':items})
G['sections']=[{'label':'🤖 AI 板块','categories':ai},
 {'label':'☸️ 基础设施板块','categories':[{'label':'云原生周边','title':'云原生周边','emoji':'☁️','items':[
  it('retire-a-signing','SPIRE 1.17.0 默认签名曲线由 P-256 改为 P-384，1.16.1 已支持 ML-DSA','CNCF Blog',
   '12 月 21 日发布的 SPIRE 1.17.0 把工作负载凭证默认椭圆曲线从 P-256 改成 P-384；显式配置 P-256 的保持不变。升级后首个 token 可能仍是 ES256，轮换后变为 ES384；只接受 ES256 的服务会在收到 ES384 token 时失败。上一版 1.16.1 已加入后量子签名 ML-DSA。',
   D('SPIRE 默认曲线升级，并以此说明密码敏捷性的衡量方式。','更换签名算法需要协调大量依赖服务的发布。','用 SPIRE 的人升级前要先确认下游验签支持 ES384。'),oss=True)]}]}]
G['flash']=[{'title':'gVisor release-20261226.0：内核 clone 时继承调度策略、ioprio 与 mempolicy','url':U('release-20261226.0')}]
# 校验
for h in G['highlights']: assert h['title'] and h['summary']
for s in G['sections']:
    for c in s['categories']:
        for i in c['items']: assert i['title'] and i['summary'] and i['detail'] and i['url'],i
json.dump(G,open('briefing.json','w'),ensure_ascii=False,indent=1)
print('ok',sum(len(c['items']) for s in G['sections'] for c in s['categories'])+2,'items')
