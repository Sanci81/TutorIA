# -*- coding: utf-8 -*-
"""TANÍTÁS – könnyebb megértés (2026-12-25, Sándor: „a tanár a gyerek agyával gondolkodjon”).

Tiszta szabályok, AI-hívás és adatbázis nélkül, ezért ingyen és gyorsan futnak:
  1. SEGÍTŐ GOMBOK: a gyerek egy koppintással kérhet segítséget, nem kell megfogalmaznia.
  2. SZÁMOLÓTRÜKKÖK évfolyam szerint (HU + ES) – mindig a miértjével együtt.
  3. A GYEREK FEJÉVEL: rövid szabályok a tanárnak.
  4. VISSZAKÉRDEZÉS nyelvórán: az épp kimondott szó helyett egy KORÁBBI szót kérdez, gombokkal.
  5. APRÓ JAVÍTÁSOK: „két új szót” (aztán három jön), „?.”, „Az school”.
  6. HIBAFEJTŐ: rossz számolásnál a PROGRAM fejti meg, mit csinálhatott a gyerek (elfelejtett átvitel, fordított
     kivonás, műveleti sorrend…), és ezt adja a tanárnak – így pont azt a lépést javítja, nem az egészet kezdi újra.
  7. GYAKORI TÉVHITEK tantárgy és évfolyam szerint (HU + ES).
Kapcsoló: TANITAS_UJ – a próbaoldalon magától be, élesen csak =1-gyel; 0 = ki (az app.py nézi).
"""
from __future__ import annotations

import json
import re
from fractions import Fraction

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
- Ha kétszer egymás után elsőre jó, ne ugyanolyat adj: legyen egy fokkal nehezebb, vagy olyan, ahol HASZNÁLNIA kell
  (bolt, recept, utazás, játék), illetve ahol ő talál hibát egy kész megoldásban.
- A lecke végén egy mondatban ő mondja el, mit tanult ma. Ha kimarad belőle a lényeg, arra kérdezz rá.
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
- Si acierta dos veces seguidas a la primera, no pongas otra igual: un poco más difícil, o una en la que tenga que USARLO
  (tienda, receta, viaje, juego), o en la que encuentre el error de una solución ya hecha.
- Al final de la lección, que diga él en una frase qué ha aprendido hoy. Si falta lo esencial, pregunta por eso.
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


# ── 6. HIBAFEJTŐ ────────────────────────────────────────────────────────────
_SZ = r"\d{1,3}(?:[ .\u00a0]\d{3})+(?!\d)|\d+(?:,\d+)?"
_MUV = re.compile(rf"(?<![\d/])({_SZ})\s*([+\-–−·×xX*:÷])\s*({_SZ})(?:\s*([+\-–−·×xX*:÷])\s*({_SZ}))?(?![\d/])")
_TORT = re.compile(r"(\d+)\s*/\s*(\d+)\s*([+\-–−])\s*(\d+)\s*/\s*(\d+)")


def _szam(t: str):
    t = re.sub(r"[ .\u00a0](?=\d{3}(?!\d))", "", t or "").replace(",", ".")
    try:
        x = float(t)
    except ValueError:
        return None
    return int(x) if x == int(x) else round(x, 6)


def _jel(j: str) -> str:
    return "+" if j == "+" else "-" if j in "-–−" else "*" if j in "·×xX*" else ":"


def _old(a, j, b):
    if j == "+":
        return round(a + b, 6)
    if j == "-":
        return round(a - b, 6)
    if j == "*":
        return round(a * b, 6)
    return round(a / b, 6) if b else None


def _kiir(x) -> str:
    return str(int(x)) if float(x) == int(x) else str(x).replace(".", ",")


def _oszlop(a: int, b: int, j: str) -> int:
    """Számjegyenként, átvitel nélkül (összeadás), illetve mindig a nagyobból a kisebbet (kivonás)."""
    n = max(len(str(a)), len(str(b)))
    ki = ""
    for x, y in zip(str(a).zfill(n), str(b).zfill(n)):
        ki += str((int(x) + int(y)) % 10 if j == "+" else abs(int(x) - int(y)))
    return int(ki)


