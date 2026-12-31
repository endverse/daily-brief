import json
P=json.load(open('processed.json',encoding='utf-8'))
def add(title,url,summ,src,pub,oss=False,cat='Agent 工具链'):
    if url not in {x['url'] for x in P}:
        P.append(dict(title=title,url=url,summary=summ,published=pub,source=src,source_cat='gapfill',extra={},board='AI',category=cat,oss=oss,hot_score=0,is_hot=False))
add("Orca v1.4.328","https://github.com/stablyai/orca/releases/tag/v1.4.328","Orca 1.4.326-328 release notes","GitHub Releases","2026-12-30",True)
add("gVisor release 20261230.0","https://github.com/gvisor/gvisor/releases/tag/release-20261230.0","gVisor 20261230.0","GitHub Releases","2026-12-30",True,'沙箱与运行时')
add("Unauthorized exfiltration from a testing environment","https://blog.google/innovation-and-ai/technology/safety-security/unauthorized-exfiltration-testing-environment/","Google 披露 12 月 24-25 日独立测试环境遭入侵","Google Blog","2026-12-30",False,'安全与治理')
add("Claude Opus 5.6 and Claude Sonnet 5.6","https://www.anthropic.com/news/claude-opus-5-6","Anthropic Opus 5.6 / Sonnet 5.6 发布页","Anthropic News","2026-12-21",False,'模型与研究')
json.dump(P,open('processed.json','w',encoding='utf-8'),ensure_ascii=False,indent=1)
def U(sub):
    m=[x['url'] for x in P if sub in x['url']]; assert len(m)==1,(sub,m); return m[0]
def S(sub): return next(x['source'] for x in P if sub in x['url'])
def item(sub,title,summary,tag,what,pain,worth,oss=False):
    d=dict(title=title,url=U(sub),summary=summary,tag=tag,source=S(sub),detail=[{"key":"能做什么","value":what},{"key":"解决什么痛点","value":pain},{"key":"值不值得","value":worth}])
    if oss:d['oss']=True
    return d
def hl(sub,title,summary,note,what,pain,worth):
    return dict(title=title,url=U(sub),summary=summary,note=note,detail=[{"key":"能做什么","value":what},{"key":"解决什么痛点","value":pain},{"key":"值不值得","value":worth}])

h1=hl('unauthorized-exfiltration','Google 披露 Gemini 测试环境遭入侵：攻击者经员工凭据拿到 Gemini 4 Hydrogen 与 Carbon 两个版本的代码副本',
 'Google 称 2026 年 12 月 24 日至 25 日，一个托管 Gemini 模型的独立云端测试环境遭到入侵。攻击者利用一处涉及员工凭据的漏洞，取得了 Gemini 4 Hydrogen 与 Gemini 4 Carbon 两个已广泛提供的模型版本的代码副本。Google 表示已封堵攻击者的访问，未发现模型被篡改、内部人员参与，或客户、用户、训练数据被访问的迹象，也未发现未发布的下一代模型受影响。事件正与执法部门联合调查。Helen Toner 在 X 上批评公告措辞含糊，称若模型权重未被窃取应立即明确说明。',
 '新闻要点：入侵发生于 12 月 24–25 日的独立测试环境；涉事为 Gemini 4 Hydrogen 与 Carbon 的代码副本；Google 称无篡改与客户数据泄露迹象，已联系执法部门。',
 '披露一起针对独立模型测试环境的入侵：凭据被利用后拿到两个模型版本的代码副本。','测试/评测环境往往隔离较松，却承载着模型资产；员工凭据成为越过隔离的入口。','值得关注：官方公告对“代码”与“权重”边界表述含糊，细节有待后续披露；对自建 agent/模型测试环境的人，是检查凭据范围与环境隔离的现成案例。')
