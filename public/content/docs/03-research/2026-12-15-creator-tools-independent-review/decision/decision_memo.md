# 两分钟读懂四类工作

[完整报告](../report.md) · [任务对照](../index.html#matrix) · [证据索引](../index.html#evidence)

## 每次只选一个最难的动作

| 情境 | 优先观察 | 实际值得观察的设计 | 一旦目标变化 |
|---|---|---|---|
| 同一个人报了多轮价，交两条视频且授权不同 | [hiCreator](../competitors/hicreator.md) | 报价回到原信，审批回到具体脚本、视频和款项。F02、F05 | 只想从已知品牌找复用素材时，商品编号和原作比签署状态更有用 |
| 有商品，想知道有哪些人公开展示过、具体怎样拍 | [MossReels](../competitors/mossreels.md) | 同品、账号和原片三项相互复核。F12–F15 | 需要大量新联络人时，还要另验历史排除、联系方式、拒联和去重 |
| 运营每天照规则筛 TikTok 达人，其他同事管理素材、店铺和审批 | [AllyNext](../competitors/allynext.md) | 标准变技能、技能归助理、按时运行、例外交人。F21–F26 | 跨账号接收历史邮件或直接提交定邀，先看这个店铺的角色能否做 |
| 手上已有一批种子，连续几轮改词找人并避免重复劳动 | [EasyKOL](../competitors/easykol.md) | 搜索轮、项目、企业、共享快照和邮件记录分别可查。F28–F35 | 如果新条件要回头复审老账号，先取存量，不要让同轮排重隐藏历史结果 |

## 保持输入不变，再看哪一步改变消耗

### hiCreator 单项工具

以 40 个实际返回的 Instagram 候选、40 个有效且去重的主页、其中 5 人各需一份新受众和疑似假粉报告为例。单算工具费，不含自动化、联络、授权或创作者费用。[H05](https://hicreator.ai/zh/help-center/ai-search) [H07](https://hicreator.ai/zh/help-center/creator-lookup) [H27](https://hicreator.ai/zh/pricing) [V09](https://hicreator.ai/zh/pricing)

| 动作 | 积分算式 | 为什么要分开 |
|---|---:|---|
| Flash 返回人选 | 40 ÷ 2 = 20 | 只确认候选数量 |
| 主页查找 | 40 × 0.5 = 20 | 有效主页无公开邮箱也可能计费 |
| 完整受众 | 5 × 40 = 200 | 每人一份新报告 |
| 疑似假粉 | 5 × 30 = 150 | 另按报告计 |
| 合计 | **390** | 其中 350 分在后两项，占约 89.7% |

若其余条件不变，将要做两项报告的人由 5 位提高到 10 位，合计从 390 变为 740。按这个例子，决定预算的是深审数量。若从入口就只搜有邮箱者，每人另加 4 分，40 人光检索就要 180 分，候选集合也变了。自动化另列 25 分/人，计费触发点和适用工作区需核，不能把它当成 25 分购买两份报告。

### EasyKOL 对已有名单做核验

假设已有 10 个有效去重主页。Lite 取开启计费、首次成功且无缓存的条件。完整版按默认 2 分/人，没有可复用结果。分别做一次批量查邮箱和 3 份新草稿，不含前置搜索、人工和发信。[E16](https://github.com/iftechio/easykol-skills/blob/ba9f97ef5d250b1accc82f2f0f7057880e675980/skills/easykol/references/creator-evaluation.md) [E17](https://github.com/iftechio/easykol-skills/blob/ba9f97ef5d250b1accc82f2f0f7057880e675980/skills/easykol/references/lite-audience.md) [V11](https://easykol.com/zh) [V12](https://easykol.com/zh/pricing) [E21](https://github.com/iftechio/easykol-skills/blob/ba9f97ef5d250b1accc82f2f0f7057880e675980/cli/src/email.ts) [E29](https://github.com/iftechio/easykol-skills/blob/ba9f97ef5d250b1accc82f2f0f7057880e675980/skills/easykol/references/video-analysis.md)

| 项目 | Lite 路径 | 完整路径 |
|---|---:|---:|
| 核受众 | 10 × 0.1 = 1 | 10 × 2 = 20 |
| 批查 10 个链接 | 向上取整(10 ÷ 5) × 0.1 = 0.2 | 0.2 |
| 写 3 份成功草稿 | 3 × 0.05 = 0.15 | 0.15 |
| 小计 | **1.35** | **20.35** |
| 若再分析 10 条符合条件的新视频 | 加 5，共 6.35 | 加 5，共 25.35 |

Lite 与完整版的信息深度不同。已查资料和已审素材应先复用。10 条视频也不保证能找到 10 位合格人选。

### MossReels 看的是可查范围

本轮先看一个商品、一个视频和一个达人，第四个详情出现限制。若任务要求给每位候选保留作者页与一条视频页，在“每个新页面各计一次”的假设下，10 位至少需要 20 次详情，再加 1 个商品页就是 21 个不同页面。此为排工作量的下限，未计筛掉的人和重复查看规则。价格页 Basic 每日 200 个详情，不能据此推导每天能得 200 个有效邮箱。[M05](https://mossreels.com/zh/help) [M07](https://mossreels.com/zh/pricing) [M24](https://mossreels.com/zh/merchants/7495514739648989419)

### AllyNext 看的是席位、任务和授权

中文企业标准版两席月付 399 × 2 = **798 元**，月度总额 16,000 分。个人标准版和共享组织的能力有差异，不能只比较 ¥99 和 ¥399。以同一封演示来信估算，三条视频 $425，若另购每条一个月的额外使用权，再加 3 × $300，才是 $1,325。软件费与创作者费用分别管理。[V01](https://www.allynext.com/pricing) [V04](https://www.allynext.com/tools/practice-cases/creator-outreach) [A17](https://www.allynext.com/tools/product-guide)

## 哪些总成本仍然算不出来

各家没有交出同样的 10 位合格者和 3 封获准稿件。各自试算的单位、动作和结果也不同。要比较实际成本，应统一观察窗，记录任务实际新增消耗、未用且过期的配额、人工复核分钟和最终获认可的不重复人选，订阅与已含配额只计一次。分母为 0 时直接报告任务没有交付。
