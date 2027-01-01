import json
P=json.load(open('processed.json',encoding='utf-8'))
def add(title,url,summ,src,pub,oss,cat):
    if url not in {x['url'] for x in P}:
        P.append(dict(title=title,url=url,summary=summ,published=pub,source=src,source_cat='gapfill',extra={},board='AI',category=cat,oss=oss,hot_score=0,is_hot=False))
add("gVisor release 20261231.0","https://github.com/gvisor/gvisor/releases/tag/release-20261231.0","gVisor 20261231.0","GitHub Releases","2026-12-31",True,'沙箱与运行时')
add("Gemini CLI v0.74.0","https://github.com/google-gemini/gemini-cli/releases/tag/v0.74.0","Gemini CLI v0.74.0","GitHub Releases","2026-12-15",True,'Agent 工具链')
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

h1=dict(title='agent 的“选择题式提问”多半是在确认：开发者 59% 直接选第一项，用户模拟器却几乎从不离开菜单',url=U('2612.49042'),
 summary='研究分析了 SWE-chat 与 Agent Arena 两份公开日志里 agent 向 3000 多人提出的 21,289 个澄清问题。这类问题常是 agent 自己写选项、把偏好项放第一并标为推荐。开发者在 59% 的问题里直接选第一项，31% 回答别的内容，10% 不答；普通用户三项分别为 33%、46%、21%。人会离开菜单自己打字或不答（开发者 17%、普通用户 34%），而三个 Claude 模型扮演用户时最多只有 4%，这解释了模拟用户偏爱第一项的大部分原因。按选项概率给 agent 的打断排序后，跳过最低的四分之一，仍能保留 91%（开发者）和 85%（普通用户）会得到不同答案的提问。',
 note='新闻要点：21,289 个问题、3000+ 人；开发者 59% 选第一项；模拟用户离开菜单 ≤4% 对比真人 17%/34%；可跳过最不可能得到不同答案的 1/4 提问。',
 detail=D('量化 coding agent 澄清提问被真人如何回答，并给出评测用户模拟器的两个免模型基线。','agent 频繁打断用户、且用模拟用户做评测时结果偏乐观的问题。','值得读：设计 agent 提问环节或用模拟用户做评测的人，可直接采用“先判断是否离开菜单再选项”的做法。'))
h2=dict(title='SessionFarmer：把真实 vibe coding 对话还原成可执行的 SWE 任务，最强配置在 CropChat 上仅 39.3% Pass@1',url=U('2611.02440'),
 summary='团队想用自家仓库和工作流评测 coding agent，但开发者与 agent 的对话记录噪声大、被拆散在多轮多会话里。SessionFarmer 把对话与 commit 历史对齐，合并成以目标为中心的工作片段，恢复每个任务的规格与执行环境，并用代码质量 rubric 配合经闭环校准的单元测试来验证。据此构建了 CropChat（61 个公开仓库的 242 个任务）和基于企业私有日志的 CropEnterprise。在 CropChat 上 12 种模型加 harness 组合里，最强也只有 39.3% Pass@1，且对 harness 选择与多次采样方差敏感。',
 note='新闻要点：242 个任务来自 61 个公开仓库；12 种模型与 harness 组合；最强 39.3% Pass@1；结果对 harness 选择敏感。',
 detail=D('从真实 agent 会话日志自动抽取带测试的 SWE 任务集。','通用基准与团队真实工作脱节，难以评估自家 agent 配置。','值得看：想用自己的会话日志做内部评测集的人可参考其对话与 commit 对齐思路。'))

gem=item('gemini-cli/releases/tag/v0.74.0','Gemini CLI v0.74.0：沙箱镜像改用 Node 22 多阶段构建，默认镜像不再带全局 npm/npx，网页搜索加超时',
 'Gemini CLI v0.74.0 的发布说明（12 月 15 日）主要集中在沙箱与稳定性。核心层给 web search 加了时间限制，并在中止时停止重试。Docker 方面，随包 CLI 改用干净的 Node 22 多阶段运行时构建，默认沙箱镜像移除了全局 npm 和 npx，需要时按文档显式启用。GCP 侧会给被取代的旧沙箱镜像打上 update-available 生命周期标签。另外更新了工作区依赖与沙箱运行时的版本固定。说明里只有提交清单，没有性能或体积数据。',
 '工具链','收紧 Gemini CLI 默认沙箱镜像的内容，并让搜索在中止后不再空转重试。','默认沙箱带着不必要的包管理器会扩大攻击面，搜索重试会拖住中止。','值得关注：用 Gemini CLI 沙箱镜像的人升级后若脚本依赖 npx，需要按文档显式开启。',True)
gv=item('release-20261231.0','gVisor release 20261231.0：重构 /proc/self/maps 处理，shim 经 reaper 等待 runsc -version',
 'gVisor 20261231.0 相对 20261230.0 有三项可见改动。其一，重构了 Sentry 与各平台里 /proc/self/maps 的处理方式，这是用户态内核模拟 proc 文件系统的核心路径之一。其二，containerd shim 现在通过 reaper 等待 runsc -version 的执行，避免子进程回收相关的竞态。其三，新增受能力开关控制的 ext4 测试框架（north-star test harness）。发布说明只列提交，没有性能数据，实际影响需按提交内容判断。',
 '沙箱','继续打磨 gVisor 对 proc 与 ext4 的支持，并修正 shim 回收子进程的细节。','在 gVisor 下跑 agent 代码时，proc 兼容性与 shim 子进程管理的边角问题。','一般：属例行日更，用 gVisor 跑 agent 的人关注 shim 变更即可。',True)
