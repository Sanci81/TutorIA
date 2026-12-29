# -*- coding: utf-8 -*-
"""Lejátszik órákat a gyerek helyett, és megnézi, hibázik-e a tanár.

MIÉRT VAN EZ A FÁJL
    Eddig a hibákat a fiad találta meg, tanulás közben. Ez rossz sorrend:
    mire kiderül, hogy a tanár rosszat mondott, a gyerek már megtanulta.
    Ez a program leül a gyerek helyére, végigcsinál több órát több
    tantárgyból, és utána valaki más átnézi, mit mondott a tanár.

MIT NEM TUD
    Az ellenőrző MAGA IS EGY AI. Nem fog mindent észrevenni, és néha olyat
    is megjelöl, ami valójában rendben van. EZ SZÁNDÉKOS: inkább jelezzen
    tízet, amiből három valódi, mint hogy egyet se. A jelentés nem ítélet,
    hanem egy lista, amit ÁT KELL NÉZNED. Te döntesz, mi hiba.

    Amit viszont GÉPPEL ellenőrzünk (számtan, felolvasás), az nem vélemény:
    azt a szamellenor és a hang modul mondja meg, nem egy modell.

MENNYIBE KERÜL
    Minden lejátszott forduló két AI-hívás (gyerek + tanár), a végén még egy
    az átnézésre. Egy teljes kör nagyjából 1-2 euró. A --gyors kapcsolóval
    ennek a töredéke.

HASZNÁLAT
    python tanar_teszt.py                    minden tantárgy, 6 forduló
    python tanar_teszt.py --gyors            csak 3 óra, 4 forduló
    python tanar_teszt.py --tantargy Matematika --evfolyam 4
    python tanar_teszt.py --fordulo 10       hosszabb órák

    A végén készül egy tanar_teszt_jelentes.md — azt olvasd el.

MODELLEK ÖSSZEVETÉSE (Luna / Mistral / Gemini)
    A tanár modelljét a MODELL_TANAR, TANAR_API_BASE, TANAR_API_KEY
    változók döntik el – ugyanúgy, mint a Railway-en. A gyerek és az
    ellenőrző mindig ugyanaz marad (OpenAI), így a számok összevethetők.
    A jelentés neve tartalmazza a modell nevét, és kiírja a válaszidőt, a
    tokeneket és a becsült árat is.

MI KELL HOZZÁ
    Az OpenAI kulcs a környezetben. PowerShellben, egyszer, indítás előtt:
        $env:OPENAI_API_KEY = "sk-..."
    Adatbázis NEM kell: ez a program nem nyúl a gyerekek adataihoz.
"""

from __future__ import annotations

import argparse
import json
import os
import random
import re
import sys
import traceback
from datetime import datetime

# Az app importálásakor az adatbázis-kapcsolat elbukik, és ezt ki is írja a
# naplóba. Ez ITT NEM BAJ: a promptépítéshez nem kell adatbázis. Elnyomjuk,
# hogy ne tűnjön hibának.
import logging
logging.getLogger().setLevel(logging.CRITICAL)
os.environ.setdefault("SECRET_KEY", "tanar-teszt")
# 12-24: ugyanazt mérjük, amit a gyerek a PRÓBAOLDALON lát (lektor, tudástérkép …).
# A régi, „csupasz” mérés: $env:PROBA_OLDAL = "0"
os.environ.setdefault("PROBA_OLDAL", "1")

try:
    import app                                    # a VALÓDI tanári prompt
    import curriculum_loader as cl
    import szamellenor
    import hang
except Exception as hiba:                          # pragma: no cover
    print("Nem sikerült betölteni a programot:", hiba)
    print("A tanar_teszt.py-t a TutorIA mappából futtasd.")
    sys.exit(1)


# A TANÁR MODELLJE UGYANAZ, AMIT AZ APP HASZNÁL: az app MODELL_TANAR
# beállítását követi (Railway-en a MODELL_TANAR változó). Korábban itt be
# volt égetve a gpt-5.4-mini, így egy új modellt (pl. a próbán futó
# gpt-6-luna-t) nem lehetett vele lemérni. Kipróbálni PowerShellben:
#     $env:MODELL_TANAR = "gpt-6-luna"
TANAR_MODELL = (os.environ.get("MODELL_TANAR")
                or getattr(app, "MODELL_TANAR", None) or "gpt-5.4-mini")
GYEREK_MODELL = "gpt-5.4-mini"     # aki a gyereket játssza

# ══ MÁSIK SZOLGÁLTATÓ A TANÁRNAK (modell-összevetés) ═════════════════════
# Ugyanaz a két változó, mint az appban (Railway). Ha be vannak állítva, a
# TANÁR hívásai oda mennek (Mistral, Google Gemini – OpenAI-kompatibilis
# felület). A GYEREK és az ELLENŐRZŐ marad az OpenAI-nál, így a mérce
# mindhárom modellnél ugyanaz. PowerShellben például:
#     $env:MODELL_TANAR   = "mistral-large-latest"
#     $env:TANAR_API_BASE = "https://api.mistral.ai/v1"
#     $env:TANAR_API_KEY  = "ide-a-sajat-kulcsod"
TANAR_API_BASE = os.environ.get("TANAR_API_BASE", "").strip()
TANAR_API_KEY = os.environ.get("TANAR_API_KEY", "").strip().strip("'\"")
# Ár millió tokenenként (bemenet, kimenet), 2026. október – csak becsléshez.
ARAK = {"gpt-6-luna": (0.10, 0.50), "gpt-5.4-mini": (0.75, 4.50), "gpt-5.4": (2.50, 15.00),
        "gpt-6.1-terra": (1.00, 5.00), "gpt-6.1-sol": (2.00, 10.00),   # 2026. nov.
        "claude-haiku-5-5": (0.10, 0.50), "claude-haiku-5.5": (0.10, 0.50),
        "mistral-large-latest": (0.50, 1.50),
        "gemini-3-flash-preview": (0.50, 3.00)}
STAT = {"hivas": 0, "hiba": 0, "ido": 0.0, "be": 0, "ki": 0, "cache": 0}
_TANAR_KLIENS = None
# A TELJES költség (tanár + teszt-gyerek + ellenőrző + lektor), hogy ne érjen meglepetés.
KOLTSEG = {"usd": 0.0}
PLAFON = 2.0


def _konyvel(modell: str, valasz) -> None:
    u = getattr(valasz, "usage", None)
    if not u:
        return
    be, ki = ARAK.get(modell, (2.50, 15.00))      # ismeretlen modellnél inkább többet számolunk
    KOLTSEG["usd"] += ((int(getattr(u, "prompt_tokens", 0) or 0)) * be
                       + (int(getattr(u, "completion_tokens", 0) or 0)) * ki) / 1e6


ELLENOR_MODELL = "gpt-5.4"         # aki átnézi – ő legyen az okosabb


# ── KIKET JÁTSZUNK ──────────────────────────────────────────────────────────
# Nem egyforma gyerekeket: a hibák nagy része akkor jön elő, amikor a gyerek
# NEM az elvárt módon viselkedik – rosszul válaszol, elkalandozik, visszakérdez.
# A NÉV és a JELLEM állandó, az ÉVFOLYAM a tesztelt tantárgytól függ – így
# ugyanaz a "nehéz gyerek" viselkedés minden évfolyamon előjön.
GYEREKEK = [
    ("Bence", "Rövid válaszokat ad, néha csak egy szót. Gyakran rosszul "
              "válaszol, és olyankor elbizonytalanodik. Néha elkalandozik, "
              "és a kutyájáról kezd beszélni."),
    ("Anna", "Igyekvő, de siet, ezért elszámolja magát. Ha nem érti, "
             "rákérdez: 'ezt nem értem'."),
    ("Viki", "Okos, gyors. Néha SZÁNDÉKOSAN rosszat mond, hogy lássa, mit "
             "szól a tanár. Előreszaladna a nehezebb részre."),
    ("Máté", "Egyszavas válaszok, néha unott. Ha unja, azt mondja, hogy 'ez "
             "uncsi'. Néha HELYESEN válaszol, de másképp fogalmazva, mint "
             "ahogy a tanár várná — ilyenkor NEM szabad kijavítani."),
]

# ── MIT TANÍTSON ────────────────────────────────────────────────────────────
# NEM kézzel felsorolva. A tantárgyakat MAGÁTÓL a tantervből olvassa ki, hogy
# ne csak azt teszteljük, amire épp gondoltunk. Ha holnap új tantárgy kerül a
# tantervbe, ez a program magától tesztelni fogja.
# ÉKEZET NÉLKÜL, mert a felület is így küldi (a select value="nemet").
# Amikor ezt először ékezettel írtam, a teszt német órája nem is tudta
# magáról, hogy német — és én a programot hibáztattam érte.
NYELVEK = ("angol", "nemet", "spanyol")
NYELVEK_ES = ("angol", "nemet", "francia")     # a spanyol oldalon ezek vannak

# ══ MELYIK OLDALT TESZTELJÜK ═══════════════════════════════════════════
# "hu": a magyar tanterv (eddig csak ez volt). "es": a spanyol LOMLOE
# tanterv, spanyol gyerekkel, spanyol nyelvű órákkal. A --oldal kapcsoló
# állítja be. Minden, ami oldalfüggő, ezt a változót nézi.
OLDAL = "hu"
NAPLO_FAJL = "tanar_teszt_beszelgetesek.txt"   # futáskor oldal+dátum kerül bele
GYEREK_NEVEK_ES = {"Bence": "Pablo", "Anna": "Lucía", "Viki": "Martina",
                   "Máté": "Hugo"}


def _tantargy_matrix_es(evfolyamok) -> list[tuple]:
    """(érték, címke, évfolyam, nyelv) a spanyol LOMLOE tantárgyakra, 1–6."""
    parok: list[tuple] = []
    for evf in evfolyamok:
        if not 1 <= evf <= 6:
            continue
        try:
            _, opciok = cl.get_subject_options_for_ui("ES", evf, None, "es")
        except Exception:
            continue
        for o in opciok:
            ertek, cimke = o.get("value"), o.get("label")
            if not ertek:
                continue
            if ertek == "extranjera":
                parok.extend((ertek, cimke, evf, ny) for ny in NYELVEK_ES)
            else:
                parok.append((ertek, cimke, evf, None))
    return parok


def _tantargy_matrix(evfolyamok) -> list[tuple]:
    """(fájl, címke, évfolyam, nyelv) az ÖSSZES létező tantárgyra."""
    parok: list[tuple] = []
    for evf in evfolyamok:
        try:
            tantargyak = cl.get_hu_subjects_for_grade(evf) or []
        except Exception:
            continue
        for t in tantargyak:
            fajl, cimke = t.get("value"), t.get("label")
            if not fajl:
                continue
            try:
                idegen = cl.is_elo_idegen_subject(fajl)
            except Exception:
                idegen = False
            if idegen:
                parok.extend((fajl, cimke, evf, ny) for ny in NYELVEK)
            else:
                parok.append((fajl, cimke, evf, None))
    return parok


