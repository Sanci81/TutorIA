"""„HŐSÖK" – akciófilm-trailer a hirdetéshez (2026-12-04, Claude).

Sándor kérte: új, mozgó, egyedi videó, akciófilm-trailer stílusban, hanggal, ami
még NEM volt. (Volt már: „Este 7 óra…” trailer, Lumi-akció, reel-ek.)
Ötlet: a tudáskártyák hősei (Galilei, Curie, Turing, Bolyai) ÉLETRE KELNEK –
„Mindegyikük egyszer gyerek volt, aki tanult. Most rajtad a sor." A végén a
program valódi képei (kártyabontás, feladatok) és a logó – azt Claude vágja.

A meglévő kártyaképekből dolgozik (static/kartyak/hu – csak OLVAS belőle),
ezért OpenAI-kép nem kell.

HOLLYWOOD-VÁLTOZAT (12-05): 6 epikus jelenet, „Egy világban, ahol…” narráció:
    python video_kuldetes.py hollywood     (kb. 7 $: 6 kép OpenAI + 6 mozgás Gemini + Azure hang)
    Eredmény: kinézet képek/facebook/hirdetes/hollywood/

EGY PARANCS MINDENRE (a TutorIA mappában):
    python video_kuldetes.py osszes        (kb. 3,6 $: 4 mozgó jelenet × 0,9 $)

Vagy lépésenként:
    python video_kuldetes.py hang     narráció HU + ES, Azure (ingyenes keretből)
    python video_kuldetes.py video    4 mozgó jelenet, Gemini Omni

ELŐTTE:
    pip install -U google-genai
    $env:GEMINI_API_KEY = "..."
    $env:AZURE_SPEECH_KEY = "..."
    $env:AZURE_SPEECH_REGION = "..."

Eredmény: kinézet képek/facebook/hirdetes/kuldetes/   → utána szólj Claude-nak.
"""
import base64
import os
import sys
import time
import urllib.request

try:
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")
except Exception:
    pass

GYOKER = os.path.dirname(os.path.abspath(__file__))
MAPPA = os.path.join(GYOKER, "kinézet képek", "facebook", "hirdetes", "kuldetes")
MODELL_VIDEO = "gemini-omni-1.1-flash"

KARTYAK = os.path.join(GYOKER, "static", "kartyak", "hu")
KOZOS = (" Keep EXACTLY the same painting, face, costume and painted style – this is a hand-painted "
         "portrait, not a photo. Epic movie-trailer feel: slow, dramatic, cinematic light. No text, no "
         "letters, no new characters, no morphing face, mouth stays closed (no speaking). 8 seconds.")
JELENETEK = {
    "galilei": {"kep": os.path.join(KARTYAK, "fizika_7_galilei.png"), "video":
        "Bring this painted portrait to life: slow push-in, the scientist slowly lifts his eyes toward the "
        "night sky, stars begin to sparkle and drift behind him, candlelight flickers on his face." + KOZOS},
    "curie": {"kep": os.path.join(KARTYAK, "kemia_7_curie.png"), "video":
        "Bring this painted portrait to life: the scientist looks up from her work with quiet determination, "
        "a soft green-blue glow pulses from the glass flask, light dances on her face, slow camera drift." + KOZOS},
    "turing": {"kep": os.path.join(KARTYAK, "digitalis_7_turing.png"), "video":
        "Bring this painted portrait to life: the mathematician narrows his eyes in thought, then a small "
        "confident smile, glowing lines of light ripple through the background like a solved puzzle, "
        "slow cinematic push-in." + KOZOS},
    "bolyai": {"kep": os.path.join(KARTYAK, "matematika_7_bolyai.png"), "video":
        "Bring this painted portrait to life: the young mathematician turns his head toward the viewer, "
        "golden geometric lines and circles slowly draw themselves in the air around him, wind moves his "
        "hair, slow heroic low-angle camera move." + KOZOS},
}

