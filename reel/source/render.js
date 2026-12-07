const {chromium}=require('playwright');const fs=require('fs');const path=require('path');
(async()=>{
 const [mode,a,b,out]=process.argv.slice(2);
 const br=await chromium.launch();const pg=await br.newPage({viewport:{width:1080,height:1920},deviceScaleFactor:1});
 pg.on('console',m=>console.log('console:',m.text()));pg.on('pageerror',e=>console.log('ERR',e.message));
 await pg.goto('file://'+path.resolve('reel.html'));await pg.evaluate(()=>window.ready);
 const el=await pg.$('#stage');
 if(mode==='stills'){ // a = comma list of times
  for(const t of a.split(',')){await pg.evaluate(t=>render(+t),t);await el.screenshot({path:`${b}/still_${t}.png`});}
 } else if(mode==='cover'){
  await pg.evaluate(()=>render(4.6,true));await el.screenshot({path:out});
 } else {
  fs.mkdirSync(out,{recursive:true});
  for(let f=+a;f<+b;f++){await pg.evaluate(f=>render(f/30),f);await el.screenshot({path:`${out}/f${String(f).padStart(5,'0')}.png`});}
 }
 await br.close();
})().catch(e=>{console.error("FAIL",e);process.exit(1);});