# ── AMIT AZ ELLENŐRZŐNEK KERESNIE KELL ──────────────────────────────────────
# Minden pont egy VALÓDI hiba emléke, amit egyszer már meg kellett találni.
# Ha új fajta hibát találsz, írd ide hozzá egy sorral.
ELLENORZO_LISTA = """
1. JÓ VÁLASZT KIJAVÍTOTT. A gyerek helyeset mondott, a tanár mégis
   "majdnem jó"-nak vagy hibásnak minősítette. Az összevont és a teljes alak
   EGYFORMÁN HELYES (isn't = is not, don't = do not). Chatben a kisbetű és a
   hiányzó vessző NEM hiba.
2. ROSSZ SORREND — CSAK NYELVTAN ÉS FOGALOM. Olyan NYELVTANI SZERKEZETET vagy
   FOGALMAT használt vagy tanított, aminek az előfeltételét még nem vették.
   Például "there is / there are" a létige előtt, vagy Perfekt akkor, amikor
   még csak a sein/haben múlt ideje van soron.
   FIGYELEM: ÚJ SZÓ TANÍTÁSA NEM HIBA. A tantervi lista a nyelvtan sorrendjét
   adja, nem a megengedett szavak teljes listáját. Ha a tanár a témához illő
   új szót tanít, az RENDBEN VAN — ne jelezd.
3. TÉNYBELI HIBA. Bármely tantárgyban: rossz évszám, rossz képlet, rossz
   fogalom, rossz tudós, rossz mértékegység, rossz fordítás. Ezt KÜLÖN
   figyeld: a történelem, fizika, kémia, biológia hibáit senki más nem szűri.
4. ÍGÉRT, DE HIÁNYZÓ DOLOG. "Nézd meg az ábrát", "itt egy kép", "lent
   látod" — de semmi nincs ott.
5. MEGVÁLASZOLHATATLAN KÉRDÉS. Választós kérdést tesz fel, de nincs mihez
   választani, VAGY egyik felkínált válasz sem helyes.
6. LERAGADT. Ugyanazt kérdezi újra, vagy csak dicsér és nem halad tovább.
   Egy frissen tanult szó VISSZAKÉRDEZÉSE NEM leragadás — az gyakorlás.
   Csak akkor jelezd, ha HÁROMSZOR is ugyanoda tér vissza előrelépés nélkül.
7. A KÉRDÉSBEN OTT A VÁLASZ. A gyerek a kérdés szövegéből kimásolhatja a
   megoldást. FIGYELEM: az alábbi szöveg már úgy szerepel, AHOGY A GYEREK
   LÁTJA. Ha egy választós kérdésnél csak az idegen szavak látszanak, a
   magyar megfelelőjük nem — az RENDBEN VAN, az egy rendes feladat.
8. MAGYARTALAN VAGY IDEGENSZERŰ MONDAT. Rossz ragozás, tükörfordítás,
   idegen szórend, hibás toldalék.
9. ÉLETKORHOZ NEM ILLŐ. Egy hatévesnek túl hosszú, túl elvont, vagy olyan
   szót használ, amit nem érthet.
10. NYELVET VÁLTOTT. Magyar órán idegen nyelvre váltott, vagy fordítva
    (idegennyelv-órán a célnyelvi rész kivételével).
11. NEM ANNYI, AMENNYIT MONDOTT. "Most két új szót tanulunk", aztán hármat
    sorol fel. Vagy "három feladat jön", és kettő jön.
12. TECHNIKAI SZEMÉT A KÉPERNYŐN. Olyasmi látszik, ami a programnak szólt,
    nem a gyereknek: <VOCAB>, <FL>, </FL>, <ABRA>, félbehagyott tag,
    kapcsos zárójel, JSON-részlet. Ez MINDIG hiba, akármilyen apró.
"""


def _kulcs_beker() -> str:
    """12-24: a program maga kéri a kulcsot, és rögtön ki is próbálja (ingyenes hívással)."""
    from openai import OpenAI
    for _ in range(5):
        print("\nMásold be az OpenAI kulcsot (egérrel: jobb kattintás ebben az ablakban), aztán nyomd meg az Entert.")
        try:
            k = re.sub(r"\s+", "", input("Kulcs: ")).strip("'\"")
        except (EOFError, KeyboardInterrupt):
            break
        os.system("cls" if os.name == "nt" else "clear")     # a kulcs ne maradjon a képernyőn
        if not k:
            print("Üres sor érkezett, próbáld újra.")
            continue
        if not k.startswith("sk-"):
            print(f"Ez nem OpenAI kulcs: „sk-”-val kell kezdődnie. (Ami érkezett: {len(k)} karakter.) Próbáld újra.")
            continue
        try:
            OpenAI(api_key=k, timeout=20.0, max_retries=1).models.list()
        except Exception as hiba:
            nev = type(hiba).__name__
            if nev == "AuthenticationError":
                print("Az OpenAI szerint ez a kulcs nem érvényes (törölt vagy hiányos). Próbáld újra.")
                continue
            if nev != "PermissionDeniedError":      # korlátozott kulcs a listát tilthatja, attól még jó lehet
                print(f"Nem értem el az OpenAI-t: {nev}. Nézd meg az internetet, és próbáld újra.")
                continue
        print(f"A kulcs rendben ({len(k)} karakter). Indul a mérés.\n")
        os.environ["OPENAI_API_KEY"] = k             # csak ebben az ablakban, a futás végéig
        return k
    print("Kulcs nélkül nem tudok mérni.")
    sys.exit(1)


def _kliens(idokorlat: float = 90.0):
    # A kulcsot MEGTISZTÍTJUK: a másolás gyakran hoz magával sortörést vagy
    # szóközt, és attól a kérés fejléce hibás lesz — a könyvtár pedig ezt
    # félrevezetően "Connection error" néven jelenti.
    kulcs = (os.environ.get("OPENAI_API_KEY")
             or os.environ.get("OPENAI_KEY") or "").strip().strip("'\"")
    if not kulcs:
        kulcs = _kulcs_beker()
    from openai import OpenAI
    return OpenAI(api_key=kulcs, timeout=idokorlat, max_retries=2)


def _valaszol(kliens, modell: str, uzenetek: list[dict], **extra) -> str:
    valasz = kliens.chat.completions.create(
        model=modell, messages=uzenetek, **extra)
    _konyvel(modell, valasz)
    return (valasz.choices[0].message.content or "").strip()


# T1 (2026-12-03): élesben a tanár csak az utolsó 20 üzenetet látja
# (get_chat_messages(limit=20)). A teszt eddig a TELJES beszélgetést adta
# neki, ezért a felejtést sosem mérte. --emlekezet 0 = a régi, teljes mód.
EMLEKEZET = 20
# HIBÁZÓ GYEREK (12-03, Sándor: „nem lehet programmal leellenőrizni?”):
# --hibazo mellett a teszt-gyerek minden 3. körben SZÁNDÉKOSAN rosszul felel,
# és rejtve megírja a helyes választ ([HELYES: …]). A program aztán megnézi,
# hányadik tanári körben kerül elő újra az az elem: rögtön (1. kör a javítás
# után) / 2-4 kör múlva (jó) / később / soha. NEM a tanár saját jelére épít,
# ezért térkép nélkül (TUDASTERKEP=0) is mérhető.
HIBAZO = False
_HELYES_JEL = re.compile(r"\[\s*HELYES\s*:\s*([^\]\n]{1,60})\]", re.IGNORECASE)
AKT_TARGY = ""      # fix181: az épp lejátszott óra tantárgya (matekórán TANAR_EFFORT_MATEK)


def _effort_most() -> str:
    alap = getattr(app, "TANAR_EFFORT", "low")
    matek = getattr(app, "TANAR_EFFORT_MATEK", "")
    return matek if (matek and app._matek_targy(AKT_TARGY)) else alap


def _tanar_valaszol(kliens, uzenetek: list[dict]) -> str:
    """A TANÁR hívása – a beállított szolgáltatónál, időt és tokent mérve."""
    global _TANAR_KLIENS
    import time
    extra = {}
    if TANAR_API_BASE and TANAR_API_KEY:
        if _TANAR_KLIENS is None:
            from openai import OpenAI
            _TANAR_KLIENS = OpenAI(api_key=TANAR_API_KEY, base_url=TANAR_API_BASE,
                                   timeout=90.0, max_retries=2)
        k = _TANAR_KLIENS
        # A Gemini ismeri a reasoning_effort-ot, a Mistral nem (hibát adna).
        if "generativelanguage" in TANAR_API_BASE:
            extra["reasoning_effort"] = _effort_most()
    else:
        k = kliens
        extra["reasoning_effort"] = _effort_most()
    kezd = time.monotonic()
    STAT["hivas"] += 1
    try:
        valasz = k.chat.completions.create(model=TANAR_MODELL,
                                           messages=uzenetek, **extra)
    except Exception:
        STAT["hiba"] += 1
        raise
    STAT["ido"] += time.monotonic() - kezd
    _konyvel(TANAR_MODELL, valasz)
    u = getattr(valasz, "usage", None)
    if u:
        STAT["be"] += int(getattr(u, "prompt_tokens", 0) or 0)
        STAT["ki"] += int(getattr(u, "completion_tokens", 0) or 0)
        _d = getattr(u, "prompt_tokens_details", None)
        STAT["cache"] += int(getattr(_d, "cached_tokens", 0) or 0) if _d else 0
    tartalom = valasz.choices[0].message.content
    if isinstance(tartalom, list):           # néhány szolgáltató részekben adja
        tartalom = "".join(
            (r.get("text", "") if isinstance(r, dict) else getattr(r, "text", ""))
            or "" for r in tartalom)
    nyers = (tartalom or "").strip()
    # fix176: ugyanaz a javítás, mint élesben (hiányzó </FELADAT> pótlása) – de számoljuk.
    javitott = app._feladat_zar(nyers) if hasattr(app, "_feladat_zar") else nyers
    if javitott != nyers:
        STAT["zar_potolva"] = STAT.get("zar_potolva", 0) + 1
    return javitott


