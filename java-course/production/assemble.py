"""Assemble clips made with FREE AI video tools into final Reels (1080x1920): captions, code cards, music.

Folders (all under /Users/enfecsweta/Desktop/animation/java-course/production):
  inbox/<ep>/          drop the clips you download here (any file names)
  clips/<ep>/          s1.mp4, s2.mp4 ... (made from the inbox by ingest.py)
  out/<ep>.mp4         the final Reel, 1080x1920

Commands (run inside the production folder):
  ../../demo/.venv/bin/python ingest.py ep00            copy inbox clips into clips/ep00 as s1.mp4, s2.mp4 ...
  ../../demo/.venv/bin/python assemble.py --check ep00  check the clips (length, shape, audio)
  ../../demo/.venv/bin/python assemble.py ep00          build out/ep00.mp4   (add --keep-length to stop trimming/holding)
  ../../demo/.venv/bin/python assemble.py --free-prompts  write PROMPTS_free_ep00-04.md
No paid API is used anywhere in this folder.
"""
import os, sys, re, subprocess, json, textwrap
from PIL import Image, ImageDraw, ImageFont
from episodes import EPISODES, PREFIX, prefix_for

HERE = os.path.dirname(os.path.abspath(__file__))
W, H, FPS = 1080, 1920, 30
HELV, MENLO = '/System/Library/Fonts/HelveticaNeue.ttc', '/System/Library/Fonts/Menlo.ttc'

def font(path, size, idx=0):
    try: return ImageFont.truetype(path, size, index=idx)
    except Exception: return ImageFont.load_default()

def ff(*a):
    subprocess.check_call(['ffmpeg', '-v', 'error', '-y', *a])

def has_audio(p):
    r = subprocess.run(['ffprobe', '-v', 'error', '-select_streams', 'a', '-show_entries', 'stream=codec_type', '-of', 'csv=p=0', p], capture_output=True, text=True)
    return 'audio' in r.stdout

def duration(p):
    return float(subprocess.check_output(['ffprobe', '-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0', p]).decode())

