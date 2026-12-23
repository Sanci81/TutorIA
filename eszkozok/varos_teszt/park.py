# TutorIA Island – LAKÓPARKOK: a házsorok közötti üres belső udvarokba parkot tervez → web/uj/park_adat.js
# Honnan: a futó város (járda, úttest, házak, fák). Mit ad: ösvények (gyalogút-pontokkal), tér, padok, lámpák, fák, ágyások, játszótér helye.
import json, math, sys
import numpy as np
from scipy import ndimage as nd
from skimage import measure, graph
from playwright.sync_api import sync_playwright
import stub
srv = stub.indit(8877); X0, X1, Z0, Z1 = 170, 1230, 0, 800
with sync_playwright() as p:
    b = p.chromium.launch(executable_path='/usr/bin/google-chrome', args=['--use-angle=swiftshader', '--enable-unsafe-swiftshader', '--ignore-gpu-blocklist'])
    pg = b.new_page(viewport={'width': 600, 'height': 400}); pg.add_init_script('window.FIX=1;window.PARK_NE=1;'); pg.goto('http://127.0.0.1:8877/varos-uj?c=HU&g=4'); pg.wait_for_function('window.READY===true', timeout=200000)
    d = pg.evaluate("""([X0,X1,Z0,Z1])=>{const V=VAROS,T=[];for(let z=Z0;z<Z1;z++){let r='';for(let x=X0;x<X1;x++)r+=V.uttest(x+.5,z+.5)&&V.tilos(x+.5,z+.5)?'=':V.tilos(x+.5,z+.5)?'#':!V.inPoly0([x+.5,z+.5],V.BIG)?'~':'.';T.push(r)}const W=V.G.walk;return {T,h:V.houses.map(h=>[h.x,h.z,h.w,h.d,h.rot,h.k]),l:V.landmarkGroups.map(g=>{const b=g.userData.b,s=V.STYLE[b.nev]||{w:10,d:10};return [b.nev,b.p[0],b.p[1],s.w,s.d,b.rot]}),f:V.trees.map(t=>[t[0],t[1]]),n:W.nodes.map((q,i)=>[q[0],q[1],W.comp[i]===W.big?1:0]),lk:W.links.map(k=>[k.a,k.b,k.type]),jt:V.jatszoter&&V.jatszoter.p?V.jatszoter.p:null,eh:(V.extraHely||[]).map(e=>[e.nev,e.p[0],e.p[1]])}}""", [X0, X1, Z0, Z1]); b.close()
H, W = Z1 - Z0, X1 - X0; T = np.array([list(r) for r in d['T']]); ut = T == '='; jarda = T == '#'; viz = T == '~'; gz, gx = np.mgrid[0:H, 0:W]; PX, PZ = gx + X0 + .5, gz + Z0 + .5
def tegla(x, z, w, dd, r, m=0): c, s = math.cos(r), math.sin(r); dx, dz = PX - x, PZ - z; return (np.abs(dx * c - dz * s) < w / 2 + m) & (np.abs(dx * s + dz * c) < dd / 2 + m)
haz = np.zeros((H, W), bool); hatul = np.zeros((H, W), bool)
for x, z, w, dd, r, k in d['h']: haz |= tegla(x, z, w, dd, r)
for n, x, z, w, dd, r in d['l']:
    if n == 'Állatkert': x, z, w, dd = x - 8 * math.sin(r), z - 8 * math.cos(r), 58, 48
    haz |= tegla(x, z, w, dd, r, 2 if n not in ('Tűzoltóság', 'Kórház') else 6)
for n, x, z in d['eh']: haz |= np.hypot(PX - x, PZ - z) < 26
Dh, Dt = nd.distance_transform_edt(~haz), nd.distance_transform_edt(~(ut | jarda | viz)); mag = (Dh > 6.2) & (Dt > 5.5); mag = nd.binary_opening(mag, iterations=5); lab, n = nd.label(mag); PARK = []
FAK = np.array(d['f']); N = np.array(d['n']); tip = {}
for a, b_, t in d['lk']: tip.setdefault(a, set()).add(t); tip.setdefault(b_, set()).add(t)
jo = [i for i in range(len(N)) if N[i, 2] and tip.get(i, set()) & {'jarda'} and 'zebra' not in tip.get(i, set())]
r3 = lambda P: [[round(float(x), 2), round(float(z), 2)] for x, z in P]
def simit(P, zart, m=3):
    P = np.array(P, float)
    for _ in range(m):
        Q = P.copy(); Q[1:-1] = (P[:-2] + 2 * P[1:-1] + P[2:]) / 4
        if zart: Q[0] = (P[-1] + 2 * P[0] + P[1]) / 4; Q[-1] = (P[-2] + 2 * P[-1] + P[0]) / 4
        P = Q
    return P