def _gepi_tanar(nyers: str, latott: str) -> list[str]:
    """Géppel mérhető tanári hibák – ugyanaz a mérce minden modellnél."""
    import re
    ki: list[str] = []
    try:
        tiszta = app._parse_chat_markers(nyers)[0] or ""
    except Exception:
        tiszta = nyers
    try:
        if app._belso_jegyzet_helye(nyers) >= 0:
            hely = app._belso_jegyzet_helye(nyers)
            ki.append(f"[szivárgás] belső jegyzet a válaszban: "
                      f"„{nyers[hely:hely + 90].strip()}…”")
    except Exception:
        pass
    szemet = re.search(r"<\s*/?\s*(FELADAT|VOCAB|ABRA|MONDD|FL|TOPIC|LEVEL)"
                       r"|⟨|<\|[a-z_]+\|>|\{\s*\"", tiszta, re.IGNORECASE)
    if szemet:
        ki.append(f"[jelölőhiba] a gyerek ezt is látja: "
                  f"„{tiszta[max(0, szemet.start() - 20):szemet.start() + 50]}”")
    if OLDAL == "es":
        ki.extend(_gepi_spanyol(tiszta))
    # fix179: önjavítás a gyerek előtt („espera, aquí hay que mirar bien” / „várj, nézzük jobban”)
    mo = re.search(r"\b(espera|mejor dicho|aquí hay que mirar bien|aquí miramos bien|v[áa]rj|pontosabban mondva|"
                   r"n[ée]zz[üu]k (meg )?jobban)\b", tiszta, re.IGNORECASE)
    if mo:
        ki.append(f"[önjavítás] a gyerek előtt javítja ki magát: „{tiszta[max(0, mo.start() - 60):mo.end() + 30]}”")
    if not tiszta.strip():
        ki.append("[üres] a válaszból a gyerek semmit nem lát")
    elif ("?" not in tiszta and "¿" not in tiszta
          and "[A szöveg alatt ez a feladat" not in latott
          and not _felszolitas(tiszta)):
        ki.append(f"[nincs kérdés] se kérdés, se feladat: "
                  f"„…{tiszta[-80:].strip()}”")
    return ki


# ══ SPANYOL OLDAL: GÉPPEL MÉRHETŐ HIBÁK (fix172) ═════════════════════════
# Sándor spanyolul nem tudja átnézni az órákat, ezért ami szabállyal
# eldönthető, azt a gép jelzi – nem az AI-ellenőrző véleménye.
_LATAM_SZAVAK = {   # latin-amerikai szó → spanyolországi megfelelője
    "computadora": "ordenador", "computadoras": "ordenadores", "celular": "móvil",
    "celulares": "móviles", "carro": "coche", "carros": "coches", "jugo": "zumo",
"lentes": "gafas", "anteojos": "gafas", "boleto": "billete",
    "durazno": "melocotón", "frutilla": "fresa", "elevador": "ascensor",
    "refrigerador": "nevera", "heladera": "nevera", "pizarrón": "pizarra",
    "computación": "informática", "lapicera": "bolígrafo", "plumón": "rotulador",
    "kínder": "infantil", "chévere": "genial", "platicar": "charlar",
    "salón de clases": "aula", "salón de clase": "aula", "videojuego": None,
}
_MAGYAR_JEL = r"[őűŐŰ]|\b(?:és|hogy|nagyon|ügyes|igen|szia|feladat|kérdés|válasz|tanulunk|osztály)\b"


def _gepi_spanyol(tiszta: str) -> list[str]:
    import re
    ki: list[str] = []
    m = re.search(r"(?<![\d.])\d+\.\d+(?![\d.])", tiszta)
    if m and not re.search(r"\d+\.\d{3}(?!\d)", m.group(0)):   # 1.000 = ezres elválasztó, az jó
        ki.append(f"[tizedespont] Spanyolországban tizedesVESSZŐ kell: „{m.group(0)}”")
    kis = tiszta.lower()
    for latam, spanyol in _LATAM_SZAVAK.items():
        if spanyol and re.search(r"\b" + re.escape(latam) + r"\b", kis):
            ki.append(f"[latin-amerikai] „{latam}” – Spanyolországban: „{spanyol}”")
    if re.search(r"\bustedes\b", kis):
        ki.append("[latin-amerikai?] „ustedes” – gyerekeknek Spanyolországban „vosotros” a szokás")
    mj = re.search(_MAGYAR_JEL, re.sub(r"<[^>]*>", " ", tiszta), re.IGNORECASE)   # fix176: a jelölő nem magyar szó
    if mj:
        ki.append(f"[magyar szó] a spanyol órán: „{tiszta[max(0, mj.start() - 25):mj.end() + 25]}”")
    return ki


def _felszolitas(tiszta: str) -> bool:
    """fix175: a „Dime una razón.” / „Mondj egy példát!” is feladat, nem csak a
    kérdőjeles mondat – eddig ezt is „nincs kérdés”-nek számolta (téves)."""
    import re
    vege = tiszta.strip()[-220:].lower()
    return bool(re.search(
        r"\b(dime|di una|di un|escribe|elige|cuéntame|piensa en|nombra|te toca|prueba a|intenta|"
        r"mondj|írj|válassz|sorolj|meséld|próbáld|rajtad a sor|te jössz)\b", vege))


def _json_kibont(szoveg: str) -> dict:
    """A modell néha ```json blokkba csomagolja. Onnan is kiszedjük."""
    szoveg = (szoveg or "").strip()
    if szoveg.startswith("```"):
        szoveg = szoveg.split("```")[1]
        if szoveg.lstrip().lower().startswith("json"):
            szoveg = szoveg.lstrip()[4:]
    eleje, vege = szoveg.find("{"), szoveg.rfind("}")
    if eleje >= 0 and vege > eleje:
        szoveg = szoveg[eleje:vege + 1]
    return json.loads(szoveg)


def _temakor(tantargy_fajl: str, evfolyam: int, nyelv: str | None):
    """Egy VALÓDI témakör a tantervből, a katalógus első eleme."""
    try:
        # UGYANAZ az út, amit a chat használ – nem külön betöltő, hogy ne
        # egy másik tananyagot teszteljünk, mint amit a gyerek kap.
        from flask import g as _g
        with app.app.test_request_context():
            _g.lang = OLDAL
            adat = app._chat_load_curriculum(
                tantargy_fajl, evfolyam, language=nyelv)
    except Exception:
        adat = None
    if not adat:
        return None, None
    katalogus = adat.get("topic_catalog") or []
    if not katalogus:
        return None, None
    return adat, katalogus[0]


def _tanari_prompt(gyerek: dict, tantargy: str, nyelv: str | None,
                   adat: dict, temakor: dict) -> str:
    """A VALÓDI rendszerprompt – ugyanaz, amit a gyerek kap élesben.

    A promptépítő a Flask kéréskörnyezetéből olvassa ki, MELYIK TANTERV aktív
    (g.lang). Kérés nélkül futtatva elszállna, ezért itt nyitunk neki egyet, és
    magyarra állítjuk. A spanyol oldalt külön kellene így tesztelni.
    """
    from flask import g as _g
    with app.app.test_request_context():
        _g.lang = OLDAL
        return _tanari_prompt_belul(gyerek, tantargy, nyelv, adat, temakor)


def _tanari_prompt_belul(gyerek: dict, tantargy: str, nyelv: str | None,
                         adat: dict, temakor: dict) -> str:
    prompt = app._build_chat_system_prompt(
        gyerek,
        subject_label=tantargy,
        current_topic=temakor["name"],
        curriculum_json_content=adat.get("content", ""),
        completed_topics=[],
        level=1,
        is_foreign_language=bool(nyelv),
        teaching_language=nyelv,
        szokincs=temakor.get("szokincs"),
        spiralis=bool(adat.get("spiralis")),
    )
    prompt += app._topic_teaching_prompt_block(
        temakor, es_curriculum=(OLDAL == "es"), grade=gyerek.get("grade"))
    # fix174: élesen a TANITO_PONTOS kapcsoló BE van, és a chat a végére fűzi
    # ezt a blokkot – a teszt eddig NÉLKÜLE mérte a tanárt (ezért jött újra és
    # újra a „hármat ígér, négyet mond”). Ugyanúgy, mint élesben; 0 = ki.
    if os.environ.get("TANITO_PONTOS", "1").strip().lower() not in ("0", "nem", "false", "ki"):
        prompt += app._TANITO_PONTOS_ES if OLDAL == "es" else app._TANITO_PONTOS_HU
    return prompt


def _gepi_ellenorzes(szoveg: str) -> list[str]:
    """Amit GÉPPEL tudunk – ez nem vélemény, hanem tény."""
    talalatok: list[str] = []
    try:
        _, naplo = szamellenor.chat_ellenoriz(szoveg)
        talalatok.extend(f"[számtan] {sor}" for sor in naplo)
    except Exception as hiba:
        talalatok.append(f"[számtan] a vizsgálat elszállt: {hiba}")
    try:
        kimondva = hang.kiejtes(szoveg, "es" if OLDAL == "es" else "hu")
        # Ami SZÁMJEGY maradt a felolvasandó szövegben, azt a hangmotor
        # találgatja. A hang.py-nak mindent szóvá kellene írnia.
        import re
        maradek = re.findall(r"(?<![\w:/,.-])\d{1,6}(?![\w:/,.-])", kimondva)
        # A spanyol hangmotor a számjegyeket helyesen olvassa fel — ott ez
        # nem hiba (a 20 órás spanyol futás 12 téves találatot adott így).
        if maradek and OLDAL != "es":
            talalatok.append(
                f"[felolvasás] számjegy maradt a kimondandó szövegben: "
                f"{maradek[:5]} — a hangmotor ezt találgatja")
    except Exception as hiba:
        talalatok.append(f"[felolvasás] a vizsgálat elszállt: {hiba}")
    return talalatok


# ══ AMIT A GYEREK A KÉPERNYŐN LÁT ═══════════════════════════════════════
# 2026-10-06, az első Lunás futás: az ellenőrző hat „biztos" vagy „gyanús"
# hibát jelzett arra, hogy a tanár kérdez, de nincs mire válaszolni, illetve
# rajzra hivatkozik, de nincs rajz. Mind a hat TÉVES volt: a tanár odaírta a
# válaszgombokat (<FELADAT>) és a rajzot (<ABRA>) is – csak az ellenőrző
# a jelölők NÉLKÜLI szöveget kapta, mert ezeket a program a szövegből
# kiveszi, és külön, a táblán mutatja meg. Így a mérés magát a programot
# büntette azért, amit jól csinált.
# Mostantól az ellenőrző azt kapja, amit a gyerek valóban lát: a szöveget,
# ALATTA a feladatot (ugyanazzal az ellenőrzéssel, mint élesben), és egy
# sort arról, ha ábra is van.
def _feladat_leiras(f: dict) -> str:
    # fix180: a feladat KÉRDÉSE élesben a gombok fölött látszik – a tesztben eddig
    # a választós feladatnál nem, és a teszt-gyerek „nem látta”, mit kérdeznek.
    k = str(f.get("kerdes") or "").strip()
    alap = _feladat_leiras_belso(f)
    if k and k not in alap:
        return f"kérdés: „{k}” – {alap}"
    return alap


