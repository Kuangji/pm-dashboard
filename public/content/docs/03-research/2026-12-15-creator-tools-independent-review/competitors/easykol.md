# EasyKOL 如何把一条创作者线索变成可跟进的合作

**2026 年 12 月 15 日 · 中国出海团队 · 美国 Instagram 护肤新品**

**最能说明产品价值的动作，是第二次找人。** 运营先从种子主页、商品或竞品原帖找到一批人。发现纯开箱太多后，可以改检索词、保留上轮结果、查新候选的作品，再把通过的人交给同事。EasyKOL 为其中几步提供了不同的记录。同一轮搜索会排除已经出现的账号，项目保留筛选决定，企业名单记录谁应当被排除，邮件系统记录是否实际提交。把「已联系」标签当发信事实，会直接误判团队覆盖率。[E05 · 上传与自动排重](https://easykol.com/en/help/exclude-creators) [E11 · 搜索轮](https://github.com/iftechio/easykol-skills/blob/ba9f97ef5d250b1accc82f2f0f7057880e675980/skills/easykol/references/search-modes.md) [E20 · 邮件回执](https://github.com/iftechio/easykol-skills/blob/ba9f97ef5d250b1accc82f2f0f7057880e675980/skills/easykol/references/email.md)

对经常找人、验号、批量外联的品牌运营或代理商，公开材料最能支持的是**把已有样本扩成名单，并在下一轮减少重复审阅**。近 30 天是否真演示过产品，需要核原片。接手人能否复查每封邀请，需要对照稿件与发送计划。发布后的销量还需要订单证据。这里没有可供估算全程成功率的独立样本。[E07 · 找相似](https://easykol.com/zh/find-similar-creators) [E15 · 作品核对](https://github.com/iftechio/easykol-skills/blob/ba9f97ef5d250b1accc82f2f0f7057880e675980/skills/easykol/references/creator-match-review.md) [E22 · 批量邮件](https://github.com/iftechio/easykol-skills/blob/ba9f97ef5d250b1accc82f2f0f7057880e675980/skills/easykol/references/email-web.md) [E23 · 投放记录](https://github.com/iftechio/easykol-skills/blob/ba9f97ef5d250b1accc82f2f0f7057880e675980/skills/easykol/references/tracked-videos.md)

> **证据范围**　本篇读取了公开产品页、帮助中心、Chrome 商店及评论镜像，另核对官网所链的 [官方 Skill 仓库](https://github.com/iftechio/easykol-skills) 在 12 月 14 日的 v0.6.1 提交。技能说明、脚本和客户端代码来自同一源。文中「指引」描述厂商规定的操作，「样例」指厂商预置数据，「推演」用于检验业务题。本篇没有登录、安装、调用付费接口、上传名单或真实发信。[E10 · 版本记录](https://github.com/iftechio/easykol-skills/commit/ba9f97ef5d250b1accc82f2f0f7057880e675980) [E09 · 商店](https://chromewebstore.google.com/detail/easykol-find-similar-crea/lghnjiiijkmgpgafgehpahncpcpfmkbp) [E28 · 评论原文镜像](https://chrome-stats.com/d/lghnjiiijkmgpgafgehpahncpcpfmkbp/reviews)

### 在同一个公开示例里换账号、换平台、换同事

在[官网演示](https://easykol.com/zh)的 AI 搜索里从 TikTok 切到 Instagram，条件变成 3 万粉以上的美食、家居、时尚账号。第二张卡的均播是 74.2 万，中位播放只有 15.4 万。假设门槛定在 30 万，同一个账号会得到不同结论。不同平台连问题也一起换了，不能用演示人数比较召回能力。[V18 搜索示例](../assets/easy-search.png)

在群发预览从 [Renee · V19](../assets/easy-mail.png) 切到 [Mia · V19](../assets/easy-mail-mia.png)，开头由晨间护肤换成训练视频，合作条件的主体段落不变。团队协作页显示 Maya 三天前已邀约，后续状态推进为洽谈中，保留两条记录。只见演示自动推进，未验证实际并发写入或效果。[V10 跟进](../assets/easy-team.png) · [V11 投后](../assets/easy-tracking.png)

在[邮箱页](https://easykol.com/zh/influencer-email-finder)粘贴已经核到原片的公开 Instagram 主页，点击核对查询后到达登录页。提示登录后查看费用，正式查询需会员。本轮没有查询或保存联系信息。[V17 预检页](../assets/easy-precheck.png) · [V12 套餐](../assets/easy-price.png) · [人工频率 FAQ](../assets/easy-faq.png)

## 1　从哪里进入，在哪里继续工作

[服务条款](https://easykol.com/terms-of-service) 把协议方称为 IF tech，在服务说明里提到 Gmail API 和 Eluns 扩展。当前的产品说明覆盖网页工作台、插件和外部 AI 工具。识别能力时需要看具体入口，不能仅凭条款认定今天只支持 Gmail。[E03 · 网页产品页](https://easykol.com/zh/influencer-discovery-tool) [E26 · 中文功能表](https://easykol.com/zh/pricing)

| 正在做的事 | 入口和具体动作 | 权限与限制 |
|---|---|---|
| 在社媒上看一个人 | 登录并打开创作者主页，插件卡片列均播、点赞中位数、互动率、报价估计和近 10 条走势。可以看视频标签、查外链、选邮箱和模板、记跟进状态，还可查匹配代理机构。[E01 · 插件引导](https://easykol.com/en/extension) | 主页卡片、单帖工具和搜索页入口不同。商店披露插件可替换原统计、隐藏侧栏或评论区。未核验具体账号下的实际表现。[E09 · 商店说明](https://chromewebstore.google.com/detail/easykol-find-similar-crea/lghnjiiijkmgpgafgehpahncpcpfmkbp) |
| 主动找一批人 | 网页按需求、产品、赛道、词、相似账号、竞品或平台来源切入，结果进入项目。官网还将受众、查邮箱、邮件跟进和投放统计列成独立任务。[E02 · 官网样例](https://easykol.com/zh) [E03 · 工作台说明](https://easykol.com/zh/influencer-discovery-tool) | 中文页的九平台文字清单与配图平台有出入。能稳妥并列说明的是 Instagram、TikTok、YouTube。其他平台需逐个动作核实，例如能读 Threads 帖子指标，不足以证明可以在那里跑同样的搜索。[E16 · 指标范围](https://github.com/iftechio/easykol-skills/blob/ba9f97ef5d250b1accc82f2f0f7057880e675980/skills/easykol/references/creator-evaluation.md) |
| 在自己的 AI 工具里反复查验 | 具备本地执行能力的 AI 工具可借官方 Skill 调用 API，按任务读结果、核对筛选、生成文件、准备邮件。网页批量队列、邮箱绑定和收件箱仍需登录对应账号。[E10 · 版本](https://github.com/iftechio/easykol-skills/commit/ba9f97ef5d250b1accc82f2f0f7057880e675980) [E12 · 搜索交接](https://github.com/iftechio/easykol-skills/blob/ba9f97ef5d250b1accc82f2f0f7057880e675980/skills/easykol/references/search-workflow.md) [E22 · 网页邮件](https://github.com/iftechio/easykol-skills/blob/ba9f97ef5d250b1accc82f2f0f7057880e675980/skills/easykol/references/email-web.md) | [技能入口说明](https://github.com/iftechio/easykol-skills/blob/ba9f97ef5d250b1accc82f2f0f7057880e675980/skills/easykol/SKILL.md) 明确区分数据、AI 分析与发送授权。官网另列 [EK Agent](https://agents.easykol.com/)，本轮浏览器实测该站与 [搜索工作台](https://app.easykol.com/webSearch) 均跳转至 [登录页](https://app.easykol.com/login)（V07、V08）。两处只核到登录边界。 |
| 在表格接手已有名单 | 飞书多维表格经授权配置后，修改创作者链接会触发粉丝数与播放中位数回填。写回前校验行标识和当前 URL，防止旧结果覆盖换过人的行。[E24 · 飞书流程](https://github.com/iftechio/easykol-skills/blob/ba9f97ef5d250b1accc82f2f0f7057880e675980/skills/easykol/references/feishu-workflow.md) | 缺部分指标时旧值会被标为历史，失败保留待处理。存量行需下一次符合条件的 URL 编辑。未见全量历史补录或双向同步全部合作进度的证明。 |

**手头已有一个合适样本时**，负责多个客户的代理商在 Instagram 刷到一条适合新品的 Reel，可以从主页开插件，核对近期表现、商务邮箱来源、团队跟进时间线，再把该账号作为相似样本。另一个入口是用竞品名、型号和评测词反查。厂商的 Insta360 报告样图展示 6,463 个账号、9,703 条作品，并把原帖分成公开披露、存在合作迹象、仅提及产品。后两类仍需读原帖，三类都不能单凭标签推出合同价格、销售或排他期。[E01 · 插件](https://easykol.com/en/extension) [E08 · 竞品报告样图](https://easykol.com/zh/competitor-influencer-finder)

**两个入口的官方描述有差异。** 英文帮助称侧栏「找相似」打开教程，搜索从插件启动。12 月 2 日的中文新版说明允许在网页粘贴最多 10 个链接或账号，按标题或封面找同类。两份资料都能支持用已知账号扩展候选，尚不能断定每个账号都能在同一入口直接操作。[E06 · 英文找相似帮助](https://easykol.com/en/help/find-similar-creators) [E07 · 中文新版说明](https://easykol.com/zh/find-similar-creators)

## 2　同题推演，先交 10 人和 3 份待审草稿

**任务条件**　美国市场的护肤精华，要找近 30 天用英语公开演示过同类产品的 Instagram 创作者。剔除已在库和拒联者，保留缺证，逐人带作品链接。首批纯开箱偏多，第二轮加上「看得见本人上脸使用」。同事接手后若报价超限应暂停，发布后只查作品与可观测指标。下表是按文档还原的路径，未产出真实名单或邮件。

| 阶段 | EasyKOL 能承接什么 | 哪一步仍要由人判断 |
|---|---|---|
| 先清旧名单 | 有企业权限可上传主页或作品链接。无此权限时，先保留旧表，导出候选后对表。邮箱列另有反查及收件人导入路径。[E05 · 旧名单](https://easykol.com/en/help/exclude-creators) [E16 · 邮箱反查](https://github.com/iftechio/easykol-skills/blob/ba9f97ef5d250b1accc82f2f0f7057880e675980/skills/easykol/references/creator-evaluation.md) | 「在库」「明确拒联」「曾联系」需要保留各自原因。上传后显示 Contacted 的人不一定收到过邮件。 |
| 从精华商品找人 | 网页选择平台和模式，填简报，AI Parse 后核对地区、语言、近期活跃等条件与报价。Skill 的 beta 模式接收产品描述和消费人群偏好，可选视觉筛查。[E04 · 搜索步骤](https://easykol.com/en/help/ai-creator-search) [E11 · 模式](https://github.com/iftechio/easykol-skills/blob/ba9f97ef5d250b1accc82f2f0f7057880e675980/skills/easykol/references/search-modes.md) | 本题将美国作为销售市场。若还要求创作者本人常驻美国，才进一步限定账号地区。目标受众国家要另查。 |
| 核原帖，决定能否列入 10 人 | 先读命中理由，再核近期内容，记录原帖链接、发布日期、证据和缺项。筛选最近活跃只能证明账号在更新。[E15 · 作品标准](https://github.com/iftechio/easykol-skills/blob/ba9f97ef5d250b1accc82f2f0f7057880e675980/skills/easykol/references/creator-match-review.md) [E16 · 近期内容](https://github.com/iftechio/easykol-skills/blob/ba9f97ef5d250b1accc82f2f0f7057880e675980/skills/easykol/references/creator-evaluation.md) | 要求同一位创作者在时间窗内有一条符合动作的作品。昨天更新了一条生活照、两个月前测过精华，不满足本题。 |
| 第二轮剔除纯开箱 | 针对精华上脸演示补检索条件，保留同一搜索轮，先复看已交付记录。可让视频分析定位涂抹动作，也可直接看原片。[E12 · 续搜](https://github.com/iftechio/easykol-skills/blob/ba9f97ef5d250b1accc82f2f0f7057880e675980/skills/easykol/references/search-workflow.md) [E29 · 视频分析](https://github.com/iftechio/easykol-skills/blob/ba9f97ef5d250b1accc82f2f0f7057880e675980/skills/easykol/references/video-analysis.md) | 见到瓶子、听到好评、出现护肤标签，均不足以证明上脸。证据不足保留待核，人数不足时交付缺口。 |
| 交付 10 人及 3 稿 | 可按结果状态导出表格，项目生成只读名单快照，另给三人分别准备主题、正文和选用的作品依据。[E13 · 导出](https://github.com/iftechio/easykol-skills/blob/ba9f97ef5d250b1accc82f2f0f7057880e675980/skills/easykol/references/search-filters.md) [E18 · 分享](https://github.com/iftechio/easykol-skills/blob/ba9f97ef5d250b1accc82f2f0f7057880e675980/skills/easykol/references/creator-workflows.md) [E20 · 生成草稿](https://github.com/iftechio/easykol-skills/blob/ba9f97ef5d250b1accc82f2f0f7057880e675980/skills/easykol/references/email.md) | 这里只交稿，不按测试或最终确认。未见只读名单附带三份可流转、可锁版的审批单。接手人要拿到稿件和版本。 |
| 超预算与发布后 | 可在已同步线程里读币种、报价和交付要求，按上限拟还价。已登记作品可按投放标签查趋势。[E20 · 会话](https://github.com/iftechio/easykol-skills/blob/ba9f97ef5d250b1accc82f2f0f7057880e675980/skills/easykol/references/email.md) [E23 · 趋势](https://github.com/iftechio/easykol-skills/blob/ba9f97ef5d250b1accc82f2f0f7057880e675980/skills/easykol/references/tracked-videos.md) | 超限时停在拟稿与确认。没有证据表明网页会统一强制拦住所有超额承诺。内容发布、付款或订单也不由这两个操作证明。 |

**如何决定一个人能否入选**　 假设甲的原片里能听到英语讲解、看到涂抹动作，发布时间也合格，可进入候选。乙只有文案说用过，画面不可查，记「待核上脸」。丙原片从拆封到结束只有摆拍，如果没有另一条在时限内满足条件的作品，就不进入这次名单。三例是推演。官方给出的证据结构支持把创作者 ID、任务、作品、时间、字段原值与 AI 解读分开。若视频报告没有时间码，报告也不应编造片段位置。[E15 · 逐项核验](https://github.com/iftechio/easykol-skills/blob/ba9f97ef5d250b1accc82f2f0f7057880e675980/skills/easykol/references/creator-match-review.md)

## 3　第二轮究竟继承了什么

### 换条件与接着翻页是两件事

英文帮助把稳定搜索、精准搜索、标签、关键词列成四个选项。[官方模式说明](https://easykol.com/en/blog/choose-creator-search-mode) 另把使用历史数据和先刷新再核对列为部分流程内的选择。Skill 将它们组织成五类命令模式。网页入口数、数据刷新方式、API 模式数分别描述不同层面。[E04 · 网页步骤](https://easykol.com/en/help/ai-creator-search) [E11 · 模式明细](https://github.com/iftechio/easykol-skills/blob/ba9f97ef5d250b1accc82f2f0f7057880e675980/skills/easykol/references/search-modes.md)

| Skill 模式 | 一批目标 | 拿到什么，何时需要复核 |
|---|---:|---|
| fast | 40 | 先用存量数据和文字相关性，交付后再更新。适合快速审一批，指标可能有时差。 |
| standard | 30 | 按画像相关性寻找，再刷新、剔除不合硬条件的账号。 |
| beta | 30 | 适合有具体商品和画面要求的简报。可以增加视觉筛选，仍须给出具体作品证据。 |
| tag、keyword | 历史 40，实时 30 | 按指定标签或词找，不自动改写。要求「确实出现在某个 Instagram 话题页」时，应改用平台来源采集。[E14 · 平台来源](https://github.com/iftechio/easykol-skills/blob/ba9f97ef5d250b1accc82f2f0f7057880e675980/skills/easykol/references/crawlers.md) |

上表是文档目标。实际数量看任务报价和交付。Fast 或 Standard 会先免费给出两组建议，分别是关键词和标准标签。可以拒用其中一组。除非已有最终清单或用户明确委托选择，给预算并不等于同意 AI 替人定词。若首次召回包含大量开箱，本题的第二次输入可改为“英语讲解精华涂抹过程，镜头中看到本人把精华涂到脸上，排除只开箱和陈列”。这句话用于说明纠偏动作，未拿到解析结果。[E11 · 报价](https://github.com/iftechio/easykol-skills/blob/ba9f97ef5d250b1accc82f2f0f7057880e675980/skills/easykol/references/search-modes.md) [E12 · 选词规则](https://github.com/iftechio/easykol-skills/blob/ba9f97ef5d250b1accc82f2f0f7057880e675980/skills/easykol/references/search-workflow.md)

- **只缺数量时**，先免费读已存结果页。耗尽后从最新完成任务续搜，继承原条件，按授权的批次上限补齐。任务结果能读时，结算还有可能在处理中。[E12 · 续查](https://github.com/iftechio/easykol-skills/blob/ba9f97ef5d250b1accc82f2f0f7057880e675980/skills/easykol/references/search-workflow.md)
- **需要改变内容标准时**，发起同一轮的新查询，使用新的提交标识，保留轮次标识。旧任务已经展示过的账号可能不会重新返回，因此还要对原有候选重新核证。仅点击 NO 不能证明系统学会了「不要纯开箱」这条新要求。[E11 · 轮次规则](https://github.com/iftechio/easykol-skills/blob/ba9f97ef5d250b1accc82f2f0f7057880e675980/skills/easykol/references/search-modes.md) [E05 · 项目规则](https://easykol.com/en/help/exclude-creators)
- **需要核实具体来源时**，指定 Instagram 话题、站内词、关注列表、粉丝列表、被标记或推荐列表时，官方另给来源采集流程。TikTok 有音乐来源。后台“全量”任务也可能受平台或翻页限制，需要看停止原因。[E14 · 来源采集](https://github.com/iftechio/easykol-skills/blob/ba9f97ef5d250b1accc82f2f0f7057880e675980/skills/easykol/references/crawlers.md)

### 同一个人可能被五种机制处理

| 记录范围 | 到底排掉什么 | 可能继续出现的情况 |
|---|---|---|
| 同一项目 | 标为 Collect 或 NO 的账号不再推荐。[E05 · 项目历史](https://easykol.com/en/help/exclude-creators) | 换项目仍可出现。把已拒候选重新加入收藏时，官方收藏接口保留原 NO，不宜假设已自动恢复。[E18 · 收藏](https://github.com/iftechio/easykol-skills/blob/ba9f97ef5d250b1accc82f2f0f7057880e675980/skills/easykol/references/creator-workflows.md) |
| 企业空间 | 自动排除按账号设置覆盖同事近期收藏或合作对象。上传永久排重名单时，每行一个主页或作品链接，每次最多 1,000 个。[E05 · 上传](https://easykol.com/en/help/exclude-creators) [E26 · 企业权益](https://easykol.com/zh/pricing) | 自动排重时长未统一公开。只有邮箱的旧表不能直接套用这个链接输入框。 |
| 同一用户的一轮 V2 搜索 | 已完成任务的**全部可见账号**都会被后续查询排除，哪怕人只读过第一页。[E11 · 搜索轮](https://github.com/iftechio/easykol-skills/blob/ba9f97ef5d250b1accc82f2f0f7057880e675980/skills/easykol/references/search-modes.md) | 跨平台账号仍分开，换同事、换新项目和换轮次都要重新核对范围。 |
| Skill 的相似查找 | 独立的近期已见窗口，默认 3 天，可设为 0 关闭。[E13 · 相似筛选](https://github.com/iftechio/easykol-skills/blob/ba9f97ef5d250b1accc82f2f0f7057880e675980/skills/easykol/references/search-filters.md) | 此处天数不适用于企业自动排除，也没有证明跨平台识别真人。 |
| 真实收件人 | 批量发信前要合并重复邮箱、检查历史及退订。按完整邮箱反查可能对应多个账号。[E16 · 精确匹配](https://github.com/iftechio/easykol-skills/blob/ba9f97ef5d250b1accc82f2f0f7057880e675980/skills/easykol/references/creator-evaluation.md) [E22 · 收件表](https://github.com/iftechio/easykol-skills/blob/ba9f97ef5d250b1accc82f2f0f7057880e675980/skills/easykol/references/email-web.md) | 同一经纪邮箱可对应多位达人，同一达人也可能留多个邮箱。文档把最终核验交给操作者，未证实后台会全部拦截。 |

**一次容易漏人的改词。** 假设首个任务已完成，产生 30 个可见账号，运营看到第 10 个就改词。同轮下一次搜索会跳过后面 20 个尚未人工看的账号。为判断新条件是否更精准，既要看第一轮剩余的人，也要记录第二轮新增的人。简单比较两次命中数会混入排重影响。此例是按搜索轮规则作的推算。[E11 · 搜索轮说明](https://github.com/iftechio/easykol-skills/blob/ba9f97ef5d250b1accc82f2f0f7057880e675980/skills/easykol/references/search-modes.md)

## 4　看懂推荐与受众数字

**Instagram 的“平均”容易看错。** 在 V2 检索里，Instagram 的 `avg` 指平均点赞，播放要用单独的 `view` 范围，还可选择播放中位数。相同的 `avg` 在 TikTok 和 YouTube 指平均播放。画像中位值在有数据时取至多 10 条非置顶作品。近期作品接口默认取 20 条、最多 60 条，是另一份样本。查到已收录主页但作品为空仍可能收费，不能据此认定停更。[E13 · 筛选字段](https://github.com/iftechio/easykol-skills/blob/ba9f97ef5d250b1accc82f2f0f7057880e675980/skills/easykol/references/search-filters.md) [E16 · 数据样本](https://github.com/iftechio/easykol-skills/blob/ba9f97ef5d250b1accc82f2f0f7057880e675980/skills/easykol/references/creator-evaluation.md)

**美国受众要单独查。** 官网画像样例里，美国占 34%，T1 市场占 49%。把后一项当成美国占比，会高估 15 个百分点。它是官网示意数字，与前文的精华任务没有共同样本。[E02 · 官网演示](https://easykol.com/zh)

| 检查对象 | 官方列出的范围 | 不能证明什么 |
|---|---|---|
| 轻度受众筛查 | 登录网页，选市场，单批最多 100 个三平台账号。裸 `@账号` 默认按 TikTok 解读，Instagram 要用 `ig:@账号` 或主页。报告列目标市场占比、风险市场、样本量与抽样方式。[E17 · 轻度筛查](https://github.com/iftechio/easykol-skills/blob/ba9f97ef5d250b1accc82f2f0f7057880e675980/skills/easykol/references/lite-audience.md) | Instagram 可能抽取点赞者地区。样本覆盖与全体粉丝不同。 |
| 账号与单帖受众 | [网页受众产品页](https://easykol.com/zh/influencer-audience-analytics) 将账号和单帖分开，批量工具标注最多 50 个链接。Skill 完整画像则按人提供 1、2、6 倍采样档，默认 2 倍，30 天内同档或高档已有结果可复用。[E16 · 完整画像](https://github.com/iftechio/easykol-skills/blob/ba9f97ef5d250b1accc82f2f0f7057880e675980/skills/easykol/references/creator-evaluation.md) | 不能把 50 与轻度筛查的 100 当同一个上限。18–25、25–45 等区间也无法精确推出 25–40 岁占比。 |
| 独立假粉检查 | TikTok 对粉丝抽样，Instagram 对点赞者抽样，YouTube 从评论者找信号。低互动账号可能没有可报告画像。[E18 · 抽样来源](https://github.com/iftechio/easykol-skills/blob/ba9f97ef5d250b1accc82f2f0f7057880e675980/skills/easykol/references/creator-workflows.md) [E01 · 插件 FAQ](https://easykol.com/en/extension) | 同名风险值的分母不同，不能直接按同一尺度给三平台排序。 |
| 画面、声音与传播 | 官方的视听分析针对 20 分钟内的 TikTok、Instagram 视频，可问具体动作、脚本、字幕。普通视频指标另查，Instagram 的纸飞机分享与双箭头转发分列。[E29 · 视频内容](https://github.com/iftechio/easykol-skills/blob/ba9f97ef5d250b1accc82f2f0f7057880e675980/skills/easykol/references/video-analysis.md) [E16 · 指标](https://github.com/iftechio/easykol-skills/blob/ba9f97ef5d250b1accc82f2f0f7057880e675980/skills/easykol/references/creator-evaluation.md) | 读取播放量不证明视频内容。空字段不能按零处理。该视听功能未包含 YouTube 视频与评论。 |

## 5　只想看三份稿件，哪些操作会真的发信

网页项目与邮件收件表是两种对象。从项目发起批量邮件能保留账号与项目关系。外部表格也可整列粘贴邮箱，或按昵称、邮箱、主页三列粘贴，跳过表头。粘贴到非空行会覆盖原值。只有邮箱时，系统还可能从地址推断称呼。官网给「批量查邮箱与数据」标注单次最多 500 条链接，这个数不代表每个邮箱每天可以发 500 封。[E19 · 批查说明](https://easykol.com/zh/influencer-email-finder) [E22 · 收件表](https://github.com/iftechio/easykol-skills/blob/ba9f97ef5d250b1accc82f2f0f7057880e675980/skills/easykol/references/email-web.md)

| 业务动作 | 指引和公开代码能确认的后果 |
|---|---|
| 给我看看三封 | 可由操作者自己的 AI 根据核验过的作品写本地稿。也可明确使用 EasyKOL 付费起草，提供简报或模板与创作者标识。后者可参考最近最多 10 条作品与既有标签，返回主题、正文及可用的依据。[E20 · 官方起草说明](https://github.com/iftechio/easykol-skills/blob/ba9f97ef5d250b1accc82f2f0f7057880e675980/skills/easykol/references/email.md) [授权边界](https://github.com/iftechio/easykol-skills/blob/ba9f97ef5d250b1accc82f2f0f7057880e675980/skills/easykol/references/outreach-workflow.md) |
| 审过原稿，或改过一句 | 保持原稿可用 `draftId` 交给单封发送。已修改则走复核后的自定义主题和正文。公开客户端会拒绝用原稿 ID 再覆盖正文或模板。发信另需确认。[E21 · 客户端源码](https://github.com/iftechio/easykol-skills/blob/ba9f97ef5d250b1accc82f2f0f7057880e675980/cli/src/email.ts) |
| 点「测试邮件」 | 按网页指引，普通测试会先保存模板，再把邮件及配置的跟进副本立即发给登录账号。个性化开场预览中的发送按钮也会保存并寄出。只看文字应停留在预览。[E22 · 网页副作用](https://github.com/iftechio/easykol-skills/blob/ba9f97ef5d250b1accc82f2f0f7057880e675980/skills/easykol/references/email-web.md) |
| 确认批量计划 | 确认即建计划，立即发送可随排队开始。检查单邮箱或轮换池、抄送、收件人数、间隔、时区和跟进。网页预约使用相对提交时间的整数小时。日限额修改会保存，模板编辑器里选常规发件人还会改变默认邮箱。[E22 · 计划配置](https://github.com/iftechio/easykol-skills/blob/ba9f97ef5d250b1accc82f2f0f7057880e675980/skills/easykol/references/email-web.md) |
| 计划已经入队，后来又改模板 | 文档称系统在发送时读取保存的模板和跟进序列，个性化开场可能变化。每行不能任意覆盖独立主题和正文。若要求三封字句完全固定，单封审定稿比可变的共享模板更容易对应审核结果。[E20 · 模板](https://github.com/iftechio/easykol-skills/blob/ba9f97ef5d250b1accc82f2f0f7057880e675980/skills/easykol/references/email.md) [E22 · 队列](https://github.com/iftechio/easykol-skills/blob/ba9f97ef5d250b1accc82f2f0f7057880e675980/skills/easykol/references/email-web.md) |

**可以先出稿让人复核。** 没找到必须由另一位主管批准、按版本冻结整批正文、审批后所有改动自动退回的规则。

### 没回复、报价过高与发送结果不明

1. **没回复。** 首封成功并能关联原会话后，系统可按天生成跟进计划。主题沿用首封，是否已回复依赖同步结果。跟进工作台按项目看线程、阶段、备注，支持人工或批量处理。收件箱可以只同步指定邮箱，邮件追踪中的更新回复状态则可能同步该用户所有邮箱。[E20 · 自动跟进](https://github.com/iftechio/easykol-skills/blob/ba9f97ef5d250b1accc82f2f0f7057880e675980/skills/easykol/references/email.md) [E22 · 跟进工作台](https://github.com/iftechio/easykol-skills/blob/ba9f97ef5d250b1accc82f2f0f7057880e675980/skills/easykol/references/email-web.md)
2. **报价超预算。** 例如对方回信报 1,500 美元，团队授权上限为 1,000 美元。会话分析能抽取报价、币种、交付内容和未定条款，拟还价操作可接收币种、金额上限和目标金额。此时交接原始回信、差额及草稿，等明确决定。原线程回复仍需核对收发人并取得授权。示例金额来自本题推演。[E20 · 回信与拟还价](https://github.com/iftechio/easykol-skills/blob/ba9f97ef5d250b1accc82f2f0f7057880e675980/skills/easykol/references/email.md) [E21 · 独立命令](https://github.com/iftechio/easykol-skills/blob/ba9f97ef5d250b1accc82f2f0f7057880e675980/cli/src/email.ts)
3. **返回超时。** 先按原请求编号查状态和记录，不重复提交。单封需要可识别回执、`ACCEPTED` 和有效发信时间才算已提交。缺时间时，即使旧字段是 SENT 也要保留未确认。批量则按收件人、发件人、模板、创建时间核对队列记录。计划、提交、进收件箱、实际阅读各需不同证据。[E21 · 提交校验](https://github.com/iftechio/easykol-skills/blob/ba9f97ef5d250b1accc82f2f0f7057880e675980/cli/src/email.ts) [E22 · 详情核对](https://github.com/iftechio/easykol-skills/blob/ba9f97ef5d250b1accc82f2f0f7057880e675980/skills/easykol/references/email-web.md)

### 第二个人接手时，权限取决于对象

- **项目名单。** 分享默认是 7 天的只读快照，可在企业内查看，另有公开链接和撤销选项。修改收藏之后需刷新分享才能反映新名单。网页搜索保存的候选有待审、收藏、超级收藏和 NO 四种状态，此处的待审指人选。个人收藏可按 1、7、30 天导出，搜索任务导出默认不含邮箱。[E18 · 收藏与分享](https://github.com/iftechio/easykol-skills/blob/ba9f97ef5d250b1accc82f2f0f7057880e675980/skills/easykol/references/creator-workflows.md) [E13 · 搜索导出](https://github.com/iftechio/easykol-skills/blob/ba9f97ef5d250b1accc82f2f0f7057880e675980/skills/easykol/references/search-filters.md)
- **共享模板。** 写入企业共享首封模板需要管理员。阶段跟进模板只能由创建者更新。对有权访问的共享自动跟进序列，成员配置可能影响同事尚未发送的步骤，甚至为既有会话新增后续发送。应按三个对象分别判断权限。[E20 · 模板权限](https://github.com/iftechio/easykol-skills/blob/ba9f97ef5d250b1accc82f2f0f7057880e675980/skills/easykol/references/email.md)
- **邮件数据。** 企业统计由管理员看。个人 CSV 最多导出 5 万条顶层记录，跟进邮件另开行，因此导出行数不能直接做独立触达人数。图片加载方式影响打开记录，回复取决于同步时间。[E22 · 统计说明](https://github.com/iftechio/easykol-skills/blob/ba9f97ef5d250b1accc82f2f0f7057880e675980/skills/easykol/references/email-web.md)
- **投后数据。** 价格页列出短链、视频追踪、成本录入和 CPM。对已登记的作品，Skill 可免费按投放标签、平台、作者及 UTC 发布日期查列表。个人与企业里同名标签可能同时命中。查趋势需要追踪记录 ID，每次最多 20 个，且只能取本人记录，团队列表里看得到的行也可能没有历史数据权限。[E26 · 投后权益](https://easykol.com/zh/pricing) [E23 · 历史曲线](https://github.com/iftechio/easykol-skills/blob/ba9f97ef5d250b1accc82f2f0f7057880e675980/skills/easykol/references/tracked-videos.md)

厂商将 [微达人寄样](https://easykol.com/zh/micro-influencer-platform) 列为场景，公开流程具体写到筛选、验号、邀约与跟进。未核得从邮件自动生成寄样单、物流签收、验收付款及订单归因的连续记录。此题发布后能讨论作品、互动与已有追踪样本，不能据此得出销售回报。

## 6　买的是什么，哪些动作另计费

两个入口都提供免费档，支持有限找人和邮箱解锁，列有项目、邮件及 API/Skill 入口。批量查询商务邮箱需要付费会员。共享标签与达人库、排除同事近期收藏、企业永久排重、不限子账号、成员每日用量限制属于各自的两档团队方案。经营美国市场不决定购买账户适用的币种。[E26 · 中文价目](https://easykol.com/zh/pricing) [E27 · 英文价目](https://easykol.com/en/pricing)

| 入口 | 个人月付 | 团队年付 | 大团队年付 |
|---|---|---|---|
| 中文人民币 | 个人 ¥300 含 50 积分。订阅后可 ¥200 再购 50 | 小型企业 ¥2,200 含 800 | 中型企业 ¥22,000 含 10,000 |
| 英文美元 | Plus $50 含 50，Pro $100 含 150 | Team $500 含 1,000 | Enterprise $5,000 含 11,000 |

**10 位候选人和 3 封待审邮件需要多少积分？** 下列各项都可以单独选择。假设已有 10 个互不重复的主页，均为首次成功查询，其中 3 人采用 EasyKOL 付费写信。搜索轮、旧名单导入和其他可选核验未计入。

| 选择 | 示例积分 | 成立条件 |
|---|---:|---|
| 10 人轻度受众 | 1.00 | 计费已开启，10 人未命中缓存，每人 0.1。[E17 · 轻度受众](https://github.com/iftechio/easykol-skills/blob/ba9f97ef5d250b1accc82f2f0f7057880e675980/skills/easykol/references/lite-audience.md) |
| 10 个主页批量查邮箱 | 0.20 | 付费会员，每 5 条去重链接收 0.1，不足一组向上取整。已有邮箱则未必需要。[E26 · 邮箱计价](https://easykol.com/zh/pricing) |
| 3 份 EasyKOL 个性化草稿 | 0.15 | 每份成功草稿 0.05。自有 AI 写作不触发这项调用。[E21 · 草稿收费](https://github.com/iftechio/easykol-skills/blob/ba9f97ef5d250b1accc82f2f0f7057880e675980/cli/src/email.ts) |
| **以上三项合计** | **1.35** | 为条件算例，不含真人复核、无效地址损耗及搜索。 |
| 改做 10 人完整画像 | 20.00 | 按[官网 Skill 区每次 2 分 · V11](https://easykol.com/zh)和默认 2 倍档试算，均无可复用报告。若用其替换第一行，三项合计 **20.35**。[E16 · 画像档位](https://github.com/iftechio/easykol-skills/blob/ba9f97ef5d250b1accc82f2f0f7057880e675980/skills/easykol/references/creator-evaluation.md) |
| 另分析 10 条可支持的视频 | 5.00 | 每项新受理任务 0.5，人工自行看原片可省去该项。[E29 · 视频分析](https://github.com/iftechio/easykol-skills/blob/ba9f97ef5d250b1accc82f2f0f7057880e675980/skills/easykol/references/video-analysis.md) |

[Similar 每次 1 积分 · V11](https://easykol.com/zh)，任务内普通收藏免费，SuperLike 再找一次另加 1。V2 搜索按批报价，文档常见示例普通 1、高级筛选 2，结果为零需等结算确认退款。技能使用网站会员余额，并要求先确定本次任务的预算上限。文档另有本地搜索默认两小时 5 任务点的保护设置。两者都不表示用户每天只有 5 积分。文案风险检测另计，账号前 10 次成功检测免费，之后每次 0.01 任务点。客户端将会话分析和拟还价标为免费。[E21 · 邮件动作计费](https://github.com/iftechio/easykol-skills/blob/ba9f97ef5d250b1accc82f2f0f7057880e675980/cli/src/email.ts) [E25 · 额度说明](https://github.com/iftechio/easykol-skills/blob/ba9f97ef5d250b1accc82f2f0f7057880e675980/skills/easykol/references/quota-heuristics.md) [E26 · 价目 FAQ](https://easykol.com/zh/pricing)

**浏览卡片是否扣费仍有疑问。** 插件 FAQ 说浏览卡片和视频分析免费，价格表则将主页分析卡列为消耗积分。付费档的人工邮箱解锁写有正常频率不限量条款，插件 FAQ 又把自动查询列为扣点动作。需要按浏览、主动解锁、自动查询、批量查找四个动作分别核对余额变化。不能承诺安装后全部免费。[E01 · 插件 FAQ](https://easykol.com/en/extension) [E26 · 中文价目](https://easykol.com/zh/pricing) [E27 · 英文价目](https://easykol.com/en/pricing)

## 7　来自使用者的反证

一份署名 @tinyray1314 的[使用记录镜像 · V14](https://www.jxxy.net/ai/articles/tinyray1314-2038637705320628530/)提供了有用的分工细节。作者称小团队同时使用两种插件，看重邮件模板、批量录入、定时发送和跟踪，仍用飞书表格管线索。它说明了为什么可能只采用其中几个步骤。原帖和付费身份未独立核验，文章当时的免费描述不能覆盖现行查询和草稿计费。

Chrome 商店本次读取显示版本 **5.3.6**，更新于 2026 年 12 月 12 日，页面列示 20K 用户、3.8 分和 36 个评分。此处只描述插件商店。未取得网站活跃、付费团队数或使用留存。[E09 · 商店详情](https://chromewebstore.google.com/detail/easykol-find-similar-crea/lghnjiiijkmgpgafgehpahncpcpfmkbp)

[Chrome-Stats 的可读评论](https://chrome-stats.com/d/lghnjiiijkmgpgafgehpahncpcpfmkbp/reviews)（E28）列出 28 条，公开区能查看 10 条正文，日期从 2025 年 7 月 24 日到 2026 年 12 月 9 日。按涉及的具体任务选取以下线索，未将平台摘要、评分与评论重复计数。

| 日期与材料 | 经验指向 | 能改变的判断 |
|---|---|---|
| 2026-03-13 英文评论 | 自述比较多款工具后，认为按相似账号继续找人最有用。 | 支持把相似扩展作为值得单独验证的任务，无法推算命中率。 |
| 2026-02-14 英文评论 | 个人使用者称 Instagram 候选偏少、质量不理想，说明难理解。 | 直接限制「相似结果能稳定交足 10 位美区合格创作者」的推断。缺关键词、套餐及当时版本，不能据此认定当前检索失败。 |
| 2026-12-04 中文评论 | 肯定迭代速度与开发者协助。 | 说明存在支持体验较好的个案，不能代替自助场景可用性测试。 |
| 2026-11-27 与 12-09 英文评论 | 两条都抱怨免费版改版后要额外点击不可用频道，其中一条还记有早先对查邮箱的肯定。 | 两条高度雷同，且 11 月的日期与正文提到 12 月更新不一致。按一个疑点处理，不计作两名独立证人。 |

**适用范围。** 如果团队的难题是重复找人、同事接手时丢失名单和发信上下文，EasyKOL 有具体的项目、排重和邮件对象可查。若验收要求逐人证实上脸、三封邮件逐字锁定、超额报价强制拦截并核对团队全部投后曲线，现有公开证据只能支撑部分步骤。最能改变判断的复测，是用两个有权账号和一组含重复链接、共用邮箱与拒联原因的测试数据，核对改词后旧候选是否遗漏、第二人看得到哪些记录、预览后模板变更影响哪些排队邮件。无需对外发送来验证前两项。

[本篇证据卡](../evidence/raw_notes/easy.jsonl)保存逐条来源、观察日期、方法和限制。评论链接在本次网页读取中可展开正文，单独用脚本检查时返回 403，复查可能受站点访问条件影响。