def overlay_png(path, caption, code=None, tag=None):
    im = Image.new('RGBA', (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    if tag:  # small series tag at the top
        f = font(HELV, 40, 1); tw = d.textlength(tag, font=f)
        d.rounded_rectangle((60, 90, 60 + tw + 50, 90 + 70), 35, fill=(20, 12, 40, 190)); d.text((85, 103), tag, font=f, fill=(255, 211, 110, 255))
    if code:  # code card
        lines = code.split('\n'); size = 38
        while size > 20 and max(d.textlength(l, font=font(MENLO, size)) for l in lines) > W - 180: size -= 1
        f = font(MENLO, size); lh = int(size * 1.4); ch = lh * len(lines) + 90; top = 330
        d.rounded_rectangle((50, top, W - 50, top + ch), 36, fill=(18, 14, 32, 235))
        for i, c in enumerate(['#ff5f57', '#febc2e', '#28c840']): d.ellipse((90 + i * 44, top + 28, 112 + i * 44, top + 50), fill=c)
        for i, ln in enumerate(lines):
            x = 90; y = top + 75 + i * lh
            comment = ln.find('//')
            main, cm = (ln, '') if comment < 0 else (ln[:comment], ln[comment:])
            d.text((x, y), main, font=f, fill=(235, 235, 245, 255)); d.text((x + d.textlength(main, font=f), y), cm, font=f, fill=(120, 200, 140, 255))
    f = font(HELV, 62, 1); wrapped = textwrap.wrap(caption, 24)
    lh = 84; bh = lh * len(wrapped) + 50; top = 1380
    d.rounded_rectangle((60, top, W - 60, top + bh), 40, fill=(20, 12, 40, 215))
    for i, ln in enumerate(wrapped):
        tw = d.textlength(ln, font=f); d.text(((W - tw) / 2, top + 26 + i * lh), ln, font=f, fill=(255, 255, 255, 255))
    im.save(path)

def music(path, secs):
    """Soft chord pad + gentle plucks, looped."""
    base = os.path.join(HERE, 'out', '_music10.wav')
    if not os.path.exists(base):
        t = "mod(t,10)"
        pad = ("(0.5*sin(2*PI*110*t)+0.3*sin(2*PI*164.8*t)+0.25*sin(2*PI*220*t))*pow(sin(PI*clip(T/2.8,0,1)),2)*lt(T,2.8)"
               "+(0.5*sin(2*PI*87.3*t)+0.3*sin(2*PI*130.8*t)+0.25*sin(2*PI*174.6*t))*pow(sin(PI*clip((T-2.5)/2.8,0,1)),2)*between(T,2.5,5.3)"
               "+(0.5*sin(2*PI*130.8*t)+0.3*sin(2*PI*196*t)+0.25*sin(2*PI*261.6*t))*pow(sin(PI*clip((T-5)/2.8,0,1)),2)*between(T,5,7.8)"
               "+(0.5*sin(2*PI*98*t)+0.3*sin(2*PI*147*t)+0.25*sin(2*PI*196*t))*pow(sin(PI*clip((T-7.5)/2.5,0,1)),2)*gt(T,7.5)").replace('T', t)
        ff('-f', 'lavfi', '-t', '10', '-i', f"aevalsrc=exprs='{pad}':s=44100:c=stereo", '-af', 'lowpass=f=700,volume=0.5', base)
    ff('-stream_loop', '-1', '-i', base, '-t', str(secs), '-af', 'volume=0.25,afade=t=in:d=1', path)

def planned_seconds(sh):
    m = re.search(r'(\d+)\s*seconds?\.?\s*$', sh['prompt'].strip()); return int(m.group(1)) if m else 6

def probe(p):
    r = subprocess.run(['ffprobe', '-v', 'error', '-select_streams', 'v:0', '-show_entries', 'stream=width,height', '-of', 'csv=p=0', p], capture_output=True, text=True)
    try: w, h = [int(x) for x in r.stdout.strip().split(',')[:2]]
    except Exception: return None
    return {'w': w, 'h': h, 'dur': duration(p), 'audio': has_audio(p)}

def check_clips(ep, quiet=False):
    """Print a report for each expected clip. Returns the list of missing clip numbers."""
    cdir = os.path.join(HERE, 'clips', ep['id']); missing = []
    print(f"Checking {ep['title']}   (folder: {cdir})")
    for i, sh in enumerate(ep['shots'], 1):
        p = os.path.join(cdir, f's{i}.mp4'); want = planned_seconds(sh)
        if not os.path.exists(p): print(f'  s{i}.mp4  MISSING  (planned {want}s)'); missing.append(i); continue
        info = probe(p)
        if not info: print(f'  s{i}.mp4  cannot be read - is it a real video?'); missing.append(i); continue
        notes = []
        ratio = info['w'] / info['h']
        if abs(ratio - 9 / 16) > 0.03: notes.append(f"shape {info['w']}x{info['h']} is not 9:16 - it will be centre-cropped (sides/top cut)")
        if info['h'] < 700: notes.append('low resolution - will look soft')
        if info['dur'] < want - 0.05: notes.append(f"shorter than planned - last frame held for up to 1.5s")
        elif info['dur'] > want + 0.05: notes.append(f"longer than planned - trimmed to {want}s (use --keep-length to keep it)")
        notes.append('has its own audio (kept)' if info['audio'] else 'no audio - local voice will be added from the dialogue')
        print(f"  s{i}.mp4  {info['w']}x{info['h']}  {info['dur']:.1f}s (planned {want}s)")
        for n in notes: print(f'      - {n}')
    print('  Reminder: open each clip and LOOK at the corners for a watermark. This tool cannot detect one.')
    return missing

_KOKORO = {}
def voice_track(ep_id, si, dur, out_wav):
    """Fallback voices (local, free) for clips that have no audio. Not lip-synced."""
    try:
        import numpy as np, soundfile as sf
        from kokoro_onnx import Kokoro
        from dialogues import D
    except Exception as e:
        print('      (voice fallback unavailable:', e, ')'); return None
    lines = D.get(ep_id, [])
    if si > len(lines): return None
    root = os.path.abspath(os.path.join(HERE, '..', '..', 'demo'))
    onnx = next((os.path.join(root, d, 'kokoro-v1.0.onnx') for d in ('ep0', 'audio') if os.path.exists(os.path.join(root, d, 'kokoro-v1.0.onnx'))), None)
    if not onnx: print('      (voice model not found)'); return None
    voices = os.path.join(os.path.dirname(onnx), 'voices-v1.0.bin')
    if 'k' not in _KOKORO: _KOKORO['k'] = Kokoro(onnx, voices)
    k = _KOKORO['k']; V = {'A': ('am_adam', 1.02), 'M': ('af_heart', 1.05)}; sr = 24000
    buf = np.zeros(int(dur * sr) + sr, dtype='float32'); cur = 0.35
    for who, text in lines[si - 1]:
        v, sp = V[who]; s, srr = k.create(text, voice=v, speed=sp, lang='en-us'); st = int(cur * srr)
        if st + len(s) > len(buf): break
        buf[st:st + len(s)] += s.astype('float32'); cur += len(s) / srr + 0.28
    sf.write(out_wav, buf, sr); return out_wav

def make_segment(ep_id, si, src, png, seg, planned, keep_length):
    d = duration(src); pad = 0.0; target = d
    if not keep_length:
        if d < planned - 0.05: pad = min(1.5, planned - d); target = d + pad
        elif d > planned + 0.05: target = float(planned)
    inputs = ['-i', src]
    if has_audio(src): a_src = '[0:a]'
    else:
        wav = voice_track(ep_id, si, target, seg + '.voice.wav')
        if wav: inputs += ['-i', wav]
        else: inputs += ['-f', 'lavfi', '-t', f'{target:.3f}', '-i', 'anullsrc=r=44100:cl=stereo']
        a_src = '[1:a]'
    inputs += ['-i', png]; pi = 1 if a_src == '[0:a]' else 2
    tp = f',tpad=stop_mode=clone:stop_duration={pad:.3f}' if pad else ''
    vf = f"[0:v]scale={W}:{H}:force_original_aspect_ratio=increase,crop={W}:{H},fps={FPS},setsar=1{tp}[v];[v][{pi}:v]overlay=0:0:format=auto[o]"
    af = f"{a_src}aresample=44100,aformat=channel_layouts=stereo,apad,atrim=0:{target:.3f}[a]"
    ff(*inputs, '-filter_complex', vf + ';' + af, '-map', '[o]', '-map', '[a]', '-t', f'{target:.3f}',
       '-c:v', 'libx264', '-crf', '18', '-pix_fmt', 'yuv420p', '-c:a', 'aac', '-ar', '44100', '-ac', '2', seg)

def build(ep, keep_length=False):
    odir = os.path.join(HERE, 'out'); tmp = os.path.join(odir, '_tmp_' + ep['id']); os.makedirs(tmp, exist_ok=True)
    missing = check_clips(ep)
    if len(missing) == len(ep['shots']): print('  No clips found. Put them in inbox/%s/ and run ingest.py %s first.' % (ep['id'], ep['id'])); return
    if missing: print(f'  ! missing clips {missing}: the Reel will be built without them.')
    cdir = os.path.join(HERE, 'clips', ep['id']); segs = []
    for i, sh in enumerate(ep['shots'], 1):
        if i in missing: continue
        src = os.path.join(cdir, f's{i}.mp4')
        png = os.path.join(tmp, f'o{i}.png'); overlay_png(png, sh['caption'], sh.get('code'), tag=ep['title'].split(' - ')[0] if i == 1 else None)
        seg = os.path.join(tmp, f'seg{i}.mp4'); make_segment(ep['id'], i, src, png, seg, planned_seconds(sh), keep_length); segs.append(seg)
    lst = os.path.join(tmp, 'list.txt'); open(lst, 'w').write(''.join(f"file '{s}'\n" for s in segs))
    joined = os.path.join(tmp, 'joined.mp4'); ff('-f', 'concat', '-safe', '0', '-i', lst, '-c', 'copy', joined)
    total = duration(joined); mus = os.path.join(tmp, 'music.wav'); music(mus, total)
    out = os.path.join(odir, ep['id'] + '.mp4')
    if os.path.exists(out):   # never overwrite a previous export silently
        bak = os.path.join(odir, '_previous'); os.makedirs(bak, exist_ok=True)
        os.replace(out, os.path.join(bak, ep['id'] + '_' + str(int(os.path.getmtime(out))) + '.mp4'))
    ff('-i', joined, '-i', mus, '-filter_complex', '[0:a]volume=1.0[a0];[a0][1:a]amix=inputs=2:normalize=0:duration=first,loudnorm=I=-15:TP=-1.5:LRA=9,afade=t=out:st=%.2f:d=0.5[a]' % (total - 0.5),
       '-map', '0:v', '-map', '[a]', '-c:v', 'copy', '-c:a', 'aac', '-ar', '48000', '-ac', '2', '-b:a', '192k', '-movflags', '+faststart', out)
    print(f'  done: {out}  ({total:.1f}s, {W}x{H})')

def write_prompts():
    p = os.path.join(HERE, 'PROMPTS_ep00-04.md'); L = ['# Higgsfield / Seedance prompts - Intro + Ep 1-4\n',
        'How to use: for EVERY clip paste that episode\'s PREFIX (shown under its heading) first, then the shot prompt. Add the same two character reference images each time. Each episode has a different outfit; faces and hair stay the same.',
        'Save the clips as clips/<ep>/s1.mp4 ... s5.mp4 (e.g. clips/ep01/s3.mp4). Then run assemble.py.\n', '']
    for ep in EPISODES:
        L.append(f'## {ep["title"]}   (folder: clips/{ep["id"]}/)\n\n**PREFIX for this episode (paste before every clip):**\n\n> {prefix_for(ep["id"])}\n')
        for i, sh in enumerate(ep['shots'], 1):
            L.append(f'**Clip {i}  ->  s{i}.mp4**\n\n> {sh["prompt"]}\n\nCaption added later by the tool: "{sh["caption"]}"' + ('  + code card' if sh.get('code') else '') + '\n')
    open(p, 'w').write('\n'.join(L)); print('wrote', p)

def write_free_prompts():
    from episodes import OUTFITS
    p = os.path.join(HERE, 'PROMPTS_free_ep00-04.md'); n = int(len(EPISODES))
    L = ['# Prompts for FREE AI video tools (Intro + Ep 1-4)\n',
         'Settings in the tool: aspect ratio 9:16 (vertical), the longest duration allowed, highest resolution allowed, audio ON if offered.',
         'Paste ONE prompt per generation. Upload the Adam and Mia reference pictures each time if the tool allows it.',
         'After downloading, save the file in inbox/<ep>/ (see README_FREE_WORKFLOW.md).\n']
    for ep in EPISODES:
        e = int(ep['id'].replace('ep', '')); a, m = OUTFITS[e % len(OUTFITS)]
        short_chars = (f'Pixar-style 3D animation, golden-hour window light, warm pendant lamps, modern living room with city view, cinematic shallow depth of field, vertical 9:16. Adam: very handsome 28-year-old man, short dark wavy hair, light stubble, warm brown eyes, wearing {a}. '
                       f'Mia: strikingly beautiful 26-year-old woman, long glossy dark curly hair, hazel eyes, small gold hoop earrings, wearing {m}. ')
        L.append(f'## {ep["title"]}   (save clips in inbox/{ep["id"]}/)\n')
        for i, sh in enumerate(ep['shots'], 1):
            body = re.sub(r'^Scene \d+, [^.]*\.\s*', '', sh['prompt'])
            L.append(f'**Clip {i} - short version (use this first):**\n\n```\n{short_chars}{body} Natural voices, soft room sound, no text on screen.\n```\n')
            L.append(f'**Clip {i} - full version (if the tool allows long prompts):**\n\n```\n{prefix_for(ep["id"])}{sh["prompt"]}\n```\n')
    open(p, 'w').write('\n'.join(L)); print('wrote', p)

if __name__ == '__main__':
    os.makedirs(os.path.join(HERE, 'out'), exist_ok=True)
    a = [x for x in sys.argv[1:] if not x.startswith('--') or x in ('--prompts', '--free-prompts', '--check')]
    keep = '--keep-length' in sys.argv
    if a and a[0] == '--prompts': write_prompts(); sys.exit()
    if a and a[0] == '--free-prompts': write_free_prompts(); sys.exit()
    check_only = bool(a and a[0] == '--check'); ids = a[1:] if check_only else a
    ids = ids or ['all']
    for ep in EPISODES:
        if 'all' in ids or ep['id'] in ids:
            if check_only: check_clips(ep)
            else: print(ep['title']); build(ep, keep)
