import json, os, sys
os.chdir(os.path.dirname(os.path.abspath(__file__)))

proc = json.load(open('processed.json', encoding='utf-8'))
P = {it['url']: it for it in proc}
def U(frag):
    """return the ORIGINAL url from processed.json whose url starts with/contains frag"""
    hits = [u for u in P if frag in u]
    if len(hits) != 1:
        hits2 = [u for u in P if frag.split('?')[0] in u]
        if len(hits2) != 1:
            raise SystemExit(f'URL resolve failed for {frag}: {hits}')
        hits = hits2
    return hits[0]

EMOJI = {
 '🧠 模型与研究':'🧠','🧩 Agent & Skill':'🧩','🧭 Agent 工具链':'🧭','🏖️ 沙箱与运行时':'🏖️',
 '🛠️ AI 工程落地':'🛠️','📜 平台政策与风控':'📜','📊 产品与商业':'📊','💡 观点与好文':'💡',
 '🛡️ 安全与治理':'🛡️','🤖☸️ K8s × AI':'🤖☸️','☸️ K8s 核心技术':'☸️','☁️ 云原生周边':'☁️',
 '👥 社区与项目':'👥','🌩️ 公有云动态':'🌩️',
}

def D(a,b,c):
    return [{'key':'能做什么','value':a},{'key':'解决什么痛点','value':b},{'key':'值不值得','value':c}]

H = []

H.append({
 'title':'DigitalOcean MicroVM 正式可用：Firecracker 一会话一内核，空闲毫秒级暂停且不计费',
 'url':U('www.infoq.cn/article/qDA1wQ4PuCjesyjQjSKq'),
 'tag':'沙箱运行时','source':'InfoQ中国','oss':False,
 'summary':'DigitalOcean 把 8 月预览的 MicroVM 转成正式可用：基于 Firecracker 做硬件虚拟化，每个 agent 会话跑在自己的内核上，定位是 AI 编码 agent 的执行环境、不可信代码沙箱、评测与强化学习环境、CI runner、PR 预览环境。智能体进入空闲（比如等人审批）时虚拟机自动暂停并保留状态，恢复是毫秒级，暂停期间不计计算费用。凭据用零信任方式注入——API key 走网络路径直接下发，不出现在虚拟机里，跑在里面的不可信代码拿不到。另外支持检查点复用预配好的环境、工作流失败自动恢复并带防无限重启的护栏、私有网络与带鉴权的访问，一条 doctl compute microvm create 加 --oci-ref/--cpu/--memory 即可起会话。官方把它与 AWS Lambda MicroVM、Google Agent Compute Engine、Cloudflare Sandboxes 放在同一类。',
 'note':'要点：GA 同时是 DigitalOcean 托管 agent（Harness Runtime + Action Gateway）的底层；暂停与恢复均为毫秒级；凭据经网络路径注入、不暴露给 VM；支持 checkpoint 与失败工作流自动恢复+防重启循环护栏；doctl / 控制台 / API 三种入口。',
 'detail':D(
  'Firecracker microVM、每会话独立内核；ms 级 pause/resume 保留内存状态；暂停零计费；零信任凭证注入（key 不进 VM）；checkpoint 复刻预配环境；失败工作流自动恢复 + 防无限重启护栏；私有网络与鉴权访问；doctl/控制台/API 三种入口。',
  '常驻沙箱为等人工审批付整段机器钱；多租户跑不可信代码要内核级隔离而不是容器命名空间；API key 落进沙箱会被 prompt 注入捞走。',
  '直接对标他在评估的 Daytona 常驻沙箱浪费：托管版把「空闲挂起 + 会话级隔离 + 凭证不进沙箱」做成了产品。限制是绑 DO 云、区域与配额有限，冷启动与暂停延迟要自己实测；自建等价方案（Firecracker + snapshot）工程量不小。'),
})

