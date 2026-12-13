"""Render a markdown narration script (## Part sections, one sentence group per line) with Kokoro + fixes."""
import re, sys, numpy as np, soundfile as sf
sys.path.insert(0, '/home/claude/sooloo-ai/tools/tts')
from kokoro_fix import say
from kokoro_onnx import Kokoro
src, out, order = sys.argv[1], sys.argv[2], sys.argv[3].split(',')
parts = {}
for blk in re.split(r'^## Part ', open(src).read(), flags=re.M)[1:]:
    key = blk.split(':')[0].strip()
    lines = [l.strip() for l in blk.splitlines()[1:] if l.strip() and not l.startswith('#')]
    parts[key] = lines
k = Kokoro('/home/claude/tts/kokoro.onnx', '/home/claude/tts/voices.bin')
sr = 24000; audio = [np.zeros(int(sr*1.0))]
for key in order:
    if key.endswith('-last'):
        lines = parts[key[:-5]][-2:]
    elif key.endswith('-body'):
        lines = parts[key[:-5]][:-2]
    else:
        lines = parts[key]
    for l in lines:
        a, sr = say(k, l, speed=0.88)
        audio += [a, np.zeros(int(sr*0.55))]
    audio.append(np.zeros(int(sr*1.6)))
a = np.concatenate(audio); sf.write(out, a, sr); print(round(len(a)/sr/60, 2), 'min')
