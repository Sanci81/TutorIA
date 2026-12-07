"""MOZOGJ VELEM! – testnevelés-videók a TutorIA saját gyerekfiguráival (2026-12-06, Claude).

Sándor: a pálcikaember „gagyi” → a gyakorlatokat a kabala FIÚ és LÁNY csinálja, a
Hollywood-trailer minőségében. Gyakorlatonként EGYSZERI költség (kb. 1 $: 1 kép + 1 videó),
utána minden gyerek ugyanazt a videót látja – használatonként nem kerül pénzbe.

Lépések (a TutorIA mappában, PowerShellben):
    $env:OPENAI_API_KEY = "..."
    $env:GEMINI_API_KEY = "..."
    python mozgas_videok.py

Ami már megvan, azt kihagyja (újrafuttatható).
Egy gyakorlat videójának újragyártása (pl. ha rosszul mozog):  python mozgas_videok.py ujra karkorzes
Széles (16:9, egész tornaterem) változat mind a 6 gyakorlatból:   python mozgas_videok.py szeles Eredmény: kinézet képek/mozgas/
Utána szólj Claude-nak: ő méri ki a videókon az ismétlések ütemét, és építi be.
"""
import os
import sys

import figura_kepek as fk
import video_kuldetes as vk

GYOKER = os.path.dirname(os.path.abspath(__file__))
MAPPA = os.path.join(GYOKER, "kinézet képek", "mozgas")

STILUS = ("Frame from a premium animated feature film (high-end stylized 3D animation look, NOT photorealistic, "
          "no realistic human faces), soft cinematic light, gentle rim light, rich warm colors, ultra detailed. "
          "Keep EXACTLY this child character from the reference: same face, hair, eyes, clothes and colors, "
          "now rendered in that premium 3D animated style. Setting: a bright, friendly modern school gym with "
          "wooden floor and soft sunlight from big windows, slightly blurred background. FULL BODY, head to "
          "shoes fully visible, character centered, front view, camera at chest height, static camera, lots "
          "of empty space above the head and on both sides (arms will move). Exactly one child. "
          "No text, no letters, no numbers, no logos, no watermark. Vertical 2:3. ")

VIDEO_KOZOS = (" Static camera, no camera movement, no zoom, no cuts. Same character, same style, same gym. "
               "Smooth, clear, steady rhythm that a child can copy. The child ends in the same pose as at the "
               "start. Cheerful and energetic. No text. 8 seconds.")

# név: (figura, kezdő póz a képhez, mozgás a videóhoz)
GYAKORLATOK = {
    "terpesz": ("fiu", "standing straight, feet together, arms down at the sides, big happy smile, ready to jump",
                "The boy does jumping jacks at a steady rhythm, about one per second: jumps feet apart while "
                "swinging both arms up above the head, then jumps back to feet together and arms down. Repeat."),
    "guggolas": ("lany", "standing straight, feet shoulder-width apart, arms down, smiling, ready to squat",
                 "The girl does slow squats at a steady rhythm, about one every two seconds: bends the knees and "
                 "sits back with arms stretched forward at shoulder height, then stands up straight with arms "
                 "down. Repeat."),
    "karkorzes": ("fiu", "standing straight, feet apart, both arms stretched out to the sides at shoulder height",
                  "The boy keeps BOTH ARMS COMPLETELY STRAIGHT, stretched out to the sides at shoulder height, and "
                  "makes clear, medium-sized forward arm circles with the whole straight arm, both arms together, "
                  "about one circle per second. The elbows never bend, the hands never come to the body. Body, "
                  "legs and head stay still, friendly smile. Repeat."),
    "futas": ("lany", "standing, one knee lifted high, arms bent like a runner, joyful",
              "The girl runs in place at a lively steady rhythm, lifting the knees high one after the other and "
              "swinging the bent arms like a runner. She stays on the same spot. Repeat."),
    "egylab": ("fiu", "standing on the left leg, right knee lifted, both arms stretched out to the sides for balance, "
               "concentrating with a small smile",
               "The boy balances on one leg with arms out to the sides, wobbling very slightly and keeping his "
               "balance, then smiles proudly. He does not put the foot down."),
    "nyujtas": ("lany", "standing, feet apart, both arms raised straight above the head",
                "The girl does side stretches at a slow steady rhythm, about one every three seconds: with both "
                "arms up she bends her upper body to the left, back to the middle, to the right, back to the "
                "middle. Repeat."),
}


def kepek() -> int:
    k = os.environ.get("OPENAI_API_KEY")
    if not k:
        print('Nincs OPENAI_API_KEY. PowerShellben: $env:OPENAI_API_KEY = "ide-a-sajat-kulcsod"')
        return 1
    from openai import OpenAI
    kliens = OpenAI(api_key=k)
    os.makedirs(MAPPA, exist_ok=True)
    hiba = 0
    for nev, (fig, poz, _) in GYAKORLATOK.items():
        ki = os.path.join(MAPPA, nev + ".png")
        if os.path.exists(ki):
            print("megvan:", ki)
            continue
        ref = os.path.join(MAPPA, f"ref_{fig}.png")
        if not os.path.exists(ref):
            print("Hiányzik a referenciakép:", ref)
            hiba += 1
            continue
        print(f"Kép: {nev} ({fig})… (kb. 1 perc)", flush=True)
        try:
            with open(ref, "rb") as kep:
                v = fk._hivas(kliens.images.edit, model=fk.MODELL, image=kep, size="1024x1536",
                              prompt=STILUS + "Pose: " + poz + ".", input_fidelity="high", quality="high")
            with open(ki, "wb") as f:
                f.write(fk._kep_bajt(v))
            print("   OK →", ki)
        except Exception as e:
            hiba += 1
            print(f"   ! nem sikerült: {type(e).__name__}: {str(e)[:300]}")
    return 1 if hiba else 0


