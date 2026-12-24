# TutorIA Island: az úthálózatból EGYETLEN összefüggő felületet számol (aszfalt, járda, biciklisáv, sikátor, gyalogút),
# és ugyanebből készíti a gyalogos hálózatot + az épületek helyét és bejáratát. Kimenet: felulet_adat.js
# futtatás: python3 felulet.py terv.json graf.json meret.json felulet_adat.js      (pip install shapely)
import json, math, sys, shapely
from shapely.geometry import LineString, Polygon, Point, MultiPolygon, box
from shapely.ops import unary_union, nearest_points, linemerge
from shapely import affinity, set_precision, STRtree
T, G, MER = [json.load(open(p)) for p in sys.argv[1:4]]
JW, WO, FR = 5.2, 3.4, 8.0      # járda szélessége, a gyalogos vonal távolsága az út szélétől, saroklekerekítés sugara
half = lambda e: 3.25 if e['busz'] or e['oneway'] else 7.25 if e['kind'] == 'fo' else 6.0
E = G['edges']
def ell(rb, ex): return affinity.translate(affinity.rotate(affinity.scale(Point(0, 0).buffer(1, 64), rb['rx'] + ex, rb['ry'] + ex), rb['rot'], (0, 0), use_radians=True), rb['x'], rb['y'])
def rect_at(p, d, back, fwd, w): # p körül, d irányban
    n = (-d[1], d[0]); return Polygon([(p[0] + d[0] * a + n[0] * b, p[1] + d[1] * a + n[1] * b) for a, b in ((-back, -w), (fwd, -w), (fwd, w), (-back, w))])
def endrects(e, k, w, back=.6, fwd=16):
    pl = e['full']; a, b = (pl[2], pl[0]) if k == 'A' else (pl[-3], pl[-1]); L = math.dist(a, b); return rect_at(b, ((b[0] - a[0]) / L, (b[1] - a[1]) / L), back, fwd, w)
closing = lambda g, r: g.buffer(r, 16).buffer(-r, 16)
opening = lambda g, r: g.buffer(-r, 8).buffer(r, 8)
def polys(g): return [p for p in (getattr(g, 'geoms', [g])) if p.geom_type == 'Polygon' and p.area > .3]
# ---- 1. aszfalt: minden út, körforgalom és kanyarív ÖSSZEGE, lekerekített sarkokkal ----
road = [LineString(e['full']).buffer(half(e), 16, cap_style='flat') for e in E]
nodes = {}
for e in E:
    for k, p in (('A', e['full'][0]), ('B', e['full'][-1])):
        if e[k]['type'] == 'j': nodes.setdefault(e[k]['id'], []).append((half(e), p))
road += [Point(v[0][1]).buffer(max(h for h, _ in v), 24) for v in nodes.values()]
road += [ell(rb, 12.5) for rb in G['RB']] + [LineString(l['pl']).buffer(1.7) for l in G['lanes'] if l['type'] != 'sav']
A = closing(unary_union(road), FR)  # mindenhol ugyanaz a lekerekítés: nincs lépcső a szegélyen
caps_a = unary_union([endrects(e, k, 12) for e in E for k in 'AB' if e[k]['type'] == 'kijarat']); A = A.difference(caps_a).simplify(.04)
A = unary_union([Polygon(p.exterior, [h for h in p.interiors if Polygon(h).buffer(-2).area > 25]) for p in polys(A)])
isl = unary_union([ell(rb, 0) for rb in G['RB']])
caps = unary_union([endrects(e, k, 24) for e in E for k in 'AB' if e[k]['type'] == 'kijarat'])
S = A.buffer(JW, 10).simplify(.04); S = unary_union([Polygon(p.exterior, [h for h in p.interiors if Polygon(h).area > 40]) for p in polys(S)]) # járda külső széle
# ---- 2. épületek helye: a járdán kívül, ajtóval az utca felé ----
line = lambda pts: LineString(smooth(pts))
def smooth(pts):
    n = len(pts); out = [tuple(pts[0])]; P = lambda i: pts[max(0, min(n - 1, i))]
    for i in range(n - 1):
        p0, p1, p2, p3 = P(i - 1), P(i), P(i + 1), P(i + 2); t = .18; c0 = [p1[k] + (p2[k] - p0[k]) * t for k in (0, 1)]; c1 = [p2[k] - (p3[k] - p1[k]) * t for k in (0, 1)]; m = max(4, math.ceil(math.dist(p1, p2) / 2))
        for j in range(1, m + 1): u = j / m; v = 1 - u; out.append(tuple(v**3 * p1[k] + 3 * v * v * u * c0[k] + 3 * v * u * u * c1[k] + u**3 * p2[k] for k in (0, 1)))
    return out