def mintav(P, l, zart=False):
    P = np.array(P); P = np.vstack([P, P[:1]]) if zart else P; s = np.r_[0, np.cumsum(np.hypot(*np.diff(P, axis=0).T))]; k = max(2, int(round(s[-1] / l))); u = np.linspace(0, s[-1], k + 1); q = np.c_[np.interp(u, s, P[:, 0]), np.interp(u, s, P[:, 1])]; return q[:-1] if zart else q
koltseg = np.where(ut | haz | viz | (Dh < 1.5), np.inf, 1 + 3.5 * np.exp(-np.maximum(0, Dh - 1.5) / 1.4) + .4 * jarda)
for i in range(1, n + 1):
    M = lab == i; ter = int(M.sum()); zz, xx = np.nonzero(M)
    if ter < 260 or ter > 15000 or xx.min() < 60 or xx.max() > 860 or zz.min() < 100 or zz.max() > 690: continue
    D = nd.distance_transform_edt(np.pad(M, 1))[1:-1, 1:-1]; mx = D.max(); cz, cx = np.unravel_index(D.argmax(), D.shape); C = (cx + X0 + .5, cz + Z0 + .5)
    if mx < 6: continue
    be = min(4.6, mx * .42); hk = max(measure.find_contours(nd.gaussian_filter(D, 1.5), be), key=len)[:, ::-1] + [X0 + .5, Z0 + .5]; hk = simit(mintav(hk, 1.0, True), True, 40); R = min(6.4, max(3.2, mx * .34))
    hur = mintav(hk, 6.0, True)
    # bejáratok: a járda pontjaitól a hurokig a legolcsóbb út a házak között
    m = np.where(M, 1.0, koltseg); G = graph.MCP_Geometric(m); gy = [(int(z - Z0), int(x - X0)) for x, z in hur]; ossz, _ = G.find_costs(gy); jel = sorted((ossz[int(N[k, 1] - Z0), int(N[k, 0] - X0)], k) for k in jo if X0 < N[k, 0] < X1 - 1 and Z0 < N[k, 1] < Z1 - 1 and np.isfinite(ossz[int(N[k, 1] - Z0), int(N[k, 0] - X0)])); BE = []; irany = []
    for c, k in jel:
        if c > 95 or len(BE) >= (4 if ter > 2500 else 3): break
        a = math.atan2(N[k, 1] - C[1], N[k, 0] - C[0])
        if any(abs(math.atan2(math.sin(a - q), math.cos(a - q))) < (1.05 if ter > 2500 else 1.5) for q in irany): continue
        P = [(x + X0 + .5, z + Z0 + .5) for z, x in G.traceback((int(N[k, 1] - Z0), int(N[k, 0] - X0)))][::-1]; P[0] = (N[k, 0], N[k, 1]); P = simit(P, False, 14) if len(P) > 4 else np.array(P); h = int(np.hypot(*(hur - P[-1]).T).argmin()); P = np.vstack([P[:-1], hur[h]]) if len(P) > 2 else np.array([P[0], hur[h]]); BE.append({'n': int(k), 'h': h, 'P': r3(mintav(P, 5.0))}); irany.append(a)
    if not BE: print('nincs bejárat', C, ter); continue
    # küllők: a tértől a hurokhoz, a bejáratok felé
    KU = sorted({b['h'] for b in BE} | ({(BE[0]['h'] + len(hur) // 2) % len(hur)} if len(BE) < 2 else set())); utak = [np.vstack([hk, hk[:1]])] + [np.array(b['P']) for b in BE] + [np.array([C, hur[h]]) for h in KU]; pt = np.vstack([mintav(u, .7) for u in utak]); tav = lambda x, z: float(np.hypot(pt[:, 0] - x, pt[:, 1] - z).min())
    rs = np.random.RandomState(i * 7 + 1); f = lambda x, z, A: A[min(H - 1, max(0, int(z - Z0))), min(W - 1, max(0, int(x - X0)))]
    # külön zóna: a legnagyobb szabad kör a parkon belül, ami nem ér ösvényhez
    ZO = []; foglalt = []
    U = np.ones((H, W), bool); U[(pt[:, 1] - Z0).astype(int), (pt[:, 0] - X0).astype(int)] = False; Dp = np.minimum(nd.distance_transform_edt(U) - 1.6, D + 1.5); Dp[np.hypot(PX - C[0], PZ - C[1]) < R + 1] = 0; Dp[~M] = 0
    for q in range(4 if ter > 5000 else 2 if ter > 1800 else 1):
        z, x = np.unravel_index(Dp.argmax(), Dp.shape); r = float(min(8.5, Dp[z, x]))
        if r < 3.6: break
        x, z = x + X0 + .5, z + Z0 + .5; j = int(np.hypot(pt[:, 0] - x, pt[:, 1] - z).argmin()); ZO.append([round(x, 1), round(z, 1), round(r, 1), round(math.atan2(pt[j, 0] - x, pt[j, 1] - z), 3)]); foglalt.append((x, z, r + .6)); Dp[np.hypot(PX - x, PZ - z) < r + 9] = 0
    sz = lambda x, z, r: all(math.hypot(x - a, z - b_) > q + r for a, b_, q in foglalt) and math.hypot(x - C[0], z - C[1]) > R + r
    PAD, LA, FA, BO = [], [], [], []; L = mintav(hk, 1.0, True); m = len(L); k = 5
    while k < m - 4:
        a, b_ = L[k], L[(k + 1) % m]; t = (b_ - a) / (np.hypot(*(b_ - a)) + 1e-9); o = np.array([t[1], -t[0]]); q = a + o * 2.3
        if f(*(a + o * 3), D) > f(*(a - o * 3), D): o = -o; q = a + o * 2.3
        if tav(*q) > 1.9 and f(*q, Dh) > 3.5 and sz(q[0], q[1], .8): PAD.append([round(float(q[0]), 2), round(float(q[1]), 2), round(math.atan2(-o[0], -o[1]), 3)]); e = a + t * 2.4 + o * 1.9; LA.append(r3([e])[0]); k += 17
        else: k += 2
    for q in PAD: foglalt.append((q[0], q[1], 1.4))
    Dm = nd.distance_transform_edt(~M); regi = [q for q in FAK if -1 < q[0] - X0 < W and -1 < q[1] - Z0 < H and f(q[0], q[1], Dm) < 12]; rossz = [q for q in regi if tav(*q) < 2.2 or not sz(q[0], q[1], .5)]; VAN = [tuple(q) for q in regi if not any(q is u for u in rossz)]
    B2 = nd.binary_dilation(M, iterations=4) & (Dh > 4.6) & (Dt > 2.5); cand = np.argwhere(B2); rs.shuffle(cand)
    for z, x in cand[:6000]:
        x, z = x + X0 + rs.rand(), z + Z0 + rs.rand()
        if len(FA) > ter / 125 + 4: break
        if tav(x, z) < 2.7 or not sz(x, z, 1.2) or any(math.hypot(x - a, z - b_) < 7.4 for a, b_ in VAN): continue
        VAN.append((x, z)); FA.append(r3([(x, z)])[0])
    for z, x in cand[::-1][:5000]:
        x, z = x + X0 + rs.rand(), z + Z0 + rs.rand(); t = tav(x, z)
        if len(BO) > ter / 45 + 8: break
        if not 1.75 < t < 2.6 or not sz(x, z, .5) or any(math.hypot(x - a, z - b_) < 2.1 for a, b_ in VAN) or any(math.hypot(x - a, z - b_) < 1.7 for a, b_ in BO): continue
        BO.append(r3([(x, z)])[0])
    PARK.append({'c': r3([C])[0], 'kis': 1 if ter < 1100 else 0, 'R': round(R, 2), 'ter': ter, 'h': r3(hur), 'be': BE, 'ku': KU, 'zo': ZO, 'pad': PAD, 'la': LA, 'fa': FA, 'bo': BO, 'ki': r3(rossz)}); print(f"park {len(PARK)}: ({C[0]:.0f},{C[1]:.0f}) {ter} m², R {R:.1f}, bejárat {len(BE)}, zóna {len(ZO)}, pad {len(PAD)}, fa +{len(FA)} -{len(rossz)}, bokor {len(BO)}")
open('/tmp/sz/web/uj/park_adat.js', 'w').write('/* TutorIA Island – lakóparkok a házak között (készíti: eszkozok/varos_teszt/park.py; ha az utak vagy a házak változnak, újra kell futtatni). */\nvar PARKOK = ' + json.dumps(PARK, separators=(',', ':')) + ';\n')
import os; print(os.path.getsize('/tmp/sz/web/uj/park_adat.js') // 1024, 'KB')
