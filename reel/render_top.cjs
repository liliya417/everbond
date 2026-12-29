// Renders the reel with a person's video in the top segment.
// Usage: node render_top.cjs <page.html> <bg_loop.mp4> <voice.mp3> <out.mp4>
// The page is rendered with ?top=1 as transparent PNG frames and laid over:
//   - a blurred, darkened copy of the video filling the top of the frame (y 0–700)
//   - the sharp video at y 290 (1080x520), so the head sits below the progress bar / tip label.
const { chromium } = require('playwright');
const { spawn } = require('child_process');
const path = require('path');
(async () => {
  const [page, bg, voice, out] = process.argv.slice(2);
  const fps = 30;
  const b = await chromium.launch();
  const p = await b.newPage({ viewport: { width: 1080, height: 1920 } });
  await p.goto('file://' + path.resolve(page) + '?render=1&top=1');
  await p.evaluate(() => document.fonts.ready);
  const total = await p.evaluate(() => TOTAL);
  const n = Math.ceil(total * fps);
  const fc = [
    '[1:v]split[s1][s2]',
    '[s1]crop=1080:700:0:0,boxblur=24:2,eq=brightness=-0.12:saturation=0.9[blur]',
    '[s2]crop=1080:520:0:0[sharp]',
    'color=c=black:s=1080x1920:r=30[base]',
    '[base][blur]overlay=0:0:shortest=1[b1]',
    '[b1][sharp]overlay=0:290[b2]',
    '[b2][0:v]overlay=0:0:format=auto,format=yuv420p[v]',
  ].join(';');
  const ff = spawn('ffmpeg', ['-y', '-loglevel', 'error',
    '-f', 'image2pipe', '-framerate', String(fps), '-c:v', 'png', '-i', '-',
    '-i', bg, '-i', voice,
    '-filter_complex', fc, '-map', '[v]', '-map', '2:a', '-t', total.toFixed(3),
    '-af', 'apad,loudnorm=I=-14:TP=-1.5:LRA=11,aresample=48000', '-ac', '2', '-c:a', 'aac', '-b:a', '192k',
    '-c:v', 'libx264', '-preset', 'medium', '-crf', '18', '-movflags', '+faststart', out], { stdio: ['pipe', 'inherit', 'inherit'] });
  for (let i = 0; i < n; i++) {
    await p.evaluate(t => seek(t), i / fps);
    const buf = await p.screenshot({ type: 'png', omitBackground: true });
    if (!ff.stdin.write(buf)) await new Promise(r => ff.stdin.once('drain', r));
    if (i % 600 === 0) console.log(`frame ${i}/${n}`);
  }
  ff.stdin.end();
  await new Promise(r => ff.on('close', r));
  await b.close();
  console.log('wrote', out, total.toFixed(1) + 's');
})();