rings = A.buffer(WO, 24).boundary.simplify(.04).difference(caps)
rings = unary_union([g for g in getattr(rings, 'geoms', [rings]) if g.length > 45])
alleys = [line(a) for a in T['OLDTOWN_ALLEYS']] + [line(a) for a in T['OLDTOWN_LANES'][1:]]
peds = [line(a) for a in T['PED']]; setany = line(T['SETANY'])
plaza = Point(T['PLAZA'][:2]).buffer(T['PLAZA'][2]); beach = Polygon(T['BEACH']).buffer(0); island = Polygon(T['ISLAND']).buffer(-6)
FRONT = {'piac': 4.2, 'oszlop': 3, 'eloteto': 2.6}; BACK = {'uszoda': 4.5, 'templom': 5.2, 'eromu': 22}
def foot(nev, p, rot):
    w, d, roof = MER[nev]
    if nev == 'Vár': return Point(p).buffer(21, 12)
    sx = 1.35 if roof == 'eromu' else 1; g = box(-w / 2 * sx, -d / 2 - BACK.get(roof, 0), w / 2 * sx, d / 2 + FRONT.get(roof, 0)); c, s = math.cos(rot), math.sin(rot)
    return affinity.affine_transform(g, [c, s, -s, c, p[0], p[1]])
def door(nev, p, rot, ki):
    w, d, roof = MER[nev]; r = 23.5 if nev == 'Vár' else d / 2 + FRONT.get(roof, 0) + ki; return (p[0] + math.sin(rot) * r, p[1] + math.cos(rot) * r)
NAGY = {'Vár', 'Templom', 'Múzeum'}   # az óvárosi nagy épületekhez a sikátorok igazodnak
hard = unary_union([S.buffer(.6), beach, isl]); placed = {}; loop = [e for e in E if e['busz']]; hard = hard.union(unary_union([Point(p).buffer(0) for p in [(0, 0)]] + [LineString([p for e in loop for p in e['full']]).convex_hull]))
al_u = unary_union(alleys + peds).buffer(2.7).union(plaza.buffer(1)); order = sorted(T['B'], key=lambda b: (b[1] not in NAGY, -MER[b[1]][0] * MER[b[1]][1]))
for b in order:
    nev = b[1]
    if nev == 'Buszpályaudvar': continue
    block = unary_union([hard] + ([plaza.buffer(2)] if nev in NAGY else [al_u]) + [f.buffer(2.5) for _, _, f in placed.values()])
    shapely.prepare(block); net = unary_union([rings, plaza.boundary] + ([] if nev in NAGY else alleys)).difference(unary_union([f for _, _, f in placed.values()]) if placed else Point(0, 0).buffer(0)); best = None
    for r in range(0, 121, 3):
        if best and best[0] <= r: break
        for a in range(1 if r == 0 else 24):
            p = (b[2] + r * math.cos(a * math.pi / 12), b[3] + r * math.sin(a * math.pi / 12)); q = nearest_points(Point(p), net)[1]; rot = math.atan2(q.x - p[0], q.y - p[1]); f = foot(nev, p, rot)
            if not island.contains(f) or block.intersects(f): continue
            dv = Point(door(nev, p, rot, .8)).distance(net); c = r + 1.2 * max(0, dv - 4) 
            if best is None or c < best[0]: best = (c, p, rot, f)
    if not best: raise SystemExit('Nincs hely: ' + nev)
    placed[nev] = (best[1], best[2], best[3])
    if nev in NAGY: al_u = al_u.difference(best[3].buffer(2.4))