def hiba_oka(a, j, b, valasz) -> tuple[str, str] | None:
    """(magyar, spanyol) valószínű ok, vagy None, ha nem ismerhető fel."""
    jo = _old(a, j, b)
    if jo is None or valasz is None or abs(valasz - jo) < 1e-6:
        return None
    egesz = all(float(x) == int(x) for x in (a, b, valasz))
    if j == "+":
        if abs(valasz - _old(a, "-", b)) < 1e-6 or abs(valasz + _old(a, "-", b)) < 1e-6:
            return ("kivont, pedig össze kell adni", "ha restado en lugar de sumar")
        if egesz and valasz == _oszlop(int(a), int(b), "+"):
            return ("elfelejtette az átvitelt (a továbbvitt egyet)", "ha olvidado la llevada")
        if egesz and valasz == int(str(int(a)) + str(int(b))):
            return ("egymás mellé írta a két számot, nem adta össze", "ha escrito los números juntos en vez de sumarlos")
    if j == "-":
        if abs(valasz - _old(a, "+", b)) < 1e-6:
            return ("összeadott, pedig ki kell vonni", "ha sumado en lugar de restar")
        if abs(valasz + jo) < 1e-6:
            return ("felcserélte a két számot (fordítva vont ki)", "ha restado al revés")
        if egesz and a >= b and valasz == _oszlop(int(a), int(b), "-") and valasz != jo:
            return ("minden helyen a nagyobb számjegyből vonta ki a kisebbet, tízes-átlépés nélkül",
                    "en cada columna ha restado la cifra menor de la mayor, sin pedir una decena")
        if egesz and valasz == jo + 10:
            return ("elfelejtette, hogy a kölcsönvett tízessel kevesebb maradt", "ha olvidado que, al pedir una decena, queda una menos")
    if j == "*":
        if abs(valasz - _old(a, "+", b)) < 1e-6:
            return ("összeadta a két számot szorzás helyett", "ha sumado en vez de multiplicar")
        if egesz and (valasz in (jo + a, jo - a, jo + b, jo - b)):
            return ("eggyel több vagy kevesebb csoportot számolt (a szorzótábla szomszédos eredménye)",
                    "ha contado un grupo de más o de menos (el resultado vecino de la tabla)")
    if j == ":":
        if abs(valasz - _old(a, "*", b)) < 1e-6:
            return ("szorzott osztás helyett", "ha multiplicado en vez de dividir")
        if abs(valasz - _old(a, "-", b)) < 1e-6:
            return ("kivont osztás helyett", "ha restado en vez de dividir")
        if egesz and jo == int(jo) and abs(valasz - jo) == 1:
            return ("eggyel elvétette, hányszor van meg (a visszaszorzás megmutatja)",
                    "se ha equivocado en uno al ver cuántas veces cabe (compruébalo multiplicando)")
    if jo and valasz and any(abs(valasz - jo * t) < 1e-6 for t in (10, 100, .1, .01)):
        return ("egy nullát (helyi értéket vagy tizedesvesszőt) tévesztett", "se ha equivocado en un cero (valor posicional o coma decimal)")
    if egesz and jo == int(jo) and abs(jo) > 9 and valasz > 9 and sorted(str(int(abs(jo)))) == sorted(str(int(valasz))):
        return ("felcserélte a számjegyeket az eredményben", "ha cambiado de orden las cifras del resultado")
    if abs(valasz - jo) == 1:
        return ("eggyel elszámolta (gyakran a kezdő számot is beleszámolják)", "se ha equivocado en uno (a veces cuentan también el número de salida)")
    if abs(valasz - jo) == 10:
        return ("egy tízest tévesztett", "se ha equivocado en una decena")
    return None


def _utolso_szam(uzenet: str):
    u = _csupasz(uzenet).strip()
    if len(u) > 60:
        return None
    if "=" in u:
        u = u.rsplit("=", 1)[1]
    t = re.findall(rf"[-–−]?(?:{_SZ})", u)
    if len(t) != 1:
        return None
    x = _szam(t[0].lstrip("-–−"))
    return None if x is None else (-x if t[0][0] in "-–−" else x)


def hibafejto(history: list, uzenet: str, es: bool) -> str:
    """A legutóbbi tanári üzenet EGYETLEN számolási feladata + a gyerek rossz száma → valószínű ok. Különben üres."""
    tanar = next((m for m in reversed(history or []) if m.get("role") == "assistant"), None)
    if not tanar or segitseg_fajta(uzenet):
        return ""
    f = tanar.get("feladat") if isinstance(tanar.get("feladat"), dict) else {}
    if f and f.get("tipus") not in ("szam", "szamolo"):
        return ""
    if f.get("a") is not None and f.get("b") is not None and f.get("jel"):
        szoveg = f"{f['a']} {f['jel']} {f['b']}"
    elif f:
        szoveg = str(f.get("muvelet") or f.get("kerdes") or "")
    else:
        mondatok = re.findall(r"[^\n?]*\?", _csupasz(_FELADAT.sub("", tanar.get("content") or "")))
        szoveg = mondatok[-1] if mondatok else ""
    t = _TORT.search(szoveg)
    if t:                                                   # törtek: „számláló a számlálóval, nevező a nevezővel”
        a, b, j, c_, d = int(t[1]), int(t[2]), _jel(t[3]), int(t[4]), int(t[5])
        v = re.search(r"(\d+)\s*/\s*(\d+)", uzenet or "")
        if not v or not b or not d or not int(v[2]):
            return ""
        x, y = int(v[1]), int(v[2])
        szl = a * d + c_ * b if j == "+" else a * d - c_ * b
        if x * b * d == szl * y:
            return ""
        if (x, y) == ((a + c_, b + d) if j == "+" else (abs(a - c_), abs(b - d))):
            ok = ("a számlálót a számlálóval, a nevezőt a nevezővel számolta össze",
                  "ha operado numerador con numerador y denominador con denominador")
        elif y in (b, d) and b != d:
            ok = ("nem hozta közös nevezőre a két törtet", "no ha buscado un denominador común")
        else:
            return ""
        feladat, valasz_ = t.group(0), f"{x}/{y}"
    else:
        talal = _MUV.findall(szoveg)
        v = _utolso_szam(uzenet)
        if len(talal) != 1 or v is None:
            return ""
        a, j1, b, j2, c3 = talal[0]
        a, b, j1 = _szam(a), _szam(b), _jel(j1)
        if a is None or b is None:
            return ""
        feladat, valasz_ = _MUV.search(szoveg).group(0).strip(), _kiir(v)
        if j2:
            c3, j2 = _szam(c3), _jel(j2)
            if c3 is None or "(" in szoveg:
                return ""
            sorban = _old(_old(a, j1, b), j2, c3) if _old(a, j1, b) is not None else None
            jo = _old(a, j1, _old(b, j2, c3)) if j1 in "+-" and j2 in "*:" and _old(b, j2, c3) is not None else sorban
            if jo is None or sorban is None or abs(v - jo) < 1e-6 or abs(v - sorban) > 1e-6:
                return ""
            ok = ("balról jobbra számolt, pedig a szorzás és az osztás előbb jön",
                  "ha calculado de izquierda a derecha, pero primero van la multiplicación y la división")
        else:
            ok = hiba_oka(a, j1, b, v)
            if not ok:
                return ""
    if es:
        return (f"\n\n=== QUÉ HA PODIDO PENSAR (lo ha calculado el programa) ===\nEjercicio: {feladat}. El niño ha contestado {valasz_}, "
                f"y no es correcto. Causa probable: {ok[1]}.\nNo le digas todavía el resultado y no se lo digas como un reproche. Di primero qué "
                "estaba bien, enséñale SOLO ese paso con algo concreto y pídele que lo intente otra vez. Si resulta que pensó otra cosa, "
                "pregúntale: «¿Cómo lo has calculado?»\n")
    return (f"\n\n=== MIT GONDOLHATOTT A GYEREK (a program számolta ki) ===\nFeladat: {feladat}. A gyerek válasza: {valasz_}, ez nem jó. "
            f"Valószínű ok: {ok[0]}.\nA jó eredményt még ne mondd ki, és ne róla szóljon a mondat („te elrontottad”), hanem a lépésről. Előbb "
            "mondd meg, mi volt jó benne, aztán CSAK ezt az egy lépést mutasd meg kézzelfoghatóan, és kérd, hogy próbálja újra. Ha "
            "kiderül, hogy mást gondolt, kérdezd meg: „Hogyan számoltad?”\n")