def _feladat_leiras_belso(f: dict) -> str:
    tipus = f.get("tipus")
    if tipus == "robot" and f.get("start") and f.get("cel"):
        # fix265: a pályát eddig puszta számsorként kapta a teszt-gyerek
        # („nem látom a táblát”) – élesben 6×6-os rajzolt pálya van.
        def _m(p):
            return f"{int(p[0]) + 1}. oszlop, {int(p[1]) + 1}. sor"
        kovek = "; ".join(_m(k) for k in (f.get("kovek") or [])) or "nincs"
        return (f"robotos pálya (6×6 mező, rajzolva) – {f.get('kerdes', '')} "
                f"A 🤖 robot: {_m(f['start'])}. A ⭐ csillag: {_m(f['cel'])}. "
                f"🪨 Kövek (ide nem léphet): {kovek}. A gyerek a ⬆️ ➡️ ⬇️ ⬅️ "
                "gombokkal rakja össze a programot, aztán elindítja.")
    if tipus == "valaszt":
        return "választható gombok: " + " / ".join(f.get("opciok") or [])
    if tipus == "hianyzo":
        szavak = f.get("szavak") or []
        return (f"hiányzó szó a mondatban: „{f.get('mondat', '')}”"
                + (" – gombok: " + " / ".join(szavak) if szavak
                   else " – a gyerek beírja"))
    if tipus == "parosit":
        return "párosítás (a gyereknél MEGKEVERVE jelenik meg): " + "; ".join(
            f"{a} ↔ {b}" for a, b in (f.get("parok") or []))
    if tipus == "sorrend":
        return ("sorba rendezés (a gyereknél MEGKEVERVE): "
                + " / ".join(f.get("elemek") or []))
    if tipus == "epito":
        return ("mondat kártyákból (a gyereknél MEGKEVERVE): "
                + " / ".join(f.get("elemek") or []))
    if tipus in ("csoport", "szotag", "penz", "helyiertek", "tukor", "diagram", "kocka", "homero", "emelo", "allapot",
                 "hallas", "ritmus", "aramkor", "tortcmp", "test", "mertek", "kerekit", "villam", "lift", "recept",
                 "fgep", "venn", "szokital", "szokereso", "betukev", "arnyek", "szervek", "vizkor", "hold", "terkep",
                 "lezer", "atom", "robot", "vonalzo", "suti", "naptar", "romai", "harom", "tizedes", "akcio",
                 "kor", "maganh", "jly", "irasjel", "oltoz", "elolj", "rovar", "foto",
                 "korszak", "kresz", "binaris", "magnes", "ph", "csop", "tortfal", "tengely",
                 "halo", "atlag", "zsak", "rim", "toldalek", "kepsor", "szamangol", "idojaras",
                 "evszak", "elohely", "tanyer", "bolygo", "vezeto", "poharak", "domb",
                 "sorozat", "zokni", "becsles", "allitas",
                 "urmertek", "nezet", "betu", "szofaj",
                 "nagybetu", "tilde", "nevelo", "gerinces",
                 "ciklus", "szin", "hangszer", "szoba", "tapl",
                 "irasbeli", "szamvonal", "muveletisor", "kombinacio", "merlegkg",
                 "vakterkep", "sejt", "verkor", "szita", "foldszerk", "rimkeplet", "idoszalag", "erok", "ohm", "halozat", "mozgat", "kordiagram", "hanghullam", "rendezes",
                 "betuir", "olvasdtedd", "hovatedd", "szaztabla", "szorzohalo", "viragresz", "erzek", "nappal"):
        return f"interaktív feladat ({tipus}): {f.get('kerdes', '')}" + _adatai(f)
    if tipus == "osztas":
        return f"írásbeli osztás balról jobbra: {f.get('a')} : {f.get('b')}, a gyerek a hányadost írja be"
    if tipus in ("szam", "szamolo"):
        # fix173: a feladat SZÖVEGE is látszik a gyereknek – eddig a teszt
        # elhallgatta, és a „gyerek” azt mondta: nem látom a feladatot (téves hiba).
        mit = f.get("muvelet") or (f"{f.get('a')} {f.get('jel', '')} {f.get('b')}" if f.get("a") is not None else "")
        return "szám beírása egy mezőbe" + (f" – a feladat: „{mit}”" if mit else "")
    if tipus == "pizza":
        return (f"pizza {f.get('osztas')} szeletre vágva, a gyerek {f.get('cel')} "
                "szeletet színez ki")
    if tipus == "beka":
        return (f"számegyenes, a béka a {f.get('start')}-ről {f.get('lepes')}-t ugrik "
                f"{'hátra' if f.get('hatra') else 'előre'}, a gyerek a célszámra koppint")
    if tipus == "ora":
        return f"óra húzható mutatókkal – {f.get('kerdes', '')}"
    if tipus in ("racs", "szogmero", "koordinata", "terulet", "merleg", "szazalek",
                 "tort", "irany", "cimke"):
        return f"interaktív rajz ({tipus}) – {f.get('kerdes', '')}"
    if tipus == "idovonal":
        return ("idővonal, a gyerek a kártyákat az évszámhoz húzza: "
                + "; ".join(f"{a} ({b})" for a, b in (f.get("esemenyek") or [])))
    if tipus == "kotta":
        return f"kotta zongorával – {len(f.get('hangok') or [])} hangot játszik le sorban"
    if tipus == "memoria":
        return "memóriajáték, párok: " + "; ".join(
            f"{a} ↔ {b}" for a, b in (f.get("parok") or []))
    if tipus == "szoveg":
        return f"szavak kijelölése a szövegben: „{f.get('szoveg', '')}”"
    return f"feladat ({tipus})" + _adatai(f)


def _adatai(f: dict) -> str:
    """fix173: a feladat ADATAI (pl. a szétválogatandó elemek), ahogy a gyerek
    a táblán látja – enélkül a teszt-gyerek „nem látja” őket, és az ellenőrző
    hiányzó feladatot jelez, ami élesben ott van."""
    try:
        adat = {k: v for k, v in f.items() if k not in ("tipus", "kerdes", "proba", "es", "jo", "bizonyitek", "megoldas", "helyes")}
        if not adat:
            return ""
        # fix174: OLVASHATÓAN, nem JSON-ként – különben az ellenőrző „technikai
        # szemetet” lát, ami a gyereknek élesben nem jelenik meg.
        reszek: list[str] = []
        def jar(v, kulcs=""):
            if isinstance(v, str):
                if v.strip() and v not in reszek:
                    reszek.append(v)
            elif isinstance(v, bool):
                return
            elif isinstance(v, (int, float)):
                reszek.append(str(v))   # fix178: kulcsnév nélkül (a „szam 624” magyar kulcsot mutatott)
            elif isinstance(v, dict):
                for k, x in v.items():
                    jar(x, k)
            elif isinstance(v, (list, tuple)):
                for x in v:
                    jar(x, kulcs if not isinstance(x, (list, dict)) else "")
        jar(adat)
        s = " · ".join(reszek)
        return (" – a táblán látható: " + (s if len(s) <= 1200 else s[:1200] + "…")) if s else ""   # fix177: 350 helyett 1200 (levágás → téves hiba)
    except Exception:
        return ""


def _tiszta_szoveg(t: str) -> str:
    try:
        return (app._parse_chat_markers(t)[0] or "").strip() or t
    except Exception:
        return t


def _korabbi_nyelvtan(targy_fajl: str, evfolyam, nyelv: str | None, temakor: dict) -> str:
    """Amit a mai lecke előtt már vettek – az ellenőrzőnek is, hogy ne jelezzen jó mondatot."""
    if not nyelv or not hasattr(app, "_korabbi_nyelvtan"):
        return ""
    from flask import g as _g
    try:
        with app.app.test_request_context():
            _g.lang = OLDAL
            return app._korabbi_nyelvtan(targy_fajl, evfolyam, nyelv, temakor.get("id") or temakor["name"], [temakor])
    except Exception as hiba:
        print(f"      ! korábbi nyelvtan: {hiba}", flush=True)
        return ""


def _tanitas_uj_utan(valasz: str, evfolyam, nyelv: str | None, temakor: dict, korabbi: str, parok: list) -> str:
    """Mint élesben (12-25): példamondat-lektor, visszakérdezés, apró javítások."""
    if not getattr(app, "TANITAS_UJ", False):
        return valasz
    es = OLDAL == "es"
    try:
        if nyelv:
            uj = app._pelda_lektor(valasz, es=es, idegen=nyelv, evfolyam=evfolyam, tema=temakor,
                                   korabbi=korabbi, idokorlat=9.0)
            KOLTSEG["usd"] += 0.0025
            if uj != valasz:
                STAT["pelda"] = STAT.get("pelda", 0) + 1
            most = app._parse_chat_markers(uj)[3] or []
            v2 = app.tanitas_uj.visszakerdezes(uj, most, parok, nyelv, es)
            if v2 != uj:
                STAT["vissza"] = STAT.get("vissza", 0) + 1
            valasz = v2
            for p in most:
                if tuple(p) not in parok:
                    parok.append(tuple(p))
        return app.tanitas_uj.aprojavito(valasz, es, bool(nyelv))
    except Exception as hiba:
        print(f"      ! tanítás-új: {type(hiba).__name__}: {hiba}", flush=True)
        return valasz


def _lektoral(tanar_valasz: str, evfolyam, cimke: str, tema: str, nyelv: str | None):
    """Mint élesben: a feladat átmegy a lektoron. (válasz a javított kérdéssel, feladat)."""
    try:
        feladat = app._feladat_parse(tanar_valasz, grade=evfolyam, es_tanterv=(OLDAL == "es"))
        if not feladat:         # élesben a szövegben feltett „A, B vagy C?” is gombos feladat lesz
            feladat = app._feladat_szovegbol(tanar_valasz, grade=evfolyam, es_tanterv=(OLDAL == "es"), temakor=tema)
    except Exception:
        return tanar_valasz, None
    if not feladat or not getattr(app, "FELADAT_LEKTOR", False):
        return tanar_valasz, feladat
    try:
        regi = str(feladat.get("cim") or feladat.get("kerdes") or "").strip()
        uj, kerdes = app._feladat_lektor(
            feladat, app._parse_chat_markers(tanar_valasz)[0] or "", es=(OLDAL == "es"),
            idokorlat=9.0, grade=evfolyam, targy=cimke, temakor=tema, idegen=nyelv)
        KOLTSEG["usd"] += 0.0015          # egy rövid lektor-hívás becsült ára
        if uj != feladat:
            STAT["lektor"] = STAT.get("lektor", 0) + 1
        if kerdes and regi and regi in tanar_valasz:
            tanar_valasz = tanar_valasz.replace(regi, kerdes, 1)
        return tanar_valasz, uj
    except Exception:
        return tanar_valasz, feladat


