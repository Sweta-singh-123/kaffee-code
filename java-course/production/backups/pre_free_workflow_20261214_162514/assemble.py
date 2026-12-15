"""Assemble finished AI clips into final Reels (1080x1920) with captions, code cards and soft music.

Folder layout:   clips/ep01/s1.mp4 ... s5.mp4     (the 5 clips you make per episode)
Run:             ../../demo/.venv/bin/python assemble.py ep01        (or: all)
Prompts file:    ../../demo/.venv/bin/python assemble.py --prompts
Output:          out/ep01.mp4
"""
import os, sys, subprocess, json, textwrap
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

def build(ep):
    cdir = os.path.join(os.environ.get('CLIPS_DIR') or os.path.join(HERE, 'clips'), ep['id']); odir = os.path.join(HERE, 'out'); tmp = os.path.join(odir, '_tmp_' + ep['id'])
    os.makedirs(tmp, exist_ok=True)
    segs = []
    for i, sh in enumerate(ep['shots'], 1):
        src = os.path.join(cdir, f's{i}.mp4')
        if not os.path.exists(src): print(f'  ! missing {src}  (skipped)'); continue
        png = os.path.join(tmp, f'o{i}.png'); overlay_png(png, sh['caption'], sh.get('code'), tag=ep['title'].split(' - ')[0] if i == 1 else None)
        seg = os.path.join(tmp, f'seg{i}.mp4'); d = duration(src)
        ain = ['-i', src] if has_audio(src) else ['-i', src, '-f', 'lavfi', '-t', str(d), '-i', 'anullsrc=r=44100:cl=stereo']
        amap = '0:a' if has_audio(src) else '2:a'
        ff('-i', src, *(['-f', 'lavfi', '-t', str(d), '-i', 'anullsrc=r=44100:cl=stereo'] if not has_audio(src) else []), '-i', png,
           '-filter_complex', f"[0:v]scale={W}:{H}:force_original_aspect_ratio=increase,crop={W}:{H},fps={FPS},setsar=1[v];[v][{2 if not has_audio(src) else 1}:v]overlay=0:0:format=auto[o]",
           '-map', '[o]', '-map', '1:a' if not has_audio(src) else '0:a', '-af', 'aresample=44100,aformat=channel_layouts=stereo' if has_audio(src) else 'anull',
           '-c:v', 'libx264', '-crf', '18', '-pix_fmt', 'yuv420p', '-c:a', 'aac', '-ar', '44100', '-ac', '2', '-shortest', seg)
        segs.append(seg)
    if not segs: print(f'  no clips for {ep["id"]}'); return
    lst = os.path.join(tmp, 'list.txt'); open(lst, 'w').write(''.join(f"file '{s}'\n" for s in segs))
    joined = os.path.join(tmp, 'joined.mp4'); ff('-f', 'concat', '-safe', '0', '-i', lst, '-c', 'copy', joined)
    total = duration(joined); mus = os.path.join(tmp, 'music.wav'); music(mus, total)
    out = os.path.join(odir, ep['id'] + '.mp4')
    ff('-i', joined, '-i', mus, '-filter_complex', '[0:a]volume=1.0[a0];[a0][1:a]amix=inputs=2:normalize=0:duration=first,loudnorm=I=-15:TP=-1.5:LRA=9,afade=t=out:st=%.2f:d=0.5[a]' % (total - 0.5),
       '-map', '0:v', '-map', '[a]', '-c:v', 'copy', '-c:a', 'aac', '-b:a', '192k', '-movflags', '+faststart', out)
    print(f'  done: {out}  ({total:.1f}s)')

def write_prompts():
    p = os.path.join(HERE, 'PROMPTS_ep00-04.md'); L = ['# Higgsfield / Seedance prompts - Intro + Ep 1-4\n',
        'How to use: for EVERY clip paste that episode\'s PREFIX (shown under its heading) first, then the shot prompt. Add the same two character reference images each time. Each episode has a different outfit; faces and hair stay the same.',
        'Save the clips as clips/<ep>/s1.mp4 ... s5.mp4 (e.g. clips/ep01/s3.mp4). Then run assemble.py.\n', '']
    for ep in EPISODES:
        L.append(f'## {ep["title"]}   (folder: clips/{ep["id"]}/)\n\n**PREFIX for this episode (paste before every clip):**\n\n> {prefix_for(ep["id"])}\n')
        for i, sh in enumerate(ep['shots'], 1):
            L.append(f'**Clip {i}  ->  s{i}.mp4**\n\n> {sh["prompt"]}\n\nCaption added later by the tool: "{sh["caption"]}"' + ('  + code card' if sh.get('code') else '') + '\n')
    open(p, 'w').write('\n'.join(L)); print('wrote', p)

if __name__ == '__main__':
    os.makedirs(os.path.join(HERE, 'out'), exist_ok=True)
    a = sys.argv[1:] or ['all']
    if a[0] == '--prompts': write_prompts(); sys.exit()
    for ep in EPISODES:
        if a[0] == 'all' or ep['id'] in a: print(ep['title']); build(ep)
