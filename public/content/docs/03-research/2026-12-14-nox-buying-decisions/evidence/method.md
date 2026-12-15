# 聚星经营数据的复算方法

仅供内部评审。截止 2026-12-14 北京时间。运行 `python3 evidence/check.py` 可从研究目录复算数字，无网络、无业务明细。来源为内网当日可见记录，后续回填可能与此快照不同。授权页面只保留汇总数及索引。

## GA4 观察

三份现有报告按界面标注日期观察，未核实属性时区与财务落日的差异。未更改持久设置。加临时主机过滤后核对页面可见主机、日期、总数和方式。发现一次跨报告切换后日期仍显示上一窗口，已重读 2025/10/31 至 11/06 的首次来源，确认 3,579。详见[漏斗定义、来源及限制](../synthesis/funnel.md)。不拼订单。下列数据表中 weekly 用于九对周，14d 是独立读取的 14 日，check 是抽查周。coverage=100 只表示报告使用 100% 可用数据，mostly 为报告“主要使用完整数据”，其余数字为界面显示的比例。

| 数据 | 定义 |
|---|---|
| [品牌注册及两次点击](ga-registration.csv) | 全站。signup = 品牌注册，cta = 激活点击，submit = 资料提交点击。google 和 email 按注册方式。点击早于保存，分项未穷尽所有方式 |
| [分站同口径](ga-host.csv) | 前两项窗口、日期和覆盖标签与全站表逐一核对。hostname 为 cn 和 www 两个完整主机名的前缀，分别临时筛选，不作站间相加 |
| [介绍页至注册](ga-saas.csv) | visit 是含指定页面地址的第一步，register 是后续广告主注册。既有账号和咨询入口可能不会走到注册 |
| [首次来源](ga-first-source.csv) | 没有品牌过滤的注册报告。skip_click 为跳过动作。仅列 Google 自然、直接和 ChatGPT 域名最靠前的媒介行，不代表全部来源或全域。不得对不同媒介单行计算域名增量 |

## 来源与单位