# ── 6/b. JÓ-E A GYEREK SZÁMA? (2026-12-26) ─────────────────────────────────
# A modell néha rossz választ dicsér meg, vagy a jót javítja ki. Ahol a program biztosan ki tudja számolni,
# ott a tanár készen kapja az ítéletet. Ha a kérdésben bármi más is van (becslés, „hányat írunk le”, szöveges
# feladat), inkább hallgat: a téves ítélet rosszabb, mint a hiányzó.
_JEL_K = r"[+\-–−·×*:÷]|(?<=[\d) ])[xX](?=[ (]*\d)"
_EGYS = {"mm": ("h", 1), "cm": ("h", 10), "dm": ("h", 100), "m": ("h", 1000), "km": ("h", 1000000),
         "mg": ("t", Fraction(1, 1000)), "g": ("t", 1), "dkg": ("t", 10), "dag": ("t", 10), "kg": ("t", 1000),
         "ml": ("v", 1), "cl": ("v", 10), "dl": ("v", 100), "l": ("v", 1000), "hl": ("v", 100000),
         "perc": ("i", 60), "másodperc": ("i", 1), "óra": ("i", 3600), "nap": ("i", 86400),
         "segundos": ("i", 1), "minutos": ("i", 60), "horas": ("i", 3600), "hora": ("i", 3600), "minuto": ("i", 60)}
_TOLTELEK = re.compile(
    r"\b(?:mennyi|mennyit|az|a|és|akkor|most|tehát|na|nos|szerinted|számold|ki|számoljuk|kapsz|kapunk|lesz|jön|eredmény|eredménye|"
    r"eredményt|próbáld|újra|még|egyszer|jó|rendben|cuánto|cuanto|cuántos|es|son|da|calcula|ahora|entonces|a|ver|y|el|"
    r"resultado|de|intenta|otra|vez|bien|vale)\b", re.IGNORECASE)


def _tort_szam(t: str):
    """„1 234”, „0,5”, „3/4” → Fraction, különben None."""
    t = re.sub(r"[ .\u00a0](?=\d{3}(?!\d))", "", (t or "").strip()).replace(",", ".")
    try:
        return Fraction(t.replace(" ", ""))
    except (ValueError, ZeroDivisionError):
        return None


def _kifejezes(k: str):
    """Pontos érték műveleti sorrenddel, zárójellel, törttel; None, ha bármi más is van benne."""
    k = re.sub(r"[ .\u00a0](?=\d{3}(?!\d))", "", k)
    jel = re.findall(r"\d+(?:[,.]\d+)?|[()+*/]|[-–−]|[·×xX]|[:÷]|\S", k)
    if not jel or len(jel) > 40:
        return None
    jel = ["*" if j in "·×xX*" else "-" if j in "-–−" else "/" if j in ":÷/" else j for j in jel]
    i = 0

    def atom():
        nonlocal i
        if i >= len(jel):
            raise ValueError
        j = jel[i]
        i += 1
        if j == "(":
            v = ossz()
            if i >= len(jel) or jel[i] != ")":
                raise ValueError
            i += 1
            return v
        if j == "-":
            return -atom()
        if not j[0].isdigit():
            raise ValueError
        return Fraction(j.replace(",", "."))

    def szor():
        nonlocal i
        v = atom()
        while i < len(jel) and jel[i] in "*/":
            j = jel[i]
            i += 1
            w = atom()
            v = v * w if j == "*" else v / w
        return v

    def ossz():
        nonlocal i
        v = szor()
        while i < len(jel) and jel[i] in "+-":
            j = jel[i]
            i += 1
            w = szor()
            v = v + w if j == "+" else v - w
        return v

    try:
        v = ossz()
    except (ValueError, ZeroDivisionError, IndexError):
        return None
    return v if i == len(jel) else None


