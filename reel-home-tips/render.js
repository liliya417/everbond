const {chromium}=require('playwright');const fs=require('fs');
const OUT=__dirname+'/frames';fs.mkdirSync(OUT,{recursive:true});
(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:1080,height:1920},deviceScaleFactor:1});
await p.goto('file://'+__dirname+'/reel.html');await p.waitForTimeout(500);
const FPS=30,DUR=55.6,N=Math.ceil(FPS*DUR);
for(let i=0;i<N;i++){await p.evaluate(t=>render(t),i/FPS);await p.screenshot({path:`${OUT}/f${String(i).padStart(5,'0')}.jpg`,type:'jpeg',quality:93,clip:{x:0,y:0,width:1080,height:1920}});if(i%300===0)console.log('frame',i,'/',N);}
await b.close();console.log('done');})();
