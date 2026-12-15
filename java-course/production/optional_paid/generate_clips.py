"""Generate all clips of an episode with the Higgsfield API (Seedance 2.5), then assemble the Reel.

One-time setup (do NOT paste your key in any chat):
  1. console.higgsfield.ai -> create an API key, top up the balance (minimum $5).
  2. In Terminal:   nano ~/.higgsfield_key     and type ONE line:   KEY_ID:KEY_SECRET     then save.
                    chmod 600 ~/.higgsfield_key
Usage (from this folder, with the project python):
  ../../demo/.venv/bin/python generate_clips.py refs               # make Adam + Mia reference pictures (once)
  ../../demo/.venv/bin/python generate_clips.py ep00 --dry-run     # show the plan and the seconds to be generated
  ../../demo/.venv/bin/python generate_clips.py ep00               # generate the 5 clips, then assemble out/ep00.mp4
  ../../demo/.venv/bin/python generate_clips.py ep01 --shots 1,3   # redo only some shots
Docs: https://docs.higgsfield.ai  (endpoints: bytedance/seedance-2.5/reference-to-video, higgsfield-ai/soul/v2/standard)
"""
import os, sys, re, json, time, uuid, subprocess
from episodes import EPISODES, prefix_for

HERE = os.path.dirname(os.path.abspath(__file__))
API = 'https://api.higgsfield.ai'
REFS = os.path.join(HERE, 'refs'); CLIPS = os.path.join(HERE, 'clips')

def creds():
    kid, sec = os.environ.get('HF_API_KEY_ID'), os.environ.get('HF_API_KEY_SECRET')
    if not (kid and sec):
        p = os.path.expanduser('~/.higgsfield_key')
        if os.path.exists(p):
            kid, _, sec = open(p).read().strip().partition(':')
    if not (kid and sec): sys.exit('No API key found. See the setup steps at the top of this file (~/.higgsfield_key).')
    return f'{kid}:{sec}'

def call(method, url, body=None, extra=()):
    """curl is used on purpose (works with the Mac's certificates)."""
    cmd = ['curl', '-sS', '-m', '120', '-X', method, url, '-H', f'Authorization: Key {creds()}', '-H', 'Content-Type: application/json', *extra]
    if body is not None: cmd += ['--data', json.dumps(body)]
    out = subprocess.run(cmd, capture_output=True, text=True)
    if out.returncode: sys.exit('network error: ' + out.stderr.strip())
    try: return json.loads(out.stdout)
    except Exception: sys.exit('unexpected response: ' + out.stdout[:300])

def wait(handle, every=8, timeout=1200):
    t0 = time.time()
    while time.time() - t0 < timeout:
        r = subprocess.run(['curl', '-sS', '-m', '60', handle['status_url'], '-H', f'Authorization: Key {creds()}'], capture_output=True, text=True)
        s = json.loads(r.stdout)
        st = s.get('status')
        if st == 'completed': return s
        if st in ('failed', 'nsfw', 'canceled', 'cancelled', 'error'): sys.exit(f'generation {st}: {json.dumps(s)[:300]}')
        time.sleep(every)
    sys.exit('timed out waiting for the video')

def urls_in(obj):
    if isinstance(obj, dict):
        for k, v in obj.items():
            if k == 'url' and isinstance(v, str): yield v
            else: yield from urls_in(v)
    elif isinstance(obj, list):
        for v in obj: yield from urls_in(v)

def download(url, path):
    os.makedirs(os.path.dirname(path), exist_ok=True)
    subprocess.check_call(['curl', '-sSL', '-m', '300', '-o', path, url])

def upload(path):
    ct = 'image/png' if path.endswith('.png') else 'image/jpeg'
    up = call('POST', f'{API}/files/generate-upload-url', {'content_type': ct})
    hdr = [x for k, v in up.get('upload_headers', {}).items() for x in ('-H', f'{k}: {v}')]
    subprocess.check_call(['curl', '-sS', '-m', '120', '-X', 'PUT', up['upload_url'], *hdr, '--upload-file', path])  # no API key sent here
    return up['public_url']