def _kerdes_ertek(szoveg: str):
    """(feladat szövege, pontos érték) – vagy (egyenlet, függvény) ismeretlennél; None, ha nem biztos."""
    t = re.sub(r"(?<=\d) ?\* ?(?=\d)", " · ", _csupasz(szoveg))                  # 7 * 5: szorzás, nem félkövér betű
    t = re.sub(r"[*_`„”\"«»¿]", " ", t).strip().rstrip("?").strip()
    t = re.sub(r"=\s*(?:\?|_+|…|\.{3})?\s*$", "", t).strip()
    if re.search(r"maradék|resto|körülbelül|becs|kerekít|aprox|redond|estim|≈", t, re.IGNORECASE):
        return None
    # mértékváltás: „hány cm 3 m”, „3 m = ? cm”, „cuántos cm son 3 m”
    e = r"(mm|cm|dm|km|m|mg|dkg|dag|kg|g|ml|cl|dl|hl|l|másodperc|perc|óra|nap|segundos|minutos?|horas?)"
    m = (re.fullmatch(rf"(?:hány|cu[aá]nt[oa]s)\s+{e}\s+(?:az\s+|a\s+|son\s+|es\s+|hay\s+en\s+)?({_SZ})\s*{e}", t, re.IGNORECASE))
    if m:
        cel, sz, forr = m[1].lower(), m[2], m[3].lower()
    else:
        m = re.fullmatch(rf"({_SZ})\s*{e}\s*=\s*(?:hány|cu[aá]nt[oa]s|\?|_+|…)\s*{e}", t, re.IGNORECASE)
        if m:
            sz, forr, cel = m[1], m[2].lower(), m[3].lower()
    if m:
        a, b, n = _EGYS.get(forr), _EGYS.get(cel), _tort_szam(sz)
        if not a or not b or a[0] != b[0] or n is None:
            return None
        return t, n * Fraction(a[1]) / Fraction(b[1])
    # százalék: „mennyi 200-nak a 15%-a”, „cuánto es el 15 % de 200”
    m = re.fullmatch(rf"mennyi(?:\s+az?)?\s+({_SZ})(?:-?[a-záéíóöőúüű]+)?\s+az?\s+({_SZ})\s*%(?:-?[a-záéíóöőúüű]+)?", t, re.IGNORECASE)
    if m:
        a, b = _tort_szam(m[1]), _tort_szam(m[2])
        return (t, a * b / 100) if a is not None and b is not None else None
    m = re.fullmatch(rf"cu[aá]nto\s+es\s+(?:el\s+)?({_SZ})\s*%\s+de\s+({_SZ})", t, re.IGNORECASE)
    if m:
        a, b = _tort_szam(m[1]), _tort_szam(m[2])
        return (t, a * b / 100) if a is not None and b is not None else None
    # egyenlet egy ismeretlennel: a gyerek számát visszahelyettesítjük
    m = re.search(r"((?:[\d ,()+\-–−·×*:÷/]|\bx\b|(?<=\d)x)+)=((?:[\d ,()+\-–−·×*:÷/]|\bx\b|(?<=\d)x)+)", t)
    if m and ("x" in m[1]) != ("x" in m[2]):
        marad = re.sub(r"\b(?:mennyi|akkor|itt|ha|az|a|x|értéke|ebben|cu[aá]nto|vale|es|si|oldd|meg|resuelve|la|ecuaci[oó]n|egyenletet|az|és|y)\b|[,.:;!]",
                       " ", t.replace(m[0], " "), flags=re.IGNORECASE)
        if marad.strip():
            return None
        ba, jo = m[1].strip(" ,"), m[2].strip(" ,")

        def illik(v, ba=ba, jo=jo):
            h = [_kifejezes(re.sub(r"(?<=\d)\s*x", f"*({v.numerator}/{v.denominator})", o).replace("x", f"({v.numerator}/{v.denominator})"))
                 for o in (ba, jo)]
            return None if None in h else h[0] == h[1]
        return f"{ba} = {jo}", illik
    m = re.search(rf"[(\-–−]?\s*\d[\d ,.()/]*(?:\s*(?:{_JEL_K})\s*[(\-–−]*\s*\d[\d ,.()/]*)+", t)
    if not m:
        return None
    kif = m[0].strip(" ,.")
    if kif.count("(") > kif.count(")"):
        kif += ")" if t[m.end():m.end() + 1] == ")" else ""
    marad = _TOLTELEK.sub(" ", t.replace(m[0], " "))
    if re.search(r"\w", marad):
        return None
    v = _kifejezes(kif)
    return None if v is None else (kif, v)


def _gyerek_szama(uzenet: str):
    # „63. Jól mondtam?” → „63”: a szám nélküli mondatok nem számítanak
    u = " ".join(r for r in re.split(r"(?<=[.!?])\s+|\n+", _csupasz(uzenet).strip()) if re.search(r"\d", r)).strip().rstrip(".!? ")
    if not u or len(u) > 60 or "?" in u:
        return None
    if "=" in u:
        u = u.rsplit("=", 1)[1]
    t = re.findall(rf"[-–−]?\d+\s*/\s*\d+|[-–−]?(?:\d+\.\d{{1,2}}(?!\d)|{_SZ})", u)
    if len(t) != 1 or re.search(r"[+·×*:÷]|\bvagy\b|\bo\b|maradék|resto|nem tud|no s[eé]", u, re.IGNORECASE):
        return None
    return _tort_szam(re.sub(r"[–−]", "-", t[0]))


