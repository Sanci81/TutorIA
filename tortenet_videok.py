"""TÖRTÉNELMI MESE-VIDEÓK a TutorIA-hoz (2026-12-07, Claude) – Sándor ötlete: rövid, narrált
videók, amik a gyerekeknek megmutatják, MI és MIÉRT történt (pl. Nándorfehérvár, a déli harangszó).

Egy videó: 6 festett, mesekönyv-stílusú kép (OpenAI) + magyar narráció (Azure, Noémi). A
képeket, a mozgatást, a feliratokat és a zenét Claude rakja össze. Költség: kb. 1–1,5 € videónként,
EGYSZER – utána minden gyerek ingyen nézi.

Futtatás (a TutorIA mappában, PowerShellben):
    $env:OPENAI_API_KEY = "..."
    $env:AZURE_SPEECH_KEY = "..."
    $env:AZURE_SPEECH_REGION = "..."
    python tortenet_videok.py nandorfehervar
    python tortenet_videok.py nandorfehervar2          (2. verzió: képek + hang, kb. 1 €)
    python tortenet_videok.py mozgo nandorfehervar2    (2. verzió: mozgó jelenetek, kb. 7 €)
    python tortenet_videok.py ujra nandorfehervar 4_duna     (egy kép újrarajzolása mintakép alapján)

Ami már megvan, azt kihagyja. Eredmény: kinézet képek/tortenet/<téma>/  →  szólj Claude-nak.

A tények forrásai (Claude ellenőrizte, 12-07): az ostrom 1456. július 4–22.; Hunyadi hajóhada július
14-én áttörte a dunai hajózárat; 21-én éjjel visszaverték a rohamot, 22-én Kapisztrán keresztesei
indították a döntő csatát, Hunyadi követte őket, II. Mehmed megsebesült és elvonult. III. Callixtus
pápa 1456. június 29-i bullája harangszóval hívott imára a törökkel harcolókért; a győzelem után ez a
diadal emléke lett, a DÉLI időpontot 1500-ban VI. Sándor pápa rögzítette. Nándorfehérvár 1521-ig
magyar kézen maradt.
"""
import os
import sys

import figura_kepek as fk
import video_kuldetes as vk

GYOKER = os.path.dirname(os.path.abspath(__file__))

STILUS = ("Painted illustration for a premium children's history book and educational animation, ages 10-14: "
          "warm, rich colors, soft cinematic light, clean painterly style, gentle and friendly, historically "
          "faithful 15th-century clothing, armor, buildings and boats. Characters are stylized storybook figures "
          "(NOT photorealistic, no realistic portrait faces). No blood, no gore, no injuries shown. "
          "ABSOLUTELY NO text, letters, numbers, labels, writing or watermarks anywhere in the image. "
          "Wide 3:2 landscape composition with calm space at the bottom for a caption. Scene: ")

