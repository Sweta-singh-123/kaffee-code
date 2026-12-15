import json, sys, soundfile as sf
from kokoro_onnx import Kokoro
from dialogues import D
ep = sys.argv[1]; k = Kokoro('kokoro-v1.0.onnx', 'voices-v1.0.bin')
V = {'A': ('am_adam', 1.02), 'M': ('af_heart', 1.05)}; FPS = 24; t0 = 0.0; out = []
for si, lines in enumerate(D[ep], 1):
    cur = 0.35; items = []
    for li, (sp, text) in enumerate(lines):
        v, spd = V[sp]; s, sr = k.create(text, voice=v, speed=spd, lang='en-us')
        fn = f'audio_{ep}_{si}_{li}.wav'; sf.write(fn, s, sr); d = len(s) / sr
        items.append({'who': sp, 'file': fn, 'start': round(cur, 3), 'dur': round(d, 3)}); cur += d + 0.28
    length = round(cur + 0.5, 3)
    out.append({'shot': si, 'start': round(t0, 3), 'len': length, 'lines': items, 'f0': int(round(t0 * FPS)) + 1, 'f1': int(round((t0 + length) * FPS))}); t0 += length
json.dump(out, open(f'timings_{ep}.json', 'w'), indent=1); print(ep, 'total', round(t0, 1), 's', [round(o['len'], 1) for o in out])
