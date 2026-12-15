import json, os, subprocess, sys
EP = sys.argv[1]
T = json.load(open(f'timings_{EP}.json')); OUT = os.path.expanduser(f'~/Desktop/animation/java-course/production/clips/{EP}'); os.makedirs(OUT, exist_ok=True)
for t in T:
    n = t['shot']; ins = []; fl = []; labs = ''
    for i, l in enumerate(t['lines']):
        ins += ['-i', l['file']]; ms = int(l['start'] * 1000)
        fl.append(f"[{i+1}:a]aresample=44100,aformat=channel_layouts=stereo,highpass=f=80,acompressor=threshold=0.1:ratio=3,volume=1.6,adelay={ms}|{ms}[a{i}]"); labs += f'[a{i}]'
    fl.append(f"{labs}amix=inputs={len(t['lines'])}:normalize=0:duration=longest,apad,atrim=0:{t['len']}[a]")
    subprocess.check_call(['ffmpeg', '-v', 'error', '-y', '-framerate', '24', '-start_number', str(t['f0']), '-i', f'frames_{EP}/s{n}/f_%04d.png', *ins, '-filter_complex', ';'.join(fl),
        '-map', '0:v', '-map', '[a]', '-c:v', 'libx264', '-crf', '16', '-pix_fmt', 'yuv420p', '-c:a', 'aac', '-t', str(t['len']), f'{OUT}/s{n}.mp4'])
    print('shot', n, 'ok')
