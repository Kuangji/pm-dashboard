# 重复合作的潜在客群　核验记录

**结论为未知。** 想先验证一个较弱的前提，即多个月份新建过带监控任务的营销计划的创建账号有多少。即便查到，也要逐案确认采购主体、实际投放、下一轮预算及授权范围。

### 本次状态

- 2026-12-15 16:56:23、16:57:57，Asia/Shanghai。只读配置连接在建立会话前返回 OperationalError 2003。实例全局只读、会话只读、库表、环境、时间类型、时区、行数和执行计划均未在线验证。没有执行客户业务查询，未取联系人、素材、订单或原始数据。无两库数值可对账。不能当成零。
- 已有汇总见[周表说明](../tracks/baseline.md#weekly)。以历史汇总与公开入口作访谈的抽样依据，不将其当作分母。定向内部文档搜索没有带来有效的购买记录。
- 代码只用于列出需要核对的对象。旧库 `KOLServer` 的 master 静态快照 69e79c2b47，`ServiceInternal/src/main/resources/com/nox/kol/mapper/` 之 `KolCampaignMapper.xml`、`CampaignCommStatusMapper.xml`、`VideoMonitorTaskMapper.xml`。
- 新库 `kol_server_v2` 的 master 静态快照 2913c0dd，`main.server/src/main/resources/com/nox/kol/main/server/mapper/` 之 `campaign/query/CampaignQueryMapper.xml`、`campaign/cooperation/CampaignCooperationMapper.xml`、`monitor/MonitorCampaignMapper.xml`、`monitor/MonitorMisTaskMapper.xml`，以及 `modules/monitor/entity/VideoMonitorTask.java`。

### 可以复查的最小口径

先确认两个库的服务归属、线上数据环境、连接和权限、删除及历史迁移、任务关系、索引和上海时区。下方是**未执行的只读草案**，只在核定同库关系、时间列按上海时区表达且支持该语法时成立。取计划创建在 2026 年 9 月 1 日至 12 月 1 日左闭右开范围的三个整月。核对查询时仍存在的监控关联，未限定监控创建发生在相同月份。按计划主键判断是否存在，不把多个视频累加。按创建账号去重，不视为付费母组织。

```sql
SELECT months_with_monitored_campaigns, COUNT(*) AS creators_of_campaigns
FROM (
  SELECT c.creator_uid,
         COUNT(DISTINCT DATE_FORMAT(c.create_time, '%Y-%m')) AS months_with_monitored_campaigns
  FROM kol_campaign c
  WHERE c.delete_status = 0
    AND c.create_time >= '2026-09-01 00:00:00'
    AND c.create_time <  '2026-12-01 00:00:00'
    AND c.creator_uid IS NOT NULL AND c.creator_uid <> ''
    AND EXISTS (
      SELECT 1 FROM video_monitor_task t
      WHERE t.campaign_id = c.id AND t.status IN (2, 3)
    )
  GROUP BY c.creator_uid
) AS monthly_users
GROUP BY months_with_monitored_campaigns
ORDER BY months_with_monitored_campaigns;
```

先核是否覆盖直接关联以外的监控任务、测试记录和软删除，确认状态 2 监控中、3 已完成。按日抽查边界、核关联缺失率。账号在 2 或 3 个不同月份出现可作候选信号。计划创建人可能是代理经办人，也可能有多个账号。同一个客户长期使用一个计划会被漏掉。

若改做发布口径，需另查旧记录 `kol_campaign_comm_status` 的 `chat_status` 中 4、6 以及新记录 `kol_campaign_cooperation_record` 中 COMPLETED、PUBLISHED。分别核对已完成、已发布的含义和迁移关系，不能和已确认、发布中混用，也不能直接合并两份计数。抽样再核本人同意、旧合同、品牌本期预算和试验负责人。只保留匿名汇总。