H.append({
 'title':'Mazda 让 Astra 在 Codex 里改整车气动：16 个 agent 分 4 队并行，24 小时试几十版型面',
 'url':U('openai.com/index/mazda-openai-automotive-design-astra'),
 'tag':'案例','source':'OpenAI News','oss':False,
 'summary':'OpenAI 的 forward deployed engineers 与 Mazda 碰撞安全、空气动力学团队一起做事：先把 Mazda 的设计与仿真规范写进 Codex skills，Astra 再用这些 skills 在 Siemens NX 里自主改 crash can 形状、用 HyperMesh 划网格、跑碰撞仿真，并根据零件褶皱方式决定下一轮改哪里；几十轮后找到的造型在仿真里吸能接近原来的 2 倍、重量更轻、传给车身的峰值力不变。前脸 face upper 板在约 24 小时里试了几十种形状，局部总压损失比量产件低 12.8%；但同一改动用 STAR-CCM+ 做整车复算时总阻力反而上升——鼻部气流能量更高，绕到车尾扰乱了尾流。于是改法变成 4 支队伍 × 4 个 agent 并行优化整车，每队由 lead agent 带 3 个各管一块区域，通过共享留言板交换设计与结果，安装点固定、形面伸出范围这类约束写死在任务里。',
 'note':'要点：crash can 在仿真中吸能约 2×、更轻、同峰值力；face upper 24 小时数十版、局部压损 -12.8%；整车 STAR-CCM+ 复算发现总阻力反升，促成 16 agent 分片并行；agent 由内部 OpenAI 模型驱动，工具是 NX / HyperMesh / OpenFOAM / STAR-CCM+。',
 'detail':D(
  '把工程规范写成 Codex skills，让 agent 自主操作 CAD/网格/求解器（NX、HyperMesh、OpenFOAM、STAR-CCM+）并读仿真结果迭代；16 个 agent 分 4 队、lead 协调、共享留言板汇总发现；约束（固定安装点、限制形面范围）写进任务。',
  '单点最优会骗人：前脸改好、整车尾流变差；靠人肉跑几十版仿真要几天到几周，探索空间被预算卡死。',
  '可照抄的是「规范→skill→agent 自己跑工具链→按结果迭代」的闭环，以及分片 agent + 共享黑板这种编排；门槛在必须有可脚本化的仿真工具与量化目标函数，模型只是执行者。'),
})

SECTIONS = []

def sec(label):
    return {'label':label,'categories':[]}
def cat(label, items):
    return {'label':label,'title':label,'emoji':EMOJI[label],'items':items}

ai = sec('🤖 AI 板块')

ai['categories'].append(cat('🧠 模型与研究', [
 {
  'title':'QScientist：agent 4 小时搜出部署专用量化方案，H200+vLLM 上比 NVFP4 快 1.23×',
  'url':U('huggingface.co/papers/2612.12957'),'tag':'论文','source':'HuggingFace Papers','oss':False,
  'summary':'论文提出 QScientist，第一个全自动 agentic 框架：不预设某一种量化方法，而是针对手头这套「模型 + GPU」组合去搜新的量化方案，并同步协同设计底层 kernel 去吃硬件原语（如 NVFP4）。无需人工介入即在不同下游 benchmark 上越过现有 SoTA 量化方法的 Pareto 前沿；一次 4 小时探索里，在 RTX PRO 6000 上同等精度下比 MACaQ 快 1.26×，在 vLLM 服务的 H200 上比 NVIDIA NVFP4 快 1.23×。作者认为这体现了 agent 优化 LLM 服务这类关键基础设施组件的空间。',
  'detail':D('agent 自动搜索量化 scheme 并协同生成/修改 GPU kernel；按部署（GPU 型号 + serving 栈）定制；4 小时出结果，跨 GPU-模型对都能找到新策略。',
             '人工通常只提一种量化方法再强行证明它在所有组合上最优，忽略部署差异；手工做量化-kernel 协同设计成本极高。',
             '跟他自建推理服务的成本直接相关——量化收益本来就部署相关。门槛是要有 agent 可调用的编译与评测闭环，论文未给工程化开源路径。'),
 },
 {
  'title':'Ascend-H3：MiniMax-H3 搬上昇腾 910B，VSA kernel 重排后 345 帧视频快 66×',
  'url':U('huggingface.co/papers/2612.09934'),'tag':'论文','source':'HuggingFace Papers','oss':False,
  'summary':'论文给 MiniMax-H3 做了一套昇腾 NPU 全栈加速：VSA（视频稀疏注意力）原本按 GPU 的 tiling 切块，在昇腾上造成 KV 访问分散、tile 碎片化、Cube 利用率低，作者改成按组处理选中的 KV 块并把碎片打包成适配 Cube 的稠密 tile；生成侧指出粗到细的取舍（精修过头会破坏构图），改用跨分辨率分布匹配蒸馏 + Bezier 式精修；再叠设备数感知的通信调度、层剪枝、量化与 AdaLN 预计算。单张 Ascend 910B 上，124 帧与 345 帧视频相对原 MiniMax-H3 分别快 24.7× 与 66.3×，同一套方案还能跑在华为手机 NPU 上。',
  'detail':D('针对昇腾 Cube 重写稀疏注意力 kernel（KV 块分组 + 稠密 tile 打包）；粗布局蒸馏 + Bezier 精修；通信调度、层剪枝、量化、AdaLN 预计算。',
             'GPU 侧 kernel 的假设搬到 NPU 直接失效（分散访问 + 碎片 tile）；视频生成在国产卡上算力与带宽双紧。',
             '若公司有昇腾资源或要评估国产卡跑多模态，这是少见的「全栈改写 + 真实倍数」参考；限制是单卡 910B 结果、代码未开源、换成 H3 之外的模型未必能平移。'),
 },
]))