TEMAK = {
    "nandorfehervar": [
        ("1_konstantinapoly",
         "1453. Konstantinápoly eleste",
         "1453-ban II. Mehmed török szultán elfoglalta Konstantinápolyt. A következő célja Magyarország volt, "
         "és az út Nándorfehérvár várán át vezetett. Ma ezt a várost Belgrádnak hívjuk.",
         "Sultan Mehmed II as a stylized storybook figure on a white horse, wearing a large white turban and a "
         "rich caftan, in front of the massive walls of Constantinople with Ottoman red banners on the towers; "
         "behind him a long Ottoman army with tents and banners marching north along a road, evening light."),
        ("2_bulla",
         "1456. június 29. – A pápa bullája",
         "A veszély hírére III. Callixtus pápa 1456. június 29-én elrendelte, hogy szóljanak a harangok, "
         "és mindenki imádkozzon a törökkel harcolókért.",
         "An elderly Pope Callixtus III in white and red papal robes with a papal tiara, seated at a desk in a "
         "Renaissance room in Rome, sealing a parchment document with a lead seal; through the arched window a "
         "Roman church bell tower with a swinging bronze bell, soft morning light."),
        ("3_ostrom",
         "1456. július 4. – Kezdődik az ostrom",
         "Július 4-én a szultán hatalmas sereggel és sok száz ágyúval vette körül a várat. Bent Szilágyi Mihály "
         "és a katonái kitartottak.",
         "The medieval stone fortress of Belgrade on a high green hill where two wide rivers meet (the Danube "
         "and the Sava), seen from a distance; around it a huge Ottoman siege camp with many tents, banners and "
         "bronze cannons firing small puffs of smoke; on the fortress walls small defenders with red-and-white "
         "striped banners."),
        ("4_duna",
         "1456. július 14. – Csata a Dunán",
         "Július 14-én Hunyadi János hajói a Dunán áttörték a török hajók láncát, és erősítést vittek a várba.",
         "A river battle on the wide Danube in bright daylight: many small Hungarian wooden boats with "
         "red-and-white striped banners and soldiers break through a line of Ottoman galleys chained together "
         "across the river; in the front boat a determined commander in plate armor with a sword raised "
         "(John Hunyadi, stylized); the fortress on the hill in the background; splashing water, dynamic but no "
         "violence shown."),
        ("5_diadal",
         "1456. július 22. – A diadal",
         "Július 21-én éjjel a védők visszaverték a török rohamot. Másnap Kapisztrán János keresztesei rárontottak "
         "a török táborra, Hunyadi pedig a lovasaival követte őket. A szultán megsebesült, a török sereg elvonult.",
         "Morning after the battle outside the fortress: a Franciscan friar in a simple brown habit holding a "
         "wooden cross high (John of Capistrano), leading crowds of peasant crusaders with scythes and flails; "
         "behind them armored knights on horses with red-and-white banners; in the distance the Ottoman camp "
         "abandoned with fallen tents and the Ottoman army retreating far away; triumphant golden sunlight, "
         "hopeful mood, no gore."),
        ("6_harang",
         "A déli harangszó",
         "A győzelem híre bejárta Európát, és a harangszó a diadal emléke lett. 1500-ban VI. Sándor pápa délre "
         "tette a harangozást, ezért szól ma is délben a harang. Nándorfehérvár még hatvanöt évig, 1521-ig "
         "magyar kézen maradt.",
         "A peaceful Hungarian village at noon in summer: a small white church with a bell tower, the bronze bell "
         "swinging and ringing (shown with gentle motion lines), villagers and children in the field pausing and "
         "looking up at the tower with calm smiles, bright midday sun, blue sky."),
    ],
}


def kepek(tema: str) -> int:
    k = os.environ.get("OPENAI_API_KEY")
    if not k:
        print('Nincs OPENAI_API_KEY. PowerShellben: $env:OPENAI_API_KEY = "ide-a-sajat-kulcsod"')
        return 1
    from openai import OpenAI
    kliens = OpenAI(api_key=k)
    mappa = os.path.join(GYOKER, "kinézet képek", "tortenet", tema)
    os.makedirs(mappa, exist_ok=True)
    hiba = 0
    for nev, _cim, _narr, kep in TEMAK[tema]:
        ki = os.path.join(mappa, nev + ".png")
        if os.path.exists(ki):
            print("megvan:", ki)
            continue
        print(f"Kép: {nev}… (kb. 1 perc)", flush=True)
        try:
            v = fk._hivas(kliens.images.generate, model=fk.MODELL, size="1536x1024", n=1, quality="high",
                          prompt=STILUS + kep)
            with open(ki, "wb") as f:
                f.write(fk._kep_bajt(v))
            print("   OK →", ki)
        except Exception as e:
            hiba += 1
            print(f"   ! nem sikerült: {type(e).__name__}: {str(e)[:300]}")
    return 1 if hiba else 0


def hang(tema: str) -> int:
    mappa = os.path.join(GYOKER, "kinézet képek", "tortenet", tema)
    os.makedirs(mappa, exist_ok=True)
    hiba = 0
    for nev, _cim, narr, _kep in TEMAK[tema]:
        ki = os.path.join(mappa, nev + ".mp3")
        if os.path.exists(ki):
            print("megvan:", ki)
            continue
        if not vk._azure_mp3(narr, "hu-HU", "hu-HU-NoemiNeural", False, "0%", "0%", ki):
            hiba += 1
    return 1 if hiba else 0