feet = unary_union([f for _, _, f in placed.values()]); nagyf = unary_union([placed[n][2] for n in NAGY]).buffer(3)
# ---- 3. gyalogos vonalak ----
AW = A.buffer(WO, 24)
inner = AW.buffer(-.02)
alleys = [a.difference(nagyf).difference(inner).difference(plaza.buffer(-3)) for a in alleys]; paths = [a.difference(inner).difference(feet.buffer(1.2)) for a in peds]; set2 = setany.difference(inner)
plz = plaza.buffer(-3).boundary
# zebrák: minden utca végén, a saroklekerekítés után; hosszú utcán középen is
zeb = []; ringt = rings; BJ = {e[k]['id'] for e in E if e['bike'] for k in 'AB' if e[k]['type'] == 'j'}
def across(e, s):
    L = LineString(e['pl']); p = L.interpolate(s); a, b = L.interpolate(max(0, s - 1)), L.interpolate(min(L.length, s + 1)); l = math.dist((a.x, a.y), (b.x, b.y)); n = (-(b.y - a.y) / l, (b.x - a.x) / l); h = half(e); out = []
    for sg in (1, -1):
        x = ringt.intersection(LineString([(p.x, p.y), (p.x + n[0] * sg * (h + WO + 6), p.y + n[1] * sg * (h + WO + 6))]))
        if x.is_empty: return None
        q = min(getattr(x, 'geoms', [x]), key=lambda g: g.distance(p)); q = q if q.geom_type == 'Point' else q.interpolate(0); 
        if abs(q.distance(p) - h - WO) > .3: return None
        out.append((q.x, q.y))
    return out
for e in E:
    if e['allomas']: continue
    L = LineString(e['pl']).length; got = []
    def need(k): return 1e9 if e[k]['type'] == 'kijarat' else 9 if e[k]['type'] == 'rb' else 8.5 if (e[k]['id'] in BJ and not e['bike']) else 6
    for k in 'AB':
        s = need(k)
        while s < L * .62:
            z = across(e, s if k == 'A' else L - s)
            if z and all(abs((s if k == 'A' else L - s) - g[0]) > 24 for g in got): got.append((s if k == 'A' else L - s, z)); break
            if z: break
            s += 1
    if len(got) == 2 and abs(got[0][0] - got[1][0]) > 100:
        m = (got[0][0] + got[1][0]) / 2; z = across(e, m); z and got.append((m, z))
    for pd in peds + alleys + [setany]:
        x = pd.intersection(LineString(e['pl']))
        for g in getattr(x, 'geoms', [x]):
            if g.is_empty or g.geom_type != 'Point': continue
            s = LineString(e['pl']).project(g)
            if 8 < s < L - 8 and all(abs(s - q[0]) > 22 for q in got):
                z = across(e, s); z and got.append((s, z))
    zeb += [(e, s, z) for s, z in got]
    if not got: print('nincs zebra:', e['road'], round(L))
net = [rings, plz] + alleys + paths + [set2] + [LineString(z) for _, _, z in zeb]
flatl = lambda gs: [l for g in gs for l in (getattr(g, 'geoms', [g])) if l.geom_type == 'LineString' and l.length > .05]
soft = flatl(alleys + paths + [set2]); extra = []
def connect(pt, lines, maxd, avoid):  # a vonal végét a legközelebbi vonalhoz köti, úttest és épület érintése nélkül
    c = sorted(((l.distance(pt), i) for i, l in enumerate(lines)), key=lambda t: t[0])
    for d, i in c:
        if d < .02: return True
        if d > maxd: return False
        q = nearest_points(pt, lines[i])[1]; k = LineString([pt, q])
        if not k.intersects(avoid): extra.append(k); return True
    return False
avoidA = A.buffer(1).union(feet.buffer(-.3))
for i, l in enumerate(soft):
    others = flatl([rings, plz]) + soft[:i] + soft[i + 1:]
    for pt in (Point(l.coords[0]), Point(l.coords[-1])): connect(pt, others, 45 if l.equals(set2) else 26, avoidA)
walk0 = flatl([rings, plz]) + soft + extra; doors = {}
for nev, (p, rot, f) in placed.items():
    dp = Point(door(nev, p, rot, .8)); n0 = len(extra); av = A.buffer(1).union(unary_union([g for n, (_, _, g) in placed.items() if n != nev]))
    if not connect(dp, walk0, 120, av): raise SystemExit('nincs bejárat: ' + nev)
    doors[nev] = (dp, extra[n0:])
shore = {}
for s in T['SHORE']:
    p = (s[4], s[5]) if len(s) > 4 else (s[2], s[3]); n0 = len(extra); q = p
    if len(s) > 4: # móló: egyenesen végig a deszkán a partig, onnan a sétányhoz
        BP0 = Polygon(T['SZIGET']); x = p[0]
        while x < p[0] + 200 and not BP0.contains(Point(x, p[1])): x += 1
        q = (x + 7, p[1]); extra.append(LineString([p, q]))
    assert connect(Point(q), walk0, 160, A.buffer(1)), s[1]; shore[len(shore)] = (s, p, extra[n0:])
