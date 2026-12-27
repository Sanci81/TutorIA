# REKLÁMFILM jelenetei a városból: python3 film_vesz.py kep legi:0,.5,1 seta:.5 …   (állóképek)   |   python3 film_vesz.py vesz legi seta …   (→ /tmp/sz2/film/<jelenet>.mp4)
import sys, time, base64, subprocess, os, io
from playwright.sync_api import sync_playwright
from PIL import Image
import stub
W, H, FPS = 1080, 1350, 30
KINT = "V.szemKam=()=>{const q=window.KAM(window.U);V.camera.position.set(q[0],q[1],q[2]);V.camera.lookAt(q[3],q[4],q[5]);if(V.camera.fov!==(window.FOV||55)){V.camera.fov=window.FOV||55;V.camera.updateProjectionMatrix();}V.camera.updateMatrixWorld();if(window.REJT)V.fig.visible=false;};window.KEPK=(dt,t)=>LEPKOCKA(dt,t);"
J = {'legi': (5.0, 10.8, None, 'const kz=(x,z)=>{let b=0,bd=1e9;V.G.walk.nodes.forEach((n,i)=>{const d=Math.hypot(n[0]-x,n[1]-z);if(d<bd){bd=d;b=i;}});W.tedd(b);};const nep=()=>{for(let i=0;i<1300;i++)V.F.step(.1);};kz(205,480);window.REJT=1;V.fuKi=0;', 'u=>{const e=u*u*(3-2*u);return [20+190*e,128-84*e,700-175*e, 380-30*e,0,400]}'), 'ter': (4.4, 10.8, None, 'const kz=(x,z)=>{let b=0,bd=1e9;V.G.walk.nodes.forEach((n,i)=>{const d=Math.hypot(n[0]-x,n[1]-z);if(d<bd){bd=d;b=i;}});W.tedd(b);};const nep=()=>{for(let i=0;i<1300;i++)V.F.step(.1);};kz(334,240);nep();window.REJT=1;', 'u=>[331.4+2.4*u,2.9-1.0*u,248.4-5.0*u, 341.4,2.2-.2*u,224]'), 'zene': (3.8, 10.8, None, 'const kz=(x,z)=>{let b=0,bd=1e9;V.G.walk.nodes.forEach((n,i)=>{const d=Math.hypot(n[0]-x,n[1]-z);if(d<bd){bd=d;b=i;}});W.tedd(b);};const nep=()=>{for(let i=0;i<1300;i++)V.F.step(.1);};kz(341,237);window.REJT=1;', 'u=>[342.2-.7*u,1.5,238.7-.8*u, 339.8,1.08,235.2]'), 'seta': (5.0, 10.8, None, 'const kz=(x,z)=>{let b=0,bd=1e9;V.G.walk.nodes.forEach((n,i)=>{const d=Math.hypot(n[0]-x,n[1]-z);if(d<bd){bd=d;b=i;}});W.tedd(b);};const nep=()=>{for(let i=0;i<1300;i++)V.F.step(.1);};W.tedd(W.EPID.templom.node);nep();V.cel=null;V.player.v=1.32;V.menjNode(W.EPID.piac.node);window.walkMode();for(let i=0;i<47;i++)HANG(.1,2000+i*100);window._p=[V.figP[0],V.figP[1]];window._k=null;', 'u=>{const f=V.figP,p=window._p;let dx=f[0]-p[0],dz=f[1]-p[1],l=Math.hypot(dx,dz);if(l>.01){const c=[dx/l,dz/l],k=window._k||c,m=.03;let a=[k[0]*(1-m)+c[0]*m,k[1]*(1-m)+c[1]*m];const q=Math.hypot(a[0],a[1]);window._k=[a[0]/q,a[1]/q];window._p=[f[0],f[1]];}const a=window._k||[1,0],o=1.7-.7*u;return [f[0]-a[0]*2.9-a[1]*o,1.75,f[1]-a[1]*2.9+a[0]*o, f[0]+a[0]*3,1.2,f[1]+a[1]*3]}'), 'piac': (4.0, 10.8, None, 'const kz=(x,z)=>{let b=0,bd=1e9;V.G.walk.nodes.forEach((n,i)=>{const d=Math.hypot(n[0]-x,n[1]-z);if(d<bd){bd=d;b=i;}});W.tedd(b);};const nep=()=>{for(let i=0;i<1300;i++)V.F.step(.1);};kz(374,288);nep();window.REJT=1;', 'u=>[371.2+2.4*u,1.9-.2*u,289.6-2.6*u, 376.4,1.25,281.6]'), 'etterem': (4.0, 10.8, None, 'const kz=(x,z)=>{let b=0,bd=1e9;V.G.walk.nodes.forEach((n,i)=>{const d=Math.hypot(n[0]-x,n[1]-z);if(d<bd){bd=d;b=i;}});W.tedd(b);};const nep=()=>{for(let i=0;i<1300;i++)V.F.step(.1);};kz(99,347);window.REJT=1;for(let i=0;i<50;i++)HANG(.1,2000+i*100);', 'u=>[98.6-2.6*u,1.75,343.4-1.6*u, 89.4,1.0,334.6]'), 'bolt': (4.2, 11, 'hiper', '', 'u=>[-10.4-.7*u,2.0,8.8-.9*u, -17.0-.4*u,1.35,-1.5]'), 'trex': (4.2, 11, 'muzeum', '', 'u=>[-.49-.15*u,2.1-.03*u,10.03-.45*u, .41-.13*u,.9+.08*u,.13-.45*u]'), 'konyvtar': (4.0, 11, 'konyvtar', '', 'u=>[.95-.1*u,2.1,6.9-1.1*u, .2,1.45,-3]'), 'zsiraf': (4.2, 11, 'allatkert', '', 'u=>[-12.9-.7*u,2.3,13.9-1.5*u, -14.6-.3*u,2.45,1.4]'), 'este': (4.2, 19.6, None, 'const kz=(x,z)=>{let b=0,bd=1e9;V.G.walk.nodes.forEach((n,i)=>{const d=Math.hypot(n[0]-x,n[1]-z);if(d<bd){bd=d;b=i;}});W.tedd(b);};const nep=()=>{for(let i=0;i<1300;i++)V.F.step(.1);};kz(334,240);nep();window.REJT=1;', 'u=>[331.4+2.4*u,2.9-1.0*u,248.4-5.0*u, 341.4,2.7-.2*u,224]')}
J['foci'] = (4.2, 11, 'stadion', '', 'u=>{const b=V.belso.terem.foci.b,p=window._f||(window._f=[b.x,b.z]);p[0]+=(b.x-p[0])*.035;p[1]+=(b.z-p[1])*.035;return [p[0]+4.6-.4*u,1.75,p[1]+4.9-.5*u, p[0]-2.2,.75,p[1]-1.0]}')
J['labor'] = (3.6, 11, 'labor', '', 'u=>[-1.2+1.0*u,1.9,4.0-.8*u, .6,1.15,-2.2]')
J['oroszlan'] = (4.0, 11, 'allatkert', '', "u=>{const a=window.ALLATOK.find(q=>q.nev==='oroszlan').g.getWorldPosition(new V.THREE.Vector3()),p=window._f||(window._f=[a.x,a.z]);p[0]+=(a.x-p[0])*.05;p[1]+=(a.z-p[1])*.05;return [p[0]-3.0+.4*u,1.35,p[1]+1.5+.5*u, p[0]+.3,1.0,p[1]-.1]}")
def lap(p, port, nyelv='HU'):
    b = p.chromium.launch(executable_path='/usr/bin/google-chrome', args=['--use-angle=swiftshader', '--enable-unsafe-swiftshader', '--ignore-gpu-blocklist'])
    pg = b.new_page(viewport={'width': W, 'height': H}); e = []; pg.on('pageerror', lambda x: e.append(str(x)[:300]))
    k = "JSON.stringify({fajta:'lany',felso:'#f2a22c',haj:'#5d3a20',bor:'#e8b78c'})"
    pg.add_init_script(f"window.FIX=1;window.FOCI=1;window.FIXM=1;for(let i=0;i<40;i++)for(const l of ['']){{localStorage.setItem('varosuj_kinezet_'+i+l,{k})}}"); pg.goto(f'http://127.0.0.1:{port}/varos-uj?c={nyelv}&g=4{os.environ.get("QP","")}'); pg.wait_for_function('window.READY===true', timeout=200000)
    return b, pg, e
