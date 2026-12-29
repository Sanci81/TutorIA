# ÁTADÓ – új beszélgetéshez (2026-12-29)

Új beszélgetésben Claude ezt olvassa el ELŐSZÖR, aztán a TEENDOK.md elejét (határidők, sorrend) és a végét (amit Sándor még nem nézett meg).

## Kivel és hogyan
- Sándor, magyarul; rövid, lépésenkénti válaszok, egyszerre egy feladat. Képeket küld. Chrome-ot használ, a billentyűket mindig körül kell írni.
- Módszer: „Gábor RGX / fordított világklasszis”: előbb megnézni, hogyan csinálják a legjobbak, aztán úgy csinálni.
- Előbb a kódot megnézni, aztán javítani. „Ami működik, ahhoz ne nyúljunk.” Minden HU és ES egyszerre (ha a téma benne van a spanyol tantervben).
- Fizetős futás (API, videó, hang, 3D-előfizetés) előtt: ár megmondása, és várni az OK-ra.
- Minden új funkciónál adatvédelem (gyerekadat az EU-ban marad); ha valami ütközik, azonnal szólni.
- Kulcs, jelszó, kód, bankkártyaszám SOHA nem kerül a chatbe vagy fájlba. Ha képen látszik, szólni.

## Hol van mi
- Mappa: C:\Users\User\Desktop\TutorIA (Claude közvetlenül szerkeszti; a git parancsokat Sándor futtatja).
- Próba: web-production-fb5a05.up.railway.app, `proba` ág. CSAK ezen dolgozunk. Főoldal: tutoriacademia.com, `main` ág: csak külön OK-val.
- Feltöltés a próbára:
```
cd C:\Users\User\Desktop\TutorIA
git add app.py database.py level.py translations.py szuloi_lap.py tanitas_uj.py tanar_teszt.py TEENDOK.md ATADAS.md templates static/varos static/feladat static/terkep static/css static/fonts eszkozok oratervek
git commit -m "leírás"
git push origin HEAD:proba
```
- Nem megy gitbe: `jogi`, `reklamfilm`, `varos_vazlat`, `mentes`. A static/kartyak mappába soha nem írni.

## Város (TutorIA Island), változat: 1232m
- Kód: static/varos/uj/*.js + templates/varos_uj.html; `csomag.bin` = a modulok egyben (csomagol.py készíti). Régi város tartaléknak marad (static/varos/varos.js).
- Claude munkaasztala (tesztek, képkészítők, kiadó szkript): mentes/munkaasztal_varos_2026-12-29.zip és munkaasztal_ember_2026-12-29.zip. Kibontás a felhőben /tmp alá; kiadás: `cd /tmp/sz; bash kitesz.sh` (a csomag.bin-t újra elkészíti); tesztek: /tmp/w/tesztek.sh; termek képe: `python3 termek.py var,var_konyha`; napló: /tmp/w/NAPLO.md.
- A FIX tesztmód elrejt hibákat: a valódi lejátszást valodi.py nézi.
- Ötlet a munkamódra: egyszerre egy hely, addig, amíg Sándor azt nem mondja: „JÓ”.

## Hol tartunk
1. AWS/Bedrock: új fiók, a modellek nem futnak (Pixtral: 429 napi keret; Haiku 5.5: nincs hozzáférés). Bejelentés elküldve, Case ID 179853933800349; 12-29 11:18: „currently under review”. Ha megjön az engedély: Playground/Workbench próba, aztán kapcsoló mögötti átállás a próbán, tanárteszt (ár előre).
2. Második Azure Speech erőforrás, másik EU-régió, 2027-01-06 előtt: Railway (próba) → AZURE_SPEECH_KEY2, AZURE_SPEECH_REGION2 → /admin/hang-tartalek „Próba magyarul / spanyolul”. 12-29: a portálon „Nincs előfizetése?” jött, a complaint_handler_ai fiók üres; a Speech a gmailes vagy a hotmailes fiókban lehet. A KEY1 és KEY2 egy régió, tartaléknak új erőforrás kell másik régióban.
3. Főoldal modellcseréje 2027-01-14 előtt (gpt-4o és gpt-4o-mini leáll), csak Sándor OK-jával.
4. OpenAI ZDR-válasz (info@tutoriacademia.com, spam is). Addig új külső család nem jön, a tanítás kódja áll.
5. Adatbázis EU-ba (Railway EU West): előbb mentés, próba, aztán éles.
6. Emlékeztetni: amit Sándor még nem nézett meg (TEENDOK.md vége, 121–132.).
7. Következő ötlet: a vár KÍVÜLRŐL is részletesen (Sándor még nem döntött).
