"""Copy the clips you downloaded (inbox/<ep>/) into clips/<ep>/ as s1.mp4, s2.mp4 ... in download order.

  ../../demo/.venv/bin/python ingest.py ep00                 (order = the time each file was saved)
  ../../demo/.venv/bin/python ingest.py ep00 --order a.mp4,b.mp4,c.mp4     (exact order, file names)
  ../../demo/.venv/bin/python ingest.py ep00 --dry-run       (only show what would happen)
Your original files stay in inbox/. Existing clips are backed up first, never overwritten.
"""
import os, sys, shutil, time
from episodes import EPISODES
HERE = os.path.dirname(os.path.abspath(__file__)); EXT = ('.mp4', '.mov', '.m4v', '.webm')
a = sys.argv[1:]
if not a: sys.exit(__doc__)
ep = next((e for e in EPISODES if e['id'] == a[0]), None) or sys.exit('unknown episode: ' + a[0])
inbox = os.path.join(HERE, 'inbox', ep['id']); clips = os.path.join(HERE, 'clips', ep['id'])
files = sorted([f for f in os.listdir(inbox) if f.lower().endswith(EXT) and not f.startswith('.')], key=lambda f: os.path.getmtime(os.path.join(inbox, f))) if os.path.isdir(inbox) else []
if '--order' in a: files = [x.strip() for x in a[a.index('--order') + 1].split(',')]
if not files: sys.exit(f'No video files found in {inbox}\nSave your downloaded clips there first.')
need = len(ep['shots'])
if len(files) != need: print(f'NOTE: {ep["title"]} needs {need} clips, found {len(files)}. Mapping the first {min(len(files), need)}.')
plan = [(f, f's{i}.mp4') for i, f in enumerate(files[:need], 1)]
print(f'{ep["title"]}\n  from: {inbox}\n  to:   {clips}')
for f, dst in plan: print(f'   {f}  ->  {dst}   ({time.strftime("%H:%M:%S", time.localtime(os.path.getmtime(os.path.join(inbox, f))))})')
if '--dry-run' in a: sys.exit('dry run: nothing copied')
os.makedirs(clips, exist_ok=True); bak = os.path.join(clips, '_backup_' + time.strftime('%Y%m%d_%H%M%S'))
for f, dst in plan:
    d = os.path.join(clips, dst)
    if os.path.exists(d): os.makedirs(bak, exist_ok=True); shutil.move(d, os.path.join(bak, dst))
    shutil.copy2(os.path.join(inbox, f), d)
print('Done. Next:  ../../demo/.venv/bin/python assemble.py --check', ep['id'])