bus_p = None
b = next(b for b in T['B'] if b[1] == 'Buszpályaudvar'); al = next(e for e in E if e['allomas']); L = LineString(al['pl']); m = L.interpolate(L.length / 2); q = nearest_points(m, rings)[1]; bus_p = (q.x, q.y)
from shapely import union_all
U = union_all([l for l in walk0 + extra + [LineString(z) for _, _, z in zeb]], grid_size=.01); U = linemerge(U)
# ---- 4. gráf ----
idx = {}; P = []; LK = {}; TIP = ['jarda', 'zebra', 'sikator', 'gyalogut', 'setany', 'bejarat']
def nid(c):
    k = (round(c[0], 2), round(c[1], 2))
    if k not in idx: idx[k] = len(P); P.append(k)
    return idx[k]
al_t = unary_union(flatl(alleys) + [plz]).buffer(.05); st_t = set2.buffer(.05); rg_t = rings.buffer(.05); dr_t = unary_union([k for d in doors.values() for k in d[1]] or [Point(0, 0)]).buffer(.05); Ain = A.buffer(-.3)
zl = [LineString(z) for _, _, z in zeb]; ztree = STRtree(zl)
raw = []
for l in getattr(U, 'geoms', [U]):
    c = list(l.coords)
    for a, b in zip(c, c[1:]):
        if math.dist(a, b) > .001: raw.append((a, b))
zset = set()
for a, b in raw:
    mid = Point((a[0] + b[0]) / 2, (a[1] + b[1]) / 2)
    if Ain.contains(mid) :
        i, j = nid(a), nid(b); LK[(min(i, j), max(i, j))] = 1; continue
    t = 0 if rg_t.contains(mid) else 5 if dr_t.contains(mid) else 2 if al_t.contains(mid) else 4 if st_t.contains(mid) else 3
    n = max(1, math.ceil(math.dist(a, b) / 6)); pr = nid(a)
    for k in range(1, n + 1):
        q = nid((a[0] + (b[0] - a[0]) * k / n, a[1] + (b[1] - a[1]) * k / n))
        if q != pr: LK[(min(pr, q), max(pr, q))] = t
        pr = q
# csak a legnagyobb összefüggő rész marad
adj = [[] for _ in P]
for i, j in LK: adj[i].append(j); adj[j].append(i)
comp = [-1] * len(P); sizes = []
for i in range(len(P)):
    if comp[i] >= 0: continue
    q = [i]; comp[i] = len(sizes); n = 0
    while q:
        x = q.pop(); n += 1
        for y in adj[x]:
            if comp[y] < 0: comp[y] = comp[i]; q.append(y)
    sizes.append(n)
big = sizes.index(max(sizes)); print('gyalogos pontok', len(P), 'részek', sorted(sizes, reverse=True)[:8], 'zebra', len(zeb), sum(v == 1 for v in LK.values()))
keep = [i for i in range(len(P)) if comp[i] == big]; mp = {o: n for n, o in enumerate(keep)}; PP = [P[i] for i in keep]; LL = [[mp[i], mp[j], t] for (i, j), t in LK.items() if comp[i] == big]
def near(p): i = min(range(len(PP)), key=lambda i: math.dist(PP[i], p)); return i, math.dist(PP[i], p)
ep = []
for b in T['B']:
    if b[1] == 'Buszpályaudvar': i, d = near(bus_p); ep.append(dict(emo=b[0], nev=b[1], p=[round(m.x, 2), round(m.y, 2)], targy=b[4], pont=i, rot=0)); continue
    p, rot, f = placed[b[1]]; i, d = near((doors[b[1]][0].x, doors[b[1]][0].y))
    if d > .1: print('BEJÁRAT NEM ELÉRHETŐ', b[1], d)
    ep.append(dict(emo=b[0], nev=b[1], p=[round(v, 2) for v in p], targy=b[4], pont=i, rot=round(rot, 4)))
    mv = math.dist(p, b[2:4]); mv > 25 and print('áthelyezve', b[1], round(mv))
