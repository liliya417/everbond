// Renders reel.html frame by frame into an MP4 (1080x1920, 30fps, H.264).
// Usage: node render.cjs [out.mp4] [fps] [page.html]   (reel_en.html uses voice_en.mp3)
const { chromium } = require('playwright');
const { spawn } = require('child_process');
const path = require('path');
(async () => {
  const out = process.argv[2] || 'reel_with_voice.mp4', fps = +(process.argv[3] || 30);
  const page = process.argv[4] || 'reel.html';
  const b = await chromium.launch();
  const p = await b.newPage({ viewport: { width: 1080, height: 1920 } });
  await p.goto('file://' + path.resolve(__dirname, page) + '?render=1');
  await p.evaluate(() => document.fonts.ready);
  const total = await p.evaluate(() => TOTAL);
  const n = Math.ceil(total * fps);
  // Soundtrack: voice.mp3 next to reel.html if present, otherwise a silent track.
  const fs = require('fs'), voice = path.resolve(__dirname, page === 'reel_en.html' ? 'voice_en.mp3' : 'voice.mp3');
  const audioIn = fs.existsSync(voice) ? ['-i', voice] : ['-f', 'lavfi', '-i', 'anullsrc=r=48000:cl=stereo'];
  console.log(fs.existsSync(voice) ? 'audio: ' + path.basename(voice) : 'audio: silent');
  const ff = spawn('ffmpeg', ['-y', '-loglevel', 'error', '-f', 'image2pipe', '-framerate', String(fps), '-c:v', 'mjpeg', '-i', '-',
    ...audioIn, '-map', '0:v', '-map', '1:a', '-shortest',
    '-c:v', 'libx264', '-preset', 'medium', '-crf', '18', '-pix_fmt', 'yuv420p', '-movflags', '+faststart',
    '-af', 'apad,loudnorm=I=-14:TP=-1.5:LRA=11,aresample=48000', '-ac', '2', '-c:a', 'aac', '-b:a', '192k', out], { stdio: ['pipe', 'inherit', 'inherit'] });
  for (let i = 0; i < n; i++) {
    await p.evaluate(t => seek(t), i / fps);
    const buf = await p.screenshot({ type: 'jpeg', quality: 92 });
    if (!ff.stdin.write(buf)) await new Promise(r => ff.stdin.once('drain', r));
    if (i % 300 === 0) console.log(`frame ${i}/${n}`);
  }
  ff.stdin.end();
  await new Promise(r => ff.on('close', r));
  await b.close();
  console.log('wrote', out, total.toFixed(1) + 's');
})();
