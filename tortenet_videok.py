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


def main() -> int:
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