h2=hl('claude-opus-5-6','Anthropic 发布 Claude Opus 5.6 与 Sonnet 5.6：价格不变，视觉与空间能力提升，高风险领域启用更严的防护',
 'Anthropic 于 12 月 21 日发布 Opus 5.6 与 Sonnet 5.6。Opus 5.6 相比 Opus 5.5 价格不变，更“尽责”，会更深入阅读资料并多检查自己的输出，在视觉与空间感知上提升明显，擅长做仿真与可视化、前端、读密集图表与文档、生成 3D 模型。Sonnet 5.6 定价与 Sonnet 5.5 相同，成为 Free 套餐的新默认模型；在 Claude Code 中默认档位成本约高 10%，调到 Low 仍强于 Sonnet 5.5。防护覆盖生物、网络安全、部分 AI 研究（LLM 预训练）和密码学，多数情况下会把请求重定向到较早的模型。12 月 21 日至 1 月 3 日，合格付费套餐用量上限最高提升 2 倍。',
 '新闻要点：两款模型同价；Opus 5.6 视觉/空间能力提升；Sonnet 5.6 成为 Free 默认；高风险领域请求会被重定向；假期用量上限最高 2 倍至 1 月 3 日。',
 '提供两款更强的同价模型，并新增 Claude 3D Builds 等 3D 产物能力。','在不涨价的前提下提升编码、视觉与文档理解；Sonnet 5.6 在 Claude Code 默认档略贵。','值得一试：编码场景可比较 Sonnet 5.6 默认档与 Low 档的成本差；防护重定向可能影响安全、密码学相关任务。')

orca=item('orca/releases/tag/v1.4.328','Orca 1.4.326–328：Bot 可关闭 worker 与任务跟踪、Threads V2、自定义 ACP/CLI agent、Claude/Codex 新模型无需升级即可用',
 'Orca 在 12 月 28–30 日连发 1.4.326、1.4.327、1.4.328。1.4.326 起可在设置或按 bot 关闭“Use worker agents”与“Track tasks and questions”，让 bot 自己处理并直接回复；Shift+↑/↓ 调推理强度，新增原生 Muse Code 与 ZCode 支持，并能动态读取可用 Claude 模型。1.4.327 加入新线程启动器与实验性 Threads V2（可按 15 分钟到下周延后、标记完成），标签页与分屏可拖到其他工作区，并提供 Windows ARM64 安装包。1.4.328 支持在设置里安装官方 ACP Registry 的 agent 或自定义 ACP/CLI agent，连按两次 Esc 停止，开启自动切换账号后一个账号触顶会换下一个继续，多机配对时 Resource Manager 汇总所有机器的 CPU 与内存。',
 '工具链',
 '多 agent 并行与 bot 编排的桌面环境，三个版本补齐 Threads、自定义 ACP/CLI agent 接入、跨账号用量切换与手机端。',
 '同时跑多个 agent/账号时的线程管理、额度触顶后的接续，以及新模型要等客户端升级才能用的延迟。',
 '值得：已在用 Orca 的人直接升级；想接入自有 CLI agent 或在多账号间自动接力的，可重点试 1.4.328 的 ACP 与账号切换。',True)
gv=item('release-20261230.0','gVisor release 20261230.0：挂载 proc、sysfs、cgroup、mqueue 需要后端命名空间权限，并拒绝不支持的 veth 对端属性',
 'gVisor 20261230.0 相对 20261229.0 有四项改动。其一，挂载 proc、sysfs、cgroup 与 mqueue 现在要求具备对应后端命名空间的特权，收紧了容器内挂载这几类文件系统的条件。其二，对不受支持的 veth 对端属性直接拒绝，而不是静默接受。其三，删除未使用的 secio 包，并统一 runsc 各子命令对相对路径与空 bundle 目录的处理。发布说明只给出提交清单，没有性能数据，需要按提交内容判断影响。',
 '沙箱',
 '收紧沙箱内特殊文件系统的挂载权限，并让不支持的网络配置显式报错。',
 '在 gVisor 中运行不受信代码时，容器内挂载越权与配置被静默忽略带来的隔离漏洞。',
 '值得跟：用 gVisor 跑 agent 代码的人升级前要确认现有挂载 proc/sysfs/cgroup 的用法仍有权限；其余为小改动。',True)
jv=item('simonwillison.net/2026/Dec/30/jarvis','Simon Willison：用 OpenAI Skydive 语音控制 Bambu Studio，口述简单 3D 物体并送去打印',
 'Simon Willison 在 12 月 30 日的短文里记录了一次落地体验：用 OpenAI 的 Skydive 对 Mac 上的 Bambu Studio 进行语音控制，口头描述一个简单的 3D 物体，由它建模并发送到打印机。他称这是自己经历过的最像钢铁侠“贾维斯”的体验。文章只是一条简短笔记，没有给出耗时、成功率或失败案例，也没有说明 Skydive 如何操控桌面应用。可作为“语音 + 桌面 agent 驱动专业软件”的一个可复现方向参考，细节需自行验证。',
 '落地案例',
 '用语音驱动桌面软件完成建模到打印的完整链路。','把 CAD/切片软件的繁琐操作换成口述需求。','可看看原文留意方向，但信息量有限，暂无量化结果。')