ai['categories'].append(cat('🧩 Agent & Skill', [
 {
  'title':'SkillOpt-GDP：没有标准答案也能让 agent 自己长技能，GDPval 得分 +5.0 且能迁移',
  'url':U('arxiv.org/abs/2612.13587'),'tag':'论文','source':'arXiv cs.AI','oss':False,
  'summary':'论文把 SkillOpt 改造成全 reference-free 的 SkillOpt-GDP：不依赖外部 verifier、评分表或标准答案，让 LLM 自己批评轨迹、生成技能、再验证候选更新该不该保留。在 GDPval 上加权 rubric 分最多提升 5.0 绝对分，学到的技能迁移到没见过的 JobBench 任务上还能再涨 4.3。作者另建 GDPJudgeBench 做诊断，结论是「批评质量决定技能更新有没有用，验证环节决定更新能不能被正确保留」，并把 LLM 自验证点名为规模化自我进化的瓶颈。',
  'detail':D('轨迹批评 → 技能生成 → 更新验证的闭环，全程不依赖 ground truth；跨任务迁移；配诊断基准 GDPJudgeBench。',
             '真实专业任务的成功是定性的、隐式的，没法用测试判对错，而现有技能进化方法都假设有 verifier。',
             '和他的 skill 实践正面对话：把「人工 review 一条 skill」拆成可评估的自我批评 + 验证两段。限制是自验证仍是瓶颈，别指望无人值守自动长技能。'),
 },
 {
  'title':'AWS Context 正式可用：把数据字典做成 agent 可查的图谱，BBVA 违约评估 54%→89%',
  'url':U('www.infoq.cn/article/zcQEV2AMxuQefvR7BEdX'),'tag':'产品','source':'InfoQ中国','oss':False,
  'summary':'AWS Context 正式可用，为企业数据建一张共享上下文图谱，描绘业务术语、计算逻辑与策略之间的关联，agent 通过 MCP 工具查询而不是把它们塞进 prompt。返回结果继承调用者的 IAM 权限，每条回答可溯源；对符合条件的 Aurora / RDS / DynamoDB / Athena，存图谱不额外收费。官方称内部版本已跑一年多、覆盖 900 多万节点、每天数百万次查询，内部测试中 agent 找对仪表盘的频率提升 40%；BBVA 在违约风险评估场景从用原始数据的 54% 正确率提到 89%，修正后到 97%；3M 预览版里销售订单核心问题准确率翻倍。预览中的 Ontologies 可导入已达成共识的定义，Snowflake 与 Databricks 目录也能接同一张图谱。',
  'detail':D('数据字典/查询示例/检索指令变成图谱，agent 走 MCP 检索；IAM 继承 + 回答溯源；Ontologies 导入；自动发现 AWS 服务元数据与 Glue 血缘。',
             'agent 失败多是上下文问题而非模型问题；加长 prompt 与手写 skill 补不上「这个字段什么意思、口径从哪来」。',
             '他做金融量化数据平台，「字段含义 + 口径 + 权限」正是最难讲清的部分；值得关注的是把权限与溯源做进图谱这条路。限制是绑定 AWS 服务与三个区域（弗吉尼亚/俄勒冈/爱尔兰）。'),
 },
]))

