# „KÉRDEZZ BÁTRAN” – a harmadik reklámfilm jelenetei (2026-12-25): python3 film3.py kep nap:0,.5,1 …  |  python3 film3.py vesz nap ovar …
import film_vesz as F, runpy, sys
KZ = "const kz=(x,z)=>{let b=0,bd=1e9;V.G.walk.nodes.forEach((n,i)=>{const d=Math.hypot(n[0]-x,n[1]-z);if(d<bd){bd=d;b=i;}});W.tedd(b);};const nep=n=>{for(let i=0;i<(n||1300);i++)V.F.step(.1);};window.REJT=1;"
F.J.update({
 'nap': (6.0, 17.72, None, KZ + "kz(190,520);", "u=>{const e=u*(1.6-.6*u);const x=203-26*e,z=524-23*e,y=.95+.75*e;return [x,y,z, x-50,y+7.2,z+33]}"),
 'ovar': (5.6, 18.35, None, KZ + "kz(341,237);nep();window.FOV=60;", "u=>[359.5-6.5*u,1.7+.35*u,213.4+4.2*u, 322-3*u,4.8,240.5]"),
 'oro': (5.0, 11, 'allatkert', '', "u=>{const L=window.ALLATOK.find(q=>q.nev==='oroszlan').g,T=V.THREE;let r=L;while(r.parent)r=r.parent;r.traverse(o=>{if(o.isSprite){o.material.opacity=0;o.visible=false;}});L.updateMatrixWorld(true);let fej=null;const p=L.localToWorld(new T.Vector3(0,1.02,.86)),f=L.localToWorld(new T.Vector3(0,1.02,1.86)).sub(p).normalize(),s=window._f||(window._f=[p.x,p.y,p.z,f.x,f.z]);const m=.10;s[0]+=(p.x-s[0])*m;s[1]+=(p.y-s[1])*m;s[2]+=(p.z-s[2])*m;s[3]+=(f.x-s[3])*.04;s[4]+=(f.z-s[4])*.04;const d=2.7-1.1*u,o=1.15-.75*u;return [s[0]+s[3]*d+s[4]*o,s[1]+.18,s[2]+s[4]*d-s[3]*o, s[0],s[1]+.06,s[2]]}"),
 'pek': (5.0, 11, 'pekseg', '', "u=>[-1.05+1.9*u,1.42-.12*u,.05-.18*u, -.55+1.9*u,.74+.05*u,-1.5]"),
 'veg': (7.0, 20.6, None, KZ + "kz(341,237);nep();window.FOV=60;", "u=>{const e=u*u*(3-2*u);return [349-4*e,6.5+42*e,232+40*e, 330-14*e,11+38*e,190-60*e]}"),
 'mezo': (2.0, 9.5, None, KZ + "kz(341,237);V.fuKi=0;", "u=>[1640+90*u,120-14*u,470-50*u, 1800,0,250]"),
 'lab': (2.0, 11, 'labor', '', "u=>(((V.belso.terem||{}).pont||[]).forEach(q=>{if(q.s&&q.s.material)q.s.material.opacity=0}),[4.0+.7*u,1.42,3.15, 4.5+.25*u,1.02,1.8])"),
 'zold': (2.0, 11, 'szuper', '', "u=>[8.6+.9*u,1.55,3.5, 9.5+.5*u,.62,1.7]"),
 'csill': (2.0, 22.4, None, KZ + "kz(341,237);", "u=>[300,14,470, 340+6*u,34,330]"),
 'trexA': (2.0, 11, 'muzeum', '', "u=>{((V.belso.terem||{}).pont||[]).forEach(q=>{if(q.s&&q.s.material)q.s.material.opacity=0});V.belso.gyerek&&V.belso.gyerek.g&&(V.belso.gyerek.g.visible=false);return [2.0-.5*u,1.35,-1.6-.4*u, .2,2.2,-4.6]}"),
 'trexB': (2.0, 11, 'muzeum', '', "u=>{((V.belso.terem||{}).pont||[]).forEach(q=>{if(q.s&&q.s.material)q.s.material.opacity=0});V.belso.gyerek&&V.belso.gyerek.g&&(V.belso.gyerek.g.visible=false);return [1.6-.4*u,.95,-2.6, -1.2,2.5,-4.8]}"),
 'trexC': (2.0, 11, 'muzeum', '', "u=>{((V.belso.terem||{}).pont||[]).forEach(q=>{if(q.s&&q.s.material)q.s.material.opacity=0});V.belso.gyerek&&V.belso.gyerek.g&&(V.belso.gyerek.g.visible=false);return [-5.2+.5*u,1.3,-.8-.3*u, -2.2,1.9,-4.6]}"),
 'hull': (2.0, 11, None, KZ + "kz(190,520);", "u=>[176-3*u,1.1,508-2*u, 120,2.2,520]"),
})
if __name__ == '__main__':
    src = open('/tmp/sz/film_vesz.py', encoding='utf-8').read().split("if __name__ == '__main__':")[1]
    exec(compile('if True:' + src, 'film3', 'exec'), F.__dict__)
