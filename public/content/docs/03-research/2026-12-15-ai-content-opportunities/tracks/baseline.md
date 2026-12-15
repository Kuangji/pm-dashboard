# 聚星能先借到什么

**先问客户经理同一份合同是否已经包含脚本、审片和改稿。** 老客接受一次免费修改，不能记作新生意。最值钱的资格是客户愿意拿一份已有合作、原片使用范围和一次真实排期来试。在取得允许前，以下只是触达路径。

| 从哪里出发 | 可验证的起点 | 需另取的东西 |
|---|---|---|
| 品牌、营销与专家服务 [N01 官网](https://cn.noxinfluencer.com/)、[N02 产品页](https://cn.noxinfluencer.com/product/pricing)、[N03 3C 方案](https://cn.noxinfluencer.com/solutions/3c) | 公开介绍营销云、API、专家服务、3C 合作与视频结果监控。可以先沿老客户的营销联系人寻找素材负责人、产品经理和下一次上线日期 | 在服务范围之外的独立订单。没有对所有历史视频自由重剪或转授权的权利 |
| 创作者和项目 [X02 公开技能](https://github.com/NoxInfluencer/skills) | 找与场景有关的作品、合作和寄样等有公开入口。先人工验证谁拍过实物、谁能再次协作 | 作者明确同意新用途、近期设备使用、报价、档期、交付权限、用途期限。已有邮箱不能代替研究招募同意 |
| 店铺和续投 [X01 Shopify 应用](https://apps.shopify.com/nox-influencer-order-node) | 公开方案含链接、优惠码、销售转化和计佣 | 商家同意的结算明细、退款状态、合作成本和可对账的标识。未确认是否已有同类报表，先收一份旧报表对照 |
| 自营账号 | 有产品、研究素材和行业题材可做内部选题 | 核账号控制权、受众岗位、旧商机、归因入口及可外发范围。未取得后台或媒体结算凭证 |

<a id="coffee"></a>
## N04 与 N05　这次实际复核了什么

原实验位于工作区 `02_Research_Analysis/2026-10-19-ai-creative-workflow/experiments/2026-12-15-coffee-sleeve/`。依据根目录和 `A-astra/README.md`、两份英文字幕及两版 MP4。实验从[原视频](https://www.tiktok.com/@phoebelishous/video/7554381392835038477)的既有观察换到[另一件商品](https://cn.noxinfluencer.com/tiktok/product/1731591542204044225)。上游商品资料来自既有记录。本轮没有购买、试用实物或重放原帖核量。

- 原作者记录为 Astra 编写和运行本地渲染程序，高清原稿渲染 15 分 13 秒，替换一镜并封装 2 分 32 秒。建模、编码、试片、语音、色彩修正等不在计时内。不能据此计算总工时节省百分比。
- 本轮独立复算了两个文件。均为 1080 × 1920、30 fps、450 帧。用 ffmpeg 解码逐帧对照，区间 [5.2, 7.2) 秒恰好 60 帧不同，另外 390 帧相同。字幕文件仅第 3 条不同。[复核结果与输入摘要](../case/comparison.json) · [复算程序](../case/compare_versions.py)
- 可复现方式为 `python3 case/compare_versions.py 原实验文件夹路径`，需已有 FFmpeg 与 ffprobe。发布包保留结果和两幅内部审片图，原视频留在原项目。未比音频、未跑多模型盲测、未核验广告效果。

<a id="contact"></a>
## N06　生成画面还缺什么

同一目录下 `2026-12-15-realism/evidence/probe/README.md` 与 `decision/decision_memo.md` 的诊断针对这段程序动画。第二镜共 72 帧，右手与杯身侧壁最小径向间隙约 2.62 毫米。它说明这个特定几何模型的接触有疑点，不能推出真人观众能察觉、哪一款模型一定失败，或商品防凝水效果。原样引入 [4.10 秒局部检查画面](../assets/contact.png) 和 [六镜头抽帧](../assets/shots.jpg)，只供内部评审。

<a id="workflow"></a>
## N07 与 N10　旧结论如何进入这次研究

| 内部定位 | 沿用与修正 |
|---|---|
| `2026-06-30-influencer-marketing-ai-agent-opportunities-2026/网红营销AI机会调研_中文分发版.md` 和 `2026-07-07-q3-video-risk-roi-opportunity-deep-dive/Q3视频风险ROI机会深化调研_中文分发版.md` | 6 月已谈选人、执行和复盘，7 月已提素材复投、二剪与弱归因。本次把历史建议推进到谁付哪笔钱、交付由谁验收，又独立提出产品团队的试用招募、创作软件评测和自营栏目三项。旧优先级不代表能力已上线或需求已成立 |
| 同款研究 `decision/品牌达人协作下的生成能力价值重评.md`、`teardown/05_insights/发布执行者与场景修正.md` | 沿用达人、品牌账号、广告投手的角色区分。达人自然发布可先交可拍说明。本次增加了聚星承担经营风险的自营媒体和只售试用判断的研究服务 |
| 同款研究 `teardown/三组竞品创意链路实勘.md` | 10 月观察中 FastMoss 到 Oumomo 有商品信息传递证据。Kalodata 与 KaloClip、CreatOK 的文档和入口说明只作历史参考。未将跳转等同于成片或成交 |
| `01_Product_Specs/viral_video_identification/README.md` 与 `__main__.md` | 以账号自身历史表现作选题线索。还需核当前覆盖、授权、付费流量和商品差异。相对起量不能证明销售。本研究未给新提议分配版本 |
| 知识库 `wiki/source-summaries/Source Summary - 智能营销计划四仓现状基线 2026-07-17.md` | 仅帮助找工作环节。实际状态以授权后的运行环境、客户及合同为准 |

<a id="weekly"></a>
## N08 与 N09　业务量能说明多少

按[内部 Q4 周表](https://team.noxgroup.com/display/NT/2026Q4)的既有摘录复算。定位到 `02_Research_Analysis/2026-12-14-nox-buying-decisions/evidence/` 的 `paired-outcomes.csv → new_task26`、`weekly-operations.csv → charged_parents` 与 `method.md`。2026 年 10 月 9 日至 12 月 10 日，连续 9 个七日段。

| 口径 | 顺序值 | 最小 / 中位 / 最大 |
|---|---|---|
| 新增营销任务 | 31、7、15、32、20、8、7、23、26 | 7 / 20 / 32 |
| 智能精选扣费父账户 | 77、68、60、54、66、60、57、45、47 | 45 / 60 / 77 |

这里仅说明工作环节持续有活动。任务、扣费父账户、付款品牌是三种不同对象。未连接同一个组织，不能相加或相除，无法判断重复投放、能否联系、授权、创作需求和预算。两次只读连接未建立，详见[数据核验记录](../evidence/data-boundary.md)。企业文档的定向检索也未找到足以证明本项实际采购的材料。**暂不做存量客户乘单价的收入预估。**

[返回主报告](../report.md) · [回到决策页](../index.html)
