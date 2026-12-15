# 从 LibTV 到同款视频，聚星该掌握哪几步

**建议把第一笔投入放在“这条片值不值得做、哪些镜头必须实拍、交付时据什么验收”。** 先让已有创作团队使用自己的工具。等客户真的要做第二批，再把反复改字幕、开头和尺寸的工作接到渲染接口。判断这门生意能否成立，看客户愿不愿为每次能用、能投、能复盘的版本付费。

2026 年 12 月 15 日核对。以下是厂商公开能力与条件。未安装插件、购买额度、传入客户素材或测试生产调用。

## 1　模型提升最先改变了什么

**可以把看视频、写制作指令和核稿连起来。** GPT-6.3 Astra 的视频理解工具可以按区间请求抽帧和音轨。模型卡将文本列为输入和输出，图像、音频列为输入。用模型编写并运行渲染程序可以得到视频，这与直接通过模型接口合成视频是两条技术路径。标准短上下文文本输入、输出分别为每百万 token 8 和 40 美元。若一次只算 1 万输入、2 千输出，则为 0.16 美元，另算音视频采样与后续调用。[S01 模型卡](https://developers.openai.com/api/docs/models/gpt-6.3-astra) · [S02 视频理解](https://developers.openai.com/api/docs/guides/tools-video-understanding)

**服务地区与观众地区分开。** 服务支持名单含美国和新加坡，核验时未列中国大陆。开展面向美国观众的项目，也要先核使用地和实际客户。境内可用百炼视觉模型做对照。厂商用 qwen3.8-flash 解读一条 36 秒、7 段混剪，末段时间戳约偏 1 秒。因此先让模型圈出疑点，再回原片按帧确认动作，不拿模型摘要当剪切点。[S03 适用地区](https://help.openai.com/en/articles/7947663-chatgpt-and-openai-api-supported-countries-and-territories) · [S04 时间戳样例](https://help.aliyun.com/zh/model-studio/token-plan-playbook-video-digest)

## 2　LibTV 已经做到哪一步

从 liblib.tv 跳转到的 libtv.com 是本次核对对象。首页把画布、对话、参考图、剧本、视频、音频和剪辑放在一起。页面同时出现 SD2.5 Flash 低至 0.05 元/秒与限时 14 积分/秒。促销条件、会员档位与企业采购价未核，不按这个数字承诺交付成本。[S05 创作入口](https://www.libtv.com/)

有两处直接影响聚星选择。

- **外部助手也可以参与制作。** LibTV 公开的 Codex 插件目录 1.1.0 要求使用者各自授权。除多模型比较、分镜和时间线外，插件已给出导演提案、Blender 白模运镜再由 Seedance 2.5 重绘、音乐驱动产品广告三套专门流程。带参考素材的任务在部分环境仍需人回画布点运行。仅用“能从助手生成商品片”很难形成独立卖点。[S06 插件目录](https://github.com/liblib-ai/marketplace) · [S07 运行条件](https://github.com/liblib-ai/marketplace/blob/main/plugins/libtv/skills/libtv-use/SKILL.md)
- **个人创作、商业发布和企业嵌入分别核对。** 平台协议第 2.3、2.6 条区分一般许可与专项接口。第 5.3–5.4、6.2 条涉及素材授权与转授权、生成标识、商用审查和去标识化后用于模型优化的可能性。敏感新品和达人原片先核合同。仅有公开作品链接时，交参考出处与原创拍摄要求，不把原片交给外部模型。[S08 用户协议](https://www.libtv.com/statement/29a01291e3b54f5b999322cfe4fa8dee)

**先合作的方式**　聚星给出测试问题、素材清单和验收表。客户在已准用的创作工具里制作，只交回获准审阅的版本和编号。若后续要求聚星代运算，先拿到多租户、实际费率、失败扣费、保密与删除、可承诺服务量的书面条件。

## 3　15 秒商品片的三种采购方式

| 已有输入与任务 | 可核实的供给 | 每条如何算 | 容易漏算的条件 |
|---|---|---|---|
| 有商品图，缺镜头 | 百炼 wan2.7-i2v 北京区域，支持 2–15 秒整数时长 | 720P 有声每秒 0.60 元，15 秒 9 元。1080P 每秒 1 元，15 秒 15 元 | 按生成成功的秒数计。请求失败不收，成功后人工淘汰仍付。新加坡国际 720P 每秒 0.733924 元。[S09 模型价目](https://help.aliyun.com/zh/model-studio/wan2-7-i2v) [S10 调用限制](https://help.aliyun.com/zh/model-studio/image-to-video-general-api-reference) [S11 收费规则](https://help.aliyun.com/zh/model-studio/model-pricing) |
| 有可编辑实拍，做简单版本 | 阿里云 IMS 按时间线或模板剪辑。中国内地普通合成按短边判规格 | 每条不足 1 分钟按 1 分钟。15 秒 720P 标价 0.03 元，1080P 标价 0.06 元 | 需订阅。体验包 20 元按原价抵扣，企业入门 150 元/月按 0.89 折扣系数抵扣。订阅款与已抵扣用量不重复相加。浏览器编辑器授权另核。[S12 接口](https://help.aliyun.com/zh/ims/developer-reference/api-ice-2020-11-09-submitmediaproducingjob) [S13 剪辑费](https://help.aliyun.com/zh/ims/video-clip) [S14 订阅](https://help.aliyun.com/zh/ims/billing-overview) |
| 海外可用场景，将渲染接入付费服务 | Shotstack 按量档 10 美元购 50 积分，每分渲染 1 分钟，按秒计。模板支持变量 | 已有素材渲染 15 秒耗 0.25 分，折 0.05 美元。若先生成一段 MiniMax H3 768p，15 秒另耗 5.625 分，折 1.125 美元 | 官方允许后台渲染交付客户，凭据由服务端保管。转售密钥和积分不在该架构内。编辑器 SDK 另有竞争限制和许可通知条件。[S15 按量价](https://shotstack.io/pricing/) [S16 模型耗量](https://help.shotstack.io/en/articles/17312748-understanding-shotstack-credit-consumption) [S17 嵌入边界](https://help.shotstack.io/en/articles/16948369-using-shotstack-in-a-commercial-product-licensing-white-labelling-and-data-handling) [S18 模板](https://shotstack.io/docs/guide/architecting-an-application/merging-data/) |

**决定成本的是通过率和人的时间。** 假设同一款商品生成了三次 15 秒 720P 样片，只采用一条。每次复核 6 分钟，工时成本假设 120 元/小时。北京万相的生成费 27 元，复核 36 元，合计 63 元，还没算拍摄、编辑、授权和获客。如果一次实拍能固定关键动作，后续只需换开头与字幕，就应按整批采用量分摊拍摄费。若一条都没采用，记录全部损失和失败原因。

## 4　用杯套验证聚星自己的价值

固定同一商品和已核实的卖点。约定第 2.8–5.2 秒要看见双手撑口、杯底入套和握稳。若印花和接触是成交依据，留一段实物近景。未验证的防凝水效果不得靠动画或口播补足。

**把镜头表做成可以交给任何工具的工作单。** 每行留商品依据、用途与有效期、允许改动、必须保留、结果时间点、退回原因。聚星可以先做其中的三件事。

1. 上游按品类和目标市场提出两个有出处的创意假设，指明哪类达人能拍、谁还缺实物。让客户现有团队照此拍一版。
2. 中间只改一个变量。保留接触镜头和原声，对照两种开头。逐版记成功生成量、被拒原因、人工分钟和最终采用。
3. 下游核对版本与实际发布或投放记录，再问下一批是否继续付费。若客户能自行完成改版，却愿为证据和审片复购，就保留审片服务。若只要低价导出，优先交给已有工具。没有同等分发条件时，不把不同账号的播放差额算成某个镜头的收益。

[来源与限制](../evidence/raw_notes/supply.jsonl)