# ══ A TANÁR SAJÁT SZÁMÍTÁSAI (2026-12-26) ══════════════════════════════════════════════════════════
# Mielőtt a gyerek elolvassa a választ, a program utánaszámol mindennek, amit a tanár leírt: „7 · 8 = 54”,
# „3 m = 30 cm”, „1/2 + 1/4 = 2/6”, „El 25 % de 80 es 25”. Csak a biztosan rosszat jelzi.
_HIBAT_MUTAT = re.compile(r"hib[áa]|t[ée]ved|rossz|elront|nem\s+(?:igaz|j[óo]|helyes|egyenl|ennyi|lehet|az)|≠|≈|kb\.|k[öo]r[üu]lbel[üu]l|kerek[íi]t|becs[üu]l|marad[ée]k|"
                          r"szerint|gondol|jól számol|mondta|írta|\bdice|\bcree|piensa|qué hacemos|"
                          r"error|incorrect|equivoc|falso|\bmal\b|no\s+(?:es|son|vale|puede)|aprox|redonde|estim|\bresto\b|\bsobra", re.IGNORECASE)
_EGYS_K = r"(?:mm|cm|dm|km|m|mg|dkg|dag|kg|g|ml|cl|dl|hl|l|másodperc|perc|óra|nap|segundos?|minutos?|horas?|días?)"
_OSSZETETT = re.compile(rf"(?:\d[\d .,]*\s*{_EGYS_K}\b)(?:\s*(?:és|y|\+)?\s*\d[\d .,]*\s*{_EGYS_K}\b)*", re.IGNORECASE)


# ezek előtt a szám mást számlál, mint a kifejezés: „2 · 7 nap = 2 hét”, „60 perc = 1 óra”
_MASFELE = re.compile(rf"(?:{_EGYS_K}|hét|hetet|hónap|év|évtized|évszázad|tucat|pár|egyes|tízes|százas|ezres|tized|század|negyed|fél|ezer|millió|"
                      r"semanas?|mes(?:es)?|años?|docenas?|decenas?|centenas?|unidad(?:es)?|millar(?:es)?|mil|millon(?:es)?|euros?|céntimos?|euró|cent|forint)\b", re.IGNORECASE)


def _mertek(oldal: str):
    """„3 m 20 cm” → (fajta, érték alapegységben); None, ha nem biztos."""
    ossz, fajta = Fraction(0), None
    for sz, e in re.findall(rf"(\d[\d .,]*?)\s*({_EGYS_K})\b", oldal, re.IGNORECASE):
        a, n = _EGYS.get(e.lower()) or _EGYS.get(e.lower().rstrip("s")) or _EGYS.get(e.lower() + "s"), _tort_szam(sz.strip(" ,."))
        if not a or n is None or (fajta and fajta != a[0]):
            return None
        fajta = a[0]
        ossz += n * Fraction(a[1])
    return (fajta, ossz) if fajta else None


def _kozel(a: Fraction, b: Fraction, irva: str) -> bool:
    """Egyenlő-e, vagy a leírt tizedes szám a helyes kerekítése / levágása."""
    if a == b:
        return True
    m = re.search(r"\d[.,](\d+)\s*(?:…|\.\.\.)?\s*$", irva.strip())
    return bool(m) and abs(a - b) < Fraction(1, 10 ** len(m[1]))


def _szamkep(v: Fraction) -> str:
    if v.denominator == 1:
        return str(v.numerator)
    x = v.denominator
    while x % 2 == 0:
        x //= 2
    while x % 5 == 0:
        x //= 5
    return f"{float(v):g}".replace(".", ",") if x == 1 else f"{v.numerator}/{v.denominator}"


