import json
P=json.load(open('processed.json'))
def add(t,u_,s,cat):
    if not any(p['url']==u_ for p in P):
        P.append({"title":t,"url":u_,"summary":s,"published":"2026-12-25T00:00:00+00:00","source":"Releases","source_cat":"AI-官方","extra":{},"board":"AI 板块","category":cat,"oss":True,"hot_score":10,"is_hot":False})
ORCA="https://github.com/stablyai/orca/releases/tag/v1.4.323"
add("Orca v1.4.323",ORCA,"Pinned bots, Needs You badges, Claude subagent tracking","Agent 工具链")
json.dump(P,open('processed.json','w'),ensure_ascii=False,indent=1)
U={p['url'].split('?')[0]:p['url'] for p in P}
def byt(sub):
    r=[p['url'] for p in P if sub in p['url']]
    assert r,sub; return r[0]
def D(a,b,c):return [{"key":"能做什么","value":a},{"key":"解决什么痛点","value":b},{"key":"值不值得","value":c}]
EM={"🧠 模型与研究":"🧠","🧩 Agent & Skill":"🧩","🧭 Agent 工具链":"🧭","🏖️ 沙箱与运行时":"🏖️","🛠️ AI 工程落地":"🛠️","💡 观点与好文":"💡"}
def cat(l,items):return {"label":l,"title":l,"emoji":EM[l],"items":items}