for k, (s, p, _) in shore.items():
    i, d = near(p); d > .1 and print('part nem elérhető', s[1]); ep.append(dict(emo=s[0], nev=s[1], p=list(p), targy='', pont=i, rot=0))
# ---- 5. rétegek (egymást nem fedik) ----
bk = [e for e in E if e['bike']]; bp = [LineString(e['full']).buffer(half(e), 16, cap_style='flat') for e in bk]; cnt = {}
for e in bk:
    for k in 'AB':
        if e[k]['type'] == 'j': cnt.setdefault(('j', e[k]['id']), []).append((e, k))
        if e[k]['type'] == 'rb': bp.append(ell(G['RB'][e[k]['id']], 12.5))
bp += [Point(v[0][0]['full'][0 if v[0][1] == 'A' else -1]).buffer(half(v[0][0]), 24) for v in cnt.values()]
# mellékutcáknál a biciklisáv követi a járdaszegélyt, és a ZEBRA MELLETT, vele párhuzamosan kel át (spanyol szabály: két sor fehér négyzet)
SW = .95; rbs = {e[k]['id'] for e in bk for k in 'AB' if e[k]['type'] == 'rb'}; arms = []; ends = []; strips = []
for e in E:
    if e['bike'] or e['allomas']: continue
    for k in 'AB':
        if not ((e[k]['type'] == 'j' and e[k]['id'] in BJ) or (e[k]['type'] == 'rb' and e[k]['id'] in rbs)): continue
        L = LineString(e['pl']); sz = [(s if k == 'A' else L.length - s) for e2, s, _ in zeb if e2 is e]; sz = min(sz) if sz else None; sb = sz - 1.7 - .55 - SW if sz is not None and sz < 34 else 3.5
        pt = lambda s: (lambda q: (q.x, q.y))(L.interpolate(s if k == 'A' else L.length - s)); c, q = pt(sb), pt(sb + 1); d = (q[0] - c[0], q[1] - c[1]); m = math.hypot(*d); d = (d[0] / m, d[1] / m); h = half(e)
        full = e['full'] if k == 'A' else e['full'][::-1]; stem = [full[0]] + [p for p in (e['pl'] if k == 'A' else e['pl'][::-1]) if (p[0] - c[0]) * d[0] + (p[1] - c[1]) * d[1] < 0 and math.dist(p, c) < 60][:1] + [c, (c[0] + d[0] * SW, c[1] + d[1] * SW)]
        arms.append(LineString(stem).buffer(h, cap_style='flat')); ends.append(rect_at(c, d, -SW, SW + 3.4, h + 3.5)); n = (-d[1], d[0])
        strips.append((e, c, n, LineString([(c[0] - n[0] * (h + 9), c[1] - n[1] * (h + 9)), (c[0] + n[0] * (h + 9), c[1] + n[1] * (h + 9))])))
BP = unary_union(bp + arms); BP = closing(BP, FR)
band = BP.buffer(2.35, 24).difference(BP.buffer(.45, 24)); bend = unary_union([endrects(e, k, 14, .5, 30) for v in cnt.values() if len(v) == 1 for e, k in v] or [Point(0, 0).buffer(0)])
band = band.difference(bend).difference(caps).difference(unary_union(ends))
jarda0 = S.difference(A).difference(caps); green = band.intersection(jarda0); at = []; atk = []
for e, c, n, ln in strips:
    x = ln.intersection(A); x = min(getattr(x, 'geoms', [x]), key=lambda g: g.distance(Point(c))); p0, p1 = x.coords[0], x.coords[-1]; h = math.dist(p0, p1) / 2; mid = ((p0[0] + p1[0]) / 2, (p0[1] + p1[1]) / 2)
    st = LineString([(mid[0] - n[0] * (h + 2.35), mid[1] - n[1] * (h + 2.35)), (mid[0] + n[0] * (h + 2.35), mid[1] + n[1] * (h + 2.35))]).buffer(SW, cap_style='flat')
    green = green.union(st.intersection(jarda0)); atk.append(st.intersection(A)); at.append(dict(p=[round(v, 2) for v in mid], d=[round(v, 4) for v in n], h=round(h, 2), el=e['id']))