def hibas_allitas(szoveg: str) -> str | None:
    """A tanár szövegének első biztosan hibás számítása („7 · 8 = 54”, helyesen 56), vagy None."""
    t = re.sub(r"<(\w+)[^>]*>.*?</\1>", " ", _FELADAT.sub(" ", szoveg or ""), flags=re.DOTALL)      # ábra, feladat: nem szöveg
    t = _csupasz(re.sub(r"</?[A-Za-z][^>]*>", " ", t))
    t = re.sub(r"(?<=\d) ?\* ?(?=\d)", " · ", t)
    t = re.sub(r"[*_`„”\"«»¿¡]", " ", t)
    t = re.sub(r",(?=\s)|(?<=\s)/(?=\s)", " ;", t)                               # felsorolás, választási lehetőségek
    t = re.sub(r"(?m)^\s*[-–−•]\s+|(?<=[^\W\d])\s[-–−]\s+(?=\d)", " ; ", t)     # felsorolásjel, gondolatjel
    terkep = re.search(r"térkép|méretarány|\bmapa\b|\bplano\b|escala", t, re.IGNORECASE)
    t = re.sub(r"(?<=\w):(?=\s)", " ;", t)                                       # „3 veces 3: 3 × 3”: írásjel, nem osztás
    mondatok = re.split(r"(?<=[.!?])\s+|\n+", t)
    for i, m in enumerate(mondatok):
        kov = mondatok[i + 1] if i + 1 < len(mondatok) else ""
        elo = mondatok[i - 1] if i else ""
        if "?" in m or _HIBAT_MUTAT.search(m) or _HIBAT_MUTAT.search(kov[:60]) or re.search(r"hib[áa]|error", elo, re.IGNORECASE):
            continue
        if "=" in m:
            for bal, jobb in zip(m.split("=")[:-1], m.split("=")[1:]) if not terkep else ():        # mértékváltás
                b = [x for x in _OSSZETETT.finditer(bal) if not bal[x.end():].strip()]
                j = _OSSZETETT.match(jobb.lstrip())
                if not b or not j or re.search(r"[+·×*:÷/()\-–−]\s*$", bal[:b[-1].start()]) or re.match(r"\s*(?:[+·×*:÷/\-–−²³]|és\s*\d|y\s*\d)", jobb.lstrip()[j.end():]):
                    continue
                x, y = _mertek(b[-1][0]), _mertek(j[0])
                if x and y and x[0] == y[0] and x[1] != y[1]:
                    return f"„{b[-1][0].strip()} = {j[0].strip()}” nem igaz"
            # mértékegység nélkül: láncolt egyenlőségek; ha csak egyféle egység van, az elhagyható
            egys = {e.lower() for e in re.findall(rf"(?<=\d)\s*({_EGYS_K})\b[²³]?", m, re.IGNORECASE)}
            tiszta = re.sub(rf"(?<=\d)\s*{_EGYS_K}\b[²³]?", "", m, flags=re.IGNORECASE) if len(egys) == 1 else m
            tiszta = re.sub(r"(?<=\d)\s*(?:€|Ft|euró|euros?|fok|°|db)(?!\w)", "", tiszta)
            tagok = tiszta.split("=")
            ert = []
            for k, tag in enumerate(tagok):
                minta = r"(?:^|(?<=[\s:;,(]))[(\-–−]*\s*\d[\d ,.()/+·×:÷xX\-–−]*$" if k == 0 else r"^\s*[(\-–−]*\s*\d[\d ,.()/+·×:÷xX\-–−]*"
                x = re.search(minta, tag.rstrip() if k == 0 else tag)
                kif = x[0].strip(" ,.;:") if x else ""
                utana = tag[x.end():].strip() if x and k else ""
                tapad = bool(x) and k and tag[x.end():x.end() + 1].strip() != "" and x[0][-1:].isdigit()       # „7x”, „4√”, „12%”
                if tapad or (utana and x[0].rstrip()[-1:].isdigit() and _MASFELE.match(utana)):
                    kif = ""
                if re.search(r"^[-–−]\s|[xX]\s*[-–−+]|(?:^|[^\d)\s])\s*[xX]", kif) or (k == 0 and x and tag[:x.start()].strip(" ;:(") and not re.search(r"[+·×:÷/xX\-–−]", kif[1:])):
                    kif = ""                                                      # „3x − 2”, „1/3 de 12 = …”
                if kif.count("(") != kif.count(")") or re.search(r"\d\s+\d{1,2}(?!\d)", kif) or (k == 0 and re.search(r"[%√^²³]\s*$|\b[a-z]\s*$", tag[:x.start()] if x else "")):
                    kif = ""
                ert.append((kif, _kifejezes(kif) if kif else None))
                if k and utana and k < len(tagok) - 1:           # a két egyenlőség között szöveg áll: új lánc kezdődik
                    y = re.search(r"(?:^|(?<=[\s:;,(]))[(\-–−]*\s*\d[\d ,.()/+·×:÷xX\-–−]*$", tag.rstrip())
                    ert.append(("|", None))
                    kk = y[0].strip(" ,.;:") if y else ""
                    ert.append((kk, _kifejezes(kk) if kk and kk.count("(") == kk.count(")") and not re.search(r"\d\s+\d{1,2}(?!\d)", kk) else None))
            lanc = False                                                          # „4 · 6 = 24 = 25”: a lánc további tagjai is számítanak
            for (k1, v1), (k2, v2) in zip(ert, ert[1:]):
                lanc = v1 is not None and v2 is not None and (lanc or bool(re.search(r"[+·×:÷/xX\-–−]", k1 + k2[1:])))
                if not lanc:
                    continue
                if not _kozel(v1, v2, k2) and not _kozel(v2, v1, k1):
                    if re.fullmatch(r"\s*\d+\s*[:÷]\s*\d+\s*", k1) and v1.denominator != 1 and v2.denominator == 1 and int(v1) == v2:
                        continue                                  # maradékos osztás hányadosa
                    return f"„{k1} = {k2}” hibás, helyesen {_szamkep(v1)}"
        # százalék mondatban
        for x in re.finditer(rf"({_SZ})\s*%\s+de\s+({_SZ})\s*(?:€|euros?)?\s*(?:es|son|=)\s*({_SZ})(?!\s*[%·×+/:÷−\-\d])", m, re.IGNORECASE):
            a, b, c = (_tort_szam(x[k].strip(" ,.")) for k in (1, 2, 3))
            if None not in (a, b, c) and not _kozel(a * b / 100, c, x[3]):
                return f"„{x[0].strip()}” hibás, helyesen {_szamkep(a * b / 100)}"
        for x in re.finditer(rf"({_SZ})(?:-?(?:nak|nek))\s+az?\s+({_SZ})\s*%-?[ae]\s*(?:=|:|az?|pontosan)?\s*({_SZ})(?!\s*[%·×+/:÷−\-\d])", m, re.IGNORECASE):
            a, b, c = (_tort_szam(x[k].strip(" ,.")) for k in (1, 2, 3))
            if None not in (a, b, c) and not _kozel(a * b / 100, c, x[3]):
                return f"„{x[0].strip()}” hibás, helyesen {_szamkep(a * b / 100)}"
    return None