ai['categories'].append(cat('🧭 Agent 工具链', [
 {
  'title':'Claude Code v2.1.341：给企业网关加 customHeadersHelper，压缩改成直接写摘要',
  'url':U('github.com/anthropics/claude-code/releases/tag/v2.1.341'),'tag':'release','source':'GitHub Releases','oss':True,
  'summary':'新增 customHeadersHelper 设置：给一条命令，由它往模型请求上加 HTTP header，供需要短期 token 的网关使用。压缩链路提速——/compact、auto-compact、/rewind 直接写摘要、不再先起草。修了一批长期问题：反复编辑大文件时内存涨 1 GB 以上、图片被从对话里丢掉、远程 MCP 多会话后要求重新登录、后台会话重启后重复首个 prompt 或工具调用、macOS 登出后后台会话丢网络与登录。受管侧也改了：MDM 与 managed-settings.json 的规则在服务端设置无效时不再被整体忽略，并可配 sandbox.failIfUnavailable 直接挡住启动。',
  'detail':D('customHeadersHelper 注入短期 token；压缩直写；后台会话/定时任务/子 agent 消息修复；managed-settings 与 MDM 优先级修正；sandbox.failIfUnavailable 阻断不可用沙箱下的启动。',
             '企业网关接 Claude Code 时常遇到 token 过期；长会话压缩慢、内存爆；受管终端里策略被静默忽略。',
             '他给公司搭 AI-native 基础设施，「塞进企业网关 + 受管终端」这条是直接钩子；升级注意 2.1.340 引入的 Vertex 凭据回归已在本版修掉。'),
 },
 {
  'title':'Orca v1.4.302：聊到一半换 agent，终端撞额度后自动切账号接着跑',
  'url':U('github.com/stablyai/orca/releases/tag/v1.4.302'),'tag':'release','source':'GitHub Releases','oss':True,
  'summary':'把「换 agent」做成聊天内动作：composer 的 agent 选择器能把当前会话切到另一个已安装的 agent，若对方还在回话则排队，队列卡片标明将交给谁，审批设置跟着带过去，远程主机版本太老跑不了的 agent 会留在列表里提示升级。终端侧加自动换账号：Claude 终端或 terminal worker 撞到用量上限后几秒内发起切换并在新账号上从断点继续，空闲终端原地迁移、忙碌的等这一轮结束再走，下一个账号若未登录会继续往后切。另有远程主机 MCP 登录改走浏览器、bot 侧边聊天闲置 7 天自动关闭（历史保留）、设置里显示聊天历史占用并在超过 5 GB 时建议清理。',
  'detail':D('会话内跨 agent 切换并保留审批设置与排队；终端/worker 触额度自动换账号续跑；远程 MCP 浏览器登录；bot 侧聊自动回收；工作区清理连带删已合并分支。',
             '额度打满要手工换账号再把上下文搬过去；一个任务被绑死在一个 agent 上，想换模型得重开会话。',
             '多账号 + 多 agent 并行跑活的场景里是刚需功能，也说明「账号池 + 自动切换」正变成 ADE 标配。但要注意与厂商政策冲突：消费订阅路由给第三方在 Anthropic 12-08 AUP 里是明确禁止的，自动切换放大了这类风险。'),
 },
 {
  'title':'Codex 0.175.0：codex exec --cloud 从脚本跑云端任务、流式返回 JSON',
  'url':U('github.com/openai/codex/releases/tag/rust-v0.175.0'),'tag':'release','source':'GitHub Releases','oss':True,
  'summary':'新增 codex exec --cloud：可从脚本发起 Cloud 任务、恢复已有 Cloud 线程并流式输出 JSON，这让 Codex 能进 CI 或自建调度。 /diff 现在覆盖整个 worktree 的 staged/unstaged/untracked（在子目录里执行也对），/status 显示自定义 model provider 上报的速率限额，Agent Plugins 可在 plugin.json 里声明 hooks 并走既有的审批流。破坏性变更有两条：-c/--config 被废弃且只留 legacy 配置键，旧的 codex cloud 与 codex apply 命令被删除（改用 codex exec --cloud）。',
  'detail':D('脚本化云端任务 + 线程恢复 + JSON 流；worktree 级 diff；provider 限额透出；插件 hooks 声明。',
             '想把 Codex 塞进 CI/定时任务只能靠交互壳；配置写法太自由导致迁移困难。',
             '对上他「用 skill/agent 做工程实践」的路子——任务可脚本化后能接 GH Actions 或自建编排；升级前先改掉依赖 -c 的脚本。'),
 },
 {
  'title':'OpenCode v2.5.0：远程 MCP 全局共用一条连接，plugin.use 按 npm 实装包校验',
  'url':U('github.com/anomalyco/opencode/releases/tag/v2.5.0'),'tag':'release','source':'GitHub Releases','oss':True,
  'summary':'远程 MCP server 改为跨所有打开的目录共用一条连接（此前每目录一条，目录多时能堆到上百条），可用 pool:false 退回旧行为；Copilot Auto 分出 Efficiency / Balance / Intelligence 三档，并支持用 COPILOT_GITHUB_TOKEN 加载模型列表；Desktop 首页搜索从「最近会话」扩到全服务器的标题搜索。升级要注意 plugin.use 策略收紧：按 npm 实际安装的内容校验，Git 或 URL 来源的插件必须精确 allow（github:acme/plugin、git+https://…），通配符不再匹配这类来源，别名按真实包名判断，只要存在 deny 就拦掉 npm 解析不了的 spec。v2.5.1 又补上把 Claude Agent 的 plan 限额当 quota error 报出并带重置时间，不再无脑重试。',
  'detail':D('MCP 连接池（按 2026-07-28 协议跨目录复用）；Copilot Auto 三档；全服务器会话搜索；插件策略按实际安装包校验。',
             '多 worktree 打开时 MCP 连接把服务端和本地都打满；插件白名单可被别名或 Git 来源绕过。',
             '同时开多个 worktree 的 opencode 用户直接受益；对企业内分发插件的人来说，收紧后的 allow 规则要重写一轮。'),
 },
]))

