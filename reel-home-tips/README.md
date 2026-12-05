# Reel: 3 вещи после покупки дома

- `out/reel_3_veshchi_posle_pokupki_doma.mp4`: final 1080×1920 vertical reel, 55.6 s, 30 fps
- `audio/yana_take1.mp3` (used), `audio/yana_take2.mp3` (alternate): ElevenLabs voice "Yana – Warm Storyteller", model eleven_v4
- `reel.html` + `words.js`: animated B-roll and word-synced captions (`render(t)` draws the frame at time t)
- `reel_soviet.html` → `out/reel_3_veshchi_FUNNY_soviet.mp4`: funny version with Soviet household gags (same voiceover; render with `render.js` after changing the page name)

Re-render:
```
node render.js   # writes frames/ (ignored by git)
ffmpeg -framerate 30 -i frames/f%05d.jpg -i audio/yana_take1.mp3 \
  -af loudnorm=I=-14:TP=-1.5 -c:v libx264 -crf 18 -pix_fmt yuv420p -c:a aac -shortest out/reel.mp4
```
If you switch to take 2, update the timings in `words.js` and the cue times in `reel.html`.