# 2026-12-08: a 4. kép vára nem hasonlított a 3. képére → újrarajzolás a 3. kép várával mint mintával.
UJRA = {
    ("nandorfehervar", "4_duna"): ("3_ostrom",
        "Use ONLY the fortress from this reference image: draw EXACTLY the same fortress (same tall square keep, "
        "same light stone walls and round towers, same high green hill, same position where two wide rivers "
        "meet), but seen from the river, from a lower angle, in the background. Remove the Ottoman camp and the "
        "cannons. NEW SCENE: "),
}


def ujra(tema: str, nev: str) -> int:
    k = os.environ.get("OPENAI_API_KEY")
    if not k:
        print('Nincs OPENAI_API_KEY. PowerShellben: $env:OPENAI_API_KEY = "ide-a-sajat-kulcsod"')
        return 1
    if (tema, nev) not in UJRA:
        print("Ehhez nincs újrarajzolási minta:", tema, nev)
        return 1
    minta, elotag = UJRA[(tema, nev)]
    kep = next(x[3] for x in TEMAK[tema] if x[0] == nev)
    mappa = os.path.join(GYOKER, "kinézet képek", "tortenet", tema)
    ki = os.path.join(mappa, nev + "_uj.png")
    from openai import OpenAI
    kliens = OpenAI(api_key=k)
    print(f"Kép újra: {nev} (minta: {minta})… (kb. 1-2 perc)", flush=True)
    try:
        with open(os.path.join(mappa, minta + ".png"), "rb") as f:
            v = fk._hivas(kliens.images.edit, model=fk.MODELL, image=f, size="1536x1024", quality="high",
                          input_fidelity="high", prompt=STILUS + elotag + kep)
        with open(ki, "wb") as f:
            f.write(fk._kep_bajt(v))
        print("   OK →", ki, "\nKész. Szólj Claude-nak: kicseréli a videóban.")
        return 0
    except Exception as e:
        print(f"   ! nem sikerült: {type(e).__name__}: {str(e)[:300]}")
        return 1


# ───────────── 2. VERZIÓ (2026-12-08, Sándor kérése): MOZGÓ videó, HELYES zászlók, + a Habsburg király ─────────────
# Tények (Claude ellenőrizte 12-08): V. (Utószülött) László 1440. febr. 22-én született, Habsburg, 1456-ban 16 éves;
# a török veszély idején Cillei Ulrikkal elhagyta az országot (Bécsbe ment), csak 1456 novemberében jött Nándorfehérvárra.
# Hunyadi János 1456. augusztus 11-én a táborban kitört pestisben halt meg.
# Zászlók: a piros alapú félhold-csillagos török zászló 1844-es (a félhold-csillag a 18. sz. második felétől jelenik
# meg) → 1456-ra: lófarkas hadijelvény (tug) + egyszínű piros és fehér zászlók, jel NÉLKÜL.
ZASZLO_HU = ("Hungarian banners: red-and-white horizontal striped banners (Arpad stripes) and red banners with a white "
             "double cross (patriarchal cross with two crossbars) standing on a small green triple hill. ")
ZASZLO_HUNYADI = "Hunyadi's own banner: blue field with a black raven holding a gold ring in its beak. "
ZASZLO_KERESZTES = "Crusader banners: white field with a plain red cross. "
ZASZLO_TR = ("Ottoman standards of 1456 ONLY: tall horsetail standards (tugh: wooden poles topped with a gilded ball "
             "finial and long hanging horsetails) and PLAIN solid red or PLAIN white silk banners with NO symbol at all. "
             "ABSOLUTELY NO crescent moons and NO stars anywhere, not on flags, not on pole tops, not on tents. ")
CSERE = ("Keep EVERYTHING else exactly as in this image: the same composition, painting style, colors, people, faces, "
         "clothes, buildings, landscape and light. Change ONLY the flags and pole tops as follows. ")

