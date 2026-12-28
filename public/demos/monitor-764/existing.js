'use strict'

// 只负责把主 Demo 的交互映射到原有三个维度。样例数据离线生成，不发出请求。
const existingLabels = (() => {
  const groups = [['d1', 1, '视频标签', 1], ['d2', 1, '额外标签 1', 2], ['d3', 1, '额外标签 2', 3]]
  const dimension = group => Number(group.slice(1))
  const emptyId = group => 'empty-' + group
  const emptyGroup = id => /^empty-d[123]$/.test(id) ? id.slice(6) : ''
  const editable = (actor, group) => group === 'd1' || actor === 'admin'
  const initialRules = () => ({ d1: 'all', d2: 'all', d3: 'all' })

  function sample(seed) {
    const samples = [
      '新品首发', '深度体验', '横向对比', '使用技巧', '购前清单', '功能演示',
      '户外实测', '城市通勤', '旅行记录', '居家收纳', '骑行装备', '露营搭建',
      '轻量出行', '好物推荐', '装备清单', '限时优惠', '粉丝福利', '直播回放',
      '有奖互动', '评论抽奖', '折扣码', '新品预热', '返场活动', '官方联动',
      '达人共创', '二次授权', '素材待收', '已归档', '待补充链接', '待审稿',
      '内容返修', '发布延期', '合作完成', '长线合作', '潜在合作', '首轮投放',
      '转化追踪', '自然流量', '评论活跃', '收藏率高', '高完播', '播放增长',
      '品牌露出', '口播植入', '达人出镜', '图文笔记', '短视频', '长视频'
    ]
    const names = [...seed.tags.slice(0, 16).map(t => t[3]), ...samples, '北美组', '高意向']
    const colors = ['blue', 'green', 'orange', 'purple', 'red']
    const tags = names.map((name, i) => [
      't' + (i + 1), 1, i < 64 ? 'd1' : i === 64 ? 'd2' : 'd3',
      name, i < 16 ? seed.tags[i][4] : colors[i % colors.length], false, i
    ])
    // 第六条只带额外标签，第七条完全没有标签。这样可验证按维度判空和权限隔离。
    const bindings = [
      [1,9,65], [2,5,24,66], [4,10,65,66], [3,13,66], [2,9,6,23], [65], [], [1,5,17]
    ]
    const videos = seed.videos.map((row, i) => [...row.slice(0,5), bindings[i].map(id => 't'+id)])
    return { groups, tags, videos }
  }

  // 偏好键按账号和样例字典隔离。旧置顶接口修改共享排序，演示不会调用它。
  const key = actor => 'nox-monitor-tag-demo:existing:northstar-v1:' + actor
  function loadPrefs(actor, tags) {
    const admin = actor === 'admin'
    let saved
    try { saved = JSON.parse(localStorage.getItem(key(actor))) } catch {}
    const clean = (list, fallback, permitted, max) =>
      [...new Set(Array.isArray(list) ? list : fallback)].filter(permitted).slice(0, max)
    const allowed = new Set(tags.filter(t => editable(actor,t[2])).map(t => t[0]))
    return {
      pins: clean(saved?.pins, admin ? ['t9','t1'] : [], id => allowed.has(id), 12),
      shortcuts: clean(saved?.shortcuts, ['d2','d3'], id => admin && (id === 'd2' || id === 'd3'), 3),
      collapsed: { 'picker-1-d1': false, ...saved?.collapsed }
    }
  }
  function storePrefs(actor, prefs) {
    try { localStorage.setItem(key(actor), JSON.stringify(prefs)) } catch {}
  }

  // 只有「应用筛选」能生成本次条件。返回值覆盖旧接口的标签字段，用于离线对照。
  function buildRequest(authorized, selected, rules) {
    const allowed = new Map(authorized.map(t => [t[0],t[2]]))
    const active = new Set(allowed.values())
    const ids = [...new Set(selected)]
    const parts = new Map(groups.map(([group]) => [group, []]))
    for (const id of ids) {
      const group = emptyGroup(id) || allowed.get(id)
      if (!active.has(group)) throw Error('标签已不可用，请重新选择')
      parts.get(group).push(id)
    }
    const result = { labelIds: [], labelGroups: [], group1Count: null, group2Count: null, group3Count: null }
    for (const [group, values] of parts) {
      if (!values.length) continue
      const groupId = dimension(group)
      const withoutLabel = values.includes(emptyId(group))
      if (withoutLabel && values.length > 1) throw Error('本组无标签与普通标签互斥')
      // 旧平铺字段按维度保留勾选顺序，分组字段另按 ID 排序。
      const rawIds = withoutLabel ? [] : values.map(id => Number(id.slice(1)))
      const labelIds = [...rawIds].sort((a,b) => a-b)
      if (labelIds.length > 20) throw Error('每个分组最多选择 20 个标签')
      result.labelIds.push(...rawIds)
      if (withoutLabel) result['group'+groupId+'Count'] = 0
      result.labelGroups.push({ groupId, labelIds, matchType: rules[group] === 'any' ? 'OR' : 'AND', withoutLabel })
    }
    if (result.labelIds.length > 50) throw Error('视频标签筛选最多选 50 项')
    return result
  }

  function matches(request, tags) {
    return request.labelGroups.every(({groupId, labelIds, matchType, withoutLabel}) => {
      if (withoutLabel) return tags.every(t => t[2] !== 'd' + groupId)
      const hit = labelId => tags.some(t => t[0] === 't' + labelId)
      return matchType === 'AND' ? labelIds.every(hit) : labelIds.some(hit)
    })
  }

  return { sample, editable, initialRules, emptyId, emptyGroup, loadPrefs, storePrefs, buildRequest, matches }
})()
