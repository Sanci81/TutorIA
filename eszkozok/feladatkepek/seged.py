# Közös Blender-segéd a feladatképekhez: SVG-koordinátában dolgozunk (1 egység = 0,01 m, y lefelé), ortografikus kamera, puha stúdiófény, Cycles + zajszűrés
import bpy, math, numpy as np, os, sys, time
from mathutils import Vector, Matrix, Euler, noise as mnoise
def uj(w, h, mag=2, mintak=72, hatter=None, vilag=(.92, .95, 1.0), ero=.55, doles=0.):
    bpy.ops.wm.read_factory_settings(use_empty=True); sc = bpy.context.scene; sc.render.engine = 'CYCLES'; c = sc.cycles; c.device = 'CPU'; c.samples = mintak; c.use_denoising = True; c.denoiser = 'OPENIMAGEDENOISE'; c.max_bounces = 6; c.diffuse_bounces = 3; c.glossy_bounces = 3; c.transmission_bounces = 6; c.transparent_max_bounces = 16; c.caustics_reflective = c.caustics_refractive = False; c.use_adaptive_sampling = True; c.adaptive_threshold = .03
    sc.render.resolution_x = int(w * mag); sc.render.resolution_y = int(h * mag); sc.render.resolution_percentage = 100; sc.render.film_transparent = hatter is None; sc.view_settings.view_transform = 'AgX' if os.environ.get('AGX') else 'Standard'; sc.view_settings.look = 'None'; sc.render.image_settings.file_format = 'PNG'; sc.render.image_settings.color_mode = 'RGBA'; sc.render.threads_mode = 'FIXED'; sc.render.threads = int(os.environ.get('SZAL', '2'))
    W = bpy.data.worlds.new('v'); sc.world = W; W.use_nodes = True; bg = W.node_tree.nodes['Background'] if 'Background' in W.node_tree.nodes else W.node_tree.nodes.new('ShaderNodeBackground'); bg.inputs[0].default_value = (*vilag, 1); bg.inputs[1].default_value = ero
    cam = bpy.data.objects.new('kam', bpy.data.cameras.new('kam')); sc.collection.objects.link(cam); sc.camera = cam; cam.data.type = 'ORTHO'; cam.data.ortho_scale = max(w, h) * .01; cx, cy = w * .005, -h * .005; R = 60.; d = math.radians(doles); cam.location = (cx, -R * math.cos(d), cy + R * math.sin(d)); cam.rotation_euler = (math.pi / 2 - d, 0, 0); cam.data.clip_end = 200; return sc
def feny(hely, cel, meret, ero, szin=(1, 1, 1)):
    l = bpy.data.lights.new('f', 'AREA'); l.energy = ero; l.size = meret; l.color = szin; o = bpy.data.objects.new('f', l); bpy.context.scene.collection.objects.link(o); o.location = hely; o.rotation_euler = (Vector(cel) - Vector(hely)).to_track_quat('-Z', 'Y').to_euler(); return o
def nap(irany, ero, szin=(1, .96, .9), szog=4):
    l = bpy.data.lights.new('n', 'SUN'); l.energy = ero; l.angle = math.radians(szog); l.color = szin; o = bpy.data.objects.new('n', l); bpy.context.scene.collection.objects.link(o); o.rotation_euler = Vector(irany).to_track_quat('-Z', 'Y').to_euler(); return o
def lin(h):
    if not isinstance(h, str): return tuple(h)
    v = [int(h[i:i + 2], 16) / 255 for i in (1, 3, 5)]; return tuple(x / 12.92 if x <= .04045 else ((x + .055) / 1.055) ** 2.4 for x in v)