PORTRAITS = {
 'adam': "Pixar-style 3D animated character, very handsome 28-year-old man, tall, neatly styled short dark wavy hair, light stubble, warm brown eyes, charming smile, simple plain white T-shirt, soft cinematic lighting, detailed skin and hair, shoulders-up portrait, neutral blurred cosy apartment background, vertical 9:16.",
 'mia': "Pixar-style 3D animated character, strikingly beautiful 26-year-old woman, long glossy dark curly hair, hazel eyes, soft natural makeup, small gold hoop earrings, delicate necklace, playful smile, simple plain white top, soft cinematic lighting, detailed skin and hair, shoulders-up portrait, neutral blurred cosy apartment background, vertical 9:16.",
}

def make_refs():
    os.makedirs(REFS, exist_ok=True)
    for name, prompt in PORTRAITS.items():
        dest = os.path.join(REFS, name + '.png')
        if os.path.exists(dest): print(name, 'already exists - delete refs/%s.png to remake' % name); continue
        h = call('POST', f'{API}/higgsfield-ai/soul/v2/standard', {'prompt': prompt}, ['-H', f'Idempotency-Key: {uuid.uuid4()}'])
        if 'status_url' not in h: sys.exit('unexpected reply: ' + json.dumps(h)[:300])
        res = wait(h); u = next((x for x in urls_in(res) if re.search(r'\.(png|jpe?g|webp)', x, re.I)), None) or next(urls_in(res), None)
        if not u: sys.exit('no image url in reply: ' + json.dumps(res)[:300])
        download(u, dest); print('saved', dest)
    print('Open the refs/ folder, look at both pictures. If you do not like one, delete it and run again.')

def shot_seconds(p):
    m = re.search(r'(\d+)\s*seconds?\.?\s*$', p.strip()); return max(4, min(30, int(m.group(1)))) if m else 6

def run_episode(ep, shots, dry):
    total = sum(shot_seconds(s['prompt']) for i, s in enumerate(ep['shots'], 1) if i in shots)
    print(f"{ep['title']}: {len(shots)} clips, {total} seconds of video to generate (check the price per second in console.higgsfield.ai first)")
    if dry:
        for i, s in enumerate(ep['shots'], 1):
            if i in shots: print(f'  clip {i}: {shot_seconds(s["prompt"])}s  {s["prompt"][:90]}...')
        return
    refs = [os.path.join(REFS, n + '.png') for n in ('adam', 'mia')]
    if not all(os.path.exists(r) for r in refs): sys.exit('Reference pictures missing. Run:  generate_clips.py refs')
    ref_urls = [upload(r) for r in refs]
    for i, s in enumerate(ep['shots'], 1):
        if i not in shots: continue
        body = {'prompt': prefix_for(ep['id']) + s['prompt'], 'image_urls': ref_urls, 'duration': shot_seconds(s['prompt']),
                'aspect_ratio': '9:16', 'resolution': '720p', 'generate_audio': True}
        h = call('POST', f'{API}/bytedance/seedance-2.5/reference-to-video', body, ['-H', f'Idempotency-Key: {uuid.uuid4()}'])
        if 'status_url' not in h: sys.exit('unexpected reply: ' + json.dumps(h)[:300])
        print(f'  clip {i} submitted, waiting...'); res = wait(h)
        u = (res.get('video') or {}).get('url') or next(urls_in(res), None)
        if not u: sys.exit('no video url: ' + json.dumps(res)[:300])
        download(u, os.path.join(CLIPS, ep['id'], f's{i}.mp4')); print(f'  clip {i} saved')
    print('Assembling the Reel...'); subprocess.check_call([sys.executable, os.path.join(HERE, 'assemble.py'), ep['id']])

if __name__ == '__main__':
    a = sys.argv[1:]
    if not a: sys.exit(__doc__)
    if a[0] == 'refs': make_refs(); sys.exit()
    ep = next((e for e in EPISODES if e['id'] == a[0]), None) or sys.exit('unknown episode ' + a[0])
    shots = set(range(1, len(ep['shots']) + 1))
    if '--shots' in a: shots = {int(x) for x in a[a.index('--shots') + 1].split(',')}
    run_episode(ep, shots, '--dry-run' in a)
