import json
P=json.load(open('processed.json'))
def add(t,u_,s,cat):
    if not any(p['url']==u_ for p in P):
        P.append({"title":t,"url":u_,"summary":s,"published":"2026-12-24T00:00:00+00:00","source":"Releases","source_cat":"AI-官方","extra":{},"board":"AI 板块","category":cat,"oss":True,"hot_score":10,"is_hot":False})
ORCA="https://github.com/stablyai/orca/releases/tag/v1.4.322"
CC="https://github.com/anthropics/claude-code/releases/tag/v2.1.358"
add("Orca v1.4.322",ORCA,"Cross-window dragging, reopen closed chats","Agent 工具链")
add("Claude Code v2.1.358",CC,"Windows auto mode rm check","Agent 工具链")
json.dump(P,open('processed.json','w'),ensure_ascii=False,indent=1)
U={p['url'].split('?')[0]:p['url'] for p in P}
def u(x):
    assert x.split('?')[0] in U,x
    return U[x.split('?')[0]]
def D(a,b,c):return [{"key":"能做什么","value":a},{"key":"解决什么痛点","value":b},{"key":"值不值得","value":c}]
EM={"🧠 模型与研究":"🧠","🧩 Agent & Skill":"🧩","🧭 Agent 工具链":"🧭","🏖️ 沙箱与运行时":"🏖️","🛠️ AI 工程落地":"🛠️","💡 观点与好文":"💡","☸️ K8s 核心技术":"☸️"}
def cat(l,items):return {"label":l,"title":l,"emoji":EM[l],"items":items}
boris=u("https://www.qbitai.com/2026/12/519147.html")
aws=u("https://www.infoq.cn/article/gVI3R84XyoOflhtsJRkb")
b={"brand":"AI & 基础设施早报","date_label":"2026 年 12 月 24 日 · 星期四","issue":89,
"lead":"今天的主线是「agent 怎么跑得更放心」：Claude Code 作者 Boris Cherny 公开把 95% 的开发搬到云端 Project，亚马逊云科技开源 Agent Tokenomics 框架给多智能体设硬预算；Orca 发布 v1.4.322 支持跨窗口拖拽与重开已关闭聊天，Pydantic 的 Monty 把 AI 生成代码的沙箱启动压到 1 毫秒以内。",
"hint":"👆 点击任意条目摘要区域，展开「值不值得深入」的判断",
"highlights":[
{"title":"Claude Code 作者 Boris Cherny 公开新工作流：95% 任务在 Claude 桌面应用 Code 标签的云端 Project 中完成，不再本地多开终端","url":boris,"source":"量子位",
 "summary":"Boris Cherny 在 X 上发长帖，称他已基本不打开本地 CLI 终端。他在 Claude 桌面应用的 Code 标签里建 Project，约 95% 的工作都这样完成，每次只同时推进几个 Project，并直接交付宏大的系统级任务。接单后 Claude 自行编排 Subagents 拆解，只在真正需要人类拍板时才向上求助，其余约 5% 的零散任务在 Slack 里用 Tag 唤醒。他认为本地同一代码库开多份检出、在多个标签间切换解阻塞，会让人沦为上下文切换的协调者。",
 "detail":D("把开发入口从本地多终端 + git worktree 迁到云端 Project：一次给大任务，由 Subagents 自行编排，仅在卡点向人冒泡。","本地并行开多个会话时，人要不停切换并给模型解阻塞，吞吐受限于人的注意力。","值得对照自己的并行 agent 流程：结论来自本人自述，且依赖 Claude 桌面应用与云端能力；对于必须在内网或私有环境跑的代码仓库，迁移门槛要单独评估。"),
 "note":"据量子位转述 Boris Cherny 的 X 长文：以 Project 为单位推进任务，Claude 编排 Subagents，需要人类决策时才上报；其余约 5% 的任务通过 Slack Tag 触发。文中的 95% 为本人自述数据。"},
{"title":"亚马逊云科技开源 Agent Tokenomics Framework：用 EventBridge + DynamoDB 记录每轮 Token 成本，给 AgentCore 上的多智能体设硬预算","url":aws,"source":"InfoQ 中文",
 "summary":"该框架是一个参考实现，针对多智能体应用循环执行、反复调用工具和上下文膨胀导致的成本失控；账单数据可能延迟数小时，告警触发前费用可能已经花出去。示例应用是基于 Strands Agents SDK 的电商客服，用 Claude Sonnet 5.5 做编排智能体、Claude Haiku 5.5 做专用智能体；每轮结束向 Amazon EventBridge 发布含 Token 数、模型 ID 和美元成本的用量事件，由 Lambda 写入 DynamoDB。控制平面按智能体、用户、时间窗口展示开支，只读 Advisor 智能体回答成本问题。框架提供五种可用开关切换的优化模式：提示词缓存、滑动窗口与摘要式上下文管理、LLM 评判器路由简单提示词到低成本模型、系统提示词优化，以及 AgentCore Memory 基线。",
 "detail":D("把 agent 的 Token 成本变成实时用量事件流，并提供缓存、上下文管理、模型路由等五种可开关的优化模式与基准对比。","云账单延迟数小时，失控循环在告警前已烧掉预算。","值得借鉴「每轮上报用量事件 + 按 agent/用户/窗口聚合」的结构，思路不绑定 AWS；但示例强绑定 Bedrock AgentCore 与 Strands，需自行迁移。"),
 "note":"框架将应用平面与控制平面分离：应用平面发布含 Token 数、模型 ID、美元成本的用量事件，控制平面读取 DynamoDB 指标表展示开支；五种优化模式可通过功能开关切换，无须重新部署。"}],
"sections":[
{"label":"🤖 AI 板块","categories":[
 cat("🧭 Agent 工具链",[
  {"title":"Orca v1.4.322：跨窗口拖拽 bot/工作区/标签，⌘⇧T 重开已关闭聊天，支持与 Muse Code 对话","url":ORCA,"source":"Orca Releases","oss":True,
   "summary":"v1.4.322 允许把 bot、工作区、项目或标签拖进兼容的另一个 Orca 窗口，也可把文件拖出到其他应用。⌘⇧T（Windows/Linux 为 Ctrl+Shift+T）可恢复刚关闭的聊天，连同 pin 与标签颜色。聊天与 bot 现在可选 Muse Code，在 Orca 里查看其回复、工具调用和用量；设置中可开启提示建议，并选择发送快捷键为 Enter、Shift+Enter 或 ⌘/Ctrl+Enter。GitHub PR 旁新增 Approve 与 Review 入口，可直接评论或请求修改。同批 v1.4.320 还加入账号自动切换后继续被限额打断聊天（Beta）的能力。",
   "detail":D("多 agent 工作台新增跨窗口拖拽、重开聊天、接入 Muse Code 与 PR 评审入口。","多窗口、多 agent 并行时，误关聊天和在窗口间搬运工作的成本。","已在用 Orca 的值得升级；Muse Code 支持是否对你有用取决于是否使用该 agent。")},
  {"title":"Claude Code v2.1.358：Windows 下 auto mode 可检查 Git Bash 中目标未明写的 rm（如 cd out && rm -rf *）","url":CC,"source":"Claude Code Releases","oss":True,
   "summary":"此前该类命令在 Windows 的 Git Bash 里 auto mode 会询问或拒绝，现在会直接解析并检查 rm 的真实目标。同期 v2.1.355 至 v2.1.357 的发布说明只写了「Bug fixes and reliability improvements」。",
   "detail":D("让 auto mode 的删除命令检查覆盖通配符等目标未明写的场景。","危险删除命令的目标被 cd 与通配符隐藏时，权限判断不准。","仅 Windows 用户相关，变更很小，了解即可。")}]),
 cat("🏖️ 沙箱与运行时",[
  {"title":"pydantic/monty：Rust 写的 Python 沙箱，池中启动小于 1ms，对比沙箱服务约 1500ms；文件系统、环境变量、网络在沙箱内不存在","url":u("https://github.com/pydantic/monty"),"source":"GitHub Trending","oss":True,
   "summary":"Monty 为 LLM 生成的代码提供进程内沙箱，MIT 协议，可通过 Python、JS/TS、Rust 安装。官方称从运行中的池里新建沙箱不到 1ms（托管版 Agent Sandboxes 经网络约 20ms），而典型沙箱服务约 1500ms。沙箱内没有文件系统、环境变量和网络，只能通过传入的函数与挂载访问宿主，实现隔离是靠语言层面「默认什么都没有」而非容器。",
   "detail":D("以 Rust 实现的受限 Python 解释器，通过显式传入的函数和挂载与宿主交互，提供亚毫秒级启动。","容器或 microVM 沙箱启动与成本太重，不适合每次工具调用都新建沙箱。","值得评估：对 agent 写的小段 Python 计算/数据处理很合适；但它是受限 Python 子集而非完整环境，不能替代需要跑任意依赖和系统调用的场景（那仍需 gVisor/microVM）。")},
  {"title":"anthropics/sandbox-runtime（srt）：用 sandbox-exec / bubblewrap 加代理网络过滤，在 OS 层限制任意进程的文件与网络，无需容器","url":u("https://github.com/anthropics/sandbox-runtime"),"source":"GitHub Trending","oss":True,
   "summary":"srt 是为 Claude Code 开发并开源的轻量沙箱预览版，npm 全局安装，macOS 使用 sandbox-exec、Linux 使用 bubblewrap，网络则经代理按允许列表放行。示例里 curl anthropic.com 通过、curl example.com 被允许列表拦截，读取 ~/.ssh/id_rsa 返回 Operation not permitted。可用于约束 agent、本地 MCP server、bash 命令等任意进程。项目当前仍为 Beta 研究预览，API 与配置格式可能变化。",
   "detail":D("在不用容器的前提下，用原生 OS 隔离原语对进程做文件与网络访问限制。","本机跑 agent 或 MCP server 时，既要限制其读 SSH 密钥等敏感文件，又不想引入容器开销。","值得试用，尤其是在个人开发机上给 agent 加一层防护；限制是 Beta，且 OS 级沙箱的强度不及 gVisor/microVM 这类内核或虚拟化边界。")}]),
 cat("🛠️ AI 工程落地",[
  {"title":"头部公募基金投研培训：2 天 4 个模块，用 Agent Skill 让研究员日报每句话都连着证据","url":u("https://www.infoq.cn/article/TD1Ja5hxkUspAEWrRLIX"),"source":"InfoQ 中文",
   "summary":"管理规模过万亿的公募基金与极客时间企业版合作，让非技术背景的投研团队熟悉 Claude Code 等工具。训练按真实工作流展开：先写任务卡，再抽取证据，最后生成日报，形成「AI 抽证据、人下判断」的协作方式。要解决的核心矛盾是通用大模型会编数字、合规边界模糊、口径混用，而日报每一句都连着客户资金和基金经理判断。培训设计遵循战略导向、分层培养、实战驱动、内容前瞻四条原则，不同岗位分开交付。",
   "detail":D("用「任务卡 → 证据抽取 → 日报生成」的 Agent Skill 流程，让产出的每个结论都能回溯到证据。","金融场景最怕错数字、错口径、错出处，通用模型直接写日报风险高。","值得金融行业同行参考其流程设计；文章偏培训案例，缺少量化的效率指标。")},
  {"title":"上汽大众与浪潮信息在内网部署 ADAS 测试用例生成 Agent：原本团队一个多月的用例编写缩短到几天","url":u("https://www.qbitai.com/2026/12/519077.html"),"source":"量子位",
   "summary":"高阶智驾项目的几千条需求拆下来是上万条测试用例，人工平均一小时只能写五六条，团队要连续写 4 到 6 周，而整个测试周期只有 4 到 6 个月。例如需求里的「大雨不退出」需要翻气象国标，抠出毫米级降水量定义再写入用例表。现在企业内网的 Agent 系统自动生成用例，再由工程师审核，几天可完成，工程师把时间还给实车测试。",
   "detail":D("在内网部署测试用例生成 Agent，把需求拆解、跨领域查证和用例成稿交给 Agent，人负责审核。","大量重复文档工作挤占了实车验证时间。","工程化落地的好例子（有周期对比），但文章为厂商合作稿，准确率与审核比例未披露。")}]),
]}],
"flash":[
 {"title":"pingdotgg/t3code：从任意电脑或手机控制 Claude Code、Codex 等 agent 的开源项目","url":u("https://github.com/pingdotgg/t3code")},
 {"title":"Simon Willison 的 Datasette 圣诞日历 Day 23：Datasette Edit","url":u("https://simonwillison.net/2026/Dec/23/datasette-edit/")},
 {"title":"量子位：谷歌亲自复盘 Gemini 上桌之路","url":u("https://www.qbitai.com/2026/12/519214.html")},
 {"title":"CNCF：How to build your own DBaaS","url":u("https://www.cncf.io/blog/2026/12/24/how-to-build-your-own-dbaas/")}],
"footer":"由 Hermes 自动汇编 · 每日 08:30 更新"}
n=0
for s in b['sections']:
  for c in s['categories']:
    for it in c['items']:
      assert it['title'] and it['summary'] and it.get('detail');n+=1
for h in b['highlights']:assert h['title'] and h['summary'] and h['detail'] and h['note']
print('items',n)
json.dump(b,open('briefing.json','w'),ensure_ascii=False,indent=1)
