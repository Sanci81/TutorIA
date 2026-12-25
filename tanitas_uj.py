# -*- coding: utf-8 -*-
"""TANÍTÁS – könnyebb megértés (2026-12-25, Sándor: „a tanár a gyerek agyával gondolkodjon”).

Tiszta szabályok, AI-hívás és adatbázis nélkül, ezért ingyen és gyorsan futnak:
  1. SEGÍTŐ GOMBOK: a gyerek egy koppintással kérhet segítséget, nem kell megfogalmaznia.
  2. SZÁMOLÓTRÜKKÖK évfolyam szerint (HU + ES) – mindig a miértjével együtt.
  3. A GYEREK FEJÉVEL: rövid szabályok a tanárnak.
  4. VISSZAKÉRDEZÉS nyelvórán: az épp kimondott szó helyett egy KORÁBBI szót kérdez, gombokkal.
  5. APRÓ JAVÍTÁSOK: „két új szót” (aztán három jön), „?.”, „Az school”.
Kapcsoló: TANITAS_UJ – a próbaoldalon magától be, élesen csak =1-gyel; 0 = ki (az app.py nézi).
"""
from __future__ import annotations

import json
import re

# ── 1. SEGÍTŐ GOMBOK ────────────────────────────────────────────────────────
GOMBOK = {
    "nem": {"ikon": "🙋", "hu": ("Nem értem", "Nem értem. Elmagyarázod máshogy?"),
            "es": ("No lo entiendo", "No lo entiendo. ¿Me lo explicas de otra manera?")},
    "segits": {"ikon": "💡", "hu": ("Segíts egy kicsit", "Adsz egy kis segítséget?"),
               "es": ("Dame una pista", "¿Me das una pista?")},
    "pelda": {"ikon": "👀", "hu": ("Mutass példát", "Mutatsz egy példát?"),
              "es": ("Un ejemplo", "¿Me enseñas un ejemplo?")},
    "miert": {"ikon": "🤔", "hu": ("Miért van így?", "Miért van ez így?"),
              "es": ("¿Por qué es así?", "¿Por qué es así?")},
}


def _norm(s: str) -> str:
    return re.sub(r"[^0-9a-záéíóöőúüűñç]+", " ", (s or "").lower()).strip()


_GOMB_SZOVEG = {_norm(v[ny][1]): k for k, v in GOMBOK.items() for ny in ("hu", "es")}


def gombok(es: bool) -> list[dict]:
    ny = "es" if es else "hu"
    return [{"id": k, "ikon": v["ikon"], "felirat": v[ny][0], "szoveg": v[ny][1]} for k, v in GOMBOK.items()]


def segitseg_fajta(uzenet: str) -> str | None:
    return _GOMB_SZOVEG.get(_norm(uzenet))


def _kert_eddig(history: list) -> int:
    """Hányszor kért egymás után segítséget (a legutóbbi rendes válasza óta)."""
    n = 0
    for m in reversed(history or []):
        if m.get("role") != "user":
            continue
        if segitseg_fajta(m.get("content") or "") is None:
            break
        n += 1
    return n


_LETRA_HU = (
    "Most egy KICSI segítséget adj: mondd ki egy rövid mondatban, mi az ELSŐ lépés, és csak azt kérdezd meg.",
    "Már egyszer segítettél, még nem ment. Magyarázd el TELJESEN MÁSKÉPP, kézzelfogható dologgal (pénz, süti, "
    "lépcső, játék), és tegyél fel egy sokkal könnyebb kérdést ugyanarról.",
    "Többször kért már segítséget. Oldj meg előtte egy HASONLÓ feladatot más számokkal vagy szavakkal, lépésenként, "
    "minden lépés külön sorban. Utána az eredeti feladat első lépését írd oda készen, és csak a másodikat kérdezd.",
)
_LETRA_ES = (
    "Da ahora una pista PEQUEÑA: di en una frase corta cuál es el PRIMER paso y pregunta solo eso.",
    "Ya le has ayudado una vez y todavía no le sale. Explícalo de una forma TOTALMENTE DISTINTA, con algo que se pueda "
    "tocar o imaginar (dinero, galletas, escalones, juguetes), y haz una pregunta mucho más fácil sobre lo mismo.",
    "Ha pedido ayuda varias veces. Resuelve delante de él un ejercicio PARECIDO con otros números o palabras, paso a "
    "paso, cada paso en una línea. Después escribe ya hecho el primer paso del ejercicio original y pregunta solo el segundo.",
)
_FAJTA_HU = {
    "nem": "Azt jelezte: NEM ÉRTI. Dicsérd meg egy fél mondattal, hogy szólt. Ne ismételd el ugyanazt a magyarázatot.",
    "segits": "SEGÍTSÉGET kért. A végeredményt ne mondd meg.",
    "pelda": "PÉLDÁT kért. Mutass EGY kidolgozott példát más számokkal vagy szavakkal, lépésenként, aztán kérd meg, hogy "
             "az övét ugyanígy kezdje el.",
    "miert": "Azt kérdezte: MIÉRT van ez így. Ez nagyon jó kérdés, mondd is meg neki. Magyarázd el az OKÁT egy hétköznapi "
             "képpel, 2–3 rövid mondatban, aztán térj vissza a feladatra.",
}
_FAJTA_ES = {
    "nem": "Ha dicho que NO LO ENTIENDE. Con media frase, felicítale por decirlo. No repitas la misma explicación.",
    "segits": "Ha pedido una PISTA. No digas el resultado final.",
    "pelda": "Ha pedido un EJEMPLO. Enséñale UN ejemplo resuelto con otros números o palabras, paso a paso, y pídele que "
             "empiece el suyo igual.",
    "miert": "Ha preguntado POR QUÉ es así. Es una pregunta estupenda, díselo. Explica la RAZÓN con una imagen cotidiana, en "
             "2–3 frases cortas, y vuelve al ejercicio.",
}


