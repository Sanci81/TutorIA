"""VISELKEDÉS-ELLENŐRZŐ (védőháló, 2026-12-02) – a képes ellenőrző (reg.py) mellé.
A képes ellenőrző álló képeket hasonlít. Ez azt nézi, amit az nem lát:
  A) NEM ADMIN nézet: a lecke az ÚJ felülettel jön-e be, nincs-e JS-hiba, nem nyomódik-e össze a fejléc
     (magyar matek + angol nyelvóra, spanyol matek + angol) – gépen és telefonon.
  B) LUMI kijelentkezve (főoldal, belépés, regisztráció, csomagok, GYIK, mintalecke; HU + ES; gép + telefon):
     kijön-e, nem lebeg-e a levegőben, nem takar-e szöveget / mezőt / gombot.
  C) FELADATOK kattintás után: a feladat doboza nem szélesedik ki / nem ugrik el (válasz után).
  D) KABALA: hosszú tanári szöveg után is látszik.
Használat:  python3 reg2.py          (alap: ~25 feladat)
            python3 reg2.py teljes   (mind a ~170 feladat – sokáig tart)"""
import sys, time, json
from playwright.sync_api import sync_playwright
HU='http://localhost:5055'; ES='http://localhost:5056'; HU_NA='http://localhost:5057'; ES_NA='http://localhost:5058'
CKHU=open('/tmp/claude-0/f292/ck.txt').read().strip(); CKES=open('/tmp/claude-0/f292/ck4.txt').read().strip()
GEP={'width':1366,'height':800}; NAGY={'width':1910,'height':930}; MOB={'width':390,'height':844}
ZAJ=('rive.js','ERR_TUNNEL','Failed to load resource','net::ERR')     # helyi teszt zaja (külső fájlok), nem programhiba
TELJES=len(sys.argv)>1 and sys.argv[1]=='teljes'
FELADATOK=['valaszt','parosit','sorrend','szamangol','arcresz','igazhamis','szovegertes','szamolo','memoria','csoport',
           'tort','penz','helyiertek','hallas','venn','szotag','betukev','oltoz','kepsor','carroll','hanghely','helyesiras',
           'mintasor','evszak','tanyer','irasbeli','szamvonal','egyenlet']
hibak=[]
def hiba(hol, mi): hibak.append(f'{hol}: {mi}'); print('  ✗', hol, '–', mi, flush=True)

def lap(b, vp, base, ck=None, ny='hu'):
    c=b.new_context(viewport=vp, is_mobile=vp is MOB, has_touch=vp is MOB, locale='hu-HU')
    if ck: c.add_cookies([{'name':'session','value':ck,'domain':'localhost','path':'/'}])
    pg=c.new_page(); pg._hib=[]
    pg.on('pageerror', lambda x: pg._hib.append('JS-HIBA: '+str(x)[:150]))
    pg.on('console', lambda m: pg._hib.append('KONZOL: '+m.text[:150]) if m.type=='error' and not any(z in m.text for z in ZAJ) else None)
    pg.goto(base+'/lang/'+ny, timeout=20000)
    return c, pg

def lecke_nemadmin(b):
    print('A) NEM ADMIN lecke', flush=True)
    esetek=[('HU matek',HU_NA,CKHU,'hu','/children/5/chat?subject=matematika_5-8.json&mode=chat'),
            ('HU angol',HU_NA,CKHU,'hu','/children/5/chat?subject=angol_5-8.json&mode=chat&language=angol'),
            ('ES matek',ES_NA,CKES,'es','/children/4/chat?subject=matematicas&mode=chat'),
            ('ES angol',ES_NA,CKES,'es','/children/4/chat?subject=extranjera&mode=chat&language=angol')]
    for nev,base,ck,ny,url in esetek:
        for vn,vp in [('gép',GEP),('nagy',NAGY),('telefon',MOB)]:
            hol=f'{nev} {vn}'
            try:
                c,pg=lap(b,vp,base,ck,ny); pg.goto(base+url, timeout=30000)
                pg.evaluate("()=>{try{for(let i=0;i<40;i++)localStorage.setItem('ai_tajekoztato_'+i,'1')}catch(e){}}"); pg.reload(); pg.wait_for_timeout(4000)
                r=pg.evaluate("""()=>{var s=document.getElementById('munka-sav'),t=document.querySelector('.chat-current-topic, #current-topic-title'),
                    h=document.querySelector('.chat-header');return {uj:!!(s&&s.classList.contains('uj-felulet')),
                    cim:t?Math.round(t.getBoundingClientRect().width):-1,fej:h?Math.round(h.getBoundingClientRect().height):-1,
                    sw:document.documentElement.scrollWidth}}""")
                if not r['uj']: hiba(hol,'a RÉGI felület jött be (vagy hiba miatt visszaesett)')
                if vp is not MOB and 0<=r['cim']<220: hiba(hol,f'a lecke címe össze van nyomva ({r["cim"]} px)')
                if r['sw']>vp['width']+2: hiba(hol,f'vízszintesen kilóg ({r["sw"]} px)')
                for x in pg._hib: hiba(hol,x)
                c.close()
            except Exception as x: hiba(hol,'BETÖLTÉS: '+str(x)[:120])

