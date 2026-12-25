# óraterv-fordító: rövid jelölésből oratervek/*.json  |  python3 epit.py <tantargy_kulcs> <megjelenő név> <es 0/1> fájl…
import sys, re, json, random, logging, os
sys.path.insert(0,'/tmp/claude-0/run'); os.environ.update(DATABASE_URL='sqlite:////tmp/claude-0/run/t3.db',SECRET_KEY='x',OPENAI_API_KEY='sk-x',PROBA_OLDAL='1'); logging.disable(logging.CRITICAL)
import app as A, oraterv
from curriculum_loader import get_curriculum_for_chat as G
KULCS,NEV,ES=sys.argv[1],sys.argv[2],sys.argv[3]=='1'; CIMKE=set(os.environ.get('CIMKE','magyar').split(',')); NYELV=os.environ.get('NYELV') or None
DM={x[0]:x for x in A._DM_FELULETEK}; ALAP=set(A._alap_feladat_peldak(ES)); hiba=[]
Q=(lambda s:f'«{s}»') if ES else (lambda s:f'„{s}”')
def fel(sor,g,hol):
    t,_,m=sor.partition('|'); r=random.Random(sor)
    if t=='v':
        k,_,o=m.partition('|'); o=[x.strip() for x in o.split(';')]
        if len(o)<2 or len(set(o))!=len(o): hiba.append(f'{hol} v: {sor}')
        jo=o[0]; r.shuffle(o); tip,mit='valaszt',(f"Pregunta: {Q(k)} Opciones: [{', '.join(map(Q,o))}]. Correcta: {Q(jo)}." if ES else f"Kérdés: {Q(k)} Opciók: [{', '.join(map(Q,o))}]. Helyes: {Q(jo)}.")
    elif t=='i':
        L=[]
        for x in m.split(';'):
            if x[-1] not in '+-': hiba.append(f'{hol} i: {x}')
            L.append(f"{x[:-1]} ({('verdadero' if ES else 'igaz') if x[-1]=='+' else ('falso' if ES else 'hamis')})")
        tip,mit='igazhamis',('afirmaciones: ' if ES else 'állítások: ')+'; '.join(L)+'.'
    elif t=='p':
        P=[x.split('=',1) for x in m.split(';')]
        if any(len(x)!=2 for x in P) or len(P)<2 or len({x[1] for x in P})!=len(P): hiba.append(f'{hol} p: {sor}')
        tip,mit='parosit','parok: ['+', '.join('['+','.join(map(Q,x))+']' for x in P)+'].'
    elif t=='c':
        k,_,o=m.partition('|'); C=[x.split(':',1) for x in o.split(';')]
        if any(len(x)!=2 for x in C) or len(C)<2: hiba.append(f'{hol} c: {sor}')
        tip,mit='csoport',(f"Pregunta: {Q(k)} Grupos: " if ES else f"Kérdés: {Q(k)} Csoportok: ")+'; '.join(f"{Q(a)} → {', '.join(Q(z.strip()) for z in re.split(r',(?! )',b))}" for a,b in C)+'.'
    elif t=='o':
        if len(set(m.split(';')))!=len(m.split(';')) or len(m.split(';'))>6: hiba.append(f'{hol} o: ismétlődő vagy 6-nál több elem (ismétlődésnél e| kell): {sor}')
        tip,mit='sorrend',('elementos en orden correcto: ' if ES else 'elemek helyes sorrendben: ')+'['+', '.join(map(Q,m.split(';')))+'].'
    elif t=='h': tip,mit='hallas','szavak: ['+', '.join('['+','.join(map(Q,x.split('=',1)))+']' for x in m.split(';'))+'].'
    elif t=='e': tip,mit='epito',('elementos en orden: ' if ES else 'elemek sorrendben: ')+'['+', '.join(map(Q,m.split(';')))+'].'
    elif t=='b': tip,mit='parbeszed',('diálogo: ' if ES else 'párbeszéd: ')+m
    else: tip,mit=t,m
    if tip in DM:
        d=DM[tip]
        if '*' not in d[1] and not CIMKE&set(d[1]): hiba.append(f'{hol}: {tip} nem ehhez a tárgyhoz')
        if not d[2]<=g<=d[3]: hiba.append(f'{hol}: {tip} csak {d[2]}–{d[3]}. évf.')
        if ES and not (d[5] or '').strip(): hiba.append(f'{hol}: {tip} nincs ES')
    elif tip not in ALAP: hiba.append(f'{hol}: ismeretlen típus {tip}')
    return {'feladat':tip,'feladat_mit':mit}
adat={}
for f in sys.argv[4:]:
    g=tid=None
    for n,s in enumerate(open(f,encoding='utf-8'),1):
        s=s.rstrip('\n')
        if not s.strip(): continue
        if s[0]=='#': g=int(s[1:]); adat[g]={}
        elif s[0]=='@': tid=s[1:].strip(); adat[g][tid]=[]
        elif s.startswith('S|'):
            r=s.split('|')
            if len(r)!=5: hiba.append(f'{f}:{n} S mezők: {len(r)}')
            L=adat[g][tid]; L.append({'cim':r[1],'mit':r[2],'epul':[len(L)] if L else [],'pelda':r[3],'kerdes':r[4],'gyakorlo':[]})
        else:
            x=fel(s,g,f'{f}:{n}'); l=adat[g][tid][-1]
            if 'feladat' in l: l['gyakorlo'].append(x)
            else: l.update(x)
for g,T in adat.items():
    kat=G(KULCS,g,language=NYELV)['topic_catalog']; ki=[]
    if set(T)!={t['id'] for t in kat}: hiba.append(f'{g}. évf.: témák eltérnek: {sorted(T)} / {[t["id"] for t in kat]}')
    for t in kat:
        L=T.get(t['id']) or []
        for i,l in enumerate(L):
            if 'feladat' not in l: hiba.append(f'{g}/{t["id"]}/{i+1} nincs feladat')
            if not l['gyakorlo']: hiba.append(f'{g}/{t["id"]}/{i+1} nincs gyakorlo: {l["cim"]}')
        L=[{k:l.get(k) for k in ('cim','mit','epul','pelda','kerdes','feladat','feladat_mit','gyakorlo')} for l in L]
        ki.append({'temakor_id':t['id'],'temakor':t['name'],'ujjlenyomat':oraterv.ujjlenyomat(t.get('text') or ''),'lepesek':L,'tenyellenorzes':{'modell':'claude','javitasok':[],'gyanus_maradt':[]}})
    f=oraterv.fajlnev(KULCS,g,NYELV).name; os.makedirs('/mnt/user-data/outputs/TutorIA/oratervek',exist_ok=True)
    d={'tantargy_fajl':KULCS,'tantargy':NEV,'evfolyam':g,'nyelv':NYELV,'keszult':'2026-12-25','keszito_modell':'claude (kézzel, a tanterv szövege alapján; Sándor kérésére, 2026-12-25)','temakorok':ki}
    for h in ('/mnt/user-data/outputs/TutorIA/oratervek/','/tmp/claude-0/run/oratervek/'): json.dump(d,open(h+f,'w',encoding='utf-8'),ensure_ascii=False,indent=None)
    ld=[len(oraterv.prompt_blokk(oraterv.lepesek(KULCS,g,NYELV,t),spanyol=ES)) for t in kat]; print(f, 'témák',len(kat),'lépés',sum(len(x['lepesek']) for x in ki),'prompt',min(ld),'–',max(ld))
print('HIBÁK',len(hiba)); print('\n'.join(hiba))