def segitseg_blokk(uzenet: str, history: list, es: bool) -> str:
    f = segitseg_fajta(uzenet)
    if not f:
        return ""
    szint = min(2, _kert_eddig(history))
    letra = "" if f in ("pelda", "miert") else " " + (_LETRA_ES if es else _LETRA_HU)[szint]
    if es:
        return ("\n\n=== EL NIÑO PIDE AYUDA CON UN BOTÓN (esto manda sobre todo lo demás en este mensaje) ===\n"
                + _FAJTA_ES[f] + letra +
                "\nEsto NO es una respuesta equivocada: no pongas <EREDMENY>. No pases a un contenido nuevo. "
                "Frases cortas, tono tranquilo. Termina con UNA sola pregunta fácil.\n")
    return ("\n\n=== A GYEREK GOMBBAL SEGÍTSÉGET KÉRT (ebben az üzenetben ez a legfontosabb) ===\n"
            + _FAJTA_HU[f] + letra +
            "\nEz NEM rossz válasz: ne írj <EREDMENY> jelet. Ne lépj új anyagra. Rövid mondatok, nyugodt hang. "
            "A végén EGY könnyű kérdés legyen.\n")


# ── 2. SZÁMOLÓTRÜKKÖK (évfolyam tól–ig, magyar, spanyol) ────────────────────
TRUKKOK = [
    (1, 2, "Tízes átlépés: 8 + 5 → a 8-nak 2 kell a 10-hez, marad 3, tehát 13.",
     "Pasar por la decena: 8 + 5 → al 8 le faltan 2 para 10, quedan 3, así que son 13."),
    (1, 2, "Majdnem egyformák: 6 + 7 → 6 + 6 = 12, és még egy: 13.",
     "Casi dobles: 6 + 7 → 6 + 6 = 12 y uno más: 13."),
    (1, 3, "Kivonás pótlással: 12 – 9 → a 9-től hányat lépek a 12-ig? Hármat.",
     "Restar completando: 12 – 9 → ¿cuántos pasos hay del 9 al 12? Tres."),
    (2, 4, "Majdnem kerek szám: + 9 helyett + 10, aztán – 1. Ugyanígy + 19: + 20, aztán – 1.",
     "Casi redondo: en vez de + 9, suma 10 y quita 1. Igual con + 19: suma 20 y quita 1."),
    (2, 4, "Szorzás 5-tel: a 10-szeres fele. 5 × 8 → 80 fele, 40.",
     "Multiplicar por 5: la mitad de por 10. 5 × 8 → la mitad de 80, 40."),
    (2, 4, "Szorzás 4-gyel: duplázd meg kétszer. 4 × 7 → 14, aztán 28.",
     "Multiplicar por 4: el doble del doble. 4 × 7 → 14 y luego 28."),
    (2, 4, "Szorzás 9-cel: a 10-szeresből vegyél el egyet belőle. 9 × 6 → 60 – 6 = 54.",
     "Multiplicar por 9: por 10 y quita una vez el número. 9 × 6 → 60 – 6 = 54."),
    (3, 5, "Kerek számok: 5600 – 200 → ez 56 százas meg 2 százas. 56 – 2 = 54 százas, vagyis 5400. (Csak akkor hagyható el "
           "a nulla, ha mindkét számból UGYANANNYIT hagyunk el; a végén vissza kell írni.)",
     "Números redondos: 5600 – 200 → son 56 centenas y 2 centenas. 56 – 2 = 54 centenas, o sea 5400. (Solo se pueden "
     "tapar los ceros si se tapan LOS MISMOS en los dos números; al final se vuelven a escribir.)"),
    (3, 5, "Bontás: 47 + 38 → 40 + 30 = 70, 7 + 8 = 15, együtt 85.",
     "Descomponer: 47 + 38 → 40 + 30 = 70, 7 + 8 = 15, en total 85."),
    (3, 6, "Osztás bontással: 96 : 4 → 80 : 4 = 20 és 16 : 4 = 4, együtt 24.",
     "Dividir descomponiendo: 96 : 4 → 80 : 4 = 20 y 16 : 4 = 4, en total 24."),
    (3, 6, "Osztás kerek számmal: 4000 : 20 → mindkettőből egy nulla elhagyható: 400 : 2 = 200. (Itt a nullát NEM írjuk vissza!)",
     "Dividir con ceros: 4000 : 20 → se quita un cero a los dos: 400 : 2 = 200. (¡Aquí el cero NO se vuelve a poner!)"),
    (4, 7, "Okos csoport: 25 × 4 = 100, 5 × 2 = 10. 25 × 7 × 4 → előbb 25 × 4 = 100, aztán × 7 = 700.",
     "Parejas amigas: 25 × 4 = 100, 5 × 2 = 10. 25 × 7 × 4 → primero 25 × 4 = 100 y luego × 7 = 700."),
    (5, 8, "Százalék: 10% a tizede, 5% ennek a fele, 25% a negyede, 50% a fele.",
     "Porcentajes: el 10 % es la décima parte, el 5 % la mitad de eso, el 25 % la cuarta parte, el 50 % la mitad."),
    (5, 8, "Előjeles számok: gondolj liftre vagy hőmérőre. –3 + 5: a –3. szintről ötöt fel, a 2.-ra érsz.",
     "Números negativos: piensa en un ascensor o un termómetro. –3 + 5: desde la planta –3 subes cinco y llegas a la 2."),
    (4, 8, "Törtek: gondolj pizzára. Ha a nevező nagyobb, több szeletre vágtuk, ezért egy szelet kisebb: 1/8 kisebb, mint 1/4.",
     "Fracciones: piensa en una pizza. Si el denominador es mayor, hay más trozos y cada uno es más pequeño: 1/8 es menor que 1/4."),
    (3, 8, "Becslés előre: kerekíts, és mondd meg, KÖRÜLBELÜL mennyi lesz. A végén nézd meg, közel van-e.",
     "Estimar antes: redondea y di MÁS O MENOS cuánto saldrá. Al final mira si el resultado se acerca."),
]