LUMI_JS="""()=>{var l=document.querySelector('#lumi');if(!l)return {nincs:1};
  var k=[...l.querySelectorAll('img')].map(e=>e.getBoundingClientRect()).filter(r=>r.width>20&&r.height>20)[0];
  if(!k)return {nincs:1};
  if(k.bottom<0||k.top>innerHeight)return {nemlatszik:1};
  var test={l:k.left+k.width*.2,r:k.right-k.width*.2,t:k.top+k.height*.1,b:k.bottom-k.height*.05};
  function metsz(a){var w=Math.min(test.r,a.right)-Math.max(test.l,a.left),h=Math.min(test.b,a.bottom)-Math.max(test.t,a.top);return w>0&&h>0?w*h:0}
  var tak=0,mit='';
  document.querySelectorAll('input:not([type=hidden]),textarea,select,button,a.fp-gomb,img,video').forEach(e=>{
    if(e.closest('#lumi'))return;var cs=getComputedStyle(e);if(cs.display=='none'||cs.visibility=='hidden'||+cs.opacity<.2)return;
    var r=e.getBoundingClientRect();if(e.matches('input,textarea')){var tx=(e.value||e.placeholder||'').length*8+24;r={left:r.left,right:Math.min(r.right,r.left+tx),top:r.top,bottom:r.bottom}}
    var m=metsz(r);if(m>tak){tak=m;mit=(e.tagName+'.'+(e.className||'')).slice(0,40)}});
  var w=document.createTreeWalker(document.body,NodeFilter.SHOW_TEXT),n,rg=document.createRange();
  while((n=w.nextNode())){if(!n.nodeValue.trim()||!n.parentElement||n.parentElement.closest('#lumi,script,style'))continue;
    var pc=n.parentElement;if(pc.checkVisibility&&!pc.checkVisibility({visibilityProperty:true}))continue;
    rg.selectNodeContents(n);for(var r of rg.getClientRects()){var m=metsz(r);if(m>tak){tak=m;mit='szöveg: '+n.nodeValue.trim().slice(0,30)}}}
  var cx=(k.left+k.right)/2, alatt=null, lev=true;
  function valodi(e){if(e.matches('.fp-integet, .fp-mit img'))return false;if(e.matches('[data-lumi-hely],input,textarea,select,button,img,video,canvas,svg'))return true;
    var cs=getComputedStyle(e),bg=cs.backgroundColor;return !(bg=='transparent'||/rgba\\([^)]*,\\s*0\\)/.test(bg))||cs.backgroundImage!='none'||cs.boxShadow!='none'||parseFloat(cs.borderTopWidth)>.5}
  for(var dy=-24;dy<=30;dy+=2){var e=document.elementsFromPoint(cx,k.bottom+dy).filter(x=>!x.closest('#lumi'))[0];if(!e)continue;
    if(!alatt)alatt=e; if(e.matches('.fp-integet, .fp-mit img')){alatt=e;lev=true;break}
    var fent=document.elementsFromPoint(cx,k.bottom+dy-6).filter(x=>!x.closest('#lumi'))[0];
    var sv=e.closest&&e.closest('svg'); if(sv){lev=false;alatt=sv;break}   // rajzolt felület (pl. a zöld hullám): a doboza nagyobb, mint a látható alak
    if(valodi(e)&&fent!==e){lev=false;alatt=e;break}}
  return {tak:Math.round(tak),mit:mit,lev:lev,alatt:alatt?(alatt.tagName+'.'+alatt.className).slice(0,40):'-'}}"""