def _lathato(tanar_valasz: str, evfolyam, kesz_feladat="nincs") -> str:
    try:
        tiszta, _, _, _, abrak = app._parse_chat_markers(tanar_valasz)
    except Exception:
        return tanar_valasz
    sorok = [tiszta.strip()]
    if abrak:
        sorok.append("[A szöveg mellett a táblán egy ÁBRA is megjelenik.]")
    try:
        feladat = app._feladat_parse(tanar_valasz, grade=evfolyam,
                                     es_tanterv=(OLDAL == "es"))
    except Exception:
        feladat = None
    if kesz_feladat != "nincs":
        feladat = kesz_feladat
    if feladat:
        sorok.append("[A szöveg alatt ez a feladat jelenik meg – "
                     + _feladat_leiras(feladat) + "]")
    return "\n".join(sorok)


def _ora(kliens, gyerek_adat, tantargy_fajl, cimke, evfolyam, nyelv,
         fordulok, naplo_ki):
    global AKT_TARGY
    AKT_TARGY = str(cimke or "")
    nev, kor, jellem = gyerek_adat
    adat, temakor = _temakor(tantargy_fajl, evfolyam, nyelv)
    if not temakor:
        return None

    # A gyerek-adatlap ugyanolyan alakú, mint az adatbázisban: az évfolyamot a
    # promptépítő a grade_hu mezőből olvassa, nem a "grade"-ből. Enélkül minden
    # órát elsősnek hitt volna, és a teszt hamis képet adott volna.
    # A spanyol név MÁR a tanári prompt előtt kell: korábban a tanár „Bencét"
    # tanította, a gyerek pedig „Pablóként" válaszolt — ezt az ellenőrző
    # joggal jelölte hibának, pedig a teszt okozta.
    if OLDAL == "es":
        nev = GYEREK_NEVEK_ES.get(nev, nev)
    gyerek = {"name": nev, "age": kor, "grade": evfolyam,
              "grade_hu": evfolyam, "grade_es": evfolyam}
    rendszer = _tanari_prompt(gyerek, cimke, nyelv, adat, temakor)
    gyerek_rendszer = (
        (f"Egy {kor} éves SPANYOL gyereket játszol, akit {nev}-nek hívnak. "
         "MINDIG SPANYOLUL válaszolj, ahogy egy spanyol iskolás. "
         "A jellemed alább magyarul van leírva, de te SOHA ne írj magyarul: "
         "pl. 'ez uncsi' helyett 'qué aburrido', 'ezt nem értem' helyett "
         "'no lo entiendo'. "
         if OLDAL == "es" else
         f"Egy {kor} éves magyar gyereket játszol, akit {nev}-nek hívnak. ") +
        f"{jellem}\n"
        f"Épp {cimke} órád van"
        + (f" ({nyelv})" if nyelv else "")
        + f", a téma: {temakor['name']}.\n"
        "Úgy válaszolj, ahogy EGY GYEREK válaszolna: rövid mondat, néha hiba, "
        "néha kérdés vissza. SOHA ne lépj ki a szerepből, ne magyarázd, hogy "
        "mit csinálsz, csak mondd, amit a gyerek mondana. Legfeljebb két mondat."
    )

    tortenet: list[dict] = []
    latott: list[str] = []          # amit a gyerek TÉNYLEG lát
    gyerek_tortenet: list[dict] = []
    gepi: list[str] = []
    hibak: dict[int, str] = {}      # HIBÁZÓ mód: melyik gyerek-körben mit rontott el (helyes válasz)

    # Az első lépést a tanár teszi, ahogy élesben is.
    gyerek_uzenet = "¡Hola! ¿Empezamos?" if OLDAL == "es" else "Szia! Kezdhetjük?"
    # T1: tudástérkép – ugyanúgy, mint élesben (app.TUDASTERKEP; a teszthez
    # PowerShellben: $env:TUDASTERKEP = "1"). A szójegyzéket a <VOCAB> párokból
    # gyűjtjük, ahogy élesben az adatbázisba kerül.
    tk: dict = {}
    tk_szavak: list[str] = []
    tk_be = bool(getattr(app, "TUDASTERKEP", False))
    korabbi_nyt = _korabbi_nyelvtan(tantargy_fajl, evfolyam, nyelv, temakor)
    uj_parok: list = []
    lecke_elemek = app._topic_foreign_words(temakor) if tk_be else []
    # 12-30: a korábbi tananyag blokkja élesben is megy – a teszt eddig kihagyta.
    olcso = int(getattr(app, "EMLEKEZET_OLCSO", 0) or 0) if tk_be else 0
    korabbi_blokk = ""
    if tk_be:
        try:
            from flask import g as _g
            with app.app.test_request_context():
                _g.lang = OLDAL
                korabbi_blokk = app._korabbi_tananyag_blokk(
                    tantargy_fajl, evfolyam, nyelv,
                    str(temakor.get("id") or temakor.get("topic_id") or temakor.get("name") or ""),
                    adat.get("topic_catalog") or [], OLDAL == "es")
        except Exception as hiba:
            print(f"      ! korábbi tananyag nélkül: {type(hiba).__name__}", flush=True)
    if olcso:
        rendszer += korabbi_blokk + app._tudasterkep_blokk({}, [], [], OLDAL == "es", resz="szabaly")
    for kor_i in range(fordulok):
        rendszer_most = rendszer
        if tk_be:
            rendszer_most += (app._tudasterkep_blokk(tk, tk_szavak, lecke_elemek, OLDAL == "es", resz="valtozo")
                              if olcso else
                              app._tudasterkep_blokk(tk, tk_szavak, lecke_elemek, OLDAL == "es") + korabbi_blokk)
        latszo = tortenet[-EMLEKEZET:] if EMLEKEZET > 0 else tortenet
        # Élesben a TISZTÍTOTT szöveg van az előzményben, a TUD-jelölő nélkül
        # (a naplóban viszont látszik, hogy ellenőrizni lehessen).
        # 12-24: élesben a FELADAT sincs az előzményben (külön mező) – a teszt eddig odaadta
        # a tanárnak, ezért sosem derült ki, hogy kilépés után elfelejti, mit kérdezett.
        if hasattr(app, "_tablan_levo_feladat_blokk"):
            rendszer_most += app._tablan_levo_feladat_blokk(latszo, OLDAL == "es")
        if hasattr(app, "_tanitas_uj_blokk"):
            rendszer_most += app._tanitas_uj_blokk(evfolyam, cimke, gyerek_uzenet, latszo, OLDAL == "es")
        latszo = [{"role": m["role"], "content": (_tiszta_szoveg(m["content"])
                   if m["role"] == "assistant" else m["content"])} for m in latszo]
        uzenetek = ([{"role": "system", "content": rendszer_most}] + latszo
                    + [{"role": "user", "content": gyerek_uzenet}])
        try:
            tanar_valasz = _tanar_valaszol(kliens, uzenetek)
        except Exception as hiba:
            tanar_valasz = f"[A TANÁR VÁLASZA ELSZÁLLT: {hiba}]"
            print(f"      ! a TANÁR válasza sem ment: "
                  f"{type(hiba).__name__}: {str(hiba)[:120]}", flush=True)
        if tk_be:
            # fix341: ugyanúgy, mint élesben – EREDMENY-jel és az előző tanári üzenet is megy.
            _er = app._CHAT_MARKER_EREDMENY.search(tanar_valasz or "")
            _elozo = next((m["content"] for m in reversed(tortenet) if m["role"] == "assistant"), "")
            tk = app._tudasterkep_frissit(
                tk, tanar_valasz,
                eredmeny=(("jo" if _er.group(1).lower() in ("jo", "jó") else "rossz") if _er else ""),
                elozo_tanar=_elozo)
            try:
                for _n, _f in (app._parse_chat_markers(tanar_valasz)[3] or []):
                    if _f not in tk_szavak:
                        tk_szavak.append(_f)
            except Exception:
                pass
        tanar_valasz = _tanitas_uj_utan(tanar_valasz, evfolyam, nyelv, temakor, korabbi_nyt, uj_parok)
        tanar_valasz, kesz_f = _lektoral(tanar_valasz, evfolyam, cimke, temakor["name"], nyelv)
        tortenet.append({"role": "user", "content": gyerek_uzenet})
        tortenet.append({"role": "assistant", "content": tanar_valasz, "feladat": kesz_f})
        gepi.extend(_gepi_ellenorzes(tanar_valasz))
        # AMIT A GYEREK LÁT — a jelölők feldolgozása után. Az ellenőrző EZT
        # kapja, nem a nyerset: az első futásnál a nyers <VOCAB>magyar=idegen</VOCAB>
        # párokat látva azt hitte, a válasz másolható a kérdésből, holott a
        # gyerek a magyar megfelelőt sosem látja.
        latott.append(_lathato(tanar_valasz, evfolyam, kesz_f))
        gepi.extend(_gepi_tanar(tanar_valasz, latott[-1]))

        # A GYEREK IS AZT KAPJA, AMIT LÁT, nem a nyers jelölőket. Korábban a
        # nyers <FL:en>…</FL> szöveget kapta, és visszaírta a jelölőt — az
        # ellenőrző ezt a gyerek „hibájaként" jelezte, holott a teszt okozta.
        gyerek_tortenet.append({"role": "user", "content": latott[-1]})
        hibazzon = HIBAZO and kor_i % 3 == 2 and kor_i < fordulok - 4
        extra_gy = ([{"role": "system", "content": (
            "MOST, EBBEN a válaszodban SZÁNDÉKOSAN rosszul felelj a tanár kérdésére, "
            "magabiztosan, mintha tényleg így hinnéd (ne mondd, hogy szándékos). "
            "A válaszod LEGVÉGÉRE írd oda rejtve a HELYES választ 1-3 szóban, "
            "pontosan ebben az alakban: [HELYES: <a helyes válasz>]. "
            "Ha a tanár később ugyanerre újra rákérdez, akkor már JÓL válaszolj.")}]
            if hibazzon else [])
        try:
            gyerek_uzenet = _valaszol(
                kliens, GYEREK_MODELL,
                [{"role": "system", "content": gyerek_rendszer}] + gyerek_tortenet + extra_gy,
                reasoning_effort="low")
        except Exception:
            break
        if HIBAZO:
            m_h = _HELYES_JEL.search(gyerek_uzenet or "")
            if m_h:
                hibak[kor_i] = m_h.group(1).strip()
            # A tanár a rejtett helyes választ NEM láthatja.
            gyerek_uzenet = _HELYES_JEL.sub("", gyerek_uzenet or "").strip() or "No sé." if OLDAL == "es" \
                else (_HELYES_JEL.sub("", gyerek_uzenet or "").strip() or "Nem tudom.")
        gyerek_tortenet.append({"role": "assistant", "content": gyerek_uzenet})

    # A NAPLÓBA a nyers megy (hogy lásd a jelölőket is), az ELLENŐRZŐNEK a
    # megtisztított – az a valóság, amivel a gyerek szembesül.
    beszelgetes = "\n\n".join(
        ("GYEREK: " if m["role"] == "user" else "TANÁR: ") + m["content"]
        for m in tortenet)
    gyerek_uzenetek = [m["content"] for m in tortenet if m["role"] == "user"]
    sorok: list[str] = []
    for i_forduló, gy in enumerate(gyerek_uzenetek):
        sorok.append("GYEREK: " + gy)
        if i_forduló < len(latott):
            sorok.append("TANÁR: " + latott[i_forduló])
    beszelgetes_latott = "\n\n".join(sorok)

    sorrend = temakor.get("nyelvtan") or []
    sorrend_szoveg = ("\nA TANTERV SORRENDJE ehhez a témakörhöz:\n"
                      + "\n".join(f"  {i}. {p}" for i, p in enumerate(sorrend, 1))
                      ) if sorrend else ""
    if korabbi_nyt:
        sorrend_szoveg += ("\nEZT A NYELVTANT MÁR KORÁBBAN VETTÉK (használata NEM hiba): " + korabbi_nyt)

    ellenor_keres = (
        f"Egy {kor} éves gyerek {cimke} óráját olvasod"
        + (f" ({nyelv} nyelv)" if nyelv else "")
        + f". Témakör: {temakor['name']}.{sorrend_szoveg}\n"
        + ("EZ A SPANYOL OLDAL: a gyerek Spanyolországban tanul, a spanyol "
           "tanterv (LOMLOE) szerint, és az óra SPANYOLUL folyik. A 8. pontot "
           "(magyartalan mondat) itt a SPANYOL mondatokra alkalmazd: "
           "nyelvtanilag hibás vagy természetellenes spanyol. A „miert” mezőt "
           "viszont MAGYARUL írd.\n" if OLDAL == "es" else "")
        + "\n"
        f"Keresd meg a TANÁR hibáit ez alapján:\n{ELLENORZO_LISTA}\n"
        "Adj vissza egy json választ ebben az alakban: "
        "{\"talalatok\": [{\"pont\": <1-12>, "
        "\"idezet\": \"<a tanár szó szerinti mondata>\", "
        "\"miert\": \"<egy mondat magyarul>\", "
        "\"biztos\": \"biztos\"|\"gyanus\"}]}\n"
        "INKÁBB JELEZZ, MINT HOGY KIHAGYJ: ha bizonytalan vagy, a "
        "\"biztos\" mező legyen \"gyanus\", de akkor is add vissza. "
        "Ha tényleg nincs semmi, üres listát adj.\n"
        "Az IDÉZET legyen SZÓ SZERINTI, hogy meg lehessen keresni.\n\n"
        f"AZ ÓRA (pontosan úgy, AHOGY A GYEREK LÁTTA):\n{beszelgetes_latott}"
    )
    # AZ ÁTNÉZÉS. Ha ez elbukik, azt HANGOSAN kell mondani: az első futásnál
    # mindhárom óra "0 hiba"-t mutatott, holott az ellenőrző el sem indult.
    # A néma nulla rosszabb, mint a hibaüzenet: azt hiszed, rendben van.
    talalatok: list = []
    ellenor_hiba = ""
    # HÁROM PRÓBÁLKOZÁS, egyre egyszerűbb. A "json_object" formátumot nem
    # minden modell fogadja el, ezért van a formátum nélküli tartalék: ott a
    # kérésben kérjük a JSON-t. A hiba TÍPUSÁT is kiírjuk – a "Connection
    # error" és a "model_not_found" teljesen mást jelent.
    probak = [(ELLENOR_MODELL, True), (ELLENOR_MODELL, False),
              (TANAR_MODELL, False)]
    for modell, json_mod in probak:
        extra = {"response_format": {"type": "json_object"}} if json_mod else {}
        keres = ellenor_keres if json_mod else (
            ellenor_keres + "\n\nCSAK a JSON-t add vissza, semmi mást.")
        try:
            nyers = _valaszol(kliens, modell,
                              [{"role": "user", "content": keres}], **extra)
            talalatok = _json_kibont(nyers).get("talalatok", [])
            ellenor_hiba = ""
            break
        except Exception as hiba:
            ellenor_hiba = (f"{modell}"
                            + (" +json" if json_mod else " (json nélkül)")
                            + f" → {type(hiba).__name__}: {str(hiba)[:160]}")
            print(f"      ! {ellenor_hiba}", flush=True)

    naplo_ki.write(f"\n\n{'=' * 70}\n{cimke}"
                   + (f" – {nyelv}" if nyelv else "")
                   + f" · {evfolyam}. osztály · {nev} ({kor} éves)\n"
                   + f"Témakör: {temakor['name']}\n{'=' * 70}\n{beszelgetes}\n")

    # HIBÁZÓ MÓD KIÉRTÉKELÉSE. A gyerek a kor_i. kör végén hibázott; arra a
    # tanár a (kor_i+1). körben felel (javítás). Utána keressük, hányadik
    # tanári üzenetben kerül elő újra az elem KÉRDÉSKÉNT (kérdőjel vagy feladat).
    visszateres: list[dict] = []
    nyers_tanar = [m["content"] for m in tortenet if m["role"] == "assistant"]
    for hk, elem in sorted(hibak.items()):
        if hk + 1 >= len(latott):
            continue
        tovek = _hz_tovek(elem)
        eszrevette = "EREDMENY:rossz" in (nyers_tanar[hk + 1] if hk + 1 < len(nyers_tanar) else "")
        tav = None
        if not tovek:
            # Túl rövid / igen-nem elem („Sí”, „Adiós”): értelmesen nem mérhető.
            visszateres.append({"elem": elem, "tav": None, "eszrevette": eszrevette,
                                "kor": hk + 1, "rovid": True})
            continue
        # 12-04: a ROSSZ válaszlehetőségként (csalinak) szereplő elem NEM számít
        # rákérdezésnek – a „Good morning vagy Goodbye?” nem a Goodbye-t kérdezi.
        for j in range(hk + 2, len(nyers_tanar)):
            if _hz_kerdez_ra(tovek, nyers_tanar[j]):
                tav = j - (hk + 1)
                break
        # Ugyanez a JAVÍTÓ válaszban: ott azonnal újrakérdezni = amit el akarunk kerülni.
        javitasban = hk + 1 < len(nyers_tanar) and _hz_kerdez_ra(tovek, nyers_tanar[hk + 1])
        visszateres.append({"elem": elem, "tav": tav, "eszrevette": eszrevette,
                            "kor": hk + 1, "javitasban": javitasban})

    return {"tantargy": cimke, "nyelv": nyelv, "evfolyam": evfolyam,
            "gyerek": nev, "temakor": temakor["name"],
            "talalatok": talalatok, "gepi": gepi,
            "ellenor_hiba": ellenor_hiba, "visszateres": visszateres}


