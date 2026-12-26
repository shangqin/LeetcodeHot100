;(() => {
  'use strict';
  const key = 'LeetcodeHot100:study';
  const config = JSON.parse(document.getElementById('study-config').textContent);
  const ids = new Set(config.ids.map(String));
  const statuses = ['new', 'practicing', 'mastered'];
  const $ = s => document.querySelector(s);
  const all = s => Array.from(document.querySelectorAll(s));
  const tools = all('.study-tools');
  const detailId = $('.lesson-tools')?.dataset.question;
  const empty = () => ({format: key, schema: 1, last: null, records: {}});
  const defaults = {status: 'new', starred: false, position: null};
  const isObject = x => x !== null && typeof x === 'object' && !Array.isArray(x);
  let data = empty();
  let writable = true;

  // Only transfer values in this site's schema. Never render text or URLs from a file.
  function validate(input) {
    if (!isObject(input) || input.format !== key || input.schema !== 1 || !isObject(input.records))
      throw Error('无法识别备份文件或格式版本。');
    const result = empty();
    for (const [id, record] of Object.entries(input.records)) {
      if (!ids.has(id) || !isObject(record) || !statuses.includes(record.status)
          || typeof record.starred !== 'boolean') throw Error('题号、进度或星标格式无效。');
      const pos = record.position;
      if (pos !== null) {
        if (!isObject(pos) || typeof pos.section !== 'string' || !/^[a-z][a-z0-9-]{0,48}$/.test(pos.section)
            || !Number.isFinite(pos.ratio) || pos.ratio < 0 || pos.ratio > 1)
          throw Error('阅读位置无效。');
      }
      result.records[id] = {
        status: record.status, starred: record.starred,
        position: pos && {section: pos.section, ratio: pos.ratio}
      };
    }
    if (input.last !== null && (typeof input.last !== 'string' || !result.records[input.last]?.position))
      throw Error('最近阅读的题号无效。');
    result.last = input.last;
    return result;
  }

  function warn(text) {
    $('.save-warning').hidden = false;
    $('.save-warning').textContent = text;
  }
  function read() {
    if (!writable) return data;
    try {
      const raw = localStorage.getItem(key);
      return raw === null ? empty() : validate(JSON.parse(raw));
    } catch {
      writable = false;
      warn('无法读取学习记录。当前页面的更改仅临时保留，请检查浏览器存储权限或已有记录。');
      return data;
    }
  }
  function write(next, restoring = false) {
    try {
      if (!writable && !restoring) throw Error();
      // One atomic write keeps the previous backup intact on quota errors.
      localStorage.setItem(key, JSON.stringify(next));
    } catch {
      if (restoring) return false;
      writable = false;
      warn('未能保存到浏览器。当前变更仅在本页有效，关闭前请在首页导出可用记录。');
    }
    data = next;
    return true;
  }
  function edit(id, changes) {
    const next = read();
    next.records[id] = {...defaults, ...next.records[id], ...changes};
    if (changes.position) next.last = id;
    write(next);
  }
  function record(id) {
    return data.records[id] || defaults;
  }

  const entries = all('.entry');
  const chapters = all('.topic');
  const links = all('nav a');
  const onlyStars = $('#only-stars');
  function filter() {
    let count = 0;
    const term = $('#search').value.trim().toLowerCase().replace(/^#/, '');
    const subject = $('#subject').value;
    const level = $('#level').value;
    const status = $('#progress-filter').value;
    const favorites = onlyStars.getAttribute('aria-pressed') === 'true';
    chapters.forEach((chapter, i) => {
      let n = 0;
      for (const row of chapter.querySelectorAll('.entry')) {
        const {id, level: difficulty} = row.dataset;
        const r = record(id);
        const matches = /^\d+$/.test(term) ? Number(term) === Number(id)
          : (row.querySelector('.lesson-link').textContent + row.title).toLowerCase().includes(term);
        row.hidden = !(matches && (!level || difficulty === level) && (!subject || subject === chapter.id)
          && (!status || status === r.status) && (!favorites || r.starred));
        if (!row.hidden) n++;
      }
      links[i].hidden = chapter.hidden = n === 0;
      chapter.querySelector('.row small').textContent = n + ' 题';
      count += n;
    });
    $('.filters output').textContent = count + ' / ' + entries.length;
    $('#empty').hidden = count > 0;
    mark();
  }

  function refresh() {
    const counts = {new: 0, practicing: 0, mastered: 0};
    for (const el of tools) {
      const r = record(el.dataset.question);
      const star = el.querySelector('.star');
      star.setAttribute('aria-pressed', String(r.starred));
      star.title = r.starred ? '取消收藏' : '加入收藏';
      const select = el.querySelector('.mastery');
      select.value = select.dataset.status = r.status;
      counts[r.status]++;
    }
    if (detailId) return;
    for (const status of statuses) $('#count-' + status).textContent = counts[status];
    const percent = Math.round(100 * counts.mastered / entries.length) + '%';
    $('#percent').textContent = percent;
    $('.ring').style.setProperty('--done', percent);
    const link = $('#resume');
    const current = entries.find(el => el.dataset.id === data.last);
    link.href = (current || entries[0]).querySelector('.lesson-link').getAttribute('href');
    link.textContent = current ? '继续阅读 →' : '从两数之和开始 →';
    const label = current && config.labels[record(data.last).position.section];
    $('#resume-detail').textContent = current
      ? data.last + '. ' + current.querySelector('strong').textContent + ' · ' +
        (typeof label === 'string' ? label : '题意与示例') : '';
    filter();
  }

  for (const el of tools) {
    const id = el.dataset.question;
    el.querySelector('.star').addEventListener('click', () => {
      edit(id, {starred: !record(id).starred});
      refresh();
    });
    el.querySelector('.mastery').addEventListener('change', event => {
      edit(id, {status: event.target.value});
      refresh();
    });
  }

  function setupHome() {
    for (const el of all('.filters input,.filters select')) el.addEventListener('input', filter);
    onlyStars.onclick = () => {
      onlyStars.setAttribute('aria-pressed', String(onlyStars.getAttribute('aria-pressed') !== 'true'));
      filter();
    };
    $('#clear').onclick = () => {
      for (const input of all('.filters input,.filters select')) input.value = '';
      onlyStars.setAttribute('aria-pressed', 'false');
      filter();
    };

    const dialog = $('#backup');
    const file = $('#backup-file');
    const message = $('#backup-message');
    let preview = null;
    let generation = 0;
    function reset() {
      generation++;
      preview = null;
      $('#backup-prompt').hidden = true;
      message.textContent = '';
      file.value = '';
    }
    $('#backup-open').onclick = () => {
      reset();
      dialog.showModal();
    };
    dialog.onclose = reset;
    $('#backup-export').onclick = () => {
      const now = new Date().toISOString();
      const text = JSON.stringify({...read(), exportedAt: now}, null, 2);
      const href = URL.createObjectURL(new Blob([text], {type: 'application/json'}));
      const a = document.createElement('a');
      a.href = href;
      a.download = 'LeetcodeHot100-' + now.replace(/[:.]/g, '-') + '.json';
      a.click();
      setTimeout(() => URL.revokeObjectURL(href), 10000);
    };
    $('#backup-import').onclick = () => { reset(); file.click(); };
    file.onchange = async () => {
      const selected = file.files[0];
      reset();
      if (!selected) return;
      const request = generation;
      try {
        if (selected.size > 256 * 1024) throw Error('文件过大，请选择本站导出的 JSON 备份。');
        const text = await selected.text();
        if (request !== generation) return;
        const input = JSON.parse(text);
        const next = validate(input);
        if (typeof input.exportedAt !== 'string' || !Number.isFinite(Date.parse(input.exportedAt)))
          throw Error('备份时间无效。');
        preview = next;
        const records = Object.values(next.records);
        $('#preview').textContent = '备份时间 ' + new Date(input.exportedAt).toLocaleString('zh-CN')
          + '。将恢复 ' + records.length + ' 道题的记录，其中 ' + records.filter(r => r.starred).length
          + ' 道已收藏，' + records.filter(r => r.status === 'mastered').length + ' 道已掌握。';
        $('#backup-prompt').hidden = false;
        $('#cancel-import').focus();
      } catch (error) {
        if (request === generation) message.textContent =
          (error instanceof SyntaxError ? '文件不是有效的 JSON。' : error.message) + '原记录未更改。';
      }
    };
    $('#cancel-import').onclick = reset;
    $('#confirm-import').onclick = () => {
      if (!preview) return;
      if (!write(preview, true)) {
        message.textContent = '无法写入浏览器存储，原记录未更改。';
        return;
      }
      writable = true;
      if (location.protocol !== 'file:') $('.save-warning').hidden = true;
      reset();
      refresh();
      message.textContent = '已恢复学习记录。';
    };
  }

  function setupReading() {
    const sections = links.map(a => document.getElementById(a.hash.slice(1))).filter(Boolean);
    const header = $('body > header');
    let ready = false, dirty = false, timer, printing = false;
    const top = el => el.getBoundingClientRect().top + window.scrollY;
    // Capture and restore on the same line that native fragment links use.
    const offset = () => parseFloat(getComputedStyle(document.documentElement).scrollPaddingTop)
      || header.offsetHeight + 20;
    const start = i => i === 0 ? 0 : top(sections[i]) - offset();
    const end = i => i + 1 < sections.length ? start(i+1) : document.documentElement.scrollHeight;
    function capture() {
      const y = Math.max(0, scrollY);
      if (y > 0 && y + innerHeight >= document.documentElement.scrollHeight - 2)
        return {section: sections.at(-1).id, ratio: 1};
      let i = 0;
      while (i + 1 < sections.length && start(i+1) <= y + 1) i++;
      const ratio = (y - start(i)) / Math.max(1, end(i) - start(i));
      return {section: sections[i].id, ratio: Math.max(0, Math.min(1, ratio))};
    }
    function save() {
      clearTimeout(timer);
      if (!ready || printing || !dirty) return;
      dirty = false;
      edit(detailId, {position: capture()});
    }
    function queueSave() {
      if (!ready || printing || document.hidden) return;
      dirty = true;
      clearTimeout(timer);
      timer = setTimeout(save, 180);
    }
    window.addEventListener('scroll', queueSave, {passive: true});
    window.addEventListener('pagehide', save);
    document.addEventListener('visibilitychange', () => {
      if (document.hidden) save();
      else if (!ready) restore();
    });
    window.addEventListener('beforeprint', () => { printing = true; });
    window.addEventListener('afterprint', () => { printing = false; });
    function restore() {
      if (ready || document.hidden || matchMedia('print').matches) return;
      const pos = record(detailId).position;
      const i = pos ? sections.findIndex(section => section.id === pos.section) : -1;
      const anchor = document.getElementById(location.hash.slice(1));
      if (anchor) anchor.scrollIntoView({behavior: 'instant'});
      else if (pos) scrollTo({top: i < 0 ? 0 : start(i) + pos.ratio * (end(i) - start(i)), behavior: 'instant'});
      ready = dirty = true;
      save();
    }
    document.fonts.ready.then(() => requestAnimationFrame(restore));
    // A stale background tab must not overwrite a newly imported reading record.
    return () => { dirty = false; clearTimeout(timer); };
  }

  data = read();
  if (location.protocol === 'file:')
    warn('本地文件的学习记录可能无法跨页共享。建议从 GitHub Pages 或本地 HTTP 服务打开。');
  refresh();
  const cancelSave = detailId ? setupReading() : setupHome();
  const reload = () => { data = read(); refresh(); };
  window.addEventListener('pageshow', event => { if (event.persisted || !detailId) reload(); });
  window.addEventListener('storage', event => {
    if (event.key !== key && event.key !== null) return;
    const old = record(detailId).position;
    reload();
    if (detailId && JSON.stringify(old) !== JSON.stringify(record(detailId).position)) cancelSave();
  });
})();
