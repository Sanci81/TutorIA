# A NAP REJTÉLYE próbája: python3 rejtproba.py  – minden évfolyam feladatait újraszámolja, és végigjátszik egy esetet (HU + ES)
import sys, json
from playwright.sync_api import sync_playwright
from PIL import Image
import io, stub
srv = stub.indit(8931); im = []
SZAM = """()=>{const P=VAROS.rejtely.proba,ki=[],baj=[];for(let n=0;n<400;n++){const f=P.szamos();const o=[f.jo,...f.rossz];if(new Set(o.map(String)).size!==3||o.some(x=>x===undefined||Number.isNaN(x)))baj.push(['opciok',f.szov,o]);
 if(!f.szov.includes('white-space:nowrap')){if(n<30)ki.push(f.szov.replace(/<[^>]*>/g,'')+' → '+o.join(' / '));continue;} const m=f.szov.match(/white-space:nowrap">(.*?)<\\/b>/)[1].replace(' = ?','').replace(' → ?','');let e=m.replace(/−/g,'-').replace(/[·×]/g,'*').replace('²','**2').replace('³','**3'),v;
 let q;if(q=e.match(/^(\\d+)\\/(\\d+) (?:része ennek:|de) (\\d+)/))v=q[3]*q[1]/q[2];else if(q=e.match(/(\\d+)% ebből: (\\d+)/))v=q[1]*q[2]/100;else if(q=e.match(/el (\\d+) % de (\\d+)/))v=q[1]*q[2]/100;else if(q=e.match(/^(\\d)x \\+ (\\d+) = (\\d+)/))v=(q[3]-q[2])/q[1];else if(q=e.match(/(\\d+) (?:és|y) (\\d+)\\. /))v=Math.sqrt(q[1]**2+q[2]**2);else v=eval(e.replace(/^-(\\d+)/,'(-$1)'));
 if(v!==f.jo)baj.push([m,v,f.jo]);if(n<6)ki.push(m+' → '+o.join(' / ')+'  || '+f.s)}
 for(let n=0;n<200;n++){const f=P.ido(),q=f.szov.match(/(\\d+):(\\d+).*?(\\d+) (?:perc|minutos)/),m=+q[1]*60+ +q[2]+ +q[3];if(`${Math.floor(m/60)}:${String(m%60).padStart(2,'0')}`!==f.jo||new Set([f.jo,...f.rossz]).size!==3)baj.push([f.szov,f.jo]);if(n<2)ki.push(f.szov+' → '+f.jo+' || '+f.s)}
 return [ki,baj.slice(0,5),P.VAN]}"""
with sync_playwright() as p:
    b = p.chromium.launch(executable_path='/usr/bin/google-chrome', args=['--use-angle=swiftshader', '--enable-unsafe-swiftshader', '--ignore-gpu-blocklist'])
    for c, g in [('HU', x) for x in (range(1, 9) if len(sys.argv) < 2 else [4])] + [('ES', x) for x in (range(1, 7) if len(sys.argv) < 2 else [4])]:
        mob = g % 2 == 0; pg = b.new_page(viewport={'width': 390 if mob else 1100, 'height': 780 if mob else 640}); e = []; pg.on('pageerror', lambda x: e.append(str(x)[:300]))
        pg.add_init_script("window.FIX=1"); pg.goto(f'http://127.0.0.1:8931/varos-uj?c={c}&g={g}&nobev=1'); pg.wait_for_function('window.READY===true', timeout=200000); pg.wait_for_timeout(300)
        ki, baj, van = pg.evaluate(SZAM); print(f'== {c} {g}. o. helyek {len(van)} BAJ: {baj} hibák: {e[:2]}'); [print('   ', x) for x in ki]
        if g in (4, 1) :
            pg.evaluate("VAROS.jatek.zar();VAROS.bevezetoMegy=false"); pg.evaluate("VAROS.rejtely.nyit()"); pg.wait_for_timeout(300); im.append(pg.screenshot()); pg.evaluate("[...document.querySelectorAll('.vj-p .vj-b')][0].click()"); pg.wait_for_timeout(300); im.append(pg.screenshot())
            for l in range(3):
                pg.evaluate("()=>{const q=VAROS.rejtely.proba.Q(),r=q.f.op.findIndex(o=>o[0]!==q.f.id);document.querySelectorAll('.vj-p .vj-b')[r].click()}"); pg.wait_for_timeout(150); im.append(pg.screenshot())
                r = pg.evaluate("()=>{const q=VAROS.rejtely.proba.Q(),r=q.f.op.findIndex(o=>o[0]===q.f.id);document.querySelectorAll('.vj-p .vj-b')[r].click();const c=VAROS.G.walk.nodes[VAROS.jatek.EPID[q.f.id].node];return [q.f.id,Math.round(Math.hypot(c[0]-VAROS.figP[0],c[1]-VAROS.figP[1])),VAROS.cel&&VAROS.cel.nev,document.querySelector('.rj').innerText]}"); print('   cél', r)
                pg.wait_for_timeout(200); pg.evaluate("()=>{const b=VAROS.jatek.EPID[VAROS.rejtely.proba.Q().f.id];VAROS.jatek.zar();VAROS.jatek.tedd(b.node);VAROS.rejtely.proba.megjott()}"); pg.wait_for_timeout(300); im.append(pg.screenshot())
            print('   kész', pg.evaluate("[VAROS.rejtely.kesz(),VAROS.jatek.A.rejt.db,!!document.querySelector('.rj').offsetParent]"))
            pg.evaluate("VAROS.jatek.zar()"); pg.evaluate("[...document.querySelectorAll('.vj-g')][1].click()"); pg.wait_for_timeout(300); im.append(pg.screenshot())
        pg.close()
    b.close()
L = [Image.open(io.BytesIO(x)).convert('RGB') for x in im]; L = [x.resize((int(x.width * 520 / x.height), 520)) for x in L]; sor = []; w = 0; s = []
for x in L:
    if w + x.width > 2000: sor.append(s); s = []; w = 0
    s.append(x); w += x.width + 6
sor.append(s); c = Image.new('RGB', (2000, 526 * len(sor)), 'white')
for j, s in enumerate(sor):
    w = 0
    for x in s: c.paste(x, (w, j * 526)); w += x.width + 6
c.save('/tmp/sz2/rejt.jpg', quality=85)
