# mi viszi a háromszögeket: python3 haro.py x z [mobil 1/0] 
import json, sys
from playwright.sync_api import sync_playwright
import stub
X, Z = float(sys.argv[1]), float(sys.argv[2]); M = (sys.argv[3] if len(sys.argv) > 3 else '1') == '1'; srv = stub.indit(8805)
with sync_playwright() as p:
    b = p.chromium.launch(executable_path='/usr/bin/google-chrome', args=['--use-angle=swiftshader', '--enable-unsafe-swiftshader', '--ignore-gpu-blocklist'])
    cx = b.new_context(viewport={'width': 393, 'height': 780}, device_scale_factor=1, is_mobile=True, has_touch=True) if M else b.new_context(viewport={'width': 1280, 'height': 720}); pg = cx.new_page()
    pg.add_init_script("window.FIX=1;window.FIXM=1;" + ("window.MOBTESZT=1;" if M else ''))
    pg.goto('http://127.0.0.1:8805/varos-uj?c=HU&g=4&f=lany', timeout=180000); pg.wait_for_function('window.READY===true', timeout=180000)
    r = pg.evaluate("""([x,z])=>{const V=VAROS,T=V.THREE;document.querySelectorAll('.vj-p').forEach(x=>x.remove());window.setIdo(11.5);window.walkMode();let b=0,bd=1e9;V.G.walk.nodes.forEach((n,i)=>{const d=Math.hypot(n[0]-x,n[1]-z);if(d<bd){bd=d;b=i;}});V.jatek.tedd(b);const R=V.renderer.render.bind(V.renderer);V.renderer.render=()=>{};for(let i=0;i<20;i++)window.LEPKOCKA(1/30,1000+i*33);V.lodFriss&&V.lodFriss();V.nagyFriss&&V.nagyFriss();window.LEPKOCKA(1/30,2000);V.renderer.render=R;
    const o={};const tag=(g,fn)=>{};const orig=V.renderer.renderBufferDirect;V.renderer.renderBufferDirect=function(cam,sc,g,mat,ob,gr){const n=(g.index?g.index.count:g.getAttribute('position').count)/3,c=ob.isInstancedMesh?ob.count:1,dr=gr?gr.count/3:Math.min(n,(g.drawRange.count===Infinity?1e12:g.drawRange.count)/3);const k=(mat.isMeshDepthMaterial||mat.type==='MeshDepthMaterial'?'ÁRNYÉK ':'')+(ob.name||ob.userData.nev||(ob.isInstancedMesh?'inst':'mesh')+' '+(mat.name||'')+' '+Math.round(n))+(ob.isInstancedMesh?' ×'+c:'');const q=o[k]=o[k]||[0,0];q[0]+=dr*c;q[1]++;return orig.apply(this,arguments)};V.renderer.shadowMap.needsUpdate=true;window.LEPKOCKA(1/30,2040);const t=V.renderer.info.render;return [t.triangles,t.calls,Object.entries(o).sort((a,b)=>b[1][0]-a[1][0]).slice(0,36).map(([k,v])=>[k,Math.round(v[0]),v[1]].join('  '))]}""", [X, Z])
    print(r[0], r[1]); print('\n'.join(r[2])); b.close()