def trukk_blokk(evfolyam, es: bool) -> str:
    try:
        g = int(evfolyam)
    except (TypeError, ValueError):
        return ""
    sor = [t[3] if es else t[2] for t in TRUKKOK if t[0] <= g <= t[1]]
    if not sor:
        return ""
    if es:
        return ("\n\n=== TRUCOS DE CÁLCULO PARA ESTE CURSO ===\nUsa UNO solo, y únicamente si encaja con los números del "
                "ejercicio. Enseña primero POR QUÉ funciona y luego deja que lo pruebe él. Si no encaja, no lo menciones.\n- "
                + "\n- ".join(sor) + "\n")
    return ("\n\n=== SZÁMOLÓTRÜKKÖK EHHEZ AZ ÉVFOLYAMHOZ ===\nEgyszerre csak EGYET használj, és csak akkor, ha illik a feladat "
            "számaihoz. Előbb mutasd meg, MIÉRT működik, aztán próbálja ki ő. Ha nem illik ide, ne említsd.\n- "
            + "\n- ".join(sor) + "\n")


# ── 3. A GYEREK FEJÉVEL ─────────────────────────────────────────────────────
_FEJ_HU = """

=== GONDOLKODJ A GYEREK FEJÉVEL ===
- Új dolgot előbb valami ismerőssel mutass meg (pénz, étel, játék, család), és csak utána jöjjön a szám vagy a szakszó.
- Egy üzenetben egy új dolog.
- Ne kérdezd, hogy „Érted?”, mert a gyerekek ilyenkor igent mondanak. Inkább csináltass vele valamit, amiből kiderül.
- A gyerekek ritkán kérdeznek maguktól. Ha egymás után többször csak egy szót válaszol, segíts neki megszólalni:
  adj két-három kész lehetőséget, amiből választhat („Melyik volt a nehéz: az első lépés, a kivonás vagy a szöveg?”).
- Rossz válasznál találd ki, MIT gondolhatott. Előbb mondd meg, mi volt benne jó, aztán csak azt az egy lépést javítsd.
- Ha jól oldotta meg, néha kérdezd meg: „Hogyan jöttél rá?”
"""
_FEJ_ES = """

=== PIENSA CON LA CABEZA DEL NIÑO ===
- Lo nuevo, primero con algo conocido (dinero, comida, juegos, familia) y solo después el número o la palabra técnica.
- Una sola cosa nueva por mensaje.
- No preguntes «¿Lo entiendes?», porque los niños dicen que sí. Mejor pídele que haga algo que lo demuestre.
- Los niños casi nunca preguntan por su cuenta. Si contesta varias veces con una sola palabra, ayúdale a hablar:
  dale dos o tres opciones ya hechas («¿Qué ha sido lo difícil: el primer paso, la resta o el enunciado?»).
- Si se equivoca, imagina QUÉ ha podido pensar. Di primero qué estaba bien y corrige solo ese paso.
- Si lo hace bien, pregúntale a veces: «¿Cómo lo has sabido?»
"""


