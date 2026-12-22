# melyik objektum hány háromszög a bevezető adott jelenetében: python3 terheles.py jelenet arány [mod]
import json, time, sys
from playwright.sync_api import sync_playwright
import stub
srv = stub.indit(8796); N = int(sys.argv[1]); U = float(sys.argv[2]); mod = sys.argv[3] if len(sys.argv) > 3 else 'taxi'
with sync_playwright() as p:
    b = p.chromium.launch(executable_path='/usr/bin/google-chrome', args=['--use-angle=swiftshader', '--enable-unsafe-swiftshader', '--ignore-gpu-blocklist'])
    pg = b.new_page(viewport={'width': 480, 'height': 270}); e = []; pg.on('pageerror', lambda x: e.append(str(x)[:300]))
    pg.add_init_script('window.FIX=1;window.FIXM=1;localStorage.setItem("varosuj_kinezet_1",JSON.stringify({fajta:"fiu"}))'); pg.goto('http://127.0.0.1:8796/varos-uj?c=HU&g=4'); pg.wait_for_function('window.READY===true', timeout=150000); pg.evaluate('window.WARM && WARM(40)')
    r = pg.evaluate("""async a=>{const [N,U,mod]=a;window._bevMod=mod;const V=VAROS,R=V.renderer.render.bind(V.renderer),{THREE}=V;V.renderer.render=()=>{};V.bevezeto(true);const t0=performance.now();let i=0;
      while(performance.now()-t0<200000){i++;const h=V.bevHol||[0,0];if(h[0]===N&&h[1]>=U)break;if(V._bevRes&&V.belso.aktiv&&!window._bk){window._bk=1;V._bevRes();}if(V.helyette)V.helyette(.1,1000+i*50);await new Promise(r=>setTimeout(r,0));}
      const L=[];const lat=o=>{if(!o.visible)return;if(o.isMesh||o.isSprite){const g=o.geometry;let n=(g.index?g.index.count:g.attributes.position.count)/3;n*=o.isInstancedMesh?o.count:(g.isInstancedBufferGeometry?Math.min(g.instanceCount,1e6):1);let f='';let q=o;while(q&&!f){f=q.name||'';q=q.parent;}
        L.push([Math.round(n),o.isInstancedMesh?'inst '+o.count:(g.isInstancedBufferGeometry?'ibg '+g.instanceCount:''),o.castShadow?'arny':'',o.frustumCulled?'cull':'NEM',f,(o.material.color?'#'+o.material.color.getHexString():o.material.type)]);}o.children.forEach(lat);};lat(V.scene);L.sort((a,b)=>b[0]-a[0]);const arny=[];V.scene.traverse(o=>{if(o.isLight&&o.castShadow)arny.push([o.shadow.mapSize.x,o.shadow.camera.right,o.visible])});return {hol:V.bevHol,ossz:L.reduce((s,x)=>s+x[0],0),db:L.length,elso:L.slice(0,34),arny}}""", [N, U, mod])
    print(json.dumps(r['hol']), r['ossz'], r['db'], r['arny']); [print(x) for x in r['elso']]; print(e[:3]); b.close()