green = opening(green.buffer(.05).buffer(-.05), .4).intersection(jarda0); green = unary_union([p for p in polys(green) if p.area > 5]); atk = unary_union(atk)
green = green.simplify(.04).intersection(jarda0); jarda = jarda0.difference(green)
kov = unary_union([a.buffer(2.5, 8) for a in flatl(alleys)] + [plaza]).difference(S).difference(feet)
seta = set2.buffer(3, 6).simplify(.05).difference(S)
gy = unary_union([l.buffer(1.6, 8) for l in flatl(paths)] + [k.buffer(1.3, 8) for k in extra]).difference(unary_union([S, kov, seta])).difference(feet.buffer(-.2))
OV = Polygon([[215,150],[330,112],[440,118],[420,260],[345,305],[250,305],[212,232]]); kov = kov.union(gy.intersection(OV)).simplify(.05).difference(S); gy = gy.difference(OV).simplify(.05).difference(unary_union([S, kov, seta]))
aszf = A.difference(isl.buffer(-.5))
# elvágott, a járdához tapadó ösvény-szilánkok nélkül
gy = unary_union([p for p in polys(opening(gy, .35)) if not S.buffer(2.4).contains(p)])
_kis = [p for p in polys(gy) if p.area < 45]; [print('kis ösvénydarab', [round(v) for v in p.bounds], round(p.area, 1)) for p in _kis]
CSONK = [(296, 472), (504, 330)]  # sehová sem vezető ösvénycsonkok az út túloldalán: nem kellenek
gy = unary_union([p for p in polys(gy) if not (p.area < 90 and any(p.buffer(6).contains(Point(*c)) for c in CSONK))])
# ---- 6. talaj: fű, homok, óvárosi kövezet – egymást NEM fedik, így nem villoghatnak ----
def zart(pts, n):
    r = []; N = len(pts)
    for i in range(N):
        a, b, c, d = pts[(i - 1) % N], pts[i], pts[(i + 1) % N], pts[(i + 2) % N]
        for k in range(n):
            t = k / n; r.append(tuple(.5 * (2 * b[q] + (-a[q] + c[q]) * t + (2 * a[q] - 5 * b[q] + 4 * c[q] - d[q]) * t * t + (-a[q] + 3 * b[q] - 3 * c[q] + d[q]) * t ** 3) for q in (0, 1)))
    return r
bigp = zart(T['SZIGET'], 6); N = len(bigp); cx = sum(p[0] for p in bigp) / N; cz = sum(p[1] for p in bigp) / N; inn = []
for i, p in enumerate(bigp):
    a, b = bigp[i - 1], bigp[(i + 1) % N]; nx, nz = b[1] - a[1], -(b[0] - a[0]); l = math.hypot(nx, nz) or 1; nx /= l; nz /= l
    if (p[0] - cx) * nx + (p[1] - cz) * nz < 0: nx, nz = -nx, -nz
    k = 0 if p[0] < 400 and -60 < p[1] < 800 else 70; inn.append((p[0] - nx * k, p[1] - nz * k))
BIG = Polygon(bigp).buffer(0)
# homoksáv: változó szélességű, a városnál fokozatosan elkeskenyedik (nincs egyenes vágás)
sst = lambda a, b, x: (lambda t: t * t * (3 - 2 * t))(max(0, min(1, (x - a) / (b - a)))); sav = []
for i in range(N):
    a, b = bigp[i], bigp[(i + 1) % N]; L = math.dist(a, b); kozel = min(a[0], b[0]) < 1500; m = max(1, math.ceil(L / (12 if kozel else 90)))
    for j in range(m):
        q = [(a[0] + (b[0] - a[0]) * t, a[1] + (b[1] - a[1]) * t) for t in (j / m, (j + 1) / m)]; x, z = (q[0][0] + q[1][0]) / 2, (q[0][1] + q[1][1]) / 2
        w = 66 * max(sst(1300, 1700, x), sst(-20, -520, z), sst(770, 1290, z)) * (.72 + .28 * math.sin(x * .0043 + z * .0031))
        if w > 1: sav.append(LineString(q).buffer(w, 8 if kozel else 5))