def videok() -> int:
    vk.MAPPA = MAPPA
    vk.JELENETEK = {n: {"kep": os.path.join(MAPPA, n + ".png"), "video": g[2] + VIDEO_KOZOS}
                    for n, g in GYAKORLATOK.items() if os.path.exists(os.path.join(MAPPA, n + ".png"))}
    return vk.videok()


def ujra(nev: str) -> int:
    """Egy gyakorlat videóját újragyártja (a képet megtartja): <nev>_uj.mp4 lesz belőle."""
    if nev not in GYAKORLATOK:
        print("Ismeretlen gyakorlat. Lehet:", ", ".join(GYAKORLATOK))
        return 1
    kep = os.path.join(MAPPA, nev + ".png")
    if not os.path.exists(kep):
        print("Hiányzik a kép:", kep)
        return 1
    vk.MAPPA = MAPPA
    vk.JELENETEK = {nev + "_uj": {"kep": kep, "video": GYAKORLATOK[nev][2] + VIDEO_KOZOS}}
    r = vk.videok()
    print("\nKész" + (" (volt hiba)" if r else "") + ". Szólj Claude-nak: kiméri és lecseréli.")
    return r


# ── SZÉLES (fekvő, 16:9) változat – 2026-12-07, Sándor: „egy egész tornatermet”, a tábla teljes
#    szélességében, homályos sávok nélkül. A meglévő álló képekből indul (ugyanaz a figura). ──
MAPPA_SZ = os.path.join(GYOKER, "kinézet képek", "mozgas_szeles")
SZELES = ("WIDE LANDSCAPE 16:9 shot of the WHOLE bright modern school gym: wooden floor, big sunny windows, wall "
          "bars, a few balls. The SAME child character as in the reference image (same face, hair, clothes, colors, "
          "same premium 3D animated style), FULL BODY, head to shoes visible, standing in the CENTER, the child is "
          "about 65% of the frame height, lots of free space on both sides and above the head. Static camera, front "
          "view, camera at chest height. Exactly one child. No text, no letters, no logos, no watermark. ")


def szeles() -> int:
    k = os.environ.get("OPENAI_API_KEY")
    if not k:
        print('Nincs OPENAI_API_KEY. PowerShellben: $env:OPENAI_API_KEY = "ide-a-sajat-kulcsod"')
        return 1
    from openai import OpenAI
    kliens = OpenAI(api_key=k)
    os.makedirs(MAPPA_SZ, exist_ok=True)
    hiba = 0
    for nev, (fig, poz, _) in GYAKORLATOK.items():
        ki = os.path.join(MAPPA_SZ, nev + ".png")
        if os.path.exists(ki):
            print("megvan:", ki)
            continue
        ref = os.path.join(MAPPA, nev + ".png")      # a már kész, álló kép – ugyanaz a figura
        if not os.path.exists(ref):
            ref = os.path.join(MAPPA, f"ref_{fig}.png")
        print(f"Széles kép: {nev}… (kb. 1 perc)", flush=True)
        try:
            with open(ref, "rb") as kep:
                v = fk._hivas(kliens.images.edit, model=fk.MODELL, image=kep, size="1536x1024",
                              prompt=SZELES + "Pose: " + poz + ".", input_fidelity="high", quality="high")
            with open(ki, "wb") as f:
                f.write(fk._kep_bajt(v))
            print("   OK →", ki)
        except Exception as e:
            hiba += 1
            print(f"   ! nem sikerült: {type(e).__name__}: {str(e)[:300]}")
    vk.MAPPA = MAPPA_SZ
    vk.ARANYOK = ("16:9",)
    vk.JELENETEK = {n: {"kep": os.path.join(MAPPA_SZ, n + ".png"), "video": g[2] + VIDEO_KOZOS.replace("8 seconds.", "Wide 16:9 framing, the child stays in the center of the gym. 8 seconds.")}
                    for n, g in GYAKORLATOK.items() if os.path.exists(os.path.join(MAPPA_SZ, n + ".png"))}
    hiba += vk.videok()
    print("\nKész" + (" (volt hiba – a fenti ! sorokat küldd el Claude-nak)" if hiba else "") +
          ". Szólj Claude-nak: átnézi mind a 6 videót, kiméri és beépíti.")
    return 1 if hiba else 0


def main() -> int:
    if len(sys.argv) >= 2 and sys.argv[1] == "szeles":
        return szeles()
    if len(sys.argv) >= 3 and sys.argv[1] == "ujra":
        return ujra(sys.argv[2].strip().lower())
    r = kepek()
    r |= videok()
    print("\nKész" + (" (volt hiba – a fenti ! sorokat küldd el Claude-nak)" if r else "") +
          ". Szólj Claude-nak: kiméri az ütemet és beépíti a videókat.")
    return r


if __name__ == "__main__":
    sys.exit(main())
