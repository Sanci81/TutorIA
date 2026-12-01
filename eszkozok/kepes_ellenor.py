"""Képes összehasonlító (regresszió-védelem) – TutorIA.  (fix322, Sándor: „javítasz valamit, és valami más romlik el”)
A Claude-munkamenet helyi tesztszerverén fut (localhost:5055 magyar, :5056 spanyol szülő/gyerek sütivel);
minden feltöltés ELŐTT: alap = jóváhagyott állapot, nez = mostani + eltérések piros jelöléssel (diff/ mappa).
43 állapot: főoldal, csomagok, regisztráció, mintaleckék HU/ES, óra oldal ÚJ gyerekkel (egyszeri dobozok), album, bolt, kinézet, vezérlő – gép és mobil nézet.
A Lumi-figura el van rejtve (mozog, mindig más képet adna); a vízszintes kilógást külön jelzi.
Használat:  python3 reg.py alap   → új alapképek (jóváhagyott állapot)
            python3 reg.py nez    → mostani képek + összevetés az alappal, eltérések listája és diff-képek"""
import sys, os, json, time
from playwright.sync_api import sync_playwright
from PIL import Image, ImageChops
D='/tmp/claude-0/reg'; MOD=sys.argv[1] if len(sys.argv)>1 else 'nez'
OUT=f'{D}/{"alap" if MOD=="alap" else "most"}'; os.makedirs(OUT,exist_ok=True)
HU='http://localhost:5055'; ES='http://localhost:5056'
CKHU=open('/tmp/claude-0/f292/ck.txt').read().strip(); CKES=open('/tmp/claude-0/f292/ck4.txt').read().strip()
DESK={'width':1366,'height':800}; MOB={'width':390,'height':844}
NYUGI="*,*::before,*::after{animation:none!important;transition:none!important;caret-color:transparent!important} [id*=lumi],[class*=lumi],[id*=Lumi],[class*=Lumi]{visibility:hidden!important}"
ALLAPOTOK=[  # (név, alap-URL, nyelv, süti, nézet, előkészítés)
 *[(f'hu_{n}_{v}',HU,'hu',None,vp,u) for n,u in [('fooldal','/'),('csomagok','/csomagok'),('regisztracio','/register'),('mintavalaszto','/minta'),('minta4','/minta/4')] for v,vp in [('gep',DESK),('mobil',MOB)]],
 *[(f'hu_{n}_gep',HU,'hu',None,DESK,u) for n,u in [('belepes','/login'),('gyik','/gyik'),('minta1','/minta/1'),('minta2','/minta/2'),('minta3','/minta/3'),('minta5','/minta/5'),('minta6','/minta/6'),('minta7','/minta/7'),('minta8','/minta/8'),('adatvedelem','/adatvedelem')]],
 *[(f'es_{n}_{v}',HU,'es',None,vp,u) for n,u in [('fooldal','/'),('csomagok','/csomagok'),('minta2','/minta/2')] for v,vp in [('gep',DESK),('mobil',MOB)]],
 *[(f'es_{n}_gep',HU,'es',None,DESK,u) for n,u in [('minta1','/minta/1'),('minta4','/minta/4'),('minta6','/minta/6')]],
 *[(f'hu_ora_uj_{v}',HU,'hu',CKHU,vp,'/children/5/chat?subject=matematika_5-8.json&mode=chat#UJ') for v,vp in [('gep',DESK),('mobil',MOB)]],
 *[(f'hu_ora_{v}',HU,'hu',CKHU,vp,'/children/5/chat?subject=matematika_5-8.json&mode=chat') for v,vp in [('gep',DESK),('mobil',MOB)]],
 *[(f'hu_{n}_gep',HU,'hu',CKHU,DESK,u) for n,u in [('vezerlo','/dashboard'),('album','/children/5/album'),('bolt','/children/5/bolt'),('kinezet','/children/5/kinezet'),('hogymegy','/hogy-megy')]],
 *[(f'hu_{n}_mobil',HU,'hu',CKHU,MOB,u) for n,u in [('vezerlo','/dashboard'),('album','/children/5/album')]],
 *[(f'es_ora_uj_gep',ES,'es',CKES,DESK,'/children/4/chat?subject=es_LOMLOE_Matematicas_1-6.json&mode=chat#UJ')],
 *[(f'es_{n}_gep',ES,'es',CKES,DESK,u) for n,u in [('album','/children/4/album'),('vezerlo','/dashboard')]],
]
SZURO=sys.argv[2] if len(sys.argv)>2 else ''
ALLAPOTOK=[a for a in ALLAPOTOK if SZURO in a[0]]
def fut():
    hibak={}
    with sync_playwright() as p:
        b=p.chromium.launch()
        for nev,base,ny,ck,vp,url in ALLAPOTOK:
            c=b.new_context(viewport=vp, device_scale_factor=1, is_mobile=vp is MOB, has_touch=vp is MOB, locale='hu-HU')
            if ck: c.add_cookies([{'name':'session','value':ck,'domain':'localhost','path':'/'}])
            pg=c.new_page(); e=[]; pg.on('pageerror',lambda x,e=e: e.append(str(x)[:160]))
            try:
                pg.goto(base+'/lang/'+ny, timeout=20000)
                uj=url.endswith('#UJ'); u=url.replace('#UJ','')
                pg.goto(base+u, timeout=30000)
                if uj: pg.evaluate("()=>{try{Object.keys(localStorage).forEach(k=>localStorage.removeItem(k))}catch(e){}}"); pg.reload()
                else: pg.evaluate("()=>{try{for(let i=0;i<30;i++)localStorage.setItem('ai_tajekoztato_'+i,'1')}catch(e){}}"); pg.reload()
                pg.add_style_tag(content=NYUGI); pg.wait_for_timeout(3500)
                sw=pg.evaluate("()=>document.documentElement.scrollWidth")
                if sw>vp['width']+2: e.append(f'VÍZSZINTESEN KILÓG: {sw}px > {vp["width"]}px')
                pg.screenshot(path=f'{OUT}/{nev}.png', full_page=True)
                im=Image.open(f'{OUT}/{nev}.png'); im.crop((0,0,vp['width'],im.size[1])).save(f'{OUT}/{nev}.png')
            except Exception as x: e.append('BETÖLTÉS: '+str(x)[:160])
            if e: hibak[nev]=e
            c.close()
        b.close()
    json.dump(hibak,open(f'{OUT}/_js_hibak.json','w'),ensure_ascii=False,indent=1)
    return hibak
