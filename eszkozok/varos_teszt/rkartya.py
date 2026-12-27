# a rejtély ablakának képe a filmhez (HU, ES): /tmp/w/rk_{hu,es}.png
import sys; sys.path.insert(0,'/tmp/sz')
from playwright.sync_api import sync_playwright
import stub; stub.indit(8937)
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist'])
    for c,l,g in (('HU','hu',4),('ES','es',4)):
        cx=b.new_context(viewport={'width':430,'height':800},device_scale_factor=2.3); pg=cx.new_page(); pg.add_init_script('window.FIX=1'); pg.goto(f'http://127.0.0.1:8937/varos-uj?c={c}&g={g}&nobev=1'); pg.wait_for_function('window.READY===true',timeout=200000)
        pg.evaluate("()=>{const V=VAROS;V.jatek.zar();V.bevezetoMegy=false;const P=V.rejtely.proba,q=P.Q();q.ta='kt';q.e=6;q.l=0;P.ujNyom(q);const es=!!window.JATEK.i,ids=['konyvtar','piac','jatszoter'];q.f={id:'jatszoter',s:'',szov:es?'<small style=\"display:block;opacity:.75;font-weight:700\">El testigo pregunta:</small>¿Qué animal es <b>un mamífero</b>?':'<small style=\"display:block;opacity:.75;font-weight:700\">A tanú ezt kérdezi:</small>Melyik állat <b>emlős</b>?',op:[['konyvtar',es?'pingüino':'pingvin',''],['jatszoter',es?'delfín':'delfin',''],['piac',es?'cocodrilo':'krokodil','']]};P.kerdes()}"); pg.wait_for_timeout(400)
        pg.locator('.vj-p').screenshot(path=f'/tmp/w/rk_{l}.png'); cx.close()
    b.close()
