# a mozi végigpróbálása: választó, film, felirat, kérdés   python3 filmteszt.py [oldal] [gep|mob|allo] film,film…
import sys, os
from playwright.sync_api import sync_playwright
import stub
OLD = sys.argv[1] if len(sys.argv) > 1 else 'varos-uj?c=HU&g=6'; MOD = sys.argv[2] if len(sys.argv) > 2 else 'gep'; FL = sys.argv[3].split(',') if len(sys.argv) > 3 else ['dino']
PORT = int(os.environ.get('PORT', 8861)); srv = stub.indit(PORT); T = os.environ.get('NEV', 'ft')
with sync_playwright() as p:
    b = p.chromium.launch(executable_path='/usr/bin/google-chrome', args=['--use-angle=swiftshader', '--enable-unsafe-swiftshader', '--ignore-gpu-blocklist'])
    W, H = {'gep': (1280, 720), 'mob': (844, 390), 'allo': (390, 844)}[MOD]
    pg = b.new_context(viewport={'width': W, 'height': H}, is_mobile=MOD != 'gep', has_touch=MOD != 'gep').new_page(); e = []; pg.on('pageerror', lambda x: e.append('HIBA ' + str(x)[:900])); pg.on('console', lambda m: e.append(m.text[:900]) if m.type == 'error' and '404' not in m.text else None); pg.add_init_script('window.FIX=1;' + ('window.MOBTESZT=1;window.FIXM=1;' if MOD != 'gep' else '')); pg.goto(f'http://127.0.0.1:{PORT}/' + OLD); pg.wait_for_function('window.READY===true', timeout=200000); pg.set_default_timeout(90000)
    pg.evaluate("""async()=>{const V=VAROS,J=V.jatek;window.setIdo(11.5);J.zar&&J.zar();window.walkMode&&window.walkMode();const b=J.EPID.mozi;J.tedd(b.node===undefined?b.kapu:b.node);await V.belso.nyit('mozi',b);window.BLEP=(n,d)=>{const r=V.renderer,R=r.render.bind(r);r.render=()=>{};for(let i=0;i<n-1;i++)V.belso.kep(d||.05,performance.now());delete r.render;r.render=R;V.belso.kep(d||.05,performance.now())};BLEP(3)}""")
    for q, fn in enumerate(FL):
        pg.evaluate("()=>{window.KESZ=0;VAROS.akcio.film({kesz(){window.KESZ=1}})}"); pg.wait_for_timeout(500); n = pg.evaluate("()=>[...document.querySelectorAll('.vj-p .vj-kart')].map(x=>x.innerText.replace(/\\n/g,' '))"); print(len(n), n if q == 0 else ''); q == 0 and pg.screenshot(path=f'/tmp/sz2/{T}_valaszto.jpg', type='jpeg', quality=85)
        i = pg.evaluate("id=>VAROS.FILMEK.findIndex(f=>f.id===id)", fn); pg.locator('.vj-p .vj-kart').nth(i).click(); print('  indul', pg.evaluate("()=>[document.body.className,document.querySelectorAll('.vj-p').length]"), e[:2]); pg.evaluate("()=>BLEP(12)"); pg.screenshot(path=f'/tmp/sz2/{T}_{fn}_cim.jpg', type='jpeg', quality=85); pg.evaluate("()=>BLEP(60)"); pg.screenshot(path=f'/tmp/sz2/{T}_{fn}_1.jpg', type='jpeg', quality=85); fel = []
        for k in range(12):
            t = pg.evaluate("()=>{const d=document.querySelector('.vj-film');return d?d.textContent:null}"); fel.append(t)
            if t is None or not pg.evaluate("()=>document.body.classList.contains('vj-mozi')"): break
            pg.get_by_text('⏭').last.click(); pg.evaluate("()=>BLEP(30)"); k == 1 and pg.screenshot(path=f'/tmp/sz2/{T}_{fn}_2.jpg', type='jpeg', quality=85)
        print(fn, 'feliratok:', len([x for x in fel if x])); [print('   ', x) for x in fel]; pg.wait_for_timeout(200); pg.screenshot(path=f'/tmp/sz2/{T}_{fn}_k.jpg', type='jpeg', quality=85)
        for _ in range(3):
            if pg.evaluate("()=>window.KESZ"): break
            g = pg.locator('.vj-p .vj-s .vj-b:not([disabled])'); g.nth(0).click(); pg.wait_for_timeout(120)
        print(fn, 'kész:', pg.evaluate("()=>window.KESZ"), 'hibák', e[:3]); e.clear(); pg.evaluate("()=>{VAROS.jatek.zar();BLEP(2)}")
    b.close()
