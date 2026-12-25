# FELADAT-PRÓBA az óratervekhez: minden rövid jelölésből igazi <FELADAT> lesz, és a program VALÓDI ellenőrzőjén megy át.
# Ami itt None vagy csonka, azt a gyerek sosem látná (a feladat némán kimaradna).   python3 felproba.py <es 0/1> fájl…
import sys, re, json, os, logging
RUN = os.environ.get('RUN', '/tmp/claude-0/run'); sys.path.insert(0, RUN)
os.environ.update(DATABASE_URL='sqlite:////tmp/claude-0/run/t3.db', SECRET_KEY='x', OPENAI_API_KEY='sk-x', PROBA_OLDAL='1'); logging.disable(logging.CRITICAL)
import app as A
ES = sys.argv[1] == '1'
IDE = r'[„“«"]([^”»"]*)[”»"]'
KULCS = {'szó': 'szo', 'palabra': 'szo', 'kép': 'kep', 'kérdés': 'kerdes', 'pregunta': 'kerdes', 'szavak': 'szavak', 'palabras': 'szavak', 'szám': 'szam', 'rész': 'resz', 'idő': 'ido',
         'ruhák': 'ruhak', 'silabas': 'szotagok', 'frases': 'mondatok', 'personajes': 'x', 'évek': 'evek'}
def lista(s): return [[(int(b[1]) if re.fullmatch(r'\s*-?\d+\s*', b[1]) else b[1].strip(' „”«»')) if i else b[0].strip(' „”«»') for i in (0, 1)] for b in re.findall(r'\[([^\[\],]*(?:,(?=\s)[^\[\],]*)*?),\s*([^\[\]]*?)\]', s)]
def par(s):   # [[„a”,„b”],…]
    ki = []
    for b in re.findall(r'\[((?:[„«][^”»]*[”»]|[^\[\]„«])*)\]', s[s.index('['):][1:]):
        q = re.findall(r'[„«]([^”»]*)[”»]|([^,„«”»\s][^,„«”»]*)', b); q = [(x or y).strip() for x, y in q if (x or y).strip()]
        if len(q) >= 2: ki.append(q[:2])
    return ki
