# -*- coding: utf-8 -*-
"""SZÜLŐI LAP – „Mit tanult a gyerekem?” (2026-12-25).

Sándor: „a felnőttek fognak fizetni, ezért fontos, hogy a szülő lássa, hogy a gyerek nem csak
játszik, hanem tanul is.” A /hogy-megy lap és a gyerekkártya eddig a perceket és az érméket
mutatta; innen jön, hogy PONTOSAN mit tanult: témakör, amit már tud, amit gyakorolni kell,
az új szavak, és három kérdés, amit a szülő este feltehet a gyereknek.

ADATVÉDELEM: semmilyen új adatot nem gyűjt és nem tárol. Csak azt rendezi össze, ami a
tanuláshoz már megvan (tanulási idő, tudástérkép, szójegyzék), és csak a szülőnek, a PIN
mögött mutatja meg. A beszélgetések szövegét NEM adja ki. AI-hívás nincs benne, ingyenes.
"""
from __future__ import annotations

import re
from datetime import date, timedelta

NAP_HU = ("H", "K", "Sze", "Cs", "P", "Szo", "V")
NAP_ES = ("L", "M", "X", "J", "V", "S", "D")
NYELV = {
    "angol": ("angolul", "en inglés"), "nemet": ("németül", "en alemán"),
    "spanyol": ("spanyolul", "en español"), "francia": ("franciául", "en francés"),
    "ingles": ("angolul", "en inglés"), "frances": ("franciául", "en francés"),
}
_SZEMET = re.compile(r"[<>{}\[\]\\|]|https?:|^\W*$")


def _tiszta(s) -> str:
    s = " ".join(str(s or "").split()).strip(" .,:;–-")
    return "" if (not s or len(s) > 60 or _SZEMET.search(s)) else s


def _egyedi(xs, db):
    ki, volt = [], set()
    for x in xs:
        k = x.lower()
        if x and k not in volt:
            volt.add(k)
            ki.append(x)
    return ki[:db]


def oszlopok(napi: dict, napok: int, ma: date, es: bool) -> list[dict]:
    """A kis oszlopdiagram: hét nézetben naponként, hónapban hetenként."""
    nev = NAP_ES if es else NAP_HU
    ki = []
    if napok <= 1:
        return ki
    if napok <= 7:
        for i in range(6, -1, -1):
            d = ma - timedelta(days=i)
            ki.append({"nev": nev[d.weekday()], "perc": float(napi.get(d, 0.0)), "ma": i == 0})
    else:
        for h in range(3, -1, -1):
            veg = ma - timedelta(days=7 * h)
            kezd = veg - timedelta(days=6)
            ki.append({"nev": f"{kezd.day}/{kezd.month}–{veg.day}/{veg.month}" if es else f"{kezd.month}.{kezd.day}–{veg.month}.{veg.day}.",
                       "perc": sum(float(p) for d, p in napi.items() if kezd <= d <= veg), "ma": h == 0})
    csucs = max([o["perc"] for o in ki] + [1.0])
    for o in ki:
        o["mag"] = 0 if o["perc"] <= 0 else max(6, round(o["perc"] / csucs * 100))
        o["felirat"] = "" if o["perc"] <= 0 else ("<1" if o["perc"] < 1 else str(round(o["perc"])))
    return ki


def temakorok(orak: list[dict], es: bool, targynev) -> list[dict]:
    """Egy témakör = egy sor: percek, mit tud már, mit gyakoroljon."""
    ossz: dict[tuple, dict] = {}
    for o in orak:
        nev = _tiszta(o.get("tema"))[:60] or str(o.get("tema") or "").strip()[:90]
        targy = targynev(o.get("targy") or "", o.get("nyelv") or "")
        if not nev:
            continue
        t = ossz.setdefault((targy, nev), {"targy": targy, "nev": nev, "perc": 0.0, "tud": [], "gyakorol": [], "most": []})
        t["perc"] += float(o.get("perc") or 0)
        for e in (o.get("elemek") or {}).values():
            n, m = _tiszta(e.get("n")), _tiszta(e.get("m"))
            if not n:
                continue
            szo = f"{n} ({m})" if m and m.lower() != n.lower() else n
            a = e.get("a")
            (t["tud"] if a == "biztos" else t["gyakorol"] if a == "hibazott" else t["most"]).append(szo)
    ki = []
    for t in ossz.values():
        for k, db in (("tud", 8), ("gyakorol", 5), ("most", 8)):
            t["" + k] = _egyedi(t[k], db)
        if t["perc"] >= .5 or t["tud"] or t["gyakorol"] or t["most"]:
            ki.append(t)
    return sorted(ki, key=lambda t: -(t["perc"] + 2 * len(t["tud"])))[:8]


def kerdesek(szavak: list[dict], temak: list[dict], es: bool, db: int = 3) -> list[dict]:
    """„Kérdezd meg tőle ma este” – a szülőnek nem kell értenie a tananyaghoz."""
    ki = []
    for sz in szavak:
        ny = NYELV.get((sz.get("nyelv") or "").lower())
        a, b = _tiszta(sz.get("sajat")), _tiszta(sz.get("idegen"))
        if not ny or not a or not b:
            continue
        ki.append({"k": f"¿Cómo se dice «{a}» {ny[1]}?" if es else f"Hogy mondják {ny[0]}: „{a}”?", "v": b, "t": ""})
        if len(ki) >= 2:
            break
    for t in temak:
        if len(ki) >= db:
            break
        jo = [x for x in t["tud"] + t["most"] if "(" not in x]
        if jo:
            ki.append({"k": f"¿Me explicas con tus palabras qué es «{jo[0]}»?" if es
                       else f"Elmagyarázod nekem a saját szavaiddal: „{jo[0]}”?", "v": "", "t": t["nev"]})
        else:
            ki.append({"k": f"¿Qué es lo más interesante que has aprendido de «{t['nev']}»?" if es
                       else f"Mi volt a legérdekesebb ebből: „{t['nev']}”?", "v": "", "t": t["targy"]})
    return ki[:db]


def osszeallit(nyers: dict, napok: int, ma: date, es: bool, targynev) -> dict:
    """Egy gyerek lapja a database.szuloi_reszletek() nyers adataiból."""
    temak = temakorok(nyers.get("orak") or [], es, targynev)
    szavak = []
    for sz in nyers.get("szavak") or []:
        a, b = _tiszta(sz.get("sajat")), _tiszta(sz.get("idegen"))
        if a and b and a.lower() != b.lower():
            szavak.append({"sajat": a, "idegen": b, "nyelv": sz.get("nyelv") or ""})
    return {"oszlop": oszlopok(nyers.get("napi") or {}, napok, ma, es), "temak": temak,
            "uj_szavak": szavak[:14], "uj_szo_db": len(szavak), "kerdesek": kerdesek(szavak, temak, es)}