class An:   # anyag, tömören
    def __init__(s, nev='a', szin='#cccccc', erdes=.5, sss=0, sssr=(.02, .01, .005), fem=0, at=0, ior=1.45, alfa=1, coat=0, izz=None, izze=0, fenye=.5):
        s.m = bpy.data.materials.new(nev); s.m.use_nodes = True; s.t = s.m.node_tree; s.n = s.t.nodes; s.l = s.t.links; s.p = next((x for x in s.n if x.type == 'BSDF_PRINCIPLED'), None) or s.n.new('ShaderNodeBsdfPrincipled'); I = s.p.inputs; I['Base Color'].default_value = (*lin(szin), 1); I['Roughness'].default_value = erdes; I['Metallic'].default_value = fem; I['IOR'].default_value = ior; I['Alpha'].default_value = alfa; I['Specular IOR Level'].default_value = fenye
        if sss: I['Subsurface Weight'].default_value = sss; I['Subsurface Radius'].default_value = sssr; I['Subsurface Scale'].default_value = 1
        if at: I['Transmission Weight'].default_value = at
        if coat: I['Coat Weight'].default_value = coat; I['Coat Roughness'].default_value = .08
        if izz: I['Emission Color'].default_value = (*lin(izz), 1); I['Emission Strength'].default_value = izze
        s.m['szin'] = 0
    def uj(s, tip, **k):
        x = s.n.new(tip)
        for a, b in k.items():
            if a in x.inputs.keys() if hasattr(x.inputs, 'keys') else False: x.inputs[a].default_value = b
            else: setattr(x, a, b)
        return x
    def kot(s, a, b): s.l.new(a, b)
    def kep(s, ut, uv=None, szinter='sRGB', cel='Base Color'):
        im = bpy.data.images.load(ut); im.colorspace_settings.name = szinter; x = s.n.new('ShaderNodeTexImage'); x.image = im; x.interpolation = 'Cubic'
        if cel: s.kot(x.outputs['Color'], s.p.inputs[cel])
        return x
    def zaj(s, skala=5, reszl=6, erdes=.55, torz=0, koord='Object'):
        tc = s.n.new('ShaderNodeTexCoord'); z = s.n.new('ShaderNodeTexNoise'); z.inputs['Scale'].default_value = skala; z.inputs['Detail'].default_value = reszl; z.inputs['Roughness'].default_value = erdes; z.inputs['Distortion'].default_value = torz; s.kot(tc.outputs[koord], z.inputs['Vector']); return z.outputs['Fac'] if 'Fac' in z.outputs else z.outputs[0]
    def rampa(s, be, L):
        r = s.n.new('ShaderNodeValToRGB'); e = r.color_ramp.elements
        while len(e) < len(L): e.new(.5)
        for x, (p, c) in zip(e, L): x.position = p; x.color = (*lin(c), 1)
        s.kot(be, r.inputs[0]); return r.outputs[0]
    def szinez(s, ki): s.kot(ki, s.p.inputs['Base Color']); return s
    def dudor(s, be, ero=.3, tav=.02):
        b = s.n.new('ShaderNodeBump'); b.inputs['Strength'].default_value = ero; b.inputs['Distance'].default_value = tav; s.kot(be, b.inputs['Height']); s.kot(b.outputs[0], s.p.inputs['Normal']); return s
def ob(nev, V, F, any=None, sima=True, uv=None):
    m = bpy.data.meshes.new(nev); m.from_pydata([tuple(map(float, v)) for v in V], [], [tuple(int(i) for i in f) for f in F]); m.update(); o = bpy.data.objects.new(nev, m); bpy.context.scene.collection.objects.link(o)
    if sima: m.polygons.foreach_set('use_smooth', [True] * len(m.polygons))
    if uv is not None: L = m.uv_layers.new(name='uv'); vi = np.empty(len(m.loops), np.int32); m.loops.foreach_get('vertex_index', vi); L.data.foreach_set('uv', np.asarray(uv, np.float32)[vi].ravel())
    if any: m.materials.append(any.m if isinstance(any, An) else any)
    return o