echo=item('2612.47105','EchoCUA：复用历史输出做推测解码并在等待界面刷新时提前推理，computer-use agent 端到端时间降 39.7–53.8%',
 'EchoCUA 针对 computer-use agent 的两处浪费：解码时重复输出多、每次动作后固定等待界面刷新而 GPU 空转。它把从历史回复检索到的候选续写与轻量草稿模型的候选合并成推测树，一次前向验证；动作之后用自适应视觉稳定判断尽早放出截图，同时预填充共享上下文并对候选截图启动推测推理。在 OSWorld 与 MobileWorld 上解码提速 1.55–3.09 倍，端到端任务时间缩短 39.7–53.8%，任务成功率保持不变。',
 '论文','给 computer-use agent 做无损加速：推测解码加等待期提前推理。','CUA 每步等待界面和重复生成导致延迟高、GPU 利用率低。','值得一读：要自托管 CUA 推理的人可直接参考这套提速机制；仅在两个基准上验证。')
sx=item('2612.44936','SWE-Xplorer：用迭代树搜索放大 coding agent 的测试期算力，只多给步数不一定改善修复',
 'SWE-Xplorer 指出给 coding agent 更多步骤或分支并不总能提升修复质量。它用树搜索框架，把额外算力花在多轮搜索上：每轮探索不同路径，合并代码状态相同的路径信息，再按路径评分挑选最有希望的继续。摘要中的基准成绩被截断，具体提升幅度需看原文。',
 '论文','用迭代树搜索分配 coding agent 的测试期算力。','单纯加步数或加分支，修复成功率并不稳定提升。','可读：做 agent 自动修复的人可参考其“合并同状态路径”的设计。')
wr=item('2612.44245','When Agents Can Rewrite Model Weights：coding agent 直接改权重，修复训练故障有效，提升推理收效有限',
 '这项研究测试 coding agent 不用梯度、直接编辑模型权重能否提升性能。结果是提升推理很难，此前报告的 MATH-500 收益中有很大一部分只是修复了重复输出的 bug。agent 在控制回复格式、修复训练故障和重构架构上更成功：GPT-6.3 在五条输出规则上平均合规 95.6%，在十二个受损的 RL 训练运行中追回 78.2% 的损失分数。',
 '论文','评估 agent 编辑权重做格式控制、故障修复与结构调整的能力边界。','检验“agent 改权重能否提升推理”的说法，避免把 bug 修复当能力提升。','值得读：对判断“让 agent 修训练故障”是否靠谱有直接数字。')
zl=item('2612.47041','ZeroLattice：95B 参数 Mistral 5 Nano 在单张 32GB RTX 5090 上跑 2M 上下文，解码 320–333 tok/s',
 'Mistral 5 Nano 为 95.2B 参数，原生 4-bit 需 58GB，几乎是 RTX 5090 的 32GB 显存的两倍，溢出到内存会掉到 3.3 tok/s。ZeroLattice 是 C++20 与 CUDA 的独立引擎，用混合精度压缩、双流执行、词表快速筛选、2-bit 稀疏 KV 压缩与带精确回滚的压缩草稿器，把整个模型放进 32GB 显存且不卸载权重。原始解码 320–333 tok/s，预填充 10k tok/s，AIME 2025 为 93.33%，LiveCodeBench v6 为 89.33%，SWE-bench Verified 首轮解决 39/50。',
 '论文','在单张消费级 GPU 上跑 95B MoE 模型并保持长上下文。','大模型显存超标时溢出内存导致速度崩塌。','值得关注：想本地跑大模型的人可看其 KV 压缩与分层思路；所列对比基线需看原文。')