# Narráció – rövid, trailer-ritmusú mondatok. NE állítsa, hogy „hivatalos kerettanterv”
# (Sándor 09-08-i döntése): „az évfolyam témakörei szerint”.
NARRACIO = {
    "hu": ("hu-HU", "hu-HU-TamasNeural", [
        "Galilei az égre nézett. És kérdezett.",
        "Marie Curie nem adta fel. Soha.",
        "Turing megfejtette, amit senki más.",
        "Bolyai János új világot rajzolt.",
        "Mindegyikük egyszer gyerek volt, aki tanult.",
        "Most rajtad a sor.",
        "Minden lecke pontot ér. Minden pont egy hőst.",
        "TutorIAcademia. Próbáld ki ingyen.",
    ]),
    "es": ("es-ES", "es-ES-AlvaroNeural", [
        "Galileo miró al cielo. Y se preguntó.",
        "Marie Curie no se rindió. Nunca.",
        "Turing resolvió lo que nadie podía.",
        "Bolyai dibujó un mundo nuevo.",
        "Todos ellos fueron niños que aprendieron.",
        "Ahora te toca a ti.",
        "Cada lección da puntos. Cada punto, un héroe.",
        "TutorIAcademia. Pruébalo gratis.",
    ]),
}


# ══ HOLLYWOOD-VÁLTOZAT (12-05, Sándor: „valami hollywoodosat, lenyűgözőt”) ═══════
# 6 epikus jelenet: előbb a képek (OpenAI, kb. 1,5 $), aztán mozgás (Gemini Omni,
# kb. 5,4 $). Stílus: prémium animációs film (NEM fotó: valódinak tűnő gyerek-arcot
# nem készítünk). Klasszikus trailer-narráció: „Egy világban, ahol…”
#     python video_kuldetes.py hollywood        (kép + mozgás + hang, kb. 7 $)
HW_STILUS = ("Epic cinematic frame from a premium animated feature film (high-end stylized 3D animation look, "
             "NOT photorealistic, no realistic human faces), dramatic volumetric light, god rays, rich color "
             "grading teal-and-gold, shallow depth of field, anamorphic widescreen feel, ultra detailed. No text, "
             "no letters, no logos, no watermarks. Vertical 2:3 composition. ")
HW_JELENETEK = {
    "1_vihar": {"kep": HW_STILUS + "A huge thunderstorm over a sleeping city at night, lightning splits the purple "
                "sky, rain everywhere; among hundreds of dark windows ONE small window glows warm golden.",
                "video": "Dramatic aerial camera rush through the rain toward the single glowing window, lightning "
                "flashes, clouds roll, epic movie-trailer opening. Keep the same style. No text. 8 seconds."},
    "2_konyv": {"kep": HW_STILUS + "Close-up on a desk in a dark child's room: an old school book bursts open and a "
                "galaxy of golden light, glowing numbers, letters and planets explodes upward from its pages.",
                "video": "The book's light explodes upward in slow motion, glowing particles swirl like a galaxy, "
                "camera tilts up following them, awe and wonder. Keep the same style. No readable text. 8 seconds."},
    "3_hosok": {"kep": HW_STILUS + "Three legendary scientists as heroic silhouettes stepping out of giant glowing "
                "golden trading cards in a cathedral of light: one with a brass telescope, one holding a softly "
                "glowing green flask, one beside a huge mechanical code machine. Low epic hero angle, mist.",
                "video": "The three heroic figures step forward out of the glowing cards in slow motion, mist swirls, "
                "light beams sweep, slow heroic push-in. Keep the same style. No text. 8 seconds."},
    "4_repules": {"kep": HW_STILUS + "A brave animated kid (stylized animation character, about 10 years old) flies "
                  "through a vast tunnel of floating glowing cards, formulas and maps, scarf flowing, joyful "
                  "determined face, speed and wonder.",
                  "video": "Fast exhilarating flight forward through the tunnel of glowing cards and symbols, the kid "
                  "spins and laughs, cards whoosh past the camera, epic speed. Keep the same style. No text. 8 seconds."},
    "5_csucs": {"kep": HW_STILUS + "The same animated kid stands triumphantly on a mountain peak above the clouds at "
                "sunrise, arms raised, a ring of glowing golden cards orbiting around, golden light everywhere.",
                "video": "Slow epic orbiting camera move around the kid on the peak, the cards orbit, the sun rises "
                "and floods the clouds with gold, triumphant finale. Keep the same style. No text. 8 seconds."},
    "6_fenyt": {"kep": HW_STILUS + "A giant warm glowing lightbulb rises out of a sea of golden clouds at dawn, rays of "
                "light radiate outward across the sky, majestic, simple, centered, lots of empty sky above.",
                "video": "The glowing lightbulb slowly rises, light rays pulse and spread, clouds drift, calm majestic "
                "final shot, camera slowly pulls back. Keep the same style. No text. 8 seconds."},
}
HW_NARRACIO = {
    "hu": ("hu-HU", "hu-HU-TamasNeural", [
        "Egy világ, ahol a házi feladat sosem ér véget…",
        "…egy gyerek mindent megváltoztat.",
        "A történelem legnagyobb zsenijei várnak rá.",
        "Minden kérdés egy kaland.",
        "Minden válasz egy győzelem.",
        "Tutoria Akadémia. A tanulás új korszaka. Próbáld ki ingyen.",
    ]),
    "es": ("es-ES", "es-ES-AlvaroNeural", [
        "En un mundo donde los deberes nunca terminan…",
        "…un niño lo cambiará todo.",
        "Las mentes más grandes le esperan.",
        "Cada pregunta, una aventura.",
        "Cada respuesta, una victoria.",
        "TutorIAcademia. Una nueva era para aprender. Pruébalo gratis.",
    ]),
}


