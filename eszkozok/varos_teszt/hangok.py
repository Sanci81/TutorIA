# A város összes felolvasott mondatának összegyűjtése (HU + ES, 1–2. osztály) → hangok.json; a felvételt a hang_keszit.py készíti
import json, sys
from playwright.sync_api import sync_playwright
import stub
srv = stub.indit(8851); KI = {}
JS = r"""async()=>{const V=VAROS,W=V.jatek,J=JATEK,al=ms=>new Promise(r=>setTimeout(r,ms));window.HANGNAPLO=new Set();window.setIdo(11.5);W.A.egyszeru=true;W.zar();V.kovet||window.walkMode();W.gombsor();const hiba=[];
const T=async(n,f)=>{try{await f();}catch(e){hiba.push(n+': '+String(e).slice(0,120))}await al(70);W.zar&&W.zar();await al(2)};
V.mond(J.L==='es'?'¡Hola! ¿Qué hacemos? Aprendo, juego o me visto.':'Szia! Mit csináljunk? Tanulok, játszom, vagy átöltözöm.');await al(70);
const lapoz=async()=>{for(let i=0;i<9;i++){const b=[...document.querySelectorAll('.vj-lapoz .vj-b')][0];if(!b)break;b.click();await al(70)}};
const gomb=()=>[...document.querySelectorAll('.vj-lent .vj-g')];
for(let i=0;i<gomb().length;i++)await T('gomb'+i,async()=>{gomb()[i].click();await al(70);await lapoz()});
for(const id in W.EPID){const b=W.EPID[id];if(!b)continue;await T('beszel '+id,async()=>{W.beszel(b,id,false);await al(70);});await T('belep-felirat '+id,async()=>{V.mond(W.NEV(b));await al(20)});await T('bolt '+id,async()=>{if(J.BOLT[id]){W.bolt(b,id);await al(70)}});
 for(const tg of W.orak(id))await T('ora '+id,async()=>{V.celOra=tg;V.egyszeruBeszel(b,id,false);await al(70);const k=document.querySelector('.vj-nagyb');if(k&&tg.ny){k.click();await al(70);await lapoz()}});
 for(const e of (J.FEL[id]||[]).filter(e=>J.g>=e.g[0]&&J.g<=e.g[1])){const L=W.lapok(id,e);for(let i=0;i<Math.max(1,L.length);i++)await T('targy '+id+'/'+e.m,async()=>{W.A.lap=W.A.lap||{};W.A.lap[id+'/'+e.m]={n:i,nap:''};W.targy(id,e);await al(70)});}}
await T('füzet',async()=>{W.fuzet();await al(70)});await T('ajánl',async()=>{W.ajanl(true);await al(70)});await T('hova',async()=>{W.hova();await al(70)});await T('kivagyok',async()=>{W.kivagyok();await al(70)});
for(const k in V.nyitva?W.EPID:{}){}
return [[...window.HANGNAPLO],hiba]}"""
with sync_playwright() as p:
    b = p.chromium.launch(executable_path='/usr/bin/google-chrome', args=['--use-angle=swiftshader', '--enable-unsafe-swiftshader', '--ignore-gpu-blocklist'])
    for C, L in (('HU', 'hu'), ('ES', 'es')):
        S = set()
        for g in (1, 2):
            pg = b.new_page(viewport={'width': 900, 'height': 600}); e = []; pg.on('pageerror', lambda x: e.append(str(x)[:300])); pg.add_init_script('window.FIX=1;'); pg.goto(f'http://127.0.0.1:8851/varos-uj?c={C}&g={g}'); pg.wait_for_function('window.READY===true', timeout=200000)
            l, h = pg.evaluate(JS); S |= set(l); print(C, g, len(l), 'mondat;', 'hibák', h[:6], e[:3]); pg.close()
        KI[L] = sorted(S); print(L, len(S), 'mondat', sum(len(x) for x in S), 'karakter')
    b.close()
json.dump(KI, open('/tmp/sz/hangok.json', 'w'), ensure_ascii=False, indent=0)