def adat(t, m):
    if t == 'i': return {'tipus': 'igazhamis', 'allitasok': [[x[:-1], x[-1] == '+'] for x in m.split(';')]}, len(m.split(';'))
    if t == 'p': return {'tipus': 'parosit', 'parok': [x.split('=', 1) for x in m.split(';')]}, None
    if t == 'c':
        k, _, o = m.partition('|'); C = [x.split(':', 1) for x in o.split(';')]; E = [[z.strip(), i] for i, (a, b) in enumerate(C) for z in re.split(r',(?! )', b)]
        return {'tipus': 'csoport', 'kerdes': k, 'csoportok': [a for a, b in C], 'elemek': E}, len(E)
    if t == 'o': return {'tipus': 'sorrend', 'elemek': m.split(';')}, None
    if t == 'h': return {'tipus': 'hallas', 'szavak': [x.split('=', 1) for x in m.split(';')]}, None
    if t == 'b':
        s = re.split(r'\s*–\s*B:\s*', m, maxsplit=1); op = [re.sub(r'\s*\((jó|correcta)\)', '', x).strip() for x in s[1].split(' / ')]
        return {'tipus': 'parbeszed', 'sorok': [{'ki': 'A', 'szoveg': re.sub(r'^A:\s*', '', s[0])}, {'ki': 'B', 'opciok': op, 'jo': 0}]}, None
    d = {'tipus': t}
    if t == 'e': return {'tipus': 'epito', 'elemek': m.split(';')}, None
    if t in ('diktalas', 'epito'): return {'tipus': t, {'epito': 'elemek'}.get(t, 'mondatok'): re.findall(IDE, m)}, None
    if t in ('v', 'szovegertes', 'szoveg', 'jelenet', 'szam', 'video'): return None, None
    if m.strip() == '—': return d, None
    if t == 'hibavadasz': d.update(szoveg=re.search(IDE, m).group(1), hibak=par(m[m.index('['):]))
    elif t in ('okozat', 'idorend', 'idovonal', 'memoria', 'koltoikep'): d[{'okozat': 'parok', 'memoria': 'parok', 'koltoikep': 'peldak'}.get(t, 'esemenyek')] = par(m)
    elif t == 'ragozas': d.update(ige=re.search(IDE, m).group(1), sorok=par(m))
    elif t == 'kivolt':
        a, b = re.split(r'(?:opciók|opciones):', m); op = re.findall(IDE, b); jo = re.search(r'\(([^()]*)\)\s*$', m).group(1); d.update(nyomok=[x for x in re.findall(r'[„«]((?:[^”»“]|“[^”]*”)*)[”»]', a)], opciok=op, jo=op.index(jo))
    elif t == 'erzelem':
        F = {'örül': 'orul', 'szomorú': 'szomoru', 'meglepődik': 'meglepodik', 'gondolkodik': 'gondolkodik', 'büszke': 'buszke'}
        d['helyzetek'] = [[a.strip(' ;'), F.get(b, re.sub('a$', 'o', b))] for a, b in re.findall(r'([^()]+)\(([^()]+)\)', m.split(':', 1)[1])]
    elif t == 'skala': d['allitasok'] = re.findall(IDE, m)
    elif t == 'hianyzo':
        a, b = re.split(r'(?:szavak|opciones):', m); d.update(mondat=re.search(IDE, a).group(1), szavak=[x.strip(' „”«»') for x in re.search(r'\[(.*?)\]', b).group(1).split(',')])
    elif t == 'igeido':
        op = [x.strip() for x in re.search(r'\[(.*?)\]', m).group(1).split(',')]; d.update(mondat=re.search(IDE, m).group(1), opciok=op, jo=op.index(re.search(r'(?:jó|correcta): (.*)$', m).group(1).strip()), ido='mult')
    elif t == 'mondatresz':
        x = {}; mo = re.search(IDE, m).group(1); r = re.split('r[ée]szek:', m)[-1] if re.search('r[ée]szek:', m) else m[m.index(mo) + len(mo) + 1:]
        for k, v in re.findall(r'(\w+):\s*([^;]+)', r): x[k] = [y.strip() for y in v.split(',')]
        d.update(mondat=mo, reszek=x)
    elif t == 'diagram': d.update(cim=re.search(IDE, m).group(1), adatok=par(m))
    elif t in ('szokoz',): d['mondatok'] = re.findall(IDE, m)
    elif t in ('szazad', 'szervek'): d[{'szazad': 'evek'}.get(t, 'szervek')] = [x.strip() for x in re.search(r'\[(.*?)\]', m).group(1).split(',')]
    elif t == 'oltoz': d['ruhak'] = [[y.strip() for y in x.split(',')] for x in re.findall(r'\[([^\[\]]+)\]', m)]
    elif t == 'nagybetu': d.update(mondat=re.search(IDE, m).group(1), nagy=json.loads(re.search(r'\[[\d, ]+\]', m).group(0)))
    else:
        for k, v in re.findall(r'([\wáéíóöőúüű_]+):\s*(\[[^\]]*\]|[„«][^”»]*[”»]|.*?)(?=,\s*[\wáéíóöőúüű_]+:|$)', m):
            v = v.strip(' .'); k = KULCS.get(k, k)
            if v.startswith('['): v = [x.strip(' „”«»') for x in v[1:-1].split(',')]; v = ['' if x == '–' else x for x in v]
            else: v = v.strip('„”«»')
            d[k] = v
    return d, None
ossz = rossz = 0
for f in sys.argv[2:]:
    g = 1
    for n, s in enumerate(open(f, encoding='utf-8'), 1):
        s = s.rstrip('\n')
        if s[:1] == '#': g = int(s[1:]); continue
        if not s or s[0] == '@' or s.startswith('S|'): continue
        t, _, m = s.partition('|'); ossz += 1
        if t == 'v':
            o = m.partition('|')[2].split(';')
            if any(len(x) > 90 for x in o): print(f'{f}:{n} v hosszú opció'); rossz += 1
            continue
        try: d, db = adat(t, m)
        except Exception as x: print(f'{f}:{n} {t} NEM OLVASHATÓ {x!r}: {s[:150]}'); rossz += 1; continue
        if d is None: continue
        ki = A._feladat_parse_belso('<FELADAT>' + json.dumps(d, ensure_ascii=False) + '</FELADAT>', grade=g, es_tanterv=ES)
        if ki is None: print(f'{f}:{n} ELDOBNÁ: {s[:230]}'); rossz += 1
        elif t == 'c' and len(ki['elemek']) != db: print(f'{f}:{n} kártya kimarad: {[e[0] for e in d["elemek"] if len(e[0]) > 36]}'); rossz += 1
        elif t in ('p', 'o', 'e', 'idovonal') and json.dumps(sorted(map(str, ki.get('parok') or ki.get('elemek') or ki.get('esemenyek')))) != json.dumps(sorted(map(str, [[str(y).strip() for y in x] if isinstance(x, list) and t == 'p' else ([x[0], int(x[1])] if t == 'idovonal' else x.strip()) for x in (d.get('parok') or d.get('elemek') or d.get('esemenyek'))]))): print(f'{f}:{n} CSONKA: {s[:200]}'); rossz += 1
print('feladat', ossz, 'hibás', rossz)
