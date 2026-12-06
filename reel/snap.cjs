// Usage: node snap.mjs outDir  -> one contact image per scene (mid/late point)
(async()=>{
const { chromium } = require('playwright');
const path = require('path');
const out = process.argv[2];
const b = await chromium.launch();
const p = await b.newPage({ viewport: { width: 1080, height: 1920 } });
const errs=[]; p.on('console', m => { if (m.type()!=='log') errs.push(m.text()); }); p.on('pageerror', e => errs.push(String(e)));
await p.goto('file://' + path.resolve(process.argv[3] || 'reel.html') + '?render=1');
const scenes = await p.evaluate(() => SCENES.map(s => [s.start, s.end]));
console.log('total', await p.evaluate(() => TOTAL), 'scenes', scenes.length);
for (let i = 0; i < scenes.length; i++) {
  const [s, e] = scenes[i];
  await p.evaluate(t => seek(t), e - 0.15);
  await p.screenshot({ path: `${out}/s${String(i).padStart(2,'0')}.png`, scale: 'css' });
}
console.log(errs.join('\n'));
await b.close();
})();
