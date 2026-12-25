# ÁLLATOK: átmennek-e egymáson? python3 zooproba.py [mp]  – 15 perc állatkert gyorsítva; két kör/állat, az átfedést méri
import sys, json
from playwright.sync_api import sync_playwright
import stub
srv = stub.indit(8957); MP = int(sys.argv[1]) if len(sys.argv) > 1 else 900
with sync_playwright() as p:
    b = p.chromium.launch(executable_path='/usr/bin/google-chrome', args=['--use-angle=swiftshader', '--enable-unsafe-swiftshader', '--ignore-gpu-blocklist']); pg = b.new_page(viewport={'width': 320, 'height': 200}); pg.on('pageerror', lambda x: print('HIBA', str(x)[:300])); pg.add_init_script('window.FIX=1;'); pg.goto('http://127.0.0.1:8957/varos-uj?c=HU&g=4'); pg.wait_for_function('window.READY===true', timeout=200000)
    r = pg.evaluate("""async mp=>{const V=VAROS,b=V.jatek.EPID.allatkert;V.jatek.zar();V.jatek.tedd(b.node);await V.belso.nyit('allatkert',b);for(let i=0;i<40&&!window.ALLATOK;i++)await new Promise(r=>setTimeout(r,250));const A=window.ALLATOK;if(!A)return 'nincs ALLATOK';V.renderer.render=()=>{};const O={},off={},all={},fj={};let u=0;const M=V.belso.terem.mozog||V.belso.terem.mozgas;
      const K=(a)=>{const r=a.sug*.55,s=Math.sin(a.g.rotation.y),c=Math.cos(a.g.rotation.y),p=a.g.position;return [[p.x+s*r,p.z+c*r,r],[p.x-s*r,p.z-c*r,r]]};const nv=a=>a.nev+A.indexOf(a);let L=[];
      for(let t=0;t<mp;t+=.1){V.belso.kep(.1,t*1000);for(let i=0;i<A.length;i++){const a=A[i];if(!a.sug||a.sug<.5)continue;if(a.off)off[nv(a)]=Math.max(off[nv(a)]||0,Math.hypot(...a.off));if(a.elott)all[nv(a)]=(all[nv(a)]||0)+.1;for(let j=0;j<i;j++){const c=A[j];if(!c.sug||c.sug<.5||Math.abs(a.g.position.y-c.g.position.y)>.6)continue;if(!a.jaro&&!c.jaro)continue;let m=0;for(const k of K(a))for(const l of K(c))m=Math.max(m,k[2]+l[2]-Math.hypot(k[0]-l[0],k[1]-l[1]));if(m>.05){const h=nv(a)+'/'+nv(c);O[h]=O[h]||[0,0];O[h][0]=+(O[h][0]+.1).toFixed(1);O[h][1]=Math.max(O[h][1],+m.toFixed(2));}}}}
      return [A.filter(a=>a.jaro).length,O,Object.fromEntries(Object.entries(off).map(([k,v])=>[k,+v.toFixed(2)])),Object.fromEntries(Object.entries(all).map(([k,v])=>[k,Math.round(v)]))]}""", MP)
    print(json.dumps(r, ensure_ascii=False, indent=0) if not isinstance(r, str) else r); b.close()