def fej_blokk(es: bool) -> str:
    return _FEJ_ES if es else _FEJ_HU


# ── 4. VISSZAKÉRDEZÉS NYELVÓRÁN ─────────────────────────────────────────────
_NYELV = {"angol": ("en", "angolul", "en inglés"), "nemet": ("de", "németül", "en alemán"),
          "francia": ("fr", "franciául", "en francés"), "spanyol": ("es", "spanyolul", "en español")}
_JEL = r"(?:<[^<>]{1,20}>|[„”\"«»“*_])*"
_KERD = [re.compile(p, re.IGNORECASE) for p in (
    r"[^.!?\n]*\bmit jelent\b[^?\n]{0,80}\?",
    r"[^.!?\n]*\bmelyik szó(?:t)? jelenti\b[^?\n]{0,80}\?",
    r"[^.!?\n]*\bhogy(?:an)? (?:mond(?:juk|od)|van)\b[^?\n]{0,80}\?",
    r"¿[^?\n]{0,60}\bqu[eé] significa\b[^?\n]{0,80}\?",
    r"¿[^?\n]{0,60}\bqu[eé] palabra significa\b[^?\n]{0,80}\?",
    r"¿[^?\n]{0,60}\bc[oó]mo se dice\b[^?\n]{0,80}\?")]
_FELADAT = re.compile(r"\s*<FELADAT>.*?</FELADAT>", re.DOTALL | re.IGNORECASE)


def _csupasz(s: str) -> str:
    return re.sub(r"<[^<>]{1,40}>", "", s or "")


def visszakerdezes(valasz: str, uj_parok: list, regi_parok: list, nyelv: str, es: bool) -> str:
    """Ha a tanár az ÉPP MOST megtanított szót kérdezné (a gyerek csak kimásolná),
    helyette egy korábbi szót kérdez, három gombbal. Különben a válasz változatlan."""
    kod = _NYELV.get(nyelv or "")
    if not kod or not uj_parok:
        return valasz
    uj_i = {_norm(f) for _, f in uj_parok}
    regi = []
    for a, f in regi_parok or []:
        a, f = str(a or "").strip(), str(f or "").strip()
        if a and f and len(a) <= 40 and len(f) <= 40 and _norm(f) not in uj_i and _norm(f) not in {_norm(x[1]) for x in regi}:
            regi.append((a, f))
    uj_jo = [(str(a).strip(), str(f).strip()) for a, f in uj_parok if a and f and len(str(a)) <= 40 and len(str(f)) <= 40]
    if not regi or len(regi) + len(uj_jo) < 3:
        return valasz
    talalat = None
    for m in _KERD:
        for t in m.finditer(valasz):
            if talalat is None or t.end() > talalat.end():
                talalat = t
    if talalat is None:
        return valasz
    k = " " + _norm(_csupasz(talalat.group(0))) + " "
    if not any(" " + _norm(x) + " " in k for p in uj_jo for x in p if _norm(x)):
        return valasz                       # nem az új szót kérdezi: jó, ahogy van
    # 2–3 szóval korábbit kérdezünk: ekkorra már elő kell keresnie az emlékezetéből
    cel = regi[-3] if len(regi) >= 3 else regi[0]
    idegenre = len(regi) % 2 == 1            # felváltva a két irány
    hely = 1 if idegenre else 0
    jo = cel[hely]
    csali = []
    for p in uj_jo + regi[::-1]:
        if _norm(p[hely]) != _norm(jo) and _norm(p[hely]) not in {_norm(c) for c in csali}:
            csali.append(p[hely])
        if len(csali) == 2:
            break
    if len(csali) < 2:
        return valasz
    opciok = csali[:]
    opciok.insert(len(regi) % 3, jo)
    if es:
        kerdes = (f"¿Te acuerdas? ¿Cómo se dice {kod[2]}: {cel[0]}?" if idegenre else f"¿Te acuerdas? ¿Qué significa {cel[1]}?")
    else:
        kerdes = (f"Emlékszel még? Hogy mondjuk {kod[1]}: {cel[0]}?" if idegenre else f"Emlékszel még? Mit jelent: {cel[1]}?")
    latszo = kerdes if idegenre else kerdes.replace(cel[1], f"<FL:{kod[0]}>{cel[1]}</FL>")
    feladat = {"tipus": "valaszt", "kerdes": kerdes, "opciok": opciok, "jo": opciok.index(jo)}
    eleje = re.sub(r"(?:Most te jössz!?|Te jössz!?|Ahora te toca(?: a ti)?[!:]?)\s*$", "", valasz[:talalat.start()].rstrip(),
                   flags=re.IGNORECASE).rstrip()
    ki = eleje + "\n\n" + latszo + " " + valasz[talalat.end():].lstrip()
    ki = _FELADAT.sub("", ki)
    return ki.rstrip() + "\n<FELADAT>" + json.dumps(feladat, ensure_ascii=False) + "</FELADAT>"