def cso(pts, r, any, felb=12, zart=False, r2=None, nev='cso', simit=True, bevr=6):   # görbe mentén cső; pts 3D; r2: a végén vastagság
    c = bpy.data.curves.new(nev, 'CURVE'); c.dimensions = '3D'; c.bevel_depth = r; c.bevel_resolution = bevr; c.use_fill_caps = True; c.resolution_u = felb; s = c.splines.new('NURBS' if simit else 'POLY'); s.points.add(len(pts) - 1)
    for i, p in enumerate(pts): s.points[i].co = (*p, 1); s.points[i].radius = 1 if r2 is None else 1 + (r2 / r - 1) * i / max(1, len(pts) - 1)
    if simit: s.use_endpoint_u = True; s.order_u = min(4, len(pts))
    s.use_cyclic_u = zart; o = bpy.data.objects.new(nev, c); bpy.context.scene.collection.objects.link(o); c.materials.append(any.m if isinstance(any, An) else any); return o
def gomb(hely, r, any, nev='g', felb=4, forg=(0, 0, 0)):
    bpy.ops.mesh.primitive_ico_sphere_add(subdivisions=felb, radius=1, location=hely, rotation=forg); o = bpy.context.object; o.name = nev; o.scale = r if hasattr(r, '__len__') else (r, r, r); bpy.ops.object.shade_smooth()
    if any: o.data.materials.append(any.m if isinstance(any, An) else any)
    return o
def bezier(d, n=24):   # SVG "M C C ..." → pontok
    import re; t = re.findall(r'[MCLZ]|-?\d+\.?\d*', d); i = 0; P = []; cur = None; m = ''
    while i < len(t):
        if t[i] in 'MCLZ': m = t[i]; i += 1; 
        if m == 'Z' or i >= len(t): continue
        if m in 'ML': cur = (float(t[i]), float(t[i + 1])); i += 2; P.append(cur); m = 'L'
        else:
            q = [(float(t[i + k]), float(t[i + k + 1])) for k in (0, 2, 4)]; i += 6
            for k in range(1, n + 1): u = k / n; P.append(tuple((1 - u) ** 3 * cur[a] + 3 * (1 - u) ** 2 * u * q[0][a] + 3 * (1 - u) * u * u * q[1][a] + u ** 3 * q[2][a] for a in (0, 1)))
            cur = q[2]
    return P
S = lambda x, y, z=0.: (x * .01, z * .01, -y * .01)   # svg x,y + mélység (z>0 hátrafelé)
def ment(ut):
    sc = bpy.context.scene; sc.render.filepath = ut; t = time.time(); bpy.ops.render.render(write_still=True); print('kész', os.path.basename(ut), round(time.time() - t, 1), 's', flush=True)
def maszk(ut, csop):   # azonosító-kép: minden csoport más, tiszta szín (a képre pontosan illő koppintható terület)
    sc = bpy.context.scene; sc.cycles.samples = 1; sc.cycles.use_denoising = False; sc.cycles.max_bounces = 0; sc.cycles.pixel_filter_type = 'BOX'; sc.cycles.filter_width = .01; sc.view_settings.view_transform = 'Raw'; sc.render.film_transparent = True; A = {}
    for i, k in enumerate(['_'] + sorted(set(csop.values()))):
        m = bpy.data.materials.new('id' + k); m.use_nodes = True; t = m.node_tree; t.nodes.clear(); e = t.nodes.new('ShaderNodeEmission'); v = i * 20 / 255; e.inputs[0].default_value = (v, 1 if i else 0, 0, 1); o = t.nodes.new('ShaderNodeOutputMaterial'); t.links.new(e.outputs[0], o.inputs[0]); A[k] = (m, i)
    for o in sc.objects:
        if o.type in ('MESH', 'CURVE'):
            k = next((csop[p] for p in csop if o.name.startswith(p)), '_')
            if o.name.startswith('x_'): o.hide_render = True; continue
            for j in range(len(o.data.materials)): o.data.materials[j] = A[k][0]
            if not len(o.data.materials): o.data.materials.append(A[k][0])
    ment(ut); return {k: i for k, (m, i) in A.items()}
