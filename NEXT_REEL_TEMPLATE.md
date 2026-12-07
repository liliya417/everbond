# Reel brief template

Copy this, fill in the blanks, and paste it into a new Claude session with this repository selected.

---

## 1. The video
- **Topic:** ____
- **Language(s):** Russian / English / both
- **Audience:** people who live in the US. Russian version: show the badge «Для тех, кто живёт в США». English version: no badge.
- **Length:** 45–60 s

## 2. Script
Write one line per scene. On-screen text goes in quotes.

**Hook (first 3 s).** Open with a direct question to the viewer, e.g. «Что будет со страховкой мужа, если завтра его сократят?»
- Voiceover: ____
- On-screen: «____»

**Scene 2**
- Voiceover: ____
- Animation: ____
- On-screen: «____»

*(add scenes as needed)*

**Ending (call to action)**
- Voiceover: ____ «И отправь это видео подруге.»
- On-screen: «Отправь подруге 💌»

## 3. Voice
- I have my own audio file: ____ (upload it). Claude will transcribe it and check that it matches the script before building anything.
- **Or** generate it with ElevenLabs:
  - Russian: "Kate's Russian Female Voice" (`7G0NvIkWRnU0Dqjgz13p`)
  - English: "Katie – E-Learning & Podcast Host" (`YyRJWuwyhKdMZRRnm464`)
  - Model `eleven_v4`, **1 take only**, sped up 1.15× to fit 60 s.

> **Rule: before ANY ElevenLabs generation, run a cost estimate, tell me the price, and wait for my OK.**

## 4. Look (same as the last Reel)
- **Style:** flat 2D cartoon with thick rounded outlines. Characters bounce, blink and lip-sync.
- **Navy palette only:** `#0B1F3A` `#1E3A5F` `#A8C5E2` `#FFFFFF` gold `#F2C14E` (key words, ✅), coral `#E85D5D` (❌ and warnings only)
- **Characters:** the wife (gold hair, light-blue cardigan) and the husband (white shirt, friendly, never a villain). Add the kids or the friend if needed.
- **Font:** Montserrat ExtraBold. Icons are drawn in palette colours, not emoji.
- **Instagram safe zones:** no text or faces in the top 250 px or the bottom 380 px.
- **Reuse:** start from `reel/source/reel.html` (Russian) or `reel_en/source/reel.html` (English).

## 5. Deliverables
- `____.mp4`: 1080×1920, 30 fps, H.264 CRF 20, AAC
- `____cover.png`: the hook scene with a big gold title
- One check frame from the middle of each scene, plus the first frame
- A post caption with hashtags: US hashtags for the Russian version (#русскиевсша …), English hashtags for the English one
- Commit and push to the repo in a new folder

## 6. Checks before "done"
1. No text is cut off, Cyrillic renders correctly, nothing sits in the safe zones, only palette colours are used.
2. Each on-screen line appears within 0.3 s of its spoken word.
3. Video and audio are the same length, and the voice isn't cut at the end.
4. The first frame looks good as a thumbnail: text already visible, no one blinking.