def elo(pg, n):
    mp, ora, ep, js, kam = J[n]
    pg.evaluate("""async ([ora,ep,js,kam,KINT])=>{window.VT=performance.now();performance.now=()=>window.VT;Date.now=(o=>()=>window.VT0+window.VT)(0);window.VT0=1.7e12;const V=window.V=VAROS,W=V.jatek;window.setIdo(ora);W.zar&&W.zar();V.bevezetoMegy=false;window.walkMode&&window.walkMode();document.querySelectorAll('.vj,.rj').forEach(q=>q.style.display='none');V.scene.traverse(q=>{if(q.isSprite&&Math.abs(q.scale.x/q.scale.y-4)<.6){q.visible=false;q.material.opacity=0;q.material.transparent=true;q.scale.set(.0001,.0001,1);q.scale.set=()=>{};}});V.kinezet({fajta:'lany',felso:'#f2a22c',haj:'#5d3a20',bor:'#e8b78c'});
      window.HANG=(dt,t)=>{VT+=dt*1000;const R=V.renderer.render;V.renderer.render=()=>{};LEPKOCKA(dt,t);V.renderer.render=R;};window.KAM=eval(kam);window.U=0;V.renderer.shadowMap.autoUpdate=true;V.latvanyFriss&&V.latvanyFriss();
      if(ep){const b=W.EPID[ep];W.tedd(b.node);for(let i=0;i<4;i++)HANG(.05,1000+i*50);await V.belso.nyit(ep,b);const R=V.renderer.render;V.renderer.render=()=>{};for(let i=0;i<30;i++)V.belso.kep(.05,2000+i*50);V.renderer.render=R;window.KEPK=(dt,t)=>{const q=KAM(U);V.belso.K.nezet=[[q[0],q[1],q[2]],[q[3],q[4],q[5]],1];V.belso.vagas();V.belso.kep(dt,t);};}
      else{await eval('(async()=>{'+js+'})()');for(let i=0;i<6;i++)HANG(.05,7000+i*50);V.lodFriss&&V.lodFriss();V.nagyFriss&&V.nagyFriss();eval(KINT);} }""", [ora, ep, js, kam, KINT])