sav = unary_union(sav); KZ = box(-600, -1500, 2300, 2300); sav = unary_union([sav.intersection(KZ).simplify(.35), sav.difference(KZ).simplify(2.5)]).buffer(.05)
INN = BIG.difference(sav).buffer(0).intersection(BIG.buffer(-9)); STR = Polygon(zart(T['BEACH'], 6)).buffer(0); szaraz = BIG.union(STR); gy = gy.intersection(szaraz); seta = seta.intersection(szaraz); OVT = Polygon(zart(list(OV.exterior.coords)[:-1], 6)).buffer(0)
fel = unary_union([aszf, isl, jarda, green, kov, seta, gy]); fel = fel.buffer(.01); ovt = OVT.intersection(BIG).difference(fel).difference(STR); homok = BIG.difference(INN).union(STR).difference(fel).difference(ovt); fu = INN.difference(unary_union([STR, fel, ovt]))
VB = box(-600, -600, 1900, 1500); ket = lambda g: unary_union([]) if g.is_empty else MultiPolygon(polys(g.intersection(VB)) + polys(g.difference(VB)))
def out(g): return [[[ [round(x, 2), round(y, 2)] for x, y in r.coords[:-1]] for r in [p.exterior] + list(p.interiors)] for p in polys(g)]
nyers = lambda g: [[[ [round(x, 2), round(y, 2)] for x, y in r.coords[:-1]] for r in [p.exterior] + list(p.interiors)] for p in polys(g)]
res = dict(aszfalt=out(aszf), jarda=out(jarda), bicikli=out(green), bicikliAt=out(atk), bicajAt=at, fu=nyers(ket(fu)), homok=nyers(ket(homok)), ovtalaj=nyers(ovt), kovezet=out(kov), setany=out(seta), gyalogut=out(gy), tilos=out(unary_union([S, kov, seta, gy])),
  zebrak=[dict(p=[round(v, 2) for v in ((z[0][0] + z[1][0]) / 2, (z[0][1] + z[1][1]) / 2)], d=[round((z[1][k] - z[0][k]) / math.dist(*z), 4) for k in (0, 1)], h=half(e), el=e['id'], s=round(s, 1)) for e, s, z in zeb], tipus=TIP, pontok=PP, utak=LL, epuletek=ep)
# ---- 7. járólapok: a szegéllyel PÁRHUZAMOSAN, egész lapokkal (szegélykő 0,45 + 5 sor × 0,95); a sarkokban íves, fuga nélküli sávok ----
zstr = unary_union([z.buffer(2.6, cap_style='flat') for z in zl] + [Polygon()]); atb = atk.buffer(1.6); LAP = .95; runs = []; lampa = []
def norm2(v): l = math.hypot(*v) or 1; return (v[0] / l, v[1] / l)
bl = A.boundary.difference(caps.buffer(.3)); bl = linemerge(bl) if bl.geom_type != 'LineString' else bl; shapely.prepare(A); Abuf = A.buffer(-.02)
for ln in getattr(bl, 'geoms', [bl]):
    if ln.length < 3: continue
    c = [ln.coords[0]]
    for q in ln.coords[1:]:
        if math.dist(q, c[-1]) > .12: c.append(q)
    zart_ = math.dist(ln.coords[0], ln.coords[-1]) < .01
    if zart_ and math.dist(c[0], c[-1]) < .2: c.pop()
    n = len(c); seg = [norm2((c[(i + 1) % n][0] - c[i][0], c[(i + 1) % n][1] - c[i][1])) for i in range(n if zart_ else n - 1)]
    # melyik oldalon van a járda
    k0 = max(range(len(seg)), key=lambda i: math.dist(c[i], c[(i + 1) % n])); m = ((c[k0][0] + c[(k0 + 1) % n][0]) / 2, (c[k0][1] + c[(k0 + 1) % n][1]) / 2); sg = -1 if A.contains(Point(m[0] - seg[k0][1] * .3, m[1] + seg[k0][0] * .3)) else 1
    N = []
    for i in range(n):
        a = seg[i - 1] if (i or zart_) else seg[0]; b = seg[i] if i < len(seg) else seg[-1]; t = norm2((a[0] + b[0], a[1] + b[1])); co = max(.5, t[0] * b[0] + t[1] * b[1]); N.append((-t[1] * sg / co, t[0] * sg / co))
    def ext(p, nn):
        if A.distance(Point(p[0] + nn[0] * JW, p[1] + nn[1] * JW)) > JW - .12: return JW
        lo, hi = 0, JW
        for _ in range(9):
            t = (lo + hi) / 2
            if A.distance(Point(p[0] + nn[0] * t, p[1] + nn[1] * t)) > t - .1: lo = t
            else: hi = t
        return lo
    T_ = [ext(c[i], N[i]) for i in range(n)]; Q = [(c[i][0] + N[i][0] * JW, c[i][1] + N[i][1] * JW) for i in range(n)]
    cls = []; 
    for i in range(len(seg)):
        j = (i + 1) % n; r = math.dist(Q[i], Q[j]) / max(.01, math.dist(c[i], c[j])); cls.append(1 if r < .72 or r > 1.6 else 0)
    # szakaszok összevonása
    st = 0
    if zart_ and len(set(cls)) > 1: st = next(i for i in range(len(cls)) if cls[i] != cls[i - 1])
    grp = []
    for q in range(len(cls)):
        i = (st + q) % n if zart_ else q
        if grp and grp[-1][0] == cls[i]: grp[-1][1].append((i + 1) % n)
        else: grp.append([cls[i], [i, (i + 1) % n]])
    acc = 7
    for k, ix in grp:
        L = [0]
        for a, b in zip(ix, ix[1:]): L.append(L[-1] + math.dist(c[a], c[b]))
        if L[-1] < 1.4 and k == 0: k = 1
        runs.append([k, [[round(c[i][0], 2), round(c[i][1], 2), round(N[i][0], 3), round(N[i][1], 3), round(T_[i], 2)] for i in ix]])
        for a, b, la, lb in zip(ix, ix[1:], L, L[1:]):   # lámpák a szegélykőnél
            s = la
            while acc <= lb - s:
                s += acc; acc = 24; u = (s - la) / max(.01, lb - la); x = c[a][0] + (c[b][0] - c[a][0]) * u; y = c[a][1] + (c[b][1] - c[a][1]) * u; nx, ny = N[a]; pp = Point(x + nx * .25, y + ny * .25)
                if zstr.contains(pp) or atb.contains(pp) or T_[a] < 2: acc = 4; continue
                lampa.append([round(pp.x, 2), round(pp.y, 2), round(math.atan2(-nx, -ny), 3), 0])
            acc -= lb - s