# Magyar narrátor-jelöltek (12-06): Tamás idegesítő volt. A "Multilingual" hangok
# a <lang xml:lang='hu-HU'> taggal magyarul beszélnek.  (név, többnyelvű?, tempó, hangmagasság)
HU_JELOLTEK = {
    "A": ("hu-HU-TamasNeural", False, "-15%", "-12%"),
    "B": ("en-US-AndrewMultilingualNeural", True, "-5%", "-6%"),
    "C": ("en-US-BrianMultilingualNeural", True, "-5%", "-6%"),
    "D": ("de-DE-FlorianMultilingualNeural", True, "-5%", "-6%"),
    "E": ("en-US-DavisMultilingualNeural", True, "-5%", "-6%"),
    "F": ("hu-HU-NoemiNeural", False, "-10%", "-4%"),
}
MINTA_SZOVEG = "Egy világ, ahol a házi feladat sosem ér véget… Tutoria Akadémia. Próbáld ki ingyen."


def _azure_mp3(sor: str, lang: str, hang: str, tobbnyelvu: bool, tempo: str, magassag: str, ki: str) -> bool:
    kulcs = (os.environ.get("AZURE_SPEECH_KEY") or "").strip()
    regio = (os.environ.get("AZURE_SPEECH_REGION") or "").strip().lower().replace(" ", "")
    if not kulcs or not regio:
        print("Nincs AZURE_SPEECH_KEY / AZURE_SPEECH_REGION ebben az ablakban.")
        return False
    belso = f"<prosody rate='{tempo}' pitch='{magassag}'>{sor}</prosody>"
    if tobbnyelvu:
        belso = f"<lang xml:lang='{lang}'>{belso}</lang>"
    ssml = (f"<speak version='1.0' xmlns='http://www.w3.org/2001/10/synthesis' xml:lang='{lang}'>"
            f"<voice name='{hang}'>{belso}</voice></speak>").encode("utf-8")
    req = urllib.request.Request(f"https://{regio}.tts.speech.microsoft.com/cognitiveservices/v1",
                                 data=ssml, method="POST", headers={
        "Ocp-Apim-Subscription-Key": kulcs, "Content-Type": "application/ssml+xml",
        "X-Microsoft-OutputFormat": "audio-24khz-96kbitrate-mono-mp3", "User-Agent": "TutorIA-trailer"})
    try:
        with urllib.request.urlopen(req, timeout=30) as v:
            with open(ki, "wb") as f:
                f.write(v.read())
        print("   OK →", ki)
        return True
    except Exception as e:
        print(f"   ! {os.path.basename(ki)}: {type(e).__name__}: {str(e)[:200]}")
        return False


def hangminta() -> int:
    """Hollywood mappába: minta_A.mp3 … minta_F.mp3 – meghallgatod, választasz."""
    hollywood_mod()
    os.makedirs(MAPPA, exist_ok=True)
    hiba = 0
    for betu, (hang, tn, tempo, mag) in HU_JELOLTEK.items():
        if not _azure_mp3(MINTA_SZOVEG, "hu-HU", hang, tn, tempo, mag, os.path.join(MAPPA, f"minta_{betu}.mp3")):
            hiba += 1
    print("\nHallgasd meg a minta_A … minta_F fájlokat, és írd meg Claude-nak, melyik betű tetszik.")
    return 1 if hiba else 0


def magyar_narracio(betu: str) -> int:
    """A kiválasztott hanggal újra elkészíti a narr_hu_1..6.mp3-at (felülírja)."""
    hollywood_mod()
    if betu not in HU_JELOLTEK:
        print("Ismeretlen betű. Lehet:", ", ".join(HU_JELOLTEK))
        return 1
    hang, tn, tempo, mag = HU_JELOLTEK[betu]
    hiba = 0
    for i, sor in enumerate(HW_NARRACIO["hu"][2], start=1):
        if not _azure_mp3(sor, "hu-HU", hang, tn, tempo, mag, os.path.join(MAPPA, f"narr_hu_{i}.mp3")):
            hiba += 1
    print("\nKész" + (" (volt hiba)" if hiba else "") + ". Szólj Claude-nak: ráteszi a videóra.")
    return 1 if hiba else 0