def kep(pg, u, dt, t, q=.92): return base64.b64decode(pg.evaluate("([u,dt,t,q])=>{window.U=u;window.VT+=dt*1000;KEPK(dt,t);return document.getElementById('c').toDataURL('image/jpeg',q)}", [u, dt, t, q]).split(',')[1])
if __name__ == '__main__':
    with sync_playwright() as p:
        port = int(os.environ.get('PORT', 8961)); srv = stub.indit(port); NY = os.environ.get('NY', 'HU'); im = []
        for a in sys.argv[2:]:
            n = a.split(':')[0]; b, pg, e = lap(p, port, NY); elo(pg, n); mp = J[n][0]; N = round(mp * FPS)
            if sys.argv[1] == 'kep':
                us = [float(x) for x in a.split(':')[1].split(',')]; f = 0
                for u in us:
                    while f < u * N - 2 and J[n][2] is None: pg.evaluate("([u,t])=>{window.U=u;KAM(u);HANG(1/30,t);}", [f / N, 9000 + f * 33.3]); f += 1
                    [kep(pg, u, .033, 9000 + (f + k) * 33.3) for k in range(1)]; im.append(Image.open(io.BytesIO(kep(pg, u, .033, 9000 + f * 33.3 + 33)))); im[-1].save('/tmp/w/nagy_%s_%s.jpg'%(n,u),quality=92); 
                print(n, e[:3], flush=True)
            else:
                t0 = time.time(); ki = f'/tmp/sz2/film/{n}_{NY}_kesz.mp4'; ff = subprocess.Popen(['ffmpeg', '-y', '-loglevel', 'error', '-f', 'image2pipe', '-framerate', str(FPS), '-c:v', 'mjpeg', '-i', '-', '-c:v', 'libx264', '-crf', '17', '-preset', 'veryfast', '-pix_fmt', 'yuv420p', '-r', str(FPS), ki], stdin=subprocess.PIPE)
                kep(pg, 0, .01, 8990); kep(pg, 0, .01, 8995)
                for f in range(N): ff.stdin.write(kep(pg, f / (N - 1), 1 / FPS, 9000 + f * 1000 / FPS))
                ff.stdin.close(); r = ff.wait(); r == 0 and os.rename(ki, f'/tmp/sz2/film/{n}_{NY}.mp4'); print(n, N, 'kép', round(time.time() - t0), 's', r, e[:3], flush=True)
            b.close()
    if im:
        w = 540; o = min(4, len(im)); c = Image.new('RGB', (w * o, 675 * ((len(im) + o - 1) // o)))
        for i, x in enumerate(im): c.paste(x.convert('RGB').resize((w, 675)), (i % o * w, i // o * 675))
        c.save('/tmp/sz2/film/kepek.jpg', quality=88)