ag=item('2612.48633','Youtu-VL-GUI：只靠截图、鼠标和键盘控制 macOS、Windows、Ubuntu 的紧凑开源 computer-use 模型',
 'Youtu-VL-GUI 是一个开源的纯 GUI computer-use agent，用紧凑模型仅通过截图、鼠标、键盘操作三种桌面系统。它代表与 CLI 型 agent 相对的另一条路线：后者通过 shell、脚本和命令行工具行动，前者像人一样看屏幕点击。摘要的后半部分（基准成绩）在抓取时被截断，具体指标需看原文。',
 '论文','用小模型做跨系统的纯视觉桌面操作。','CLI agent 无法操作没有命令行接口的图形软件。','可读：关注桌面 agent 路线的人可看，成绩需核对原文。')
cooked=item('2612.49090','Cooked Data, Clean Report：14 个模型检查伪造结果表，“过于规整”类缺陷仅 5.4% 被发现，清单提示只提到 25.4%',
 '研究用 240 张伪造结果表和 120 张真实结果表测试 14 个模型，每张伪造表植入已知类型的缺陷。数字彼此矛盾的题目模型能解 70.8%，而数字都可能、但整体过于规整（如一列等于另一列加常数）的题目只能解 5.4%，几乎所有模型都漏掉同一批。给出点明各类缺陷的清单后也只升到 25.4%。模型接受这类表时 78% 声称不存在这种关系，对真实表也有 83% 这么说，所以一份“干净”的模型报告不能证明数据真实。',
 '论文','度量 LLM 做论文数据核查的盲区。','把“模型说没发现问题”当作数据真实的证据。','值得参考：用 LLM 做审核、核对的人应别把无异常结论当验证。')
k8s=item('kubernetes-v1-38-kubectl-drain','Kubernetes v1.38：kubectl drain 新增 alpha 能力，发布节点排空进度',
 'kubectl drain 运行时，输出里能看到节点被隔离、Pod 被驱逐，但没有清晰信号表明命令何时完成，或排空是否仍在进行。其他组件也希望知道某节点是否正在被排空、排空条件是否已满足。Kubernetes v1.38 为此加入 alpha 能力，让 kubectl drain 发布排空进度，以便外部组件读取。这是 alpha 特性，默认不启用，启用方式与字段细节需查 v1.38 文档。',
 '核心','让节点排空过程对其他组件可见。','drain 过程无法被外部组件可靠感知。','一般：运维自动化里依赖排空状态的人可留意其毕业进度。',True)
flash=[dict(title='小米发布 Xiaomi-Robotics-2，称国内首个“真实场景开箱即用”的通用机器人基座模型',url=U('520099')),
 dict(title='阿里发布 Qwen-Audio-4 系列语音模型，称语音合成登顶全球第一',url=U('520085')),
 dict(title='高德发布具身仿真平台 ABot-Sim 0，称真机补拣货成功率超 90%',url=U('520106')),
 dict(title='360 就银企直联系统遭 AI 攻击事件开说明会，周鸿祎称智能体将成网络攻防主体',url=U('520070')),
 dict(title='SkyCUA：双速框架让 computer-use agent 不必每次点击前先生成推理',url=U('2612.48821'))]
ai=[cat('🧠 模型与研究','模型与研究','🧠',[cooked]),
    cat('🧩 Agent & Skill','Agent & Skill','🧩',[ag]),
    cat('🧭 Agent 工具链','Agent 工具链','🧭',[gem]),
    cat('🏖️ 沙箱与运行时','沙箱与运行时','🏖️',[gv])]
infra=[cat('☸️ K8s 核心','K8s 核心','☸️',[k8s])]
b=dict(brand='AI & 基础设施早报',date_label='2026 年 12 月 31 日 · 星期四',issue=96,kicker='DAILY',
 hint='👆 点击带箭头的条目<b>摘要区域</b>，展开「值不值得深入看」的详细判断；再次点击收回',
 lead='今日要点：agent 澄清提问日志研究显示开发者多直接选第一项；SessionFarmer 把真实会话变成评测任务；Gemini CLI 收紧默认沙箱镜像。',
 footer='由 Hermes 自动汇编 · 每日 08:30 更新',highlights=[h1,h2],
 sections=[dict(label='🤖 AI 板块',categories=ai),dict(label='☸️ 基础设施板块',categories=infra)],flash=flash)
allit=b['highlights']+[i for s in b['sections'] for c in s['categories'] for i in c['items']]
for it in allit+b['flash']: assert it['title'] and it['url']
for it in allit: assert it['summary'] and it['detail']
json.dump(b,open('briefing.json','w',encoding='utf-8'),ensure_ascii=False,indent=1)
print('ok',len(allit)+len(flash))