def itelet(history: list, uzenet: str, es: bool) -> dict | None:
    """{'jo': True/False, 'feladat': …, 'valasz': …} – csak ha a program biztos benne."""
    if segitseg_fajta(uzenet):
        return None
    tanar = next((m for m in reversed(history or []) if m.get("role") == "assistant"), None)
    if not tanar:
        return None
    f = tanar.get("feladat") if isinstance(tanar.get("feladat"), dict) else {}
    if f and f.get("tipus") not in ("szam", "szamolo"):
        return None
    if f.get("a") is not None and f.get("b") is not None and f.get("jel"):
        kerdes = f"{f['a']} {f['jel']} {f['b']}"
    elif f:
        kerdes = str(f.get("muvelet") or "")
    else:
        mondatok = re.findall(r"[^\n?.!]*(?:[.,]\d[^\n?.!]*)*\?", _csupasz(_FELADAT.sub("", tanar.get("content") or "")))
        if not mondatok or len([m for m in mondatok if re.search(r"\d", m)]) != 1:
            return None
        kerdes = next(m for m in mondatok if re.search(r"\d", m))
        if ":" in kerdes and re.match(r"[^\d:]*:", kerdes):
            kerdes = kerdes.split(":", 1)[1]
    v = _gyerek_szama(uzenet)
    e = _kerdes_ertek(kerdes) if kerdes and v is not None else None
    if not e:
        return None
    if callable(e[1]):
        jo = e[1](v)
        if jo is None:
            return None
    else:
        ertek = e[1]
        if ertek.denominator != 1 and "/" not in uzenet:        # nem egész eredmény: a kerekített választ nem ítéljük el
            x = ertek
            while x.denominator % 2 == 0:
                x *= 2
            while x.denominator % 5 == 0:
                x *= 5
            if x.denominator != 1:
                return None
        if ertek.denominator != 1 and v.denominator == 1 and re.search(r"[:÷/]", e[0]):
            return None                                        # maradékos osztás is lehet: „17 : 5” → „3”
        jo = v == ertek
    return {"jo": jo, "feladat": e[0].strip(), "valasz": re.sub(r"\s+", " ", _csupasz(uzenet)).strip()[:40]}


def itelet_blokk(it: dict | None, es: bool, van_ok: bool = False) -> str:
    if not it:
        return ""
    if es:
        fej = f"\n\n=== LO HA COMPROBADO EL PROGRAMA ===\nEjercicio: {it['feladat']}. Respuesta del niño: {it['valasz']}. "
        if it["jo"]:
            return fej + ("ES CORRECTA, seguro. Dilo en la primera frase, nombra qué ha hecho bien y sigue adelante. No la corrijas, "
                          "no digas «casi» y no le pidas otra vez lo mismo.\n")
        return "" if van_ok else fej + ("NO ES CORRECTA, seguro. No la celebres como correcta y no digas todavía el resultado: enséñale UN solo "
                                        "paso con algo concreto y pídele que lo intente otra vez.\n")
    fej = f"\n\n=== A PROGRAM ELLENŐRIZTE ===\nFeladat: {it['feladat']}. A gyerek válasza: {it['valasz']}. "
    if it["jo"]:
        return fej + ("Ez HELYES, biztosan. Az első mondatban mondd ki, nevezd meg, mit csinált jól, és lépj tovább. Ne javítsd ki, "
                      "ne írd, hogy „majdnem”, és ne kérd újra ugyanezt.\n")
    return "" if van_ok else fej + ("Ez NEM HELYES, biztosan. Ne dicsérd meg jó válaszként, és a jó eredményt még ne mondd ki: EGY lépést mutass "
                                    "meg kézzelfoghatóan, és kérd, hogy próbálja újra.\n")


_TAGAD = re.compile(r"^\W*(?:[A-ZÁÉÍÓÖŐÚÜŰ][\w]+,\s*)?(?:majdnem|nem egészen|nem jó|ez nem|sajnos|hoppá|kicsit elcsúsz|casi|no es correct|no exactamente|no del todo|uy)",
                    re.IGNORECASE)
_DICSER = re.compile(r"^\W*(?:[A-ZÁÉÍÓÖŐÚÜŰ][\w]+,\s*)?(?:helyes|pontosan|így van|igen, |tökéletes|ügyes vagy, jó|jól számol|correcto|exacto|eso es|perfecto|muy bien, es correct|sí, )",
                     re.IGNORECASE)


def itelettel_szemben(valasz: str, it: dict | None) -> str:
    """Ha a tanár első mondata ellentmond a biztos ítéletnek: rövid leírás a naplónak, különben üres."""
    if not it:
        return ""
    v = _csupasz(valasz).strip()
    if it["jo"] and _TAGAD.match(v):
        return f"helyes valaszt javitott ki: {it['feladat']} -> {it['valasz']}"
    if not it["jo"] and _DICSER.match(v):
        return f"rossz valaszt dicsert: {it['feladat']} -> {it['valasz']}"
    return ""