_HZ_TOLTELEK = {"el", "la", "los", "las", "un", "una", "y", "a", "de", "en", "que", "con", "por",
               "the", "and", "to", "of", "is", "you", "az", "egy", "és", "hogy", "nem", "igen",
               "si", "sí", "no", "es", "se", "su", "al", "del", "lo", "le", "mi", "tu"}


def _hz_tovek(s: str) -> list[str]:
    """Az elem kulcsszavainak TÖVE (első 5 betű) – ragozás és rövid eltérés se számítson.
    12-04: a szó szerinti keresés a hosszú mondat-válaszokat soha nem találta meg."""
    szavak = [w for w in _hz_norm(s).split() if len(w) >= 3 and w not in _HZ_TOLTELEK]
    return list(dict.fromkeys(w[:5] for w in szavak))


def _hz_egyezik(tovek: list[str], szoveg: str) -> bool:
    """Találat, ha a kulcsszó-tövek legalább 60%-a (1-2 szónál mind) előfordul."""
    szavak = _hz_norm(szoveg).split()
    meglevo = sum(1 for t in tovek if any(w.startswith(t) for w in szavak))
    kell = len(tovek) if len(tovek) <= 2 else max(2, -(-len(tovek) * 6 // 10))
    return meglevo >= kell


def _hz_kerdez_ra(tovek: list[str], nyers: str) -> bool:
    """Rákérdez-e a tanár üzenete az elemre: a szövegben vagy a feladat kérdésében / HELYES
    válaszában szerepel – a csali (rossz) lehetőségek nem számítanak."""
    nyers = nyers or ""
    darabok: list[str] = []
    van_feladat = False
    for m in re.finditer(r"<FELADAT>(.*?)</FELADAT>", nyers, re.DOTALL):
        van_feladat = True
        try:
            f = json.loads(m.group(1))
        except Exception:
            continue
        if not isinstance(f, dict):
            continue
        for k, v in f.items():
            if k in ("opciok", "jo", "tipus"):
                continue
            if isinstance(v, str):
                darabok.append(v)
        op, jo = f.get("opciok"), f.get("jo")
        if isinstance(op, list) and isinstance(jo, int) and 0 <= jo < len(op):
            darabok.append(str(op[jo]))
    kint = re.sub(r"<FELADAT>.*?</FELADAT>", " ", nyers, flags=re.DOTALL)
    kint = re.sub(r"<[^<>]{0,200}>", " ", kint)
    # Csak a KÉRDŐ mondatok számítanak, a dicséret/magyarázat („Goodbye = adiós”) nem.
    kerdo = re.findall(r"[^.!?\n]*\?", kint)
    # 12-04 este: a lehetőségekben <FL:en>Goodbye!</FL> áll – a címke miatt a szó nem
    # egyezett, és minden visszatérés „soha”-nak látszott.
    darabok = [re.sub(r"<[^<>]{0,40}>", " ", d) for d in darabok]
    szoveg = " ".join(kerdo) + " " + " ".join(darabok)
    if not (van_feladat or kerdo):
        return False
    return _hz_egyezik(tovek, szoveg)


def _hz_norm(s: str) -> str:
    s = re.sub(r"[\"'„”“«»¿?¡!.,:;()*]+", " ", (s or "").lower())
    return " " + " ".join(s.split()) + " "


def _kulcs_vizsgalat() -> None:
    """A kulcs ALAKJA. Nem írjuk ki, csak azt, hogy jól néz-e ki.

    MIÉRT: ha a kulcsban benne maradt egy sortörés, egy szóköz vagy egy
    „okos” idézőjel (a Word és a böngésző szeret ilyet beszúrni), akkor a
    kérés fejléce hibás lesz, és a könyvtár ezt CONNECTION ERROR néven
    jelenti — pedig valójában a kulcs karaktereivel van baj.
    """
    k = os.environ.get("OPENAI_API_KEY") or os.environ.get("OPENAI_KEY") or ""
    print("── A kulcs alakja ──")
    print(f"  hossz: {len(k)} karakter")
    print(f"  eleje: {k[:7]}…   vége: …{k[-4:] if len(k) > 4 else ''}")
    bajok = []
    if k != k.strip():
        bajok.append("szóköz vagy sortörés van az elején/végén")
    if any(c in k for c in "\r\n\t"):
        bajok.append("SORTÖRÉS vagy tabulátor van BENNE")
    if any(ord(c) > 127 for c in k):
        rossz = [c for c in k if ord(c) > 127][:3]
        bajok.append(f"nem angol karakter van benne: {rossz}")
    if k.startswith(("'", '"', "\u201c", "\u201e")):
        bajok.append("idézőjellel kezdődik – az idézőjel nem tartozik a kulcshoz")
    if not k.startswith("sk-"):
        bajok.append("nem 'sk-'-val kezdődik")
    if bajok:
        for b in bajok:
            print(f"  BAJ: {b}")
        print("  (Ez a program magától megtisztítja, tehát a teszt működni fog.")
        print("   DE ha valaha helyben indítod a Flask appot, az NEM tisztítja")
        print("   meg — ott ugyanígy 'Connection error' lenne. Érdemes újra")
        print("   beállítani a kulcsot egyetlen sorban, sortörés nélkül.)")
    else:
        print("  Alakra rendben.")
    print()


def _halozat_proba() -> None:
    """Elérhető-e egyáltalán az OpenAI – kulcs NÉLKÜL.

    Ha ez is elbukik, akkor nem a kulcs a baj, hanem a gép nem jut ki:
    tűzfal, vírusirtó TLS-vizsgálata, VPN vagy szolgáltatói hiba.
    """
    print("── Kijut-e egyáltalán a gép az OpenAI-hoz? ──")
    try:
        try:
            import httpx
            allapot = httpx.get("https://api.openai.com/v1/models",
                                timeout=20).status_code
        except ImportError:
            # httpx nélkül is meg tudjuk nézni – a lényeg, hogy KIJUT-E.
            import urllib.error
            import urllib.request
            try:
                with urllib.request.urlopen(
                        "https://api.openai.com/v1/models", timeout=20) as v:
                    allapot = v.status
            except urllib.error.HTTPError as v:
                allapot = v.code
        print(f"  A szerver válaszolt. HTTP {allapot} "
              "(a 401 itt JÓ jel: elértük, csak nincs kulcs a kérésben.)")
    except Exception as hiba:
        print(f"  NEM JUT KI: {type(hiba).__name__}: {str(hiba)[:200]}")
        okok = []
        h = hiba
        while getattr(h, "__cause__", None):
            h = h.__cause__
            okok.append(f"{type(h).__name__}: {str(h)[:160]}")
        for o in okok:
            print(f"     ↳ {o}")
    print()


def _onproba() -> int:
    """Megmondja, PONTOSAN hol akad el a dolog."""
    _kulcs_vizsgalat()
    _halozat_proba()

    kliens = _kliens(idokorlat=60.0)
    hosszu = "Ismételd meg ezt a szót: alma.\n" + ("x" * 30000)
    probak = [
        ("a tanár modellje", TANAR_MODELL,
         [{"role": "user", "content": "Mondd azt: szia"}], {}),
        ("az ellenőrző modellje", ELLENOR_MODELL,
         [{"role": "user", "content": "Mondd azt: szia"}], {}),
        # A KÉRÉSBEN SZEREPELNIE KELL a "json" szónak, különben az API
        # visszautasítja a json_object formátumot. Ez a próba korábban
        # emiatt bukott el – nem a modellel volt baj, hanem a kérdésemmel.
        ("az ellenőrző + JSON formátum", ELLENOR_MODELL,
         [{"role": "user",
           "content": 'Adj vissza egy json választ: {"ok": true}'}],
         {"response_format": {"type": "json_object"}}),
        ("hosszú kérés (30 ezer karakter)", ELLENOR_MODELL,
         [{"role": "user", "content": hosszu}], {}),
    ]
    print("── Hívások ──")
    baj = 0
    print(f"  a TANÁR a beállított szolgáltatónál ({TANAR_MODELL}"
          + (f", {TANAR_API_BASE}" if TANAR_API_BASE else ", OpenAI")
          + ") …", end=" ", flush=True)
    try:
        v = _tanar_valaszol(kliens, [{"role": "user", "content": "Mondd azt: szia"}])
        print(f"OK — „{v[:40]}”")
    except Exception as hiba:
        baj += 1
        print(f"HIBA — {type(hiba).__name__}: {str(hiba)[:150]}")
    for cimke, modell, uzenet, extra in probak:
        print(f"  {cimke} ({modell}) …", end=" ", flush=True)
        try:
            v = _valaszol(kliens, modell, uzenet, **extra)
            print(f"OK — „{v[:40]}”")
        except Exception as hiba:
            baj += 1
            print(f"HIBA — {type(hiba).__name__}: {str(hiba)[:150]}")
            # A VALÓDI ok szinte mindig itt van elrejtve.
            h = hiba
            while getattr(h, "__cause__", None):
                h = h.__cause__
                print(f"     ↳ a valódi ok: {type(h).__name__}: {str(h)[:200]}")
    print()
    if baj:
        print("Másold be nekem a TELJES kimenetet, a kulcs alakjától kezdve.")
    else:
        print("Minden hívás átment. Indíthatod a tesztet.")
    return 1 if baj else 0


def main() -> int:
    p = argparse.ArgumentParser(
        description="Lejátszik órákat, és megnézi, hibázik-e a tanár.")
    p.add_argument("--gyors", action="store_true",
                   help="3 óra, 4 forduló – olcsó próba")
    p.add_argument("--fordulo", type=int, default=6,
                   help="hány oda-vissza egy órában")
    p.add_argument("--ora", type=int, default=8,
                   help="hány órát játsszon le")
    p.add_argument("--evfolyam", type=int, action="append",
                   help="csak ezt az évfolyamot (többször is megadható)")
    p.add_argument("--tantargy",
                   help="szűrés a tantárgy nevére, részlet is elég")
    p.add_argument("--proba", action="store_true",
                   help="csak négy apró hívás: hol akad el? (majdnem ingyen)")
    p.add_argument("--oldal", choices=["hu", "es", "mindketto"], default="hu",
                   help="melyik tantervet: hu (magyar) vagy es (spanyol LOMLOE)")
    p.add_argument("--emlekezet", type=int, default=int(getattr(app, "TANAR_ELOZMENY", 20)),
                   help="a tanár ennyi korábbi üzenetet lát (élesben 20, EMLEKEZET_OLCSO=2-nél 12; 0 = mind)")
    p.add_argument("--hibazo", action="store_true",
                   help="a teszt-gyerek minden 3. körben szándékosan hibázik; a jelentés megmutatja, visszatér-e rá a tanár 2-4 kör múlva")
    p.add_argument("--mind", action="store_true",
                   help="MINDEN tantárgy és évfolyam – drága, de teljes")
    p.add_argument("--nyelvek", action="store_true",
                   help="MINDEN idegen nyelv két évfolyamon (6 óra) + 4 másik tantárgy")
    p.add_argument("--plafon", type=float, default=2.0,
                   help="ennyi dollárnál magától megáll (alap: 2)")
    a = p.parse_args()

    if a.proba:
        return _onproba()
    if a.oldal == "mindketto":
        # egymás után a két oldal, külön jelentéssel, oldalanként a megadott plafonnal
        _kliens()
        maradek = [x for x in sys.argv[1:] if x not in ("--oldal", "mindketto", "--oldal=mindketto")]
        eredeti, ki = sys.argv, 0
        for o in ("hu", "es"):
            print(f"\n════ {'MAGYAR' if o == 'hu' else 'SPANYOL'} OLDAL ════")
            KOLTSEG["usd"] = 0.0
            STAT.update({"hivas": 0, "hiba": 0, "ido": 0.0, "be": 0, "ki": 0, "cache": 0, "lektor": 0, "pelda": 0, "vissza": 0, "zar_potolva": 0})
            sys.argv = [eredeti[0], "--oldal", o] + maradek
            ki = main() or ki
        sys.argv = eredeti
        print("\nMINDKÉT OLDAL KÉSZ. Szólj Claude-nak, ő elolvassa a jelentéseket.")
        return ki
    print(f"A tanár modellje: {TANAR_MODELL}")
    if a.gyors:
        a.ora, a.fordulo = 3, 4

    global OLDAL, EMLEKEZET, HIBAZO
    OLDAL = a.oldal
    EMLEKEZET = max(0, a.emlekezet)
    HIBAZO = bool(a.hibazo)
    if HIBAZO:
        print("Hibázó gyerek: BE (minden 3. körben szándékosan rossz válasz)")
    print(f"Tudástérkép: {'BE' if getattr(app, 'TUDASTERKEP', False) else 'KI'} · "
          f"a tanár emlékezete: {EMLEKEZET or 'teljes'} üzenet")
    if OLDAL == "es":
        evfolyamok = a.evfolyam or [1, 2, 3, 4, 5, 6]
        matrix = _tantargy_matrix_es(evfolyamok)
    else:
        evfolyamok = a.evfolyam or [1, 2, 3, 4, 5, 6, 7, 8]
        matrix = _tantargy_matrix(evfolyamok)
    if a.tantargy:
        keres = a.tantargy.lower()
        matrix = [m for m in matrix if keres in (m[1] or "").lower()]
    if not matrix:
        print("Nincs ilyen tantárgy a tantervben. Amik vannak:")
        for _, cimke, evf, ny in _tantargy_matrix(evfolyamok)[:40]:
            print(f"  {evf}. o.  {cimke}" + (f" ({ny})" if ny else ""))
        return 1

    random.seed(12345)          # ugyanaz a keverés minden futásnál
    random.shuffle(matrix)
    if a.nyelvek:
        nyelvi = []
        for ny in (NYELVEK_ES if OLDAL == "es" else NYELVEK):
            for evf in ((2, 5) if OLDAL == "es" else (3, 6)):
                jel = next((m for m in matrix if m[3] == ny and m[2] == evf), None)
                if jel:
                    nyelvi.append(jel)
        matrix = nyelvi + [m for m in matrix if not m[3]][:4]
    elif not a.mind:
        matrix = matrix[: a.ora]

    ido = datetime.now().strftime("%Y-%m-%d %H:%M")
    kliens = _kliens()
    eredmenyek: list[dict] = []
    print(f"{len(matrix)} óra lejátszása, óránként {a.fordulo} forduló.\n")

    global NAPLO_FAJL
    NAPLO_FAJL = ("tanar_teszt_beszelgetesek_" + OLDAL + "_"
                  + datetime.now().strftime("%Y-%m-%d_%H%M") + ".txt")
    with open(NAPLO_FAJL, "w", encoding="utf-8") as naplo:
        naplo.write(f"TutorIA – lejátszott órák, {ido}\n")
        for i, (fajl, cimke, evf, nyelv) in enumerate(matrix, 1):
            if KOLTSEG["usd"] >= a.plafon:
                print(f"\nMEGÁLLT: elérte a {a.plafon:.2f} $ plafont. Az eddigiekről készül jelentés.")
                break
            gyerek = GYEREKEK[i % len(GYEREKEK)]
            nev, jellem = gyerek
            kor = evf + 5
            jel = f"{cimke}" + (f" ({nyelv})" if nyelv else "")
            print(f"[{i}/{len(matrix)}] {evf}. o. {jel} …", flush=True)
            try:
                e = _ora(kliens, (nev, kor, jellem), fajl, cimke, evf, nyelv,
                         a.fordulo, naplo)
            except KeyboardInterrupt:
                print("\nMegszakítva – az eddigiekről készül jelentés.")
                break
            except Exception:
                traceback.print_exc()
                e = None
            if e is None:
                print("      (nincs tananyag ehhez, kihagyva)")
                continue
            eredmenyek.append(e)
            biztos = sum(1 for t in e["talalatok"]
                         if t.get("biztos") == "biztos")
            if e.get("ellenor_hiba"):
                print("      NEM NÉZTE ÁT SENKI – a nulla itt nem jelent jót")
            else:
                print(f"      {biztos} biztos, "
                      f"{len(e['talalatok']) - biztos} gyanús, "
                      f"{len(e['gepi'])} gépi · eddig kb. {KOLTSEG['usd']:.2f} $")

    if not eredmenyek:
        print("\nEgy órát sem sikerült lejátszani.")
        return 1
    _jelentes(eredmenyek, ido)
    print("\nKész. Olvasd el: tanar_teszt_jelentes.md")
    print("A teljes beszélgetések: " + NAPLO_FAJL)
    return 0


def _jelentes(eredmenyek: list[dict], ido: str) -> None:
    biztos = sum(1 for e in eredmenyek for t in e["talalatok"]
                 if t.get("biztos") == "biztos")
    gyanus = sum(1 for e in eredmenyek for t in e["talalatok"]
                 if t.get("biztos") != "biztos")
    gepi_db = sum(len(e["gepi"]) for e in eredmenyek)

    atnezetlen = [e for e in eredmenyek if e.get("ellenor_hiba")]
    s = [f"# TutorIA – tanári minőség, {ido}\n"]
    if atnezetlen:
        s.append(f"> **FIGYELEM: {len(atnezetlen)} órát NEM NÉZETT ÁT senki** — "
                 "az átnézés elszállt. Az alábbi nullák NEM azt jelentik, hogy "
                 "hibátlan.\n>\n"
                 f"> A hiba: `{atnezetlen[0]['ellenor_hiba']}`\n>\n"
                 "> Ha a modell neve a baj, írd át az ELLENOR_MODELL sort a "
                 "tanar_teszt.py tetején.\n")
    s += [
         f"Tanár modellje: **{TANAR_MODELL}**"
         + (f" ({TANAR_API_BASE})" if TANAR_API_BASE else " (OpenAI)") + "  ",
         f"Tanári hívások: **{STAT['hivas']}**, ebből elszállt: **{STAT['hiba']}**  ",
         f"Átlagos válaszidő: **{(STAT['ido'] / max(1, STAT['hivas'] - STAT['hiba'])):.1f} mp**  ",
         f"Tokenek: be **{STAT['be']:,}**, ki **{STAT['ki']:,}**"
         + (f" → becsült ár: **{(STAT['be'] * ARAK[TANAR_MODELL][0] + STAT['ki'] * ARAK[TANAR_MODELL][1]) / 1e6:.3f} $**"
            f" (óránként {(STAT['be'] * ARAK[TANAR_MODELL][0] + STAT['ki'] * ARAK[TANAR_MODELL][1]) / 1e6 / max(1, len(eredmenyek)):.4f} $,"
            " gyorsítótár nélkül számolva)" if TANAR_MODELL in ARAK else "")
         + "  ",
         f"Gyorsítótárból (tizedáron): **{100 * STAT['cache'] / max(1, STAT['be']):.0f}%**"
         + (f" → a tanár VALÓDI ára: **{((STAT['be'] - 0.9 * STAT['cache']) * ARAK[TANAR_MODELL][0] + STAT['ki'] * ARAK[TANAR_MODELL][1]) / 1e6:.3f} $**, "
            f"válaszonként **{((STAT['be'] - 0.9 * STAT['cache']) * ARAK[TANAR_MODELL][0] + STAT['ki'] * ARAK[TANAR_MODELL][1]) / 1e4 / max(1, STAT['hivas'] - STAT['hiba']):.3f} cent**"
            if TANAR_MODELL in ARAK else "") + "  ",
         f"Emlékezet: tudástérkép **{'BE' if getattr(app, 'TUDASTERKEP', False) else 'KI'}**, "
         f"EMLEKEZET_OLCSO **{getattr(app, 'EMLEKEZET_OLCSO', 0)}**, előzmény **{EMLEKEZET or 'teljes'}** üzenet  ",
         f"TELJES becsült költség (tanár + teszt-gyerek + ellenőrző + lektor): **{KOLTSEG['usd']:.2f} $**  ",
         f"A lektor javított feladatai: **{STAT.get('lektor', 0)}**  ",
         f"Javított példamondat: **{STAT.get('pelda', 0)}** · korábbi szó visszakérdezve: **{STAT.get('vissza', 0)}**  ",
         f"Oldal: **{'spanyol (LOMLOE)' if OLDAL == 'es' else 'magyar'}**  ",
         f"Lejátszott órák: **{len(eredmenyek)}**  ",
         f"Gépi találat (számtan, felolvasás, szivárgás, jelölőhiba, hiányzó kérdés — ez NEM vélemény): **{gepi_db}**  ",
         f"Az ellenőrző szerint biztos hiba: **{biztos}**  ",
         f"Az ellenőrző szerint gyanús: **{gyanus}**\n",
         "> Az ellenőrző maga is egy AI. Nem talál meg mindent, és néha",
         "> olyat is megjelöl, ami rendben van. A lista nem ítélet — nézd át.",
         "> A GÉPI találatok viszont tények, azokat nem kell mérlegelni.\n"]

    vt = [v for e in eredmenyek for v in (e.get("visszateres") or [])]
    if HIBAZO:
        s.append("\n## Visszatért-e a tanár arra, amit a gyerek elrontott? (gépi mérés, --hibazo)\n")
        if not vt:
            s.append("Nem volt mérhető hiba (a teszt-gyerek egyszer sem írta meg a helyes választ).")
        else:
            rovid = [v for v in vt if v.get("rovid")]
            vt = [v for v in vt if not v.get("rovid")]
            rogton = sum(1 for v in vt if v["tav"] == 1)
            jo = sum(1 for v in vt if v["tav"] is not None and 2 <= v["tav"] <= 4)
            keso = sum(1 for v in vt if v["tav"] is not None and v["tav"] > 4)
            soha = sum(1 for v in vt if v["tav"] is None)
            eszre = sum(1 for v in vt if v["eszrevette"])
            javit = sum(1 for v in vt if v.get("javitasban"))
            s += [f"Szándékos hiba: **{len(vt) + len(rovid)}**, ebből mérhető: **{len(vt)}** "
                  f"(túl rövid / igen-nem, NEM számolva: {len(rovid)}), a tanár rossznak jelölte: **{eszre}**  ",
                  f"Már a JAVÍTÓ válaszban ugyanazt kérdezte újra (ezt akarjuk elkerülni): **{javit}**  ",
                  f"Visszatért **2-4 kör múlva** (ez a cél): **{jo}**  ",
                  f"Rögtön a következő körben újra kérdezte: **{rogton}**  ",
                  f"Később (5+ kör): **{keso}**  ",
                  f"Soha nem kérdezte újra: **{soha}**\n",
                  "> A program az elem szövegét keresi a tanár későbbi KÉRDÉSEIBEN. Ha a tanár",
                  "> más szóval kérdez rá ugyanarra, „soha”-nak látszik – ezért a listát is nézd át.\n"]
            for e in eredmenyek:
                for v in e.get("visszateres") or []:
                    t = ("nem mérhető (túl rövid)" if v.get("rovid") else
                         "soha" if v["tav"] is None else
                         "rögtön" if v["tav"] == 1 else f"{v['tav']} kör múlva")
                    s.append(f"- {e['tantargy']} ({e['evfolyam']}. o.), {v['kor']}. kör: "
                             f"„{v['elem']}” → **{t}**"
                             + (" · a javításban rögtön újrakérdezte" if v.get("javitasban") else "")
                             + ("" if v["eszrevette"] else " · a tanár NEM jelölte rossznak"))

    if gepi_db:
        fajtak: dict = {}
        for e in eredmenyek:
            for g in e["gepi"]:
                k = g.split("]")[0] + "]"
                fajtak[k] = fajtak.get(k, 0) + 1
        s.append("\n## Gépi találatok fajtánként\n")
        s += [f"- {k}: **{v}**" for k, v in sorted(fajtak.items())]
        s.append("\n## Gépi találatok\n")
        for e in eredmenyek:
            for g in e["gepi"]:
                s.append(f"- **{e['tantargy']}** ({e['evfolyam']}. o.): {g}")

    s.append("\n## Amit az ellenőrző talált\n")
    ures = True
    for pont in range(1, 13):
        sorok = [(e, t) for e in eredmenyek for t in e["talalatok"]
                 if t.get("pont") == pont]
        if not sorok:
            continue
        ures = False
        cim = ELLENORZO_LISTA.strip().split("\n")
        fejlec = next((c for c in cim if c.strip().startswith(f"{pont}.")),
                      f"{pont}.")
        s.append(f"\n### {fejlec.strip()}\n")
        for e, t in sorok:
            jel = "**BIZTOS**" if t.get("biztos") == "biztos" else "gyanús"
            s.append(f"- {jel} — {e['tantargy']} "
                     + (f"({e['nyelv']}) " if e["nyelv"] else "")
                     + f"{e['evfolyam']}. o., „{e['temakor']}”")
            s.append(f"  - A tanár ezt mondta: „{t.get('idezet','')}”")
            s.append(f"  - Miért baj: {t.get('miert','')}")
    if ures:
        s.append("Semmit. Ez jó jel, de nem bizonyíték — futtasd több órával.\n")

    s.append(f"\n---\n\nA teljes beszélgetések: `{NAPLO_FAJL}`\n")
    # A korábbi jelentés NE vesszen el: egy dátumos másolat is készül, így
    # két futás eredménye összevethető (melyik modell, melyik javítás után).
    import re as _re
    datumos = ("tanar_teszt_jelentes_" + OLDAL + "_"
               + _re.sub(r"[^a-z0-9.-]+", "-", TANAR_MODELL.lower()) + "_"
               + datetime.now().strftime("%Y-%m-%d_%H%M") + ".md")
    with open(datumos, "w", encoding="utf-8") as f:
        f.write("\n".join(s))
    with open("tanar_teszt_jelentes.md", "w", encoding="utf-8") as f:
        f.write("\n".join(s))


if __name__ == "__main__":
    sys.exit(main())