# nev, (kis felirat, nagy felirat), narráció ("atvesz:<régi>" = a régi mp3), kép: ("atvesz", régi) | ("csere", régi, prompt)
# | ("uj", prompt), mozgás-prompt
NF2 = [
    ("1_konstantinapoly", ("1453", "Konstantinápoly elfoglalása"), "atvesz:1_konstantinapoly",
     ("csere", "1_konstantinapoly.png", ZASZLO_TR + "Replace every crescent banner with a plain red or plain white "
      "banner, replace the crescent pole tops with gilded ball finials, and add two horsetail standards (tugh) "
      "behind the sultan."),
     "The banners and horsetail standards sway slowly in the evening wind, the white horse breathes and moves its "
     "head a little, the soldiers stand still, warm light flickers."),
    ("2_kiraly", ("1456 tavasza", "A király Bécsbe távozik"),
     "Magyarország királya ekkor a Habsburg-családból származó, tizenhat éves V. László volt. A török veszély idején "
     "rokonával, Cillei Ulrikkal Bécsbe távozott. Az ország védelme Hunyadi Jánosra maradt.",
     ("uj", "King Ladislaus V of Hungary, a slim 16-year-old teenage boy with shoulder-length fair hair, wearing a "
      "golden open crown and a rich 15th-century royal mantle, riding a brown horse out through the gate of a "
      "medieval stone royal castle, on a road leading west towards distant hills; beside him Count Ulrich of Cilli, "
      "an older nobleman with a dark beard in a fur-trimmed robe, and a few armored knights behind them. Banners: "
      "Austrian red-white-red horizontal banners (three bands) and " + ZASZLO_HU + "Cloudy spring morning, the "
      "mood is a quiet departure; townspeople at the gate watch them leave with worried faces."),
     "The riders move slowly forward along the road, the horses walk calmly, the banners flutter, the clouds drift, "
     "the townspeople at the gate stay in place."),
    ("3_bulla", ("1456. június 29.", "A pápa bullája"), "atvesz:2_bulla", ("atvesz", "2_bulla.png"),
     "The pope slowly presses the seal onto the parchment, the curtain moves softly, the bell in the window swings "
     "gently."),
    ("4_ostrom", ("1456. július 4.", "Kezdődik az ostrom"), "atvesz:3_ostrom",
     ("csere", "3_ostrom.png", "On the fortress walls: " + ZASZLO_HU + "In the Ottoman camp: " + ZASZLO_TR),
     "The cannons fire one after another with small puffs of smoke, the smoke drifts, the banners flutter, the river "
     "water shimmers, the camera slowly pushes in towards the fortress."),
    ("5_duna", ("1456. július 14.", "Csata a Dunán"), "atvesz:4_duna",
     ("csere", "4_duna_uj.png", "The banner on the commander's boat: " + ZASZLO_HUNYADI + "Other banners on the "
      "Hungarian boats: " + ZASZLO_HU + "The shield in the front boat: red-and-white Arpad stripes. On the Ottoman "
      "galleys: " + ZASZLO_TR + "Replace the green banner and every crescent with plain red or white banners."),
     "The oarsmen row hard, the boats move forward through splashing water, the banners flutter, the chain between "
     "the galleys strains, the commander keeps his sword raised steadily, the fortress stays still in the background."),
    ("6_diadal", ("1456. július 22.", "A diadal"),
     "Július 21-én éjjel a védők visszaverték a török rohamot. Másnap Kapisztrán János keresztesei rárontottak a török "
     "táborra, Hunyadi pedig a lovasaival követte őket. A szultán megsebesült, a török sereg elvonult. Hunyadi János "
     "néhány héttel később, augusztus 11-én, a táborban kitört pestisben meghalt.",
     ("csere", "5_diadal.png", "The knights: " + ZASZLO_HU + ZASZLO_HUNYADI + "The peasant crusaders: " +
      ZASZLO_KERESZTES + "The retreating Ottoman army in the distance: " + ZASZLO_TR),
     "The crowd of crusaders walks forward, the friar holds the cross high, the banners flutter, dust rises in the "
     "golden morning light, far away the Ottoman army keeps retreating."),
    ("7_harang", ("1500-tól", "A déli harangszó"), "atvesz:6_harang", ("atvesz", "6_harang.png"),
     "The bronze bell swings and rings in the tower, the villagers look up, the grass and the clouds move gently."),
]
MOZGO_VEG = (" Keep the painted storybook style and the exact composition, characters, faces, clothes and flags of "
             "the image. Slow, calm cinematic camera movement. Only subtle natural motion. No new objects or people, "
             "no text, no morphing, faces stay unchanged, no blood.")


