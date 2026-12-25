"""AUTOMATIKUS BIZTONSÁGI ELLENŐRZÉS – a GitHub futtatja minden proba-feltöltés után.

Mit csinál, emberi nyelven:
1. Megnézi, mi változott a kódban ehhez a feltöltéshez képest (csak a változás,
   nem az egész program – így olcsó: kb. 1–3 cent feltöltésenként).
2. Elküldi egy AI-nak azzal a feladattal, hogy biztonsági hibát keressen
   (pl. idegen adatok elérése, jelszó nélküli oldal, kiszivárgó kulcs).
3. Ha talál valami KOMOLYAT, a GitHubon nyit egy „Issue”-t magyarul; erről a
   GitHub e-mailt küld Sándornak. Ha nincs gond, csendben marad.
A kulcs (OPENAI_API_KEY) a GitHub titkos tárolójában van, nem a kódban.
"""
import json
import os
import subprocess
import sys

MODELL = os.environ.get("ELLENORZO_MODELL", "gpt-5.4-mini")
MAX_KAR = 60000          # ennél hosszabb változást darabolva nézünk (költség)
FIGYELT = (".py", ".html", ".js", ".yml", ".yaml", ".toml", ".txt", "Procfile")

PROMPT = (
    "Biztonsági szakértő vagy. Egy gyerekeknek szóló online tanulóoldal (Flask, Python) "
    "kódjának VÁLTOZÁSÁT kapod (git diff). Csak VALÓDI, kihasználható biztonsági hibát "
    "jelezz, ami a változásban van vagy amit a változás okoz. Példák: bejelentkezés vagy "
    "jogosultság-ellenőrzés hiánya egy útvonalon; egy szülő más család/gyerek adatát "
    "érheti el vagy módosíthatja; kódba írt jelszó/kulcs; SQL- vagy parancs-befecskendezés; "
    "a felhasználó által írt szöveg szűretlenül HTML-be kerül (XSS); fájlnév a "
    "felhasználótól útvonalként; pénzbe kerülő hívás bárki által korlátlanul; személyes "
    "adat naplózása vagy kiadása. Stílust, teljesítményt, apróságot NE jelezz.\n"
    "Válasz CSAK ez a JSON: {\"hibak\": [{\"sulyossag\": \"magas|kozepes|alacsony\", "
    "\"fajl\": \"…\", \"hol\": \"függvény vagy sor\", \"mi_a_baj\": \"1–2 mondat, magyarul, "
    "egyszerűen\", \"javitas\": \"1–2 mondat magyarul\"}]}. Ha nincs hiba: {\"hibak\": []}"
)


def git(*a: str) -> str:
    return subprocess.run(["git", *a], capture_output=True, text=True).stdout


def valtozas() -> str:
    elotte, utana = os.environ.get("ELOTTE", ""), os.environ.get("UTANA", "HEAD")
    if not elotte or set(elotte) == {"0"}:
        elotte = utana + "~1"
    fajlok = [f for f in git("diff", "--name-only", elotte, utana).split()
              if f.endswith(FIGYELT) and not f.startswith(("static/kartyak", "hu_kerettanterv", "es_kerettanterv"))]
    if not fajlok:
        return ""
    return git("diff", "-U8", elotte, utana, "--", *fajlok)


def ai(darab: str) -> list:
    from openai import OpenAI
    kliens = OpenAI()
    v = kliens.chat.completions.create(
        model=MODELL,
        messages=[{"role": "system", "content": PROMPT}, {"role": "user", "content": darab}],
        response_format={"type": "json_object"},
    )
    try:
        return json.loads(v.choices[0].message.content or "{}").get("hibak") or []
    except Exception:
        return []


def main() -> int:
    if not os.environ.get("OPENAI_API_KEY"):
        print("Nincs OPENAI_API_KEY a GitHub titkok között – az ellenőrzés kimarad.")
        return 0
    diff = valtozas()
    if not diff.strip():
        print("Nincs ellenőrizendő kódváltozás.")
        return 0
    hibak = []
    for i in range(0, min(len(diff), MAX_KAR * 4), MAX_KAR):
        hibak += ai(diff[i:i + MAX_KAR])
    komoly = [h for h in hibak if (h.get("sulyossag") or "").lower() in ("magas", "kozepes", "közepes")]
    sorok = [f"- **{h.get('sulyossag', '?').upper()}** – `{h.get('fajl', '?')}` ({h.get('hol', '')}): "
             f"{h.get('mi_a_baj', '')}\n  Javítás: {h.get('javitas', '')}" for h in hibak]
    osszefoglalo = "\n".join(sorok) or "Nem találtam biztonsági hibát a változásban. ✅"
    with open(os.environ.get("GITHUB_STEP_SUMMARY", "/dev/null"), "a", encoding="utf-8") as f:
        f.write("## Biztonsági ellenőrzés\n\n" + osszefoglalo + "\n")
    print(osszefoglalo)
    if komoly:
        cim = f"Biztonsági ellenőrzés: {len(komoly)} figyelmeztetés ({os.environ.get('UTANA', '')[:7]})"
        test = ("Az automatikus ellenőrzés a legutóbbi feltöltésben ezt találta. "
                "Másold be Claude-nak, és megnézi, valódi-e.\n\n" + osszefoglalo +
                "\n\n_Az AI is tévedhet: ez figyelmeztetés, nem ítélet._")
        subprocess.run(["gh", "issue", "create", "--repo", os.environ.get("TAROLO", ""),
                        "--title", cim, "--body", test], check=False)
    return 0


if __name__ == "__main__":
    sys.exit(main())
