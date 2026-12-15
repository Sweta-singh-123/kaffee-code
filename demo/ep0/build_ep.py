"""Ep 0 stand-in: Adam & Mia on a sofa (Blender). Renders one frame folder per shot.
blender -b -P build_ep00.py -- [scale 0.667] [still <frame> <out.png>] [shot <n>]
"""
import bpy, math, json, os, sys
argv = sys.argv[sys.argv.index('--') + 1:] if '--' in sys.argv else []
HERE = os.path.dirname(os.path.abspath(__file__))
EP = os.environ['EP']; sys.path.insert(0, HERE)
from dialogues import LOOK
COL = LOOK[EP]
T = json.load(open(os.path.join(HERE, f'timings_{EP}.json')))
FPS = 24
END = T[-1]['f1']

def lin(h):
    h = h.lstrip('#'); return tuple((int(h[i:i+2], 16) / 255) ** 2.2 for i in (0, 2, 4)) + (1,)

bpy.ops.wm.read_factory_settings(use_empty=True)
sc = bpy.context.scene
sc.frame_start, sc.frame_end, sc.render.fps = 1, END, FPS
sc.render.engine = 'BLENDER_EEVEE'; sc.eevee.taa_render_samples = 16
sc.view_settings.view_transform = 'AgX'; sc.view_settings.look = 'AgX - Medium High Contrast'; sc.view_settings.exposure = -1.4
scale = float(argv[argv.index('scale') + 1]) if 'scale' in argv else 0.55
sc.render.resolution_x, sc.render.resolution_y = int(1080 * scale), int(1920 * scale)
w = bpy.data.worlds.new('W'); sc.world = w; w.use_nodes = True
w.node_tree.nodes['Background'].inputs['Color'].default_value = lin('#f2d9c4'); w.node_tree.nodes['Background'].inputs['Strength'].default_value = 0.6

mats = {}
def mat(name, color, rough=0.6, emit=None, strength=0.0, metallic=0.0):
    if name in mats: return mats[name]
    m = bpy.data.materials.new(name); m.use_nodes = True; b = m.node_tree.nodes['Principled BSDF']
    b.inputs['Base Color'].default_value = lin(color); b.inputs['Roughness'].default_value = rough; b.inputs['Metallic'].default_value = metallic
    if emit: b.inputs['Emission Color'].default_value = lin(emit); b.inputs['Emission Strength'].default_value = strength
    mats[name] = m; return m
def fin(o, m, bevel=0.0):
    o.data.materials.append(m)
    for p in o.data.polygons: p.use_smooth = True
    if bevel: bm = o.modifiers.new('b', 'BEVEL'); bm.width = bevel; bm.segments = 3
    return o
def cube(loc, dims, m, bevel=0.01, rot=(0, 0, 0), parent=None):
    bpy.ops.mesh.primitive_cube_add(size=1, location=loc, rotation=rot); o = bpy.context.object; o.scale = dims; fin(o, m, bevel)
    if parent: o.parent = parent
    return o