def hw_kepek() -> int:
    k = os.environ.get("OPENAI_API_KEY")
    if not k:
        print('Nincs OPENAI_API_KEY. PowerShellben: $env:OPENAI_API_KEY = "ide-a-sajat-kulcsod"')
        return 1
    import figura_kepek as fk
    from openai import OpenAI
    os.makedirs(MAPPA, exist_ok=True)
    hiba = 0
    for nev, j in JELENETEK.items():
        if os.path.exists(j["kep"]):
            print("megvan:", j["kep"])
            continue
        print(f"Kép: {nev}… (kb. 1 perc)", flush=True)
        try:
            v = fk._hivas(OpenAI(api_key=k).images.generate, model=fk.MODELL, size="1024x1536", n=1,
                          quality="high", prompt=j["kep_prompt"])
            with open(j["kep"], "wb") as f:
                f.write(fk._kep_bajt(v))
            print("   OK →", j["kep"])
        except Exception as e:
            hiba += 1
            print(f"   ! nem sikerült: {type(e).__name__}: {str(e)[:300]}")
    return 1 if hiba else 0


def hollywood_mod() -> None:
    """A globális jelenet- és narrációlistát a hollywoodira cseréli, külön mappába."""
    global JELENETEK, NARRACIO, MAPPA
    MAPPA = os.path.join(GYOKER, "kinézet képek", "facebook", "hirdetes", "hollywood")
    JELENETEK = {n: {"kep": os.path.join(MAPPA, n + ".png"), "kep_prompt": j["kep"], "video": j["video"]}
                 for n, j in HW_JELENETEK.items()}
    NARRACIO = HW_NARRACIO



def _gemini_kulcs() -> str:
    for v in ("GEMINI_API_KEY", "GOOGLE_API_KEY"):
        k = (os.environ.get(v) or "").strip().strip("'\"")
        if k and not k.startswith("sk-"):
            return k
    return ""


# Milyen képarányokat próbáljon sorban (a mozgás-videók fekvő változata csak 16:9-et kér).
ARANYOK = ("9:16", "16:9")


def videok() -> int:
    k = _gemini_kulcs()
    if not k:
        print('Nincs Gemini-kulcs. PowerShellben: $env:GEMINI_API_KEY = "ide-a-sajat-kulcsod"')
        return 1
    try:
        from google import genai
        from google.genai import types
    except ImportError:
        print("Hiányzik a csomag. Futtasd:  pip install -U google-genai")
        return 1
    kliens = genai.Client(api_key=k, http_options=types.HttpOptions(timeout=900 * 1000))
    if not hasattr(kliens, "interactions"):
        print("Régi a google-genai csomag. Futtasd:  pip install -U google-genai")
        return 1
    hiba = 0
    os.makedirs(MAPPA, exist_ok=True)
    for nev, j in JELENETEK.items():
        ki = os.path.join(MAPPA, f"{nev}.mp4")
        if os.path.exists(ki):
            print("megvan:", ki)
            continue
        if not os.path.exists(j["kep"]):
            print("Nem találom a kártyaképet:", j["kep"])
            hiba += 1
            continue
        print(f"\nMozgó jelenet: {nev}… (1–3 perc, ne zárd be)", flush=True)
        try:
            fel = kliens.files.upload(file=j["kep"], config={"mime_type": "image/png"})
            while getattr(fel.state, "name", str(fel.state)) == "PROCESSING":
                time.sleep(2)
                fel = kliens.files.get(name=fel.name)
            # Álló (9:16) a Reels miatt – az előző trailer is álló volt. Ha a modell nem
            # fogadja el, fekvővel (16:9) próbálja újra; Claude vágáskor igazítja.
            inter = None
            for arany in ARANYOK:
                try:
                    inter = kliens.interactions.create(
                        model=MODELL_VIDEO,
                        input=[{"type": "image", "uri": fel.uri, "mime_type": "image/png"},
                               {"type": "text", "text": j["video"]}],
                        response_format={"type": "video", "aspect_ratio": arany, "duration": "8s",
                                         "resolution": "720p", "delivery": "uri"},
                        generation_config={"video_config": {"task": "image_to_video"}},
                        background=True,
                    )
                    print("   képarány:", arany, flush=True)
                    break
                except Exception as e:
                    print(f"   ({arany} nem ment: {str(e)[:120]})", flush=True)
            if inter is None:
                hiba += 1
                continue
            kezd = time.time()
            while str(getattr(inter, "status", "")) in ("in_progress", "queued", "requires_continuation") \
                    and time.time() - kezd < 1500:
                time.sleep(10)
                print(f"   … {int(time.time() - kezd)} mp", flush=True)
                inter = kliens.interactions.get(inter.id)
            if str(getattr(inter, "status", "")) != "completed":
                hiba += 1
                print("   ! nem készült el:", str(getattr(inter, "errors", ""))[:400])
                continue
            ov = getattr(inter, "output_video", None)
            if ov is None:
                hiba += 1
                print("   ! nem jött videó (szűrő?):", str(inter)[:300])
                continue
            if getattr(ov, "data", None):
                adat = base64.b64decode(ov.data)
            else:
                nevf = "files/" + ov.uri.split("/")[-1].split("?")[0].split(":")[0]
                for _ in range(120):
                    try:
                        if getattr(kliens.files.get(name=nevf).state, "name", "") != "PROCESSING":
                            break
                    except Exception:
                        break
                    time.sleep(5)
                adat = kliens.files.download(file=ov.uri)
            with open(ki, "wb") as f:
                f.write(adat)
            print("   OK →", ki)
        except Exception as e:
            hiba += 1
            print(f"   ! nem sikerült: {type(e).__name__}: {str(e)[:400]}")
    return 1 if hiba else 0