allv = unary_union([rings, plz] + soft); 
def sor(gs, off, lep, fajta):
    for g in flatl(gs):
        s = lep / 2
        while s < g.length - 1:
            a, b = g.interpolate(max(0, s - .5)), g.interpolate(min(g.length, s + .5)); t = norm2((b.x - a.x, b.y - a.y))
            for sd in (1, -1):
                pp = Point((a.x + b.x) / 2 - t[1] * off * sd, (a.y + b.y) / 2 + t[0] * off * sd)
                if allv.distance(pp) < off * .8 or S.contains(pp) or feet.distance(pp) < .5 or any(math.dist((pp.x, pp.y), q[:2]) < lep * .6 for q in lampa[-400:]): continue
                lampa.append([round(pp.x, 2), round(pp.y, 2), round(math.atan2(t[1] * sd, -t[0] * sd), 3), fajta]); break
            s += lep
sor(alleys, 2.15, 15, 1); sor([set2], 2.7, 20, 1); sor(paths, 1.9, 24, 1)
for k in range(6): lampa.append([round(T['PLAZA'][0] + 7.5 * math.cos(k * math.pi / 3 + .3), 2), round(T['PLAZA'][1] + 7.5 * math.sin(k * math.pi / 3 + .3), 2), 0, 1])
res.update(jarolap=runs, lampak=lampa); print('járólap-szakasz', len(runs), 'sarok', sum(r[0] for r in runs), 'lámpa', len(lampa))
# ellenőrzés: gyalogos vonal csak zebrán lehet az úttesten, és a rétegek nem fedik egymást
hiba = 0; Ab = A.buffer(-.2); shapely.prepare(Ab)
for i, j, t in LL:
    if t != 1 and Ab.intersects(LineString([PP[i], PP[j]])): hiba += 1
print('járdavonal az úttesten:', hiba, '| rés/átfedés aszfalt–járda:', round(aszf.intersection(jarda).area, 3), round(S.difference(unary_union([A, jarda, green])).difference(caps).area, 3))
s = json.dumps(res, ensure_ascii=False, separators=(',', ':')); open(sys.argv[4], 'w').write('/* TutorIA Island – az utak, járdák, gyalogos utak kiszámolt felülete. NE szerkeszd kézzel: eszkozok/varos_teszt/felulet.py készíti. */\nvar FELULET = ' + s + ';\nif (typeof module !== "undefined") module.exports = FELULET;\n'); print('KB', len(s) // 1024)
