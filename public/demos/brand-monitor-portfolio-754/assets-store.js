// File-based review copy: share identical data blocks across drill-down links.
(function () {
  'use strict';

  const links = 'brand754:assets:';
  const blocks = 'brand754:asset-block:';

  const reports = 'brand754:report:';
  const readReport = id => id && JSON.parse(localStorage.getItem(reports + id));
  function writeReport(id, context) {
    const value = JSON.stringify(context);
    if (localStorage.getItem(reports + id) !== value) localStorage.setItem(reports + id, value);
  }

  function checkSource(header) {
    const report = readReport(header.reviewId);
    if (!report || report.scenario !== header.reviewScene) throw Error('来源范围已失效，请从当前报告重新打开。');
    if (!['editor', 'viewer'].includes(report.role)) throw Error('当前身份无权查看来源资产。');
    const active = new Set(report.views.filter(view => view.active).map(view => view.id));
    if ((header.requiredViews || []).some(id => !active.has(id))) throw Error('来源子视图已停用，请从报告重新打开。');
    if (report.id !== header.batchId) {
      const error = Error('结果已更新，此名单对应的快照已过期。');
      error.currentReport = '?review=' + encodeURIComponent(header.reviewId) + '#report';
      throw error;
    }
  }

  function putBlock(data) {
    const json = JSON.stringify(data);
    let hash = 2166136261;
    for (let i = 0; i < json.length; i++) hash = Math.imul(hash ^ json.charCodeAt(i), 16777619);
    const stem = blocks + (hash >>> 0).toString(36) + '-' + json.length;
    let name = stem;
    for (let i = 1; ; i++) {
      const previous = localStorage.getItem(name);
      if (previous === json) return name;
      if (previous === null) {
        localStorage.setItem(name, json);
        return name;
      }
      name = stem + '-' + i;
    }
  }

  function getBlock(name) {
    if (typeof name !== 'string' || !name.startsWith(blocks)) throw Error('名单数据无效');
    const raw = localStorage.getItem(name);
    if (raw === null) throw Error('名单数据已失效');
    return JSON.parse(raw);
  }

  function write(key, payload) {
    const { records, views, accounts, ids, ...header } = payload;
    const refs = [];
    for (let i = 0; i < records.length; i += 128) refs.push(putBlock(records.slice(i, i + 128)));
    const manifest = { format: 'blocks-v1', header, records: refs, views: putBlock(views) };
    if (accounts) manifest.accounts = putBlock(accounts);
    if (ids) manifest.ids = putBlock(ids);
    // Publish the link only after every block has been written successfully.
    localStorage.setItem(links + key, JSON.stringify(manifest));
  }

  function read(key) {
    const raw = localStorage.getItem(links + key);
    if (!raw) return null;
    const manifest = JSON.parse(raw);
    checkSource(manifest.header || manifest);
    if (manifest.format === 'retired') throw Error('来源名单已失效，请从报告重新打开。');
    if (manifest.format !== 'blocks-v1') return manifest;
    const records = manifest.records.flatMap(getBlock);
    const payload = { ...manifest.header, records, views: getBlock(manifest.views) };
    if (manifest.ids) payload.ids = getBlock(manifest.ids);
    if (manifest.accounts) payload.accounts = getBlock(manifest.accounts);
    return payload;
  }

  function prune() {
    const keep = new Set();
    const candidates = [];
    for (let i = 0; i < localStorage.length; i++) {
      const name = localStorage.key(i);
      if (name.startsWith(blocks)) candidates.push(name);
      if (!name.startsWith(links)) continue;
      let item;
      try { item = JSON.parse(localStorage.getItem(name)); } catch { continue; }
      if (item?.format === 'blocks-v1') {
        for (const block of [...item.records, item.views, item.accounts, item.ids]) keep.add(block);
      }
    }
    for (const name of candidates) if (!keep.has(name)) localStorage.removeItem(name);
  }

  window.BrandAssetStore = {
    read, readReport, writeReport,
    write(key, payload) {
      try { write(key, payload); }
      catch (error) { prune(); throw error; }
    },
    retire(keys) {
      for (const key of keys) {
        const raw = localStorage.getItem(links + key);
        if (!raw) continue;
        const { header } = JSON.parse(raw);
        if (!header) continue;
        const { reviewId, reviewScene, requiredViews, batchId } = header;
        localStorage.setItem(links + key, JSON.stringify({format: 'retired', header: {reviewId, reviewScene, requiredViews, batchId}}));
      }
      if (keys.size) prune();
    }
  };
})();
