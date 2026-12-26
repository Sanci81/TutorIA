# modell.js: festett arctextura (elol + oldal), uj sorény; modell_adat2.js: uj hálók + képek
import base64, subprocess, re, json
P='/tmp/sz/web/uj/modell.js'; import shutil, os
if not os.path.exists('/tmp/w/oro3/modell_elott3.js'): shutil.copy(P,'/tmp/w/oro3/modell_elott3.js')
s=open('/tmp/w/oro3/modell_elott3.js',encoding='utf-8').read()
i=s.index("  const OROSZ = nev => `"); j=s.index("  // ---------- MINDEN MÁS ÁLLAT ARCA:")
s=s[:i]+r'''  // 12-26: az arc szálanként festett képből jön (elöl- és oldalnézet, eszkozok/varos_teszt/modell/allat/festes.py – saját rajz), a szem és az orr nedvesen csillog
  const arcKep = {}, arcVar = {}, arcTx = k => arcKep[k] || (arcKep[k] = (() => { const a = new THREE.DataTexture(new Uint8Array([203, 146, 84, 255]), 1, 1); a.colorSpace = THREE.SRGBColorSpace; a.needsUpdate = true; const h = {value: a}, D2 = window.MODELL_KEP && window.MODELL_KEP[k]; if (D2) arcVar[k] = new Promise(kesz => { const i = new Image(); i.onload = () => { const t = new THREE.Texture(i); t.colorSpace = THREE.SRGBColorSpace; t.anisotropy = 8; t.needsUpdate = true; h.value = t; kesz(); }; i.onerror = kesz; i.src = D2; }); return h; })());
  window.ARC_ELO = () => { for (const k in window.MODELL_KEP || {}) arcTx(k); return Promise.all(Object.values(arcVar)); };   // az állatkert ezt megvárja, így sosem villan fel festetlen fej
  const OROSZ = nev => `vec3 q = (p - ${FEJ_H}) / ${FEJ_S[nev].toFixed(3)}, a = vec3(abs(q.x), q.yz); if (q.z > -.135 && q.y > -.215 && p.z > .55 && p.y > .88) { vec3 C0 = diffuseColor.rgb, F1 = texture2D(uAF, vec2(q.x + .20, q.y + .215) / .40).rgb, F2 = texture2D(uAS, vec2((q.z + .12) / .42, (q.y + .215) / .40)).rgb; float wf = smoothstep(.28, .62, vRn.z); float sm_ = max(step(.24, q.z), 0.); wf = max(wf, sm_); wf *= 1. - smoothstep(.215, .195, q.z) * smoothstep(.056, .050, a.x) * smoothstep(-.016, -.022, q.y) * smoothstep(-.086, -.078, q.y);
      vec3 K_ = mix(F2, F1, wf); float sz_ = smoothstep(-.135, -.05, q.z) * smoothstep(-.215, -.17, q.y); diffuseColor.rgb = mix(C0, K_, sz_); float hat = smoothstep(-.30, -.60, vRn.z) * smoothstep(.06, .08, a.x) * smoothstep(.110, .135, q.y); diffuseColor.rgb = mix(diffuseColor.rgb, vec3(.030, .018, .012), hat);
      float szm = smoothstep(.0006, -.0012, max(length((a.xy - vec2(.0632, .0385)) * vec2(.55, 1.)) - .0118, .06 - q.z)); float t_ = (-.0265 - q.y) / .048, w_ = .044 * clamp(1. - max(0., t_ - .22) / .80, 0., 1.); float or_ = smoothstep(.002, -.002, a.x - w_) * step(-.02, t_) * step(t_, 1.03) * step(.20, q.z); gV = max(gV, max(szm, or_ * .55)); gPu = max(gPu, smoothstep(.12, .20, q.z)); } `;
'''+s[j:]
# a kepek bekotese uniformkent: a reszlet() onBeforeCompile-janak elejen
a="m.onBeforeCompile = s => { if (elo) elo(s); s.vertexShader = s.vertexShader.replace('#include <common>', '#include <common>\\nvarying vec3 vRe, vRn;')"; assert s.count(a)==1,s.count(a)
s=s.replace(a,"m.onBeforeCompile = s => { if (elo) elo(s); if (FEJ_S[nev]) { s.uniforms.uAF = arcTx(nev + '_f'); s.uniforms.uAS = arcTx(nev + '_o'); } s.vertexShader = s.vertexShader.replace('#include <common>', '#include <common>\\nvarying vec3 vRe, vRn;')")
a="s.fragmentShader = s.fragmentShader.replace('#include <common>', '#include <common>' + DF + CK)"; assert s.count(a)==1,s.count(a)
s=s.replace(a,"s.fragmentShader = s.fragmentShader.replace('#include <common>', '#include <common>' + (FEJ_S[nev] ? '\\nuniform sampler2D uAF, uAS;' : '') + DF + CK)")
S3=open('/tmp/w/oro3/soreny3.js',encoding='utf-8').read() if os.path.exists('/tmp/w/oro3/soreny3.js') else None
if S3: i=s.index("  // ---------- SÖRÉNY (12-26)"); j=s.index("    const m = new THREE.Mesh(sorG, sorM);"); s=s[:i]+S3+s[j:]
# bunda: a szem/orr kihagyasa az uj helyen
i=s.index("      float F = mix(.0150, .0034"); j=s.index("return mix(L, F, fej); }`;",i)
s=s[:i]+r'''      float F = mix(.0140, .0024, smoothstep(.0, .15, q.z)); F *= mix(1., .12, smoothstep(-.040, -.062, q.y) * smoothstep(-.122, -.112, q.y) * smoothstep(.13, .18, q.z)); F = mix(F, HIM_, smoothstep(-.122, -.160, q.y) * smoothstep(.03, .12, q.z) * smoothstep(.075, .045, ax)); F = mix(F, .030, smoothstep(.075, .125, ax) * smoothstep(.09, -.02, q.z)); F *= smoothstep(.0215, .0290, length((vec2(ax, q.y) - vec2(.0632, .0375)) * vec2(.72, 1.)) + 9. * step(q.z, .05)) * smoothstep(.040, .058, length((q - vec3(0., -.044, .262)) * vec3(.9, 1., 1.))); F *= mix(1., .25, smoothstep(.007, .002, abs(q.y - (ax < .034 ? mix(-.1055, -.1215, ax / .034) : mix(-.1215, -.112, (ax - .034) / .056)))) * step(.10, q.z) * step(ax, .09)); if (q.z > .06 && ax > .118 - .20 * max(0., q.z - .12)) F = 0.; if (q.z < .06 && q.z > -.02 && ax > .15) F = 0.; vec3 f2 = normalize(q - vec3(0., -.05, .30)); f2 = mix(f2, vec3(0., -1., .12), smoothstep(-.105, -.140, q.y)); fes = normalize(mix(normalize(fes), f2, fej)); '''.replace('HIM_',"${nev === 'oroszlan' ? '.062' : '.018'}")+s[j:]
open(P,'w',encoding='utf-8').write(s)
Z='/tmp/sz/web/uj/zoo_uj.js'; z=open(Z,encoding='utf-8').read(); a='s.onload = () => { V.nagyFriss && V.nagyFriss(); r(); };'
if a in z: z=z.replace(a,'s.onload = async () => { V.nagyFriss && V.nagyFriss(); if (window.ARC_ELO) await Promise.race([window.ARC_ELO(), new Promise(q => setTimeout(q, 4000))]); r(); };'); open(Z,'w',encoding='utf-8').write(z)
else: print('zoo_uj mar jo', 'ARC_ELO' in z)
subprocess.run("cp /tmp/w/oro3/cica2.json /tmp/sz/modell3/cica2.json && cd /tmp/w/oro3 && python3 pakol3.py",shell=True,check=True)
K={}
for n,f in (('oroszlan','him'),('noszteny','nosteny')):
    for a,b in (('f','elol'),('o','oldal')): K[n+'_'+a]='data:image/webp;base64,'+base64.b64encode(open(f'/tmp/w/oro3/{f}_{b}.webp','rb').read()).decode()
p='/tmp/sz/web/uj/modell_adat2.js'; t=open(p).read(); t=t.replace("window.MOD_FRISS && window.MOD_FRISS();","window.MODELL_KEP = "+json.dumps(K)+";\nwindow.MOD_FRISS && window.MOD_FRISS();"); open(p,'w').write(t); print('adat2 KB',len(t)//1024, 'modell.js',len(s))
