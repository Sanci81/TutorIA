p = '/tmp/sz/web/uj/ember.js'; s = open(p).read()
def cs(a, b, n=1):
    global s
    assert s.count(a) == n, (s.count(a), a[:90]); s = s.replace(a, b)
# --- csúcsok: idős arc, egyéni arcvonások, enyhébben nyitott szemek
cs("          attribute vec3 d0, d1, d2;", "          attribute vec4 d0, d1, d2; // a negyedik elemek együtt: az idős arc elmozdulása")
cs("flat varying float vReg; varying vec3 vLoc, vUQ;\n        #ifdef ARC", "flat varying float vReg, vIdos; varying vec3 vLoc, vUQ;\n        #ifdef ARC")
cs("vec3 pp = position; vReg = fa.x;", "vec3 pp = position; { vec3 hc = vec3(floor(szA.w / 65536.), floor(mod(szA.w / 256., 256.)), mod(szA.w, 256.)) / 255.; vIdos = step(max(hc.r, max(hc.g, hc.b)) - min(hc.r, min(hc.g, hc.b)), .06) * step(.5, hc.g) * (1. - uGyV); } vReg = fa.x;")
cs("if (fa.x > 31.5) pp += d1 * .03175 * uSapka; else {", "if (fa.x > 31.5) pp += d1.xyz * .03175 * uSapka; else {")
cs("pp += (d0 * max(max(pis, uArc.w), .15 * uGyV) + d1 * uArc.x + d2 * uArc.y) * .03175; }", """pp += (d0.xyz * max(max(pis, uArc.w), mix(.09, .22, max(uGyV, vIdos)) + .07 * fract(mg * 4.1)) + d1.xyz * uArc.x + d2.xyz * uArc.y + vec3(d0.w, d1.w, d2.w) * vIdos * (.85 + .3 * fract(mg * 9.7))) * .03175;
            // egyéni arcvonások: áll, archossz, orr – a szem környéke változatlan, így minden a helyén marad
            if (fa.x < 4.5 && fa.x > 1.5 || fa.x > 10.5 && fa.x < 11.5) { vec3 n3 = (pp - uSzem * vec3(0., 1., 1.)) / uSzem.x; vec4 hv = fract(mg * vec4(17.3, 29.7, 41.9, 53.3)) * 2. - 1.; float el = smoothstep(-2.6, -.6, n3.z) * smoothstep(-4.3, -3.2, n3.y); pp.x *= 1. + .07 * hv.x * smoothstep(-.3, -2.2, n3.y) * el; pp.y -= uSzem.x * .10 * hv.y * smoothstep(-1., -2.3, n3.y) * el; float o2 = exp(-n3.x * n3.x * 5.) * exp(-pow(n3.y + 1.1, 2.) * 4.) * smoothstep(-.1, .5, n3.z); pp.z += uSzem.x * .15 * hv.z * o2; pp.y += uSzem.x * .08 * hv.w * o2; pp.x *= 1. + .13 * hv.w * o2; } }""")
# --- képpontok: orrlyuk, ráncok, puhább hajfény
cs("const FRAG = `uniform vec3 uSzem, uFej;", "const FRAG = `uniform vec3 uSzem, uFej, uOrr; flat varying float vIdos;")
cs("    // a szövet gyűrődései: magasságkép", """    // az arc finom domborzata: mosolyvonal, szemalja, homlok, szarkaláb (fiatalon alig, idősen jól látszik)
    float ranc(vec3 p) { float x = abs(p.x) / uSzem.x, y = (p.y - uSzem.y) / uSzem.x, h = 0., t = clamp((-1.0 - y) / 1.05, 0., 1.), e = max(vIdos, .0), f = mix(.30, .08, uGy);
      float d = (x - .50 - .55 * pow(t, .85)) / .085; h -= mix(.0011 * f, .0019, e) * exp(-d * d) * smoothstep(0., .22, t) * smoothstep(1., .72, t);
      d = (length(vec2((x - 1.02) * .92, y + .04)) - .60) / .075; h -= mix(.0007 * f, .0011, e) * exp(-d * d) * smoothstep(-.18, -.36, y);
      if (e > .5) { float v = y * 3.1 + .28 * x * x + .5 * sin(p.x * 60.) * .3; h -= .0009 * pow(.5 + .5 * cos(6.283 * v), 5.) * smoothstep(.95, 1.25, y) * smoothstep(2.25, 1.9, y) * smoothstep(1.7, 1.1, x); vec2 q = vec2(x - 1.60, y - .02); float r = length(q); h -= .0009 * pow(.5 + .5 * cos(atan(q.y, q.x) * 8.), 4.) * smoothstep(.06, .20, r) * smoothstep(.80, .35, r) * smoothstep(-.02, .08, q.x); d = (x - .92 - .16 * smoothstep(-2.0, -2.6, y)) / .07; h -= .0010 * exp(-d * d) * smoothstep(-1.92, -2.05, y) * smoothstep(-2.7, -2.4, y); }
      return h; }
    // a szövet gyűrődései: magasságkép""")