| 文件 | 原始来源 | 口径 |
|---|---|---|
| [月度经营](quarters.csv) | [2025Q3](https://team.noxgroup.com/display/NT/2025Q3) · [2026Q3](https://team.noxgroup.com/display/NT/2026Q3) · [2025Q4](https://team.noxgroup.com/display/NT/2025Q4) · [2026Q4](https://team.noxgroup.com/display/NT/2026Q4) | 月度开票总收入、括号中的开单，单位万元。线上、API、CSM 是原列，CSM 含部分 API。空白或破折号均保留未知。不开加总等式，不命名为 ARR、确认收入或新签。 |
| [周线索及搜索](weekly-pairs.csv) | 同上，CN 市场运营与数据端 | 运营周五至周四，跨年偏移364日。9月各3周、国庆后各9周。9月为另一窗口，未拼接成连续12周。搜索按平台周 UV 和 PV，周 UV 之和有重复。 |
| [渠道与分组](channel-sdr.csv) | 两季 Q4 的 CN 市场运营与 SDR 线索表 | 保留原始日期标签、总数、分项、官网有无手机号、活动、企微、邮件。活动未填之处仅在勾稽测试中按零。SDR 另表，北京、深圳、杭州逐列相加，官微分数未纳入。无手机号另列。 |
| [营销和新增](paired-outcomes.csv) | 两季 Q4 营销端和下列周会 CSM 记录 | 匹配同期周行。收藏、任务、邀约为表内新增量。CSM“新增客户数”是该周记录值，非跨期去重或新签订单数。 |
| [运营周表](weekly-operations.csv) | 2026Q4 的营销、精选、Skill、Agent 表 | 发件、回复按常规活跃/非活分别取首末列。用总回复除总发件，非周率均值。精选使用用户、扣费父账户、Skill 和 Agent 保留各自名称。末两项从10/23才有同表数据。 |
| [到期续约](renewals.csv) | [2025/12/15](https://team.noxgroup.com/display/NT/20251215) · [12/29](https://team.noxgroup.com/display/NT/20251229) · [2026/11/30](https://team.noxgroup.com/display/NT/20261130) · [12/07](https://team.noxgroup.com/display/NT/20261207) · [12/14](https://team.noxgroup.com/display/NT/20261214) | 按到期月加总“续约数（同期群）”及“到期可跟进客户数”后相除。不要替换成“续约数”“订单数量”或当月开票。 |

**CSM 周行定位**　上一工作周的更新取随后周一的例会。以下链接按上述 CSV 行序排列。同一报告族的不同页面不计为独立证言。

- 2025　[10/20](https://team.noxgroup.com/display/NT/20251020) · [10/27](https://team.noxgroup.com/display/NT/20251027) · [11/03](https://team.noxgroup.com/display/NT/20251103) · [11/10](https://team.noxgroup.com/display/NT/20251110) · [11/17](https://team.noxgroup.com/display/NT/20251117) · [11/24](https://team.noxgroup.com/display/NT/20251124) · [12/01](https://team.noxgroup.com/display/NT/20251201) · [12/08](https://team.noxgroup.com/display/NT/20251208) · [12/15](https://team.noxgroup.com/display/NT/20251215)
- 2026　[10/19](https://team.noxgroup.com/display/NT/20261019) · [10/26](https://team.noxgroup.com/display/NT/20261026) · [11/02](https://team.noxgroup.com/display/NT/20261102) · [11/09](https://team.noxgroup.com/display/NT/20261109) · [11/16](https://team.noxgroup.com/display/NT/20261116) · [11/23](https://team.noxgroup.com/display/NT/20261123) · [11/30](https://team.noxgroup.com/display/NT/20261130) · [12/07](https://team.noxgroup.com/display/NT/20261207) · [12/14](https://team.noxgroup.com/display/NT/20261214)

## 哪些误差会改变判断

1. **跨季回填**　9 月使用 Q4 页重列值。2026 年 Q3 页当时列 244.70 万开票、268.48 万开单，后列 284.65 和 305.50。取后者时，7–11 月开票同比 +1.85%，开单 −1.50%。2025 年 9 月也从 303.69 和 318.76 改为 324.11 和 346.30 万。两年同时用旧 9 月，7–11 月同比分别约 +0.49% 和 −2.14%。10–11 月结论不受这项替换影响。两年的 11 月仍可能回填，追踪时应存快照。
2. **部分渠道不相加**　逐行核三道算式。总数是否等于海外加 CN，官网是否等于海外加 CN 有/无手机，合计是否等于官网加已填来源。2025 年 10/24、12/05，2026 年 10/16、10/30、11/13 开始的周至少一处不相等。其中有 CN 误写 4327、官网相差 210 等。保留原列，不擅自改错。逐年直接加总后再做两种删除测试。
3. **严检后方向仍在**　仅删总数与海外加 CN 不等的三对，线索同比 −43.29%、有手机 −29.29%。三道全过的四对（第1、5、7、8对），同比 −41.92% 和 −31.21%。后者样本变小且非随机，作用是判断大方向是否依赖坏行。全窗口海外列差额 13,112 ÷ 总差额 14,097 约 93%，受勾稽限制仅看量级，不能当归因。禁止对两年 CN 原列直接求和。
4. **SDR 独立核查**　两表的日期端点不同。SDR 2025/10/10–12/12，2026/10/10–12/11，比较连续九行。三地合计 2166→1436。去掉各年三地单周和最高值所在的两对（第 5、7 对）仍为 1635→1039。杭州列 872→384，差额占三列净差额约 67%。没有分配规则、覆盖边界、人力、名单质量与活动归属，不作地域市场或人员绩效判断。对应检查首呼时效、空号率、可重复分配规则和渠道去重策略。
5. **新增与使用不同母体**　CSM 栏 9 对中 8 对下降，逐对删去任一对后，降幅 37.2%–45.7%。9 对邀约、收藏均增长。若把新增栏机械地按官网有手机线索比缩放，102 × 1594/2254 ≈ 72。若按总线索缩放约 58.5。仅换分母就能令“超预期/不及预期”方向反转。两者都不是预测或漏斗，不能把余差分给竞品。
6. **邮件区间**　头四周 10/09–11/05，末四周 11/13–12/10，中间一周不计。常规活跃 152473/1172547 与 133850/1182587。延迟回复、发信人变化和同周分母无法控制，不得直接表示意向率、邮件到达率或 Agent 效果。
7. **复购**　2025 年 12/15 为 45/114，12/29 改为 48/113。2026 年 12/14 为 64/139。两种旧年截面均未显示同期续约人数比下降。按简单独立二项近似，首次对照差额 +6.57 个百分点的约 95% 区间为 −5.64 至 +18.78 个百分点，非显著性或抽样保证。客户可能跨年重复。同期流失栏 35→52，近期无需求 26→16，状态未严密闭合。另查续约客单、部分退订和到期金额，不能以人数比例代替净收入留存。
8. **量级与集中度**　[历史 Skill 取数](../../../../../../kol_brain/raw/2026-08-10-source-capture-skill-complete-analysis-refresh.md) 的 7/13–8/09 外部正消耗口径，Top10 账号占扣费调用 51.19%。仅说明同平台曾出现集中现象。不能将该比例套用 12 月的邀约、Agent 或营收。

## 哪些已查，哪些仍缺

- 取得内网季度、周度报表，未改页面。读取 [旧支付映射](../../../../../../KOLServer/ServiceInternal/src/main/resources/com/nox/kol/mapper/KolPayOrderRecordMapper.xml) 和 [旧服务下单](../../../../../../KOLServer/ServiceInternal/src/main/java/com/nox/kol/service/trial/ClawCreditAddonCheckoutService.java)（master 69e79c2b47），核对 [新服务](../../../../../../kol_server_v2/main.server/src/main/java/com/nox/kol/main/server/modules/claw/service/ClawCreditAddonService.java)（master 2913c0dd）。[历史取数说明](../../../../../../kol_brain/wiki/outputs/%E8%81%9A%E6%98%9F%20Skill%20%E5%A2%9E%E9%95%BF%E4%B8%8E%E4%BB%98%E8%B4%B9%E5%88%86%E6%9E%90%E6%96%B9%E6%A1%88.md) 以类型1/状态2为成功会员订单，3/2为历史配额增购。新服务 Credit 增购类型9，报价和绑定检查付费资格，前端有入口不保证无会员可买。记录为静态代码证据。
- 本轮依照只读配置连接三次，均在取得会话前返回 OperationalError 2003。未通过只读会话、环境、时区和表结构验证，未读取订单明细。没有把内部周报包装成数据库实测。没有核实跨端账号关联、支付时间戳单位、退款、币种或 API 归属。不可拿总额直接推算客户数。
- [前端代码](../../../../../../kol-next/components/landing/price/aiStartupModule.vue) 在本地跟踪提交 279c71634 约第119行，按语言判断 AI Startup 展示。[中文站](https://cn.noxinfluencer.com/product/pricing) 与 [国际站](https://www.noxinfluencer.com/product/pricing) 的匿名差异与此一致。当前工作分支 82f1e1014 存在其他变更，不代指线上部署。参照[设计规范入口](../../../../../../kol2.0-design-specification/README.md)和[前次核验](../../../../../02_Research_Analysis/2026-12-09-creator-marketing-competitive-landscape/baseline.md)。规范约束界面表达，不定义售卖范围。这轮未进行登录账号真实发件、支付、权限绕过或产品界面改造。
- 工作区内置浏览器会话后续超时，公开页和既有授权的内网页面经可用浏览器回退复核。只使用界面可见内容。竞品价格为匿名展示或帮助文档，动态页面等待价格载入后取值。12/09 的样例保留原日期。未在竞品上传客户名单或发起报价。

### 可复现的取数边界

恢复连接后先在经核实的只读会话执行下列查询。校验首条返回 session_ro=1、库名和时区后再读元数据。先确认时间单位及成功状态是否仍然适用，若不符立即调整，不把未经执行的 SQL 当作数据。

```sql
SELECT @@session.transaction_read_only AS session_ro, @@global.read_only AS global_ro,
       DATABASE() AS current_schema, @@session.time_zone AS session_zone, NOW() AS db_now;
SELECT column_name, data_type
FROM information_schema.columns
WHERE table_schema = DATABASE() AND table_name = 'kol_pay_order_record'
  AND column_name IN ('uid','order_no','payment_time','order_type','order_status',
                      'actual_fee','actual_fee_type','fee_type','total_fee')
ORDER BY ordinal_position;
```

校验通过后，只在内网按业务时区生成上下界。按月分别传入北京时间月首和次月月首，绑定为表内时间单位。下列模板仅输出数据库中可见的付款事件，订单数与账号数分开。不汇总不同货币，增购单独列。

```sql
SELECT order_type, actual_fee_type,
       COUNT(DISTINCT order_no) AS orders, COUNT(DISTINCT uid) AS paying_ids
FROM kol_pay_order_record
WHERE order_status=2 AND order_type IN (1,3,9)
  AND payment_time >= :start_in_native_units AND payment_time < :end_in_native_units
GROUP BY order_type, actual_fee_type;
```

**缺口的最短补法**　把 CRM 中的一次购买决策设为主键，母组织为分组单位。用线索创建月和同样成熟天数追踪至报价、赢输、回款。按订单号连接财务冲销及实付，按合同关联线下、服务、API、会员，人工复核不同系统一对多。从既有客户到期月另算到期可续金额、原套餐续约额、扩容与降档。去掉各年最大 1/5/10 个合同和 API 再复算。按母组织算邀请与有效回复的中位数、分位数、Top10 份额及活跃付费客户数。只导出分组汇总。采购去向仍需由销售记录或买方核验。

## 增补检查　更长的基线

[历史月份](historical.csv)取自 [2024Q4](https://team.noxgroup.com/display/NT/2024Q4)、[2025Q1](https://team.noxgroup.com/display/NT/2025Q1)、[2025Q2](https://team.noxgroup.com/display/NT/2025Q2)、[2025Q3](https://team.noxgroup.com/display/NT/2025Q3)、[2026Q1](https://team.noxgroup.com/display/NT/2026Q1)、[2026Q2](https://team.noxgroup.com/display/NT/2026Q2) 和 [2026Q3](https://team.noxgroup.com/display/NT/2026Q3)。重列月份优先取下一季。旧表的列名是“总收入（开票）”，从 2025Q3 所取表改为“开票总收入（开单）”。仅用明确标为开票的数对比。2025 年 5 月括号里多列 19.44 万，采用包含与不包含两种情境。旧“总收入”不接现在的“开单”。

| 检查 | 结果（万元） | 对原判断的影响 |
|---|---|---|
| 1–11 月同列开票 | 2025 年 3,269.90 至 3,289.34，2026 年 3,242.84。同比 −0.83% 至 −1.41% | 绝大部分已观察月份合计接近去年。表头和覆盖范围换过，只作方向佐证。 |
| 10–11 月三年开票 | 398.94、534.02、440.87 | 今年低于 2025，仍比 2024 高约 10.51%。不以 2024 代替去年的增长目标。 |
| 10 至 11 月动量 | 2025 开票 +52.19%、开单 +57.68%，2026 开票 +4.82%、开单 +13.32% | 今年仍有月环比增长，落差集中于去年跃升的窗口。需要把去年大单、活动、延签和预收拆开。 |
| 线上列 | 2025→2026 年 Q1 141.57→54.47，Q2 122.85→52.87，1–11 月 377.86→183.40。2024、2025、2026 各 10–11 月 83.28→48.96→25.38 | 同名列降幅大且更早。定义、站点、价格调整、自助改销售签单、退款和统计迁移都可能改变这个数，未确认其为独立收入子集。 |
| 2025 年 11 月续费回填 | 2025Q4 同期群 40.4%，2026Q1 重列 43.1%。当年开票与开单未变 | 进一步支持按同截面看人群，避免高估恢复。 |

[年中线索](lead-earlier.csv)按 364 天配同周。2025 年 6 月起取 Q3 表新结构，2026 年 6 月前两周取 Q2 表。6 月 4 对、7 月 3 对、8 月 4 对，缺少配对及不等长周不补。各月标签按 2025 周起点，不是完整自然月。7 月第一对旧年官网拆项与总表不齐，8 月部分行亦有误差，主结论另由三道勾稽后的 Q4 验证。11 对连续性参考合计，总线索 49,259→28,424、海外 43,072→23,675、官网有手机 3,263→2,567。**6 月 4 对**同比 −43.87%、−47.59%、−26.47%，与 Q4 同向。未把上半年的“有效线索-国内（分BD）”当作下半年官网有手机。

[6 月专项复盘](../../../../../../kol_brain/wiki/outputs/%E5%AE%98%E7%BD%91%E6%B5%B7%E5%A4%96%E7%BA%BF%E7%B4%A2%E4%B8%8B%E9%99%8D%E7%B4%A7%E6%80%A5%E5%88%86%E6%9E%90%202026-06-02.md)与[历史汇总](../../../../../../kol_brain/output/website-overseas-leads-funnel-2026-06-06.xlsx)针对官网注册入库，非季度市场线索表。2026/5/15–21 与 5/22–28，两周海外注册 2,469→1,490，Google 方式 2,374→1,401，邮箱 95→89，国内 487→540。海外 Google 自然流量在指定起点的旧显式登录页浏览 7,219→9，Google 点击至成功比例 64.5%→70.7%。旧跳转路径的形态变化比登录后段失败更符合该周材料。旧路径对应注册完成事件 367→1，不能拿浏览量或该事件直接解释 973 个库内注册的全部落差。国内、海外、表内合计与业务库的抽取口径不同，严禁拼表。业务库数据来自当时复盘，本轮未重取。

静态 [视频页](../../../../../../kol-next/pages/youtube/video-analytics/_videoId.vue) 在 279c71634 的实现将游客限制和登录跳转放在特定条件下。历史代码 44984ccb3 的日期与本地 master 迁移提交日期并不相同。没有证据锁定 5 月 20 日部署或证明 12 月故障持续。应当按入口区分品牌采购意图与创作者误入，测量真实商机及后续回款，避免用多一道登录墙人为拉高原始注册数。