ai['categories'].append(cat('🏖️ 沙箱与运行时', [
 {
  'title':'Cloudflare 开源 Kitesurf：跑在 Workers 上的 agent 浏览器引擎，每页一个 Dynamic Worker',
  'url':U('www.infoq.cn/article/X9zGk2th5TVrLs90qAMN'),'tag':'开源','source':'InfoQ中国','oss':True,
  'summary':'Cloudflare 以 Apache 2.0 开源了 8 月发布的 Kitesurf：它不做 Chromium 容器，而是跑在 Workers 上，对外暴露 Chrome DevTools Protocol。收到 Page.navigate 后为 PageScript 起一个独立隔离沙箱，Blitz 负责 HTML 解析、DOM、布局与绘制，Stylo 做 CSS 级联，Boa 跑 JavaScript，Rust 核心编译成 WebAssembly 管布局渲染与 JS 执行，Linebender 处理文本与 2D，Krilla 出 PDF；收到 Page.startScreencast 时 PageRenderer 把每帧光栅化成 JPEG 回传。本地 Wrangler 在 8787 暴露 CDP，未改过的 Puppeteer 客户端可直接 connect；部署到 Cloudflare 需要 Workers 付费套餐，因为每个页面占一个 Dynamic Worker，README 明确说引擎本身不带鉴权、不要裸部署。',
  'detail':D('轻量 agent 浏览器，CDP 兼容、Puppeteer 直连；每页独立 Dynamic Worker 隔离；WASM Rust 核心；可用 Wrangler 自托管，可改源码。',
             'Chromium 容器占 CPU/内存、起容器慢；agent 抓取页面既要隔离又要可观测。',
             '对他关心的「agent 执行环境隔离 + 成本」是第三条路——不是 microVM 也不是容器。限制是 Web 标准覆盖与渲染保真度仍在补、生产用要自己加鉴权，且绑定 Workers 付费套餐。'),
 },
]))

ai['categories'].append(cat('🛠️ AI 工程落地', [
 {
  'title':'Perplexity 的 Codex 用法：工程师从 Slack 和手机上触发，让 agent 直接吐 PR',
  'url':U('openai.com/business/customer-stories/perplexity-builds-and-secures-codex'),'tag':'案例','source':'OpenAI News','oss':False,
  'summary':'OpenAI 的客户故事披露 Perplexity 的工程实践：写码与测试、review、连 PR 的安全影响分析在内，整个软件开发生命周期都交给 Codex 与 GPT-6 Astra；Codex 主要跑在一批远程开发实例上，工程师在手机上、甚至直接在 Slack 里触发任务，由 Codex 产出 PR。面向用户的 Computer 平台在 GPT-6 Astra 与 GPT-6 Sol 之间按任务难度选模型，Ultrafast 模式服务金融、法律等对时延敏感的流程。安全团队用 Cyber 模型与 Daybreak 平台做产品与基础设施的交叉审查——单个系统看不出问题，几个系统放在一起才暴露。',
  'detail':D('Codex 跑在远程开发机池上，多入口（手机 / Slack）触发、直出 PR；按任务难度自动选模型；Daybreak 做跨系统安全审查。',
             '工程师被绑在本机环境；只看单个系统会漏掉跨系统的安全关联。',
             '可抄的是「远程 agent 池 + 聊天入口触发 + PR 作为交付物」这条链路，门槛是要有可复现的远程开发镜像与 review 规范；Daybreak 属商业平台，自建需要等价工具链。'),
 },
]))