sand=byt("SSZhkXIBkKPQUHFlk898"); fde=byt("1tObez0eIqwVvO0rCCQq"); cost=byt("0bj5ZM8xwoCCOw2jbHEM"); find=byt("cRymTMRoB52avJ3T8l2R"); fdeall=byt("qZhIygPwtDjKYIWiKkV8")
b={"brand":"AI & 基础设施早报","date_label":"2026 年 12 月 25 日 · 星期五","issue":90,
"lead":"今天的主线是「AI 怎么真正落进业务与训练流水线」：一个工业地产 AI 销售教练项目把销冠经验写成 Skill 硬规则，腾讯云与 MiniMax 披露大模型强化学习的沙箱底座如何做到数万沙箱同时就绪；Orca 发布 v1.4.323，支持固定 bot、「需要你」徽标与 Claude 子智能体追踪。",
"hint":"👆 点击任意条目摘要区域，展开「值不值得深入」的判断",
"highlights":[
{"title":"一个销冠 Agent 项目：FDE 如何把工业地产销冠的经验做成新人可调用的 AI 销售教练","url":fde,"source":"InfoQ 中文",
 "summary":"工业地产新人销售开第一单往往要熬一年到一年半，3～6 个月内大量流失。分享者王爽爽复盘团队为一家工业地产公司交付的 AI 销售教练：最初的通用建议是「尽快再次联系客户、强调园区优势」，听不出毛病却等于没说，因为没弄清客户犹豫的原因是预算、选址还是内部审批。团队后来把销冠的判断方式拆出来，并把业务规则写进 Skill 的硬约束，例如不能一上来就报公司名、不能过早报价、不能过度承诺优惠。她把 FDE 的工作概括为七个动作：选对目标、重设流程、理清数据、明确解法、搭工作栈、校准 AI、业务飞轮。",
 "detail":D("把岗位专家的隐性经验萃取为 Skill 与规则，交付成新人随时可调用的教练智能体。","通用模型给出的建议正确但空泛，业务坑点不是模型自己能学会的，必须前置写成规则。","值得参考其「先找错在哪、再把规则写进 Skill」的做法；文章由课程方整理，含推广内容，缺少量化的业绩指标。"),
 "note":"文中强调：业务硬约束要写进 Skill，而不是指望模型自行学会；七个动作构成闭环，飞轮转起来后又回到选目标。"},
{"title":"腾讯云联合 MiniMax 完成 20 余项沙箱优化：Agent Runtime 把 6.4 万沙箱并发就绪、环境镜像 M×N 降为 M+N","url":sand,"source":"InfoQ 中文",
 "summary":"据腾讯云介绍，随着 MiniMax 从 M2.5 迭代到 M4，其在腾讯云上单日创建的沙箱峰值已超千万个。强化学习中 GPU 负责推理与参数更新，沙箱里的代码执行与环境交互消耗 CPU，沙箱准备太慢会让昂贵的 GPU 空等。腾讯云举例：一轮实验 2000 个任务、每个并行 32 种解法，需要同时备好 6.4 万个沙箱，少数迟迟未就绪就会拖慢整轮。为此对 Agent Runtime 做了并行无锁调度、轻量化网络和弹性块存储改造，还支持把运行中的沙箱状态复制成多份，让模型从同一状态探索不同路径、无需重复执行前 79 步；并把任务环境与 Harness 镜像拆开，需要维护的镜像由 M×N 份降为 M+N 份。目前已支持 10 多家模型厂商做后训练。",
 "detail":D("面向 RL 后训练的沙箱底座：大规模并发就绪、沙箱状态克隆、任务环境与 Harness 镜像解耦。","沙箱就绪慢会拖住 GPU，且环境与 Harness 组合使镜像数量成倍增长。","值得看其问题拆解（批量就绪比单个启动更关键、状态克隆省重复步骤）；文章为厂商披露，除 79 步等示例外缺少公开基准。"),
 "note":"这是 RL 后训练视角的沙箱需求：衡量标准从单个沙箱启动速度转向数万沙箱能否同时就绪。"}],
"sections":[
{"label":"🤖 AI 板块","categories":[
 cat("🧭 Agent 工具链",[
  {"title":"Orca v1.4.323：可固定 bot 与群聊，「需要你」橙色徽标，Claude Chat 可下钻子智能体","url":ORCA,"source":"Orca Releases","oss":True,
   "summary":"v1.4.323 允许从 bot、群聊或文件夹菜单选择 Pin 并拖拽排序，Bots 页的橙色徽标会统计待处理请求，点文件夹数字即可不展开直接审阅。Claude Chat 里可打开某个子智能体查看其指令、步骤与答案，在 ultramode 下追踪每个子智能体的进度。Codex 聊天中的大截图改为后台加载，滚动更流畅；切换工作区时远程终端不再等待缓慢的 Git 操作。另外，GitHub 大 PR 评审可显示行数并对列表中任意文件评论，粘贴仓库页面 URL 即可克隆；删除工作区前会检查 Git 状态可能漏报的已跟踪文件改动。",
   "detail":D("多 agent 工作台新增固定、待处理徽标、子智能体下钻与大 PR 评审增强。","bot 与聊天变多后，找不到谁在等人决策、也看不到子智能体做了什么。","已在用 Orca 的值得升级；子智能体追踪对排查多 agent 任务尤其有用。")}]),
 cat("🛠️ AI 工程落地",[
  {"title":"Snowflake Cortex AI Functions 评估与优化框架：用 AI_FUNCTION_EVALUATION 衡量质量，AI_FUNCTION_OPTIMIZATION 找更便宜的配置，推理成本降 89%","url":cost,"source":"InfoQ 中文",
   "summary":"以交友或客服类消息应用为例，消息量从数千条涨到数千万条时，用 AI 总结对话、识别主题与欺诈风险的成本会快速攀升。仅换更小模型或更短 Prompt 不能保证质量达标，团队需要一套评估方法。Snowflake 的做法是先用 AI_FUNCTION_EVALUATION 在具体场景下度量输出质量，再用 AI_FUNCTION_OPTIMIZATION 自动搜索满足质量要求且推理成本更低的模型与 Prompt 配置，初始结果不达标时也能进一步提升质量。标题称推理成本降低 89%，该数字来自厂商自述。",
   "detail":D("先评估、再自动搜索满足质量线的最低成本模型与 Prompt 配置。","降本调参靠手工试错，难以确认质量是否掉线。","值得借鉴「先定义质量度量再降本」的流程，不绑定 Snowflake；89% 为厂商示例数据，需在自己的数据上复测。")},
  {"title":"学 AI 的和干业务的各忙各的：「+AI 七步法」上篇用四步从业务里挖出真场景并算清商业账","url":find,"source":"InfoQ 中文",
   "summary":"作者称三年多跑了上百家企业，发现推进 AI 最常见的问题是两头脱节：老板想看账本，员工在聊工具；课程听完，回到工位仍手工核对 Excel、逐条催缺料单。文章上篇先说明为什么多数人买了桌面智能体仍只当聊天框使用，再拆解七步法的前四步（场景挖掘），要求在落地第一天就把真实场景找出来并把收益算清；下篇将讲需求澄清与工作台搭建。内容偏方法论与培训经验，案例细节有限。"}
 ]),
 cat("💡 观点与好文",[
  {"title":"2026 FDE 应用现状与人才培养实践：AI 不缺 Demo，缺把 Demo 送进生产的人","url":fdeall,"source":"InfoQ 中文",
   "summary":"文章围绕前沿部署工程师（FDE）这一角色，讨论企业 AI 落地的瓶颈已从做出 Demo 转为把 Demo 送进生产，并介绍相应的人才培养实践。内容偏行业观察。"}]),
]}],
"flash":[
 {"title":"Simon Willison：Datasette 插件的构建与发布流程（Datasette Advent Day 25），用 cookiecutter、GitHub Actions 与 Claude Code","url":byt("simonwillison.net/2026/Dec/25/building-datasette-plugins")},
 {"title":"Ask HN：Anthropic 会用已选择退出训练的 Claude 轨迹来构建 RL 环境吗？（244 分，165 评论，仅为社区提问）","url":byt("item?id=51050528")},
 {"title":"量子位：腾讯云 AI 网关新版本，把模型、MCP、Agent 三类网关合一","url":byt("519436")},
 {"title":"CNCF：How OpenTelemetry context survives a message broker","url":byt("when-opentelemetry-context-survives")}],
"footer":"由 Hermes 自动汇编 · 每日 08:30 更新"}
n=0
for s_ in b['sections']:
  for c in s_['categories']:
    for it in c['items']:
      assert it['title'] and it['summary'];n+=1
      it.setdefault('detail',D("见摘要。","见摘要。","偏资讯/观点，了解即可。"))
for h in b['highlights']:assert h['title'] and h['summary'] and h['detail'] and h['note']
print('items',n)
json.dump(b,open('briefing.json','w'),ensure_ascii=False,indent=1)