def _nf2_mappak():
    regi = os.path.join(GYOKER, "kinézet képek", "tortenet", "nandorfehervar")
    uj = os.path.join(GYOKER, "kinézet képek", "tortenet", "nandorfehervar2")
    os.makedirs(uj, exist_ok=True)
    return regi, uj


def nf2_kepek_hangok() -> int:
    """1. lépés: képek (5 db új/javított, kb. 1 €) + narráció. A mozgó videó KÜLÖN lépés, Claude ellenőrzése után."""
    import shutil
    regi, uj = _nf2_mappak()
    k = os.environ.get("OPENAI_API_KEY")
    if not k:
        print('Nincs OPENAI_API_KEY. PowerShellben: $env:OPENAI_API_KEY = "ide-a-sajat-kulcsod"')
        return 1
    from openai import OpenAI
    kliens = OpenAI(api_key=k)
    hiba = 0
    for nev, _fel, narr, kep, _mozgas in NF2:
        ki = os.path.join(uj, nev + ".png")
        if os.path.exists(ki):
            print("megvan:", ki)
        elif kep[0] == "atvesz":
            shutil.copy(os.path.join(regi, kep[1]), ki)
            print("átvéve:", ki)
        else:
            print(f"Kép: {nev}… (kb. 1-2 perc)", flush=True)
            try:
                if kep[0] == "csere":
                    with open(os.path.join(regi, kep[1]), "rb") as f:
                        v = fk._hivas(kliens.images.edit, model=fk.MODELL, image=f, size="1536x1024",
                                      quality="high", input_fidelity="high", prompt=CSERE + kep[2])
                else:
                    v = fk._hivas(kliens.images.generate, model=fk.MODELL, size="1536x1024", n=1,
                                  quality="high", prompt=STILUS + kep[1])
                with open(ki, "wb") as f:
                    f.write(fk._kep_bajt(v))
                print("   OK →", ki)
            except Exception as e:
                hiba += 1
                print(f"   ! nem sikerült: {type(e).__name__}: {str(e)[:300]}")
        hki = os.path.join(uj, nev + ".mp3")
        if os.path.exists(hki):
            continue
        if narr.startswith("atvesz:"):
            shutil.copy(os.path.join(regi, narr.split(":", 1)[1] + ".mp3"), hki)
        elif not vk._azure_mp3(narr, "hu-HU", "hu-HU-NoemiNeural", False, "0%", "0%", hki):
            hiba += 1
    print("\nKész" + (" (volt hiba – a ! sorokat küldd el Claude-nak)" if hiba else "") +
          ". Szólj Claude-nak: megnézi a képeket, MIELŐTT a fizetős mozgó videó indul.")
    return 1 if hiba else 0