def hangok() -> int:
    kulcs = (os.environ.get("AZURE_SPEECH_KEY") or "").strip()
    regio = (os.environ.get("AZURE_SPEECH_REGION") or "").strip().lower().replace(" ", "")
    if not kulcs or not regio:
        print("Nincs AZURE_SPEECH_KEY / AZURE_SPEECH_REGION ebben az ablakban.")
        return 1
    os.makedirs(MAPPA, exist_ok=True)
    url = f"https://{regio}.tts.speech.microsoft.com/cognitiveservices/v1"
    hiba = 0
    for nyelv, (lang, hang, sorok) in NARRACIO.items():
        for i, sor in enumerate(sorok, start=1):
            ki = os.path.join(MAPPA, f"narr_{nyelv}_{i}.mp3")
            if os.path.exists(ki):
                continue
            ssml = (f"<speak version='1.0' xml:lang='{lang}'><voice name='{hang}'>"
                    f"<prosody rate='-8%' pitch='-4%'>{sor}</prosody></voice></speak>").encode("utf-8")
            req = urllib.request.Request(url, data=ssml, method="POST", headers={
                "Ocp-Apim-Subscription-Key": kulcs, "Content-Type": "application/ssml+xml",
                "X-Microsoft-OutputFormat": "audio-24khz-96kbitrate-mono-mp3",
                "User-Agent": "TutorIA-trailer"})
            try:
                with urllib.request.urlopen(req, timeout=30) as v:
                    with open(ki, "wb") as f:
                        f.write(v.read())
                print("   OK →", ki)
            except Exception as e:
                hiba += 1
                print(f"   ! {nyelv} {i}. sor: {type(e).__name__}: {str(e)[:200]}")
    return 1 if hiba else 0


def main() -> int:
    if len(sys.argv) < 2:
        print(__doc__)
        return 0
    p = sys.argv[1]
    if p == "video":
        return videok()
    if p == "hang":
        return hangok()
    if p == "hangminta":
        return hangminta()
    if p == "magyarhang":
        return magyar_narracio((sys.argv[2] if len(sys.argv) > 2 else "").strip().upper())
    if p == "hollywood":
        hollywood_mod()
        r = hangok()
        r |= hw_kepek()
        if all(os.path.exists(j["kep"]) for j in JELENETEK.values()):
            r |= videok()
        print("\nKész" + (" (volt hiba – a fenti ! sorokat küldd el Claude-nak)" if r else "") +
              ". Szólj Claude-nak: összevágja a hollywoodi trailert.")
        return r
    if p == "osszes":
        r = hangok()
        r |= videok()
        print("\nKész" + (" (volt hiba – a fenti ! sorokat küldd el Claude-nak)" if r else "") +
              ". Szólj Claude-nak: összerakja a trailert.")
        return r
    print(__doc__)
    return 0


if __name__ == "__main__":
    sys.exit(main())