def sph(loc, dims, m, parent=None, seg=28):
    bpy.ops.mesh.primitive_uv_sphere_add(radius=1, location=loc, segments=seg, ring_count=seg // 2); o = bpy.context.object; o.scale = dims; fin(o, m)
    if parent: o.parent = parent
    return o
def cyl(loc, r, d, m, rot=(0, 0, 0), parent=None):
    bpy.ops.mesh.primitive_cylinder_add(radius=r, depth=d, location=loc, rotation=rot, vertices=24); o = bpy.context.object; fin(o, m)
    if parent: o.parent = parent
    return o
def emp(name, loc, parent=None):
    o = bpy.data.objects.new(name, None); sc.collection.objects.link(o); o.location = loc
    if parent: o.parent = parent
    return o
def drive(o, prop, idx, expr):
    fc = o.driver_add(prop, idx); fc.driver.type = 'SCRIPTED'; fc.driver.expression = expr

# ------------------------------------------------------------ room
cube((0, 0, -0.03), (8, 8, 0.06), mat('floor', '#b98a63', 0.45), 0)
cube((0, 1.15, 1.6), (8, 0.1, 3.4), mat('wall', '#efe3d6', 0.9), 0)
# window with glowing daylight
win = cube((0.1, 1.08, 1.55), (1.9, 0.03, 1.5), mat('window', '#cfe8ff', 1, '#bfe0ff', 2.0), 0)
for x in (-0.85, 0.1, 1.05): cube((x + 0.0 if x != 0.1 else 0.1, 1.05, 1.55), (0.05 if x != 0.1 else 0.04, 0.05, 1.55), mat('frame', '#f7f3ee', 0.6), 0)
cube((0.1, 1.05, 2.3), (1.95, 0.05, 0.05), mat('frame', '#f7f3ee', 0.6), 0); cube((0.1, 1.05, 0.8), (1.95, 0.05, 0.05), mat('frame', '#f7f3ee', 0.6), 0)
# curtains
for sx in (-1, 1): cube((0.1 + sx * 1.15, 1.0, 1.6), (0.35, 0.06, 2.3), mat('curtain', '#d8b6a0', 0.9), 0.02)
# rug, table, mugs, plant, frames
cyl((0, -0.9, 0.006), 1.5, 0.012, mat('rug', '#c9a58a', 0.95))
cube((0, -0.95, 0.22), (1.0, 0.5, 0.05), mat('wood', '#7a4a2e', 0.5), 0.02)
for sx in (-1, 1):
    for sy in (-1, 1): cube((sx * 0.44, -0.95 + sy * 0.2, 0.1), (0.05, 0.05, 0.2), mat('wood', '#7a4a2e', 0.5), 0.005)
cyl((-0.2, -0.95, 0.29), 0.05, 0.08, mat('mug', '#ffffff', 0.3)); cyl((0.25, -0.95, 0.29), 0.05, 0.08, mat('mug', '#ffffff', 0.3))
cyl((1.7, 0.75, 0.25), 0.16, 0.5, mat('pot', '#a1593a', 0.7))
for i, (dx, dz, r) in enumerate([(0, 0.75, 0.22), (-0.12, 0.62, 0.17), (0.12, 0.6, 0.17), (0.0, 0.95, 0.15)]):
    sph((1.7 + dx, 0.75, dz + 0.1), (r, r, r), mat('leaf', '#4f8a4a', 0.7))
cube((-1.6, 1.05, 1.8), (0.5, 0.03, 0.65), mat('art', '#e8a87c', 0.8), 0.01); cube((-1.6, 1.04, 1.8), (0.4, 0.02, 0.55), mat('art2', '#85a9c5', 0.8), 0)
# floor lamp
cyl((-1.9, 0.5, 0.7), 0.02, 1.4, mat('metal', '#444444', 0.3, metallic=0.8)); sph((-1.9, 0.5, 1.5), (0.2, 0.2, 0.17), mat('lampshade', '#fff2cc', 1, '#ffd89a', 2.5))
# sofa
SOFA = mat('sofa', '#5f7a8a', 0.9)
cube((0, 0.05, 0.22), (2.6, 1.0, 0.36), SOFA, 0.06); cube((0, 0.55, 0.62), (2.6, 0.24, 0.8), SOFA, 0.08)
for sx in (-1, 1): cube((sx * 1.3, 0.05, 0.45), (0.22, 1.0, 0.7), SOFA, 0.07)
for sx in (-1, 1): cube((sx * 0.62, 0.0, 0.43), (1.05, 0.8, 0.14), mat('cush', '#6c8999', 0.9), 0.05)
cube((-1.0, 0.1, 0.7), (0.38, 0.1, 0.38), mat('pillow', '#e9b44c', 0.9), 0.06, rot=(0, 0.1, 0.3))
cube((1.0, 0.1, 0.7), (0.38, 0.1, 0.38), mat('pillow2', '#d97b66', 0.9), 0.06, rot=(0, -0.1, -0.3))

# ------------------------------------------------------------ people
def person(tag, x, skin, hair, top, scarf=None, female=False, beard=False):
    rig = emp(tag + '_rig', (x, 0.0, 0.0)); rig.rotation_euler = (0, 0, math.pi)
    ms, mh, mt = mat(tag + 'skin', skin, 0.55), mat(tag + 'hair', hair, 0.5), mat(tag + 'top', top, 0.8)
    mp = mat(tag + 'pants', '#2f3447' if not female else '#3a3d52', 0.8)
    sph((0, -0.02, 0.88), (0.22 if not female else 0.2, 0.15, 0.3), mt, rig)
    sph((0, -0.1, 1.04), (0.19, 0.07, 0.07), mt, rig)
    for sx in (-1, 1):
        cyl((sx * 0.1, 0.13, 0.52), 0.062, 0.36, mp, (math.pi / 2, 0, 0), rig); cyl((sx * 0.1, 0.3, 0.27), 0.052, 0.5, mp, parent=rig)
        sph((sx * 0.1, 0.34, 0.04), (0.07, 0.12, 0.05), mat('shoe', '#f2efe9', 0.6), rig)
    head = emp(tag + '_head', (0, 0.02, 1.3), rig)
    def ph(o, loc): o.parent = head; o.location = loc; return o
    ph(cyl((0, 0, 0), 0.055, 0.12, ms), (0, -0.02, -0.17))
    ph(sph((0, 0, 0), (0.165, 0.17, 0.18), ms), (0, 0, 0))
    ph(sph((0, 0, 0), (0.18, 0.18, 0.15), mh), (0, -0.02, 0.07))
    if female:   # long curly hair: back mass + curls
        ph(sph((0, 0, 0), (0.2, 0.12, 0.26), mh), (0, -0.09, -0.06))
        import random; random.seed(3)
        for i in range(14):
            a = i / 14 * math.pi * 2; ph(sph((0, 0, 0), (0.05, 0.05, 0.05), mh), (0.17 * math.cos(a), -0.06 + 0.06 * math.sin(a), -0.12 - 0.08 * (i % 3)))
        for sx in (-1, 1):
            ph(sph((0, 0, 0), (0.06, 0.06, 0.12), mh), (sx * 0.18, 0.0, -0.17)); ph(sph((0, 0, 0), (0.05, 0.05, 0.05), mh), (sx * 0.17, 0.01, -0.3))
    else:
        ph(sph((0, 0, 0), (0.1, 0.06, 0.05), mh), (0.03, 0.12, 0.13)); ph(sph((0, 0, 0), (0.07, 0.05, 0.05), mh), (-0.06, 0.13, 0.115))
    if beard: ph(sph((0, 0, 0), (0.13, 0.1, 0.085), mh), (0, 0.04, -0.105))
    for sx in (-1, 1):
        ph(sph((0, 0, 0), (0.025, 0.02, 0.04), ms), (sx * 0.165, 0, -0.01))
        ew = ph(sph((0, 0, 0), (0.036, 0.02, 0.04), mat('eyew', '#f4efe6', 0.3)), (sx * 0.06, 0.15, 0.0))
        pu = ph(sph((0, 0, 0), (0.018, 0.012, 0.022), mat('pupil', '#120c0a', 0.2)), (sx * 0.06, 0.168, 0.0))
        ph(sph((0, 0, 0), (0.03, 0.012, 0.02), mat('blush', '#e08a74', 0.7)), (sx * 0.1, 0.152, -0.07))
        ph(sph((0, 0, 0), (0.006, 0.004, 0.006), mat('hl', '#ffffff', 0.1, '#ffffff', 2.0)), (sx * 0.06 + 0.008, 0.178, 0.01))
        ph(cube((0, 0, 0), (0.046, 0.01, 0.008), mat('lid', '#2a1b14', 0.6), 0.002), (sx * 0.06, 0.162, 0.038))
        if female:
            ph(cube((0, 0, 0), (0.022, 0.008, 0.006), mat('lash', '#120c0a', 0.6), 0.001, rot=(0, sx * 0.5, 0)), (sx * 0.095, 0.162, 0.034))
            bpy.ops.mesh.primitive_torus_add(major_radius=0.03, minor_radius=0.005, rotation=(0, math.pi / 2, 0)); e = fin(bpy.context.object, mat('hoop', '#e8c26a', 0.25, metallic=1.0)); e.parent = head; e.location = (sx * 0.17, 0.0, -0.08)
        for o, b0 in ((ew, (0.036, 0.02, 0.04)), (pu, (0.018, 0.012, 0.022))):
            drive(o, 'scale', 2, f'{b0[2]}*(1-0.92*(fmod(frame+{20 if sx > 0 else 20},110)<3))')
        b = ph(cube((0, 0, 0), (0.05, 0.01, 0.011), mh, 0.003), (sx * 0.06, 0.166, 0.062 if not female else 0.066))
    ph(sph((0, 0, 0), (0.022, 0.03, 0.025), ms), (0, 0.17, -0.04))
    mouth = ph(sph((0, 0, 0), (0.034, 0.014, 0.012), mat(tag + 'mouth', '#5a1f1f' if not female else '#b3424f', 0.5)), (0, 0.163, -0.095 if not female else -0.092))
    if scarf:
        bpy.ops.mesh.primitive_torus_add(major_radius=0.11, minor_radius=0.045, location=(0, 0.0, 1.13)); s = fin(bpy.context.object, mat(tag + 'scarf', scarf, 0.9)); s.scale = (1.1, 1.0, 0.9); s.parent = rig
    return rig, head, mouth

adam = person('adam', -0.45, '#c98a62', '#2a1b14', COL[0], beard=True)
mia = person('mia', 0.45, '#d9a07a', '#1c120f', COL[1], scarf=COL[2], female=True)

# speech windows -> mouth drivers; head turns
def windows(who):
    return [(t['start'] + l['start'], t['start'] + l['start'] + l['dur']) for t in T for l in t['lines'] if l['who'] == who]
def speak_expr(wins):
    parts = ' + '.join(f'(frame>={int(a * FPS)} and frame<={int(b * FPS)})' for a, b in wins) or '0'
    return f'(0.012+0.026*abs(sin(frame*1.45))*({parts}))'
for (rig, head, mouth), who in ((adam, 'A'), (mia, 'M')):
    drive(mouth, 'scale', 2, speak_expr(windows(who)))
    sp = ' + '.join(f'(frame>={int(a * FPS)} and frame<={int(b * FPS)})' for a, b in windows(who)) or '0'
    drive(head, 'location', 2, f'1.3+0.004*sin(frame*0.2)+0.008*abs(sin(frame*0.7))*({sp})')
    drive(head, 'rotation_euler', 2, f'radians(4)*sin(frame*0.11+{1 if who == "A" else 3})')
# head turns toward the other person (rig is rotated 180, local x flips)
wa, wm = windows('A'), windows('M')
turn_adam = ' + '.join(f'(frame>={int(a * FPS)} and frame<={int(b * FPS)})' for a, b in wm) or '0'
turn_mia = ' + '.join(f'(frame>={int(a * FPS)} and frame<={int(b * FPS)})' for a, b in wa) or '0'
drive(adam[1], 'rotation_euler', 2, f'radians(-16)*({turn_adam})+radians(3)*sin(frame*0.11)')
drive(mia[1], 'rotation_euler', 2, f'radians(16)*({turn_mia})+radians(3)*sin(frame*0.11+3)')
# eyebrows lift a little when listening (static is fine) ; torso breathing
for rig, ph_ in ((adam[0], 0), (mia[0], 2)): pass

# arms: shoulder -> elbow -> hand with stretch-to
def limb(name, a, b, m, parent):
    bpy.ops.mesh.primitive_cylinder_add(radius=0.048, depth=1, vertices=20); o = bpy.context.object; o.name = name
    for v in o.data.vertices: v.co = (v.co.x, v.co.z + 0.5, v.co.y)
    fin(o, m); c = o.constraints.new('COPY_LOCATION'); c.target = a
    s = o.constraints.new('STRETCH_TO'); s.target = b; s.rest_length = 1.0; s.volume = 'VOLUME_XZX'
    return o
def arms(person_t, tag, hands_fn, mtop, ms):
    rig = person_t[0]
    for sx in (-1, 1):
        sh = emp(tag + 'sh', (sx * 0.2, -0.02, 1.02), rig); el = emp(tag + 'el', (sx * 0.28, 0.2, 0.86), rig); ha = emp(tag + 'ha', hands_fn(sx), rig)
        limb(tag + 'up', sh, el, mtop, rig); limb(tag + 'fo', el, ha, mtop, rig)
        sph((0, 0, 0), (0.05, 0.05, 0.05), mtop, el); h = sph((0, 0, 0), (0.042, 0.052, 0.026), ms, ha)
        yield sx, sh, el, ha
# Adam types on a laptop on his lap, closes it in shot 2
lapbase = cube((0, 0.42, 0.63), (0.4, 0.28, 0.016), mat('lapm', '#b9bcc9', 0.3, metallic=0.8), 0.006, parent=adam[0])
hinge = emp('hinge', (0, 0.56, 0.635), adam[0]); lid = cube((0, 0, 0.14), (0.4, 0.012, 0.28), mat('lapm', '#b9bcc9', 0.3, metallic=0.8), 0.005, parent=hinge)
t_close = int((T[1]['start'] + T[1]['lines'][0]['start'] - 0.2) * FPS) if False else 10**6
drive(hinge, 'rotation_euler', 0, f'radians(-14)+radians(104)*min(max((frame-{t_close})/14,0),1)')
for sx, sh, el, ha in arms(adam, 'ad', lambda sx: (sx * 0.1, 0.36, 0.66), mat('adtop', COL[0], 0.8), mat('adskin', '#c98a62', 0.55)):
    drive(ha, 'location', 2, f'0.66+0.012*abs(sin(frame*1.6+{0 if sx > 0 else 1.7}))*(frame<{t_close})+(0.1)*min(max((frame-{t_close})/10,0),1)')
    drive(ha, 'location', 1, f'0.36+(frame>={t_close})*0.0')
# Mia holds her phone
phone = cube((0, 0.3, 0.98), (0.07, 0.01, 0.14), mat('phone', '#202233', 0.3), 0.005, rot=(-0.3, 0, 0.1), parent=mia[0])
for sx, sh, el, ha in arms(mia, 'mi', lambda sx: (sx * 0.06 + 0.01, 0.27, 0.94 - 0.03 * (sx < 0)), mat('mitop', COL[1], 0.8), mat('miskin', '#d9a07a', 0.55)):
    drive(ha, 'location', 2, f'{0.94 - 0.03 * (sx < 0)}+0.006*sin(frame*0.3+{sx})')

# ------------------------------------------------------------ lights
def light(kind, loc, color, p, size=1.0, tgt=None):
    ld = bpy.data.lights.new('l', kind); ld.color = color[:3]; ld.energy = p
    if kind == 'AREA': ld.size = size
    o = bpy.data.objects.new('l', ld); sc.collection.objects.link(o); o.location = loc
    if tgt: c = o.constraints.new('TRACK_TO'); c.target = tgt; c.track_axis = 'TRACK_NEGATIVE_Z'; c.up_axis = 'UP_Y'
    return o
mid = emp('mid', (0, 0, 1.1))
light('AREA', (-1.8, -2.2, 2.4), lin('#ffe2c2'), 170, 2.0, mid)
light('AREA', (2.0, -2.0, 1.6), lin('#cfe0ff'), 70, 2.0, mid)
light('AREA', (0.1, 0.8, 1.7), lin('#ffd9a8'), 160, 1.6, mid)
light('POINT', (-1.9, 0.5, 1.4), lin('#ffcf8a'), 60)

# ------------------------------------------------------------ cameras (one per shot)
def cam(name, a, b, tgt, lens, f0, f1):
    cd = bpy.data.cameras.new(name); cd.lens = lens; co = bpy.data.objects.new(name, cd); sc.collection.objects.link(co)
    co.location = a; co.keyframe_insert('location', frame=f0); co.location = b; co.keyframe_insert('location', frame=f1)
    c = co.constraints.new('TRACK_TO'); c.target = tgt; c.track_axis = 'TRACK_NEGATIVE_Z'; c.up_axis = 'UP_Y'
    return co
tA, tM, tB = emp('tA', (-0.45, 0, 1.25)), emp('tM', (0.45, 0, 1.25)), emp('tB', (0, 0, 1.1))
S = {t['shot']: t for t in T}
cams = {
 1: cam('c1', (0.15, -2.9, 1.5), (0.05, -2.55, 1.45), tB, 32, S[1]['f0'], S[1]['f1']),
 2: cam('c2', (-0.15, -1.35, 1.42), (-0.25, -1.15, 1.4), tA, 38, S[2]['f0'], S[2]['f1']),
 3: cam('c3', (0.15, -1.35, 1.42), (0.25, -1.15, 1.4), tM, 38, S[3]['f0'], S[3]['f1']),
 4: cam('c4', (0.0, -2.5, 1.45), (0.0, -2.1, 1.4), tB, 32, S.get(4, S[1])['f0'], S.get(4, S[1])['f1']),
 5: cam('c5', (0.3, -1.3, 1.4), (0.38, -1.05, 1.38), tM, 40, S.get(5, S[1])['f0'], S.get(5, S[1])['f1']),
}
if 6 in S:   # 6th shot (challenge): medium close-up on Mia
    cams[6] = cam('c6', (0.3, -1.6, 1.4), (0.4, -1.3, 1.38), tM, 36, S[6]['f0'], S[6]['f1'])

# ------------------------------------------------------------ render
outdir = os.path.join(HERE, 'frames_' + EP); os.makedirs(outdir, exist_ok=True)
sc.render.image_settings.file_format = 'PNG'
if 'still' in argv:
    i = argv.index('still'); fr = int(argv[i + 1]); shot = [t for t in T if t['f0'] <= fr <= t['f1']][0]['shot']
    sc.camera = cams[shot]; sc.frame_set(fr); sc.render.filepath = argv[i + 2]; bpy.ops.render.render(write_still=True)
else:
    shots = [int(argv[argv.index('shot') + 1])] if 'shot' in argv else list(S)
    for n in shots:
        d = os.path.join(outdir, f's{n}'); os.makedirs(d, exist_ok=True)
        sc.camera = cams[n]; sc.frame_start, sc.frame_end = S[n]['f0'], S[n]['f1']
        sc.render.filepath = os.path.join(d, 'f_'); bpy.ops.render.render(animation=True)
