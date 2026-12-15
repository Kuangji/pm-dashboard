# 四款达人营销工具，分别能把工作做到哪一步

**hiCreator · MossReels · AllyNext · EasyKOL**  
独立产品调研　2026 年 12 月 15 日，北京时间

[按任务交互对照](index.html)　[下载四家对照表](competitors/matrix.csv)　[查看 50 项判断与反证](index.html#findings)　[查 28 项旧结论](reference/prior-review.md)　[看原始界面和出处](evidence/walkthroughs.md)

## 一页结论

**同样在做达人营销，四款工具最有用的产物各不相同。** hiCreator 能围绕一笔合作安排人做决定，MossReels 能把商品追到具体作品，AllyNext 能复用一套团队做事方法，EasyKOL 能让下一轮找人沿用上一轮的记录。按“有没有 AI 搜索、邮件、团队功能”打勾，会漏掉这些差异。

| 手头最急的问题 | 优先研究的产品 | 最有用的产物 | 从哪个信号开始要谨慎 |
|---|---|---|---|
| 报价改了两轮，签哪版、哪条视频能放款？ | [hiCreator](competitors/hicreator.md) | 原信和条款并排，交付按视频拆开，脚本按段、成片按秒留意见 | 演示确认意向不等于签约，资金和工具积分分开。[报价实景](assets/hi-quote.png) · [多项交付](https://hicreator.ai/zh/help-center/multiple-deliverables) |
| 一件产品到底被谁展示过，能否看到原片？ | [MossReels](competitors/mossreels.md) | 商品编号、关联账号、购物链接、原片相互核对 | 高历史量不保证近期仍在推广，提及不证明付款。[眼贴商品](https://mossreels.com/zh/products/B0F4KL36PX) · [原片](https://www.instagram.com/reel/Dckwe9_s3zo/) |
| 多个店每天按相同标准筛人、拟信、交人审批？ | [AllyNext](competitors/allynext.md) | 把资料、规则、触发时间和审批组织成可复用的助理 | 邮件有指南，私信与定邀开放有分歧。[操作说明](https://www.allynext.com/tools/product-guide) · [工作台示例](https://www.allynext.com/tools/practice-cases/creator-outreach) |
| 第一批人不合适，怎么换方向又不重看老账号？ | [EasyKOL](competitors/easykol.md) | 从种子扩展，按任务续查，分开记录项目筛选、企业排除、作品依据和邮件 | 同轮可能漏看已排除的人，导入的已联系状态不证明已发信。[检索批次](https://github.com/iftechio/easykol-skills/blob/ba9f97ef5d250b1accc82f2f0f7057880e675980/skills/easykol/references/search-modes.md) · [排除规则](https://easykol.com/en/help/exclude-creators) |

**最值得保留的四个判断**

1. **内容研究和近期招募可以得出相反结论。** 本轮查到一条眼贴上脸作品，适合做拍摄参考。按近期精华推广的要求，应当排除。
2. **找人有两种纠偏。** hiCreator 让人改“什么样的人才对”，EasyKOL 还要决定“已出现的人下一次要不要再看”。一个解决相关性，一个控制重复和漏看。[样例反馈](https://hicreator.ai/zh/help-center/review-ai-recommendations) · [同轮搜索](https://github.com/iftechio/easykol-skills/blob/ba9f97ef5d250b1accc82f2f0f7057880e675980/skills/easykol/references/search-workflow.md)
3. **可复用的规则与可交接的合作记录是两项能力。** AllyNext 的企业审批把一套做法发给团队。hiCreator 的待办把经办人带回一笔具体的报价或合同。二者都需要另核接手人能否读到原信。[组织资产](https://www.allynext.com/tools/product-guide) · [项目待办](https://hicreator.ai/help-center/daily-todos)
4. **“生成草稿”“创建计划”“邮件送达”至少有三道关。** EasyKOL 批量发送可能再读模板。AllyNext 的教学图甚至无法用公开数字对齐收件人数。对外沟通前，应该能在同一条记录里找到收件人、最终文本和实际回执。[队列说明](https://github.com/iftechio/easykol-skills/blob/ba9f97ef5d250b1accc82f2f0f7057880e675980/skills/easykol/references/email-web.md) · [任务截图](assets/ally-class-send.png)

## 四款产品把工作放在哪里

| 产品 | 入口和工作空间 | 最适合的使用者及任务 | 换入口时会丢掉什么 |
|---|---|---|---|
| hiCreator | [hiLab 单项查询](https://hicreator.ai/zh/help-center/ai-search)、[Auto 项目](https://hicreator.ai/zh/help-center/project-brief)、[浏览器扩展](https://chromewebstore.google.com/detail/hicreator%E2%80%94-find-analyze-c/bfodeonngpdcmpphamccikapjkkffdip)，另有 [API](https://hicreator.ai/zh/api-docs) 和 [外部助手工具](https://raw.githubusercontent.com/Archivev/hicreator-agent/main/skills/hicreator/SKILL.md) | 同时盯多位达人的项目经办人。搜索时可单独查人，谈合作后能回到每位创作者的条款和交付 | 扩展适合查看主页和单封预览。群发、管理模板和内容追踪回到网页。能查到人也未必有 Auto 权限 |
| MossReels | 美区 Instagram Reels 的[商家](https://mossreels.com/zh/merchants)、[商品](https://mossreels.com/zh/products)、[达人](https://mossreels.com/zh/creators)和[视频](https://mossreels.com/zh/videos?sort_by=3)入口。榜单与详情互相跳转 | 需要做选品研究或内容策划的人。可以从某件商品、某个账号或一个视频反向查另外两类对象 | [达人导出](https://mossreels.com/zh/pricing)只能带走相应字段。同品关系和具体镜头还要保留链接与核查依据。[收录口径](https://mossreels.com/zh/data-methodology)不包含真实订单 |
| AllyNext | [Mac / Windows 客户端](https://www.allynext.com/)里选专家，搭配知识库、技能和连接器。企业后台管理[审批](https://www.allynext.com/tools/product-guide)与[席位](https://www.allynext.com/tools/product-guide) | 有固定选人规范、多人跨店执行的电商团队。达人、选品、商品页和内容生产能共用一部分业务资料 | 同事获得已发布的助理后，仍要单独核对邮箱、店铺和知识库权限。操作日志也未必能还原原始对话 |
| EasyKOL | [插件](https://easykol.com/en/extension)跟随主页，[工作台](https://easykol.com/zh/influencer-discovery-tool)集中搜人和筛人，[Skill](https://github.com/iftechio/easykol-skills/blob/ba9f97ef5d250b1accc82f2f0f7057880e675980/skills/easykol/references/search-modes.md)管理轮次，另有[飞书表格回填](https://github.com/iftechio/easykol-skills/blob/ba9f97ef5d250b1accc82f2f0f7057880e675980/skills/easykol/references/feishu-workflow.md) | 经常从已有账号扩展、反复筛选并分批联系的人。同一候选可以分别保留检索、项目决定和后续通信 | 网页、技能和表格保留的信息不同。回填前要核对行与当前链接，名单状态和[邮件记录](https://github.com/iftechio/easykol-skills/blob/ba9f97ef5d250b1accc82f2f0f7057880e675980/skills/easykol/references/email-web.md)也要分开看 |

**比较这四种产品形态，可以先问下一次打开时还能接着做什么。** 接着谈上一封报价看合作记录，复现一条同品内容看原作链接，让另一组人照章执行看规则和权限，扩新名单时则看检索轮次与已有结果。下面按同一业务题检查这些差别。

## 这轮怎么做

研究对象固定为这四款产品。主场景是中国出海团队面向美国推广一款护肤精华。按 2026 年 11 月 16 日至 12 月 15 日、含首尾共 30 个自然日，找 Instagram 上有英语同类使用演示的创作者。必须能回查原作，排除旧库与拒联，保留缺证，目标交付 10 位候选和 3 封待审稿。然后把要求从“展示产品”收紧到“看得到上脸过程”，换人接手，遇超预算报价时暂停，最后复核发片。另看各产品自己最擅长的任务。[完整问题与方法](02_source_plan.md)

这是一组固定验收问题。**只有 MossReels 的公开数据页在本次拿到了可回查的真实作品。** 另三家走查公开示例、入口和规则，未在四个付费工作区同题跑完。没有上传客户名单、购买、接入邮箱店铺、外发或支付。可交付范围与产品质量分开评价。原项目仅进入[历史复核](reference/prior-review.md)。

| 本文用语 | 能证明的范围 |
|---|---|
| 实测 | 本轮亲自触发并看到的界面、列表、跳转或公开原片。真实列表仍可能有缺失或延迟 |
| 演示 | 固定样例、官方课件或本次操作过的展示页。数字只适用于示例 |
| 文档、价目 | 官方规则、公开代码、指引或当日价格表。未用真实账户测扣费与效果 |
| 分歧、受限、待证 | 来源范围不一致、实际走到权限边界、证据仍不足。均不能简单解释为产品没有这个能力 |

## 同一道题的四个分岔

### 1　先有商品，还是先有一批人

**先有商品。** 在 MossReels 的[商品榜](https://mossreels.com/zh/products)，按带货人数与累计播放分别看前 20 个商品，两组没有一件重叠。每件商品关联达人数的中位数从 **20.5 变为 4**。按播放排的前 20 个结果只出现 9 个不同商家显示名。要拓展作者线索，先按商品覆盖面找样本更合适。要看高曝光的内容形式，再换成播放排序。这里只比较商品，未把一个人带多个商品重复相加。[首屏记录和复算口径](evidence/walkthroughs.md)

实际键入 `serum`，下拉分别显示 65 个达人、420 件商品、248 条视频。视频首页 20 条只有 **15 个账号**。下拉预览前四条日期均早于 11 月 16 日，第三条是护发精华。切到“最新发布”，页面选中该项却仍标相关度，20 个视频链接及其顺序完全相同。清掉关键词再换最新和播放排序，首屏才整组换掉。不能拿 248 条当作 248 名近期合格达人。[关键词实景](assets/moss-serum.png) · [换序后](assets/moss-serum-new.png) · [复现入口](https://mossreels.com/zh/videos?keywords=serum&sort_by=3)

**先有喜欢的账号。** EasyKOL 新版说明允许至多 10 个种子，可分别按标题或封面找相似。适合寻找同一选题或视觉结构。hiCreator 还允许从描述、账号或画面出发，跟踪筛选条件，区分平均、中位表现。两家都能研究竞品合作，公开材料也都区分“明确披露、合作迹象、仅提及”。这项分类不能单独证明任何一家的排他优势。[EasyKOL 找相似](https://easykol.com/zh/find-similar-creators) · [竞品报告样图](https://easykol.com/zh/competitor-influencer-finder) · [hiCreator 搜索](https://hicreator.ai/zh/help-center/ai-search) · [合作分类](https://hicreator.ai/zh/help-center/competitor-results)

**先有 TikTok 店铺运营标准。** AllyNext 教学图用美国、Beauty & Personal Care、粉丝 1 万至 10 万和近 28 天 GMV $1,000–$10,000 筛选。这里的销售维度有助于找电商合作对象。它不能代替 Instagram 近 30 天的精华作品证据。厂商提及 Reels 数据，具体达人指南仍以 TikTok 任务为主。[筛人图](assets/ally-class-filter.png) · [发布资料](https://news.marketersmedia.com/allynext-introduces-the-worlds-first-ai-business-assistant-built-for-global-ecommerce-sellers-and-brands/89207595) · [建联步骤](https://www.allynext.com/tools/product-guide)

### 2　怎样把“像这类人”变成“这人确实做过”

这次从 GONIM 眼贴入手，在三个产品入口跟踪同一公开账号。下表按查到的对象归纳。

| 步骤 | 看到的结果 | 如何处理 |
|---|---|---|
| [MossReels 商品](https://mossreels.com/zh/products/B0F4KL36PX) → [作者](https://mossreels.com/zh/creators/33188857009) | 40 人、102 条、热推 94 分。最近活跃 103 天前，趋势切 90 天与 28 天，新增达人和内容均为 0 | 标为有历史内容。另查发布日期，不把 102 条当近期供给 |
| [视频详情](https://mossreels.com/zh/videos/3973514005631433960) → [Instagram 原片](https://www.instagram.com/reel/Dckwe9_s3zo/) | 商品编号一致。关联信号由购物链接 1、账号提及 1、话题 5 构成。约 15.5 秒按贴，19 秒可见已贴好 | 人工确认有使用动作。MossReels 标注 2026 年 8 月 28 日，品类为眼贴，不纳入近期精华名单 |
| [hiCreator 互动率工具](assets/hi-instagram.png) | 同账号查询显示需 2 分，提示登录或充值 | 停在出结果前，不能拿两个工具的互动率做对比 |
| [EasyKOL 邮箱预检](assets/easy-precheck.png) | 同主页进入登录后核价提示，正式批查需会员 | 未取联系方式。看到公开作品不能推导可发信 |
| AllyNext 的 Instagram 入口 | 所核资料未见能对该 Instagram 账号照此回查的公开路径 | 保留待证，另核 TikTok 原生场景 |

若第一批总是推荐纯开箱，**hiCreator** 允许对单个样例选不匹配原因，把普遍偏差写进达人类型后重搜。仅点“不符合”不足以说明搜索变准。[本轮演示](assets/hi-criteria.png) · [操作指南](https://hicreator.ai/zh/help-center/review-ai-recommendations)

**EasyKOL** 则需要同时处理搜索历史。保留同一个搜索轮次可以换词、换角度，前一任务已完成且可见的账号可能连未翻到的也一起排除。若目的是重新审核旧人，应先取回已有结果再按新标准查。其 Skill 还写明支持对 20 分钟内 IG 或 TikTok 视频按指定问题看画面、声音和字幕。能提出“有无上脸”这样的问题，识别准确率、定位质量和成本仍须按真实素材复测。[排重范围](https://github.com/iftechio/easykol-skills/blob/ba9f97ef5d250b1accc82f2f0f7057880e675980/skills/easykol/references/search-modes.md) · [作品审阅](https://github.com/iftechio/easykol-skills/blob/ba9f97ef5d250b1accc82f2f0f7057880e675980/skills/easykol/references/creator-match-review.md) · [视频分析](https://github.com/iftechio/easykol-skills/blob/ba9f97ef5d250b1accc82f2f0f7057880e675980/skills/easykol/references/video-analysis.md)

### 3　先交三封待审稿，能不能保证只发审批过的文字

| 产品 | 应当保留的动作或对象 | 交接时最容易忽略的事 |
|---|---|---|
| hiCreator | Auto 首封可人工确认，真实回信后暂停追发。外部邮件工具另有草稿版本约束 | 待审首封拒绝不发，进入议价后拒绝可能触发感谢信。不能把操作名当作相同后果。[首封与追发](https://hicreator.ai/zh/help-center/configure-ai-outreach) · [拒绝与恢复](https://hicreator.ai/zh/help-center/collaboration-decision) · [MCP](https://raw.githubusercontent.com/Archivev/hicreator-agent/main/skills/hicreator/SKILL.md) |
| EasyKOL | 单封可以绑定已审草稿，修改后走自定义正文。回复分析、拟还价和发信分开 | 批量队列可能在发送时再读模板，测试也可能真发。导入显示已联系不代表有邮件回执。[草稿](https://github.com/iftechio/easykol-skills/blob/ba9f97ef5d250b1accc82f2f0f7057880e675980/skills/easykol/references/email.md) · [客户端](https://github.com/iftechio/easykol-skills/blob/ba9f97ef5d250b1accc82f2f0f7057880e675980/cli/src/email.ts) · [队列](https://github.com/iftechio/easykol-skills/blob/ba9f97ef5d250b1accc82f2f0f7057880e675980/skills/easykol/references/email-web.md) |
| AllyNext | 技能接收规则，按时筛人并推给运营确认。工作台按达人整理来信 | 同一课的筛选图写 61 人有邮箱，下一图称 63 人有邮箱且昵称非空，任务卡显示 60 人。缺少同批逐人记录。[筛选](assets/ally-class-filter.png) · [任务](assets/ally-class-send.png) |
| MossReels | 适合交付研究表、链接与可用的已有联系方式 | 付费包的联系人次数存在口径冲突，未核原生草稿与回信链。[价目](https://mossreels.com/zh/pricing) · [帮助](https://mossreels.com/zh/help) |

[EasyKOL 的 Renee](assets/easy-mail.png) 与 [Mia](assets/easy-mail-mia.png)两封示例更换了晨间护肤和训练视频的开场，后段合作邀请一致。另一个[团队示例](assets/easy-team.png)保留了上一位经办人的已邀约和之后的洽谈中。它们展示了操作位置，不能证明每次都能准确引用作品或阻止多人撞单。

### 4　回信之后，钱、权和作品谁来确认

**hiCreator 把争议留在具体合作中。** 样例第二轮 $450 含一条视频、描述链接和 90 天品牌社交账号转发，明确排除付费广告、原片和独家。静态样例的 $400 还价文字没有重列描述链接，本轮“继续协商”按钮也不可点击，不能称条件已自动保留。按指南，每次发价仍需确认。进入交付后，能从视频 00:12 的自然光特写切到 00:28 的色号要求，再到脚本试色段看缺的上唇镜头。多项交付可分别确认。约定按视频付款时，每条视频要分别核放款条件。签署、制作、放款允许处于不同状态。[报价原信](assets/hi-quote.png) · [视频批注](assets/hi-28.png) · [脚本](assets/hi-script.png) · [议价](https://hicreator.ai/zh/help-center/negotiation) · [资金](https://hicreator.ai/zh/help-center/funding-payments)

**AllyNext 的案例说明为什么要保留原信。** 同一封信写一条 $175、三条 $425、五条 $575，另列每条每月 $300 使用权，并说明通过其广告码投放已包含。若另需三条各一个月的额外授权且确认收费，合计是 **$1,325**。如果所需用途已被包含，则不能直接加 $900。只看摘要里的 $425 不足以确认预算。页面也未证明会自动拦截超额回复。[示例原信与拟答](assets/ally-offer.png)

**EasyKOL 可以帮助拟还价。** 工具能给出币种、金额上限和草稿，尚未核实强制预算审批。发布后可查已追踪内容和历史趋势。**MossReels** 能从公开作品回查播放与互动，无法用这些数字替代订单。[会话处理](https://github.com/iftechio/easykol-skills/blob/ba9f97ef5d250b1accc82f2f0f7057880e675980/skills/easykol/references/email.md) · [追踪记录](https://github.com/iftechio/easykol-skills/blob/ba9f97ef5d250b1accc82f2f0f7057880e675980/skills/easykol/references/tracked-videos.md) · [覆盖范围](https://mossreels.com/zh/data-methodology)

## 换一位同事，究竟交给了他什么

| 产品 | 适合保留的东西 | 仍须确认 |
|---|---|---|
| hiCreator | 合作上下文。按项目或跨项目打开待办，回到创作者原信、协议与交付 | 同一创作者在别的项目可能有不同价格，团队成员的 Auto 权限取决于套餐。[待办](https://hicreator.ai/help-center/daily-todos) · [成员](https://hicreator.ai/zh/help-center/invite-members) |
| MossReels | 研究路径。把商品编号、关联详情、原片和排除理由一并交出去 | 接手人可能耗尽详情额度。商家受限页顶部出现 0，下方仍列 7,726，不能据顶部直接判零。[受限实景](assets/moss-store.png) |
| AllyNext | 工作方法。技能、助理、知识库、连接器、定时和组织审批可以组合 | 发布助理不自动等于继承发件箱和店铺权限。私信和定邀一边有演示，一边被课件列为后续能力。[审批和知识库](https://www.allynext.com/tools/product-guide) · [课程](https://www.allynext.com/tools/online-classes/black-friday) · [演示](https://www.allynext.com/tools/practice-cases/creator-outreach) |
| EasyKOL | 过程记录。已有任务、候选、项目和排除来源可分别继续查 | 只读快照不会把新修改实时同步给对方。团队模板、序列和邮箱权限不同。[项目分享](https://github.com/iftechio/easykol-skills/blob/ba9f97ef5d250b1accc82f2f0f7057880e675980/skills/easykol/references/creator-workflows.md) · [邮件队列](https://github.com/iftechio/easykol-skills/blob/ba9f97ef5d250b1accc82f2f0f7057880e675980/skills/easykol/references/email-web.md) |

AllyNext 的适用面还包括选品、视觉、Listing 和广告。一个有用的例子是教学周报把“缺少达人授权”与“视频未关联商品”分给不同动作。它能帮助团队判断该找谁解决，报告本身采用模拟数据，不能据此给单条内容判定销售回报。[选品](https://www.allynext.com/tools/practice-cases/cross-platform-product-scout) · [内容](https://www.allynext.com/tools/practice-cases/viral-video-remake) · [周报样例](https://www.allynext.com/tools/online-classes/gmv-max/media/reports/weekly-diagnosis.html)

## 买到的是哪一段工作

这里按官网标价列进入条件，均未核到账单。不同产品的积分无法换算为同一份产出，尤其不能将一份名单、一个草稿和一笔履约视作同一单位。

| 产品 | 中国站或人民币展示 | 国际报价及关键限制 |
|---|---|---|
| [hiCreator](https://hicreator.ai/zh/pricing) | 一次性 ¥59/500 分、¥299/3,000 分。团队 ¥999/5 席，¥4,999/25 席含自动化。另见 ¥24,999/100 席联系销售 | [美元月付](https://hicreator.ai/pricing) $19/59/199/999，自动化列 Max。查询工具另有充值。单买搜索点数不代表开通 Auto |
| [MossReels](https://mossreels.com/zh/pricing) | Basic ¥199/月或 ¥1,699/年，Pro ¥1,199/月或 ¥8,399/年。两档每日各可导出 1×100、2×500 位达人 | ¥142、¥700 是年付折算。美元按结算页核，未取得本次可比美元价。自定义日期和联系额度仍有[分歧](synthesis/contradictions.md) |
| [AllyNext](https://www.allynext.com/pricing) | 个人月付 ¥99/299/699，团队两席起，合计 ¥798/1,398 每月 | [美元站](https://www.allynext.ai/pricing)个人月付 $20/60/100，团队两席 $180/600 每月。参考视频、图片和报告产量各自独占全部积分 |
| [EasyKOL](https://easykol.com/zh/pricing) | 个人 ¥300/月 50 分，企业 ¥2,200/年 800 分或 ¥22,000/年 10,000 分，不限子账号 | [美元站](https://easykol.com/en/pricing)个人 $50/100 月付，团队 $500/5,000 年付。人工解锁、自动查询、批量查和写稿是不同动作 |

**同一预算里，最贵的步骤可能在找人之后。** 以 hiCreator 单项工具为例，Flash 返回 40 人耗 20 分，查 40 个有效去重主页另 20 分。只给其中 5 人各做受众和疑似假粉报告就要 350 分，共 390 分。EasyKOL 假设已有 10 个联系人主页，Lite 全部首次成功且开启收费，加批查邮箱和 3 份成功草稿，合计 1.35 分。换成默认完整受众则约 20.35 分。**这两组算例仅说明各家内部成本结构**，前置输入和交付范围不同。[试算和条件](decision/decision_memo.md)

## 这些优势有多少来自真实使用

- **能复核的实际产物。** 本次独立打开原片，确认一条具体商品映射和上脸过程。只能证明这一条。没有整库准确率或相对其他产品多找了多少人的数据。
- **能找到的使用者线索。** 一篇署名记录称团队同时用插件与飞书表，重视模板、定时和投递观察。EasyKOL 扩展评论中既有人认可相似搜索，也有人抱怨 Instagram 结果。两条 hiCreator 好评作者与产品或关联团队有关，不能当独立客户证言。[署名记录镜像](https://www.jxxy.net/ai/articles/tinyray1314-2038637705320628530/) · [评论](https://chrome-stats.com/d/lghnjiiijkmgpgafgehpahncpcpfmkbp/reviews) · [作者一](https://www.producthunt.com/@jaelyn_zhang) · [作者二](https://www.producthunt.com/@ygloria_gao) · [卖方资料](https://www.g2.com/products/lessie-ai-hicreator/reviews)
- **不能当实际收益的数字。** hiCreator 的 120 份档案、32 初筛、24 联系、9 回复、4 同意并开始制作来自团队自测，目标是英语 AI 等内容创作者。AllyNext 的人数和报价来自教学场景。两者都没有给本题提供成交率。[首发讨论](https://www.producthunt.com/products/hicreator) · [建联演示](https://www.allynext.com/tools/practice-cases/creator-outreach)

**所以，这轮能回答的是各工具在哪个动作上更有用、到哪里就需要换证据。** 需要解释为什么选中某件商品的内容，先看 MossReels。需要持续扩充、排除和审阅候选，先看 EasyKOL。需要管理一笔合作里的多个承诺，先看 hiCreator。需要多人按同一规范反复完成 TikTok 与店铺任务，先看 AllyNext。若验收条件是同题十人、三稿、换人接手并自动拦截超预算，现有材料还不足以确认任何一家完整通过。

[四家专篇及全部附件](README.md) · [真实使用证据辨析](users/insight_cards.md) · [会推翻结论的情形](decision/red_team.md) · [仍需复测的任务](synthesis/research_gaps.md)
