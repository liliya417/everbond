# Reel: «3 вещи, которые должна сделать женщина»

- `reel_with_voice.mp4` — finished vertical video (1080×1920, 30 fps, 96 s) with the Yana voiceover (`voice.mp3`, stereo, loudness -14 LUFS).
- `reel.html` — the animation source. Open it in a browser to preview (play / pause / scrub).
  Text, timing and art for every scene live in the `SCENES` array.
- `render.cjs` — re-render to MP4: `node render.cjs reel_with_voice.mp4 30` (needs Playwright + ffmpeg).
- `snap.cjs` — one still per scene for quick review: `node snap.cjs <outDir>`.

Caption pacing is set by `CPS` (characters per second) in `reel.html`. If you add a voiceover,
set each cue's timing to match the audio.