ai['categories'].append(cat('📊 产品与商业', [
 {
  'title':'OpenAI 首次按真实请求算账：中位查询 0.33 Wh、数据中心耗水 0.002 mL',
  'url':U('openai.com/index/how-much-water-and-electricity-does-ai-use'),'tag':'数据','source':'OpenAI News','oss':False,
  'summary':'OpenAI 用 2026 年 7 月的真实请求与数据中心记录做了首个同时统计「数据中心用水」与「发电用水」的行业测算：ChatGPT / Codex 单次查询（含多步、联网、图片、音频与制冷）耗电中位 0.33 Wh、平均 2.9 Wh、P90 2.7 Wh；数据中心耗水中位 0.002 mL（芝麻大小一滴）、平均 0.97 mL；发电侧用水（仅美国站点）中位 0.91 mL、平均 11 mL；排放中位 0.15 g CO₂e。均值远高于中位，是因为少数长任务（如让 Codex 从实验数据挑候选药物）耗能远超典型查询。按体积折算，半升水约等于 25 万次中位查询。',
  'detail':D('给出 median/average/P90 三档口径，区分机房直接用水与发电用水，按真实请求而非假设测算，并说明各研究的口径差异来源。',
             '外界估算从「一瓶水一封邮件」到「五滴水」差三个数量级，口径不一无法比较，直接导致容量与环评讨论失焦。',
             '做机房容量与 PUE/水冷选型时可当量级参照；注意样本仅美国站点、均值被长任务拉高，别当中位数用。'),
 },
]))

ai['categories'].append(cat('💡 观点与好文', [
 {
  'title':'LLM 生成 UI 的「异味」清单：全大写小标题、弯曲上边框卡片、把隐私话术写进文案',
  'url':U('simonwillison.net/2026/Dec/7/llm-ui-smells'),'tag':'观点','source':'Simon Willison','oss':False,
  'summary':'Simon Willison 转发 Taylor Finley 整理的 LLM UI「异味」Gist：等宽字体的全大写小标题、卡片顶部那条彩色弯曲边（fingernail card）、把「所有文件都在你的浏览器本地处理」这类上下文泄露写进任何带文件选择器的页面、以及「每个界面都像一个不自信的创业公司落地页」的表演式文案。这个 Gist 被设计成能直接粘给 agent 跑一次审计，Simon 在自己的项目上试了一遍，确实揪出一处他没清掉的痕迹。',
  'detail':D('一份可粘给 agent 执行的 UI 审计清单，列出模型在界面设计上反复出现的固定套路，便于机器化排查。',
             '模型生成的界面靠模式复制，很快会出现跨项目雷同的「AI 味」，人工逐页 review 又慢。',
             '他正在做 AI-native 工具与内部页面，这份清单可以直接当 skill 里的一个 audit pass；局限是只覆盖视觉与文案层面，不涉及交互逻辑。'),
 },
]))

ai['categories'].append(cat('🛡️ 安全与治理', [
 {
  'title':'Anthropic 与 OpenAI 联合披露：测试未发布模型时发现互联网在用密码学的数学弱点',
  'url':U('www.anthropic.com/news/joint-statement-cryptography'),'tag':'安全','source':'Anthropic News','oss':False,
  'summary':'两家 12 月 5 日的联合声明称，在测试未发布模型时各自独立发现了保护互联网的部分密码学存在弱点——弱点在底层数学里、一直存在，不影响 NIST 后量子标准，也不是对公众的即时威胁。两家已向美国政府报告并配合商定披露范围与时间，政府 12 月 2 日的公告引用了这些发现。两家表示正把自身系统的 PQC 迁移从「几年后」提前到 2027 年上半年、关键系统更早；对发现方法与精确时间线不予公开，收紧最 capable 模型的安全与访问，并加强对商用与内部模型的护栏，防止它们帮助开发针对广泛使用密码学的新攻击——这也是 12 月 8 日 AUP 新增「禁止研发密码学攻击」条款的背景。',
  'detail':D('官方确认模型在密码分析上出现实质进展（发现既有数学弱点）；限制访问与披露范围；收紧模型护栏；把自身 PQC 迁移加速到 2027 H1。',
             'PQC 迁移窗口被 AI 自身能力压缩，「以后再换」的节奏不再成立；模型能力评估里缺密码学这一项。',
             '金融行业密钥体系迟早要过 PQC 评估，这条把时间表从远期拉到两年内；也说明评估模型时该单列「密码分析能力」而不是只看通用 benchmark。'),
 },
]))

SECTIONS.append(ai)