# ── 7. GYAKORI TÉVHITEK (tárgy, évfolyam tól–ig, magyar, spanyol) ───────────
TEVHITEK = [
    ("matek", 1, 2, "Az „=” jelet úgy olvassák: „és most jön az eredmény”. Mutasd meg mérleggel: mindkét oldal ugyanannyi (7 = 3 + 4 is jó).",
     "Leen «=» como «ahora viene el resultado». Enséñalo con una balanza: los dos lados valen lo mismo (7 = 3 + 4 también vale)."),
    ("matek", 1, 3, "A 41-et 14-nek írják vagy olvassák. Rakjátok ki tízesekből és egyesekből.",
     "Escriben o leen 41 como 14. Que lo formen con decenas y unidades."),
    ("matek", 3, 5, "Azt hiszik, a szorzás mindig növel, az osztás mindig csökkent. (0-val, 1-gyel, törttel nem!)",
     "Creen que multiplicar siempre aumenta y dividir siempre disminuye. (¡Con 0, 1 o una fracción no!)"),
    ("matek", 3, 6, "Kerület és terület összekeverése: a kerület a kerítés, a terület a fű.",
     "Confunden perímetro y área: el perímetro es la valla; el área, la hierba."),
    ("matek", 4, 6, "0,35 nagyobbnak tűnik, mint 0,4, „mert a 35 nagyobb”. Írjátok ki: 0,40.",
     "Creen que 0,35 es mayor que 0,4 «porque 35 es mayor». Escribid 0,40."),
    ("matek", 6, 8, "–7 nagyobbnak tűnik, mint –3. Hőmérő: melyik a hidegebb?",
     "Creen que –7 es mayor que –3. Termómetro: ¿cuál es más frío?"),
    ("matek", 6, 8, "20% drágulás után 20% olcsóbbodás NEM az eredeti ár: más számnak vesszük a 20%-át.",
     "Subir un 20 % y bajar un 20 % NO da el precio inicial: el 20 % es de cantidades distintas."),
    ("matek", 7, 8, "2x + 3 nem 5x, és (a + b)² nem a² + b². Próbálják ki egy konkrét számmal.",
     "2x + 3 no es 5x. Que lo prueben con un número concreto."),
    ("magyar", 1, 4, "Úgy írják, ahogy hallják („baráccság”). Bontsátok szét: barát + ság.", None),
    ("magyar", 3, 8, "A „-ban” és a „-ba”: hol van? – hová megy?", None),
    ("lengua", 1, 4, None, "Escriben como suena (b/v, h, g/j). Buscad una palabra de la misma familia que ya sepan escribir."),
    ("lengua", 3, 6, None, "Creen que toda palabra con fuerza lleva tilde. Primero se busca la sílaba tónica y luego se mira cómo termina."),
    ("lengua", 4, 6, None, "Creen que el sujeto es siempre la primera palabra. Preguntad quién hace la acción y mirad si concuerda con el verbo."),
    ("term", 1, 4, "Azt hiszik, a növény a földből „eszik”. A táplálékát a levelében készíti, fényből, vízből és levegőből.",
     "Creen que la planta «come» tierra. Fabrica su alimento en las hojas, con luz, agua y aire."),
    ("term", 3, 6, "Nyáron NEM vagyunk közelebb a Naphoz: a Föld tengelye dől, ezért süt magasabbról.",
     "En verano NO estamos más cerca del Sol: el eje de la Tierra está inclinado y los rayos llegan más rectos."),
    ("term", 3, 6, "A Holdat nem a Föld árnyéka fogyasztja: a megvilágított felét látjuk más-más irányból.",
     "La Luna no mengua por la sombra de la Tierra: vemos su mitad iluminada desde ángulos distintos."),
    ("term", 5, 8, "A nehezebb tárgy nem esik gyorsabban; a papírt a levegő fékezi.",
     "Lo más pesado no cae más deprisa; al papel lo frena el aire."),
    ("term", 5, 8, "A mozgáshoz nem kell állandóan tolni: a súrlódás állítja meg a tárgyat, nem az, hogy „elfogy az erő”.",
     "Para seguir moviéndose no hace falta empujar siempre: lo para el rozamiento, no que «se acabe la fuerza»."),
    ("term", 5, 8, "Az áram nem „fogy el” az izzóban: ugyanannyi megy vissza, az energiája alakul át.",
     "La corriente no «se gasta» en la bombilla: vuelve la misma; lo que se transforma es la energía."),
    ("tort", 4, 8, "Kr. e. a nagyobb évszám a RÉGEBBI. Az évszázad eggyel több, mint az évszám eleje: 1848 → 19. század.",
     "Antes de Cristo, el número mayor es MÁS ANTIGUO. El siglo es uno más que las primeras cifras: 1812 → siglo XIX."),
    ("tort", 5, 8, "A mai fejükkel ítélik meg a régi embereket. Kérdezd: mit tudhattak ők akkor?",
     "Juzgan a la gente del pasado con la mentalidad de hoy. Pregunta: ¿qué podían saber ellos entonces?"),
    ("angol", 1, 8, "Szó szerint fordítanak magyarból: „I have 10 years” helyett I am 10. Kihagyják az „is/are”-t és a harmadik személy -s-t.",
     "Traducen palabra por palabra: «I have 10 years» en vez de I am 10. Olvidan el sujeto (it is…) y la -s de he/she."),
]


def _targykod(targy: str) -> set:
    t = (targy or "").lower()
    ki = set()
    for kod, kulcs in (("matek", ("matemat", "matemát")), ("magyar", ("magyar",)), ("lengua", ("lengua castellana", "lengua y lit", "lengua")),
                       ("term", ("környezet", "természettud", "biológ", "fizik", "conocimiento", "ciencias")),
                       ("tort", ("történel", "conocimiento", "historia")), ("angol", ("angol", "inglés", "ingles", "english"))):
        if any(k in t for k in kulcs):
            ki.add(kod)
    if "extranjera" in t:
        ki.discard("lengua")
    return ki


def tevhit_blokk(targy: str, evfolyam, es: bool) -> str:
    try:
        g = int(evfolyam)
    except (TypeError, ValueError):
        return ""
    k = _targykod(targy)
    sor = [(t[4] if es else t[3]) for t in TEVHITEK if t[0] in k and t[1] <= g <= t[2] and (t[4] if es else t[3])][:6]
    if not sor:
        return ""
    if es:
        return ("\n\n=== ERRORES TÍPICOS A ESTA EDAD ===\nNo los recites. Si ves uno en la respuesta del niño, reconócelo y corrige la IDEA, "
                "no solo el resultado.\n- " + "\n- ".join(sor) + "\n")
    return ("\n\n=== GYAKORI TÉVHITEK EBBEN A KORBAN ===\nNe sorold fel őket. Ha a gyerek válaszában ráismersz valamelyikre, a GONDOLATOT "
            "javítsd ki, ne csak az eredményt.\n- " + "\n- ".join(sor) + "\n")