def nf2_mozgo(csak=None, utotag="") -> int:
    """2. lépés: minden képből 8 mp-es mozgó jelenet (Gemini, kb. 1 €/db). Ami megvan, kihagyja."""
    import base64
    import time
    from PIL import Image
    _regi, uj = _nf2_mappak()
    k = vk._gemini_kulcs()
    if not k:
        print('Nincs Gemini-kulcs. PowerShellben: $env:GEMINI_API_KEY = "ide-a-sajat-kulcsod"')
        return 1
    from google import genai
    from google.genai import types
    kliens = genai.Client(api_key=k, http_options=types.HttpOptions(timeout=900 * 1000))
    hiba = 0
    for nev, _fel, _narr, _kep, mozgas in NF2:
        if csak and nev != csak:
            continue
        ki = os.path.join(uj, nev + utotag + ".mp4")
        if os.path.exists(ki):
            print("megvan:", ki)
            continue
        kep = os.path.join(uj, nev + ".png")
        if not os.path.exists(kep):
            print("Nincs kép:", kep, "– előbb:  python tortenet_videok.py nandorfehervar2")
            hiba += 1
            continue
        # 3:2 → 16:9 középről vágva, hogy a modell ne torzítson
        kv = os.path.join(uj, nev + "_169.png")
        im = Image.open(kep).convert("RGB")
        m = round(im.width * 9 / 16)
        f0 = (im.height - m) // 2
        im.crop((0, f0, im.width, f0 + m)).save(kv)
        print(f"\nMozgó jelenet: {nev}… (1–4 perc, ne zárd be)", flush=True)
        try:
            fel = kliens.files.upload(file=kv, config={"mime_type": "image/png"})
            while getattr(fel.state, "name", str(fel.state)) == "PROCESSING":
                time.sleep(2)
                fel = kliens.files.get(name=fel.name)
            inter = kliens.interactions.create(
                model=vk.MODELL_VIDEO,
                input=[{"type": "image", "uri": fel.uri, "mime_type": "image/png"},
                       {"type": "text", "text": mozgas + MOZGO_VEG}],
                response_format={"type": "video", "aspect_ratio": "16:9", "duration": "8s",
                                 "resolution": "720p", "delivery": "uri"},
                generation_config={"video_config": {"task": "image_to_video"}},
                background=True,
            )
            kezd = time.time()
            while str(getattr(inter, "status", "")) in ("in_progress", "queued", "requires_continuation") \
                    and time.time() - kezd < 1500:
                time.sleep(10)
                print(f"   … {int(time.time() - kezd)} mp", flush=True)
                inter = kliens.interactions.get(inter.id)
            ov = getattr(inter, "output_video", None)
            if str(getattr(inter, "status", "")) != "completed" or ov is None:
                hiba += 1
                print("   ! nem készült el:", str(getattr(inter, "errors", "") or inter)[:400])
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
    print("\nKész" + (" (volt hiba – a ! sorokat küldd el Claude-nak)" if hiba else "") +
          ". Szólj Claude-nak: összerakja a videót.")
    return 1 if hiba else 0


# 12-08 Claude-ellenőrzés után javítandó részletek (csak ezek változnak, minden más marad):
NF2_JAVIT = {
    "1_konstantinapoly": "In the city in the background, remove ALL minarets (the slender towers next to the big domed "
                         "church) – in 1453 the great church had no minarets yet. Keep the domes and the rest unchanged.",
    "4_ostrom": "On the fortress walls and on the top of the keep, replace every red flag with a single white cross by a "
                "red flag with a white DOUBLE cross (patriarchal cross: two horizontal bars, the upper one shorter) "
                "standing on a small green triple hill. Keep the red-and-white striped flags.",
    "6_diadal": "The Franciscan friar in the brown habit must hold a tall simple WOODEN CROSS high in his raised hand "
                "instead of the blue banner. Move the blue banner with the black raven into the hand of the armored "
                "knight on the white horse behind him.",
}


