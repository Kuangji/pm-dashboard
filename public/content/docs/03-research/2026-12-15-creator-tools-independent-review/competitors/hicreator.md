# hiCreator 的选人、邀约和合作管理

**调研日期 2026 年 12 月 15 日，北京时间 · [官网](https://hicreator.ai/) · [34 张证据卡](../evidence/raw_notes/hi.jsonl)**

hiCreator 最值得关注的场景是**同一位运营要跟进多位创作者，每位又有不同报价、内容授权和交付进度**。团队可以先用样本说明要找哪种人，再把某位创作者的邮件、报价、授权和每一条视频放回这次合作里核对。谁在等回复、哪项条件还没谈定、哪条视频已经能付款，可以分别判断。[唇釉活动演示 · H01](https://hicreator.ai/zh/features/ai-campaign-management) [合作进度 · H15](https://hicreator.ai/zh/help-center/collaboration-progress) [多项交付 · H16](https://hicreator.ai/zh/help-center/multiple-deliverables)

这个优势有两个边界。对只需要一批可发信名单的团队，检索、邮箱查找和受众报告消耗相差很大，**先看内容再买报告**会改变一笔预算能核查的人数。对只想看最终销售贡献的团队，现有资料能证明的是内容追踪、评论分析和费用记录。自动化项目目前不自动生成独立报告，销售仍需交易数据核实。[积分细则 · H27](https://hicreator.ai/zh/pricing) [项目追踪 · H20](https://hicreator.ai/zh/help-center/auto-tracking) [评论洞察 · H22](https://hicreator.ai/zh/help-center/comment-insights)

**阅读口径**　以下依据官方公开说明、示例界面及外部资料。官方唇釉活动使用模拟数据。本篇的美国护肤项目是按文档推演的同一案例，未登录工作区、连接邮箱、运行付费查询、安装扩展或实际发信、签约、打款。文中的优势是对操作机制的判断，未测得节省时间、成交提升或匹配准确率。

### 这次实际操作到哪里

- 在[唇釉活动演示](https://hicreator.ai/zh/features/ai-campaign-management)点击“不符合”，页面给出演示反馈。本轮没有据此得到第二批真实候选。[V05 样本标记](../assets/hi-criteria.png)
- 点击“查看邮件”后，原信高亮，能核对 450 美元的授权范围。“写邮件”显示预览。待审批时“继续协商”按钮仍不可用，未走到可编辑还价。静态示例中的 400 美元不能算本轮操作结果。[V05 邮件与条款](../assets/hi-quote.png)
- 在初剪版中从 00:12 的自然光特写切到 00:28 的补色号要求。再切脚本，批注指向试色段，指出初稿只有手臂试色，要求补充上唇镜头和光线。这让交接人知道具体应改哪里。[V06 视频](../assets/hi-28.png) · [V06 脚本](../assets/hi-script.png)

## 同一个项目，先分清从哪里做

| 入口 | 适合交给它的工作 | 需要另外处理的事 |
| --- | --- | --- |
| **hiLab 工具** | 已有名单先查资料，缺人时用文字、参考账号或封面找人。可另接邮箱、写信、跟进，自选追踪计划。 | 手动邮件需要付费并配置邮箱。切换项目时要检查上一次保留的筛选。[搜索 · H05](https://hicreator.ai/zh/help-center/ai-search) [邮箱 · H11](https://hicreator.ai/zh/help-center/mailbox) [监测计划 · H21](https://hicreator.ai/zh/help-center/tracking-schedule) |
| **Auto 项目** | 从产品页、需求文档或手填说明出发，在同一合作下处理推荐、邀约、协商、签署、交付和付款。 | 首封是否自动发由操作者设置，每次发出价格前均需人工确认。海外使用受有效套餐约束。[建项 · H02](https://hicreator.ai/zh/help-center/project-brief) [邀约 · H12](https://hicreator.ai/zh/help-center/configure-ai-outreach) [议价 · H13](https://hicreator.ai/zh/help-center/negotiation) [团队权益 · H23](https://hicreator.ai/zh/help-center/invite-members) |
| **Chrome 扩展** | 在社媒主页或侧栏查看近期表现、比较相似账号、逐个筛选、存入多个名单、导出。网页端配置邮箱和模板后可在扩展里预览、单发。 | 群发、模板管理和内容追踪归网页端。商店版本 0.2.64 于 12 月 14 日更新，未安装复测。[扩展说明 · H26](https://chromewebstore.google.com/detail/hicreator%E2%80%94-find-analyze-c/bfodeonngpdcmpphamccikapjkkffdip) |
| **开发者 API 与 AI 助手** | 给现有系统补充主页、内容、邮箱和报告。接入 MCP 的助手还可操作收藏夹、草稿和平台邮箱。 | REST 端点、助手工具与 Auto 各有边界。邮箱工具数量取决于工作区和连接配置。[API · H24](https://hicreator.ai/zh/api-docs) [公开 Skill 说明 · H25](https://raw.githubusercontent.com/Archivev/hicreator-agent/main/skills/hicreator/SKILL.md) |

## 以美国护肤新品为例，走一遍关键决策

假设团队要在 Instagram 找能用英文演示护肤步骤的创作者，受众以美国消费者为主。已有一份旧名单，其中部分人刚被同事联系过。第一轮只想审核邮件草稿，拿到回复后再决定是否议价。以下虚构条件仅用于解释操作。

### 1. 把旧名单分成想再联系、不要联系和还要核实的三组

- **明确要邀约的人**进入 Auto 的目标名单。已经被同事联系过的账号放入本项目排除名单。两张表有交集时，帮助文档要求先核对。没有证据说明系统会替团队解决冲突，也不能假设同一人的所有社交账号都被合并。把人移入排除名单不会终止已有邀约。[需求简介 · H02](https://hicreator.ai/zh/help-center/project-brief) [排除范围 · H03](https://hicreator.ai/zh/help-center/exclusion-list)
- **只有主页链接的人**可以先在 hiLab 批量查资料，四个平台都支持，每批最多 500 个主页，返回所在地、语言、表现和可用联系方式等。有效去重主页查不到邮箱仍会收费。**只有历史邮箱的人**可用付费开发者 API 反查，一个邮箱可能关联多个账号，命中按邮箱收一次，未命中不收费。两种查询方向的结果和成本不同。[批查主页 · H07](https://hicreator.ai/zh/help-center/creator-lookup) [正反查接口 · H24](https://hicreator.ai/zh/api-docs) [多账号匹配 · H25](https://raw.githubusercontent.com/Archivev/hicreator-agent/main/skills/hicreator/SKILL.md)
- **还要补人**时，hiLab 的「去重范围」可选择过去搜过的结果、收藏夹、上传的排除表、标过不推荐的人和 API 结果。只排除本轮已经处理的一批，可以留下其他项目的合适人选。结果突然变少时，先查旧筛选是否还在生效。[搜索筛选与去重 · H06](https://hicreator.ai/zh/help-center/search-filters)

### 2. 先看内容偏差，再核受众

**在 Auto 中做一次纠偏。** 如果第一批推荐多是拆盒，团队实际希望看到清洁、涂抹和使用感受，先看偏差出现在哪里。多位都跑偏，就改达人类型或需求说明。只有一人不合适，就对该样本标记不匹配并勾选原因，可补一句“保留真人分步演示，排除只展示包装的开箱”。只打标、不给理由不会改写需求。点击确认后看新样本，再保存修改。合适的样本本身可进入邀约候选。**这让团队能检查一轮修改是否生效，也留下了需要人为判断的第二批样本。** [反馈与保存 · H04](https://hicreator.ai/zh/help-center/review-ai-recommendations)

**在 hiLab 中另行核查候选。** 有明确标杆时找相似，只有画面风格时上传参考封面，想找具体内容时按关键词搜作品，话题标签搜索限 Instagram、TikTok。Flash 适合先看覆盖，Deep Search 强调实时查询并显示最近视频更新时间，X 不提供 Deep Search。筛选可用中位播放量降低单条爆款对平均值的影响，也能限定个人、家庭或露脸方式。心形仅标记本轮，星形才把人存入名单。[搜索模式 · H05](https://hicreator.ai/zh/help-center/ai-search) [过滤条件 · H06](https://hicreator.ai/zh/help-center/search-filters) [平台功能表 · H29](https://hicreator.ai/blog/what-is-hicreator)

还有三种容易误读的证据。

| 想确认的问题 | 能打开核对的内容 | 仍欠缺的证据 |
| --- | --- | --- |
| 美国的年轻女性能看到吗？ | 每批最多 50 个主页。先认清报告针对粉丝、全部互动账号、评论者还是点赞者，再在女性视图分别看年龄、地区分布。 | 达人所在地和受众所在地有区别。两张分布图无法直接计算「美国且 18–34 岁女性」的实测占比。[受众分析 · H08](https://hicreator.ai/zh/help-center/audience-analysis) |
| 互动是否可疑？ | Instagram、TikTok 每批最多 50 人，主要抽取互动账号，分别估计真人、达人账号与疑似虚假账号占比，无法判断者不进分母。 | 新检测会重新抽样。YouTube 看评论账号，X 暂无此检测，三者无法共用一个粉丝真假比例。[疑似假粉报告 · H09](https://hicreator.ai/zh/help-center/fake-followers) |
| 给同类品牌做过付费内容吗？ | 从同类品牌网站或简介找相关内容，查原帖、分类理由及命中关键词。结果区分公开披露、合作迹象和仅提及产品。 | 从内容提及无法推定花费、独家条款或对新品牌的合作意愿。[合作证据分类 · H10](https://hicreator.ai/zh/help-center/competitor-results) [竞品分析范围 · H29](https://hicreator.ai/blog/what-is-hicreator) |

### 3. 把“先看草稿”和“继续跟进”设成两个决定

Auto 的首封可以用模板或按项目起草，先填实物寄样、付费或置换、交付要求、发件人身份和口吻。内容复用、付费广告及内容保留期要分开写。本例选逐封审核，先核对个性化开头提到的作品和收件人，再决定是否确认发出。**逐封审核说明了谁要确认这次发送，未证明它支持多人串行审批。** [首封设置 · H12](https://hicreator.ai/zh/help-center/configure-ai-outreach)

| 此刻发生什么 | 官方说明的下一步 |
| --- | --- |
| 邀约发出，正在等对方 | 沿原邮件线程，按达人当地工作时间跟进并避开节假日，跟进内容随阶段改变。 |
| 收到休假回执、真人回信或退订 | 休假和自动回执不算真人回复。真人回信会停下当前追发并更新下一步，明确拒绝或退订则停止跟进。 |
| 连续两封跟进没有回应 | 下一封先交人工确认。跟进本身不新增报价或承诺。[跟进规则 · H12](https://hicreator.ai/zh/help-center/configure-ai-outreach) |
| 对方报价并提出新的授权要求 | 在协商记录对照原信，逐项核对币种、费用、付款安排、内容数量和授权。运营可以选择降价但保留范围，或保留预算而减少视频数。AI 拟下一封，每个价格发出前由人确认。[议价操作 · H13](https://hicreator.ai/zh/help-center/negotiation) |

**公开演示里能具体看到什么？** 唇釉案例把对方第二轮的 **450 美元**对应到一条试色视频、描述里的链接和品牌社交账号 90 天转发权，把付费广告、原始素材、独家合作单列为不包含。页面静态示例另列 400 美元的还价条件，以及继续协商、暂缓、拒绝、确认合作意向四种选择。运营能据此追问“降价后链接还在不在”，不必只比较两个金额。这些数字只属于演示。[报价与还价预览 · H01](https://hicreator.ai/zh/features/ai-campaign-management)

**同名的“不予合作”会不会给对方发信？** 首封审核时选它，邀约不发。项目表里选它再确认丢弃，也不会发信。议价决策里选它通常会发感谢信，除非已经谢过、从未真正联系或选择不发。结束后会话保留，恢复时回到议价，需要重新核实档期和条款。这个差异决定了团队内部筛选是否会直接触达对方。[停止与恢复 · H14](https://hicreator.ai/zh/help-center/collaboration-decision)

### 4. 一位达人交两条视频，分别审核、确认发布和放款

把一条合作拆开看，最能说明它对寄样团队的价值。假设第一条视频已发布，第二条仍在改稿，两个交付项可以分别核对脚本、视频、发布网址和款项。公开演示里，合同分列双方签署状态，样品有配送进度，45 秒的成片可在第 12 秒看到团队的修改意见。运营可以说清哪一段需要新增自然光镜头，也能区分第一条已达付款条件和整次合作已完成。[合同、物流与时间点批注 · H01](https://hicreator.ai/zh/features/ai-campaign-management) [逐项处理 · H16](https://hicreator.ai/zh/help-center/multiple-deliverables)

- 签署和制作可以并行，部分合作会略过脚本或寄样。预付款也可能先于发布。查看合作历史，能分辨等待达人提交、等品牌审核和已经批准。[合作历史 · H15](https://hicreator.ai/zh/help-center/collaboration-progress)
- 付款资金与工具积分分开。签约时先预留资金，按一次、分期或逐视频放款。若中止，尚未支付的预留可释放。已放出的款项只承诺协助追讨，回收没有保证。[资金状态 · H17](https://hicreator.ai/zh/help-center/funding-payments)
- 另有**独立打款工具**，无需关联站内合同，工作区须先申请开通。可批量导入收款资料、逐行核对，进入工作区审批，再查订单结果。生产充值为美元，PayPal 当前列出的原生打款是符合条件的美元、英镑或欧元同币种支付。[独立打款 · H18](https://hicreator.ai/zh/help-center/payout-tools-guide)
- 核算成本时要留出通道费。公开参考价为本地转账每笔 0–3 美元、SWIFT 约 13 或 25 美元、PayPal 约 2%。打款工具还列有按打款额与通道费之和计算的 0.3% 平台手续费，页面注明优惠期暂免。具体以当次报价为准。[费率与优惠条件 · H19](https://hicreator.ai/zh/help-center/payout-method-fees)

### 5. 发布后，能复盘到哪一步？

| 追踪路径 | 怎么进入、看多久 | 对这次护肤活动的用处 |
| --- | --- | --- |
| Auto 合作内容 | 达人可回信提交网址，系统也会寻找未交链接。团队对照账号和具体交付确认发布后查看数据。含 30 天每日一次追踪。 | 可以核对两条内容是否都上线，再按发布后的相同时长比较。当前不自动生成独立报告。[Auto 追踪 · H20](https://hicreator.ai/zh/help-center/auto-tracking) |
| hiLab 独立监测 | 单批最多 100 条帖子链接。可选 7、14、30 或 90 天，频率可选每 30 分钟、1 小时、12 小时、1 天、3 天或 7 天。新链接预估含首次采集，重复提交的旧链接沿用原计划。 | 想看首日两个时段的增量，可另外用较短间隔监测。每次实际采集 0.2 分，不能假定把旧链接再贴一次就能提高频率。[更新计划 · H21](https://hicreator.ai/zh/help-center/tracking-schedule) [批量上限 · H29](https://hicreator.ai/blog/what-is-hicreator) [计费 · H27](https://hicreator.ai/zh/pricing) |
| hiLab 评论洞察 | 评论充足时可看正负中性、购买意向、讨论主题及占比，并回看原文。 | 如果讨论集中于使用顺序，可以核对视频是否讲清步骤。询价不能代替订单，暂无分析也不能填成零意向。[评论分析 · H22](https://hicreator.ai/zh/help-center/comment-insights) |

跨项目切换时可从 [Daily todos · V31](https://hicreator.ai/help-center/daily-todos) 回到需审批的合作、待生成合同或待签名文件。相同账号在不同合作项目可能有不同条件，核对范围是项目和合作记录。发出待签文件后还要看双方签名状态。

## 交给同事或 AI 助手后，哪些信息还能保留？

**网页端共享工作区。** 成员共享收藏夹、账号收藏和备注，接手人能看到前一位同事记下的报价和联系情况。成员邀请需对方接受，时效一周。海外 Pro 成员可用 hiLab，Max 在订阅有效时可用 Auto。公开资料不足以确认客户之间的可见性隔离和多人审批权限。[邀请和共享范围 · H23](https://hicreator.ai/zh/help-center/invite-members)

**开发者接口。** 公开 REST 文档列明付费工作区可按描述或相似账号检索，默认 40 个、上限 100 个。还可分开查主页、近期作品、视频详情和邮箱。受众与假粉报告异步生成，拿到任务编号仅说明已提交。[API 文档 · H24](https://hicreator.ai/zh/api-docs)

**MCP 与 Skill。** 对已有 AI 助手的团队，最具体的价值在于能把草稿留给人检查，并在发生异常时找回原任务。以下是公开 Skill 说明中的操作规则，未实测服务端是否逐项强制，也不能直接套用到 Auto。[官方 Skill 原文 · H25](https://raw.githubusercontent.com/Archivev/hicreator-agent/main/skills/hicreator/SKILL.md)

| 容易出错的一步 | 文档给出的处理方式 |
| --- | --- |
| 别人的助手有 44 个工具，我的没有 | 完整配置含 22 个达人工具。有 hiCreator 平台邮箱才额外暴露至多 22 个邮件工具，精简配置只含其中 10 个读取和草稿工具。 |
| 同事刚改过草稿，助手仍拿旧稿发信 | 转发可以先生成草稿留到网页端查看。发送已有草稿要带版本时间，版本变化或已使用时返回冲突，重新读取。发送前展示收件人、正文、附件和时间并征得确认，是该 Skill 的操作要求。 |
| 已经看过受众报告，再查会不会重复花钱？ | 受众快照和标准报告默认都是 40 分。只有同一模式、14 天窗口内且符合条件的已购报告可以复用。查进度应沿用已有任务编号，重新提交会创建新任务。 |
| 群发中途断开，不知道该不该重发 | 每位收件人区分已发、失败、跳过和结果不明。最后一种应先查已发件箱。即时发送通常有 30 秒撤回期，取消只影响尚未发出的项。手动追加跟进只适用于已完成的群发任务。 |
| 对方要名单，不能交出全部历史 | 可发仅工作区可见或持链可见的链接。Excel 按收藏时间选今天、近 7 天或近 30 天，读取已有数据，不会顺带刷新或查邮箱。 |

## 价格如何影响使用方式

以下为 12 月 15 日读取的[官方定价 FAQ 与扣费表 · H27](https://hicreator.ai/zh/pricing)。地区按购买者区分，美国受众的项目也可能由中国大陆团队采购。未进入结算页。

| 购买地区 | 采用的计费方式 | 套餐与积分 | 自动化门槛 |
| --- | --- | --- | --- |
| 海外 | 美元订阅，表内按月 | Light 19 美元／800 分，Plus 59 美元／3,000 分，Pro 199 美元／12,000 分、10 席，Max 999 美元／75,000 分、50 席 | 列在 Max，需有效订阅。[成员权限 · H23](https://hicreator.ai/zh/help-center/invite-members) |
| 中国大陆 | 人民币一次性积分包 | 轻享 59 元／500 分，畅用 299 元／3,000 分，企业基础 999 元／10,000 分、5 席，企业进阶 4,999 元／65,000 分、25 席 | 进阶和另列的旗舰卡含自动化。积分不过期，资格和余额分别核对。 |

**定价页的卡片比 FAQ 多一档。** 中文企业页本次还显示旗舰 ¥24,999、35 万分、100 席，需联系销售。进阶卡以 2,600 个自动建联对象乘预设比率得到 104 个签约，属于估算。英文页在同一浏览器里也显示人民币卡片，美元订阅引用[海外 FAQ · V25](https://hicreator.ai/pricing)。[V09 企业卡片](../assets/hi-cn-team.png)

**公开工具有独立入口。** 把已核原片的同一公开账号放入 [Instagram 互动率计算器](https://hicreator.ai/zh/tools/instagram-engagement-calculator)，页面提示此次需 2 分，可登录或选择 $10 / 300 分、$20 / 800 分充值。没有拿到账号数据。单工具入口、境内积分包和海外订阅有不同的购买路径。[V16 查询前界面](../assets/hi-instagram.png)

**把价格放回一次 Instagram 选人。** 假设 Flash 实际返回 40 人，随后给 40 个有效去重主页查邮箱，再给入围的 5 人各做一份新受众报告和疑似假粉检测。按公开单价，20 分找人、20 分补邮箱、200 分看受众、150 分看疑似假粉，共 **390 分**。若一开始就要求结果都有已收录邮箱，同样返回 40 人，单搜索就是 180 分。这两种方式得到的可联系人数可能不同。前一种查不到邮箱也收费，后一种预先缩小了候选范围。[有邮箱筛选 · H05](https://hicreator.ai/zh/help-center/ai-search) [有效主页 · H07](https://hicreator.ai/zh/help-center/creator-lookup) [单价 · H27](https://hicreator.ai/zh/pricing)

**群发还受两个不同上限约束。** 团队或付费个人工作区每天合计含 100 封，超出每封 0.1 分，每个已连接邮箱的日发送上限另为 2,500 封。增加邮箱不意味着按邮箱重复获得 100 封免费额度。两者也都不能保证送达。[群发计费 · H27](https://hicreator.ai/zh/pricing)

Auto 另列每位 25 分一次，含建联、合同、审核和 30 天追踪。未查明按入选、首次联系还是其他动作触发扣费，不能把 40 名搜索结果直接换算成 40 笔自动化成本。单独的 hiLab 积分只能用于 hiLab，自动化积分可用于两处。官方 11 月 25 日旧价格快照从 59 美元起，当前定价 FAQ 已列 19 美元档。旧文也说首次经免费工具页入站者可能不获注册的 100 分，未用新账号核验。[现价 · H27](https://hicreator.ai/zh/pricing) [积分用途 · H05](https://hicreator.ai/zh/help-center/ai-search) [旧版说明 · H29](https://hicreator.ai/blog/what-is-hicreator)

## 创作者一侧的产品边界

创作者页从本人收件箱里的品牌来信开始，提取邀约、交付、授权和日期。示例把一条 Reel 的制作费用与 30 天广告授权拆开，再按历史合作起草还价，发送由创作者本人确认。FAQ 称免费、零佣，AI 商单处理覆盖 Gmail 与 Outlook，其他兼容 IMAP 和 SMTP 的邮箱仅列收发。趋势发现和主动匹配品牌标为开发中。[创作者页及 FAQ · H28](https://hicreator.ai/creators)

此前的产品概览称创作者 Agent 尚未上线。现在已有更具体的独立页面和体验入口，但没有真实邮箱接入证据。可确认官方现在怎样描述这个功能，无法确定所有地区和账号都能开通。[此前的限制说明 · H29](https://hicreator.ai/blog/what-is-hicreator)

## 哪些评价值得采信？

- **发布团队有一组自测。** 英语 AI 工具、营销和效率类项目的 120 份档案中筛出 32 人，联系 24 人，收到 9 次回复，4 人同意合作并开始制作。仅能作为阶段划分示例。未见最终发布、订单或付费客户对照。[Product Hunt · V30](https://www.producthunt.com/products/hicreator)
- **两条好评都与产品方有关联。** Product Hunt 上，一位称赞找人、邀约和议价集中，也想看更具体的效果预期。另一位认可合同与打款记录放在一起，希望放款前看清渠道和预计到账日。后者自述任职 hiCreator 增长团队，前者自述在 Lessie AI 做市场拓展。G2 明列卖方为 Lessie AI，读取时尚无产品评论。可保留两条改进意见，不能把它们作为两家独立付费客户。[两条评价 · H30](https://www.producthunt.com/products/hicreator/reviews) [Jaelyn 主页 · H31](https://www.producthunt.com/@jaelyn_zhang) [Gloria 主页 · H32](https://www.producthunt.com/@ygloria_gao) [G2 卖方与评价 · H33](https://www.g2.com/products/lessie-ai-hicreator/reviews)
- **有一条外部反例，证据较弱。** 11 月 25 日一篇转述称，某用户在 Instagram 找相似较顺利，在 YouTube 找家居创作者却混入烹饪和穿搭，仍消耗积分，随后改为描述内容特征搜索。没有原始查询、返回名单或付费凭证。它提示参考账号法值得分平台验证，不足以对两个平台的精度排序。[使用反馈转述 · H34](https://www.xingying1.com/thread-85025-1-1.html)
- **扩展评分只对应扩展。** Chrome 商店当时显示约 2K 用户和 42 个评分。它能说明该扩展有公开使用信号，无法推算购买自动化的品牌数或合作达成率。[商店页 · H26](https://chromewebstore.google.com/detail/hicreator%E2%80%94-find-analyze-c/bfodeonngpdcmpphamccikapjkkffdip)

因此，**最有依据的优势是保留每一步的判断依据**。多位同事轮流处理选人、议价和交付时，可以沿着样本反馈、原始回复、逐条视频和款项检查合作进度。仍最需要实测的是同一批旧名单能否去净重复、纠偏后候选质量是否真的提高、草稿和追发在多人并行时是否准确停下，以及发布链接能否找全。这些问题直接影响能否节约人工，公开演示和评分都没有给出答案。
