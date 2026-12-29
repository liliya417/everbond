# Usage: python3 align.py page.html words.json out.js
# Maps a transcript's word timings onto the page's caption words (in order) and writes window.VOICE.
import sys, re, json, difflib, ast
page, wj, out = sys.argv[1:4]
s = open(page, encoding='utf-8').read()
cap = [w for block in re.findall(r"cues:(\[[^\]]*\])", s) for c in ast.literal_eval(block) for w in c.split()]
d = json.load(open(wj)); d = d['words'] if isinstance(d, dict) else d
tw = [w for w in d if w.get('type', 'word') == 'word']
norm = lambda w: re.sub(r"[^\w']", '', w.lower().replace('’', "'"))
sm = difflib.SequenceMatcher(None, [norm(w) for w in cap], [norm(w['text']) for w in tw], autojunk=False)
t = [None] * len(cap)
for a, b, n in sm.get_matching_blocks():
    for k in range(n): t[a + k] = tw[b + k]['start']
# fill gaps by interpolating between known neighbours
known = [i for i, v in enumerate(t) if v is not None]
for i in range(len(t)):
    if t[i] is None:
        lo = max([k for k in known if k < i], default=None); hi = min([k for k in known if k > i], default=None)
        if lo is None: t[i] = t[hi]
        elif hi is None: t[i] = t[lo] + 0.3 * (i - lo)
        else: t[i] = t[lo] + (t[hi] - t[lo]) * (i - lo) / (hi - lo)
print(f'caption words {len(cap)}, transcript words {len(tw)}, matched {len(known)}')
end = tw[-1]['end'] + 0.5
open(out, 'w').write(f"// Word start times (s) aligned from the voiceover transcript.\nwindow.VOICE={{end:{end:.2f},words:{json.dumps([round(x,3) for x in t])}}};\n")