infra = sec('☸️ 基础设施板块')
infra['categories'].append(cat('🤖☸️ K8s × AI', [
 {
  'title':'KServe v0.22.0-rc1：SGLang 成为可选 LLM 运行时，InferenceService 自动注入 OTEL',
  'url':U('github.com/kserve/kserve/releases/tag/v0.22.0-rc1'),'tag':'release','source':'GitHub Releases','oss':True,
  'summary':'rc1 把 SGLang 加为 vLLM 之外的另一套 LLM 推理运行时；helm 暴露 enableOciModelSupport 与 ociModelMode，模型可直接从 OCI 仓库取；llmisvc 注入 --root-path，让 vLLM 的 /docs 能穿过网关访问；InferenceService 自动注入 OTEL 环境变量；kernelcache 增加 cert-mode 镜像签名与按 GPU flavor 的多架构镜像。修复项包括 HPA 按指标应用 scale target 边界、LoRA 的 PVC 适配器卷按 claim 合并、Deployment selector 误混 metadata label，以及升掉 starlette 表单解析 DoS、aiohttp 与 pytest 的 CVE。',
  'detail':D('SGLang 运行时；OCI 模型分发；网关后 vLLM /docs 可用；OTEL 自动注入；cert-mode 镜像签名；HPA 与 LoRA 卷的修复。',
             '自建平台只有一个推理运行时可选；模型分发靠手工搬 PVC；网关后 API 文档路径失效。',
             '自建模型服务平台时值得跟的版本——SGLang 在长上下文与吞吐上和 vLLM 有差异，多一个可选运行时就是多一条退路；仍是 rc，等验收再上生产。'),
 },
 {
  'title':'Dynamo v1.7.1：滚动更新不再提前掐掉老 prefill，S3 下载 LoRA 可用私有 CA',
  'url':U('github.com/ai-dynamo/dynamo/releases/tag/v1.7.1'),'tag':'release','source':'GitHub Releases','oss':True,
  'summary':'补丁版：operator 在滚动更新时保留旧 prefill worker 直到新一代能服务，避免更新过程中提前掉 prefill 容量；前端在跟踪 in-flight 请求时保留 body 长度与 trailer，超大音频上传现在返回可读的 HTTP 413 而不是客户端 connection error；迁移指标改成只记录真实放行的重试一次；新增 DYN_LORA_S3_TLS_INSECURE 供私有 CA 或自签名的 S3 兼容端点下载 LoRA（默认仍校验证书，关闭会打警告，仅限可信内网）；企业镜像切到 20261201 认证的 NIM vLLM 基础镜像（vLLM 0.33.0）。',
  'detail':D('滚动更新保留旧 prefill；超大请求返回 413；迁移指标口径修正；LoRA 下载的 S3 TLS 开关；企业基础镜像对齐。',
             'disaggregated prefill/decode 下更新会掉一段 prefill 容量；内网 S3 自签证书导致 LoRA 拉不下来；上传超限只报 connection error 难排障。',
             '跑 PD 分离的集群值得跟这一版，更新期间的容量毛刺是真痛点；LoRA 那条是内网对象存储的实用开关，但别在不可信网络关校验。'),
 },
]))
infra['categories'].append(cat('☸️ K8s 核心技术', [
 {
  'title':'K8s v1.37.4 / 1.36.8 / 1.35.12 同日补丁：四个 CVE，DRA admin access 抢设备修了',
  'url':U('github.com/kubernetes/kubernetes/releases/tag/v1.37.4'),'tag':'release','source':'GitHub Releases','oss':True,
  'summary':'三条维护线同日出补丁：依赖侧把 golang.org/x/net 升到 v0.62.0、x/text 升到 v0.43.0，修 CVE-2026-78663、CVE-2026-78661、CVE-2026-97045 等相关漏洞。核心修复是一个 1.34 引入的 DRA bug：带 admin access 的 ResourceClaim 会挡住同 Pod 里后面的普通 claim（两者都未分配时按 spec.resourceClaims 顺序，调度器为扩展资源创建的那个 claim 排最后）。另外 client-go 的 metadata client 现在拒绝不合法的 namespace/name path 段（与 dynamic client 对齐），kube-controller-manager 的 GC 不再跟随重定向，外部控制器注册的节点会先 reconcile 再做 Pod 准入，避免被误拒。',
  'detail':D('x/net 等多个 CVE 的依赖修复；DRA admin access 的分配顺序 bug；client-go metadata client 路径校验；GC 不跟重定向；外部注册节点的准入顺序。',
             'DRA 里用 admin access 做排障或共享 GPU 时，会把同 Pod 的正常 claim 卡住；依赖侧 CVE 需要升级才能消。',
             'DRA 那条跟他做 GPU 调度直接相关，若已在用 ResourceClaim 排障务必升级；补丁版本升级成本低，建议三个线都跟。'),
 },
 {
  'title':'Rook v1.21.4：一次修四个 GHSA 安全公告，keyring 与日志统一脱敏',
  'url':U('github.com/rook/rook/releases/tag/v1.21.4'),'tag':'release','source':'GitHub Releases','oss':True,
  'summary':'Ceph operator 的补丁版，一次修掉 GHSA-85f3-g2pw-w88j、GHSA-7q6w-64v8-h6wf、GHSA-qjqw-24x5-426q、GHSA-693r-hvj7-j627 四个安全公告。改动集中在权限与脱敏：OSD 与 lockbox keyring 收成仅 owner 可读、ceph-volume 日志与 lvm prepare 输出里的密钥打码、对象网关 ops-log sidecar 里的 query-string 认证信息脱敏、secret 写入改幂等、crash collector 的 mgr caps 限到 crash 命令。功能侧有 mon 在双栈与浮动地址下携带 msgr2 端口、pool 支持设置纠删码 technique、ServiceMonitor 允许自定义 relabel 与 scrape class。',
  'detail':D('四个 GHSA 修复；keyring 权限收紧；日志与 sidecar 的凭据脱敏；secret 写幂等；崩溃收集器权限最小化；纠删码 technique 与 ServiceMonitor relabel。',
             '存储层的日志与 CR 输出常年带着密钥，泄露面大；keyring 权限过宽让同 namespace 的工作负载有机可乘。',
             '跑 Ceph 的集群值得排期升级，重点在 keyring 与日志脱敏这两类修复；纠删码 technique 是可选项、不改默认行为。'),
 },
]))
SECTIONS.append(infra)