cs("else if (rg < 2.5) { sz = c2; float ln = dot(c2, vec3(.33));", """else if (rg < 2.5) { sz = c2; float ln = dot(c2, vec3(.33));
      #ifdef ARC
        if (vLoc.z > uFej.z && vLoc.y > uSzem.y - uSzem.x * 3.) { vec2 no = vec2(abs(vLoc.x) - uOrr.x, vLoc.y - uOrr.y) / (uSzem.x * vec2(.135, .085)); sz *= mix(vec3(1.), vec3(.34, .19, .16), .80 * smoothstep(1.25, .25, dot(no, no)) * step(uOrr.z - uSzem.x * .30, vLoc.z)); float rr = ranc(vLoc); sz *= mix(vec3(1.), vec3(.60, .42, .38), clamp(-rr * 230., 0., .46)); sz *= mix(vec3(1.), vec3(.985, .955, .94) * (.95 + .10 * zaj(vLoc.xy * 95. + 7.)), vIdos * .9); }
      #endif""")
cs("normal = dudor(-vViewPosition, normal, redo(vLoc, rg) * k * 1.5, faceDirection); }\n        #endif`)", """normal = dudor(-vViewPosition, normal, redo(vLoc, rg) * k * 1.5, faceDirection); }
          #ifdef ARC
            if (rg > 1.5 && rg < 2.5 && vLoc.z > uFej.z && vLoc.y > uSzem.y - uSzem.x * 3.) { float k2 = smoothstep(3.6, 1.4, length(vViewPosition)); if (k2 > .01) normal = dudor(-vViewPosition, normal, ranc(vLoc) * k2, faceDirection); }
          #endif
        #endif`)""")
cs("vec3 tx = dFdx(-vViewPosition) * dFdy(QQ) - dFdy(-vViewPosition) * dFdx(QQ); float tl = length(tx); vec3 kx = tl > 1e-9 ? normalize(cross(normal, tx)) : vec3(0., 1., 0.); vec3 hv = normalize(ld + vd); float th = dot(kx, hv) + .16 * hajSt + .09 * (hajS - .5) - .05,", "vec3 le = (viewMatrix * vec4(0., -1., 0., 0.)).xyz + vd * .30, kx = le - normal * dot(normal, le); kx /= max(length(kx), .05); /* a szál iránya: a felületen lefelé (sima, nem szemcsézik) */ vec3 hv = normalize(ld + vd); float th = dot(kx, hv) + .13 * hajSt + .07 * (hajS - .5) - .05,")
cs("uSzr: {value: F.d.szr},", "uSzr: {value: F.d.szr}, uOrr: {value: F.orr},")
cs("'ember5' + L", "'ember6' + L"); cs("d0', BA", "d0', BA", 0) if False else None
# az orrlyuk helye a hálóból
cs("FAJTA[k] = {g, kieg,", "const orr = (() => { const P2 = g[0].attributes.position.array, N2 = g[0].attributes.normal.array, F2 = g[0].attributes.fa.array, sx = Math.abs(d.szem[0][0]), ey = d.szem[0][1]; let tz = -9, ty = 0; for (let i = 0; i < P2.length / 3; i++) if (F2[i * 4] === 2 && Math.abs(P2[i * 3]) < .25 * sx && P2[i * 3 + 1] < ey - .4 * sx && P2[i * 3 + 1] > ey - 1.8 * sx && P2[i * 3 + 2] > tz) { tz = P2[i * 3 + 2]; ty = P2[i * 3 + 1]; } let a = [0, 0, 0], m = 0; for (let i = 0; i < P2.length / 3; i++) { const x = Math.abs(P2[i * 3]), y = P2[i * 3 + 1], z = P2[i * 3 + 2]; if (F2[i * 4] === 2 && x > .10 * sx && x < .42 * sx && Math.abs(y - ty) < .55 * sx && z > tz - .55 * sx && N2[i * 4 + 1] < -76) { a = [a[0] + x, a[1] + y, a[2] + z]; m++; } } return m ? V(a[0] / m, a[1] / m, a[2] / m) : V(.24 * sx, ty - .25 * sx, tz - .3 * sx); })(); FAJTA[k] = {g, kieg, orr,")
# az arc állandó: a színekből számolt szám, nem véletlen (különben minden belépéskor más arca lenne)
cs("fuggo = [], kezben = [], mg = Math.random(),", "fuggo = [], kezben = [], mg = o.mg === undefined ? (vr0([o.felso, o.also, o.bor, o.haj, o.cipo].map(szin)) * 3.77 + o.fajta.length * .137) % 1 : o.mg,")
open(p, 'w').write(s)