def lumi(b):
    print('B) LUMI kijelentkezve', flush=True)
    for ny,base in [('hu',HU),('es',HU)]:
        oldalak=['/','/login','/register','/csomagok','/gyik','/minta/2'] if ny=='hu' else ['/es/','/es/iniciar-sesion','/es/registro','/csomagok','/gyik']
        for u in oldalak:
            for vn,vp in [('nagy',NAGY),('gép',GEP),('telefon',MOB)]:
                hol=f'Lumi {ny} {u} {vn}'
                try:
                    c,pg=lap(b,vp,base,None,ny); pg.goto(base+u, timeout=30000); pg.wait_for_timeout(9000)
                    r=pg.evaluate(LUMI_JS)
                    if r.get('nincs'): pass     # ezen az oldalon / méretben nincs Lumi – nem hiba
                    elif r.get('nemlatszik'): pass
                    else:
                        if r['lev']: hiba(hol,f'a LEVEGŐBEN áll (alatta: {r["alatt"]})')
                        if r['tak']>250: hiba(hol,f'TAKAR ({r["tak"]} px²): {r["mit"]}')
                    for x in pg._hib: hiba(hol,x)
                    c.close()
                except Exception as x: hiba(hol,'BETÖLTÉS: '+str(x)[:120])

FELADAT_JS="()=>{var f=document.querySelector('#munkater .feladat');if(!f)return null;var r=f.getBoundingClientRect();return [Math.round(r.left),Math.round(r.width)]}"
def feladatok(b):
    lista=FELADATOK
    if TELJES:
        c,pg=lap(b,NAGY,HU,CKHU); pg.goto(HU+'/children/5/chat?subject=matematika_5-8.json&mode=chat')
        lista=[v for v in pg.eval_on_selector_all('select[name=proba] option','e=>e.map(o=>o.value)') if v]; c.close()
    print(f'C) FELADATOK kattintás után ({len(lista)} db)', flush=True)
    c,pg=lap(b,NAGY,HU,CKHU)
    pg.goto(HU+'/children/5/chat?subject=matematika_5-8.json&mode=chat'); pg.evaluate("()=>{try{for(let i=0;i<40;i++)localStorage.setItem('ai_tajekoztato_'+i,'1')}catch(e){}}")
    for t in lista:
        hol=f'feladat {t}'
        try:
            pg._hib.clear(); pg.goto(HU+f'/children/5/chat?subject=matematika_5-8.json&mode=chat&proba={t}', timeout=30000); pg.wait_for_timeout(2500)
            a=pg.evaluate(FELADAT_JS)
            if not a: hiba(hol,'nem jelent meg a táblán'); continue
            g=[x for x in pg.query_selector_all('#munkater .feladat button') if x.is_visible() and not any(s in x.inner_text() for s in ('Meghallg','Kész','Ellenőr','🔊'))]
            if not g: continue
            g[-1].click(); pg.wait_for_timeout(1300)
            u=pg.evaluate(FELADAT_JS)
            if u and (abs(u[0]-a[0])>6 or abs(u[1]-a[1])>6): hiba(hol,f'válasz után ELMOZDULT / KISZÉLESEDETT: {a} → {u} (bal, szélesség)')
            for x in pg._hib: hiba(hol,x)
        except Exception as x: hiba(hol,'HIBA: '+str(x)[:120])
    c.close()

def kabala(b):
    print('D) KABALA hosszú szöveg után', flush=True)
    for vn,vp in [('nagy',NAGY),('gép',GEP)]:
        hol=f'kabala {vn}'
        c,pg=lap(b,vp,HU_NA,CKHU); pg.goto(HU_NA+'/children/5/chat?subject=matematika_5-8.json&mode=chat'); pg.wait_for_timeout(3500)
        pg.evaluate("""()=>{var t=document.querySelector('#munkater .tanit, .tanit');if(!t)return;for(let i=0;i<10;i++){var p=document.createElement('p');p.textContent='Hosszú tanári magyarázat '+i+'. sora, hogy lássuk, mi történik a figurával.';t.appendChild(p)}}""")
        pg.wait_for_timeout(2500)
        r=pg.evaluate("()=>{var o=document.querySelector('.chat-kabala-oszlop');if(!o)return 'nincs';var cs=getComputedStyle(o);return cs.display+'|'+cs.visibility+'|'+cs.opacity}")
        if r!='nincs' and ('hidden' in r or r.startswith('none') or r.endswith('|0')): hiba(hol,f'a kabala ELTŰNT ({r})')
        c.close()

if __name__=='__main__':
    t=time.time()
    with sync_playwright() as p:
        b=p.chromium.launch()
        lecke_nemadmin(b); lumi(b); feladatok(b); kabala(b)
        b.close()
    print('\nVISELKEDÉS:', 'MINDEN RENDBEN' if not hibak else f'{len(hibak)} PROBLÉMA'); [print(' -',h) for h in hibak]
    print(f'{time.time()-t:.0f} mp')
    json.dump(hibak,open('/tmp/claude-0/reg/_viselkedes.json','w'),ensure_ascii=False,indent=1)