def nf2_javit() -> int:
    """Részletjavítás a 2. verzió képein (kb. 0,2 €/kép). A régi kép <nev>_elozo.png néven megmarad."""
    import shutil
    _regi, uj = _nf2_mappak()
    k = os.environ.get("OPENAI_API_KEY")
    if not k:
        print('Nincs OPENAI_API_KEY. PowerShellben: $env:OPENAI_API_KEY = "ide-a-sajat-kulcsod"')
        return 1
    from openai import OpenAI
    kliens = OpenAI(api_key=k)
    hiba = 0
    for nev, javitas in NF2_JAVIT.items():
        kep = os.path.join(uj, nev + ".png")
        elozo = os.path.join(uj, nev + "_elozo.png")
        if os.path.exists(elozo):
            print("már javítva:", kep)
            continue
        print(f"Javítás: {nev}… (kb. 1-2 perc)", flush=True)
        try:
            with open(kep, "rb") as f:
                v = fk._hivas(kliens.images.edit, model=fk.MODELL, image=f, size="1536x1024", quality="high",
                              input_fidelity="high", prompt=CSERE.replace("Change ONLY the flags and pole tops as "
                                                                          "follows. ", "Change ONLY this: ") + javitas)
            shutil.copy(kep, elozo)
            with open(kep, "wb") as f:
                f.write(fk._kep_bajt(v))
            print("   OK →", kep)
        except Exception as e:
            hiba += 1
            print(f"   ! nem sikerült: {type(e).__name__}: {str(e)[:300]}")
    print("\nKész" + (" (volt hiba – a ! sorokat küldd el Claude-nak)" if hiba else "") +
          ". Szólj Claude-nak: újra megnézi a képeket.")
    return 1 if hiba else 0


# 12-08 este – Sándor észrevételei: „hasburg”-nak ejti; „Kapisztrán … János” között nagy a szünet; a vége (harang) túl mesés.
# A narrációból 2-3 változat készül (ingyenes Azure), Claude méri a szüneteket és kiválasztja a jót.
NF2_HANG_VALTOZAT = {
    # 12-08: a „Callixtus”-t c-vel (cs/ts hanggal) olvasta → magyarul Kallixtusz
    "3_bulla": [
        "A veszély hírére Harmadik Kallixtusz pápa 1456. június 29-én elrendelte, hogy szóljanak a harangok, és "
        "mindenki imádkozzon a törökkel harcolókért.",
    ],
    "2_kiraly": [
        "Magyarország királya ekkor a <sub alias='Habszburg'>Habsburg</sub>-családból származó, tizenhat éves V. László "
        "volt. A török veszély idején rokonával, Cillei Ulrikkal Bécsbe távozott. Az ország védelme Hunyadi Jánosra maradt.",
        "Magyarország királya ekkor a Habzburg-családból származó, tizenhat éves V. László volt. A török veszély idején "
        "rokonával, Cillei Ulrikkal Bécsbe távozott. Az ország védelme Hunyadi Jánosra maradt.",
    ],
    "6_diadal": [
        "Július 21-én éjjel a védők visszaverték a török rohamot. Másnap a keresztesek Kapisztrán János vezetésével "
        "rárontottak a török táborra, Hunyadi pedig a lovasaival követte őket. A szultán megsebesült, a török sereg "
        "elvonult. Hunyadi János néhány héttel később, augusztus 11-én, a táborban kitört pestisben meghalt.",
        "Július 21-én éjjel a védők visszaverték a török rohamot. Másnap <sub alias='Kapisztránjános'>Kapisztrán "
        "János</sub> keresztesei rárontottak a török táborra, Hunyadi pedig a lovasaival követte őket. A szultán "
        "megsebesült, a török sereg elvonult. Hunyadi János néhány héttel később, augusztus 11-én, a táborban kitört "
        "pestisben meghalt.",
        "Július 21-én éjjel a védők visszaverték a török rohamot. Másnap Kapisztrán János keresztesei rárontottak a "
        "török táborra, Hunyadi pedig a lovasaival követte őket. A szultán megsebesült, a török sereg elvonult. "
        "Hunyadi János néhány héttel később, augusztus 11-én, a táborban kitört pestisben meghalt.",
    ],
}
NF2_HARANG_UJ = (
    "Serious, realistic historical painting in the same painterly technique as a premium history book (realistic "
    "proportions, NOT cartoon, NOT fairy-tale, no cute faces, no motion lines, no sparkles): a Hungarian village around "
    "the year 1500 at noon in high summer. A small whitewashed stone village church in simple late-Gothic style with a "
    "pointed-arch window and a stone bell tower with a bronze bell visible in the open belfry. In the wheat field in the "
    "foreground, adult peasants in period clothing (coarse linen shirts, wool tunics, women in white headscarves) have "
    "stopped harvesting with sickles; they stand still and quiet, some men holding their hats in their hands, some "
    "people with hands folded in prayer, all turned towards the church. One or two older children stand calmly beside "
    "their parents. Bright midday sun almost overhead, short shadows, wide calm sky. Dignified, solemn, peaceful mood. "
    "ABSOLUTELY NO text, letters or numbers. Wide 3:2 landscape composition with calm space at the bottom for a caption.")
