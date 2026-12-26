// Exercise a shared origin without starting a server or contacting external sites.
const { chromium } = require('playwright');
const fs = require('node:fs');
const path = require('node:path');
const assert = require('node:assert/strict');
const base = 'https://hot100.test/';
const key = 'LeetcodeHot100:study';

async function run(browser) {
  const context = await browser.newContext({viewport: {width: 1280, height: 850}});
  const errors = [];
  context.on('page', page => page.on('pageerror', e => errors.push(e.message)));
  await context.route('**/*', route => {
    const url = route.request().url();
    if (!url.startsWith(base)) throw Error('Unexpected network request ' + url);
    const name = path.basename(new URL(url).pathname);
    return route.fulfill({path: path.join('output', name || 'index.html'), contentType: 'text/html'});
  });
  const p = await context.newPage();
  p.setDefaultTimeout(4500);
  const home = base+'index.html';
  const one = base+'001-two-sum.html';
  const rain = base+'042-trapping-rain-water.html';
  const row = id => '.entry[data-id="'+id+'"] ';
  const stored = () => p.evaluate(k => JSON.parse(localStorage.getItem(k)), key);
  const waitForReading = async (id, section) => {
    await p.waitForFunction(([k,id,s]) => {
      const data = JSON.parse(localStorage.getItem(k));
      return data?.last === id && data.records[id].position.section === s;
    }, [key, id, section]);
  };
  const scroll = selector => p.evaluate(sel => {
    const y = document.querySelector(sel).getBoundingClientRect().top + scrollY + 188;
    scrollTo({top: y, behavior:'instant'});
    return scrollY;
  }, selector);
  const assertRestored = async y => p.waitForFunction(y => Math.abs(scrollY-y)<3, y);

  await p.goto(home);
  assert.equal(await p.textContent('#count-new'),'100');
  assert.equal(await p.getAttribute('#resume','href'),'001-two-sum.html');
  await p.click(row(42)+'.star');
  assert.equal(p.url(), home);
  assert.equal(await p.inputValue(row(42)+'.mastery'),'new');
  await p.selectOption(row(42)+'.mastery','practicing');
  await p.selectOption(row(1)+'.mastery','mastered');
  assert.equal(await p.textContent('#percent'),'1%');
  await p.click('#only-stars');
  await p.fill('#search', '接雨');
  await p.selectOption('#subject','c2');
  await p.selectOption('#level','困难');
  await p.selectOption('#progress-filter','practicing');
  assert.equal(await p.locator('.entry:visible').count(),1);
  assert.equal(await p.textContent('#count-new'),'98');
  await p.selectOption('#progress-filter','new');
  assert(await p.isVisible('#empty'));
  await p.click('#clear');
  assert.equal(await p.locator('.entry:visible').count(),100);
  await p.click(row(1)+'.lesson-link');
  await waitForReading('1','task');
  await p.click('.star');
  assert.equal(await p.inputValue('.mastery'),'mastered');
  const firstY = await scroll('#once');
  await waitForReading('1','once');
  await p.goBack();
  assert.equal(await p.getAttribute(row(1)+'.star','aria-pressed'),'true');
  await p.goto(rain);
  await waitForReading('42','q42');
  assert.equal(await p.inputValue('.mastery'),'practicing');
  await p.click('.star');
  await p.selectOption('.mastery','mastered');
  const rainY = await scroll('#q42m3');
  await waitForReading('42','q42m3');
  await p.goto(home);
  assert.equal(await p.textContent('#percent'),'2%');
  assert.equal(await p.getAttribute(row(42)+'.star','aria-pressed'),'false');
  assert.match(await p.textContent('#resume-detail'), /接雨水.*水位/);
  await p.screenshot({path:'tmp/study-home.png'});
  await p.click('#resume');
  await assertRestored(rainY);
  await p.goto(one);
  await assertRestored(firstY);
  await p.goto(rain+'#q42m1');
  await waitForReading('42','q42m1');
  await p.goto(home);
  await p.setViewportSize({width:375,height:812});
  await p.evaluate(()=>scrollTo({top:0,behavior:'instant'}));
  await p.screenshot({path:'tmp/study-mobile.png'});
  for (const width of [320,375,540,768,980,1024]) {
    await p.setViewportSize({width,height:812});
    assert(await p.evaluate(()=>document.documentElement.scrollWidth<=innerWidth),'overflow at '+width);
  }
  await p.setViewportSize({width:375,height:812});
  await p.goto(one);
  await waitForReading('1','once');
  const mobileY=await scroll('#sort');
  await waitForReading('1','sort');
  await p.reload();
  await assertRestored(mobileY);
  await p.evaluate(()=>scrollTo({top:document.documentElement.scrollHeight,behavior:'instant'}));
  await waitForReading('1','quiz');
  assert.equal((await stored()).records[1].status,'mastered');
  assert.equal((await stored()).records[1].position.ratio,1);
  await p.emulateMedia({media:'print'});
  assert(!await p.isVisible('.study-tools'));
  await p.emulateMedia({media:'screen'});
  await p.goto(home);

  await p.click('#backup-open');
  const download=p.waitForEvent('download');
  await p.click('#backup-export');
  const backup=JSON.parse(fs.readFileSync(await (await download).path(),'utf8'));
  const {exportedAt,...original}=backup;
  assert(exportedAt);
  assert.deepEqual(await stored(),original);
  await p.keyboard.press('Escape');
  await p.selectOption(row(1)+'.mastery','new');
  const before = await stored();
  assert.notDeepEqual(before,original);
  await p.click('#backup-open');
  const upload = async (object) => {
    const choosing = p.waitForEvent('filechooser');
    await p.click('#backup-import');
    await (await choosing).setFiles({name:'test.json',mimeType:'application/json',
      buffer:Buffer.from(typeof object==='string'?object:JSON.stringify(object))});
  };
  for (const bad of ['{', {...backup,schema:9}, {...backup,records:{9999:original.records[1]}},
    {...backup, records:{1:{...original.records[1],status:'bad'}}},
    {...backup, records:{1:{...original.records[1],position:{section:'sort',ratio:-1}}}}]) {
    await upload(bad);
    await p.waitForSelector('#backup-message:not(:empty)');
    assert(!await p.isVisible('#confirm-import'));
    assert.deepEqual(await stored(),before);
  }
  await upload(backup);
  await p.click('#cancel-import');
  assert.deepEqual(await stored(),before);
  await upload(backup);
  await p.waitForSelector('#confirm-import');
  await p.screenshot({path:'tmp/study-import.png'});
  await p.evaluate(()=>{Storage.prototype.setItem=()=>{throw new DOMException('quota','QuotaExceededError')}});
  await p.click('#confirm-import');
  assert.deepEqual(await stored(),before);
  await p.reload();
  await p.click('#backup-open');
  await upload(backup);
  await p.click('#confirm-import');
  assert.deepEqual(await stored(),original);
  await p.keyboard.press('Escape');
  assert.equal(await p.textContent('#percent'),'2%');
  // Forgotten sections from an older version must fall back to the beginning.
  const old = JSON.parse(JSON.stringify(backup));
  old.records[1].position.section = 'retired';
  await p.click('#backup-open');
  await upload(old);
  await p.click('#confirm-import');
  await p.goto(one);
  await waitForReading('1','task');
  assert.equal(await p.evaluate(()=>scrollY),0);
  await p.goto(home);
  const another = await context.newPage();
  await another.goto(rain);
  await another.selectOption('.mastery','new');
  await p.waitForFunction(()=>document.querySelector('#percent').textContent==='1%');
  await another.close();
  await p.addInitScript(()=>Object.defineProperty(window,'localStorage',{get(){throw Error('blocked')}}));
  await p.reload();
  assert(await p.isVisible('.save-warning'));
  await p.click(row(1)+'.star');
  assert.equal(await p.getAttribute(row(1)+'.star','aria-pressed'),'true');
  await p.goto(rain);
  assert(await p.isVisible('h1'));
  await p.click('#next');
  assert.deepEqual(errors,[]);
  console.log('Progress, filters, reading positions, backup/restore and storage failures passed.');
  await context.close();
}

(async()=>{
  const browser=await chromium.launch({channel:'chrome',headless:true});
  try {await run(browser)} finally {await browser.close()}
})();