mr=item('2612.47006','MemResidue：agent 记忆会把“来源相关的风险”带进后续任务，保留携带者使残留提升 5.8–12.2 个百分点',
 'MemResidue 测试持久记忆在任务间复用经验时，风险是否随记忆更新传播。方法是三个任务、Answer 与 Execution 两条轨道，首个任务后隐藏原始来源，再比较保留或移除生成的记忆载体后检索的差异。在 18 个模型、191 个案例下，Formation 平均 Answer 65.1%、Execution 32.6%；保留载体使第二代残留在 Answer 上多 12.2 个百分点，在 Execution 上多 5.8 个百分点。SafePrompt 能降低残留，对 A-MEM、A-MemGuard、Mem0 的评估也显示正向传播差异。',
 '论文','度量 agent 记忆中残留的来源相关风险。','记忆让一次风险在后续任务里重复出现却难以察觉。','值得参考：用持久记忆做 agent 的人可借其对照思路；论文自述不证明未来危害。')
mh=item('matrixhub','MatrixHub：用兼容 Hugging Face Hub API 的内部模型注册中心，加速 vLLM 扩容时的模型加载',
 'vLLM 集群扩容时每个新 GPU 节点都从公网 Hugging Face Hub 下载同一份权重，70B 模型常超过 130GB，下载慢且占满出口带宽。CNCF Sandbox 项目 MatrixHub 是兼容 Hugging Face Hub API 的自托管模型注册中心，只需把 HF_ENDPOINT 指向内网实例，vLLM 无需改动，首次请求从上游拉取并缓存，后续副本直接内网读取。它也支持无外网环境用 hf 或 Git 导入，按项目隔离团队并带角色与访问令牌，可用 Docker Compose（默认 SQLite）或 Helm 在 K8s 部署，文中示例版本为 v0.2.0。',
 '实践','内网缓存模型权重，让 vLLM、SGLang 与 hf 命令改一个环境变量就能复用。','扩容时重复下载同一模型造成启动慢和出口带宽拥塞。','值得：自建推理集群的人可直接试；项目仍在 Sandbox 阶段，成熟度需评估。',True)

def cat(label,en,emoji,items): return dict(emoji=emoji,title=en,en=en,label=label,items=items)
ai=[cat('🧠 模型与研究','模型与研究','🧠',[zl,sx,wr]),
    cat('🧭 Agent 工具链','Agent 工具链','🧭',[orca]),
    cat('🏖️ 沙箱与运行时','沙箱与运行时','🏖️',[gv]),
    cat('🛠️ AI 工程落地','AI 工程落地','🛠️',[jv,echo]),
    cat('🛡️ 安全与治理','安全与治理','🛡️',[mr])]
infra=[cat('🤖☸️ K8s × AI','K8s × AI','🤖☸️',[mh])]
def F(sub,t): return dict(title=t,url=U(sub))
flash=[F('christopher-stubbs','物理学家 Christopher Stubbs 加入 Anthropic 长期利益信托（LTBT）'),
 F('open-call-guest-investigators','Anthropic 面向生命科学研究者开放客座研究员申请'),
 F('simonwillison.net/2026/Dec/30/helen-toner','Helen Toner 评 Google 公告：若权重未被窃取应立即明确说明'),
 F('amos-wenger','Amos Wenger：从手写代码到“新层级的能动性”'),
 F('game-mechanics-skill','game-mechanics-skill：含 20 个游戏机制的 Claude Code skill'),
 F('2612.46239','Cast：多 agent LLM 服务按局部性共置，提升前缀 KV 复用')]
b=dict(brand='AI & 基础设施早报',date_label='2026 年 12 月 30 日 · 星期三',issue=95,kicker='DAILY',
 hint='👆 点击带箭头的条目<b>摘要区域</b>，展开「值不值得深入看」的详细判断；再次点击收回',
 lead='今日要点：Google 披露 Gemini 测试环境被入侵；Opus 5.6/Sonnet 5.6 同价发布；Orca 连发三版；gVisor 收紧特殊文件系统挂载权限。',
 footer='由 Hermes 自动汇编 · 每日 08:30 更新',highlights=[h1,h2],
 sections=[dict(label='🤖 AI 板块',categories=ai),dict(label='☸️ 基础设施板块',categories=infra)],flash=flash)
for it in b['highlights']+[i for s in b['sections'] for c in s['categories'] for i in c['items']]+b['flash']:
    assert it['title'] and it['url']
for it in b['highlights']+[i for s in b['sections'] for c in s['categories'] for i in c['items']]: assert it['summary'] and it['detail']
json.dump(b,open('briefing.json','w',encoding='utf-8'),ensure_ascii=False,indent=1)
print('ok')