def osszevet():
    sor=[]
    for nev,*_ in ALLAPOTOK:
        a,m=f'{D}/alap/{nev}.png',f'{D}/most/{nev}.png'
        if not os.path.exists(m): sor.append((nev,'NINCS KÉP (nem töltött be?)')); continue
        if not os.path.exists(a): sor.append((nev,'nincs alapkép')); continue
        A,M=Image.open(a).convert('RGB'),Image.open(m).convert('RGB')
        if A.size!=M.size: sor.append((nev,f'MÉRET VÁLTOZOTT: {A.size} → {M.size}')); kulon(A,M,nev); continue
        df=ImageChops.difference(A,M).convert('L').point(lambda v:255 if v>40 else 0)
        n=df.histogram()[255]; arany=n/(A.size[0]*A.size[1])
        if arany>0.004: sor.append((nev,f'{arany*100:.1f}% változott')); kulon(A,M,nev,df)
    return sor
def kulon(A,M,nev,df=None):
    os.makedirs(f'{D}/diff',exist_ok=True)
    h=max(A.size[1],M.size[1]); w=A.size[0]+M.size[0]+10
    o=Image.new('RGB',(w,h),'white'); o.paste(A,(0,0)); o.paste(M,(A.size[0]+10,0))
    if df is not None:
        red=Image.new('RGB',M.size,(255,0,0)); o.paste(red,(A.size[0]+10,0),df.point(lambda v:110 if v else 0))
    o.thumbnail((1600,2400)); o.save(f'{D}/diff/{nev}.png')
if __name__=='__main__':
    t=time.time(); h=fut(); print('JS-hibák:',h if h else 'nincs')
    if MOD!='alap':
        import shutil; shutil.rmtree(f'{D}/diff',ignore_errors=True)
        r=osszevet(); print('ELTÉRÉSEK:' if r else 'NINCS ELTÉRÉS'); [print(' -',a,':',b) for a,b in r]
    print(f'{len(ALLAPOTOK)} állapot, {time.time()-t:.0f} mp')