FLASH = [
 {'title':'Gemini CLI v0.73.0：IDE 命令路径在 cmd.exe 下加引号，MCP OAuth 校验来源一致性','url':U('github.com/google-gemini/gemini-cli/releases/tag/v0.73.0'),'source':'GitHub Releases'},
 {'title':'gVisor 20261207.2：把 master 上的补丁摘到 20261207 线','url':U('github.com/gvisor/gvisor/releases/tag/release-20261207.2'),'source':'GitHub Releases'},
]

brief = {
 'brand':'AI & 基础设施早报',
 'date_label':'2026 年 12 月 10 日 · 星期四',
 'kicker':'第 078 期 · 编辑手记',
 'issue':78,
 'hint':'👆 点击任意条目摘要区域，展开「值不值得深入」的判断',
 'footer':'由 Hermes 自动汇编 · 每日 08:30 更新',
 'lead':'今天两条线撞在一起：一边是 agent 执行环境终于开始按「会话」卖——DigitalOcean 的 Firecracker MicroVM 正式可用，空闲就挂起、不计费，凭据不进沙箱；另一边是把 agent 从玩具推到产品流程里的实证——Mazda 让 16 个 agent 分 4 队改整车气动，撞出单点最优反而整车变差这种真实教训。工具链侧同样密集：Orca 把「换 agent」和「撞额度自动切账号」做成聊天内动作，Claude Code 给受管网关加了自定义 header 命令，Codex 则把云端任务变成可脚本调用。',
 'highlights':H,
 'sections':SECTIONS,
 'flash':FLASH,
}

# ---- assertions ----
urls=[h['url'] for h in brief['highlights']]
for s in brief['sections']:
    for c in s['categories']:
        for it in c['items']: urls.append(it['url'])
for f in brief['flash']: urls.append(f['url'])
bad=[u for u in urls if u not in P]
assert not bad, f'foreign urls: {bad}'
for h in brief['highlights']:
    assert h.get('title') and h.get('summary') and h.get('note') and len(h['detail'])==3
for s in brief['sections']:
    for c in s['categories']:
        assert c.get('title') and c.get('emoji'), c
        for it in c['items']:
            assert it.get('title'), f'missing title in {c["title"]}'
            assert it.get('summary'), it.get('title')
            assert len(it.get('detail') or [])==3, it['title']

json.dump(brief, open('briefing.json','w',encoding='utf-8'), ensure_ascii=False, indent=1)
n_items=sum(len(c['items']) for s in brief['sections'] for c in s['categories'])
print('items:',n_items,'flash:',len(FLASH),'highlights:',len(H),'urls:',len(urls))
