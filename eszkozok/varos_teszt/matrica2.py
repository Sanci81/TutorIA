import sys,functools,threading,http.server; sys.path.insert(0,'/tmp/w/p32')
from matrica import ossze
from playwright.sync_api import sync_playwright
class _Q(http.server.SimpleHTTPRequestHandler):
    def log_message(self,*a): pass
srv=http.server.ThreadingHTTPServer(('127.0.0.1',0), functools.partial(_Q, directory='/tmp/sz/web')); threading.Thread(target=srv.serve_forever,daemon=True).start(); U=f'http://127.0.0.1:{srv.server_address[1]}/uj/'
KET="""()=>{window.KET=(objs,L,y0,y1,w,h,el,yw)=>{const {s,r,THREE:T}=TS;s.children.forEach(o=>{if(!o.isLight)o.visible=objs.includes(o);});const c=new T.OrthographicCamera(-L/2,L/2,y1,y0,.1,200),e=el||0,a=yw||0;c.position.set(Math.sin(a)*Math.cos(e)*50,Math.sin(e)*50,Math.cos(a)*Math.cos(e)*50);c.lookAt(0,0,0);r.setPixelRatio(1);r.setSize(w,h);const ki=[];for(const q of ['#000000','#ffffff']){s.background=new T.Color(q);r.render(s,c);ki.push(r.domElement.toDataURL('image/png'));}return ki;}}"""
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist']); pg=b.new_page(); er=[]; pg.on('pageerror',lambda x:er.append(str(x)[:300]))
    pg.goto(U+'modell_proba.html'); pg.wait_for_function('window.READY===true'); pg.evaluate(KET)
    ossze(pg.evaluate("()=>{const m=TS.K.uj('teknos');m.rotation.y=Math.PI/2;TS.s.add(m);const B=new TS.THREE.Box3().setFromObject(m);window.INFO=[B.min.toArray(),B.max.toArray()];const L=(B.max.x-B.min.x)*1.12;return KET([m],L,-.06*L,.72*L,560,437,.10,.18)}")).save('/tmp/w/p32/m_teknos.png'); print(pg.evaluate('JSON.stringify(INFO)'))
    ossze(pg.evaluate("()=>{const m=TS.K.uj('repulo');m.rotation.y=0;TS.s.add(m);const B=new TS.THREE.Box3().setFromObject(m);window.INFO=[B.min.toArray(),B.max.toArray()];const L=(B.max.x-B.min.x)*1.06;return KET([m],L,B.min.y-.02*L,B.max.y+.04*L,900,Math.round(900*(B.max.y-B.min.y+.06*L)/L),.06,.12)}")).save('/tmp/w/p32/m_repulo.png'); print(pg.evaluate('JSON.stringify(INFO)'))
    pg.goto(U+'ember_proba.html'); pg.wait_for_function('window.READY===true'); pg.wait_for_timeout(1500); pg.evaluate(KET)
    EG="""([k,t,sw])=>{const {s,E,THREE:T}=TS;(window.L2||[]).forEach(o=>s.remove(o));const e=E.Egy(Object.assign({mag:1},k));e.t=t;for(let i=0;i<30;i++)e.lep(0,k.klip);e.t=t;const g=e.g;g.rotation.order='YXZ';g.rotation.y=Math.PI/2;if(sw){g.rotation.x=Math.PI/2-.05;g.position.x=-.95;const q=new T.Mesh(new T.SphereGeometry(1,28,14,0,Math.PI*2,0,1.62).scale(.093,.108,.114).rotateX(-.42),new T.MeshStandardMaterial({color:'#e5484d',roughness:.35}));q.position.set(0,1.80,-.055);g.add(q);}s.add(g);window.L2=[g];return sw?KET([g],2.7,-.75,.65,540,280,.05,.10):KET([g],1.5,-.06,1.94,330,440,.05,.15)}"""
    pg.evaluate("KEP(64,64,[{fajta:'ferfi',klip:'fut'}],[22,0,1.6,2,0,1.6,0],0)"); pg.wait_for_timeout(1200)
    for i in range(8):
        ossze(pg.evaluate(EG,[dict(fajta='ferfi',klip='fut',bor='#e6b48c',felso='#f2b23a',also='#1f3f7a',cipo='#d6352b',haj='#3a2518'),i/8,0])).save(f'/tmp/w/p32/m_futo_{i}.png')
        ossze(pg.evaluate(EG,[dict(fajta='ferfi',klip='uszik',bor='#e6b48c',felso='#1f4f9a',also='#1f4f9a',cipo='#e6b48c',haj='#e5484d'),i/8,1])).save(f'/tmp/w/p32/m_uszo_{i}.png')
    print(er[:3]); b.close()
