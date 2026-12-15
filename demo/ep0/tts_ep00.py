import json, soundfile as sf
from kokoro_onnx import Kokoro
k = Kokoro('kokoro-v1.0.onnx', 'voices-v1.0.bin')
V = {'A': ('am_adam', 1.02), 'M': ('af_heart', 1.05)}
SHOTS = [
 [('M', 'Babe, AI can write all the code. Why are you still learning Java?')],
 [('A', 'Because if AI writes it wrong, who finds the bug?'), ('M', 'AI?'), ('A', 'AI wrote the bug.')],
 [('M', 'Like using a calculator, but still learning maths?'), ('A', 'Exactly. You must know if the answer is right.')],
 [('A', 'We start from zero. Slowly. One small idea a day.'), ('M', 'And I will ask the silly questions.')],
 [('M', 'Follow, so you do not miss Day one!')],
]
FPS = 24; t0 = 0.0; out = []
for si, lines in enumerate(SHOTS, 1):
    cur = 0.35; items = []
    for li, (sp, text) in enumerate(lines):
        v, sp_ = V[sp]; s, sr = k.create(text, voice=v, speed=sp_, lang='en-us')
        fn = f'line_{si}_{li}.wav'; sf.write(fn, s, sr); d = len(s) / sr
        items.append({'who': sp, 'file': fn, 'start': round(cur, 3), 'dur': round(d, 3)}); cur += d + 0.28
    length = round(cur + 0.5, 3)
    out.append({'shot': si, 'start': round(t0, 3), 'len': length, 'lines': items, 'f0': int(round(t0 * FPS)) + 1, 'f1': int(round((t0 + length) * FPS))})
    t0 += length
json.dump(out, open('timings.json', 'w'), indent=1); print('total', round(t0, 2), 's', [round(o['len'], 1) for o in out])