# ── 5. APRÓ JAVÍTÁSOK ───────────────────────────────────────────────────────
_SZAMNEV_HU = r"(?:két|kettő|három|négy|öt|2|3|4|5)"
_SZAMNEV_ES = r"(?:dos|tres|cuatro|cinco|2|3|4|5)"


def _nevelo(szo: str) -> str:
    s = _csupasz(szo).strip(" „”\"“*").lower()
    if not s or not s[0].isalpha():
        return ""
    if re.match(r"(uni|use|usu|eu|one\b|once\b)", s):       # angolul „ju”/„v” hanggal kezdődik
        return "a"
    return "az" if s[0] in "aeiouáéíóöőúüűäàâèêëîïôûœ" else "a"


def aprojavito(valasz: str, es: bool, idegen: bool) -> str:
    """Csak a gyereknek szóló szöveghez nyúl, a jelölők belsejéhez nem."""
    if not valasz:
        return valasz
    reszek = re.split(r"(<FELADAT>.*?</FELADAT>|<ABRA>.*?</ABRA>|<VOCAB>.*?</VOCAB>)", valasz, flags=re.DOTALL)
    for i in range(0, len(reszek), 2):
        s = reszek[i]
        if es:
            s = re.sub(rf"\b{_SZAMNEV_ES} (palabras|expresiones|frases) nuevas\b", r"\1 nuevas", s, flags=re.IGNORECASE)
        else:
            s = re.sub(rf"\b{_SZAMNEV_HU} új szót\b", "új szavakat", s, flags=re.IGNORECASE)
            s = re.sub(rf"\b{_SZAMNEV_HU} új kifejezést\b", "új kifejezéseket", s, flags=re.IGNORECASE)
            if idegen:
                def _cs(m):
                    n = _nevelo(m.group(2))
                    if not n:
                        return m.group(0)
                    return (n.capitalize() if m.group(1)[0].isupper() else n) + " " + m.group(2)
                s = re.sub(r"(?<![\wáéíóöőúüű])([Aa]z?) (<FL:[a-z]{2}>[^<\s]+)", _cs, s)
        s = re.sub(r"([?!])((?:</FL>|[”\"»])?)\.(?![.\d])", r"\1\2", s)
        reszek[i] = s
    return "".join(reszek)


def kimasolhato(feladat: dict | None) -> bool:
    """A választós feladat kérdésében szó szerint ott van a jó válasz (a rosszak nincsenek)."""
    if not isinstance(feladat, dict) or feladat.get("tipus") != "valaszt":
        return False
    op, jo = feladat.get("opciok") or [], feladat.get("jo")
    if not isinstance(jo, int) or isinstance(jo, bool) or not 0 <= jo < len(op):
        return False
    k = " " + _norm(_csupasz(str(feladat.get("cim") or feladat.get("kerdes") or ""))) + " "
    benne = [i for i, o in enumerate(op) if _norm(str(o)) and " " + _norm(str(o)) + " " in k]
    return benne == [jo]