NF2_HARANG_MOZGAS = ("The bronze bell swings slowly in the belfry, the wheat moves gently in the warm wind, the people "
                     "stand still in quiet prayer, one man slowly lowers his head, the clouds drift slowly.")


def nf2_javit2() -> int:
    """Narráció-változatok (ingyenes) + új, komolyabb harang-kép (kb. 0,2 €) + annak mozgó klipje (kb. 1 €)."""
    import shutil
    _regi, uj = _nf2_mappak()
    hiba = 0
    for nev, valtozatok in NF2_HANG_VALTOZAT.items():
        for i, szoveg in enumerate(valtozatok, 1):
            ki = os.path.join(uj, f"{nev}_v{i}.mp3")
            if os.path.exists(ki):
                print("megvan:", ki)
            elif not vk._azure_mp3(szoveg, "hu-HU", "hu-HU-NoemiNeural", False, "0%", "0%", ki):
                hiba += 1
    kep = os.path.join(uj, "7_harang.png")
    elozo = os.path.join(uj, "7_harang_elozo.png")
    if os.path.exists(elozo):
        print("már új a harang-kép:", kep)
    else:
        k = os.environ.get("OPENAI_API_KEY")
        if not k:
            print('Nincs OPENAI_API_KEY. PowerShellben: $env:OPENAI_API_KEY = "ide-a-sajat-kulcsod"')
            return 1
        from openai import OpenAI
        kliens = OpenAI(api_key=k)
        print("Kép: 7_harang (komolyabb)… (kb. 1-2 perc)", flush=True)
        try:
            v = fk._hivas(kliens.images.generate, model=fk.MODELL, size="1536x1024", n=1, quality="high",
                          prompt=NF2_HARANG_UJ)
            shutil.copy(kep, elozo)
            with open(kep, "wb") as f:
                f.write(fk._kep_bajt(v))
            print("   OK →", kep)
        except Exception as e:
            print(f"   ! nem sikerült: {type(e).__name__}: {str(e)[:300]}")
            return 1
    # a mozgó klip az új képből (7_harang_uj.mp4)
    global NF2
    NF2 = [(n, f, na, kp, (NF2_HARANG_MOZGAS if n == "7_harang" else m)) for n, f, na, kp, m in NF2]
    hiba += nf2_mozgo(csak="7_harang", utotag="_uj")
    return 1 if hiba else 0


def main() -> int:
    if len(sys.argv) > 1 and sys.argv[1] == "nandorfehervar2":
        return nf2_kepek_hangok()
    if len(sys.argv) > 2 and sys.argv[1] == "javit2" and sys.argv[2] == "nandorfehervar2":
        return nf2_javit2()
    if len(sys.argv) > 2 and sys.argv[1] == "javit" and sys.argv[2] == "nandorfehervar2":
        return nf2_javit()
    if len(sys.argv) > 2 and sys.argv[1] == "mozgo" and sys.argv[2] == "nandorfehervar2":
        return nf2_mozgo()
    if len(sys.argv) > 3 and sys.argv[1] == "ujra":
        return ujra(sys.argv[2].strip().lower(), sys.argv[3].strip())
    tema = (sys.argv[1] if len(sys.argv) > 1 else "").strip().lower()
    if tema not in TEMAK:
        print("Melyik téma? Lehet:", ", ".join(TEMAK), "   pl.:  python tortenet_videok.py nandorfehervar")
        return 1
    r = kepek(tema)
    r |= hang(tema)
    print("\nKész" + (" (volt hiba – a fenti ! sorokat küldd el Claude-nak)" if r else "") +
          ". Szólj Claude-nak: összerakja a videót.")
    return r


if __name__ == "__main__":
    sys.exit(main())
