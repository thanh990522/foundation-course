const { chromium } = require('playwright');
const path = process.argv[2]; const shot = process.argv[3] || require('path').join(__dirname, 'out', 'shot');
(async () => {
  const b = await chromium.launch();
  const p = await b.newPage({ viewport: { width: 1280, height: 900 } });
  const errs = [];
  p.on('pageerror', e => errs.push('pageerror ' + e.message));
  p.on('console', m => { if (m.type() === 'error') errs.push('console ' + m.text()); });
  await p.goto('file://' + path); await p.waitForTimeout(500);
  const r = await p.evaluate(async () => {
    const out = {};
    // show every panel/sub so everything is clickable
    document.querySelectorAll('.panel,.sub,.qt-pane').forEach(x => x.classList.add('on'));
    // typed questions: first accepted answer must be marked ok
    let bad = [], n = 0;
    document.querySelectorAll('.question').forEach(q => {
      const f = q.querySelector('.response'); if (!f.dataset.answer) return;
      n++; f.value = f.dataset.answer.split('|')[0]; f.dispatchEvent(new Event('input'));
      q.querySelector('.check').click();
      if (!f.classList.contains('ok')) bad.push(f.id + ':' + f.value);
      // model must also be accepted
      f.value = f.dataset.model; q.querySelector('.check').click();
      if (!f.classList.contains('ok')) bad.push(f.id + ' model:' + f.dataset.model);
    });
    out.typed = n; out.typedBad = bad;
    // mcq
    bad = []; n = 0;
    document.querySelectorAll('.mcq').forEach(m => {
      n++; const btn = [...m.querySelectorAll('.opts button')].find(x => x.dataset.v === m.dataset.ans);
      if (!btn) { bad.push(m.id + ' no option = ans'); return; }
      btn.click(); if (!m.dataset.done) bad.push(m.id);
      const vals = [...m.querySelectorAll('.opts button')].map(x => x.dataset.v);
      if (new Set(vals).size !== vals.length) bad.push(m.id + ' duplicate options');
    });
    out.mcq = n; out.mcqBad = bad;
    // matching: link by key
    const MX = window.MATCH_EX.vp1;
    MX.left.forEach(l => { document.querySelector(`[data-match="vp1"] .node[data-side="L"][data-id="${l.id}"]`).click(); document.querySelector(`[data-match="vp1"] .node[data-side="R"][data-id="${MX.key[l.id]}"]`).click(); });
    document.querySelector('[data-check="vp1"]').click();
    out.matchOk = document.querySelectorAll('[data-match="vp1"] .node.ok').length;
    // bank
    const BK = window.BANK_EX.vp3; out.bankWordsUnique = new Set(BK.words).size === BK.items.length && BK.items.every(i => BK.words.includes(i.ans));
    document.querySelectorAll('[data-ex="vp3"] > li').forEach((li, i) => {
      const ans = li.querySelector('.gap').dataset.ans;
      document.querySelector(`[data-bank="vp3"] .chip[data-word="${CSS.escape(ans)}"]`).click();
      li.querySelector('.gap').click(); li.querySelector('button').click();
    });
    out.bankOk = document.querySelectorAll('[data-ex="vp3"] .gap.ok').length;
    // test
    const T = document.querySelector('.test');
    T.querySelectorAll('.ti').forEach(li => {
      const a = li.dataset.ans.split('|')[0];
      if (li.dataset.kind === 'mc') { const r = [...li.querySelectorAll('input')].find(x => x.value === a); if (r) r.checked = true; }
      else li.querySelector('input[type=text]').value = a;
    });
    T.querySelector('[data-submit]').click();
    out.testItems = T.querySelectorAll('.ti').length; out.score = T.querySelector('.score').textContent;
    // vocab cards
    out.vocabCards = document.querySelectorAll('.wcard').length;
    // ids unique
    const ids = [...document.querySelectorAll('[id]')].map(x => x.id); out.dupIds = ids.filter((x, i) => ids.indexOf(x) !== i);
    // audio
    const au = [...document.querySelectorAll('audio')];
    await Promise.all(au.map(a => new Promise(res => { if (a.readyState >= 1) return res(); a.addEventListener('loadedmetadata', res, { once: true }); a.addEventListener('error', res, { once: true }); a.load(); setTimeout(res, 5000); })));
    out.audio = au.map(a => [a.currentSrc.split('/').pop(), Math.round(a.duration)]);
    out.lessonId = document.querySelector('meta[name=lesson-id]').content; out.title = document.title;
    return out;
  });
  console.log(JSON.stringify(r, null, 1));
  // mobile layout
  const m = await b.newPage({ viewport: { width: 390, height: 844 } });
  await m.goto('file://' + path); await m.waitForTimeout(400);
  const ov = [];
  for (const pid of ['p-start', 'p-vocab', 'p-grammar', 'p-listening', 'p-reading', 'p-writing', 'p-speaking', 'p-review']) {
    await m.click(`nav.tabs button[data-panel="${pid}"]`); await m.waitForTimeout(250);
    const w = await m.evaluate(() => document.documentElement.scrollWidth); if (w > 392) ov.push(pid + ':' + w);
  }
  console.log('mobile overflow:', ov);
  await m.click('nav.tabs button[data-panel="p-speaking"]'); await m.waitForTimeout(300);
  await m.screenshot({ path: shot + '_m_speaking.png', fullPage: false });
  await p.goto('file://' + path); await p.waitForTimeout(500);
  await p.screenshot({ path: shot + '_d_start.png' });
  await p.click('nav.tabs button[data-panel="p-vocab"]'); await p.waitForTimeout(300);
  await p.screenshot({ path: shot + '_d_vocab.png' });
  await p.click('nav.tabs button[data-panel="p-reading"]'); await p.click('.subtabs button[data-sub="reading3"]'); await p.waitForTimeout(300);
  await p.screenshot({ path: shot + '_d_read3.png' });
  console.log('errors:', errs);
  await b.close();
})();
