## 🔴 FONTOS HATÁRIDŐK (Sándor kérte, 2026-12-28) – minden kör elején ezt nézni
1. [x] **2. Azure-hang a tartaléknak – KÉSZ a PRÓBÁN 2026-12-29** (erőforrás: tutoria-speech-tartalek, francecentral, S0; Railway próba: AZURE_SPEECH_KEY2, AZURE_SPEECH_REGION2). Próba magyarul és spanyolul: mind az 5 sor zöld.
1b. [ ] **2027-01-06 előtt: ugyanez a FŐOLDALON (main):** fix333 programrész + a két változó a főoldal Railway-részében – csak Sándor OK-jával.
1c. [ ] **2027-01-06 után: a megszűnt OpenAI-hang kivétele** a programból (_openai_tts_speak, MODELL_TTS, MODELL_TTS_TARTALEK), és ha a Railway Variables között van MODELL_TTS / MODELL_TTS_TARTALEK sor, azt törölni. Az OPENAI_API_KEY MARAD (azzal megy a tanár és a beszédfelismerés). Csak Sándor OK-jával (hangkód).
2. [x] **A főoldal (main) modellcseréje – KÉSZ, már 12-16-án felkerült** (ellenőrizve 12-30: a git-napló szerint a main a fix367-nél tart, ebben benne van a fix328 és a fix334; Sándor képe a főoldal /admin oldaláról: tanár, segéd, ábra = gpt-5.4-mini). A gpt-4o és gpt-4o-mini január 14-i leállása a főoldalt nem érinti.
3. [ ] OpenAI ZDR-válasz; addig új külső család nem jöhet.
3b. [ ] HIRDETÉS A ZDR ELŐTT (Claude javaslata 2026-12-29, Sándor dönt): szülőknek lehet hirdetni, ha új gyerek nem kezd órát. Kell hozzá nyilvános „Szólj, ha indul” rész (csak a szülő e-mailje, megerősítő levéllel, leiratkozással, HU + ES), és kapcsoló, hogy a regisztráció helyett ez jelenjen meg. A mintalecke mehet: előre megírt, nem hív MI-t. (Most a „Szólj, ha indul” csak belépett szülőnek működik.)
3c. [x] (12-29: Sándor képe szerint a „Data retention” fülön nincs nulla-tárolási kapcsoló → a ZDR még NINCS jóváhagyva; API call logging = Disabled, ez jó) ZDR ellenőrzése (Sándor): platform.openai.com → Settings → Organization → Data controls → van-e „Data Retention” fül.
3d. [ ] A kb. 11 régi regisztrált család: szüneteljenek-e az óráik a ZDR-ig – Sándor dönt.
   Emlékeztető beállítva 2027-01-07 10:00-ra az 1c ponthoz (OpenAI-hang kivétele).
4. [ ] Adatbázis átköltöztetése az EU-ba (Railway EU West, Amszterdam): előbb mentés letöltve, aztán próba, aztán éles; az app és az adatbázis együtt. Néhány perc leállás.

**SORREND (Sándor, 2026-12-29):** 1. AWS-bejelentés lezárása (Case ID 179853933800349, válasz érkezett 11:18) → 2. második Azure-kulcs → 3. a város megnézése (lista a fájl végén, emlékeztetni!) → 4. ha lesz kedve: az AWS-jelszó cseréje, és a többször használt jelszavak megkeresése a Chrome jelszókezelőjével.

## 📅 BEOSZTÁS A MARADÉK KERETRE (Sándor kérte 12-30: a 15% csütörtökre és péntekre)
- [x] KÉSZ (12-31, 1232u) **Olcsóbb anyagok** (372 matt anyag; előtte-utána kép szinte azonos; Sándor gépén a sebességet még meg kell mérni). Sándor gépén mérve (12-30): a mostani anyagokkal 40 ms egy kép, egyszerű (Lambert) anyagokkal 22–29 ms. Csak a matt, sima felületekre (falak, járda, bútor), a fényesség kiegyenlítésével, hogy a város ne sötétedjen be. Előtte-utána kép. Egyszerűbb árnyék és fény külön csak 2–3 ms-ot hoz.
- [ ] **Csütörtök, Sándor 12-30 esti hibái (képekkel), sorrendben:**
  1. KÉSZ (12-31, 1232u; Sándor még nézze meg) Homályos kép: a program túl mélyre vette a felbontást (szint 6, 805×397, közben 30 kép/mp). Legyen alsó határ, és az olcsóbb anyagokból nyert időt az élességre fordítani.
  2. JAVÍTVA (12-31, 1232u): a lépcsőbe süllyedés valószínű oka a lejáró idő volt. A FAGYÁS okát nem sikerült itt előidézni → Sándor gépén ellenőrizni. Múzeumból kilépve megfagyott, utána a gyerek félig a lépcsőbe süllyedt (10 kép/mp).
  3. KÉSZ (12-31, 1232u) Taxi/autó: két külön fényszóró legyen, ne egy fénycsík középen.
  4. KÉSZ (12-31, 1232u) Kikötő bent: a nyitott kapu mellett két oldalon nagy fekete felület látszik az ég előtt.
  5. Kikötő kint: a kék csíkok alja cikcakkos, a kerek ablakokra kék vonalak lógnak, az ajtó nincs középen, a bal szélén be lehet látni.
  6. Fasétány: lyukak a deszkák között, a kanyar nincs rendesen megoldva; a felső vége a homokba visz, nem a sétányhoz.
  7. Sétány meghosszabbítása a pálmáktól a mólóig, hogy a „Vissza a sétányra” valódi sétányra vigyen.
  8. Bódék (üzletek) följebb, a fűre: túl közel vannak a vízhez.
- [ ] **Péntek (01-01): a múzeumban eltűnő ember oka**, és egy kis javítás a mozgáson, ha marad keret.
- [x] (12-30) /admin modell-tábla ellenőrizve a kódban: ugyanazokat a változókat írja ki, amelyekkel a hívások mennek. A KVÍZ modellje nincs a táblában → [ ] kiírni oda is.
- [ ] KÖLTSÉG, kimaradt tétel: az ingyenes próba (120 perc, ebből 30 hangos) kb. 1.13 € regisztrálónként, ha végig kihasználja. Ezen felül jön még: jövedelemadó, hirdetés, vitatott fizetés (20 €/eset).
- [x] KÉSZ (12-31, Sándor feltöltötte) Új YouTube-indexkép a mohácsi videóhoz: hirdetes/mohacs_uj_indexkep.jpg (Sándor tölti fel). Google 3 hónap (12-30): 5 kattintás. Hirdetés csak az OpenAI (ZDR) válasza után.
- [x] KÉSZ (12-31): az OpenAI-levelet Sándor elküldte, válaszra várunk.
- [ ] TERHELÉS (12-31): Procfile 4×12 = 48 egyidejű kérés; OpenAI gpt-5.4-mini percenkénti keret szintenként kb. 20 / 80 / 165 / 410 egyszerre tanuló gyerek (Tier 1–4). Sándor nézze meg a szintjét: OpenAI → Settings → Organization → Limits. Hirdetés előtt terhelési próba.
- **1232v (12-31 délután, Sándor mobilos képei alapján):**
  - [x] KÉSZ: Múzeum lépcső: a VALÓDI ok nem az idő volt (ezt reggel rosszul írtam), hanem a rossz helyen mért talajmagasság (19 cm).
  - [x] KÉSZ: hajók: a fedélzet és a bordák kilógtak a hajótestből. Biciklitámasz a zebránál megszűnt. Állatkerti táblán „👆 Koppints ide!” felirat (HU+ES).
  - [x] KÉSZ: a tanár nem adhat nevetséges rossz lehetőségeket (HU+ES, app.py). Sándor próbálja ki új leckével.
  - [x] Fekete járda és hiányzó pálmalevél mobilon: VALÓSZÍNŰ ok (a telefon eldobja a rajzlapokat) javítva; itt nem lehetett előidézni → Sándor nézze meg Chrome-újraindítás után.
  - [x] Mobil (Adreno 610, 4–12 kép/mp): a kis felbontás nem gyorsított; harmadával kevesebb háromszög, könnyebb anyagok, élesebb kép, kisebb köd. A sebességet a telefonon meg kell mérni.
  - [ ] DÖNTÉS KELL (Sándor): gyenge telefonon/tableten a Tantárgyak oldal nyíljon meg először, a 3D város csak külön gombbal.
  - [ ] Szürke kép a Múzeumból kijövet: a kamera az oszlopok közé került; javítva, Sándor nézze meg. Állatkert belépés mobilon: még megállhat.
- **1232w (12-31 este):**
  - [x] KÉSZ: csónakokban nem áll a víz, a hajó csíkjai élesek; a térkép jele busznál busz, taxinál taxi, gyalog gyalogos.
  - [x] Állatkert megállásai (Sándor gépén mérve: 2,8 mp kamera-számítás, 2,3 mp képfeltöltés, 1,6 mp fordítás, 1,2 mp első kép): az első három darabokra bontva. Sándor gépén újra kell mérni. Az első kép kb. 1 mp-e még megmaradt.
  - [ ] DÖNTÉS KELL (Sándor): KÉPES VÁROS telefonra, tabletre, gyenge laptopra: a helyszínek előre elkészített, éles képei + koppintható pontok + lecke. Mintakép elküldve. Első lépés 3 helyszín (térkép, Múzeum, Állatkert).
  - [ ] OpenAI szint (12-31): „Launch”, gpt-5.4-mini 10 000 kérés/perc, 10 millió token/perc → kb. 400 egyszerre tanuló gyerek. Decemberi költés 26,11 USD; a 100 USD-s korlát NEM állít le; automatikus feltöltés 5-nél 20 USD-ra.
  - [ ] Az állatkerti táblák adatait forrásból ellenőrizni.
- **1232x (12-31 este):**
  - [x] KÉSZ: Térkép gomb a buszon ülve is működik; a kikötő bejárata egyforma macskakő; az állatkert kapuján túl járda és úttest van a fűsáv helyett, élesebb háttér.
  - [x] Állatkert: az 1232w-ben Sándor gépén a leghosszabb megállás 4,7 → 2,0 mp lett (mérve), Sándor belépéskor 4–5 mp-et érzékelt. 1232x: az alakzatok is a töltés alatt töltődnek fel → újramérni.
  - [x] Telefon-adatok: kiírja a rajzolás idejét, a hívások és háromszögek számát.
  - [x] ELVETVE (Sándor): kattintós képes város. A SÉTA MARAD MOBILON IS, mert ez a program lényege.
  - [ ] KÖNNYŰ, BEJÁRHATÓ VÁROS gyenge telefonra, tabletre, laptopra (péntek/szombat után): a gép saját magát méri (nem típus szerint, semmi nem megy el a készülékről); közel valódi 3D, távol előre elkészített kép; beégetett fény és árnyék; kevesebb, összevont alakzat. Cél: 20–25 kép/mp az Adreno 610-es telefonon. Előbb egyetlen utca próbája.
  - [ ] Halászat: csónakkal vagy hajóval kimenni a tengerre (később, Sándor kérése 12-31).
  - [ ] SÁNDOR NÉZZE MEG: új tanári kérdések → Múzeum → Hon- és népismeret → „Család, rokonság, közösség” (ott volt a busz/játszótér kérdés).
- **1233a (2027-01-01):**
  - [x] KÉSZ: kikötő: bentről ugyanolyan mély a rakpart, mint kívülről; pálmák a bejáratnál. Állatkerti tábla: 30 → 34 állatfaj.
  - [x] Állatkert: Sándor gépén a töltés 24 mp-nél is tovább tartott (az 1232x rontotta el); az előmelegítés legfeljebb 2,5 mp, hosszabb várakozásnál „Nyílik a kapu…” kártya érdekességgel (HU+ES). ÚJRAMÉRNI.
  - [x] Telefon: a várost átfogó rétegek darabokban; a Múzeumnál 419 → 332 ezer háromszög (21%-kal kevesebb). Sándor képei: 185–332 hívás, 489–684 ezer háromszög, 4–12 kép/mp, a videokártya a szűk hely. Cél kb. 150 ezer.
  - [x] Tanár (HU+ES): váltogatott kérdésfajták; NEM kérdezhet a gyerek saját családjáról (személyes adat, fájhat). Sándor próbálja ki.
  - [ ] PIAC: Olhão piaca mintájára (két vöröstégla csarnok, sarkokon kerek, kupolás tornyok, a vízparton). Sándor képeket küld. Szombat után.
  - [ ] Telefon 2. lépés: könnyű emberek és fák, árnyék beégetve, távoli házak képként.
- **1233b (2027-01-01 délután):**
  - [x] Sándor szerint jó: buszon a Térkép gomb, állatkert belépés.
  - [x] KÉSZ: Múzeum lépcső: a gyerek a járda szintjén áll (a lépcső és járda közti 19 cm-es mélyedésben állt). Buszos nézetváltó az alsó sorban. Kikötő: a rakpart széle és a tenger rendben.
  - [x] KÉSZ (HU+ES): csoportosító kártyákon térhatású figurák (Fluent Emoji, MIT licenc, static/emoji3d). „X vagy Y?” kérdéshez válaszgombok (app.py). Sándor próbálja ki.
  - [x] ELVETVE (Sándor 01-01: a minőség nem romolhat, nincs egyszerűsítés) TELEFON, 2. lépés: Piacnál 514, Bódéknál 453 ezer háromszög maradt (fák kb. 100, épületek kb. 155, rétegek 110–120, emberek kb. 60 ezer). Automatikus egyszerűsítés kell.
  - [ ] SÉTÁNY: meghosszabbítani a pálmáktól a mólóig, a strandbódék közvetlenül mellé, egyenesen, homokcsík nélkül.
  - [ ] PIAC: olhãói mintára, kívül és BELÜL is (Sándor: belül ugyanolyan rossz).
- **1233c (2027-01-01):**
  - [x] Sándor szerint jó (1233b): buszos gomb alul, kikötő rakpart, válaszgombok, térhatású figurák, Múzeum cipő.
  - [x] KÉSZ: a telefonos egyszerűsítés (dobozok, hengerek, virágágyások) visszavonva. A Múzeumból kilépve nem csúszik oldalra.
  - [ ] TELEFON, ÚJ IRÁNY, MINŐSÉGROMLÁS NÉLKÜL: a takart dolgok ne rajzolódjanak ki. Mérés: a kirajzoltból látszik a Múzeumnál 14%, Piacnál 36%, Bódéknál 56%. DeepSeek-kérdés: DEEPSEEK_KERDES.txt.
  - [ ] Sorrend szombattól: 1. piac (olhãói, kívül-belül), 2. sétány + strandbüfék, 3. takarás telefonra.
- [x] KÉSZ 2027-01-01 (1233d): gyerek a lépcsőben (Múzeum, Könyvtár, Bank) – a kijárati pont a lépcső előtt, a járdán van.
- [x] KÉSZ 2027-01-01 (1233d): Piac olhãói mintára kívül (vörös tégla, kupolás saroktornyok) és belül (zöld vasszerkezet, kék-fehér csempe, halpultok), HU + ES; a kapun át látszó kép is új.
- [x] KÉSZ 2027-01-01 (1233d): a sétány a pálmáktól széles fasétányként megy tovább a bódék előtt a mólóig; a bódék közvetlenül mellette állnak.
- [x] KÉSZ 2027-01-01 (1233e): a házak mögött teljesen takart dolgok kihagyása, telefonon ÉS PC-n. 20 helyen képpontonként ellenőrizve (telefon), 10 helyen (PC): a takarás miatt nem tűnt el semmi; 0–27%-kal kevesebb háromszög.
- [ ] Következő lépés a gyorsításhoz: a 25–75 méteren belül takart dolgok (ezek árnyékát külön kell megtartani) és a távoli dombok összevonása.
- [x] KÉSZ 2027-01-01 (1233f): irányjelző kanyarban és körforgalomból kihajtáskor; 7 megállóvonal a kereszteződés közepéről a zebra elé; kerek piac belül; kiülők és homoki kötélkorlát le a mólókról; pálma a fasétányról; fenyők teteje; távoli névtáblák csíkja; járókelők kikerülik a gyereket (utca, termek).
- [ ] Narancssárga egyszínű kép (lapváltás után): védelem beépítve (1233f), a kiváltó ok még nincs meg. Ha újra előjön, képernyőkép a Telefon-adatokkal.
- [ ] Naplementekor a távoli, ködös házak túl világosak a narancs éghez képest (a köd színe).
- [ ] Telefon: 3–10 kép/mp (Adreno 610), a takarás kihagyása nem hozott érezhető javulást. A telefon próbaértéke 82 ms.
- [x] KÉSZ 2027-01-01 (1234a): szatyor a kitérő nénivel együtt mozog; nagyi a gyerek mellett megy, oldalváltáskor nem megy át rajta; taxi karosszériája előre betölt; piac belül is téglalap; kő sétány a mólóig; kéz nem lóg a nadrágba; puffon jól ül; 5 műsor a tévében; ár kötőjel nélkül (HU+ES); növény ki a megálló tetejéből; nincs felezővonal a kereszteződés közepén; biciklis nem megy a körforgalomba; városházi emberek mozognak; andalúz buszpályaudvar kívül.
- [ ] Repülős bevezető felolvasása (HU+ES): Sándor OK-jára vár (előre felvett hang, egyszeri költség).
- [ ] Gyerekarcok és a választó képernyő ruházata (pulóver a póló alatt) szebbre.
- [ ] Kutya nyelve csak egy pötty: Sándor még küld képet.
- [ ] Buszpályaudvar belseje andalúz stílusban.
- [ ] AMIT SÁNDOR MÉG NEM NÉZETT MEG (1234a): a fenti 1234a lista HU és ES oldalon; járókelők kikerülése; állatkert mobilon; egyszerű tanulós oldal tableten és mobilon.
- [ ] AMIT SÁNDOR MÉG NEM NÉZETT MEG (1233c): élesség és kép/mp az utcán, Múzeumból kilépés, két fényszóró este, kikötő kapuja; egyszerű tanulós oldal TABLETEN és MOBILON; állatkert.
- [ ] Szombat után: emberek mozgása, Óváros Olhão mintájára, Múzeum több teremmel.
- DeepSeek tanácsai átnézve: árnyék csak a Naptól, csoportos kirajzolás, változó felbontás, kivágás és távoli egyszerűsítés, esti lámpáknál fényfolt + 4 árnyék nélküli lámpa → MÁR MEGVAN. Árnyék „lefagyasztása”: 3 ms-ot érne, de az autók és emberek árnyéka megállna → NEM. Mipmap kikapcsolása → NEM (villogna a távoli kép).

## 🌊 1232t – MÓLÓ, KIKÖTŐ, GYENGE GÉPEK (2026-12-30 este) – a próbára
**KÉSZ (2026-12-30):**
- **Móló:** a kattintást a móló alatti homoknak vette, ezért süllyedt le a gyerek; most a deszkán marad. A „Vissza a sétányra” gomb a víz szélén elakadt; most 6 mp után mindenképp visszavisz, és eltűnik, ha közben belép valahová. A móló végéről a kilógó lépcsőfokok kikerültek.
- **Mólóétterem** részletesen: bárpult polcokkal, üvegajtó, ponyva, zsúptető, étlaptábla, virágládák, lámpások, mentőöv (HU + ES).
- A homokról kikerültek a lombos fák, csak pálma maradt. Az evezős csónakok fehérek, egyszerű formájúak.
- **Kikötő:** bentről ugyanaz látszik, mint kívülről (móló, zöld halászhajó, vitorlások, evezősök).
- **Képminőség:** a program lassúnál tényleg lejjebb veszi a felbontást (eddig visszaállt az élesre: ez adta a 10–12 kép/mp-et a Múzeumnál). Két új könnyű fokozat gyenge gépre, tabletre.
- Múzeum: senki nem tartja üresen maga elé a kezét.

**AMIT SÁNDOR MÉG NEM NÉZETT MEG:** 12-31-én SZÓLNI NEKI: állatkert (megáll-e belépéskor, zebra- és strucckifutó, táblára kattintás) + mobil. Emellett: taxi a Múzeumhoz (kép/mp), móló, kikötő.

**NYITVA:** a Múzeumban egy nő eltűnt, majd újra elősétált (az ok még nincs meg); emberek természetesebb mozgása; Óváros Olhão mintájára; Múzeum több teremmel; hajós halászat (ötlet). Main oldalra a város még NEM megy; a modellcsere a főoldalon már KÉSZ (12-16).

## ⚡ 1232s – AKADOZÁS, ÚTHIBÁK, KÜLÖN KIFUTÓK (2026-12-30 délután) – a próbára
**KÉSZ (2026-12-30):**
- **Akadozás oka megmérve Sándor gépén:** egy utcakép 79 ezredmásodperc volt, ebből 57 az emberekre ment el. A messze vagy a képen kívül álló emberek is teljes részletességgel rajzolódtak, mind a 4 hajformával. Most csak az rajzolódik, aki látszik, és csak a saját hajával (ember.js, three patch: `latF`). Emberek nélkül ugyanaz a kép 22 ms.
- A lassú kép utáni pihenő csak 220 ms fölött jár (eddig 80-tól, ettől lett 10 helyett 4–6 kép/mp).
- **Állatkerti belépés:** a kert szeletekben épül föl (belso.js `futA`, `epitG`), a mért 3,6–4,8 mp-es megállás helyett. Gépen újra kell mérni.
- **Úthibák oka:** az aszfalt festése 23 méterenként sötét foltot és repedésvonalat rajzolt (latvany.js). Kivéve, a rátett repedés, olajfolt, fékcsík is (utcakep.js). Az autó árnyéka már nem marad le.
- **Állatkert, minden állat külön:** zsiráf, zebra, strucc saját kifutóban (a bal sétány meghosszabbítva), fekete párduc és leopárd üvegfallal elválasztva, láma és kapibara, ara és tukán külön, a sasok fölött háló. 34 tábla nagyobb betűvel, „Hol él?” országokkal; koppintásra nagyban is megnyílik (HU + ES).
- Kikötő: a mérlegelő nő a mérlegnél áll; „KIKÖTŐMESTER / CAPITÁN DE PUERTO” felirat az asztalon.

**AMIT SÁNDOR MÉG NEM NÉZETT MEG (1232s):** taxi a Múzeumhoz (kép/mp a 📱 Telefon-adatokban), belépés az állatkertbe, utak, zebra- és strucckifutó, a táblák koppintással, ugyanez mobilon.

**KÖVETKEZŐ (Sándor kérte, még NINCS kész):**
1. **Óváros újra, Olhão (Portugália) mintájára:** szűk, rendezett sétálóutcák, összeérő fehér házak; most összevissza állnak a házak.
2. **Múzeum több teremmel, korszakonként:** őskor, Egyiptom, görög–római, középkor, felfedezések; HU + ES.
3. **Halászat a hajóval (ötlet, jóváhagyásra vár):** mentőmellény, háló, delfin és bálna, rövid tananyag; személyes adat nem kell hozzá.
4. Élethűbb emberek és állatok (elefánt), nagyobb kifutók, homokozó, tengerparti házak, falak.

## 🚀 1232r (2026-12-30 délután) – A FAGYÁS OKA MEGVAN, ÚJ KIKÖTŐ, ÁLLATKERTI TÁBLÁK
MÉRVE Sándor gépén (AMD Radeon, beépített böngésző): a betöltés után egyben 22 mp állás, a Múzeumhoz ugorva 24 mp. Ok: a videokártya rajzprogramjait egyesével, a játékot megállítva fordította, és az ég tükröződése miatt majdnem mindet kétszer. A javítással ugyanott: a 22 mp eltűnt, a Múzeum 0,3 mp.
KÉSZ (Sándornak meg kell néznie):
- [ ] Város indulása, ugrás a Múzeumhoz, állatkertbe belépés: nincs hosszú megállás. (Az első indulás egy új változatnál lassabb, a második gyorsabb.)
- [ ] Taxi: nem áll meg percekre a zebránál. Buszon az emberre kattintva: „utazik a buszon”.
- [ ] Kikötő: kikerült a partra (rakpart, fa móló, 2 halászhajó, vitorlások, csónakok); belül új hajók, kantáros halásznadrág, láthatósági mellény.
- [ ] Állatkert: 29 új tábla térképpel, adatokkal, „Tudtad?”-dal (HU + ES); 4 méteres üvegfal a ragadozóknál és majmoknál, a leopárd fölött háló; a párduc beljebb; a strucc kikerült a kenguruk közül.
- [ ] Strand: a fasétány a járda szélénél kezdődik.
- [x] koltsegek_pontos.html: mért értékek (24 150 be / 300 ki token/perc); 100 család +296 €, 200 család +1095 €, nulla: 63 család (legrosszabb eset, hirdetés és jövedelemadó nélkül).
NYITVA:
- [ ] AWS: automata elutasítás a Claude-modellre („most nem tudjuk jóváhagyni, idővel magától változhat”). Újra kipróbálni 2027-01-07 körül; addig nem kell írni nekik.
- [ ] OpenAI-nak a 3. (rövidített) levelet elküldeni.
- [ ] Oroszlán, orrszarvú, víziló kifutója: üvegfal/magasság átnézése; nagyobb kifutók; állatok finomítása (elefánt).

## 🏝️ 1232q (2026-12-30) – AMI KÉSZ, ÉS AMI A KÖVETKEZŐ KÖRÖKRE MARADT
KÉSZ (Sándornak még meg kell néznie):
- [ ] Állatkert: gyors belépés, minden látszik. Ok: a táblák állat-árnyképeit háromszögenként rajzolta (a belépés idejének kb. háromnegyede), a kőfal 2,4 millió háromszög volt egyetlen darabban (102 MB), és minden belépés után bent maradt valami a videokártyán. Mérés (lassú tesztgépen): 60 mp → 14 mp; a jelenet adatai 221 → 113 MB; a memória többé nem nő.
- [ ] Nyitóoldal: a városvideó nagyításkor teljes egészében látszik (a felirat is), kicsiben nem takarja a felső sáv (HU + ES).
- [ ] Kikötő belül: valódi óceán a látóhatárig, móló, vitorlások; az ajtó mellől nem hiányzik kő.
- [ ] Minden épület fa-, kő-, csempe- és márványpadlója domborzatot kapott.
- [ ] Strand: nádernyők, fa napozóágyak. Utak: a szögletes sötét aszfaltfoltok kikerültek.
- [x] Bevétel újraszámolva 12-30 (koltsegek_pontos.html értékeivel, 60/30/10% csomagarány, végig hanggal, teljes keret): 100 család +42…+261 €/hó, 200 család +586…+1024 €/hó, nullszaldó 66–91 család; hirdetés és jövedelemadó nélkül. Railway decemberben 5,01 $.
KÖVETKEZŐ KÖRÖK (Sándor 12-30 képei és szövege), egyszerre egy:
- [ ] A. Emberek mozgása („zombik”): állatkert: kislány 5 percig integet, bácsi eltűnik és előjön; városban a járókelők.
- [ ] B. Állatok: az elefánt olyan, mint egy makett (alak, bőr, mozgás); a többi állat átnézése.
- [ ] C. Homokozó: a kisfiú átmegy a kötélen/kereten, körbe kellene mennie.
- [ ] D. Kikötő helye: most az óváros szélén áll, kb. 40 m-re a víztől. Döntés: kikerüljön a partra mólóval, hajókkal (Claude javaslata), vagy nevezzük át tengerészeti múzeumnak.
- [ ] E. Tengerparti házak: ne osztrák jellegűek legyenek, hanem andalúz (Sanlúcar, Rota, Costa Ballena); hátul is kerthelyiség, terasz az óceán felé.
- [ ] F. Város indulása: az első betöltés gyorsítása (6,5 MB csomag + a videokártya felkészítése). Kell hozzá Sándor „Telefon-adatok” képe a gépéről.
- [ ] G. Falak domborzata minden épületben (a padló kész).
- [ ] Nyitóoldal: a feliratok a videó mellett nem az igaziak, Sándor megnézi a feleségével.

## ✉️ OPENAI VÁLASZOLT (2026-12-30 8:10, Michael Scollan, sales): kérdez a felhasználásról; Claude megírta az angol választ, Sándor küldi el.
- [ ] Válasz elküldve az OpenAI-nak (ZDR kérése)
- [ ] AWS-belépés: Root user + info@tutoriacademia.com; a bejelentés (Case ID 179853933800349) válaszának megnézése
- [ ] Nyitóoldal: a városvideó borítója a naplementés tenger lett, felirat nélkül (HU + ES; a videó eddig is a reklam7 volt)
- [ ] Sándor telefonján a Chrome „Számítógépes webhely” beállítását kikapcsolni, utána újra megnézni a mobilos oldalt

## 👀 HOLNAP MEGNÉZNI (Sándor kérte 12-29 23 órakor; a kód már fent van a próbán, 1232p)
Részletek a fájl végén, a 148–152. pontnál. Emlékeztetni, amíg nincs kész:
- [ ] 1. Állatkert: állatok közelről, flamingó egy lábon, papagájok a rúdon
- [ ] 2. Emberi arcok közelről
- [ ] 3. Vár: konyha, lovagterem, toronyszoba érme nélkül nyílik
- [ ] 4. Bolt (Kinézet oldal): háttér felpróbálása, egy vásárlás (fogy-e az érme, megmarad-e a háttér)
- [ ] 5. Nyitóoldal a próbán: két videó egymás alatt (HU), egy videó (ES), gépen és telefonon
- [x] 6. Olcsóbb emlékezet: az első két tanár-teszt lefutott 12-30 (eredmény lent). Következik: 1-es mód mérése
- Utána: KÓRHÁZ, majd a regisztráció nélküli tanulós város (Sándor 12-29).

## ⭐ MOST AKTUÁLIS (frissítve: 12-01) – ezt nézzük először, a többi lent az előzmény
**Sándornak:**
1. ~12-08: töltsd le a látogatottsági JSON-t (1 hét hirdetés után, HU + ES 3 €/nap) → Claude elemzi: demó-kattintás, mintalecke vége, regisztráció.
2. GitHub-belépés (kétlépcsős kód) rendbetétele – nem sürgős, a feltöltés működik.
3. Döntés a mérés után: osztály-ajánló („aki behozza az osztálytársait, ingyen kapja”) és „fájdalmas” nyitómondat a főoldalra.
**Claude-nak (sorrendben):**
**12-06 – ÚJ (Sándor):**
**12-07 – ÚJ (Sándor):**
   U5. [ ] KÉSŐBB, HA LESZ RÁ PÉNZ (Sándor kérte feljegyezni): a mozgás-videók SZÉLES (16:9, egész tornaterem) változata, hogy kitöltse a táblát – kb. 6–7 € egyszer: `python mozgas_videok.py szeles` (a program kész). Ebben a karkörzés is újra készül (most behajlítja a könyökét). Addig a mostani álló videók maradnak, KÖZÉPEN, homályos sávok nélkül (fix352).
   U6. [ ] HIRDETÉS (MI-testület 12-07): a `utm_source=facebook_hirdetes` (régi link, „Új Forgalom” 3 €/nap) 1 mp-es látogatókat hoz → szüneteltetni; a spanyolt leállítani, amíg az oldal nem javul; a magyar hirdetés linkje a MINTALECKÉRE mutasson (https://tutoriacademia.com/minta?utm_source=fb_hirdetes_hu), 1 hétig mérni a mintaleckét kezdők számát. A Meta szerint az aktív hirdetéseknél NINCS Audience Network, és már Érkezési oldal megtekintésre optimalizál.
   U7. [ ] /nem-szamolj: Sándor böngészője naponta törli a sütit → fix352: a látogatottság-oldal megnyitásakor magától visszateszi (feltöltve 12-07?).

   U1. [~] TESTNEVELÉS: az első valódi regisztráló (erikaj…, Bence, 6. o. HU) 4 percig testnevelést nézett hangos módban, aztán abbahagyta. A testnevelésre eddig nem figyeltünk → mozgó videók/animációk gyerekeknek + interaktív feladatok (pl. mozdulatsor-sorrend, „mutasd meg”-időzítő, testrész-felismerés, bemelegítés lépései).
      ↳ 12-06 KÉSZ (fix345, csak a próbán kipróbálni, utána élesre): 4 új felület, HU + ES: mozdulat („Mozogj velem!” – animált figura, 6 gyakorlat, számol + sípol), testresz (koppints a dolgozó testrészre), pulzus (10 mp mérés nyugalomban + mozgás után, ×6), bemelegites (lépések sorrendbe). A kivolt és a helyzet felület is megjelenik testnevelésnél (sportolók, fair play). JAVÍTVA: az ES „Educación Física” eddig a „fisica” szó miatt természettudományos felületeket kapott (áramkör, atom…). VIDEÓK KÉSZ – 12-06 (fix347): Sándor szerint a kódból rajzolt pálcikaember „gagyi” → a 6 gyakorlatot a kabala fiú/lány mutatja Hollywood-minőségű videón (mozgas_videok.py: OpenAI kép a kabalából + Gemini 8 mp videó, kb. 1 $/gyakorlat EGYSZER). Claude kimérte az ismétlések időpontjait a videókból, a számláló a videó ütemére lép; ismétlődő szakaszok: static/video/mozgas/*.mp4 (+ .jpg poszter). Új gyakorlat: GYAKORLATOK szótár bővítése, futtatás, Claude kiméri. [ ] KÉSŐBB: labdás/ugrós gyakorlatok videói (labdavezetés, szökdelés), igény szerint.
   U2. [ ] FELADAT-CÉL: minden lecke/évfolyam/tárgy kapjon interaktív feladatot, cél 1000+ kész (előre megírt) feladat → olcsóbb is (kevesebb AI-generálás). Először felmérni: hol nincs még semmi.
      ↳ 12-06 FELMÉRÉS (felület/tárgy/évfolyam, a „mindenhol jó” felületek nélkül): sok: matek 1–6, környezet/term.tud. 2–7, angol 1–5, magyar 1–5; KEVÉS: történelem 0–2, etika/Valores 1, vizuális 1, digitális 1–2, ének 6–8: 1–3, magyar 6–8: 4–7, matek 8: 9; SEMMI: hon- és népismeret, dráma, állampolgári. Sorrend: történelem → etika+dráma → digitális → vizuális → felső magyar/matek/ének.
      ↳ 12-06 KÉSZ (fix346): történelem – idorend (időrendbe rakás évszám nélkül, a végén előbukkannak), szazad (évszámhoz évszázad, római számmal, „1000 → X. század” csapdával), okozat (ok ↔ következmény összekötése; etika és környezet is). Hon- és népismeret + állampolgári → történelem-címke; állampolgári + dráma → etika-címke. Most: történelem 3–5, hon- és népismeret 3–5, állampolgári 4–6, dráma/etika 2 felület/évfolyam. etika+dráma KÉSZ (fix348, 12-06): erzelem (érzelem-felismerés a kabala fiú/lány MEGLÉVŐ érzelem-képeivel), skala (vélemény-skála, nincs jó válasz, a tanár megbeszéli), jelenet (dráma: szereplő + helyszín + bonyodalom kártyák, utána közös történet). Etika/dráma/Valores most 3–5 felület/évfolyam. Mozgás-javítás: gyakorlatonként új videóelem (Sándor képén a 2. gyakorlatnál az 1. videó állóképe maradt), terpesz videó nyitott szemmel indul, a tanár a kért gyakorlatot adja. digitális KÉSZ (fix349, 12-06): jelszo (erős gyakorló jelszó darabokból, erősségmérő, valódi jelszót nem kér), gyanus (gyanús chat-üzenet csapdáinak megjelölése), tablazat (cella keresése, oszlopösszeg, SZUM/SUMA képlet). Digitális most 2–5 felület/évfolyam. Mozgás: Feladat-próbán paraméter nélkül a 6 gyakorlatból 3 véletlen jön. [ ] Sándor: 2×5 € Google Cloud levonás 12-06 21:54/21:57 (mozgás-videók, Gemini) – Billing → Reports-ban ellenőrizni, a becslés (kb. 6 $) alacsony volt-e. vizuális KÉSZ (fix353, 12-07): hidegmeleg (meleg/hideg színek kosárba), tonus (egy szín 5 tónusa világostól sötétig); a tukor, nezet, szin (színkeverés) is megjelenik vizuális kultúrán → vizuális most 3–5 felület/évfolyam. felső KÉSZ (fix354, 12-07): hangkoz (ének 3–8, hallás után: irány / hangköz neve), koltoikep (magyar 5–8: hasonlat, metafora, megszemélyesítés, jelző), fuggveny (matek 7–8: egyenes kiválasztása + behelyettesítés). Tónus-felirat: „legvilágosabb/legsötétebb” (Sándor: nem fehér/fekete). [ ] MÉG KEVÉS: ének 7–8 (3/2), vizuális 7–8 (3/1).
   U8. [ ] TÖRTÉNELMI TÉRKÉP-MESE VIDEÓK (Sándor ötlete 12-07, Csatatérkép-szerű, de SAJÁT stílus): 60–90 mp, 5–6 MI-kép + mozgatás + Noémi narráció + felirat + 2–3 kérdés a végén; kb. 1–1,5 €/videó. Első próba: Nándorfehérvár 1456 + a déli harangszó (III. Kallixtusz pápa rendelte el imára, a győzelem után emlékké vált). Sándor: „mindenhova, ahova lehet, videót – profi oldal”.
   U9. [ ] NÁNDORFEHÉRVÁR-VIDEÓ 2. VERZIÓ (Sándor 12-08): (1) MOZGÓ videó – a képek Gemini-animálása (zászló lobog, víz, füst), (2) HELYES ZÁSZLÓK: magyar = Árpád-sávos címer kettős kereszttel + Hunyadi holló, keresztesek = fehér alapon vörös kereszt; török = lófarkas zászló (tug), NEM mai félholdas zászló, (3) ÚJ JELENET: V. László (Habsburg) király Cilleivel Bécsbe távozik, a védelem Hunyadira és Szilágyira marad; novemberben tér vissza. Utána még több ilyen videó. A 4. jelenet vára 12-08-án már javítva (KÉSZ 12-08). → 2. VERZIÓ ELKÉSZÜLT (12-08, 113 mp, 7 jelenet, 5 mozgó klip; static/video/tortenet/nandorfehervar.mp4) – JÓVÁHAGYVA 12-09 (KÉSZ 12-09; Habszburg/Kallixtusz kiejtés, komoly harang-jelenet javítva, tények ellenőrizve). Kis képi apróság maradt: Hunyadi íves szablyát tart (egyenes kard lenne pontosabb) – Sándor szerint így jó. Az 1. (Konstantinápoly) és 3. (bulla) jelenet állókép maradt: a Gemini az 1. klipben félholdat rajzolt a zászlóra + minaretet, a 3.-ban látszott a Szent Péter-bazilika kupolája (1456-ban még nem állt). Ha kell mozgó: 1. jelenet újragenerálása kb. 1 €. BEÉPÍTVE (fix355, 12-09, csak próba, csak HU, Történelem 5–6 [4–7]): új „video” feladat – a tanár Hunyadinál / Nándorfehérvárnál / a déli harangszónál EGYSZER odaadja, a gyerek „Megnéztem ✔”-t nyom, utána a tanár 1 kérdést tesz fel és a film tartalma alapján magyaráz. Feladat-próba: „video”. [ ] Sándor próbája a próbán. [x] A képes + viselkedés-ellenőrző LEFUTOTT 12-09 este (main fix323 vs próba fix355): JS-hiba nincs; képeltérés csak szándékos (kabala az órán, regisztrációs pipák, „Induló ár” felirat); viselkedés: 3 feladat (igazhamis, hanghely, helyesiras) válasz után kiszélesedik – UGYANÍGY a mostani főoldalon is (régi, nem új hiba) → külön javítani. Modellek: a kódban sehol nincs már gpt-4o / gpt-4o-mini (csak openai_teszt.py). A főoldalra küldés: Sándor döntése (12-09: „igen, ha 100%-ban jó”). HÁTRA: TTS-tartalék gpt-4o-mini-tts 2027-01-06-án leáll (hang → csak Sándor OK-jával). KORÁBBI TERV: beépítés a leckébe – a tanár a török elleni harcoknál lejátssza, utána 2-3 egyszerű kérdéssel ellenőrzi, hogy a gyerek MEGÉRTETTE (Sándor: „a lényeg, hogy a gyerekek megértsék”); majd további videók.
   U10. [ ] MINTALECKE – MIÉRT NEM JUTNAK TOVÁBB (Claude 12-09, mérés 12-08/09: ~106 látogató a hirdetésről, fele 1 mp alatt elmegy, 5 kezdett leckét, 0 válaszolt az első kérdésre, 0 reg.). Amit a telefonos képen látni: (1) a /minta érkezési oldalon CSAK „Hányadik osztályos a gyereked?” + 8 gomb – a hirdetésről érkező szülő nem tudja meg, hol van, mi ez (nincs 1 mondat, kép, „ingyenes AI-tanár a magyar tanterv szerint”); (2) a lecke tetején NAGY sárga ⚠️ „Ez csak egy rövid bemutató, nem igazi óra” doboz – hibaüzenetnek látszik, elriaszt; (3) az első kérdésig kb. 10 mp üzenetek + „Értem, most én jövök!” gomb. JAVASLAT (Sándor OK-ja kell, előbb képen mutatni): /minta tetejére 1 mondat + Lili; a figyelmeztetés kicsi szürke sor vagy a lecke VÉGÉRE; hamarabb jöjjön az első kérdés. Utána a kampány célját is átgondolni (Forgalom → sok véletlen kattintás). → fix356 (12-10, csak HU, próbára): /minta cím „Próbáld ki a TutorIA AI-tanárát!” + alcím (regisztráció nélkül; regisztráció után 120 perc ingyenes próba) – Sándor: ne külön doboz, NE írjuk, hogy „ingyenes” a szolgáltatás (félrevezető); a bemutató-doboz ugyanaz a szöveg, szelíd ℹ️ kinézettel. Az „első kérdés hamarabb” ELVETVE (Sándor: a tanítás a lényeg). [ ] Mérni a hatását 1 hétig. [ ] A tutoriacademia.com nyitóoldalára is hatásos, pontos szöveg (Sándor ötlete: MI-testülettel eldönteni).
   U11. [x] fix358 (12-10) ÚJ FELADATOK a 7–8. osztályos hiányra: kvintkor (ének 7–8, csak HU), zenekorszak (ének 7–8, csak HU – a „korszak” név foglalt volt a történelemnél), perspektiva (vizuális 6–8, HU + ES 5–6). Tesztelve: jsdom végigjátszás, JS-hiba nincs, viselkedés-ellenőrző rendben. KÉSZ 12-10 (próbára). [x] Sándor kipróbálta a kvintkört 12-11 (jó; a dupla „gyakoroljuk” zárószöveg javítva fix359-ben). [ ] Még kell: vizuális 7–8 további (pl. kép és szöveg üzenete, design), ének 8 (partitúra, jazz).
   U12. [x] fix359 (12-11) 7–8. OSZTÁLYOS MATEK ÉS MAGYAR (a lefedettség-mérés szerint a leggyengébb): pitagorasz, hatvany (hatvány + négyzetgyök), graf (él, fokszám, fokszámösszeg), osszetett (mellérendelő/alárendelő + fajták), mufaj (ballada, óda, epigramma, novella, regény, elbeszélő költemény, tragédia) – mind csak HU. Tartomány-bővítés 8. osztályra: akcio, atlag, zsak. Tesztelve: jsdom végigjátszás 40×, JS-hiba nincs, viselkedés-ellenőrző rendben. KÉSZ 12-11 (próbára). [x] Sándor kipróbálta 12-11 („elvileg jók”); fix359b: „💡 Hogyan számoljam?” / „Mit jelent ez?” gomb a pitagorasz és hatvany feladatban, dupla válaszgomb javítva. [ ] Következő hiányok: matek 7–8 tovább (transzformációk, térgeometria), magyar 7–8 (szóalkotás), nyelv 7–8, kémia.
   U13. [x] fix360 (12-11) KÉMIA 7–8: vegyjel (22 elem, latin eredet, rendszám), keplet (H₂O, CO₂, NH₃, CH₄, NaCl, H₂SO₄, CaCO₃ … atomszám, elemfajták, golyómodell), oldat (tömegszázalék, főzőpohár, „Hogyan számoljam?”). Csak HU. Az új feladatok teljes szélességűek (válasz után nem szélesednek). Tesztelve: jsdom, JS-hiba nincs, viselkedés rendben. KÉSZ 12-11 (próbára). fix361 (12-11): modern ábrák – színes elemkártya + mini periódusos rendszer, 3D golyómodell valódi molekulaalakkal (a helyes válasz után jelenik meg), üveg főzőpohár. KÉSZ 12-11 (próbára). fix362 (12-12): a vegyjel-kártya alatti kis periódusos rendszer kapott feliratot („Itt van a periódusos rendszerben:”), a hely nagyobb, villogó jelölést (Sándor nem értette a pontokat). [x] Sándor kipróbálta 12-12, mehet a főoldalra. Főoldal előtti ellenőrzés 12-12: képes összevetés (43 oldal) csak a teszt-dobozban tér el, JS-hiba nincs. [x] Főoldalra feltöltve 12-12 (9c0a83f), a nyitóoldal élesben rendben. fix363 (12-14): vegyjel-kártyán „rendszám” / „atomtömeg” felirat; a táblázatos feladat 2. kérdése érthetőbb („Add össze a B oszlop számait! Mennyi összesen?”, csak HU). KÉSZ 12-14 (próbára). [ ] A 3 régi szélesedési hiba (igazhamis, hanghely, helyesiras). [ ] Idegen nyelv 7–8 új feladatok. [ ] SZABÁLY (Sándor 12-14): MINDIG PÁRHUZAMOSAN dolgozunk – ami új feladat készül, az a spanyol oldalra is menjen, DE CSAK ha benne van a spanyol tananyagban (es_kerettanterv). Ellenőrizve 12-14 a spanyol LOMLOE 1–6 fájlokban: benne van → pitagorasz (Matemáticas, „teorema de Pitágoras (intuitivo)”), tablazat (Matemáticas, „hoja de cálculo” a statisztikánál), osszetett („oración compuesta sencilla”, Lengua), mufaj („género literario”, Lengua). NINCS benne (marad csak HU): vegyjel, keplet, oldat (csak minőségi „mezcla y disolución”), hatvany/gyök, graf, kvintkor, zenekorszak. [x] fix364 (12-14): spanyol változat KÉSZ 12-14 (próbára) – pitagorasz (ES 6. curso, kisebb számok, „¿Cómo lo calculo?”), osszetett (ES 5–6: simple/compuesta, majd copulativa/adversativa/disyuntiva/subordinada, saját spanyol mondatok), mufaj (ES 5–6: cuento, fábula, leyenda, novela, poema, obra de teatro; Cervantes, Samaniego, Bécquer, Machado, Lorca, Lope de Vega). A spanyol évfolyam pontosan a tananyag szerint (_DM_ES_EVF). A tablazat már eddig is ment spanyolul. A magyar oldal változatlan. [x] Sándor kipróbálta a spanyol oldalon 12-14 (pitagorasz, osszetett, mufaj jó). [ ] HIBA (12-14, Sándor képe): a spanyol Matemáticas órán a tanár így köszönt: „Soy Elvira, tu profe de Matematika” – magyar tantárgynév a spanyol oldalon. Kideríteni: honnan jön a tantárgynév (Sándor hogyan nyitotta meg az órát?), csak a spanyol oldalt javítani. [ ] Marketing-gyanú (12-14): a csomagoldalon minden fizetős kártyán „Induló ár – hamarosan, még nem vásárolható” / „Fizetni még nem lehet” / „Ha elindul” – a visszatérő látogató azt láthatja, hogy a szolgáltatás még el sem indult. Sándor döntése (fizetés bekötése, vállalkozói háttér). [ ] YouTube-csatorna a történelmi videóknak (nem hirdetés, keresésből jön a néző). [x] Mohácsi videó – 1. teljes változat KÉSZ 12-14: kinézet képek/tortenet/mohacs/mohacs_film.mp4 (2:48, 16:9, 18 mozgó jelenet, narráció Noémi, klipek saját hangja + szintetizált zene, felirat, a végén a TutorIA-égő „MGM-zárókép” fekvő változata: 13_zaro.mp4 – minden további videó végére ez jön). Költség Sándor szerint: OpenAI kb. 4 €, Gemini kb. 1 €. Összerakó: Claude outputs/mohacs_osszerak_claude.py + mohacs_hang_claude.py. [ ] A 2_lajos mozgó klipje kétszer nem készült el (hibaüzenet nincs meg) – most lassú ráközelítés a festményen; ha Sándor kéri, újrapróbálni. [ ] 12-15 Sándor visszajelzése az 1. változatra: legyen fényképszerű (de gyerekbarát), folyamatos mozifilm (ne lassított), különböző arcok, korhű Buda, sisak-húzogatás nélkül, a zászlók teteje ne vágódjon le, Csele: a ló megcsúszik, a két király külön helyszínen, „Habszburg” kiejtés, 3 „Tudtad?” (disznógyomros inkubátor, Tomori ferences szerzetes, 1515-ös eljegyzés; a tömegsír NEM, mert gyereknek nem való). Hang: az Azure Noémi („A” minta) marad. A 12–13. jelenet (emlékhely, TutorIA-zárókép) marad. → 2. változat a tortenet_videok.py-ban: „mohacs2” (29 beállítás, szereplő-referenciaképekkel), mappa: kinézet képek/tortenet/mohacs2. [x] 2. változat összerakva 12-15: mohacs2/mohacs_film_v2.mp4 (2:58). VALÓS KÖLTSÉG: Sándor szerint kb. 70 € (Google 6×5 €, OpenAI 17,74 € feltöltés + képek), ennek fele az újracsinálás. Az Azure-hang ebből csak néhány cent (kb. 3000 karakter felolvasás). SZABÁLY: fizetős futtatás előtt mindig a valós árat mondani, előbb 2–3 kép + 1–2 klip próba. [x] 12-15 Sándor hibái: 2:01 lámpa + égből lógó kötél a Csele-jelenetben → ingyen javítva (a lámpát kiretusáltam az állóképből, lassú ráközelítés), mohacs_v2b.mp4. [x] KÉSZ 12-15 (mohacs_film_v2c.mp4, 2:54): a „tad” felemelve (Sándor a 3. mintát választotta, ingyenes hangmagasság-módosítás a gépemen), és kivettem a koronás Lajost a Csele-jelenetből. Régi sor: „Tudtad?” hanglejtés: Noémi kijelentő mondatként mondja (lefelé viszi) – mind a 3 helyen (n02, n04, n10). Javítás: csak a „Tudtad?” szót újra felolvastatni emelkedő hanglejtéssel (SSML), és bevágni; költség néhány tized cent, Sándor OK kell. [ ] Kockánkénti átnézés 12-15 (Claude): a Csele-parton Lajos koronában ül lovon (csatában sisak lett volna), a lótakaró piros-fehér csíkja amerikai zászlóra emlékeztethet (valójában Árpád-sáv) – Sándor döntse el, zavarja-e. [x] MI-testület lefutott 12-15 (karácsony előtti bevétel): döntés → 1) karácsonyig NEM indul fizetős termék (nincs autónomo, nincs közönség, 9 nap kevés); a mohácsi filmet ingyen YouTube-ra + Facebookra (mérés: nézettség, kattintás 1 hét). 2) [ ] Január eleje: gestoría – autónomo valós havi költsége, tarifa plana újra kérhető-e, alkalmi bevétel bevallható-e vállalkozás nélkül. 3) [ ] Ha kedvező: Valentin-napi személyre szabott videó felnőtt pároknak (gyerekfotó NEM), jan. végéig 2 minta + rendelőoldal. [ ] Sándor 12-15: „ötletelni” más bevételi lehetőségekről (pl. AI-videós pályázatok/versenyek pénzdíjjal, Reddit/Higgsfield ötletek) – a TutorIA mellett, nem helyette. PONTOSÍTÁS (Sándor 12-15): Higgsfield-versenynél NEM nevezni akar, hanem megnézni, hogy akik neveztek, milyen oldalakat/videókat csináltak és milyen eszközökkel – ebből ötletet meríteni. A verseny: Ship or Die $150K Hackathon (Marc Lou + Jack Friks, Higgsfield fizeti), nov. 16 – dec. 16, a nyerő a legtöbb igazolt profit. Ötletek 12-15: 1. Joshua (joshiii999) – személyre szabott AI karácsonyi videó ajándéknak, ingyenes plakát-előnézet, kb. 70 $ egyszeri ár, Meta-hirdetések (több száz). 2. VolumeReel – AI reakcióklipek app-videók elejére. 3. webdesign.so – helyi cégeket keres, akiknek nincs weboldaluk, és ügynökségeknek segít eladni nekik oldalt. Top 5 mind 39–99 $ egyszeri fizetés. dr. Gergely Fabian termékét nem találtam (a ranglistán nincs terméknév). [x] MI-testület 12-15 a 3 ötletről: 1. Valentin-napi személyre szabott film (felnőtt pár fotója) = fő irány; 2. tanulós gyerekmese-videó (gyerekfotó NÉLKÜL, név + rajzolt figura) = később, a TutorIA kiegészítője; 3. webdesign.so-modell spanyol piacon = elvetve (spanyol nyelvű értékesítés kellene). [ ] Lépések: most semmi költés; január eleje gestoría (autónomo, Stripe); január 2. fele 2 mintavideó a saját családi (felnőtt) fotóval + rendelőoldal ingyen plakát-előnézettel; csak a gestoría után hirdetésteszt kb. 10 €/nap × 5 nap, mérés: 50 € hirdetésből legalább 2 rendelés → folytatás. Gyártási költség becslés: 90 mp-es film kb. 5 € (8 kép + 4–6 mozgó klip + hang). [x] 12-15 zárókép-felolvasás (zaro_2) bekerült: mohacs_film_v2d.mp4. (régi sor:) MI-testület: személyre szabott AI-videó mint termék (pl. Valentin-nap, felnőtt fotóval – gyerekfotóval NEM) – Sándor kérte 12-15, a videó után. [ ] Olcsóbb tanármodell: a gpt-6-luna-t már többször kipróbálta; következő jelölt a Meta Muse Ember 1.1 (0,07/0,35 $), de előbb: EU-s elérhetőség + Meta adatfeldolgozói szerződés. [ ] Nano Banana 3 (Google, átlátszó háttér, 0,034 $/kép) kipróbálása 3 tudáskártyán. [ ] Sándor jóváhagyása → static/video/tortenet/mohacs.mp4 + _TORTENET_VIDEOK bejegyzés (melyik óra: 5–6. történelem, Mohács), YouTube-ra feltöltés (TutorIAcademia csatorna, „gyerekeknek szól”). [ ] Új történelmi videó (Mohács vagy 1848). [ ] Marketing (Kimi-kritika 12-14): FB-appon belüli böngészőben végigpróbálni a mintaleckét telefonon; dönteni: marad a „nincs követő süti” ígéret, vagy süti-hozzájárulás + Meta Pixel a konverziós kampányhoz. [ ] Marketing: szülős FB-csoportban visszajelzést kérni (Clarity most nem, mert sütit használ). más AI-val (Sándor küldi a választ).
   U3. [ ] DIZÁJN-ÖTLET: a hollywoodi trailer díszes arany kártyakeretei (3_hosok jelenet: DNS / bolygók / fogaskerekek a kártyákon) és a kártya-alagút (4_repules) Sándornak nagyon tetszik, „misztikus” → felhasználni az oldalon (pl. a tudáskártyák hátlapja, tasakbontás háttere). Forrásképek: kinézet képek/facebook/hirdetes/hollywood/3_hosok.png, 4_repules.png.
   U4. [ ] STATISZTIKA 12-04…06 (latogatottsag_2026-12-06_1932.json): 23 valódi látogató; ES-hirdetés 11 → 0 mintalecke, 0 reg, főoldalon kb. 2 mp; HU-hirdetés 7 → 2 mintalecke (6. o. végigment 5 lépésen), 1 reg-oldal, 0 reg; 12-05/06-án már nincs hirdetéses forgalom (leállt a hirdetés?). Az ES-hirdetés így pénzkidobás → Sándorral dönteni.
**⚠️ 12-03 – TANÍTÁS MINŐSÉGE (Sándor próbája, ES 4. o. „Mi ciudad”, ~90 perc): „én sem fizetnék érte”. FŐOLDALRA SEMMI NEM MEGY, AMÍG EZ NINCS RENDBEN. Sorrend:**
   T1. [ ] MEMÓRIA: a tanár csak az UTOLSÓ 20 üzenetet látja (app.py get_chat_messages(limit=20)) → kb. 10 kör után elfelejti, mit tanított: az „al lado de”-t újként vezeti be, ugyanazt kérdezi kétszer („mit jelent a hay?”), 6-7 szót ismételtet 30-90 percig. Javítás: a promptba „EBBEN A TÉMAKÖRBEN MÁR TANÍTOTT SZAVAK/FOGALMAK” lista (a szójegyzékből) + „ne vezesd be újként; ha megvannak és jól mennek, lépj tovább / Gyakorlás”. Mérés: tanar_teszt --fordulo 25 előtte-utána.
      ↳ 12-03 MEGÍRVA (fix335, csak PRÓBÁN él – TUDASTERKEP kapcsoló, élesen =1 kell, 0 = ki): új tábla `tudasterkep` (session = témakör), a tanár rejtett <TUD:elem=uj|jo|rossz> jelölőiből frissül; minden körben a promptba kerül: már tanított (szójegyzékkel együtt) / biztos (ne gyakoroltasd) / most tanulja / rontotta → 2 kör múlva esedékes, akkor újrakérdezi más formában / még nem tanított a leckéből / TEMPÓ: 4 kör új nélkül → 1-2 új elem. Koppintós „valaszt” feladatnál a PROGRAM dönti el a jó/rossz-at. Napló: [TUDASTERKEP]. hang_teszt: +2 eset (jelölő nem látszhat).
      ↳ tanar_teszt JAVÍTVA: eddig a TELJES beszélgetést adta a tanárnak, élesben csak 20 üzenet megy → a felejtést SOHA nem mérte. Most alapból 20 (--emlekezet 0 = régi mód).
      ↳ HÁTRA: [ ] mérés: tanar_teszt --oldal es --fordulo 25 TUDASTERKEP=0 vs =1 (pénzbe kerül – Sándor OK); [ ] Sándor próbája a próbán ugyanazzal a leckével; [ ] a nyitó tanítás (child_chat GET) még nem ír jelölőt – amit ott tanít, csak a szójegyzékből látszik; [ ] szülői összefoglaló a térképből (később); [ ] a többi koppintós feladattípus (nem csak „valaszt”) gépi jó/rossz-a.
      ↳ 12-03 mérés (gpt-6-luna, 4 ES óra × 25 kör, CSAK térképpel – a térkép NÉLKÜLI összehasonlító futás még nincs meg): 80 jelölőből 19-et a tanár <FL:en> címkével írt, ezeket a minta nem ismerte fel → a jelölő KIMENT a képernyőre, és a térkép nem rögzítette őket. JAVÍTVA: fix336 (12-03) + hang_teszt eset. A mérést ezért újra kell futtatni (=0 és =1).
   ── ÚJ HIBÁK (Sándor, 12-03 délután) – súlyozás később; ha kész: „KÉSZ – dátum” a sor végére ──
   H1. [ ] DUPLA HANG (hangos mód): ha a gyerek a 🔊 gombot az automatikus felolvasás ELŐTT nyomja meg, két hang szól egymásra. Oka: a chat.html-ben két külön lejátszó van, egymásról nem tudnak: a 🔊 gomb az `ujraOlvas()` (saját `ujraAudio`), az automatikus felolvasás a `playTts()` (saját `currentAudio`). Egyik sem állítja le a másikat. Javaslat: a 🔊 indításakor álljon le az automatikus (és a még töltődő ne induljon el); ha a gyerek már elindította a gombbal, az automatikus ne szóljon, a feladat-utasítás pedig a gombos felolvasás VÉGÉT várja meg. Csak chat.html, MINDKÉT oldalt érinti (közös fájl). HANGHOZ CSAK SÁNDOR OK-JÁVAL. Állapot: OK-ra vár.
   H2. [ ] VISSZATÉRÉS A LECKÉHEZ: órák/napok után a táblán a tanár utolsó üzenete áll („Írd le még egyszer a mondatot úgy, hogy a végén la escuela legyen”), de nem derül ki, melyik mondat és mi volt a feladat. Elvárt: hosszabb szünet után a tanár röviden összefoglalja, mit tanultunk legutóbb, hol tartunk, és a félbemaradt feladatot TELJESEN újra felteszi (teljes mondattal/kérdéssel). A tudástérképre (T1) építeni. Eset: magyar oldal, spanyol nyelvóra, „Mi ciudad”.
   H3. [ ] CSILLAGOK: a beszélgetés buborékjában nyersen látszik a `**la tienda**`, a táblán viszont félkövér. És a feladatkártya CÍMÉBEN is nyers: „Melyik jelent utat/utcát: **la ciudad** vagy **la calle**?”. Mindenhol félkövér legyen, vagy ne legyen csillag.
   H4. [ ] A KÉRDÉS ÉS A GOMBOK NEM EGYEZNEK: a kérdés két lehetőséget mond („la ciudad vagy la calle?”, „la tienda vagy el autobús?”), a feladat pedig HÁROM gombot ad (+ la casa / la calle). Értelmetlen. Valószínű ok (még NEM ellenőrizve): a program 3-ra egészíti ki a lehetőségeket a szójegyzékből. Elvárt: vagy a kérdés ne soroljon fel lehetőséget („Melyik jelenti: utca?”), vagy annyi gomb legyen, amennyit a kérdés mond.
      ↳ 12-03 este (DeepSeek véleménye alapján): LASSÍTÓ ÁG beépítve (fix337) – ha 2+ elem van „elrontotta” állapotban, NEM tanít újat, előbb azokat erősíti (eddig csak az esedékes hibánál állt meg). „Biztosan tudja” = 2 egymás utáni jó, és a javítás utáni azonnali jó nem számít (ez már a fix335-ben így volt). A „más formát” a tanár választja, nem a program – ha a próba mutatja, hogy ugyanazt kérdezi kétszer, akkor szigorítunk.
      ↳ MAGYAR OLDALI MÉRÉS – LEFUTOTT 12-03 (2007 = térkép nélkül, 2059 = térképpel; gpt-6-luna, 4 óra × 25 kör): biztos hiba 10 / 10, gyanús 5 / 9, válaszidő 4,7 / 5,2 mp, ár 0,278 / 0,285 $. Valódi ismétlés (Vizuális kultúra: ugyanazt a kérdést 3× visszahozta) 2 → 0; a többi „leragadt” mindkettőben a teszt-gyerek búcsúzkodása. Rejtett jel nem látszott. A „rontott → 2-3 kör múlva újra” NEM mérhető: a teszt-gyerek alig hibázik (1 rossz jel, az is téves pontozás). Ítélet: nem rontott, enyhén javított → PRÓBÁN MARAD, főoldalra még NEM. KÉSZ – 12-03.
      ↳ 12-03 este: tanar_teszt --hibazo (hibázó gyerek) MEGÍRVA – a teszt-gyerek minden 3. körben szándékosan rosszul felel, rejtve megírja a helyeset, a jelentés gépileg számolja: 2-4 kör múlva visszatért / rögtön / később / soha. [ ] LEFUTTATNI: hu és es, TUDASTERKEP=0 és =1.
      ↳ 12-04 HIBÁZÓ MÉRÉS (es, 28 szándékos hiba futásonként; 1143 = térkép nélkül, 1201 = térképpel): 2-4 kör múlva visszatért 1 / 2, rögtön 4 / 9, később 1 / 3, soha 22 / 14. A térkép többször visszatér (6 → 14), DE a cél (2-4 kör) szinte sosem teljesül: a tanár a „még ne kérdezd” ellenére RÖGTÖN újrakérdez. A biztos hiba 25 → 7, de ez szinte csak a „technikai szemét” (16 → 1), nem a térkép érdeme. A mérés gyenge pontja: hosszú mondat-válaszokat („Espalda cómoda y pies apoyados”) szó szerint keres → túl sok „soha”; „Sí”, „Adiós” értelmetlen elem.
      ↳ [x] JAVASLAT – MEGÍRVA 12-04 (fix338, Sándor OK-jával, DeepSeek 2. és 5. pontja szerint): a térkép-blokkban a PROGRAM adja a körszámot („Most a 3. körben jársz”, „„la calle” – újra a 4. körtől”) + tiltás helyett alternatíva („HELYETTE MOST: a következő feladat MÁSIK elemről”). tanar_teszt: tő-egyezés (a kulcsszavak első 5 betűje, 60%), a túl rövid / igen-nem elem külön („nem mérhető”). DeepSeek 3. pontja (mérés a térkép jelölőiből) NEM: térkép nélkül nincs jelölő, így nem lehetne összehasonlítani. [ ] ÚJRAMÉRNI (es, --hibazo, =0 és =1).
      ↳ 12-04 délután, fix338 után (1238 = térkép nélkül, 1341 = térképpel): 2-4 kör 4 / 2, rögtön 7 / 14, később 3 / 5, soha 10 / 7 – a fix338 NEM segített. OKA (a naplóból): (a) az ALAP prompt maga mondja: „ha rosszul válaszolt: magyarázd el újra … és csak utána kérdezz vissza” → a tanár már a JAVÍTÓ válaszban ugyanazt kérdezi; ez erősebb volt a térképnél. (b) a mérés hibája: a rontott szót akkor is „rákérdezésnek” vette, ha csak CSALI (rossz) lehetőségként szerepelt („Good morning vagy Goodbye?”).
      ↳ JAVÍTVA (fix339, 12-04): a térkép-blokk (csak próba, csak ha a térkép be van kapcsolva) kifejezetten FELÜLÍRJA azt az alapszabályt: rossz válasznál rövid javítás + 1 példa, de a mostani feladat MÁSIK elemről. Az alap prompt NEM változott (főoldal érintetlen). tanar_teszt: csak a KÉRDŐ mondatok + a feladat kérdése/HELYES válasza számít, a csali nem; új sor: „már a javító válaszban újrakérdezte”. Ismert korlát: a «How are you?» idézet kérdőjelként számít. [ ] ÚJRAMÉRNI (es, --hibazo, =0 és =1).
      ↳ 12-04 fix339 után (1445 = térkép nélkül, 1457 = térképpel), a mérés <FL>-címke hibájának javítása után ÚJRASZÁMOLVA: javító válaszban rögtön újrakérdezte 8 / 0; 2-4 kör múlva 1 / 4; következő körben 1 / 3; később (5+) 2 / 8; soha 21 / 12. Biztos hiba 13 / 6, ár 0,230 / 0,239 $, válaszidő 4,9 / 5,5 mp. ÍTÉLET: a térkép egyértelműen javít (visszatér 4 helyett 15-ször, a javításban már nem ismétel). A cél (2-4 kör) még csak 4/27 – sok „később”, mert egyszerre csak EGY esedékes elemet ad. Finomítható, de előbb Sándor próbája. KÉSZ – 12-04 (a mérés).
      ↳ tanar_teszt: <FL:en>…</FL> címke a válaszlehetőségekben → a szó nem egyezett (minden „soha” lett). JAVÍTVA 12-04.
      ↳ [ ] SÁNDOR PRÓBÁJA a próbán (20-30 perc, 2-3 szándékos hiba) – most nem volt ideje; CLAUDE SZÓLJON RÁ a következő alkalommal.
      ↳ DeepSeek sorrend-javaslata: H4 (2 lehetőség/3 gomb) a T1 élesítése ELŐTT, mert torzítja a tesztet. T1b csak ha a T1 egy leckén belül stabil.
   T1b. [ ] TUDÁS ÉVEKEN ÁT – FONTOS (Sándor: „ez baj, kell ami összeköti az évfolyamokat”, 12-03): a T1 térképe LECKÉNKÉNT (témakör + évfolyam) van, a következő lecke vagy a következő évfolyam NEM látja. A szójegyzék témakörönként megmarad, de más leckébe nem kerül át. Kell: gyerekenkénti, tantárgyankénti TUDÁSPROFIL, ami leckéről leckére és évről évre gyűlik (biztos / rontott elemek), és új leckénél a tanár promptjába kerül („ezt már tudja: … – ne tanítsd újként, legfeljebb ismételd”; „ezt korábban rontotta: …”). Lehet a szintfelmérő és a szülői összefoglaló alapja is. Ellenőrizni: töröl-e a program régi chat sessiont (ha igen, a leckén belüli térkép is elveszik); bizonyos esetekben (force_new, pl. HU→ES váltás idegen nyelvi leckénél) új session indul, a térkép üres lesz.
   H3+ (12-04, Sándor próbája, „My town”, 4. o. angol, HU oldal): a táblán is nyers a SZIMPLA csillag: „A *near* azt jelenti…”, „A *live in* azt jelenti…”. A ** (félkövér) a táblán megy, a * (dőlt) nem. A H3 javításánál ezt is.
   H5. [ ] SORTÖRÉS A TÁBLÁN: a példamondatok egy bekezdésben folynak („… I live in a town. (Egy városban lakom.) I / live in this town.”), a sor végén egy árva „I” marad. Javaslat: minden példamondat (+ fordítása) külön sorba. KÜLALAK – előbb képet kell mutatni Sándornak.
   H6. [ ] UNALMAS (Sándor, 12-04): az első ~20 percben csak „Mit jelent magyarul a X? Egy szóval válaszolj!” jön, a koppintós feladatok (pl. There is / There are) csak utána. Ugyanaz a minta minden körben. Változatosabb feladatok kellenek AZ ELEJÉTŐL. A tananyag maga rendben: az angol_1-4.json 4. o. „My town” szókincse és nyelvtana (live in, near/far, opposite, there is/are tagadó-kérdő) pontosan ezt írja elő.
   H7. [x] MEGÍRVA 12-04 (Sándor: ne kelljen mentegetni, AUTOMATIKUSAN legyen ott): próbán /admin/naplo (?n=3) – az utolsó órák teljes szövege + feladatai + tudástérképe sima szövegként; Claude a beépített böngészővel olvassa. Csak PROBA_OLDAL, csak üzemeltető. Eredeti terv: BESZÉLGETÉS-MENTÉS (Sándor kérdése, 12-04): ne képernyőképeket kelljen küldeni. Javaslat: a PRÓBÁN egy letöltő gomb/oldal, ami a lecke beszélgetését .txt-be menti, a rejtett jelekkel és a tudástérképpel együtt. Sándor a TutorIA mappába teszi, Claude onnan olvassa. Csak a próbán, csak Sándor fiókjának.
   T1b ELSŐ LÉPÉS MEGÍRVA 12-04 (csak TUDASTERKEP mellett, próba): a tanár promptjába bekerül a tanterv szerinti KORÁBBI évfolyamok + ennek az évfolyamnak a korábbi témakörei (név, max. 8 szó, nyelvtan; max. 3000 karakter), azzal, hogy „vette, de nem biztos, hogy tudja – gyors kérdéssel ellenőrizd”. A gyerek SAJÁT tudásprofilja (mit tud ténylegesen) még hátra van. [ ] mérés.
   T1b+ kérdés: honnan tudja a tanár, mit tanult már a gyerek KORÁBBI leckékben/évfolyamokon (pl. létige, tagadás, in)? Most sehonnan – ez a T1b.
   V1. [ ] ÚJ TRAILER-VIDEÓ (Sándor, 12-04): akciófilm-trailer stílus, hanggal, ami még NEM volt (van már: tutoria_trailer_hu/es, trailer2, Lumi-akció, reel-ek). Javaslat: valódi képernyő-felvételek a programból (bizalom!) + 2-3 Gemini Omni-val mozgatott hősjelenet + Azure-narráció HU/ES. Forgatókönyv Sándor jóváhagyására vár.
   ── 12-04 éjjel: SÁNDOR PRÓBA-ÓRÁJA a /admin/naplo-ból (HU oldal, angol 4. o. „My town” + spanyol „Mi ciudad”) ──
   P1. [x] A TÉRKÉP ÉLESBEN ÜRES VOLT: {"kor": 18, "e": {}} – a próba tanára (gpt-5.4-mini) EGYETLEN <TUD>-jelet sem írt, a tanar_teszt viszont gpt-6-luna-val futott (a gépeden MODELL_TANAR = gpt-6-luna). Ezért a mérés mást mért, mint ami élesben fut! JAVÍTVA (fix341, 12-04): ha nincs <TUD>-jel, a program maga építi a térképet: új elem = <VOCAB> pár idegen szava; jó/rossz = <EREDMENY> + az előző kérdés tárgya (koppintós feladat helyes válasza / az előző kérdő mondatban szereplő ismert elem vagy jelentése). tanar_teszt ugyanígy. KÉSZ – 12-04.
   P2. [ ] ÚJRAMÉRNI a próba MODELLJÉVEL: $env:MODELL_TANAR = "gpt-5.4-mini" (különben megint mást mérünk).
   P3. [ ] A naplóban látszik: a tanár a 18:44 után ÚJRA „most a bus/shop/school/town szót tanuljuk”-kal kezdte az egész leckét (ismétlés körbe), és 20+ percig szinte csak „Mit jelent…? Egy szóval válaszolj!”. A fix340 (feladat-kényszer) és a fix341 (működő térkép) erre a válasz – Sándor próbájával ellenőrizni.
   ── 12-04 este: FŐOLDAL STATISZTIKA (30 nap, /admin/latogatottsag) ──
   M1. [ ] SPANYOL HIRDETÉS: 102 valódi látogató, 0 mintalecke, 0 regisztrációs oldal; a főoldalon átlag 4 mp. Az ELSŐ KÉPERNYŐ nem tart meg senkit (a hirdetés ígérete ≠ amit az oldal tetején lát?). Megnézni a spanyol főoldal tetejét és a hirdetés szövegét.
   M2. [ ] REGISZTRÁCIÓS ŰRLAP: 64 magyar megnyitotta, 4 küldte be (94% itt fordul vissza, átlag 7 mp). Rögzített hibák: 4 jegyű szülői PIN, elfogadás pipa. Megnézni: rövidíteni az űrlapot (PIN később?), egy képernyőn mi látszik.
   ── 12-04 este: ÚJ FELADATOK (fix340, Sándor: „nézd meg, hol nincs még, és oda csinálj párat”) ──
   Leltár (felület-típus évfolyamonként): magyar 5-8.: 4/4/1/1; idegen nyelv 5-8.: 7/6/2/2; matek 7-8.: 9/4; történelem 1; ének 5-8.: 0; ETIKA/VALORES/közösségi: 0 (címke sem volt); testnevelés, vizuális kultúra: 0.
   F1. [x] mondatresz – mondatrészek színezése (alany/állítmány/tárgy/határozó; ES: sujeto/verbo/CD/CC). Magyar 5-8., ES Lengua 5-6. Feladat-próba: „mondatrészek, alany, állítmány, tárgy”. KÉSZ – 12-04 (élőben még nem próbálva).
   F2. [x] helyzet – erkölcsi döntés képpel, 2-4 lehetőséggel, mindegyik következményével; új „etika” címke (etika, erkölcs, közösségi, valores). Feladat-próba: „erkölcsi döntés, helyzet, mit tennél”. HU + ES. KÉSZ – 12-04 (élőben még nem próbálva).
   F3. [x] UNALOM ELLEN (csak TUDASTERKEP, próba): ha az utolsó KÉT tanári válaszban nem volt feladat, a program előírja, hogy most <FELADAT> jöjjön, ne „Mit jelent…?”. KÉSZ – 12-04.
   F5. [x] igeido – igeidő az idővonalon (tegnap/ma/holnap kiemelve, a mondat időhatározója dönt). Idegen nyelv 4-8., HU + ES (Inglés). Feladat-próba: „igeidők, múlt/jelen/jövő, yesterday”. KÉSZ – 12-04 (élőben még nem próbálva).
   Megjegyzés: a 25 ALAP felület (párosítás, sorrend, mondatkirakó, idővonal, memória, hiányzó szó, csoportosítás…) MINDEN tárgyhoz elérhető, ezért a „0 felület” tárgyak sem teljesen üresek – de saját, tárgyhoz illő felület tényleg kevés.
   F6. [x] utem – ütemek kitöltése hangjegyekkel (egész/fél/negyed/nyolcad, ta/ti nevekkel), ének 2-6., HU + ES (Artística). Feladat-próba: „hangjegyérték, ütem, negyed, nyolcad”. KÉSZ – 12-04. FIGYELEM: az egész- és félkotta jele (𝅝 𝅗𝅥) régebbi telefonon négyzetként jelenhet meg – képen ellenőrizni.
   F7. [x] szinkor – színkör, a kiegészítő színre koppint; új „vizualis” címke (vizuális kultúra, rajz, ES Artística). 1-6., HU + ES. Feladat-próba: „színkör, kiegészítő szín, ellentét”. KÉSZ – 12-04.
   Mind az 5 új felület (mondatresz, helyzet, igeido, utem, szinkor) jsdom-ban lefutott, a jó és a rossz ág is – élőben, telefonon még NEM próbálva.
   V1+ 12-04 éjjel: a „Küldetés / este” ötlet ELVETVE – a meglévő tutoria_trailer („Este 7 óra…”) majdnem ugyanaz. ÚJ ÖTLET: „HŐSÖK” – a tudáskártyák hősei (Galilei, Curie, Turing, Bolyai) életre kelnek: „Ők is gyerekként kezdték… Most rajtad a sor. Minden lecke pontot ér. Minden pont egy hőst.”
      ↳ [x] VÁZLAT KÉSZ (Claude vágta, 30 mp, álló 1080×1920, HU + ES): kinézet képek/facebook/hirdetes/kuldetes/hosok_hu_vazlat.mp4 és hosok_es_vazlat.mp4 – álló képek lassú zoommal, feliratok, szintetizált trailer-zene, kártya-legyező, a régi trailer záró logója (120 perc ingyen). Narráció és mozgás még NINCS benne. KÉSZ – 12-04.
      ↳ [ ] Sándor futtatja: python video_kuldetes.py osszes (4 mozgó jelenet Gemini Omni-val, kb. 3,6 $ + Azure narráció HU/ES). Utána Claude újravágja a „Claude outputs/hosok_vago_claude.py”-val: a mozgó klipek a képek helyére, a narráció a zene alá.
   F8. [x] kivolt – „Ki volt?” nyomozós rejtvény: a nyomok egyenként nyílnak, minél korábban talál, annál több ⭐. Történelem, környezet/természettudomány, magyar (irodalom), ének 3-8., HU + ES. Feladat-próba: „ki volt, híres ember, nyomozás, rejtvény”. KÉSZ – 12-05.
   F9. [x] ragozas – igeragozó tábla (I am / you are…; én vagyok…), koppintással a névmás mellé. Idegen nyelv + magyar 3-8., HU + ES. Feladat-próba: „igeragozás, to be, személyes névmás”. KÉSZ – 12-05.
   V2. [x] HOLLYWOOD-TRAILER KÉSZ – 12-06 (Claude vágta: 6 Gemini-jelenet, áttűnések, trailer-feliratok, szintetizált zene + a jelenetek saját hangja; 28,5 mp, 1080×1920): kinézet képek/facebook/hirdetes/hollywood/tutoria_hollywood_hu.mp4 és _es.mp4. NARRÁCIÓ KÉSZ – 12-06 (30 mp, a zene halkul a beszéd alatt). Az Azure jó fiókja a Gmail-es (Default Directory VIGHSAND…, erőforrás: tutoria-speech-ai), NEM a Complaint_Handler_AI. Magyar hang KÉSZ – 12-06: Sándor az F-et (Noémi, női) választotta, +15% tempó a vágáskor → tutoria_hollywood_hu.mp4; a férfi (C, Brian Multilingual, +12%) változat: tutoria_hollywood_hu_ferfi.mp4. A végén a narrátor „Tutoria Akadémia”-t mond („academia” helyett). [ ] Sándor: a Railway AZURE_SPEECH_KEY (5noJ… kezdetű) ≠ a most működő kulcs (8A4L…) → azure_teszt.py-vel ellenőrizni a Railway-kulcsot; ha 401, az élő oldal felolvasása nem Azure-ral megy (OpenAI-tartalék!) → a működő kulcsot beírni próbán + élesen. Eredeti leírás: HOLLYWOOD-TRAILER (Sándor 12-05: „valami hollywoodosat, lenyűgözőt” – a Hősök-vázlat „nem rossz”, de nem ez): 6 epikus jelenet (vihar a város fölött → kinyíló könyvből galaxis → hősök kilépnek a kártyákból → repülés kártya-alagútban → hegycsúcs napfelkeltekor → fénylő villanykörte), „Egy világban, ahol a házi feladat sosem ér véget…” narráció HU/ES. Sándor futtatja: python video_kuldetes.py hollywood (kb. 7 $), utána Claude vágja (zene, ütemre vágás, logó, felirat).
   F4. [ ] további hiányok: történelem (forrás-elemzés, ok-okozat), ének 5-8., idegen nyelv 5-8. (igeidő-választó), testnevelés, vizuális kultúra.
   T2. [ ] GYAKORLÓ FELADATLAP (MODELL_SEGED): 4. osztálynak szóbank nélkül megoldhatatlan („Hay un ___ cerca de mi casa” – sok jó válasz), a 15. sorban nincs is hiány, nem mondja meg, milyen nyelven írjon („Írd ide a válaszod”). Javítás: szóbank / választás, egyetlen jó válasz, egyértelmű utasítás, hiány nélküli sor kiszűrése gépileg.
   T3. [ ] FELADAT CÍME CSONKA: „” spanyolul melyik kifejezés kell bele?” – a kérdés kivágása idézőjelnél elvágja. Kódhiba.
   T4. [ ] VÁLASZ ELŐRE ELÁRULVA: a feladat előtt a tanár kimondja a megoldást („Ide az kell: al lado de”, ill. a példamondatban ott a válasz). Gépi ellenőrzés: ha a helyes opció szó szerint benne van a közvetlenül előtte lévő szövegben → újraírás/átfogalmazás.
   T5. [ ] KEVÉS INTERAKTÍV FELADAT, sok gépelés – arány a promptban (pl. 2-3 körönként egy koppintós feladat), főleg alsósoknál.
   T6. [ ] HIBÁS FELADAT-SABLON + igazságtalan javítás (6. kép, Claude először tévesen a gyereket hibáztatta): VÁLASZTÓS feladat volt („La tienda está ___ del colegio”), a gyerek az „al lado de” gombot nyomta, a program beillesztette → „al lado de del colegio”, és a tanár a GYEREKET javította ki. A feladat hiánya után ne álljon „del”/„de”; gépi ellenőrzés: minden opciót beillesztve nyelvtanilag helyes-e (legalább ne legyen dupla elöljáró). A szintfelmérő szándékosan az előző évek anyagát is kérdezi.
   T1 PONTOSÍTVA (Sándor 12-03): az ismétlés JÓ, de OKOSAN – mint egy emberi tanár: figyelje, mit tud a gyerek és mit ront el; amit rontott, 2-3 feladattal később kérdezze újra (nem rögtön), amit biztosan tud, ott lépjen tovább. 6-7 szó 90 percig NEM jó. Terv: „tudástérkép” a témakörre (szó/fogalom → új / tanult / hibázott / biztos), a válaszokból frissítve (koppintós feladatnál a program tudja, jó-e; szövegesnél a tanár jelöli), és ez kerül a promptba minden körben – nem a régi üzenetek.
   Útvonal (DeepSeek javaslata alapján, Claude értékelésével): 1) tudástérkép + tempószabály, 2) gépi „tanár-detektor” + újraírás (nincs kérdés / elárulja a választ / hibás sablon), 3) mérés hosszabb tanar_teszt-tel + Sándor próbája, 4) CSAK HA EZ SEM ELÉG: finomhangolás (LoRA) kísérlet egy szűk tárgyon – előtte ellenőrizni, elérhető-e a gpt-5.4-mini-hez, mennyibe kerül a tanítás és a futtatás. A „külső tudás” (RAG) részben már megvan: kerettanterv-JSON + óratervek kerülnek a promptba.
   T7. [ ] KÜLÖN MODELL A MAGYAR ÉS A SPANYOL OLDALRA (Sándor kérdése 12-03): műszakilag kis munka (MODELL_TANAR_ES változó). CSAK a T1–T2 UTÁN, mérve: tanar_teszt --oldal es gpt-5.4-mini vs Luna vs Mistral (EU-s, spanyolul erős; új DPA kellene). Eddigi adat ES-en: Luna 1,0 / mini 1,5 biztos hiba óránként, Luna kb. 8× olcsóbb. Finomhangolás az OpenAI-nál NEM elérhető (gpt-5.4-mini: „Not supported”, új felhasználóknak zárva).
   Modellváltás NEM megoldás önmagában: a nagy gpt-5.4 sem volt jobb a teszten (11-17: 14 vs 12 hiba); a fenti hibák szerkezetiek.

0. ⚠️ HATÁRIDŐ 2027-01-06/14 (AI-figyelő 12-01): a gpt-4o és gpt-4o-mini 2027-01-14-én LEÁLL → MODELL_SEGED (gpt-4o-mini), MODELL_KVIZ_NAGY (gpt-4o), abra_ellenor.py (gpt-4o-mini) cseréje; jelölt: gpt-6-luna (olcsó, tanárként 11-03-án már tesztelve) – előbb a próbaoldalon (Railway változókkal), kvízzel és nyelvórával kipróbálni. A TTS-tartalékok (gpt-4o-mini-tts, tts-1) 2027-01-06-án állnak le – a fő út Azure, de a tartalékot is cserélni kell (hang → csak Sándor OK-jával). gpt-4o-mini-transcribe (STT tartalék) 2027-02-26.
   - AI-figyelő 12-03, Claude az OpenAI deprecations oldalán ELLENŐRIZTE:
     • gpt-4o / gpt-4o-mini (snapshotok) 2027-01-14 → a kódban már gpt-5.4-mini (fix328) – 12-16 óta a FŐOLDALON IS fent van (fix367-ig), KÉSZ.
     • TISZTÁZVA (Sándor kérdése 12-03): a hang az AZURE-ral megy, ez 01-06 után is így marad. A kódban (app.py, TTS útvonal) ha az Azure nem válaszol, a program az OpenAI felolvasójához fordul TARTALÉKKÉNT – CSAK ez áll le 01-06-án. Utána Azure-kiesésnél a gyerek nem kapna hangot. Csere: második Azure-beállítás vagy más tartalék – Sándor OK-jával.
     • tts-1 és gpt-4o-mini-tts (TTS-tartalék) 2027-01-06 → utód: gpt-realtime-2.1-mini (más API lehet – előbb megnézni; hang → csak Sándor OK-jával). Fő út: Azure.
     • gpt-realtime-2.1-mini ÁRA (OpenAI pricing, 12-03): szöveg 0,60/2,40 $, HANG be 10 $, ki 20 $ / 1M token (a gpt-4o-mini-tts hang ki: 12 $). Felolvasásra kb. 1,7× drágább a mostani tartaléknál. WebRTC/WebSocket/SIP, élő beszélgetés. Sándor kérdése: így nem kellene gombot nyomni hangmódban? → elvben igen (folyamatos beszélgetés, közbeszólás), DE akkor a hangmód tanára ez a modell lenne (nem gpt-5.4-mini), a hangbe+ki ára sokkal magasabb, és a tudástérkép/feladatok átírást igényelnek → KÜLÖN PROJEKT, nem a 01-06-i tartalékcsere. A hangfelismerés (VAD) ennél a modellnél még nincs ellenőrizve.
     • gpt-image-2 (MODELL_KEP, fix326) 2027-02-10 → utód: gpt-image-2.6-sunburst / -flare. A gpt-image-1 10-23 óta nem él.
     • AI-figyelő 12-15 (Claude a kódban ellenőrizte): a gpt-image-1 és a gpt-4o / gpt-4o-mini a kódban már NINCS (fix326, fix328), a Kvíz és a Segéd alapból gpt-5.4-mini. HÁTRA: [ ] Sándor: a FŐOLDAL /admin oldalán megnézni, hogy a „seged” és a kvíz modellje gpt-5.4-mini (ha a Railway-en egy változó még gpt-4o-ra van állítva, az felülírja a kódot); [ ] TTS-tartalék (gpt-4o-mini-tts, tts-1) 2027-01-06 előtt – hang → csak Sándor OK-jával; [ ] gpt-image-2 2027-02-10 előtt → gpt-image-2.6-sunburst / -flare (app.py MODELL_KEP, kartya_kepek_generalas.py, szokep_generalas.py, figura_kepek.py); [ ] STT-tartalék gpt-4o-mini-transcribe 2027-02-26 (a fő út már gpt-transcribe).
     • gpt-4o-mini-transcribe (STT-tartalék) 2027-02-26 → gpt-transcribe (a fő út már az).
     • gpt-6-luna HIVATALOS ára 0,10 $ be / 0,50 $ ki (1M token) – a korábbi 0,20/1,00 harmadik féltől volt, tévesen. A mini 0,75/4,50 → a Luna kb. 7-9× olcsóbb.
   - [x] Alapértékek gpt-5.4-mini-re: MODELL_SEGED, MODELL_KVIZ_NAGY (app.py), ABRA_ELLENOR_MODELL (abra_ellenor.py) – KÉSZ: 12-02, fix328. HÁTRA: próbán kipróbálni (gyakorló feladat, kvíz, teszt), utána main + főoldal ellenőrzés. FIGYELEM: a PRÓBA Railway-en MODELL_TANAR és MODELL_SEGED = gpt-6-luna (Sándor képe, 12-02) – a próba tanára most LUNA, a főoldalé gpt-5.4-mini; a főoldalon egyik változó sincs beállítva.
   - [x] Kabala: a Lumi „ne takarjon / félreáll” szabálya (fix250, tévesen átvive) kivéve a chat-kabalából, a fix327 is – KÉSZ: 12-02, fix329
   - [x] Mobil regisztráció: zöld sor az űrlap fölött (csak HU) + csomagoldal „Induló ár – hamarosan, még nem vásárolható” (csak HU) – KÉSZ: 12-02, fix329. ES: Sándor dönt.
   - [x] Mobil regisztráció + „Mit kapsz?” szöveg + csomag „Induló ár” a SPANYOL oldalon is (Sándor: ne legyen külön) – KÉSZ: 12-02, fix330
   - [ ] Modellek: a PRÓBÁN a MODELL_TANAR és MODELL_SEGED = gpt-6-luna SZÁNDÉKOSAN marad (Sándor, 12-02) – ez PLUSZ különbség a főoldalhoz képest, összehasonlításnál figyelembe venni.
   - [ ] Modell-teszt (Sándor kérte, 12-02): tanar_teszt.py ugyanazokkal a kérdésekkel – gpt-5.4-mini vs gpt-6-luna (később egy nem-OpenAI is; az új szolgáltatóhoz DPA kell). A tanító promptja NEM változik. Árak (12-02): 4o-mini 0,15/0,60 · 4o 2,50/10 · 5.4-mini 0,75/4,50 · Luna 0,20/1,00 $/1M token.
   - [x] Modell-teszt EREDMÉNY (12-02, 8 óra/oldal): HU – mini 8 biztos / Luna 4; ES – mini 12 / Luna 7 (+4 gépi: 3× „nincs kérdés” a záróteszt után, 1 önjavítás). Ár/óra: HU 0,135 $ vs 0,018 $; ES 0,103 $ vs 0,013 $. Válaszidő: HU 5,7 vs 6,9 mp; ES 4,6 vs 4,4 mp. Luna-hibák: „felsorolt tárgyak” megmutatás nélkül (HU), „Movernse” (ES). Következő: a próbán a tanár már Luna → pár nap élő használat, utána főoldal MODELL_TANAR=gpt-6-luna (Sándor dönt). – 12-02
   - [ ] Látogatottság: a JSON tölcsérében 12-02-én 1 regisztrált + 1 első óra, de a napi „reg” 0 és az admin listán nincs felül. Valószínű ok: egy korábban MEG NEM ERŐSÍTETT e-mail újraregisztrált (meg_nem_erositett_ujra → a régi sor marad, régi created_at). Javítás: az admin listán „megerősítésre vár” jelzés + utolsó regisztrálás dátuma; a napi reg az eseményt is számolja. Sándor OK-ra.
   - [x] MÉRÉS (12-02) TISZTÁZVA: a Railway HTTP-naplója szerint 12:34:21 és 12:34:38 sikertelen regisztráció (PIN, feltételek), 12:34:57 sikeres, 12:39:51 POST /fiok/torles → a szülő 5 perc után TÖRÖLTE a fiókját. A mérés jó volt. – KÉSZ: 12-02
   - [ ] KÉSŐBB (Sándor: „írd fel, jó lesz később”): admin nézet „A regisztrálók útja” – névtelenül (napi kód, név/e-mail/IP nélkül): honnan jött, melyik próbalecke, meddig jutott, regisztrációs hibák, első óra, fióktörlés. A 12-02-i törlő útja is benne lesz (396 napig őrizzük).
   - [-] ELVETVE: „Miért törlöd?” kérdőív (Sándor: senki nem tölti ki).
   - [x] Luna-teszt „A” (12-02, 16 óra/oldal): HU 12 biztos (0,75/óra; mini 8 órán 1,0/óra), válaszidő 8,0 mp (mini 5,7!), 3 gépi „nincs kérdés”; ES 16 biztos (1,0/óra; mini 1,5/óra), 5,1 mp, 6 gépi (5 „nincs kérdés”, 1 önjavítás). Luna-jellegzetes hibák: kérdés nélkül zár, megígér valamit és nem mutatja meg („cuatro mensajes”), helyes választ rossznak mond (HU német), technikai szemét („the>no code `en`”). Ár/óra 0,019 / 0,013 $. DÖNTÉS: főoldalon egyelőre marad a gpt-5.4-mini. – 12-02
   - [x] Feladat kiszélesedik / középre ugrik válasz után (Sándor: szamangol, kisfiú-testrész; próba ÉS főoldal): a visszajelzés szövege tolta szét a dobozt. Javítás: .dm .visszajelzes{width:0;min-width:100%} – KÉSZ: 12-02, fix331 (a 11-30-i változatban is így viselkedett, nem a mai módosítás okozta). A testrész-feladatot Sándor nézze meg.
   - [x] Lumi a BELÉPÉS oldalon: a kisfiú átlátszó képén „a levegőben” állt → a kép nem felület; a Lumi helye a zöld sáv alsó csíkja a tábla mellett jobbra (data-lumi-hely, csak 820 px fölött), gépeléskor nem ugrik a mezőkre. Sándor a próbán jónak látta. – KÉSZ: 12-02, fix332
     ↳ JAVÍTÁS 12-02: a fix332 első feltöltéséből a lumi.js KIMARADT (Claude hibája: a helyi fájl visszaállt, az eredeti ment ki) – a próba a régit adta. A viselkedés-ellenőrző kiszúrta. Most a javított lumi.js van a gépen (fix332b).
   - [x] PRÓBÁN MINDEN AI-HÍVÁS ELHASALT 12-03 („Sajnos most nem tudok válaszolni”, az óra nem indul – minden tantárgy). OK: a requirements.txt-ben nem volt rögzítve a csomagverzió (openai>=1.40), a 12-03-i feltöltéskor a Railway a legújabb openai-t + httpx2 2.17-et tette fel, ami nem fogadja el a httpx.Timeout-ot. Javítás: fix334 (a kliens httpx2-t használ, ha van) + requirements: openai==3.63.0, httpx2==2.17.0 RÖGZÍTVE. A kezdő tanítás hibája eddig némán elnyelődött – fix333 óta a naplóba kerül. – KÉSZ: 12-03
   - [ ] SZABÁLY: új csomagverzió csak tudatosan (requirements.txt rögzített verziók); a főoldalra csak akkor, ha a próbán az óra elindul és a chat válaszol.
   - [ ] FEJLÉC FELVILLANÁS laptopon (Sándor 12-03: „eddig nem volt hiba”): az óra betöltésekor egy pillanatra a rossz (régi elrendezésű) fejléc látszik. Megkeresni, mi változott; az óra csak az átrendezés után jelenjen meg.
   - [ ] Feladatok, amelyek a KÖVETKEZŐ elem megjelenésekor kiszélesednek (a viselkedés-ellenőrző találta, 12-02): igazhamis (383→820 px), helyesiras (520→800), hanghely (663→706). Régi viselkedés. Javítás lehetősége: a feladat doboza ne igazodjon az aktuális kártya szövegéhez (fix szélesség). Sándor dönt.
   - [x] A képes ellenőrző spanyol órája eddig rossz címet nyitott (es_LOMLOE_...json → átirányított a tantárgyválasztóra), így a spanyol órát NEM nézte. Javítva: subject=matematicas. – 12-02
   - [ ] Leila (nem admin) órája a RÉGI felülettel jött be (nagy zöld buborék, összenyomott fejléc), az adminé az újjal. Ok: vagy a munkamenet régi felületre van kapcsolva (/regi-felulet), vagy JS-hiba miatt a program visszaesik a régire. Próba: azon a böngészőn /uj-felulet. Ha akkor is régi → konzol-hiba keresése.
   - [ ] Luna-javítás (ha Sándor kéri): gépi utóellenőrzés a tanár válaszára – ha nincs kérdés/feladat a végén, vagy ígér valamit („aquí tienes…”, „nézd meg…”) és nincs mellette feladat → a választ a gpt-5.4-mini írja újra. Utána újra tanar_teszt --ora 16 Lunával.
   - [ ] IDEGEN NYELVI KVÍZ modellje (MODELL_KVIZ_NAGY, eddig gpt-4o → fix328: gpt-5.4-mini; máshol a gpt-4o NEM fut): kviz_teszt.py kell (a tanar_teszt nem nézi a kvízt) – gpt-5.4-mini vs Luna ugyanazokkal a témákkal, gpt-5.4 ellenőrzővel.
   - [ ] SPANYOL HIRDETÉS (12-02): 22 látogató a fb_hirdetes_es linkről, 0 próbalecke (magyar: 37 → 12). Az /es/ oldal 200-at ad; megnézni a spanyol landolást (gomb, szöveg) és a hirdetést – 12-08-i elemzésnél.
   - [ ] MÉRÉS: a próbaoldal eseményei NINCSENEK kiszűrve (latogatas_rogzit nem nézi a PROBA_OLDAL-t) – ha a próba és a főoldal közös adatbázist használ, a próbán tett tesztek a főoldali számokba kerülnek. Ellenőrizni (Railway DATABASE_URL).
   - [ ] Admin: a „Hogyan olvasd” szövegben elavult egységár áll („chat modell 0,10 / 0,60 USD”, templates/admin.html ~568. sor) – a számítás valójában 0,75 / 4,50-nel megy (BE_1M/KI_1M). Szöveget javítani.
   - [ ] UX (Sándor, 12-02): a gyerek egyszer a táblán, egyszer a chatben válaszol – egységesíteni? Előbb terv, Sándor OK.
   0a. Luna-TESZT (Sándor kérte, 12-02): ugyanazokkal a tanar_teszt.py kérdésekkel gpt-6-luna + szigorúbb utasítás + automatikus számolás-ellenőrzés; ha hibát talál, gpt-5.4-mini írja újra. Mérni: hibaszám ÉS válaszidő. Ugyanebben a tesztben: kiválthatja-e a Luna a gpt-4o-mini-t (MODELL_SEGED: gyakorló feladatok, kvíz, segédhívások; abra_ellenor). Emlékeztető: 11-03 Luna 12 biztos hiba, 11-08 gpt-5.4-mini 10 – közel azonos.
   0b. Mobil regisztráció: a „Mit kapsz?” doboz a regisztráció ALATT van – javaslat: egy rövid sor az űrlap fölé (120 perc ingyen · bankkártya nem kell), a doboz marad alul. Előbb kép, Sándor OK.
   0c. Kabala mérete igazodjon az ablak magasságához (laptopon görgetés nélkül is látsszon) – csak Sándor OK-jával.
- [x] Kabala eltűnt a Feladat-próba doboz miatt → a tesztdoboz nem számít takarásnak, takarás előtt kicsinyedik (80/65/50%) – KÉSZ: 12-02, fix327
1. Óratervek: 8. o. matek további 5 + fizika 5 témakör (Sándor OK-ra).
2. A tanító hangneme a korosztályhoz (7–8. o. ne gügyögjön) – a promptban is.
3. Új feladattípusok 7–8. osztályra (koordináta-rendszer, grafikon, arányossági táblázat).
4. Hangmód: közbeszólás – előbb terv, csak Sándor OK-jával.
5. Látogatottság-mérés pontosítása (gépek kiszűrése, naptár az admin oldalon).
6. Lumi: GYIK-nál nem jön ki / rácsúszik a címkére – Lumi-kör, Sándor OK-jával.
**Szabály:** MINDEN feltöltés előtt képes ellenőrző (eszkozok/kepes_ellenor.py) ÉS viselkedés-ellenőrző (eszkozok/viselkedes_ellenor.py, 12-02: nem admin lecke HU+ES, Lumi kijelentkezve, feladat kattintás után, kabala), utána git parancs. A helyi tesztkörnyezet újraépítése: eszkozok/ellenorzo_kornyezet/OLVASS_EL.md.
**Állapot 12-01:** 435 nyitott sor volt a listában, sok már elavult; a legutóbbiakat lezártam, a régieket fokozatosan.
**Jelölés (Sándor kérése):** a kész sort NEM töröljük, hanem kipipáljuk dátummal: „- [x] … – KÉSZ: ÉÉ-HH, fixNNN”. Ha a hiba visszajön, így látszik, mikor lett jó és mi változott azóta.

# TutorIA — nyitott teendők

Ez a fájl azért van, hogy semmi ne egy beszélgetés emlékezetén múljon.
Ha egy tétel elkészült, húzd át vagy töröld. Ha újat találsz, írd ide.

Utolsó frissítés: 2026-11-06

---

## TANÍTÓ FEJLESZTÉSE (2026-11-08)
- [ ] fix87: öt szabály a tanítónak (leragadás max. 2 azonos feladat, mindig kérdéssel zár,
      a válasz ne álljon a kérdés előtt, eszközre csak <FELADAT>-tal hivatkozik – a csoport és a
      robot felület MEGVAN, csak nem használta –, helyesírás). Kapcsoló: TANAR_JAVITAS
      (próbaoldalon magától be, élesen csak TANAR_JAVITAS=1). Mérés: tanar_teszt.py
      TANAR_JAVITAS=1-gyel, összevetés a 11-03-i jelentéssel (ugyanaz a véletlen sorrend, seed).
      Ha jobb: Railway főoldal TANAR_JAVITAS=1.
- [ ] fix87 MÉRÉS (11-08, gpt-5.4-mini, TANAR_JAVITAS=1): biztos hiba 12 → 9; nincs kérdés 8 → 1;
      leragadás (biztos) 7 → 0; ígért-de-hiányzó 2 → 0; DE „kérdésben a válasz” 2 → 3 és
      magyartalan 1 → 3. VIGYÁZAT: a 11-03-i mérés gpt-6-luna-val ment, ez gpt-5.4-mini-vel
      (az éles modell) – nem teljesen összevethető. fix88: a 3. és 5. szabály erősítve.
      Teszt ára gpt-5.4-mini-vel kb. 0,95 $ / futás (nem 0,12).
- [x] MÉRÉS ÖSSZEVETVE (11-08, mind gpt-5.4-mini): szabály nélkül 10, szabállyal 9, erősítettel 11
      biztos hiba → a prompt-szabályok nem segítettek mérhetően; a leragadás/hiányzó kérdés a
      luna modell hibája volt. fix89: TANAR_JAVITAS a próbaoldalon is KI (csak =1-gyel él).
      fix89: gépi „a → az” javítás magánhangzó előtt (_a_az_javit) – csak HU tanterv, nem idegen
      nyelvi és nem magyar órán, idézőjelek/FELADAT/jelölők belsejét nem érinti, számot nem.
      Következő tanító-fejlesztés: konkrét, gépileg ellenőrizhető hibák (mint az a/az), és a
      tanar_teszt nagyobb mintán (--ora 16), több futás átlagával.
- [ ] OKOS TANÍTÓ (Sándor víziója, 2026-11-08): minden gyereket a képességei szerint, türelmesen,
      empatikusan; a lecke sorrendje és a tanítás marad, csak a tempó/nehézség/forma igazodik.
      ✔ 1. lépés (fix90, TANAR_TEMPO – próbán magától be, élesen =1): 3/6/9 jó válasz után „ez megy,
        lépj tovább/nehezebbre”; unalom-jelekre („unom”, „vicces”, „fáradt”, „mindegy”) rövidebb,
        játékosabb feladat. Napló: [TANIT] jo_sor/unalom.
      ✔ 2. lépés (fix90): naponta az első üzenetnél leckénként 1–2 rövid ismétlő kérdés, utána
        ugyanott folytatja (napló: [ISMETLES]).
      [ ] 3. Tanulói profil (emlékezet): óra végén pár sor erősségről/gyengeségről, következő órán
        a prompt elejére; melyik feladatforma megy jobban (írós/kattintós).
      [ ] 4. Választható osztályzáró teszt (szülő kéri) → jelentés, szintlépés javaslata (a szülő dönt).
      [ ] tanar_teszt.py: többféle gyerek (gyors, lassú/hibázó, unatkozó) – így mérhető az igazodás.
      [ ] ESZKÖZÖK AZ OKOS TANÍTÓ KEZÉBEN (Sándor kérte felírni, 2026-11-08) – nem külön funkciók,
          a tanító akkor veszi elő, amikor látja, hogy kell; a leckét nem írják felül:
          • „Tanítsd meg te!” – a lecke végén a gyerek magyarázza el, amit tanult (ettől rögzül).
          • Hibavadász – ha a gyerek már nagyon érti, a tanító szándékosan hibázik, ő keresi meg.
          • Saját világ – a szöveges feladatokban a gyerek kedvenc állata/játéka (a szülő adja meg).
          • Villámkvíz a lecke végén – 5 gyors kérdés, pontszámmal.
          • Otthoni küldetés – „Mérd meg az asztalt, és írd be, hány centi!”
      [ ] Facebook-posztok kész (kinézet képek/facebook/posztok, 4 db, utm_source=fb_poszt).
      [ ] Reklámvideó: video_kanape.py (kep → video), utána Claude összerakja (15 mp).
- [ ] FEJLESZTÉSI LISTA (Sándor kérte felírni, 2026-11-08):
      • Tanító folyamatos fejlesztése: tanar_teszt → javítás → újramérés (mindig ugyanazzal
        a modellel, TANAR_JAVITAS=0 és =1 összevetve).
      • Hetente új feladattípusok, MINDKÉT oldalra (HU+ES), Feladat-próba keresőnévvel.
      • Témazáró-felkészítő: tantárgy + témakörök + dátum → felmérés → gyakorlás a módszerrel
        → próbadolgozat; később füzetfotó-feltöltés (adatvédelmi kiegészítés + feldolgozás
        utáni törlés kell).
      • Házifeladat-segítő (külön menü, később).
      • Napi 10 perces „küldetés” sorozattal (széria, mint Duolingo).
      • Új reklámvideó (lent) + heti 2–3 Facebook-poszt (szöveg + kép).
      • Spanyol oldal teljes átnézése (Claude), utána spanyol anyanyelvű szülő olvassa át.
      • Statisztika: robot-gyanús látogatók KÜLÖN soron (nem kiszűrve, csak látni).
      • Visszajelzés: szülői FB-csoportban 5 család egy hónap ingyen, cserébe vélemény.
      • Elutasítva (Sándor): főoldal átalakítása, demo-oldal hirdetésre.
- [ ] Új reklámvideó: a gyerek egyedül tanul, a szülő a kanapén megkapja: „Leila ma 15 percet
      tanult” (mozgáshoz Gemini/Veo kell, kevés kredit – egy jelenet).

## 🆕 2026-11-09 – NYITÓ FELADAT + FELADAT-TIPP (próbán BE, élesen KI)
- [ ] HIBA (éles, 8. o. matek „A függvény fogalmának előkészítése”): a nyitó táblaszöveg
      „nézd meg, melyik szám jön ki a gépből!” – és nem jött feladat. OK: a lecke nyitó
      szövegéből a <FELADAT>-ot a tisztítás kidobta, és nem mentettük. Javítva (app.py
      _nyito_feladat). Kapcsoló: NYITO_FELADAT (próbán magától BE; élesen Railway =1; 0 = ki).
- [ ] FELADAT-TIPP: ha a táblán függvénygép (fgep) van, a tanító megkapja a kipróbált
      segítési lépéseket (0-t, 1-et bedobni / két szomszédos szám → szorzó, aztán a
      hozzáadott szám), és nem kérdezi, hogy „melyik szám a szabály”. Kapcsoló: FELADAT_TIPP
      (próbán BE; élesen =1). Feladat-próba: „fgep”, spanyol oldalon is működik.
- [ ] Próbán ellenőrizni (Sándor), utána: git push origin proba:main + Railway
      NYITO_FELADAT=1 és FELADAT_TIPP=1.
- [ ] OKOSÍTÁS – KÖVETKEZŐ LÉPÉS: minden interaktív feladathoz ugyanilyen kézzel írt
      „ha elakad” tipp (venn, carroll, lift, recept, villam, szamolo…), egyesével, mindkét
      oldalra. Sándor: a magyarázat segítségkérésre nem elég egyértelmű (általános, régi
      példával magyaráz) – ez a lépés pont erre megy.
- [ ] Több interaktív feladat kell (Sándor, 2026-11-09) – lásd ESZKÖZÖK lista.
- [ ] 2026-11-09 este, Sándor próbája után (fix94, mind próbán BE, élesen KI):
      (1) ÁLFELMÉRÉS: új tantárgynál (szint 0, nem a szintfelmérő gombbal) a prompt „5 kérdéses
          szintfelmérőt + kész a felmérés” kért EGY üzenetben → a tanító kitalálta („Jöjjön az öt
          felmérőállítás… Elkészült a felmérés”), a gyerek semmit nem látott. Most: nincs felmérés
          a chatben, rögtön tanít, első válasznál <LEVEL:1>, pont nem jár érte. A gombos
          szintfelmérő a régi. Kapcsoló: NYITO_FELADAT.
      (2) Függvénygép szövegből: ha a tanító gépet ígér jelölő nélkül (5–8. o. matek), mi
          rakjuk ki (új szabállyal). Kapcsoló: NYITO_FELADAT.
      (3) „</assistant>final” a szöveg végén → kiszűrve (mindig).
      (4) KÉRDÉS-LEKTOR: a tanító utolsó kérdését kis modell nyelvtanilag javítja (pl. „Melyik
          adatot mutatja a csapadékot”). Csak magyar oldal, nem magyar/idegen nyelv órán.
          Kapcsoló: KERDES_LEKTOR (élesen =1). A lecke NYITÓ szövegén még nem fut.
      (5) Felsős választós feladat: a jó válasznál eltűnt a betű (zöld a zöldön) → fehér.
      (6) Railway naplóban keresni: [FELADAT-HIANY] – hol ígér feladatot a tanító, ami nem jön.
- [ ] ‼️ KÖVETKEZŐ (Sándor: „ezt csináljuk meg”): nehéz fogalmakhoz (exoterm, katalizátor)
      életszerű, pontos kép a táblára. TABLA_KEPEK kapcsoló van, de ki van kapcsolva (költség) –
      megnézni, mit tud, mennyibe kerül, mindkét oldalra.
- [x] fix95 (2026-11-09): a próbaoldal lecke-oldala 500-as hibát adott – Claude hibája: az új
      _nyito_feladat függvény a child_chat útvonal-jelölői (@app.route, @login_required) közé
      került. Javítva; az útvonal-térkép ellenőrizve (94 útvonal, mind a régi függvényen).
- [x] fix96: a KÉRDÉS-LEKTOR a spanyol oldalon is fut (nem spanyol nyelv órán, nem idegen nyelven).
- [ ] VIDEÓ (tutoria_reel_este.mp4, 2026-11-09) – Sándor javításai:
      (1) a kislány mellett ne gőzölögjön semmi; (2) az anyuka könyvet olvas, teával, a telefon
      felvillan → leteszi a könyvet, felveszi a telefont, mosolyog (a bögre végig a kezében) –
      video_kanape.py átírva: kep --emberek --ujra, aztán video --emberek. Az értesítés a
      telefon felvillanásához igazítva kerül rá.
      (3) a képernyős rész („számgép”, zavaros szöveg) helyett egyszerű, érthető lecke kell –
      Sándor küld képernyőképet (pl. 3–4. o. matek, interaktív feladattal).
- [ ] TANÍTÓ: a függvénygépet „számgépnek” nevezte, és zavarosan magyarázott (2 lépés egy
      mondatban). A tanító ne találjon ki szavakat: „függvénygép” / „gép”.
- [ ] Your Europe Advice: a hosszú szöveg túllépte a karakterkorlátot → rövid változat:
      jogi/yea_rovid.txt (1560 karakter, az autónomo kérdés kimaradt: az a gestoríáé).
      ✔ ELKÜLDVE 2026-11-09 (Sándor). Válasz kb. 1 héten belül az info@tutoriacademia.com
      címre. [ ] Válasz után: ÁSZF, adatvédelem, csomagoldal frissítése. [ ] Gestoríának a
      spanyol levél (jogi/jogi_kerdesek_2026-11-09.txt) még nincs elküldve.
- [ ] VIDEÓ v2 ROSSZ: az új jelenetben két bögre van az anyuka kezében (Claude átnézte, de nem
      vette észre). Sándor: a RÉGI, mobilozós kép a jó (konyha, minden) – azt kell javítani.
      v3: python video_kanape.py javit (a régi képet javítja: könyv, telefon mellette, gőz nincs
      a konyhában) → Claude MEGNÉZI → csak utána video --v3. Videónál Claude képkockánként
      ellenőrzi a kezeket/bögrét, mielőtt összerakja. (Eddig ~4 € ment el a videókra.)
      ✔ kanape_jelenet_v3.png kész és Claude átnézte (1 bögre, könyv, telefon a kanapén, a
      konyhában fedő a lábason, nincs gőz). A videó-prompt bal/jobb kéz nélkül (fix100).
- [x] HIRDETÉS LEÁLLÍTVA (Sándor, 2026-11-09): nem hozott regisztrációt, fogyott a pénz.
      Végleges adat (11.04–11.09, latogatottsag_2026-11-09_1936.json): 834 látogató, ebből 399
      a hirdetésből; 129 jutott a regisztrációs oldalra (99 a hirdetésből), 2 regisztrált
      (11.06 és 11.09; 1 a hirdetésből). A főoldalon a medián idő 6 mp, csak 32 görgetett.
- [x] VIDEÓ v3 KÉSZ (tutoria_reel_este_v3.mp4, 18 mp) – képkockánként ellenőrizve (1 bögre,
      nincs gőz a konyhában). Mehet Facebook-posztba (nem hirdetésbe).
      v4: Sándornak nem tetszett → a v3 a VÉGLEGES (tutoria_reel_este_v3.mp4).
      (Az összerakás ingyenes, csak a „video” parancs fogyaszt Gemini-pénzt.)
- [ ] fix102 (próbán ellenőrizni): (1) a lecke nyitó szövegében a feladat UTÁN írt szöveg
      kimarad („Ügyes voltál, ha ezek ismerősek voltak” – előre dicsért), és a tanító utasítást
      kap, hogy a feladat legyen a végén (NYITO_FELADAT). (2) választós feladatnál a jó
      válasz betűje helyén ✓ jelenik meg.
- [ ] Próbaoldal-ellenőrzés (Sándor, 11.09): a függvénygép megjelent ✔, a jó válasz betűje
      látszik ✔. A halmazok-lecke nyitásánál még álbemelegítés volt (fix102 javítja).
- [ ] Apróság: a tanító „A háztartási lámpákat így kapcsolják be” – helyesen „így kötik be”.
- [ ] fix103: (1) A ✓/konfetti/„Szuper” NEM jött, mert a pótolt választós kérdésnél (a tanár nem
      írt lehetőségeket, a program pótolta) a helyes válasz elveszett a keverésnél → most megmarad
      (POTLAS_JO, próbán BE). (2) Rossz válasz: piros keret; a felsős sötét lapon a „Ez nem jó…”
      szöveg eddig olvashatatlan volt → világos piros.
- [ ] fix104: kategóriába sorolós kérdésnél (pl. fizikai vagy kémiai változás) a tanító a
      csoport-felületet kapja ajánlásként 4–8 példával egy kérdés helyett (FELADAT_TIPP).
      A halmazállapot-felület (allapot, „vízforralás”) a kémián is elérhető, csak a tanító
      nem választotta – az a melegítést/hűtést mutatja, nem a fizikai/kémiai szétválogatást.
- [ ] fix105: (1) CSOPORT: egyetlen 24 betűnél hosszabb kártya az egész feladatot eldobta (ezért
      nem jött a „Válogasd szét…” feladat) → kártya 36 betűig, a túl hosszú kimarad, a feladat
      marad. (2) Ha a tanító szétválogatást ígér, de nem rakja ki → a program pótolja (kis modell,
      FELADAT_TIPP). A ✓ a böngészőben tesztelve működik – a próbaoldalon újra megnézni.
- [ ] FŐOLDALRA (main) MÉG NEM MENT (2026-11-10): minden a „Tanító: öt szabály” committól
      („Csomagok: percek az órák mellett” a main utolsó commitja). Kapcsoló nélkül élesbe megy:
      a/az javítás, „</assistant>final” szűrés, lecke-oldal 500 javítás, ✓ és piros keret,
      olvasható „Ez nem jó”, betűszín, csoport-kártya 36 betű, nyitó-üzenet utasítás, új
      elfogyott-levél, megújítási levél javítás. KAPCSOLÓVAL (élesen Railway =1 kell):
      NYITO_FELADAT, FELADAT_TIPP, POTLAS_JO, KERDES_LEKTOR, TANAR_TEMPO (TANAR_JAVITAS marad KI).
- [ ] ÁREMELÉS (Sándor kérdése, 2026-11-10): futó bérletnél az új ár csak ELŐZETES értesítés
      után (kb. 30 nappal előtte, e-mailben), a következő megújulástól érvényes, és a szülő
      addig díjmentesen lemondhatja. Ezt az ÁSZF-be be kell írni (most nincs benne), és a
      gestoríával/jogásszal megerősíteni. A megújítási levélben mindig a valódi levonás összege.
- [ ] FŐOLDAL-VIDEÓ (fix110): az 1. terv (kisfiú helyére) Sándornak nem tetszett. 2. terv: külön
      szakasz a „Mi a TutorIA?” alatt („Este 7. Te pihensz, ő tanul.” + 3 pont), static/video/.
      Próbaoldalon megnézni, utána élesre. SPANYOL oldalon NEM jelenik meg (magyar feliratú
      videó) – spanyol videó kell (összerakás ingyenes, spanyol lecke-képernyőkép kell hozzá).
      fix111 (Sándor próbája után): teljes képernyőn a videó nem lóg ki (object-fit: contain);
      a telefon a videó ELEJÉTŐL ott van a kanapén (sötét képernyővel, utána világít fel);
      „Heti összefoglaló” helyett „TutorIAcademia · Jelentés – Lili ma 2 leckét végzett el”,
      „E-mailben is látod” (nem csak hetente); háttérrajzok + zöld kör a szakaszban.
      2. lépés: „Nézz bele egy leckébe – regisztráció nélkül” gomb + mintalecke.
- [ ] STRIPE: a megújítási levélben a csomag NEVE és ÁRA most a csomagok.py listaárából jön –
      ha valaki régebbi (más) áron fizet, a levélbe a Stripe-előfizetés valódi összege kell.
- [ ] fix108: elfogyott-levélben a próba teljes kerete (120 perc) áll, nem a mért perc; a
      megújítási levélben TutorIAcademia név, „Ha folytatnád” (HU), „Si quieres seguir” (ES).
- [ ] fix107: „Elfogyott” levél új, vidám HTML formában (mint az emlékeztető): TutorIAcademia
      név, tanító-gif, egy gomb; próbánál nincs album/kártya említés; tesztidőszakban „Érdekel”
      (nem vásárlás). Próbaoldalon: Fiókom → „🧪 Elfogyott az ingyenes próba levél mintája”.
- [x] Feltöltés rendben (git log: minden commit fent van az origin/proba-n, a tanító már a
      csoport-ajánlás szerint beszélt). A régi kinézet oka: a lecke-oldal a feltöltés ELŐTT
      volt megnyitva – a tábla kinézete csak újratöltéskor (F5) frissül.
- [ ] ‼️ A fix102/fix103 chat.html változás (✓, piros keret, olvasható „Ez nem jó”) a 11.09-i
      képeken NEM látszik a próbaoldalon, pedig Sándor feltöltötte. Az app.py a gépen hibátlanul
      elindul (Claude kipróbálta). Ellenőrizni: git status / git log, és hogy a próbaoldal
      forrásában benne van-e: „a rossz válasz legyen PIROS keretes”.
- [ ] TANÍTÓ: ismeretlen szakszó magyarázat nélkül („két oldat összekeverése” – Sándor nem
      tudta, mi az oldat). Új szakszót mindig egy hétköznapi példával kell bevezetni.
- [ ] MINTALECKE regisztráció nélkül + VIDEÓ a főoldal tetején – Sándor: „nagyon profin,
      hiba nélkül”. Élesítés előtt képernyőképek, próbaoldal.
- [ ] ‼️ RENDSZERES HIBAKERESÉS (Sándor: „rengeteg a hiba, évekig javíthatnánk egyenként”):
      admin oldal, ami MINDEN elveszett/hiányzó feladatot, lektor-javítást, ígért-de-nem-jött
      feladatot naplóz okkal együtt (FELADAT ELVESZETT, FELADAT-HIANY, LEKTOR…) → kategóriánként
      javítunk (egy javítás = sok lecke). + tanar_teszt automatikus futás erre a naplóra.
- [ ] REGISZTRÁCIÓ (11.09 adat): 834 látogató → 2 regisztráció. Főoldal: medián 6 mp, 448-ból
      32 görgetett. Regisztrációs oldal: 174 látogató, medián 6 mp. Ötletek: kipróbálás
      regisztráció nélkül (1 rövid mintalecke), videó a főoldal tetején. Ismerős családot
      Sándor nem tud megkérni.
- [ ] TANÍTÓ: a táblára csak az utolsó kérdés kerül ki – legyen önmagában érthető (Sándor nem
      értette: „Melyik a helyes szó: monokultúra vagy fajgazdagság?” – mire?). Megoldást keresni.
      Helyette: ingyenes posztok + videó; új hirdetés csak jobb anyaggal és céllal.
- [ ] Videó/poszt: a zsiráf helyett más figura (Sándor). A „Fáradt este” téma jó →
      python video_kanape.py kep → kanape_jelenet.png legyen az 1. poszt képe is (poszt1.png
      helyett), utána python video_kanape.py video.

## 🔒 BIZTONSÁGI ÁTNÉZÉS (2026-11-10, fix113) – kapcsoló nélkül, azonnal él
JAVÍTVA:
- [x] ‼️ Üzemeltetői jog: az info@tutoriacademia.com (KAPCSOLAT_EMAIL) is admin volt, és a
      regisztráció nem kér e-mail-megerősítést → aki elsőként regisztrál vele, látta volna az összes
      család adatát és letölthette volna az adatbázist. Most: admin csak a két saját cím +
      ADMIN_EMAILEK; admin címmel nem lehet regisztrálni.
- [x] Próbálkozás-korlát kijátszható volt (a hamisítható X-Forwarded-For első elemét nézte) →
      valódi IP (Railway utolsó elem / Cloudflare CF-Connecting-IP). + fiókonként 10 rossz
      jelszó / 15 perc, bárhonnan.
- [x] Idegen gyerek adatai: /api/learning/early-placement/start (más gyerek szintjét nullázhatta),
      /api/learning/today, /weekly, és a hang-keret (más gyerek keretével lehetett hangot kérni)
      → csak a saját gyerek.
- [x] /test-openai bárki számára hívható volt (pénz + belső hibaüzenet) → csak üzemeltető.
- [x] Feltöltés-méret korlát nem volt → 20 MB.
- [x] Sándor kérése: üzemeltetői belépés ÚJ ESZKÖZRŐL → e-mail (idő, IP, ország, böngésző);
      rossz ADMIN_KOD → e-mail.
- [x] ADMIN_KOD (második kulcs): Railway változó; ha be van állítva, az admin oldalakhoz a jelszó
      mellé ez is kell (12 óráig érvényes). [ ] Sándor beállítja mindkét szolgáltatáson.
RENDBEN VOLT: jelszavak hash-elve; szülő csak saját gyereket éri el (get_child_by_id szülőre szűr);
admin oldalak mind ellenőrzöttek; mentés-letöltés névellenőrzéssel; süti HttpOnly+Secure+Lax;
SECRET_KEY figyelmeztetés; nincs kód-ba írt kulcs; /teszt/* csak próbaoldalon.
MÉG HÁTRA (később):
- [ ] Jelszó minimum 6 → 8 karakter (fordítás + register/reset sablon).
- [x] Sándor ellenőrizte a próbaoldalon (11.10): belépés, tanulás, hang, gyerekváltás, admin – jó.
- [ ] TANÍTÓ (angol, „My name is”): „Nem kell a saját nevedet megírnod” – fölösleges, zavaró
      mondat (a személyes-adat szabályt túl óvatosan alkalmazza). Megfigyelni, ismétlődik-e.
- [ ] Hirdetéshez/poszthoz a JAVÍTOTT videó: kinézet képek/facebook/hirdetes/tutoria_reel_este_v6.mp4
      (a v3-ban a telefon hirtelen jelent meg).
- [ ] E-mail-megerősítés regisztrációkor (a fizetés bekötése előtt).
- [ ] A próbálkozás-korlát munkásonként (4 gunicorn) számol → adatbázisba tenni.
- [ ] CSRF-token az űrlapokra (most a SameSite=Lax süti véd).
- [ ] AUTOMATIKUS AI-KÓDELLENŐRZÉS (fix115, Sándor: „most csináljuk”): .github/workflows/
      biztonsagi_ellenorzes.yml + eszkozok/biztonsagi_ellenorzes.py. Minden proba-push után a
      változást egy AI átnézi; komoly hibánál GitHub Issue → e-mail. Becslés: 1–3 cent/push.
      [ ] Sándor: GitHub → repo → Settings → Secrets and variables → Actions → New repository
      secret: OPENAI_API_KEY. Első futás után megnézni az Actions fülön.
- [ ] E-MAIL-MEGERŐSÍTÉS – KEMÉNY (fix116, Sándor döntése): regisztráció után levél gombbal (3 napig
      érvényes), belépni csak megerősítés után lehet; új levél kérhető; ugyanazzal a címmel újra
      regisztrálva a meg nem erősített fiók felülíródik (elgépelés / idegen regisztráció ellen);
      jelszó-visszaállítás e-mailből is megerősít; meg nem erősített címre emlékeztető nem megy.
      RÉGI fiókokat nem érinti. Kapcsoló: EMAIL_MEGEROSITES (próbán BE, élesen Railway =1).
      Teszt: vigh.sandor81+teszt1@gmail.com (ugyanabba a postafiókba érkezik).
      Mérés: a látogatottságban „megerositette” esemény – figyelni, hány regisztráló erősít meg.
- [ ] ÖTLET később: Google-belépés (egy kattintás, nem kell megerősítés).
- [ ] TTS: az angol leckében a „használt angol mondatot” MAGYAR szövegben az „angol” szót (?) az angol
      hang mondta – Sándor üzenete félbeszakadt, pontosítani.
- [x] Biztonsági riasztás (új eszköz, rossz ADMIN_KOD) az info@tutoriacademia.com címre megy (fix118);
      másik cím: RIASZTAS_EMAIL változó. Sándor: ellenőrizni, hogy az info@ leveleit olvassa.
- [x] GitHub OPENAI_API_KEY beállítva (Sándor, 11.10). [ ] A .github/workflows másolás + push.
- [ ] Gmail-szűrő a GitHub biztonsági leveleire (notifications@github.com, „Biztonsági ellenőrzés”)
      → csillag + címke – később, ha sok a levél.
- [x] Szülői jelentés-levél új kinézetben (fix119, level.py): TutorIAcademia fejléc, számdobozok,
      tantárgyi csíkok – zsiráf nélkül.
- [ ] KÖVETKEZŐ (Sándor kérte): mintalecke regisztráció nélkül; képek a nehéz fogalmakhoz.
- [ ] MINTALECKE – terv (fix121, mintalecke_terv2.png, fooldal_gomb_terv.png): főoldalon a „Hogyan
      működik?” helyén „▶ Nézz bele egy leckébe” gomb; évfolyamonként KÜLÖN (1–8, nem párosítva), és
      NEM mindig matek: 1. betűk (magyar), 2. összeadás, 3. évszakok (környezet), 4. szorzás,
      5. szófajok (magyar), 6. törtek, 7. halmazállapot (kémia), 8. függvénygép. Előre megírt
      szöveg (nincs AI-költség), valódi interaktív feladatok, a végén „Regisztrálok” gomb.
      Spanyol oldal: 1–6. Kérdés szövege: „Szerinted hány alma van összesen?”. Jóváhagyásra vár.
- [x] Blog link a láblécben (csak a magyar oldalon; a blog magyar) – fix121.
- [ ] FŐOLDAL DÖNTÉS (Sándor, 11.11): az „1. kép” változat – középen álló csempés kártya (2 oszlop,
      1–8. osztály), a buborék és az ABC kockák MARADNAK, a felső „AI-tanár · …” címke VÁLTOZATLAN, a
      keretes AI-sor NEM kell. Terv: outputs/fix122/index_csempe_abc_terv.html. Megépíteni a
      mintaleckékkel együtt, próbaoldalon.
- [x] MINTALECKE + CSEMPÉK megépítve (fix124): /minta (évfolyam-választó), /minta/<n> (3 lépés, előre megírt,
      AI nélkül), mintalecke.py (HU 1–8, ES 1–6, évfolyamonként más tárgy). Főoldal: középen csempés kártya
      (buborék + ABC marad). Kapcsoló: MINTALECKE (próbán BE, élesen Railway =1; 0 = régi főoldal).
      Mérés: látogatottság „#minta_hu_N”, „#minta_vege” események. [ ] Sándor: próbán végignézni mind a 8-at.
- [x] fix127 (11.11): főoldali kártya 1250–1499 px széles ablakban is 45 px-szel balrább (Sándor 150%-os
      nagyítással ezt látja); telefonos nézet nem változott.
- [x] fix128 (11.11): főoldal fejléce is a lebegő világos kapszula (mint a többi oldalon), gépen és telefonon;
      a telefonos lenyíló menü csempéi változatlanok. (A zöld 10.06 óta volt – a 11.06-i változat is zöld.)
      Visszaállítás: index.html „fix128” blokk törlése.
- [x] fix129 (11.11): mintalecke – almák tányéronként 2×2 rácsban (laptopon kicsúsztak a körből);
      béka (5. o. ige, HU+ES) és fazék (7. o. forrás) emoji helyett saját rajz: static/img/minta/*.svg
      („img:nev” a mintalecke.py-ban). Főoldali fejléc gépen fehérebb + keret (telefon változatlan).
- [x] fix130 (11.11): béka újrarajzolva (szemből, ugrál), fazék mozog (buborék, gőz, láng) – SVG-n belüli
      CSS-animáció, „kevesebb mozgás” beállításnál áll. Mintalecke kártyáján halvány konfetti háttér.
- [x] fix131 (11.11): főoldali fejléc – Sándor a C-t választotta (fehér + színes csík alul), csak gépen.
- [x] fix131: mind a 42 mintalecke-kép saját rajz (27 SVG, static/img/minta; mozognak, ahol van értelme).
      Javítva: ES 1. o. MESA-nál szék volt → asztal. Rajzoló: eszkozok/mintalecke_rajzok.py.
- [x] fix131: TANITO_PONTOS kapcsoló (próbán BE, élesen =1): „annyit sorolj, amennyit ígérsz” + helyes/elfogadható
      választ ne minősítsen rossznak (a spanyol teszt két hibafajtája). HU + ES. Csak a beírt chatnél.
      [ ] Sándor: próbán spanyol leckével kipróbálni; élesen Railway web: TANITO_PONTOS=1.
- [ ] Spanyol tanár-teszt 11.11 (3 óra, gpt-5.4-mini): 5 apró jelzés – „hi” vs „hello” fölösleges javítás,
      „három dolog” ígéret után négy pont (ugyanaz a hibafajta, mint magyarul), 2 kissé természetellenes
      spanyol mondat. Komoly tartalmi hiba nem volt. → döntés: a tanítói szabályokat finomítsuk-e.
- [x] Mintalecke képek: mind kész (fix131).
- [x] fix132 (11.11, Sándor visszajelzése): almás tányérok felülről (a körben), 7+6 és 50+20 és 6×5 képe
      pontosan a kérdés számaival, nyúl farka javítva, 2/7+3/7 egy 7 részes csíkkal, 1/2=2/4=3/6 három körrel,
      függvénygép: bemenet → gép → kimenet (1→3, 2→5, 3→7 váltakozva). „Fent és lent” szöveg helyett
      számláló/nevező (HU + ES).
- [x] fix133 (11.11): HU 1. o. mintalecke – HAL: a betűk összekeverve (L, H, A; eddig a szó sorrendjében álltak);
      SÜN: a kérdés „Hány betűből…” (Sándor: a gyereknek betű, a tanító szövegében marad a hang).
- [x] Sándor 11.11: mintaleckék rendben → élesre (proba:main; Railway web: MINTALECKE=1, TANITO_PONTOS=1).
- [x] fix134 (11.11): ES 1. o. mintalecke – OSO: betűk összekeverve (S, A, O).
- [x] fix135 (11.11): főoldal (HU+ES) – „A tanár kérdezi” buborék gépen keskenyebb és balrább, nem lóg a kisfiúra;
      tableten (761–1180 px) elrejtve, mert a csempés kártyára lógott. Telefon nem változott.
- [x] fix135: HU 1. o. ALMA – a kérdés „betűvel”, a válaszok keverve (labda, mókus, autó).
- [ ] Mintaleckék: sok lépésnél az első gomb a jó válasz (8. o.-ban mindhárom) → Sándor döntsön: keverjük-e mind.
- [ ] 2FA Railway: Sándor képernyőképén látszott a beállító kód → Cancel, újrakezdés (új kód), kézi bevitel.
- [x] fix134: AJANDEK_CIMEK Railway-változó (web): vesszővel elválasztott e-mailek → bő teszt keret, „elfogyott”
      levél nélkül. Clara családjának (Sándor kérése). Visszavonás: cím törlése.
- [x] fix134: kartya_muhely_es.html – spanyol kártyaműhely a 26 ES kártyával (kartyak_es.py), spanyol kártyaszövegek.
- [x] fix137–138 (11.11): kártyák helye – az 1. album marad: static/kartyak/hu/ és static/kartyak/es/
      (Sándor így akarja, semmit nem kell áthelyezni). Generált képek: kartya_kepek_uj/<oldal>/album1/.
      Új albumnál: kartyak.py ALBUM = "album2" → static/kartyak/<oldal>/album2/.
- [ ] Spanyol kártyák: 2 kész és bent (Ramón y Cajal, Mutis – static/kartyak/es). A többi 24:
      python kartya_kesz.py --es (kb. 6 cent/db) → kartya_kepek_uj/es/album1; keret a kartya_muhely_es.html-ben;
      minden fájl: static/kartyak/es/. Végül: spanyol album/tasakbontás a próbán.
- [x] fix138: Coubertin prompt – „olympic charter” helyett kézzel írt charta + „No Olympic rings, no logos”
      (az olimpiai karikák védjegy).
- [ ] ‼️ FELTÖLTÉSRE VÁR (Sándor 11.11 este: még NEM futott le, a kártyagenerálás miatt):
      (1) fejléc: git add static/css/style.css → proba → main;
      (2) kártyák: static/kartyak/es + kartyak.py kartyak_es.py kartya_kesz.py app.py TEENDOK.md.
- [ ] ‼️ SPANYOL KÉPEK – SZÜNET (Sándor 11.12: kb. 100 € ment el képekre, bevétel 0). Ne generáljunk többet, amíg nincs
      regisztráció. Az arcok hasonlósága csak valódi (közkincs) fénykép mintaként való megadásával javítható
      (kartya_kesz.py-ba bekötni, ha egyszer folytatjuk). Promptok javítva: Las Casas (borotvált, kopasz), Elcano és
      Alfonso X (nincs földgömb), Jorge Juan (paróka).
- [x] fix142: ÁSZF 6. pont (HU+ES): a kártyaképek MI-vel készült művészi illusztrációk, nem hiteles portrék; panasz
      esetén levesszük. Spanyol műhely kártyafelirata: „Ilustración creada con IA”. /admin/ (perjellel) is működik.
- [ ] Pinterest-kampány fut (11.11-ig 9,89 €, 97 kattintás, 0 regisztráció) → link a mintaleckére vagy szüneteltetés.
- [x] Látogatottság (11.12, 4 letöltés összevetve): a számok következetesek (a lezárt napok nem változnak).
- [ ] ‼️ FŐ SZIVÁRGÁS: 30 nap alatt 1123 látogató → 157 jutott el a regisztrációs oldalra → csak 2 küldte be.
      A regisztrációs oldal a gond (facebook: 100 a reg. oldalon, 1 regisztrált). Főoldalon a medián idő 5 mp.
      → Regisztráció egyszerűsítése (kevesebb mező, PIN később?) – Sándorral egyeztetni, mielőtt hozzányúlunk.
- [x] fix144 (11.12): főoldali „Kipróbálom ingyen” → mintalecke (/minta), alatta „Ingyenes, semmit nem kell megadni.
      Ha tetszik: 120 perc ingyen, bankkártya nélkül.” (HU+ES, csak MINTALECKE kapcsolóval). Regisztrációs űrlap marad
      (Sándor: két jelszó és PIN kell; a „120 perc ingyen” már ott van).
- [ ] Interaktív feladatok (Sándor 11.12): ~120 típus már van. Hiányok (javaslat, Sándor választ): kémiai egyenlet
      rendezése (7–8.), szövegértés kiemeléssel (minden évf., HU+ES), diktálás/dictado (helyesírás hanggal), tangram /
      alakzat-kirakó (1–4.), növény/sejt részeinek feliratozása (3–6.).
      Sándor 11.12: sorban mind; először 2) szövegértés, aztán 1) kémiai egyenlet. Szövegértés vázlat kész (válasz →
      bizonyító mondat kijelölése, HU+ES) – jóváhagyásra vár, utána bekötés a tanítóba („szovegertes” típus).
- [x] fix147 (11.12): mintalecke vége – B+C ötvözve: lépések (✓ Mintalecke · 2 Fiók · 3 Első igazi óra) +
      lila „🎁 120 tanulási perc ajándékba … Kérem →” gomb (HU+ES), a külön „Bankkártya nem kell” sor törölve.
- [x] fix146 (11.12): SPANYOL ALBUM – album.html eddig magyar tantárgylistával csoportosított, ezért a spanyol
      album üres volt (csak borító+lista). Most a spanyol tantárgyak a kártyákból jönnek, minden felirat
      spanyolul (Álbum, Índice, Pegadas, EL DATO, HABILIDAD, SABER…). Magyar album változatlan (ellenőrizve).
- [x] fix149 (11.12): ÚJ FELADATOK a tanítóban – Sándor teszteli a próbán:
      • „szövegértés, bizonyító mondat” (szovegertes) – minden tárgy, 1–8., HU + ES; ES név: „comprensión lectora, frase-prueba”.
      • „kémiai egyenlet rendezése” (egyenlet) – kémia 7–8., csak HU; a megoldást a szerver számolja (1–9 együttható).
      Új címke: "kemia" (_dm_cimkek). Teszt helyben: Feladat-próbában mindkettő megjelenik, működik.
- [x] fix149: spanyol album képei – a fájlok évfolyamszám nélkül vannak (medio_cajal.png), ezért kartyak_es.py
      "kep" és a kártyaműhely fájlnevei is szám nélkül. Új generált képeknél: kartya_kepek_uj/es/album1/ név szám nélkül.
- [ ] Következő feladatok sorban: 3) diktálás/dictado, 4) tangram, 5) növény/sejt feliratozás.
- [x] fix150 (11.12): spanyol főoldal – spanyol kártyák (doboz, 4. lépés, kártyasor), spanyol albumborító és belső
      albumoldal (static/bemutato/*_es.jpg, es_*.jpg).
- [x] fix151 (11.12): HIBA – a spanyol leckében ÍROTT módban az AI-tájékoztató („Szia! Mesterséges intelligencia…”),
      a kabala dicsérete és pár feladat-tipp MAGYARUL jelent meg (a chat-frame mező csak hangos módban volt).
      Javítva (chat.html). Spanyol telefonos képernyőképek a főoldalra (app_*_es.jpg).
- [x] fix152 (SEO): title HU+ES a főoldalon; JSON-LD a főoldalon (EducationalOrganization + WebSite +
      SoftwareApplication); BlogPosting a /blog oldalon és a cikken. Search Console bekötve (Cloudflare),
      sitemap beküldve. Még nyitott: spanyol útvonalnevek (/es/csomagok → /es/precios),
      GYIK FAQPage csak a valódi GYIK-szövegből generálva.
- [ ] ‼️ JOGI – „Az Ön Európája” válasz (2026-11-15) alapján, a fizetés bekötése ELŐTT:
      • ÁFA: elektronikus szolgáltatás (automatizált távoktatás). Uniós határon átnyúló B2C eladás összesen
        10 000 € (áfa nélkül, naptári év) alatt: spanyol IVA; fölötte a vevő országáé (HU: magyar áfa) – OSS
        (spanyol AEAT) vagy NAV-regisztráció. Spanyol vevőnek mindig spanyol IVA. Számla minden eladásról.
      • ELÁLLÁS: a fizetésnél 3 dolog kell: (1) pipa: kéri, hogy azonnal induljon, (2) pipa: tudomásul veszi az
        elállási jog elvesztését/korlátozását, (3) visszaigazoló e-mail erről. FIGYELEM: a TutorIA inkább
        „digitális SZOLGÁLTATÁS” (előfizetés), ott elálláskor az addig használt rész arányos díja jár, a jog nem
        szűnik meg teljesen – jogász/gestoría döntsön. Új EU-szabály (2023/2673 irányelv, 2026-06-19-től):
        online szerződésnél kötelező „elállás itt” gomb – ellenőrizni.
      • GDPR korhatár: HU 16, ES 14 – nálunk a szülő hozza létre a fiókot és mindig ő járul hozzá → rendben
        (nyilvántartás frissítve 11.16).
      • Emlékeztető levél (7./21. nap): jogos érdek + LIA kész (jogi/LIA_emlekezteto_level.md); reklám NEM
        kerülhet bele.
- [ ] GEO (AI-keresők ajánlása): tényszerű, jól tagolt oldalak és blog, JSON-LD (kész), említés más oldalakon
      (iskolai/szülői fórumok, katalógusok). Később.
- [x] fix153 (spanyol blog): a magyar cikk ES változata (1.º–6.º Primaria, LOMLOE); title/meta/BlogPosting
      inLanguage "es"; lábléc Blog link ES-en is; Pruébalo gratis → /es/minta; sitemap + hreflang
      (HU ↔ ES cikk) már a KERESO_OLDALAK-ból jön.
- [ ] Szövegértés: évfolyamonként a NAT / LOMLOE olvasási szintje szerint (1–2.: 3–5 mondat; 3–4.: 1 bekezdés;
      5–6.: ismeretterjesztő szöveg; 7–8.: tantárgyi forrásszöveg, következtetés). Bekötés a tanítóba ezután.
- [ ] Spanyol kártyák: 14 kész a static/kartyak/es-ben; 8 fájlt át kell nevezni (_2, _3, (1), másolata) – parancs megadva.
      Sorolla új képén a vásznon halvány „Fig. 22” felirat.
- [ ] Spanyol képek ÚJRA átnézve (Claude, 11.11, Sándor jelezte, hogy az első átnézés felületes volt):
      ÚJRA kell 10: Goya, Sorolla, Albéniz (fix140) + Torres Quevedo (szakáll hiányzott), Peral (makett + modern
      tengeralattjáró), Las Casas (rossz szerzetesi ruha – domonkos: fehér + fekete köpeny), Elcano (távcső – akkor
      még nem volt), Lorca (rossz kéz, furcsa bábu), Ibn Firnas (szárny szoknyaként), Azarquiel (gótikus templom
      Toledóban 1087 előtt). Promptok javítva (fix141). Rendben: a többi 14 + Cajal, Mutis.
- [x] fix138: egységes fejléc GÉPEN minden oldalon (fehér kapszula + színes csík, narancs Regisztráció) –
      style.css végén; gyerek-munkamenet és telefon nem változik.
- [ ] Kártyapontok (Sándor kérdése): most a ritkasághoz kötött – ritka 300–360, nagyon ritka 400–450,
      legendás 470–480 (+ magyar gyakori 200–210). Sándor 11.11: a KÖVETKEZŐ ALBUMBAN húzzuk szét
      (pl. 150–500, a legnagyobbak a legtöbbet); az 1. album marad így.
- [ ] Hirdetés link: https://tutoriacademia.com/minta?utm_source=facebook&utm_campaign=mintalecke
      (spanyol: https://tutoriacademia.com/es/minta?utm_source=facebook&utm_campaign=muestra).
- [ ] Spanyol tanár-teszt Sándor gépén: python tanar_teszt.py --oldal es --gyors (jelentés magyarul, ~1 €).
- [x] fix128: gyerekbarát adatvédelmi összefoglaló (GDPR 12. cikk) – adatvedelem.html 8. pont, HU + ES.
- [ ] ‼️ ADMIN_KOD beállítása: Railway → web szolgáltatás → Variables → ADMIN_KOD (próbán is). Sándor.
- [ ] Mintalecke élesítése: Sándor átnézi a 8 HU leckét → Railway web: MINTALECKE=1.
      Spanyol oldal 11.11: a nyilvános oldalak és mind a 6 ES mintalecke gépi ellenőrzéssel magyar szó nélkül.
- [ ] JOGI KÉRDÉSEK – GYEREKEK (Sándor, 11.11; a gestoríának / jogásznak, a fizetés előtt):
      (1) DPIA – utánanézve: az AEPD listája szerint 2+ kritérium esetén kell; nálunk 3 (14 év alatti
          gyerek, MI, értékelés) → KÖTELEZŐ. Vázlat kész: jogi/DPIA_adatvedelmi_hatasvizsgalat_vazlat.md
          (Sándor aláírta 11.11. Kész: szűrő az OpenAI előtt [már megvolt], Railway régió [a tájékoztató
          US West-et ír], nyilvántartás frissítve 11.11, gyerekbarát összefoglaló fix128. Még: ADMIN_KOD + 2FA).
      (2) AI-rendelet III. melléklet 3(b): a szöveg szerint „oktatási és szakképző INTÉZMÉNYEKBEN” használt,
          tanulási eredményt értékelő MI magas kockázatú. Otthoni, szülő által választott gyakorlásra a
          szövegből nem következik – de ha iskolának adnánk el, az már az lehet. Jogásszal megerősíteni.
      (3) Gyerekbarát nyelvű adatvédelmi összefoglaló (GDPR 12. cikk) – rövid változat a gyereknek.
      Rendben van: szülő regisztrál + hozzájárul (GDPR 8. cikk; HU 16, ES 14 év), e-mail-megerősítés,
      a mintalecke nem gyűjt adatot. COPPA (USA) nem vonatkozik ránk.
- [ ] ‼️ TELJES JOGI ELLENŐRZŐLISTA (Sándor: „ha nem kérdezek rá, magadtól nem mondod?”): egy listában
      végigmenni GDPR, AI-rendelet, fogyasztóvédelem (EU/HU/ES), LSSI, adó, gyerekvédelem pontjain, mi kész,
      mi hiányzik – a fizetés bekötése ELŐTT.
- [x] fix126: mintalecke – felül magyarázó sáv („3 perces bemutató… a valódi leckében a tanító beszélget…”),
      a 3. csík is zöld lesz a jó válasz után; főoldal – széles képernyőn a csempés kártya kicsit balra.
- [ ] Facebook-hozzászólás (Ágnes, AI-ellenes): ne rejtsük el; udvarias, egyetértő válasz, név nélkül.
- [x] Videó „Este 7.” helyett „Hosszú nap volt.” (v7), főoldali cím: „Te pihensz, ő tanul.” (fix120).
      Hirdetéshez: kinézet képek/facebook/hirdetes/tutoria_reel_este_v7.mp4.
- [ ] ‼️ ADMIN_KOD beállítása a Railway-en (web + próba) – Sándor: ne felejtsük el.
- [ ] KÉT NYELV EGY FIÓKKAL: most egy fiók egy tantervre fizethet elő (csomag_tanterv: HU vagy ES), a
      másik oldalra fizetés után nem léphet át. Aki mindkettőt akarja: két fiók kell. Döntés a
      fizetés bekötésekor: kombinált bérlet (pl. kedvezménnyel) vagy két külön fiók.
- [ ] 11.11: Sándor nézze meg az új szülői jelentés levelet (Claude emlékeztet). Arcos: szél, lehet net nélkül.
- [ ] ‼️ KÉTLÉPCSŐS AZONOSÍTÁS (2FA) bekapcsolása: Railway, GitHub, Gmail, Cloudflare, OpenAI,
      Resend, Meta – ha ezek valamelyikét feltörik, minden kód és adat veszélyben van.

## ⚠️ SÜRGŐS – SORRENDBEN (2026-11-06, Sándor kérte a rangsort)

1. ✔ RÉSZBEN KÉSZ (fix77): a szerver is számol (database.szerver_lepes: chat üzenet és
   feladat-ellenőrzés között legfeljebb 3 perc), az elszámolt perc ennél nem lehet kevesebb.
   Hátra: élesben összevetni a böngésző és a szerver percét (admin), és ha nagy az eltérés,
   további lépéseket bekötni (teszt-válaszok, widgetek). Ismert kiskapu: aki mindig kivárja a
   3 percet, annak az a szünet nem számít – Sándor: később nézzük meg, kihasználják-e.
   (Eredeti leírás:) **Az időmérés a szerveren is** (fizetés ELŐTT kötelező). Most a böngésző méri és küldi
   a perceket → kijátszható, és vitában nincs mire hivatkozni. Terv: a szerver is számol a
   gyerek tényleges lépéseiből (chat üzenet, feladat-ellenőrzés, felolvasás), két lépés
   között legfeljebb 3 percet számítva; elszámolásnál a kettő közül a nagyobb, de soha nem
   több, mint az óra kezdete óta eltelt idő. Naplózva → panasznál megmutatható, mi történt.
2. ✔ KÉSZ (fix78): az STT is 429-et ad, ha elfogyott; hangos módból 3,5 mp után írásosra vált,
   a hangos mód gombja eltűnik. Próbaoldalon „🧪 Hangkeret: VAN/ELFOGYOTT” gomb a teszthez.
   Kiegészítés: az értesítés felső sávban jön (nem a lecke szövegének helyén), a 🔊 gombok
   a feladatok rövid hangjai (≤200 karakter, pl. „Meghallgatom”) mindig mennek.
   fix79: a 🔊 NEM tűnik el: a már felolvasott üzenet (gyorstár, ingyen) újra szól, és az
   elfogyás pillanatában soron lévő üzenet még egyszer elhangzik (session „hang_kegy”).
   Leírva: ÁSZF 7. pont (HU+ES) és a sárga sávban.
   Fizetés után a hang AZONNAL visszajön: a program minden kérésnél a szülő aktuális
   csomagját nézi (a Stripe-webhook átírja a csomagot → a következő oldalbetöltéstől él).
   (Eredeti:) **Beszédfelismerés (STT) is álljon le**, ha a hangos idő elfogyott (most csak a
   felolvasás áll le; a hangköltség kb. fele az STT).
3. ✔ NEM KELL (ellenőrizve 2026-11-06): hang.py-ban MAX_KARAKTER = MAX_KARAKTER_HANG = 3000,
   tehát a felolvasás mindkét módban ugyanannyit olvas fel – nincs rövidítés-különbség.
   (Eredeti:) **Hangos módban a teljes választ olvassa fel**: a felolvasás nem küldi a mode=voice-ot,
   ezért a szerver a rövidített változatot olvassa fel. (Hangmód – Sándor engedélyével.)
4. **Elsősök (≤7 év, csak hangos profil) az ingyenes próbában**: 30 hangos perc után nekik
   is írásban folytatódik (Sándor döntése: kivétel nincs, mert az életkort a szülő írja be).
   Mivel még nem olvasnak, a szülőnek ezt előre jelezni kell (pl. a gyerek felvételekor).
5. **Hirdetés – adat 11.06. 20:14-ig**: a regisztrációra küldő új hirdetés után a hirdetésből
   jöttek közül 37 jutott a regisztrációs oldalra (reggel még 2), de a medián idő ott 2 mp,
   és senki nem kezdte el kitölteni → továbbra is főleg véletlen/érdektelen kattintás vagy a
   Facebook előtöltése. A/B (fb_regisztracio / fb_fooldal) NEM indult el: a linkben még a
   régi utm_source=facebook_hirdetes van. Meta-ban nézni: elhelyezések, „céloldal-megtekintés”.
   (Eredeti:) **Hirdetés**: új kampány kézi elhelyezéssel (FB + IG hírfolyam/Reels), Audience Network
   nélkül, link a regisztrációra. Adat 11.04–06: a főoldalon 183 látogatóból csak 12
   görgetett egyáltalán, medián 7 mp → nagyrészt véletlen/érdektelen kattintás.
6. **ÁSZF**: fizetés előtt a teljes bérlet-szöveg ügyvéddel/gestoríával átnézetve.
7. **Elsősök szüleinek jelzés** (alacsony): a csomagoldalon már ott van „30 perc hangos,
   utána írásban” – jogilag ez elég; a gyerek felvételekor egy mondat csak kényelmi.
8. **Éves ár**: most nincs. Az első fizetős hónapok adatai után döntünk.
9. **‼️ STRIPE / PAYPAL BEKÖTÉSEKOR – NE FELEJTSD, NAGYON FONTOS (Sándor kérte, 2026-11-06):**
   - A fizetés (webhook) állítsa a szülő `csomag`, `csomag_kezdet`, `csomag_lejar` mezőjét →
     a hang és a keret a következő oldalbetöltéstől azonnal él. Lemondáskor/elmaradt fizetésnél
     csak a `csomag_lejar` kerüljön a kifizetett időszak végére (a megmaradt órák a saját
     3 hónapjukig élnek – _berlet_keret fizetett_ig).
   - Csomagváltáskor a `csomag_kezdet` újraindítása (a program a MOSTANI csomag havi keretével
     számol visszamenőleg is).
   - A hangos idő próbaoldali tesztkapcsolója (session „teszt_hang_elfogyott”) csak a
     próbaoldalon él – élesben nincs.
   - ELFELEJTETT / SIKERTELEN FIZETÉS: a bérlet havonta AUTOMATIKUSAN levonódik (az ÁSZF ezt
     írja). Ha a levonás nem sikerül (lejárt kártya stb.): a Stripe pár napig újrapróbálja, és
     mi levelet küldünk („nem sikerült a levonás – frissítsd a kártyát: link”). Ha végleg nem
     sikerül: csomag_lejar = a kifizetett időszak vége (a megmaradt órák a saját 3 hónapjukig
     élnek).
   - LEMONDÁS GOMB a Fiókom oldalon („Bérlet lemondása”, egy kattintás, megerősítés nélkül
     vagy egy „Biztos?” lépéssel) – Ley 10/2025: akadály nélkül. Stripe: cancel_at_period_end.
   - FIÓK TÖRLÉSE = AZ ELŐFIZETÉS FELMONDÁSA IS (ÁSZF 9. pont, fix85): a törlés hívja meg a Stripe
     előfizetés azonnali leállítását; a törlő oldal ELŐTTE írja ki: „Még X óra van a bérletben –
     a törléssel ezek elvesznek.”
   - ✔ ELŐKÉSZÍTVE (fix84): _megujitas_kor + _megujitas_level – 16 nappal a fordulónap előtt,
     fordulónként egyszer (parents.megujitas_ertesitve), csak ha FIZETES_ELERHETO. ÁSZF 7. pontba
     beírva (HU+ES). HÁTRA a Stripe-nál: a „MEGÚJÍTÁS LEMONDÁSA” gomb most a Fiókom oldalra
     visz → ott kell egy egykattintásos lemondás (Stripe Customer Portal vagy saját gomb),
     ami a csomag_lejar-t a fordulónapra állítja. Próbaoldalon: „🧪 Megújítási értesítő mintája”.
   - ‼️ KÖTELEZŐ ÉRTESÍTÉS MINDEN LEVONÁS ELŐTT: spanyol Ley 10/2025 (Ley de servicios de
     atención a la clientela, BOE 2025.12.27; TRLGDCU 97.1 p) módosítása): az automatikusan
     megújuló szerződésnél a megújítási díj levonása előtt LEGALÁBB 15 NAPPAL értesíteni kell,
     és le kell írni, mi történik, ha nem mondja le. A forrás nem tesz különbséget havi és éves
     között → HAVONTA, minden levonás előtt ≥15 nappal levél (pl. a 14. napon a fordulónap
     előtt 16 nappal): összeg, levonás napja, egykattintásos lemondás linkje. Lemondás:
     egyszerű, akadály nélkül (Fiókom → egy gomb). ÁSZF 7. pontba beírni. Forrás:
     dsca.gob.es „Nota informativa sobre nueva regulación de suscripciones”.
     Fizetés indulása előtt gestoríával megerősíteni.
   - Szövegek: ÁSZF 7. pont (fizetés, megújulás, lemondás, számla), Adatvédelmi tájékoztató
     5. pont (fizetési szolgáltató neve, számlázási adatok, megőrzés), adatkezelési
     nyilvántartás 5. pont kitöltése, csomagoldalon a „Tervezett ár” jelölés levétele,
     FIZETES_ELERHETO=1.
10. ✔ KÉSZ (fix81): _emlekezteto_kor – 7 nap után 1., 21 nap után (és ≥14 nappal az 1. után)
    2. levél, több nincs; újra tanulás nullázza; 90 napnál régebben tétlennek nem; leiratkozott,
    admin, elfogyott próba, lejárt bérlet: nem. Napközben, óránként egyszer (háttérszál,
    MENTES_DIR kell). Visszaállás: EMLEKEZTETO=0. Adatvédelmi tájékoztató 3. pont kiegészítve.
    fix84: a táblán felirat (HU „Várlak!”, ES „¡Te espero!”) – static/email/tanito_hu.gif és
    tanito_es.gif; a régi tanito.gif már nem kell (törölhető). Gyerek neve mező: „Keresztnév
    vagy becenév” (adattakarékosság, egyezik az adatvédelmi tájékoztatóval).
    fix83: Duolingo-szerű HTML levél (nagy zöld gomb, mozgó zsiráf-tanító GIF:
    static/email/tanito.gif ~850 KB a veo_nyito_1.mp4-ből, narancs doboz a maradék idővel),
    a tanító szól; név csak ha a szülő egy szót írt be; gyerek nélkül „Már csak egy lépés”;
    List-Unsubscribe fejléc (Gmail „Leiratkozás” gomb), egykattintásos POST is.
    fix82: új, barátságosabb szöveg (gyerek keresztneve, napok száma, „10 perc is sokat
    számít”), a próbaoldali tesztlevél linkjei a próbaoldalra mutatnak.
    Külön leiratkozás (fix81b): az emlékeztető saját linkje csak az emlékeztetőt kapcsolja ki
    (parents.emlekezteto_ki), a heti jelentés marad; Fiókom oldalon vissza-/kikapcsolható.
    A levél a csomaghoz igazodik: próbánál nincs kártya/album, a maradék ingyenes perc;
    bérletnél a maradék óra + „3 hónapig érvényes”. Próbaoldalon: „🧪 Emlékeztető levél
    küldése most nekem” gomb a Fiókom oldalon.
    (Eredeti:) **„Rég jártál itt” emlékeztető e-mail** (Sándor ötlete, 2026-11-06) – JAVASLAT: 7 nap
    tétlenség után egy levél, 21 nap után még egy, utána nincs több. Csak ha a szülő nem
    iratkozott le (a meglévő ertesites/leiratkozás rendszert használja), minden levélben
    leiratkozó link. Fizetőknek is (a kifizetett órák elvesznének). Szöveg kell az Adatvédelmi
    tájékoztatóba (cél: emlékeztető a szolgáltatás használatára; jogalap: jogos érdek,
    leiratkozható). Sándor döntésére vár.
11. **Látogatottság-letöltés**: a fájlnévben már óra-perc is van (fix80), nem írja felül egymást.


## Azonnal (a poszt már kiment, a cím publikus)

- [x] **Robot elleni védelem.** (KÉSZ – 2026-11-03 ellenőrizve: csapda-mező + időbélyeg + regisztráció 5/óra, belépés 10/10 perc, elfelejtett jelszó 5/óra.) Percenkénti korlát a regisztrációra, a
      belépésre és a chatre. Enélkül valaki robottal fiókokat gyárthat és
      égetheti a hangperceket. Ez a legsürgősebb.
- [ ] **Próba (staging) oldal.** Külön Railway service a `proba` ágról,
      SAJÁT adatbázissal. Részletes leírás: `PROBA_KORNYEZET.md`.
      Amíg nincs, minden push azonnal az éles oldalra megy.

## Leckeoldal — megtalált, még javítatlan hibák

- [ ] **Nincs feladat az "oldd meg ezt" után.** A tábla azzal zárul, hogy
      "Most figyelj jól, és oldd meg ezt!", és NEM JÖN utána semmi. Közben
      a jobb oldali doboz azt írja: "A kérdés a táblán van. Ide írd a
      választ." A gyerek tehát válaszolni köteles, de nincs mire.
      (Matek, 2026-10-03, képernyőkép Sándortól.)
      GYANÚ: a tábla szövege és a feladat külön lépésben érkezik, és a
      feladat elvész. Ott kell nézni, ahol a tábla tartalma összeáll.
- [ ] **A halmazos ábra három hibát vét egyszerre.** (2026-10-03)
      * a szilva a NAGY KÖRÖN KÍVÜL van, pedig a lecke szerint eleme a
        halmaznak — az ábra az ellenkezőjét tanítja a szövegnek;
      * az "alma" és a "körte" felirat nem tapad a saját köréhez, köztük
        egy harmadik, névtelen kör áll;
      * az ábra alján ott a MEGOLDÁS ("Az alma benne van"), közvetlenül a
        kérdés alatt, hogy "Az alma elem a gyümölcsök halmazában?".
      Ez nem stíluskérdés. Szabály kell: felirat mindig a saját alakzata
      mellé, elem mindig a halmazon BELÜLRE, és megoldás SOHA nem kerülhet
      az ábrára.

- [ ] **Választós feladatnál hiányzik a mondat.** A tanár azt írja
      „nézd meg a mondatot", de csak a két szó jelenik meg, mondat nélkül.
      Így a kérdés megválaszolhatatlan. (Nyelvóra, 2026-09-21)
- [ ] **„Még 30 perc ebből a leckéből" nem csökken.** MEGNÉZVE 2026-09-21,
      az ok tisztázva:
      * A szám = a lecke ajánlott hossza mínusz az ebben a témakörben
        eltöltött percek (`app.py`: `_hatra_perc`, a `child_chat` nézetben).
      * A tanult perceket 30 másodpercenként MENTI a program
        (`/api/learning/heartbeat`), tehát az adatbázisban HELYESEN nő.
      * A felirat viszont a Jinja sablonba van beégetve OLDALBETÖLTÉSKOR
        (`chat.html` 816-817. sor), és utána SOHA nem frissül. Ezért áll
        egy helyben, akármennyit tanul a gyerek.
      * JAVÍTÁS: a heartbeat válasza adja vissza a hátralévő percet, és a
        `.lecke-hatra` felirat frissüljön belőle. Kb. 15 perc munka.
- [ ] **Írásos módban túl sok szót kérdez egyszerre.** Egy kérdésben tíz
      szó is szerepelt. A HANGOS módra ez már meg van oldva, az írásosra
      nem. Ugyanott javítható.
- [ ] **A „Gondolkodom…" jelző kint ragad.** ELHALASZTVA, NEM MEGOLDOTT.
      Félbehagyva 2026-09-20, akkor kellett a vizsgálatot abbahagyni.
      A tanár válasza már kint van a táblán, a gyerek mégis azt látja,
      hogy a tanár gondolkodik. Amit már KIZÁRTUNK, hogy ne kelljen újra:
      * NEM elmentett üzenet, hanem tényleg a jelző. A tanári buborék
        zöld és balra igazított (`static/css/style.css` 1889. és 1903.
        sor), és a jelző ezt az osztályt viseli (`chat.html` 859. sor).
      * A frontend mindkét küldési útvonalán VAN hibakezelés, és
        mindkettő a válasz elején elrejti a jelzőt (`chat.html`: szöveges
        `sendMessage` 3217. és 3257. sor, hangos `sendVoiceChat` 3634. és
        3680. sor). Tehát ha a válasz megjön, a jelző eltűnik — vagyis a
        beragadás azt jelenti, hogy a VÁLASZ NEM JÖTT MEG.
      * Két védőháló van rá (`chat.html` 2812–2878. sor): egy
        másodpercenkénti és egy 110 másodperces. Ezeket Claude tette be
        2026-09-20-án a `2eeae18` commitban — nem mértük meg, segít-e.
      KÖVETKEZŐ LÉPÉS, mérés előbb: idézd elő, és NE nyúlj hozzá, csak
      figyeld az órát. Ha 1-2 másodpercen belül eltűnik, nincs hiba (a
      kép készült rossz pillanatban). Ha 30 mp-en túl is ott van, de 2
      perc körül eltűnik, akkor a kérésszámláló ragadt be, és a javítás
      helye a `chat.html` 2850. sora (a `fetch` hívás try/catch-be).
      GYANÚ, amit nem vizsgáltunk végig: a `Procfile`-ban 4 munkás × 12
      szál fut a Railway-en. Ha a memória elfogy, a munkást kilövik, és a
      kérés válasz nélkül hal meg — ez pontosan ezt a tünetet adná.
      (A kabala-figura eltűnése ehhez NEM tartozik, azt Sándor megtalálta.)

## Bemutató oldal (index) — még javítatlan

- [ ] **"Az első hónap ingyenes" — nem igaz.** A hero ezt írja, a meta
      leírás, a GYIK és a regisztráció viszont már a helyes 120 percet.
      Így ugyanazon az oldalon mond mást a nagybetűs ígéret és a többi.
      JAVASLAT a szövegre: "Négy teljes lecke ingyen. Bankkártya nem kell."
      — ugyanaz a keret, de nem hangzik kicsinek, és igaz.
- [ ] **A nyolc évfolyamgomb mind a regisztrációra visz**, és a választott
      évfolyamot nem viszi magával. A szülő választ egyet, aztán újra
      elkérünk tőle mindent. Legalább legyen előre kitöltve.
- [ ] **A szülői kód a legelső űrlapon van.** Ki lehetne kérni később,
      amikor először benéz a szülői részbe — kevesebb gondolkodás az
      első képernyőn.

## Demó oldal

- [ ] **A mostani demó nem jó, és ZÁRVA van az éles cím elől.**
      (2026-10-03) Egy kerekítős feladat és egy rajzoló mező — ez nem
      mutatja meg, amit a TutorIA tud. A program maga zárja ki az éles
      gépnéven: `_demo_engedve()` az `app.py`-ban, és a "/demo" kikerült
      a `KERESO_OLDALAK` listából, hogy a Google se indexelje.
      AMI IDE KÉNE HELYETTE: egy 60-90 másodperces képernyőfelvétel egy
      igazi leckéről. Ha az megvan, az `_demo_engedve()` függvényt ki kell
      venni, és a "/demo" sort visszatenni a `KERESO_OLDALAK` listába.
      FIGYELEM a költségre: a rajzoló mező `gpt-image-1`, 1024x1024,
      quality="high" — ez képenként nagyságrendileg 0,17-0,19 dollár, nem
      pár cent. IP-nként óránként 5 kép a korlát (`_KEP_MAX`).

## Album

- [ ] **A könyv-érzés nincs feltéve.** Megcsináltuk és le is teszteltük
      (gördülő lapozás a gerinc körül, halk papírhang, "Tartalom" gomb
      ugrólistával), de a gépre NEM került fel, mert megszakadt a
      kapcsolat. Újra el kell végezni az `album.html`-en.

## Oktatási ötletek — ezeket NE felejtsük el (2026-10-03)

Négy ötlet, sorrendben aszerint, hogy mennyit ad vissza. Egyik sem
"még egy funkció": mind a jelenlegi fájó pontokra válasz.

### 1. Élő tábla — a tanár RAJZOL, nem képet mutat
Ne kész képet tegyen ki a rendszer, hanem a gyerek szeme előtt rajzolja
meg, vonalról vonalra, miközben magyarázza — ahogy egy tanár a táblánál.
Technikailag az AI NEM képet készít, hanem néhány egyszerű utasítást küld
(kör ide, nyíl oda, felirat alá), és a böngésző kirajzolja.
MIÉRT EZ A JÓ VÁLASZ az ábrás gondra:
  * nem kell sablon minden témához — az AI összerakja az alapelemekből
    bármit, amit a gyerek kérdez;
  * nem kerül pénzbe, mert szöveg megy át, nem kép;
  * nem tud rossz számot a képre írni, mert a parancskészletet mi
    szabjuk meg;
  * SOHA nem árulhatja el a megoldást, mert azt a parancskészlet tiltja.
  * a mostani halmazos hibák (szilva kívül, felirat elcsúszva, megoldás
    a képen) ezzel mind megszűnnek.

### 2. A gyerek is a táblához megy
Ne csak nézze az ábrát: húzza be az almát a halmazba, jelölje be a 3/4-et
a számegyenesen, tegye sorba a számokat. A helyességet a GEOMETRIA dönti
el, nem AI — ingyen van és azonnal válaszol. Ez a különbség az
"elolvastam" és az "én csináltam" között.

### 3. "Most te magyarázd el nekem."
A lecke végén a tanár szerepet cserél: megjátssza, hogy ő a kisebb, aki
nem érti, és a gyerek tanítja meg neki ("De miért kell ott kerekíteni?").
A tanítás a legerősebb ismert tanulási mód, és gyerekeknek szinte senki
nem építette meg. Egy AI-hívásba kerül. Ez egyben kész demóvideó is:
ebben a pillanatban mondja azt egy szülő, hogy ilyet máshol nem látott.

### 4. A felejtés elleni gép
Minden lecke EGYETLEN kérdéssel kezdődjön egy három hete tanult témából.
Nem külön gyakorlás, nem plusz feladat — egy kérdés. A szülői jelentés
pedig ne azt mondja, hogy "befejezte", hanem hogy "a három hete tanult
törtek még megvannak". A szülőt nem az érdekli, hogy haladt-e, hanem
hogy MEGMARADT-e. Ezt senki nem mondja meg neki — és ezért fizet tovább
a második hónapban.
Kell hozzá: témakörönként (utolsó_siker, következő_esedékes) — egy tábla.

### Amit megvizsgáltunk és ELVETETTÜNK
- **Tanulási stílusok** (vizuális / auditív / olvasó / cselekvő szerinti
  személyre szabás): ez az oktatás legszívósabb tévhite, sokszor
  megvizsgálták, és NEM javítja a tanulást. Hónapokat vinne el. Helyette
  a gyerek VÁLASSZON az adott pillanatban: "mutassam képpel? mondjam el
  máshogy?".
- **Globális osztályterem** (magyar és spanyol gyerekek közös munkája):
  gyerekek kapcsolatba lépnének idegen gyerekekkel — gyermekvédelmi és
  GDPR-kockázat egy egyszemélyes cégnek, és pont azt rombolja le, amin a
  bizalom áll: "Nincs benne idegen. Se csevegés más gyerekekkel."
- **Játékosítás, hangos beszélgetés**: ezek NAGYRÉSZT MÁR MEGVANNAK
  (érme, kártya, album; hangmód kiejtés-visszajelzéssel). Nem új
  fejlesztés kell, hanem hogy LÁTSZÓDJANAK az oldalon.

## Album — a lapozás még nem jó (2026-10-03 este)

- [ ] **Függőleges csíkok a fényképen lapozás közben.** MEGMÉRVE:
      egyszínű lapon EGYETLEN vonal sem jelenik meg, tehát NEM hézag van
      a szeletek közt. A hajló lap 24 LAPOS szeletből áll, és a hajlat
      közepén a szomszédos szeletek dőlése közt ~18 fok a különbség —
      fényképen ez töréspontként látszik. Teljesen sima ívhez WebGL
      kellene, CSS-sel nem megy.
      VÁLASZTÁS: (a) több szelet + szélesebb hajlat (kisebb törés, de nem
      tűnik el, telefonon lassabb); (b) hajlás nélkül, egy darabban
      forduló lap — nulla törés, gyors; (c) címsor-kapcsoló
      (`?csik=40`, `?hajlat=0.9`, `?lapozas=egyszeru`), hogy Sándor a
      valódi kártyáin próbálhassa ki.
- [ ] **A lapozógombokhoz le kell görgetni.** A lap 640 képpont magas, a
      gombok alatta vannak. Letapadó (sticky) gombsor kell, ami a
      képernyő alján marad, miközben az albumot görgeti.
- [ ] **Telefonon nem jó.** Pontosítani kell, mi romlik el: a 3D hajlás,
      az elrendezés, vagy mindkettő.

## SEO — amit a 2026-09-27-i kör NEM ért el

- [x] fix152: title HU+ES; JSON-LD főoldal; BlogPosting (/blog + cikk).
      Search Console bekötve (Cloudflare), sitemap beküldve.
- [ ] **Hreflang sehol nincs kint.** A magyar főoldalon, a spanyol
      főoldalon és a blogcikken sem találtam. A sitemapban sincsenek
      `xhtml:link` sorok. Enélkül a Google két különálló, azonos tartalmú
      oldalnak látja a magyart és a spanyolt.
- [ ] **A blogra semmi nem linkel.** Se a főoldalról, se a láblécből.
      Csak a sitemapból érhető el, azt meg nem ember olvassa.
- [ ] A `/login` és a `/register` fölösleges a sitemapban.
- [ ] A spanyol oldalak magyar útvonalneveket használnak (`/es/csomagok`,
      `/es/gyik`). Spanyol keresésre rossz; később `/es/precios`,
      `/es/preguntas`. (fix152: még nyitott)
- [x] Spanyol blog (fix153).
- [ ] GYIK FAQPage csak a valódi GYIK-szövegből generálva.

## Tartalom

- [ ] **Spanyol album.** A 26 kártya adatai kész (kartyak_es.py), a műhely is (kartya_muhely_es.html, 11.11);
      a képek hiányoznak.
- [ ] **Hiányzó kártyaképek: 52-ből 42.** Addig is kell egy szép
      helyőrző, hogy a hiányzó kép ne tűnjön hibának.

## Növekedéskor

- [ ] **Resend fizetős csomag.** Az ingyenes keret havi 3000 levél;
      kb. 100 családnál fut ki (heti + napi jelentések).
- [ ] **Postgres slow query log** bekapcsolása.
- [ ] Az `info@tutoriacademia.com` postafiók ellenőrzése: tényleg
      megérkezik-e oda a levél (az Azure válasza is oda jön).

## ⏰ FIGYELMEZTETÉSEK — mikor mit kell elővenni (Claude minden munkamenet elején nézze át)

- **Amikor a fizetésen kezdünk dolgozni:** autónomo (vida laboral → tarifa
  plana), ÁSZF fizetős változat, Stripe vagy Paddle döntés, a nyilvántartás
  5. pontja (fizetés), számlázás. Mind lent, a „Fizetés bekötése ELŐTT” részben.
- **FONTOS, MINDENKÉPP MEGCSINÁLNI (Sándor kérte, 2026-11-05), a fizetés
  ELŐTT:** Your Europe Advice kérdés (autónomo, ÁFA, magyar vevők több
  országból, ÁSZF). Claude írja meg magyarul, Sándor küldi be.
  ✔ MEGÍRVA (2026-11-09): jogi/jogi_kerdesek_2026-11-09.txt (magyar → Your Europe
  Advice, spanyol → gestoría). [ ] Sándor elküldi. [ ] Válasz után: ÁSZF, adatvédelem,
  csomagoldal, költségszámítás és ez a lista frissítése a válasz alapján.
- **Ha az autónomo vagy az ÁFA kérdés nem tisztázódik:** Your Europe Advice
  (europa.eu/youreurope/advice) – az EU ingyenes jogi tanácsadása. Űrlapon
  leírod a kérdést, egy héten belül MAGYARUL válaszol egy jogász. Claude
  megírja a kérdést.
- **Ha a nem spanyol EU-s vevőktől jövő éves bevétel 8 000 € fölé megy:** OSS
  vagy Paddle (10 000 €-nál kötelező a vevő országának ÁFÁ-ja).
- **Ha új szolgáltatót kötünk be (pl. Clarity, Stripe):** DPA + adatvédelmi
  oldal + jogi/adatkezelesi_nyilvantartas.md frissítése.
- **Ha adatvédelmi gond van (rossz helyre ment adat, feltörés):** azonnal
  Claude-nak szólni – 72 órán belül be kell jelenteni az AEPD-nek.
- **Railway régió váltásakor:** RAILWAY_REGIO változó + nyilvántartás átírása.

- [x] 2026-11-05 SOS: az élő oldal „szétesett” (óriási fekete ikonok) – az új base.html
      ment ki, de a böngésző/Cloudflare a régi style.css-t adta. Javítva: ?v=<verzió> a
      CSS/JS címeken (app.py _STATIK_V), és az ikonoknak saját méret is van CSS nélkül.

## Jogi / GDPR (2026-11-04 átnézve)

- [x] OpenAI DPA: automatikusan része a szerződésnek (OpenAI Ireland). PDF-mentés
      nem kötelező (Claude nem éri el az openai.com-ot, kihagytuk).
- [x] Látogatottság-mérés: AEPD közönségmérési kivételen belül. 13 hónapos
      automatikus törlés + nyilvános leiratkozás (/ne-merj) kész.
- [x] Adatkezelési nyilvántartás (30. cikk): jogi/adatkezelesi_nyilvantartas.md.
      Railway régiót beírni (Railway → szolgáltatás → Settings → Region);
      fizetés bekötésekor az 5. pontot kitölteni (Claude emlékeztet).
- [ ] VÉDELEM ÁTNÉZÉSE (Sándor: „nagyon fontos”, 2026-11-05) – a számolás és a
      főoldal után: (1) adatbázis-mentés: Railway Postgres → Backups, napi
      automatikus mentés be van-e kapcsolva; (2) oldalvédelem: belépés/regisztráció
      korlát, admin kapu, biztonsági fejlécek, jelszó-hash, titkos kulcsok;
      (3) jogi védelem: ami a FIGYELMEZTETÉSEK részben van.
- [ ] jogi/incidensek.md (üres napló) – adatvédelmi incidens esetén 72 óra.
- [x] Csomagok oldal: a gombok kattintása csomagonként látszik a mérésben
      (data-mer). Bejelentkezett szülőnél az „Érdekel” gomb eddig is mentette.
- [ ] FB hirdetés: elhelyezésnél az Audience Network kikapcsolása (sok
      véletlen kattintás: 61 látogató 1,94 €-ért, 6 mp az oldalon).
      Az „ajánlott beállításos” kampányban ZÁROLT (Meta, 2026-11-05). Előbb
      megnézni: Kimutatás → Bontás → Kézbesítés → Elhelyezés – honnan jött a
      kattintás. Ha főleg Audience Network: új hirdetéssorozat kézi
      elhelyezéssel (Facebook + Instagram), a régit kikapcsolni.
- [ ] SÜRGŐS – REGISZTRÁCIÓS ŰRLAP (2026-11-05 mérés): 3 látogató megnyitotta,
      44 mp-ig ott volt, végig legörgetett, de SENKI nem küldte be. Átnézni az
      űrlapot telefonon: hány mező, mi kötelező, érthető-e, van-e hiba
      (admin/latogatottsag → „hibák” rész), ijesztő-e valami (jelszó, PIN, gyerek adatai).
- [ ] FB hirdetés: fusson tovább kis költséggel; ha az űrlap javítva van, új
      hirdetéssorozat kézi elhelyezéssel (Audience Network nélkül).
- [ ] FEJLÉC EGY SORBAN + telefonon ☰ menü (2026-11-05): „A” változat (alulról
      felcsúszó lap, színes csempék) a gépen, PRÓBAOLDALON nézzük meg. Ha nem
      tetszik: a krémszínű lista-változat mentve: „Claude outputs/fejlec_lista_valtozat/”
      (base.html, style.css) – Claude visszateszi. Képen megmutatva még: „B” sötét
      kártya felül, „C” állandó alsó sáv, „D” kabala (integető fiú) a lapon.
      A CSS-ük: „Claude outputs/fejlec_valtozatok.css”. Sándor dönt.
- [ ] Szülői oldalak (laptop): a zöld fejléc összefolyik a zöld sávval → javaslat:
      sötétebb fejléc (#0E4A38) azokon az oldalakon, ahol zöld sáv van alatta.
      Képen megmutatva, jóváhagyásra vár (ugyanabban a CSS-fájlban). További 3 ötlet
      képen (2026-11-05): krém fejléc / egybeolvasztva vékony csíkkal / zöld fejléc + világos sáv.
- [ ] ÖTLET – ÉLŐ KABALA A MENÜBEN (Sándor kérte, 2026-11-05): a figura a lap
      tetején besétál, beszél (száj mozog, buborék) és gesztikulál, de ne legyen
      „AI-s”. Terv: az integető fiú/lány képét részekre vágni (fej, kar, test,
      láb – avatar_darabolo.py), CSS-animáció: séta, karmozdulat, 2–3 szájállás.
      Csak megnyitáskor fusson ~2–3 mp-ig, utána álljon meg; „mozgás csökkentése”
      beállításnál ne mozogjon. Előbb egy rövid próbavideó, csak utána beépítés.
      2026-11-05: BEÉPÍTVE (base.html + style.css vége + static/kabala/menu/*.webp,
      6 rész, ~60 KB, csak telefonon töltődik). Besétál, köszön, integet, beszél,
      pislog, a végén fejet vakar és gondolkodik. Próbaoldalon nézni.
      DÖNTÉS (2026-11-05): „A” – alulról felcsúszó lap, KABALA NÉLKÜL (kézzel jobban
      elérhető). B, C, kabala kivéve a kódból. A kabala képei megmaradtak
      (static/kabala/menu/, „Claude outputs/kabala_proba/”), ha később kellene.
      Utána: laptopos szülői fejléc (összefolyó zöld). Ötlet még: nem egyforma csempék.
- [x] EU MI-rendelet 50. cikk (2026-08-02 óta él, a Digital Omnibus NEM halasztotta):
      a gyereknek az első beszélgetéstől tudnia kell, hogy AI-val beszél. A tanulóoldal
      fejlécében végig ott a „🤖 AI-tanár” (chat.html, ai-jelzes) → MEGFELEL. A főoldalra
      nem kell külön doboz. (Sándor: a kék doboz-javaslat nem illett az oldalhoz – elvetve.)
- [ ] SZÜLŐI OLDALAK FEJLÉCE (laptop, tablet, telefon – a főoldal kivételével): a zöld
      fejléc beleolvad a zöld sávba. A VILÁGOS lebegő kapszula beépítve (style.css vége,
      csak a zöld sávos oldalakon: body:has(.fp-sav)) – próbaoldalon laptopon, tableten,
      telefonon megnézni. Ha nem jó: a sötétzöld változat, vagy a blokk törlése.
- [ ] KÖLTSÉGLAP (koltsegek_pontos.html) legrosszabb esethez: ÁFA 27% (magyar vevő OSS
      után), jutalék 2,2% (Stripe 1,5% + Stripe Billing 0,7%; + 0,5% ha Stripe Tax),
      kimenő token/perc 3000 → kb. 1000 (mérés: ~430/válasz), könyvelő 80, Railway alap
      +18 (Resend fizetős 100 család felett). Admin: Railway Variables BE_1M=0.75,
      KI_1M=4.50 legyen, különben az admin költség hamis.
- [ ] Főoldal felső rész – javaslat képen (2026-11-05): címke „Türelmes online
      tanító · 1–8. osztály”, a leírás alatt kék doboz: „A tanító mesterséges
      intelligencia (AI). Nem oldja meg a feladatot a gyerek helyett – és te minden
      beszélgetést látsz.” Beépítés ELŐTT ellenőrizni: tényleg látja-e a szülő a
      beszélgetéseket; és hogy a gyerek tanulóoldalán is jól látszik-e, hogy AI-val
      beszél (EU MI-rendelet 50. cikk). Spanyol oldalra ugyanez spanyolul.
- [ ] Hirdetés/főoldal szöveg: sok szülő tart az AI-tól (FB-hozzászólások) →
      kipróbálni, hogy az „AI-tanár” helyett a gyerek haszna és a szülői kontroll
      legyen elöl (pl. „Türelmes online tanító – a szülő mindent lát”).
- [ ] !!! MEGÉRI-E – A KÖVETKEZŐ LÉPÉS (2026-11-05). Legrosszabb esetben (teljes keret,
      végig hangos, 0% gyorsítótár) MINDEN csomag veszteséges: Alap −2, Pro −10,8,
      Max −28,9 €/fő/hó. Ok: az okt. 5-i „megéri” a gpt-6-luna modellel számolt, de a
      tanár maradt gpt-5.4-mini (minőség miatt). A 6–10% kihasználtság Sándor saját
      tesztje volt – NEM valós adat. Sorrend: (1) admin költség most valós áron számol
      (app.py alapár 0.75/4.50 – ha a Railway Variables-ben van BE_1M/KI_1M, törölni);
      Sándor tesztórái után leolvasni: € / tanulási perc; (2) [CACHE] arány a naplóból;
      (3) ELŐSZÖR a gyorsítótár (a prompt ugyanaz marad, csak a változatlan rész kerül
      előre – a tanítást NEM érinti); (4) prompt-diéta CSAK ha tanar_teszt szerint a
      tanítás nem romlik (Sándor: „rosszabb tanár nem ér semmit”); (5) újraszámolás.
      Sándor tette be a Railway-be a BE_1M/KI_1M-et (Claude kérte okt. 5-én) – NEM kell
      törölni; ELLENŐRIZVE: 0.75 / 4.5 → az admin 3,33 € (186 perc) valós: ~1,8 cent/perc.
      Ezzel a legrosszabb eset (27% ÁFA, 2,2% jutalék): csak szöveg: Alap +4,0, Pro +2,7,
      Max −1,9 €/fő/hó; végig hangos (+0,8 cent/perc): Alap +0,8, Pro −4,5, Max −16,3.
      JAVASLAT a csomagokra (legrosszabb esetben is ≥0, havi ÉS éves fizetésnél):
      Alap 400 perc (ebből 250 hangos) · Pro 750 (300 hangos) · Max 1200 (450 hangos).
      Csak csomagok.py: havi_perc / hangos_perc. Előbb a gyorsítótár, utána dönt Sándor.
      Sándor (2026-11-05): ez LOGIKAILAG rossz – a nagyobb csomagban drágább a perc, két
      Alap jobban megéri, mint egy Pro. Új javaslat: a perc ára csökkenjen felfelé:
      Alap 400 (3,72 c/perc) · Pro 750 (3,32) · Max 1300 (3,07); mind lehet hangos;
      + perc-feltöltés 200 perc 7,90 € a sokat tanulóknak. Legrosszabb eset (havi/éves):
      Alap +0,8/−0,9 · Pro −0,6/−3,6 · Max −3,4/−8,2; 50%-os használatnál: Alap +6,0/+4,3 ·
      Pro +9,1/+6,2 · Max +13,5/+8,6 €/fő/hó. Az ingyenes próba marad: 120 perc, 30 hangos.
      Sándornak ez sem tetszik → ki kell dolgozni, versenytársakat megnézni. Talált árak
      (2026): Khanmigo 4 $/hó (44 $/év, max 10 gyerek, nonprofit), Synthesis Tutor 29 $/hó
      (119 $/év, 7 gyerek); magyar magántanár kb. 6000 Ft / 45 perc. A költséglap
      (koltsegek_pontos.html) token/perc alapértéke 16 000 / 1 600 lett (mért); a
      beszélgetés hosszával nő (okt.: 30–60 ezer) → az előzmény rövidítése is megtakarítás.
      295 előfizetős példa (100/95/100): 100% használat −353 €/hó, 50% +2749, 30% +3990.
      KÉT MODELL (2026-11-05, 2,57 cent/hangos perc, 27% ÁFA, 2,2% díj; éves = 11 hónap ára):
      M1 családi keret: Alap 14,90/400 · Család 24,90/800 · Nagycsalád 39,90/1400 → legrosszabb
         +0,9 / −1,8 / −5,7 €; 40%-nál +7,0 / +10,6 / +15,9 €.
      M2 GYEREKENKÉNT (Claude javaslata): 1. gyerek 14,90 € / 400 perc, minden testvér 9,90 € /
         300 perc, saját keret gyerekenként (nem veszik el egymás elől) → legrosszabb +0,9 / −0,1 €;
         40%-nál +7,0 / +4,5 €. + perc-feltöltés 200 perc 7,90 € (+0,7). Opcionális napi
         korlát kor szerint (1–2.: 30, 3–4.: 40, 5–8.: 60 perc).
      Költségcsökkentő, ami a tanítást JAVÍTJA: több interaktív feladat (a böngésző értékel,
      nem kerül tokenbe) – a magyarázat marad.
- [ ] Sándornak egyik modell sem tetszik (2026-11-05). Versenytársak hanggal/AI-jal: Ello (olvasás,
      hang) 14,99 $/hó, évesen 9,99 $/hó; Buddy.ai (3–8 év, hang) 12,49 $/hó, évesen ~4 $/hó,
      ajánlás: heti 3–5 alkalom, 15–30 perc; Synthesis 29 $/hó (főleg előre kész leckék).
      → Az ár (14,90 €) a piacon van; a gond a PERC ÁRA (2,57 cent). Cél: ~1 cent/perc
      a tanítás rontása nélkül: (1) gyorsítótár, (2) beszédfelismerés a böngészőben
      (ingyenes, hu-HU) az OpenAI helyett – minőséget tesztelni, (3) több interaktív feladat
      (nem kerül tokenbe), (4) hosszú beszélgetésnél összefoglaló a teljes előzmény helyett –
      csak tanar_teszt után. ~1 centnél gyerekenként 400 perc ≈ 4 € költség → legrosszabb
      esetben is ~+7 €/gyerek/hó. További ötlet: külföldi magyarok (EUR), hétvégi magyar
      iskolák, pályázat (diaszpóra-oktatás).
- [ ] ÚJ CSOMAGÖTLET (2026-11-05) – „korrepetálás-órák” (1 óra = 45 perc, gyerekenként,
      összevethető a magántanárral, ~6000 Ft/45 perc): Kezdő 8 óra 14,90 € · Szorgalmas
      16 óra 24,90 € · Profi 26 óra 39,90 €; óradíj 1,86 / 1,56 / 1,53 € (felfelé olcsóbb).
      Legrosszabb eset (mind hangos, mind elhasználva): +1,9 / +0,3 / +0,2 €; 40%-nál
      +7,5 / +11,4 / +18,3 €. Éves (11 hónap ára) legrosszabb: +1,2 / −1,1 / −2,1.
      Egyszeri: „Témazáró-felkészítő” 5 óra 9,90 € (+1,5); +1 óra 2,49 € (+0,5).
      200 család (120 Kezdő / 60 Szorgalmas / 20 Profi), havi eredmény a fix költség (440 €)
      után, adó előtt: 100% használat −189 · 60% +940 · 40% +1504 · 25% +1927 €.
      Ha a perc 1,8 cent (gyorsítótár után): 100% +656 · 60% +1447 · 40% +1842 €.
      A négy költségcsökkentőből a „beszélgetés-összefoglaló” EL VAN VETVE (Sándor fél,
      hogy ront); a böngészős beszédfelismerés csak teszt után. Magyarország az első piac.
- [ ] GYIK (2026-11-05 átnézve): a meglévő 6 kérdés rendben. Hiányzik: mennyibe kerül / mi van
      az ingyenes próbában; látja-e a szülő, mit tanul; megoldja-e a házit a gyerek helyett;
      biztonságos-e az AI; napi mennyi tanulás ajánlott. Csomag-döntés UTÁN megírni (HU+ES).
- [ ] GYORSÍTÓTÁR BEÉPÍTVE (2026-11-05, app.py GYORSITOTAR): a percenként változó „A TESZT
      ÁLLAPOTA” bekezdés szóról szóra ugyanaz, csak a tanár utasításainak VÉGÉRE került
      (eddig középen állt, és utána semmi nem lehetett olcsóbb) + gyerekenkénti
      prompt_cache_key. VISSZAÁLLÁS: Railway Variables GYORSITOTAR=0. Ellenőrzés: próbaóra
      után Railway napló „[CACHE]” sorai (ebbol_cache %); hang_teszt.py; rövid tanar_teszt.
- [x] GYIK: a teszt-kérdés pontosítva a kód szerint (HU+ES): szintfelmérő 30 perc tanulás után,
      max. 3 próba, 100% kell; leckezáró a lecke idejének letelte után: 70% fölött megnyílik
      a következő lecke („Tovább” vagy „Még gyakorlok”), 70% alatt +60 perc tanulás, utána újra.
- [ ] ÚJ CSOMAGÖTLET – ÓRA-BÉRLET (előre fizetett órák, 1 óra = 45 perc, pl. 3 hónapig érvényes):
      4 óra 13,90 € · 8 óra 24,90 € · 16 óra 44,90 € (≈1370 / 1230 / 1110 Ft/óra; magántanár
      ~6000 Ft). Haszon akkor is, ha MINDEN órát elhasznál: +5,8 / +9,6 / +15,6 € (55/51/46%).
      200 család, havi 1 bérlet (100/70/30): +1274 €/hó a fix költség után, akkor is, ha
      mindent elhasználnak → nem kell izgulni a használaton. Kényelmi lehetőség: automatikus
      havi megújítás.
      FORINTBAN (2026-11-05, 395 Ft/€-val számolva, 27% ÁFA): 4 óra 5 490 Ft · 8 óra + 2 óra
      írásban ajándék 9 490 Ft · 12 óra + 4 óra írásban 13 490 Ft · plusz 1 óra 1 490 Ft ·
      TANÉV-BÉRLET 80 óra 84 900 Ft (szept.–jún.). Haszon, ha mind elfogy: +5,8 / +7,3 / +8,8 /
      +1,5 / +71,7 €. Az írásos perc olcsóbb (1,79 c vs 2,57 c hangos). „Óra” = 45 perc tanulási
      idő – a csomag oldalon és az ÁSZF-ben egyértelműen kiírni (nem élő tanár). Árfolyamkockázat:
      a költség dollárban jön → évente felülvizsgálni az árakat (a megvett bérlet ára nem változik).
      Házi feladat (fotó) később: ugyanabból az órakeretből.
- [ ] !!! „ÓRA” A CSOMAGOKBAN – JOGI (Sándor kérte felírni): ha az órás/bérletes csomag lesz,
      a csomagoldalon ÉS az ÁSZF-ben egyértelműen: „1 óra = 45 perc tanulási idő a TutorIA
      (mesterséges intelligencia) tanítójával” – nem élő tanár. Az ÁSZF-et ehhez MÓDOSÍTANI kell.
      Kérdés a jogi listára (Your Europe Advice): külföldi (spanyol) eladónál kötelező-e a
      magyar vásárlónak forintban kiírni az árat.
- [ ] PÉNZNEM: Sándor az EURÓT szeretné. Utánanézve (2026-11-05): Magyarországon az üzletekben a
      forintos ár kötelező, a szolgáltatás díjára is – KIVÉVE a határon átnyúló szolgáltatást
      (BFKH, Niveus). Mi spanyol szolgáltató vagyunk → valószínűleg elég az euró. Bizonyosság:
      Your Europe Advice kérdés. Ha kell a „≈ Ft”, azt a program magától frissíti (EKB napi
      árfolyam), kézzel senkinek nem kell. GYIK: egyes bankok átváltási díjat számolhatnak.
- [x] DÖNTÉS (2026-11-06): Sándor elfogadta a BÉRLET modellt (6 / 10 / 18 órás, órakeret bármely
      tárgyra, 1 óra = 45 perc, euróban, ≈ Ft tájékoztató).
- [ ] JOGI BIZTONSÁG A TESZTIDŐSZAKBAN (Gemini figyelmeztetése alapján, 2026-11-06):
      (1) Csomagoldal (Gemini + Meta + Claude egyetért, 2026-11-06): a NYILVÁNOS oldalon NINCS
      ár – „Ingyenes tesztidőszak. A fizetős bérletek hamarosan indulnak.” A tervezett
      árakat CSAK a belépett (regisztrált) szülő látja, „tervezett ár – még nem vásárolható”
      jelöléssel + „Ennyiért kérném” (Érdekel) gomb → így mérjük, ki fizetne.
      Döntési határidő: kb. 4–6 hét teszt, utána autónomo + fizetés, vagy változtatás.
      (2) Impresszum / Aviso legal oldal (spanyol LSSI 10. cikk): név, e-mail, ország; az
      adószám (NIF/NIE) és a cím legkésőbb az autónomo bejelentésekor.
      ✔ KÉSZ (fix73, 2026-11-06): (1) csomagoldal – be nem lépve „Hamarosan”, ár a forrásban
      sincs; belépve „Tervezett ár – még nem vásárolható” + „Ennyiért kérném” (a régi Érdekel
      gomb, data-mer: „Csomag: X – ennyiért kérném”). (2) /impresszum és /aviso-legal + lábléc.
      TEENDŐ az autónomo után: Railway változók UZEMELTETO_CIM és UZEMELTETO_NIF → az
      impresszumon magától megjelenik (kód nem kell).
- [x] KÉSZ (fix74, 2026-11-06): A FEL NEM HASZNÁLT ÓRA 3 HÓNAPIG MEGMARAD (app.py _berlet_keret,
      database.tanulasi_perc_naponta). Minden fordulónapon jár a havi keret; egy hónap órái a
      vásárlás hónapja + 2 fordulóig élnek; mindig a legrégebbi óra fogy. A keret-elfogyott
      levél is ezzel számol. Visszaállás: Railway BERLET_ATVITEL=0. Lemondás után a kifizetett
      hónap végéig minden megmaradt óra használható (csomagoldal GYIK-ben leírva).
      ÁSZF-be BE KELL ÍRNI fizetés előtt: 1 óra = 45 perc, 3 hónapos átvitel, mi lesz lemondáskor.
      FIGYELEM: csomagváltáskor (Stripe) a csomag_kezdet-et újra kell indítani, mert a program a
      MOSTANI csomag havi keretével számol visszamenőleg is.
- [x] KÉSZ (fix75, 2026-11-06):
      • A kifizetett órák a saját 3 hónapjukig megmaradnak akkor is, ha nem fizet tovább
        (_szulo_csomag / _berlet_keret fizetett_ig). Szöveg: csomagoldal, GYIK, ÁSZF 7. pont (HU+ES).
      • HANGOS KORLÁT BEKAPCSOLVA: ha a csomag hangos ideje kevesebb, mint az összes (most csak
        az ingyenes próba: 120-ból 30), elfogyásakor a felolvasás 429-cel elhallgat, a tanítás
        írásban megy tovább, a gyerek üzenetet kap. KIVÉTEL: elsős ≤7 év (csak hangos profil).
        Hangos óra = amelyben hangos módban küldött üzenetet (chat/send mode=voice).
        Fiókom: „Hangos idő még: X / 30 perc”.
      • ÁR: 10 órás 26,90 → 24,90 €; 18 órás mind a 18 óra hangos (nincs „4 írásban”). Óránként:
        2,65 / 2,49 / 2,22 € – felfelé olcsóbb. Haszon végig hangosan: ~5,0 / ~7,2 / ~9,5 €/hó.
      • Időmérés: a tétlen 3 perc már nem számít bele (chat.html); a szerver nem fogad el több
        percet, mint amennyi az óra kezdete óta eltelt, és csak a saját gyerek órájához ír.
- [ ] !!! FIZETÉS ELŐTT: a tanulási időt a BÖNGÉSZŐ méri és küldi – ügyes szülő letilthatja a
      küldést. Biztos megoldás: a szerver is számoljon (pl. a chat üzenetekből). 
- [ ] HANGMÓD – Sándornak megmutatni, NEM javítottam: (1) a felolvasás (playTts) nem küldi a
      mode=voice-ot, ezért a szerver hangos módban is a rövid (MAX_KARAKTER) változatot olvassa
      fel – a kód szerint ezt el akartuk kerülni. (2) A beszédfelismerés (STT) a hangos keret
      elfogyása után is megy – a hangköltség kb. fele.
- [ ] HIRDETÉS-ADAT 11.07. 17:49-ig: a hirdetésből 239 látogató, ebből 83 a regisztrációs oldalon
      (a link most oda visz), medián 5 mp, 0 regisztráció. Ötlet: a hirdetés vigyen a /demo
      oldalra (regisztráció nélküli kipróbálás) – kisebb lépés a hideg látogatónak.
- [ ] HIRDETÉS-ADAT (2026-11-04–06): 148 hirdetésből jött látogató, átlag 6 mp a főoldalon,
      2 jutott a regisztrációig, 0 regisztrált. A gond a hirdetés és a főoldal között van, nem
      az űrlapon. Teendő: új hirdetéssorozat kézi elhelyezéssel (csak Facebook + Instagram
      hírfolyam/Reels, Audience Network NÉLKÜL), a régi leállítva. A videóban (tutoria_reel_4x5.mp4)
      nincs hangsáv – érdemes zenét tenni alá. A jelszó-megerősítés és a 4 jegyű kód MARAD
      (Sándor döntése).
- [x] REGISZTRÁCIÓS ŰRLAP átnézve (2026-11-06): Sándor döntése – a jelszó kétszer és a 4 jegyű
      szülői kód marad. A fő gond, hogy el sem jutnak az űrlapig (lásd HIRDETÉS-ADAT).
      (3) Hirdetés mehet tovább, de CSAK az ingyenes tesztet hirdesse, ár nélkül.
      (4) Autónomo: közvetlenül az első fizetős eladás (Stripe élesítés) ELŐTT; jelzés: ha
      ~25 család megnyomta az „Érdekel”-t. Tarifa plana 80 €/hó jár. „Számlázó szövetkezet”
      (cooperativa de facturación) NEM – Spanyolországban kockázatos/tiltott megoldásnak számít.
- [ ] BÉRLET – PONTOSÍTVA (2026-11-05): hogy a lassabban haladó gyerek se maradjon le, ráhagyással:
      Egy tantárgy 6 óra/hó 15,90 € (10 hónap = 60 óra ≥ matek max. ~45) · Fő tárgyak 10 óra
      26,90 € (100 óra ≥ matek+magyar ~67–77) · Minden tárgy 14 + 4 írásos 39,90 € · plusz 1 óra
      3,90 € · Tanév fő tárgyak 100 óra 229 €. Haszon, ha MIND elfogy, végig hangosan:
      +5,0 / +8,8 / +10,9 / +59 €; ha végig írásban: +7,1 / +12,3 / +15,8 / +94 €.
      A fel nem használt órák a bérlet lejártáig (3 hó) átvihetők a következő hónapra.
      Fizetés EURÓBAN (Stripe), mellette „≈ Ft, tájékoztató” – a program az EKB napi
      árfolyamával frissíti; a bevétel euróban marad → Sándornak nincs árfolyamkockázata.
- [ ] CSOMAGOK: tantárgyanként NEM bontjuk – az órák bármelyik tárgyra mehetnek (a nevek csak
      eligazítanak). Amíg nincs fizetés, a csomagoldalon jelezni: „az árak a fizetős indulásig
      változhatnak” – így nem félrevezető, ha később változik.
- [ ] MENNYI ÓRA KELL EGY TANÉVHEZ (a mi leckehosszainkból számolva, HU tanterv):
      matek 1–2. o. ~39 óra · 3–4. ~45 · 5–6. ~36 · 7–8. ~22; magyar 1–2. ~28 · 3–4. ~32 ·
      5–6. ~18 · 7–8. ~13; környezet 3. ~11 · 4. ~16; angol 5–8. ~36 óra/év (1 óra = 45 perc).
      → Egy tárgy egész éve ≈ 4–5 óra/hó; matek+magyar ≈ 8–9 óra/hó (10 hónappal).
      CÉL SZERINTI BÉRLET-JAVASLAT (EUR): Egy tárgy 5 óra 15,90 € · Fő tárgyak 9 óra 26,90 € ·
      Minden tárgy 14 óra + 4 írásos ajándék 39,90 € · plusz 1 óra 3,90 € · Tanév „fő tárgyak”
      90 óra 229 € · Tanév „minden” 140 óra 349 €. Haszon, ha MIND elfogy: +6,1 / +9,9 / +10,9 /
      +1,6 / +70,9 / +105 €. (A gyakorlás/ismétlés miatt több idő is kellhet – mérni.)
- [ ] TÉMAZÁRÓ-FELKÉSZÍTŐ (Sándor: a tanárnak specifikusan, okosan kell segítenie): a gyerek
      megadja a témazáró témáját/idejét → rövid felmérés, hol hiányos → célzott magyarázat
      és gyakorlás → próbadolgozat → értékelés a szülőnek. Megtervezni.
      Ha a gyereknek EGYÁLTALÁN nem megy (Sándor): a tanár egy HASONLÓ példát végig megold és
      elmagyaráz → az igazi feladatot lépésenként EGYÜTT oldják meg (a gyerek csinálja a
      lépést, a tanár segít) → végül egy új, hasonló feladatot egyedül. Kész választ magyarázat
      nélkül soha. Ugyanez a házi feladat segítőnél.
- [x] Laptop: a kapszula-fejléc gyerek-munkamenetben a színes gyereksávot eltakarta → ott nincs
      kapszula (style.css :not(:has(.gymenu))).
      Sándor kérése: a TANÍTÁS MINŐSÉGE nem romolhat – minden megtakarítás csak tanar_teszt
      összevetés után, és csak ha ugyanolyan jó.
      Becslés: felezett prompt + 80% gyorsítótár → ~1,5 cent/perc → legrosszabb esetben
      is mindhárom csomag nullán felül. Ha nem jön ki: hangos perc korlátozása a nagy
      csomagokban, vagy olcsóbb modell az egyszerű lépésekhez.
- [ ] PROMPT-DIÉTA (a legnagyobb megtakarítás): mért adat (tanar_teszt
      2026-11-03): egy gyerek-üzenetre 22 500 bemenő token megy el, a válasz
      csak ~430. Előbb kimérni, mekkora ebből a tananyag és mekkora a
      szabályok (a magyar oldalon a spanyol szabályok is elmennek, és fordítva);
      a változó részek a prompt VÉGÉRE, hogy az OpenAI gyorsítótára működjön.
      Railway napló [CACHE] sorai mutatják a gyorsítótár %-át.
      BIZTONSÁG: csak próbaoldalon, kis lépésekben; minden lépés előtt és után
      tanar_teszt.py (minőség) + hang_teszt.py; ha romlik, visszavonjuk.
- [ ] ÖTLET (Sándor, 2026-11-05): HÁZI FELADAT / LECKE MEGÉRTŐ. A szülő
      lefényképezi a feladatot vagy a füzetet, az AI elmagyarázza (példákkal),
      és lépésenként VELE oldja meg – nem adja ki kész megoldásként (a TutorIA
      lényege: „megvárja”). Átgondolandó: a fotót ne tároljuk (csak feldolgozás,
      utána törlés – név, iskola lehet rajta) → adatvédelmi oldal + nyilvántartás
      frissítése; költség: egy kép kb. 1–2 ezer token (olcsó); melyik csomagban.
- [x] Főoldal felső címke + megosztási cím (og_cim) átírva (2026-11-05):
      HU „AI-tanár · 1–8. osztály · az évfolyam témakörei szerint”, ES
      „Profesor con IA · de 1.º a 6.º de Primaria · según los temas de cada curso”
      (az ES oldalon is volt „Según el currículo escolar (LOMLOE)” – az is ki).
- [ ] ÚJRASZÁMOLNI a megéri-e számítást VALÓS mért adatokkal (a megerie.html
      2026-10-05-ös, ÁFÁ-val és Stripe-pal már számolt, de a perc-költség még
      becslés volt). Kell hozzá: /admin gyerek-sorok (perc, be/ki token),
      Railway napló [CACHE] sorai, OpenAI és Azure októberi számla.
      Új tételek: autónomo 80 €/hó (tarifa plana) 300 helyett; jövedelemadó
      (IRPF, negyedéves előleg a nyereség 20%-a); Resend fizetős 100 család
      felett.
- [x] OpenAI és Resend DPA PDF a jogi/ mappában (2026-11-05). A gyökérben
      lévő két példány törölhető.
- [ ] Főoldal első képernyője: a hirdetésből jövők 6 mp után elmennek, senki
      nem nézi meg a csomagokat → az első képernyőt erősíteni.
- [ ] Hirdetés: a hirdetést a SZÜLŐNEK szóljon (Meta: 18+ célzás), gyereket
      ne célozzunk; a hirdetésben ne ígérjünk olyat, amit az oldal nem tud.

## Fizetés bekötése ELŐTT (kötelező)

- [ ] Vállalkozói (autónomo) — enélkül a többi nem indulhat. Az ingyenes
      próba alatt (nincs bevétel) még nem kell; az ELSŐ fizetős eladás előtt
      igen. Sándor ~3 éve volt autónomo (Nestlé), azóta kijelentve: a „vida
      laboral” igazolásból (Seguridad Social, online) megnézni a kijelentés
      pontos dátumát → tarifa plana (80 €/hó) jár, ha 2 éve (ha akkor is
      tarifa planán volt: 3 éve) nem volt autónomo. Spanyol levelet Claude ír.
      Sándor szerint: kb. 2023 tavaszán jelentkezett be, 2023 szeptemberében
      ki → 2026 szeptember óta mindkét feltétel teljesül → 80 €/hó az első
      12 hónapban (+12 hónap, ha a nettó jövedelem a minimálbér alatt marad).
      Andalúz „Cuota Cero” (a Junta visszafizeti a 80 €-t): jelenleg ZÁRVA,
      figyelni, újranyílik-e (infoautonomos.com/seguridad-social/cuota-cero-autonomos).
- [ ] Fizetés módja – két út (gestoríával eldönteni):
      a) Stripe: kb. 1,5% + 0,25 € fizetésenként (14,90 €-nál ~0,47 €). 10 000 €
         alatt mindenkinek spanyol 21% ÁFA, a számlát a Stripe küldi.
      b) Paddle / Lemon Squeezy: kb. 5% + 0,50 $ (14,90 €-nál ~1,20 €), de ő
         intéz minden ÁFÁ-t, számlát, OSS-t.
      Javaslat: indulni Stripe-pal, 8 000 € körül átgondolni. Az éves csomag
      kevesebb díjat visz (egy fizetés egy év helyett 12).
- [ ] KÖLTSÉGBE FELVENNI: az árak ÁFÁ-val értendők → 14,90 €-ból 21% ÁFA után
      ~12,31 € marad, ebből megy még a fizetési díj. Ezt a koltseg
      számításba be kell tenni.
- [ ] ÁSZF: Claude írja meg (más oldal szövegét lemásolni nem szabad – szerzői
      jog, és nem illik a mi szolgáltatásunkra).
- [ ] ÁSZF (feltételek) frissítése fizetéshez: ár ÁFÁ-val, lemondás, 14 napos
      elállás digitális szolgáltatásnál (ha azonnal indul: kifejezett
      beleegyezés + tudomásulvétel jelölőnégyzet), panaszkezelés, alkalmazandó
      jog. Magyar és spanyol nyelven.
- [ ] ÁFA: spanyol ÁFA (21%) a számlán; ha a nem spanyol EU-s magánvevők
      éves összege eléri a 10 000 €-t → OSS regisztráció, a vevő országának ÁFÁ-ja.
      Nem EU-s vevő (UK, Svájc, Norvégia, USA…): külön szabály – gestoríával.
- [ ] Számlázás: minden eladásról számla (Stripe/számlázó), 6 év megőrzés.
- [ ] Fizetési adatok: kártyát csak a Stripe kezeljen, mi ne tároljuk.
- [ ] Bankkártyás fizetés (Stripe) + számlázás.
- [ ] **A tanterv rögzítése fizetéskor.** A kód kész (`csomag_tanterv`),
      egyetlen sort kell hozzáadni a fizetés lezárásánál. Szabály:
      az INGYENES próbában mindkét tanterv használható, de a 120 perc a
      kettőre ÖSSZESEN jár; a fizetős előfizetés viszont CSAK arra a
      tantervre szól, amelyikre megkötötték.

## Amire várunk

- [ ] **Azure TTS kvóta.** Kérelem beadva 2026-09-21, válasz 5 munkanapon
      belül. Alapérték 30 TPS, kértünk 300-at. A levél a
      `maccount@microsoft.com` és a `csgate@microsoft.com` címről jön.

## Megfigyelendő (egyszer előfordult, azóta nem)

- [ ] Üres oldalsó témakör-lista. Ha előjön: melyik tantárgy, és
      telefonon vagy gépen?

---

## Ami 2026-09-20/21 éjjel ELKÉSZÜLT

- Kabala-hiba: egy JavaScript-kivétel megállította az egész
  oldalbetöltést (`kabalaAllapot` a `KABALA_ALLAPOT` táblázat előtt futott).
- A gondolkodás-jelző nem kap többé hangszóró gombot.
- A gondolkodás-jelző TÉNYLEG eltűnik: a `hidden` attribútumot egy CSS
  `display:flex` írta felül, ezért maradt a képernyőn.
- A jelző csak a tanár válaszára vár (`valaszVarakozik`), nem bármilyen
  háttérkérésre.
- 20 másodperc után szöveget kap a gyerek, és visszakapja a beírómezőt.
- Fejben számolásnál nincs többé írásbeli, egymás alá írós tábla.
- Nagyításban a kabala ugyanakkora, mint rendes nézetben.
- Az `<FL:xx>` nyelvjelölők nem kerülnek ki a feladatok gombjaira.
- ÁSZF: előfizetés, elállási jog, elérhetőség/karbantartás, panasz.
- Facebook-előnézet (Open Graph) + 1200x630-as, középre komponált kép.

## 2026-09-22 – új ötletek, amiket NEM szabad elfelejteni

### 1. Elakadás-lista az admin oldalra  (kb. 1-1,5 óra)
Aggregált, névtelen kimutatás a MÁR MEGLÉVŐ adatokból: témakörönként
hányan kezdték el, hányan fejezték be, mennyi az átlagos idő, hányan
buktak el a teszten. Ebből látszik, hol akad el mindenki.
ÁSZF nem kell hozzá (nincs új adatgyűjtés). Az adatvédelmi
tájékoztatóba viszont kell egy mondat a névtelen statisztikáról.
NEM külső hőtérkép-szolgáltatás (Hotjar és társai) – gyerekoldalon
az külön adatfeldolgozói szerződést és tájékoztatást igényelne.

### 2. Kiejtés-javítás felolvasással  (közepes munka)
Az Azure Speech "Pronunciation Assessment" szolgáltatásával: a gyerek
felolvas egy ismert szöveget, a program szavanként pontozza, és
megmutatja, hol akadt meg.
FIGYELEM, két dolog:
  – a magyar nyelvi támogatást még ELLENŐRIZNI kell az Azure
    nyelvlistáján; a spanyol és az angol biztosan megy;
  – a modellek felnőtt beszéden tanultak, ezért gyereknél hamis hibát
    jelezhetnek. Csak NAGYON alacsony pontszámnál szóljon, és akkor is
    biztatva: "mondjuk ki még egyszer együtt", soha nem azt, hogy rossz.

### 3. Egy mondat az album oldalra (apró)
Halványan, kicsiben, az album alján:
"A kártyák képei művészi ábrázolások, nem hiteles portrék."
Fontos, mert pl. Bolyai Jánosról nem maradt fenn hiteles arckép.


---

# MEGÉRI-E? — A VÁLASZ MEGVAN (2026-10-05)

A teljes, forrásolt számítás külön lapon: `megerie.html` (nyisd meg
böngészőben). Itt csak a lényeg.

## A válasz: IGEN, de nem úgy, ahogy most fut

A kód a `gpt-5.4-mini` modellt hívja. Ez ma már "legacy", és DRÁGA:
0,75 $ bemenő és 4,50 $ kimenő millió tokenenként. Teljes perckeret-
használat mellett ezzel MIND A HÁROM CSOMAG VESZTESÉGES.

A mai olcsó modellen (`gpt-6-luna`, 0,05 / 0,25 $ millió tokenenként)
ugyanez a szolgáltatás MINDEN csomagnál nyereséges, teljes hangos
használat mellett is:

    csomag        gpt-5.4-mini      gpt-6-luna     nullszaldo (luna)
    Alap havi        +1,09 EUR       +8,26 EUR          48 fo
    Alap eves        -0,70 EUR       +6,47 EUR          61 fo
    Pro  havi        -4,24 EUR      +11,89 EUR          33 fo
    Pro  eves        -7,38 EUR       +8,75 EUR          45 fo
    Max  havi       -16,27 EUR      +16,00 EUR          25 fo
    Max  eves       -21,44 EUR      +10,83 EUR          37 fo

(75% gyorsítótárral számolva, havi 390,67 EUR állandó költség mellett.
Az éves azért hoz kevesebbet, mert tíz hónap árát fizeti tizenkét
hónapnyi percért — ez a kedvezmény ára.)

## Miért nem vészes MOST

A két mért gyerek az Alap keretének 6 és 10 százalékát használta el
harminc nap alatt. Ennyinél még a drága modellel is 11-29 EUR marad
csomagtól függően. A veszély a MEGÍGÉRT KERET: a mostani modellen a Pro
75%, a Max már 50% körüli kihasználtságnál fordul veszteségbe.

## Teendők, fontossági sorrendben

1. MODELLVÁLTÁS KIPRÓBÁLÁSA. Ez önmagában megoldja a kérdést. DE előbb
   tanítási minőségre tesztelni kell — egy butább tanár nem ér 15 eurót.
   Fél napos munka. A modellnév az app.py-ban több helyen szerepel.
2. A ROSSZ ÁRAK JAVÍTÁSA az adminban, hogy a jövőben a valóságot lásd.
   Railway -> web szolgáltatás -> Variables: BE_1M és KI_1M a választott
   modell árára. (Most 0.10 és 0.60 áll ott, ami egyik modellhez sem
   tartozik.)
3. RÖVIDEBB RENDSZERPROMPT. Percenként kb. 30 000 bemenő token megy el,
   mert a TELJES tananyag minden kérésnél újra elmegy. Ha csak az
   aktuális témakör menne, a költség töredékére esne — modellváltás
   nélkül is. Ez a második legnagyobb tétel.
4. A gyorsítótár (`cached_tokens`) mérése — a kód most nem tárolja.
5. A be:ki token arány leolvasása az admin oldalról (mostantól kiírja).
   A számítás 10:1-et feltételez; ez az egyetlen maradék becslés.

## Amit NEM kell tenni

Árat emelni vagy perckeretet vágni. A számok szerint nem az árazás a
baj, hanem egy drága, elavult modell és egy túl hosszú prompt.

## Ellenőrzött árak (2026-10-05)

  - Azure felolvasas: 16 $/1M karakter, havi 500 000 ingyen — HELYES
  - gpt-transcribe: 0,0045 $/perc (OpenAI hivatalos) — HELYES, es a kod
    tenyleg ezt a modellt hivja
  - arfolyam: 1 EUR = 1,119 $ — a kodban levo 0,92 ovatos, rendben
  - afa 21%, Stripe 1,5% + 0,25 EUR tranzakciónként

---

# A LEGFONTOSABB NYITOTT KÉRDÉS: MEGÉRI-E? (2026-10-04)

Ezt HOLNAP kell végigszámolni, mindennel együtt. Itt van minden, ami
eddig kiderült, hogy ne kelljen újrakezdeni a gondolkodást.

## Mi derült ki ma

**1. A tokenárak a programban rosszak voltak.**
Az `app.py` a `gpt-5.4-mini` modellt hívja, a költségszámításban viszont
`BE_1M = 0.10` és `KI_1M = 0.60` állt. A gpt-5.4-mini valódi listaára
ennél jóval magasabb: nagyjából **0,75 dollár / millió bemenő token** és
**4,50 dollár / millió kimenő token**, a gyorsítótárazott bemenő pedig
**0,075**. A kimenőnél tehát HÉTSZERES az eltérés.

Következmény: az /admin oldal eurói ALACSONYABBAK a valóságnál. A
"0,19 €" és a "0,22 €" nem a tényleges költség.

Javítás kód nélkül, mert a program környezeti változóból olvassa:
Railway → a `web` szolgáltatás → Variables:
    BE_1M = 0.75
    KI_1M = 4.5

**2. A többi ár viszont stimmel.** Ellenőrizve:
  – Azure felolvasás: 16 USD / 1M karakter, és a havi 500 000 karakter
    ingyenes keret valós;
  – beszédfelismerés: a kód a `gpt-transcribe` modellt hívja, annak a
    közzétett ára pontosan 0,0045 USD / perc — a konstans helyes;
  – EUR/USD 0,92 — nagyjából rendben, néha ellenőrizni kell.

**3. A költséget nem a PERC hajtja, hanem a TOKEN.**
Az admin oldalon az egyik gyerek 42 percet tanult 0,19 €-ért, a másik
25 percet 0,22 €-ért. Nem hiba: a tokenek száma attól függ, hányszor
szólalt meg a gyerek, és milyen hosszú volt közben az előzmény, amit
minden kérésnél újraküldünk. A történelem hosszú magyarázatokat ad, a
kimenő token pedig hatszor drágább a bemenőnél.

**4. A veszély nem az átlagos gyerek, hanem a MEGÍGÉRT PERCKERET.**
A két mért gyerek az Alap keretének kb. a TIZEDÉT használta el 30 nap
alatt. Ennyi használatnál minden csomag bőven nyereséges. De ha valaki
TÉNYLEG elhasználja a keretét:
  – 100% kihasználtságnál, a valódi tokenárakkal, mind a három csomag
    VESZTESÉGES — még 90% gyorsítótárazással is;
  – a Max a legrosszabb, mert ott a legtöbb a perc.

## Amit holnap meg kell nézni

**a) Mennyi megy gyorsítótárból.** Ez dönti el a kérdést. A tananyag
minden kérésnél újra elmegy; ha a szolgáltató felismeri az ismétlődést,
tized árat fizetünk érte. A kód jelenleg NEM méri a `cached_tokens`
értéket — ezt be kellene vezetni a ChildUsage-be.

**b) A valódi be/ki token arány.** Az /admin oldalon mostantól ott van a
gyerek sorában a bemenő és a kimenő token, meg a kérések száma. Ebből
pontosan kiszámolható a valódi perc-költség, nem kell becsülni. ELŐBB
ezt kell leolvasni, és csak utána dönteni bármiről.

**c) Három lehetséges válasz, ha tényleg veszteséges:**
  – lejjebb vinni a perckereteket (400 / 900 / 1800 helyett kevesebb);
  – feljebb vinni az árat;
  – olcsóbbra venni a beszélgetést: rövidebb rendszerprompt, kevesebb
    előzmény visszaküldése, kisebb modell a könnyű kérdésekre.

**d) A számolólap.** `koltsegek_pontos.html` — minden mező átírható,
a valódi tokenárakkal és a gyorsítótár-százalékkal. A régi
`koltsegek.html` érintetlen maradt.

## Amit MÁR TUDUNK a saját adatainkból
  – autónomo 300 €/hó, könyvelő kb. 50 €/hó (bizonytalan, két főre 60
    volt), Railway kb. 40 €/hó, domain 8 €/év;
  – áfa 21% (spanyol magánszemély vásárlónál), fizetési jutalék
    kb. 1,5% + 0,25 € fix tranzakciónként;
  – az ingyenes próba 30 hangos perce gyerekenként kb. 31 cent — ez NEM
    az a tétel, ami megfog; a havi fix az.

---

# A PRÓBA OLDAL VÉGIGNÉZÉSE LUNÁVAL (2026-10-06)

Sorrendben, amit Sándor talált. A legtöbb NEM modellfüggő: ugyanígy
megvolt a régi modellel is. Külön jelölve, melyik mitől van.

## 1. SÚLYOS: az ábra MÁST mutat, mint a kérdés  [kód / prompt hiba]
Matek, halmazok. A tábla kérdése: "Melyik számok vannak közösen a 3, 5, 7
elemeit tartalmazó és az 5, 7, 9 elemeit tartalmazó halmazban?"
A RAJZON viszont 2, 4, 6, 8 szerepel — semmi köze a kérdéshez. A
válaszlehetőségek pedig megint mások: "5 és 7", "3 és 9", "3, 5, 7 és 9".
Három különböző dolog egyszerre. A gyerek nem tudja megoldani, mert a
rajz ellentmond a szövegnek.
A promptban MÁR BENNE VAN a szabály ("a rajznak azt a feladatot kell
mutatnia, amit a gyereknek MOST kell megoldania") — mégsem tartja be.
Ez a legfontosabb javítandó: inkább NE legyen rajz, mint rossz rajz.

## 2. A tábla és a beszélgetés külön úton jár  [kód / prompt hiba]
Többször is: a táblán az egyik kérdés áll, a chatben a tanár egy másikról
beszél (halmazoknál a táblán a metszet, a chatben a részhalmaz és a piros
alma). A gyerek nem tudja, melyikre válaszoljon.

## 3. A "MONDD UTÁNAM" kártya nem mondja meg, mit kell kimondani
Angolóra: a táblán két mondat van ("What is your name?" és "My name is
Sam."), a kártyán viszont csak ennyi: "name". Nem derül ki, melyiket kell
kimondani. A kártyán a TELJES kimondandó mondatnak kell állnia.

## 4. Értelmetlen ábrák elvont fogalmakra  [prompt hiba]
Hon- és népismeret: három doboz "Családfa / Közösség / Rokon" felirattal,
bennük értelmetlen karika-vonal rajzok. Nem magyaráz semmit.
A prompt EZT IS tiltja már ("ha a fogalom elvont és nem tudsz valódi
dolgot mutatni, NE rajzolj") — nem tartja be.

## 5. Összecsúszó feliratok az ábrán  [prompt / abra.py]
Történelem, "Fénykép / Emléktárgy / Elbeszélés": a dobozok feliratai és
az alattuk lévő magyarázó sor egymásba lógnak.

## 6. Magyartalan kérdés  [prompt hiba]
"Ha valaki integet, az arcjátékot, gesztust vagy testhelyzetet használ?"
Így magyarul nem kérdezünk. Helyesen: "Ha valaki integet, arcjátékot,
gesztust vagy testtartást használ?"

## 7. A gombok lassan vagy egyáltalán nem reagálnak  [kód hiba, RÉGI]
A tantárgyválasztó alján az "AI tanulás és beszélgetés (chat)" és a
"(hangos)" gombra többször rá kell nyomni. Nem a modell lassú: a gomb
kattintáskor nem ad SEMMI visszajelzést, közben a szerver dolgozik, ezért
az ember újra rányom — és néha az újbóli kattintás szakítja meg az
elsőt. MEGOLDÁS: kattintáskor azonnal tiltsuk le a gombot és írjuk ki,
hogy "Indítom…". Ez tiszta felületi javítás, nem kell hozzá modell.

## Nyitott kérdés
A spanyol oldalon ugyanezek megvannak-e? Nem néztük meg.

## Mit NEM okozott a modellváltás
Az 1., 2., 4., 5., 6. pont a rendszerpromptból és az ábragenerálásból jön,
a 7. tiszta felületi hiba. Ezek a régi modellel is megvoltak. A Luna
felelősségét csak úgy lehet eldönteni, ha ugyanazt a leckét lefuttatjuk a
két modellel — a MODELL_TANAR változó átírásával ez öt perc.

---

# EL NE FELEJTSÜK (2026-10-06)

## A Luna az éles oldalon
A `gpt-6-luna` most CSAK a próbán fut. Az élesen marad a `gpt-5.4-mini`,
mert ott nincs beállítva MODELL_TANAR. Ha a próbán kiderül, hogy a Luna
elég jól tanít, akkor az ÉLES Railway projektben kell felvenni:
    MODELL_TANAR = gpt-6-luna
    MODELL_SEGED = gpt-6-luna
    BE_1M = 0.1      (most 0.75, a mini ára)
    KI_1M = 0.5      (most 4.5, a mini ára)
A négyet EGYSZERRE kell átírni, különben az admin hibás eurót mutat.

## Ami a hét hibából megvan
  1. rossz ábra (a rajz számai idegenek)  — KÉSZ (abra_ellenor.py)
  7. lassú/nem reagáló indítógombok       — KÉSZ (select_tasks.html)
Marad: tábla és chat külön úton jár; a „mondd utánam" kártyán csak egy szó;
értelmetlen ábrák elvont fogalmaknál; összecsúszó feliratok; magyartalan
kérdés. Mind a négy-öt a rendszerpromptból jön — egy menetben érdemes.

## Az ábra-ellenőr NAGY lépése, ami még hátravan
Az `abra_ellenor.py` DETERMINISZTIKUS szabályai csak a számos hibákat
fogják meg. Ami nem szám (kémia jelölés, fizikai ábra, kottakép, elvont
fogalom), azt csak az AI-ellenőr (`rendben()`) tudja megítélni — az pedig
MOST "naplo" módban fut, vagyis lát mindent, de nem dob el semmit.
A következő lépés NEM az, hogy élesre kapcsoljuk, hanem hogy MEGNÉZZÜK a
próbán az /abra-naplo oldalt: mit ítélne hibásnak. Ha a napló szerint a
rossz rajzokat fogja meg és nem a jókat, akkor jöhet az ABRA_ELLENOR=1.
(Ezt a leckét egyszer már drágán megtanultuk: élesre állítva az ábrák
mérés nélkül eltűntek.)

## MOBIL ÉS TABLET — a legnagyobb nyitott kérdés
Már használják az oldalt, tehát ez most számít, nem majd.

ELŐSZÖR MÉRNI KELL. Jelenleg SEMMI nem jegyzi fel, ki milyen készülékről
tanul — se az app.py, se az adatbázis. Amíg ez nincs, minden mobilos
fejlesztés vakrepülés. Egy oszlop a tanulási sorba (telefon / tablet /
asztali) és egy sor az admin oldalra: fél nap, és utána tudjuk, hol
érdemes dolgozni.

HÁROM KÜLÖN BAJ, HÁROM KÜLÖN JAVÍTÁS:
  a) A GÉPELÉS maga rossz input egy gyereknek telefonon. Erre már VAN
     válaszunk: a hangos mód. Telefonon a hangos legyen az ELSŐ,
     felkínált út, ne a második gomb. Emellett ahol lehet, koppintható
     válaszlehetőség legyen gépelés helyett — a kvízkártyák már így
     mennek, a beszélgetésben nem.
  b) A BILLENTYŰZET feljövetelekor elcsúszik a kép. Ez tiszta CSS/JS
     kérdés: dvh egységek és a visualViewport figyelése. Kicsi munka.
  c) AZ ELRENDEZÉS asztali gépre készült: három hasáb (leckelista, tábla,
     beszélgetés) összenyomva egy telefonra. A valódi válasz egy
     telefonra tervezett lecke-nézet: a tábla teljes szélességben, a
     beszélgetés alulról felhúzható lapon, a leckelista menü mögött.
     Ez a legnagyobb munka a háromból.

SORREND JAVASLAT: mérés → b) billentyűzet → a) hangos mód előre →
c) elrendezés. Az a) adja a legtöbbet a befektetett munkához képest.

---

# MOBILOS VÉGIGNÉZÉS (2026-10-06, Sándor telefonján)

## Amit MOST megjavítottam
  - A FELADAT mezőiből (válaszgombok, kérdés, szöveg) eltűnnek a tanári
    jelölők. Élesben `<FL:es>Hay un parque.</FL>` állt a gombokon. A
    beszélgetés szövegét eddig is tisztítottuk, a feladatot nem — most
    EGY helyen, minden típusra, hogy új típusnál se lehessen elfelejteni.
  - A felolvasás nem mondja ki az „egyenlő"-t szótári párnál.
    „enfrente de = szemben" → rövid szünet. A matematika érintetlen:
    „2 + 3 = 5" továbbra is „egyenlő".

## Amit még meg kell csinálni — SORBAN

1. BESZÉLGETÉS VISSZANÉZÉSE (6. kép). Telefonon nem lehet visszagörgetni
   a beszélgetésben, nincs görgetősáv. A gyerek nem tudja újraolvasni,
   mit magyarázott a tanár. Ez komoly: tanulni nem lehet enélkül.

2. A KABALA FIGURA BELELÓG A SZÖVEGBE (4., 5. kép). Telefonon és
   tableten legyen MOZGATHATÓ, vagy tűnjön el, ha szöveg kerül alá.

3. SOK AZ ÜRES HELY A KÉPERNYŐ ALJÁN (4., 5. kép). A tábla alatt nagy
   üres sáv marad, a tartalom felül összezsúfolódik.

4. A SZÓJEGYZÉK ÖSSZE VAN TOLVA (5. kép), alig olvasható telefonon.

5. HIBÁS MAGYAR FORDÍTÁS (7. kép): „A kórház a bolt szemben van."
   Helyesen: „A kórház a bolttal szemben van." A promptban kell egy
   szabály a RAGOZÁSRA a példamondatok fordításánál.

6. A VÁLASZLEHETŐSÉGEK NEM LÁTSZANAK (4. kép). „Melyik dal inkább
   párosító dal?" — és nincs mire kattintani.

## ALBUM (nem sürgős, de ne vesszen el)
  - A lapozás egyre rosszabb, az 1. képen a fél lap fekete.
  - A személyek FÜGGŐLEGESEN vannak, ezért nagyon hosszú az album.
    VÍZSZINTES elrendezés kellene.

## A KÉSZÜLÉK MÉRÉSÉRŐL — FONTOS TUDNI
Ha bevezetjük (telefon / tablet / laptop-asztali), az CSAK AZ ÚJ
tanulásokra fog látszani. A már meglévő tanulási sorokban nincs ilyen
adat, és visszamenőleg nem lehet kitalálni. Tehát minél hamarabb kerül
be, annál hamarabb lesz belőle használható kép.

## A KONKURENCIÁRÓL (Smartick, KooBits, MindED)
Sándor képeket küldött. Amiben ők jobbak, és amit érdemes elirigyelni:
  - a feladat MAGA a kép: mérleg, szobrok, tárgyak — nem szöveg + ábra,
    hanem egyetlen, rajzolt jelenet, amire koppintani kell;
  - minden válasz KOPPINTÁS, nem gépelés;
  - felolvasás-gomb minden feladatnál (a kicsik nem olvasnak);
  - látható haladás: csillagok, sáv, szint.
Ezek nem AI-kérdések, hanem FELÜLET-kérdések. A mi erősségünk (igazi
tanár, aki magyaráz) megmarad mellettük — de a feladatok megjelenítésén
sokat lehetne javítani anélkül, hogy a tanítást elrontanánk.

---

## INTERAKTÍV TANÍTÁS – A TERV (2026-10-18, Sándor jóváhagyta az irányt)

ALAPELV: nem leckénként rajzolunk, hanem ÚJRAHASZNÁLHATÓ, kattintható
elemeket építünk (kódban, képgyártás nélkül – használatkor 0 Ft). A tanár
csak a SZÁMOKAT / SZAVAKAT adja meg egy <FELADAT> jelölőben, a program
ellenőrzi őket (rossz értéknél sima kérdés marad). Így egy elem több száz
feladatot fed le, több évfolyamon – a két tantervhez összesen nagyjából
30 elem kell, nem több ezer. Ha a gyerek nem érti, a tanár új számokkal
újat ad. Minden elem MAGYARUL és SPANYOLUL is. A tanár csak az adott
tantárgyhoz és évfolyamhoz illő elemeket látja a promptban.
Minden új elemből ELŐBB kipróbálható minta készül, csak utána kerül be.

Kész minta (Claude outputs/interaktiv_minta.html), Sándornak tetszett:
- [ ] Törtpizza (szeletek kiszínezése) – 1–3. o.
- [ ] Béka a számegyenesen (ugrál, számol) – 1–2. o.
- [ ] Óra húzható mutatókkal (negyed, fél, háromnegyed) – 1–3. o.

Tervezett elemek:
- [ ] Matek 3–4.: írásbeli összeadás/kivonás oszlopban MOZGÓ átvitellel
      és lépésenkénti segítséggel (az oszlopos tábla már megvan, ez a
      bővítése), szorzás téglalap-rácson, törtek a számegyenesen.
- [ ] Matek 5–8.: húzható szögmérő, koordináta-rendszer (pont elhelyezése),
      kerület/terület négyzetrácson (húzható téglalap), egyenlet-mérleg,
      százaléksáv.
- [ ] Környezetismeret, biológia: részek címkézése húzással (növény, test).
- [ ] Földrajz: forgatható iránytű, méretarány-vonalzó.
- [ ] Fizika: áramkör kapcsolóval (az izzó felgyullad).
- [ ] Ének-zene: megszólaló hangjegyek, ritmus koppintással.
- [ ] Történelem: idővonal, amire az eseményeket húzni kell.
- [ ] Memóriajáték (kép ↔ szó): nyelvórán a megtanult szavakkal (176
      szótárkép), környezetismeretben a fogalomképekkel, és SZÜNETJÁTÉKNAK.
- [ ] Szünet-ajánlat: kb. 20 AKTÍV perc után (felső tagozaton 30) kedves
      ajánlat: „Pihensz 2 percet egy memóriajátékkal?" – nem kötelező, a
      szülő átállíthatja vagy kikapcsolhatja. Csak az számít aktív
      percnek, amikor a gyerek tényleg válaszol.

## Később (2026-10-26)

- [ ] Mappa takarítása: a régi `git add -A` óta felkerült próbafájlok (pl. `_css.txt`, `_elonezet.html`, `_elonezet.py`, `_f.json`, `_k.js`, `_kivonat.*`, `euklidesz_*.png`, `minta1-3.png`, `teszt_kep.png`, régi tesztnaplók). Claude előbb összeírja, mi törölhető biztonságosan; törölni Sándor töröl.
- [ ] `kinézet képek\facebook\figyelem_szervek.png` törlése.
- [ ] Teszt eredményoldal: pontösszesítő („7/10, ezeket rontottad, ezt gyakorold”) – jó ötlet, nem sürgős.
- [ ] Kipróbálós demóoldal regisztráció nélkül – akkor kell, ha újra fut a Facebook hirdetés.
- [ ] Képtár: előre legenerált, jóváhagyott képek témakörönként (a gyerek nem vár), a tanár csak a lecke saját képei közül választ.
- [ ] A Cursorral készült 36 feladat részletes átnézése.

## Feladatok átnézése – Sándor listája (2026-10-27)

1. [x] toldalek: „Sok alma ?” nyelvtanilag rossz (sok után nincs többes szám; „almat”, „almaban” rossz alakok a visszajelzésben).
2. [x] csoport (szilárd/folyékony/légnemű): csak szöveg, „gagyi” – a kártyákra kép kell.
3. [x] Nagyított (⛶) módban nincs konfetti; a Feladat-próba választáskor visszaugrik normál módba.
4. [x] kocka: magyarázat kell (tipp → 60 dobás → hány 6-os); a próbából küldött válasz a tanárhoz megy és összezavarja.
5. [x] tortcmp: a tábla címe a lecke neve lett (törtes kérdésnél a cím nem lesz a kérdés).
6. [x] recept: a cím cukrot kérdez, a feladat lisztet.
7. [x] fgep: a számokat a végtelenségig be lehet dobni.
8. [x] vizkor: a víz még mindig elválik a parttól.
9. [x] terkep: a házak a vonalon vannak; 9 kocka = 45 km, de csak 5/10/15/20 állítható.
10. [x] Megoldás után „Szuper”, de a Kész gomb ott marad.
11. [x] atom (szénatom): nem egyértelmű, hogy mindegyikből 6 kell.
12. [x] Mobilon néhány feladatnál nem világos, hogyan kell jelölni (pl. tizedes törtek) – később ellenőrizni.
13. [x] oltoz (maci): a meglévő AI-képekből kivágott, a macira pontosan illesztett ruharétegek (static/figurak/maci/reteg) – bármely két ruha együtt felvehető; a mondat minden tanult nyelven. A gőz ikonja 💨 lett (♨️ tűznek tűnt).
14. [x] elolj (valódi AI-képek: cica, asztal, doboz – 2026-10-27): minden tanult nyelven működik (kész), a cica a dobozba „beül” (kész). MÉG HÁTRA: rendes AI-képek (cica, asztal, doboz) – a maci képeivel együtt.
15. [x] binaris: nem egyértelmű – előtte oktatás kell.
16. [x] HIBA: „< F E L A D A T >{…}</FELADAT>” nyersen kint a lapon (szóközös jelölő).
17. [x] tapl (tápláléklánc): „termelő” szó – magyarázat kell, mit jelent itt.

## Új ötletek / bővítések (2026-10-27)

18. [x] ÚJ FELADAT – számkockák (Sándor videója): „? + ? + ? = 9” – a gyerek pöttyös számkockákat (1–5, színesek, egymásra rakhatók) húz a helyükre, aztán „Ellenőrzés”. Tornyokba rakható kockák, mint a Numberblocks-szerű játékokban.
19. [x] Nyelvi feladatok, amik még CSAK angolul vannak: szamangol (számok), idojaras (időjárás), szoba – legyenek németül, franciául, spanyolul is (mint az arcrész, elöljárók, maci).
20. [x] Maci NADRÁG (4 szín) + „Hol a cica?” rendes képek (cica, asztal, doboz): kep_nadrag_cica.py → Claude kivágja, beköti.

21. [ ] ÉRDEKESSÉG-DOBOZ: lecke közben egy kis sárga dobozban egy érdekesség a témához (pl. kétjegyű szorzásnál: hogyan szoroznak Japánban vonalakkal). A tanár adja egy rejtett jelölővel, ritkán (leckénként 1). Minden tantárgyhoz: történelem – „tudtad?”, nyelv – szó eredete, természet – rekord állatok stb.
22. [ ] HÁTTÉR-ÖTLET (Synthesis Tutor mintájára): sötét „űr” háttér a feladattáblán – finom rácsvonal, csillagpöttyök, néhány vonalas rajz (bolygó, távcső, műhold, ufó). Csak ötlet; saját rajzokkal, nem másolva.
23. [ ] A Feladat-próba listába bekerültek az ALAP feladatok is (memória, pizza, óra, párosítás, szám, válaszgomb…) – ezeket is végig kell nézni.

24. [x] Kabalanevek (Bence/Lili – Hugo/Lucía – Robi – Pixi), a szülő átírhatja; az óra elején bemutatkozik, koppintásra biztat.
25. [x] Memória: legfeljebb 12 pár, évfolyam és tudás szerint több (1–2.: 4–6, 3–4.: 6–8, 5.-től: 8–12).
26. [ ] TANÁRI / ISKOLAI változat (ötlet, Landris mintájára): tanárok órát, feladatlapot, dolgozatot készítenek a tantervhez; havidíjas.
27. [ ] Nyitóoldal: a gyerek nevét már ott be lehet írni (Novakid-ötlet), a regisztrációnál előre kitöltve, a gyerekprofil ezzel jön létre. Hosszú kérdőív NEM kell.

28. [ ] SZÜLŐI KIMUTATÁS (KooBits-ötlet): tantárgyanként a készségek színnel – „Mesteri / Biztos / Kezdő / Még nem”, és mennyi van kész a témakörökből. A szülő egy pillantással látja, hol tart a gyerek.
29. [ ] NAPI CÉL: pl. „ma 10 feladat ~20 perc” – csík, ami betelik; a sorozat (streak) már megvan, ehhez köthető.
30. [ ] HIRDETÉS-FORMA (KooBits): rövid, telefonos videó egy szülő szemszögéből – „3 ok, amiért…” – valódi gyerek a gépnél (saját, engedéllyel).
31. [ ] NYITÓOLDAL (DeepSeek-vélemény alapján): 1) első képernyőn egy mondat: „AI-tanár, ami a gyerek tempójában tanít”; 2) ár / mennyi a próba után; 3) 2–3 szülői vélemény a tesztelőktől; 4) adatvédelmi blokk (GDPR, hol tárolódik, mit lát a szülő); 5) felső tagozatnak szóló rész is (8. osztály, történelem); 6) a magyar/spanyol tanterv viszonya egy mondatban.

32. [ ] KÉPES MONDATKIEGÉSZÍTŐ („Composition” lapok mintájára, Sándor képei 2026-10-28): témánként egy nagy, színes kép (Az iskolám, A kisállatom, A családom, A legjobb barátom, Anyukám, Kedvenc ételem, A kertem, Kedvenc évszakom…), alatta 7–8 mondat egy-egy hiánnyal, lent szóbank – a gyerek a szót a helyére húzza/koppintja. MINDEN tanult nyelven (angol, német, francia, spanyol, és magyar anyanyelvi is). A kép felirat NÉLKÜL készül, így minden nyelvhez ugyanaz jó; a mondatok és a szóbank nyelvenként külön. Figyelni: a szóbankban ne legyen ismétlődő szó (a mintában a „My Garden” lapon kétszer van a garden és a flowers).

## FOLYAMATBAN / KÖVETKEZŐ – a sorrend (2026-11-03, Sándor jóváhagyta)

1. [ ] FEJLÉC C2: lépés-gombok (✓ Tanulás › ● Gyakorlás 2/5 › 3 Teszt › 🏆 Kész), a gyerek figurája a mostani lépésen ül; laptopon második sorban, telefonon csak a mostani lépés neve. Mintakép kész, jóváhagyásra vár.
2. [ ] TANÍTÓ TANÁR 3. rész – GYEREKPROFIL: adatbázisba, melyik magyarázat vált be az adott gyereknél (pelda/tabla/hasonlat/lepesek/elozo), a következő órán a tanár ezzel kezd. Az alap már megvan (a „bevalt” mező a session-ben).
3. [ ] TANÍTÓ TANÁR 4. rész – RENDSZERSZINTŰ TANULÁS: név nélkül összesíteni leckénként, melyik magyarázat után válaszoltak jól; bekerül az óratervbe („ha itt elakad, ez működik”).
4. [x] LÁTOGATOTTSÁG-SZÁMLÁLÓ (kész 2026-11-03: /admin/latogatottsag, kizárás: /nem-szamolj): saját (nem külső szolgáltató), IP nélkül, naponta cserélődő kóddal; Sándor gépei/telefonja egy titkos linkkel kizárva; admin oldalon napi látogató, mobil/gép, honnan (Facebook/Google/UTM), hány regisztráció.
5. [ ] FŐOLDAL FRISSÍTÉSE: „A tábla igazodik hozzá” (Játékbolt + kutatói adatlap), „Másképp magyaráz, ha nem érti” (3 lépés), „Azonnal látja, jól csinálta-e” (párosító konfettivel, igaz-hamis magyarázattal).
6. [ ] ÁTDOLGOZNI jelenetes stílusban: hiányzó szó (hianyzo), mondatépítő (epito), szövegjelölő (szoveg).
7. [ ] 6 ÚJ FELADAT: barkochba, ki vagyok, mondatelemző, igeidő-gép, ok-okozat, forrásnyomozó.
8. [ ] ÓRATERVEK: a készítőt felkészíteni a spanyol oldalra, utána egyben magyar + spanyol, és együtt átnézni a hibákat (a feladatok UTÁN, mert a tervek a feladatokból válogatnak).

## Később – ne vesszen el (2026-11-03)

- [ ] AVATAROK a nagyobbaknak (24 db, fele fiús, fele lányos): Nagy nevek (8, kártyával nyílik), Sport (4), Stílus (6), Saját hősök (6). Stílus: matrica (a Nagy nevek esetleg festett). Villám helyett Szikra – a minta futtatásra vár: `python avatar_minta.py --csak villam --ujra`. Valódi focista, Barbie, Marvel/DC NEM lehet.
- [ ] SAJÁT AVATAR-ÉPÍTŐ bővítése a nagyobbaknak (fénykép-feltöltés helyett): szemüveg, sapka, fejhallgató, mez, dzseki, több frizura.
- [ ] FACEBOOK-BORÍTÓ a zsiráfos képből (1640×624, a lényeg középen).
- [ ] SPANYOL megosztási kép (og_es3) a magyar mintájára – amikor lesz spanyol Facebook-oldal.
- [ ] FACEBOOK-HIRDETÉS: a weboldalra vigyen (nem az oldal-kedvelésre); UTM-címkével, hogy a számláló lássa, hányan jöttek és regisztráltak. Meta Pixelhez sütis hozzájárulás kellene – előbb a saját számláló.
- [ ] TÖBB FELADAT minden tantárgyhoz, csak olyan, amiből tanul a gyerek: helyesírás-választó („melyik írás helyes?”), igepárok képpel (eat – ate), mondatkiegészítő képpel (az „English With FK” lapok mintájára, minden nyelven); fizika és kémia (mérés, kísérlet lépései, anyagok tulajdonságai); testnevelés (képsor vagy rövid videó a gyakorlat bemutatására).
- [ ] KÖLTSÉG: a gyakorló felületek egy hívásban sok tételt küldenek a tanárnak (pl. 4 igaz-hamis = 1 hívás) – ezt kihasználni, hogy kevesebb tanári hívás legyen gyerekenként.
- [ ] ADATVÉDELMI TÁJÉKOZTATÓ: beírni, hogy a nyilvános oldalakon név és IP-cím nélküli, naponta cserélődő kóddal számoljuk a látogatást (jogos érdek, nincs követés, nincs külső szolgáltató).
- [ ] HIRDETÉSI VIDEÓ: rövid (6–8 mp) „életre kelő” nyitókép a zsiráfos képből Google Veo 3.1 Fast-tal (Gemini API, kép→videó, ~0,12 $/mp), utána a valódi felvételek; a végén az oldalra irányít. (A Sora API 2026.09.24-én megszűnt.)
- [ ] TANÁR-MODELL TESZT: Claude Haiku 5.5 (0,10 $ / 0,50 $ – kb. 7× olcsóbb a gpt-5.4-mininél, a BenchLM-ben hasonló pontszám). tanar_teszt.py-jal lemérni (Anthropic-kulcs kell, OpenAI-kompatibilis cím: https://api.anthropic.com/v1/), főleg a MAGYAR nyelvhelyességet nézni.
- [ ] MICROSOFT CLARITY (Sándor kérte, 2026-11-04): visszanézhető látogatások, hőtérkép, „dühös kattintás”. Ingyenes. Feltétele: sütiablak (csak elfogadás után indul), adatvédelmi tájékoztató bővítése (Microsoft mint adatfeldolgozó), CSAK a nyilvános oldalakon (főoldal, csomagok, regisztráció), beírt adatok kitakarva, gyerekoldalakon soha. Sándornak a clarity.microsoft.com-on regisztrálnia kell (azonosító). A saját kattintás/görgetés-mérés már kész – ez a következő lépcső.
- [ ] REELS NYITÁS: a nézők 4 mp-nél lapoztak tovább (átlag 3 mp). Új változat: az első 1 mp-ben mozgás/kérdés („Van gyereked 1–8. osztályban?”), a telefon 1 mp-en belül jelenjen meg.

## fix155 – Fizetés előtti jogi kötelezők (2026-11-16, MIELŐTT élesedik a fizetés)
- [ ] Arányos visszatérítés elálláskor (2011/83 EU irányelv 14. cikk (3)): a felhasznált percek / csomag össz. perc arányában tartunk meg, a többit 14 napon belül, ugyanazzal a fizetési móddal (13. cikk). Ha NINCS meg a kifejezett kérés + tudomásulvétel pipa → a szülő SEMMIT nem fizet (14. cikk (4)).
- [ ] Fizetés előtti 2 pipa (kötelező, nem lehet előre bepipálva):
  HU: "Kérem, hogy a szolgáltatás az elállási határidő (14 nap) lejárta előtt azonnal induljon." + "Tudomásul veszem, hogy ha a 14 napon belül elállok, a már felhasznált percek arányos díját meg kell fizetnem, és a szolgáltatás teljes teljesítése után elállási jogomat elveszítem."
  ES: "Solicito expresamente que el servicio comience de inmediato, antes de que finalice el plazo de desistimiento de 14 días." + "Acepto que, si desisto dentro de los 14 días, deberé abonar la parte proporcional de los minutos ya utilizados, y que pierdo el derecho de desistimiento una vez el servicio se haya prestado por completo."
- [ ] Fizetés gomb felirata: "Fizetési kötelezettséggel járó megrendelés" / "Pedido con obligación de pago" (8. cikk (2)).
- [ ] Visszaigazoló e-mail a pipák tartalmával + ÁSZF + elállási tájékoztató (tartós adathordozó, 8. cikk (7)).
- [ ] ELÁLLÁS GOMB (2023/2673 irányelv, új 11a. cikk, 2026-06-19-től kötelező): "Elállás a szerződéstől itt" / "Desistir del contrato aquí" – jól látható, a 14 nap alatt végig elérhető (Fiókom + lábléc). Lépései: név, melyik csomag/előfizetés, e-mail → "Elállás megerősítése" gomb → automatikus visszaigazoló e-mail dátummal/idővel. A fióktörlés gomb NEM helyettesíti.
- [ ] Árak: áfával/IVA incluido kiírás a csomagok oldalon (HU+ES) – ellenőrizni. Euró HU-nak: EU-jog szerint OK; magyar árfeltüntetési szabály (4/2009 NFGM-SZMM r.) pénznem-kérdése NEM ellenőrzött → gestoría/HU könyvelő kérdés.
- [ ] (fix156) Jelenleg NINCS fizetési rendszer a kódban (nincs Stripe) → a fióktörlés most nem érint fizetést. Stripe bevezetésekor: fióktörlés = Stripe előfizetés automatikus lemondása is (különben tovább vonna le!).
- [ ] (fix156) ÁSZF 8. pont pontosítása (HU+ES): "a felhasznált tanulási percek arányában" (most: "ameddig rendelkezésedre állt"), + az e-mail mellé az online "Elállás a szerződéstől itt" gomb.
- [ ] (fix156) Elállás: a rendszer számolja ki a visszajáró összeget (fizetett × (1 − felhasznált perc / csomag perc)), admin oldalon 1 kattintás a Stripe részleges visszatérítéshez. Határidő: 14 nap az elállás beérkezésétől.
- [ ] (fix156) Csomagok oldal: az ár mellé "áfával" / "IVA incluido" (most egyik nyelven sincs kiírva). HU ÁSZF-ben sincs áfa-mondat (ES-ben van).
- [ ] (fix156) Admin számláló: nem spanyol EU-s vevők éves bevétele (a 10 000 €-s OSS-határhoz); figyelmeztetés 8 000 €-nál.
- [ ] (fix157) Fiókom oldalon 3 külön gomb: "Előfizetés lemondása" (nincs több levonás) · "Elállás a szerződéstől itt" (csak a vásárlástól 14 napig látszik, arányos visszatérítés) · "Fiók törlése" (marad; jelszó + figyelmeztetés: "Aktív előfizetésed van, a törlés azt is lemondja, a maradék perc elvész").
- [ ] (fix157) Elállás → automatikus e-mail Sándornak (Resend) a kiszámolt összeggel + admin "Jóváhagyom" gomb → Stripe részleges visszatérítés. Kezdetben mindig kézi jóváhagyás (pénz-kód), később esetleg automatikus kis összegnél.
- [ ] (fix157) HU oldalon forint ár? A magyar pénznem-szabály NEM ellenőrzött → legbiztosabb: HU-n Ft-ban árazni (Stripe tud HUF-ot). Gestoría/HU könyvelő döntse el.
- [x] (fix157→fix158 KÉSZ: AGENTS.md lett) Rövid PROJEKT_LEIRAS.md a repó gyökerébe (felépítés, fő fájlok, tilalmak, tesztelés) → minden új munkamenet olcsóbb, kevesebb keresés az 1 MB-os app.py-ban.
- [ ] (fix157) Fizetés előtt: automata teszt a pénzes utakra (fizetés, lemondás, elállás, visszatérítés, fióktörlés). Ellenőrizni: Railway-en milyen adatbázis fut (helyi teszt SQLite-on megy).
- [ ] (fix158) Gombok alatti magyarázó szöveg (Fiókom):
  Lemondás: "A hónap végéig használhatod, utána nem vonunk le többet. Visszatérítés nincs." / "Puedes usarlo hasta fin de mes; después no se cobra más. Sin reembolso."
  Elállás (csak 14 napig): "Azonnal megszűnik, a fel nem használt percek arányos részét 14 napon belül visszautaljuk." / "Se cancela ya; te devolvemos la parte proporcional de los minutos no usados en 14 días."
  Fióktörlés: "Minden adat törlődik (gyerekprofilok, haladás, album), az előfizetés is leáll. A számlákat a törvény miatt megőrizzük." / "Se borran todos los datos…; las facturas se conservan por obligación legal."
- [ ] (fix158) SZÁMLÁK MEGŐRZÉSE fióktörlés után is (spanyol könyvelési szabály, gestoríával pontosítani az évek számát). database.delete_parent_account NE törölje a számlákat; adatvédelmi tájékoztatóba + adatkezelési nyilvántartásba beírni (jogalap: jogi kötelezettség, GDPR 6(1)(c), 17(3)(b)).
- [x] (fix158) AGENTS.md frissítve projekttérképnek (régi: 2026-09-03).
- [ ] (fix158) Your Europe Advice levél elküldve? (forint, áfa-kiírás, arányos visszatérítés, számlamegőrzés vs. törlés) – a válasz alapján frissíteni.
- [x] (fix159) Látogatottság oldalon „Ma” (1 nap) nézet.
- [ ] (fix159) Élő adatbázis = PostgreSQL, helyi teszt = SQLite → a pénzes teszteket PostgreSQL-en is futtatni (pl. a próba adatbázis másolatán).
- [x] (fix161 KÉSZ: tölcsérben „Mintaleckét kezdett / Végigcsinálta”, évfolyamonként, forrásonként; /minta oldal is számít) MÉRÉSI VAKFOLT: a főoldali gomb már a mintaleckére visz, de a mintalecke oldalak (mintalecke_valaszt, mintalecke) NINCSENEK a _LATOGATAS_OLDALAK-ban, és a tölcsérben sincs „elkezdte / befejezte a mintaleckét” sor (a minta_vege esemény rögzül, de nem látszik). Pótolni: tölcsér = megnyitotta → mintaleckét kezdett → befejezte → regisztrált.
- [ ] (fix160) Látogatottság 11.12–16 (hirdetés nélkül): 38–63 látogató/nap, többség „közvetlen”, főoldalon medián 3 mp; Google csak 2–4/hét (új domain, SEO hónapok alatt hat). /login sok közvetlen belépés.
- [ ] (fix160) Sorrend: 1) spanyol szülői oldalak magyar szöveg-ellenőrzése (Gyerekeim, Fiókom, riport e-mail, regisztráció utáni lépések) 2) spanyol URL-ek (/es/precios stb. + átirányítás) 3) havi 1 hasznos blogcikk HU+ES 4) GEO: őszinte katalógus-bejegyzések (AI-eszköz listák, szülői fórumok nyílt bemutatkozással).
- [x] (fix162) Spanyol szülői oldalak ellenőrizve (Gyerekeim, Fiókom, gyerek hozzáadás/szerkesztés, feladatok, album, bolt, PIN, jelszó, regisztráció, belépés): nincs magyar szöveg. Hibák javítva: 1) a heti/napi szülői jelentés az ALAP_NYELV szerint ment (spanyol szülő MAGYAR levelet kapott volna) → most a gyerekek tanterve szerint; 2) tasak bontása után a régi magyar „Kártyák” listára vitt → most a Gyűjtőalbumra.
- [ ] (fix162) A Fiókom oldalon a 🧪 próbagombok magyarul vannak – csak próbaoldalon látszanak, élesen nem. Maradhat.
- [x] (fix163) SPANYOL URL-ek: /es/precios, /es/registro, /es/iniciar-sesion, /es/preguntas-frecuentes, /es/privacidad, /es/condiciones, /es/aviso-legal, /es/como-funciona, /es/clase-de-prueba(/1–6), /es/recuperar-contrasena, /es/blog/como-ayuda-la-ia-al-aprendizaje-de-los-ninos. A régi /es/csomagok stb. 301-gyel átirányít. Sitemap + hreflang + robots (/es/ privát oldalak tiltva) frissítve. Ki: nyelv_utvonal.SPANYOL_CIMEK = {}.
- [x] (fix163) HIBA JAVÍTVA: a spanyol oldalak kanonikus címe (canonical, og:url) eddig a MAGYAR címre mutatott → a Google a spanyol lapot a magyar másolatának tekintette. Most a spanyol címre mutat.
- [ ] (fix163) Élesítés után: Search Console → Sitemaps → sitemap.xml „Újraküldés”; 1–2 hét múlva megnézni, hogy a /es/precios stb. indexelve van-e (URL-ellenőrzés).
- [x] (fix164) Szülői oldalak spanyol címe: /es/panel, /es/mi-cuenta, /es/pin-parental, /es/hijos/nuevo (a gyerekek /children/… oldalai szándékosan maradnak – chat-kockázat, keresőnek láthatatlan). PIN utáni visszatérés: előtaggal, üres „?” nélkül.
- [x] (fix164) Levelek nyelve gyerek nélküli szülőnél: eddig MINDIG magyar (emlékeztető, keretlevél, jelentés) → most a regisztráció nyelve (erdeklodes_nyelv oszlop, ha üres). Korábban regisztrált, gyerek nélküli szülőknél nincs adat → magyar marad.
- [x] (fix165) Spanyol oldalon MINDEN látható cím spanyol: /es/hijos/5/clase, /es/hijos/5/tareas, /es/hijos/5/tienda, /es/hijos/5/editar, /es/salir, /es/idioma/hu, /es/baja/…, /es/confirmar/…, /es/restablecer-contrasena/…, /es/no-medir. A levelek linkjei is a levél nyelvén. A régi címek 301-gyel átirányítanak. Chat-teszt: az üzenetküldés útvonala működik (helyben csak az AI nem érhető el).
- [x] (fix165) HIBA: a spanyol oldalon az admin Feladat-próba listája üres volt (a csak-magyar „egyenlet” típus miatt hibára futott). Javítva.
- [ ] (fix166) SPANYOL FACEBOOK-OLDAL (Sándor holnap nyitja; másolni nem lehet, csak új oldal). ELŐTTE Claude: spanyol bemutatkozó szöveg + profil- és borítókép a meglévő spanyol képekből. HA SÁNDOR SZÓL, HOGY KÉSZ („kész a spanyol face”): 1) a spanyol oldal láblécében/linkjeiben a spanyol FB-oldal legyen (a magyar maradjon), 2) a forrás-mérésben külön látsszon (fb_fooldal_es), 3) og-kép/megosztás ellenőrzése spanyol linkkel.
- [ ] (fix166) Látogatottság nyelv szerint kettéválasztva (magyar vs. spanyol oldal) – IP NÉLKÜL: a meglátogatott oldal nyelve (/es/ előtag) alapján. Ország szerint csak ha kell: Cloudflare ország-fejléc (IP-t nem tárolunk), de akkor az adatvédelmi tájékoztatót is bővíteni kell.
- [ ] (fix166) Search Console: sitemap újraküldése = a „Új webhelytérkép hozzáadása” mezőbe beírni: sitemap.xml → Elküldés (külön gomb nincs). Utána URL-ellenőrzés: https://tutoriacademia.com/es/precios.
- [x] (fix167 KÉSZ) Diktálás/dictado feladattípus (1–4. o., HU+ES): a meglévő „hallas” típus felolvasását használná → Sándor OK-ja kell (felolvasás = hangos keret/költség).
- [x] ~~(fix166) Jorge: rövid üzenet~~ – ELVETVE (Sándor, 11-22: nem akarja zaklatni).
- [x] (fix167) TOLLBAMONDÁS / DICTADO feladat: Feladat-próba név „tollbamondás (diktálás)” / „dictado”, 1–4. osztály, magyar nyelv + Lengua (spanyol oldalon is működik). Felolvassa a mondatot (🔊 újrahallgatás ingyen, a böngésző tárából), a gyerek leírja, szóról szóra ellenőriz, megmondja a hiba fajtáját (nagybetű, írásjel, ékezet, ly/j, hosszú mássalhangzó; ES: b/v, h, ll/y, c/z/s, g/j), 1 javítás, utána megmutatja a jót. Ha ma elfogyott a felolvasás: nem indul, a tanár másik feladatot ad. Tanárnak megy: pontszám + hibalista.
- [ ] (fix167) Később: diktálásnál a hibalistát a szülői jelentésbe is („ezekben a szavakban hibázott”) – csak ha Sándor kéri.
- [ ] (fix167) Search Console: „Átirányítást tartalmazó oldal” = SZÁNDÉKOS (régi /es/csomagok → /es/precios, http → https). Nem kell javítani.
- [x] (fix168) Tollbamondás javítások: 💡 „Mutasd, mi a hiba” gomb (első hiba után; a beíró mező ALÁ írja szavanként: amit írt → ahogy helyes, a rossz betűk kiemelve); a szavak párosítása hasonlóság szerint (hoy ↔ Hoy); elsőre hibátlan mondatnál ünneplés („Szuper!”). Idegen nyelvórán is (HU és ES oldal), a célnyelven.
- [ ] (fix168) Kipróbálni valódi eszközön: iPhone (Safari) – az első automatikus felolvasást az iPhone letilthatja koppintás előtt; a 🔊 gomb működik. Android Chrome, Windows/Mac böngésző.
- [x] (fix169) Tollbamondás: a hibás szóban CSAK a rossz betű piros, és ahol betű/írásjel hiányzik, ott kis szaggatott „?” (nem az egész szó aláhúzva). Feladat-próbán idegen nyelvórán (angol/német/spanyol/francia) a próba mondata a tanult nyelven.
- [ ] (fix169) Ötlet (Sándor): a 💡 segítség lehetne fokozatos (1. nyomás: csak a hiba fajtája, 2.: a betű) – csak ha a gyerekeknél kell.
- [ ] (fix170) iPhone/iPad TESZT (Sándornak nincs ilyen eszköze): BrowserStack vagy LambdaTest ingyenes próba → valódi iPhone Safari. Ellenőrizni: főoldal + mintalecke kinézete; regisztráció; chat 🔊 felolvasás (az ELSŐ hang csak koppintás után szólhat – iOS szabály); hangos mód mikrofon-engedély és beszéd → szöveg; diktálás 🔊 + beírás; album, tasakbontás. A program NEM a böngésző beépített beszédfelismerését használja, hanem szerveroldali felismerést és hangfájlt – ez iOS-en megbízhatóbb.
- [x] (fix170) Diktálás: „figyeld meg a piros betűket / letras en rojo” (eddig „szavakat”). Javítási kör: 1. hiba → egyszer javíthat (💡 segítséggel is), 2. hiba → megmutatja a jót, tovább. HU és ES ugyanígy.
- [ ] (fix171) ‼️ NAGYON FONTOS – iPhone/iPad teszt BrowserStacken (lásd fix170 lista). Ha Sándor regisztrált: Claude lépésenként végigvezeti. Enélkül az iPhone-os/iPades szülőket elveszíthetjük.
- [ ] (fix171) ‼️ SPANYOL TANÁRTESZT (Sándor spanyolul nem tudja ellenőrizni → Claude olvassa el a teljes spanyol beszélgetéseket is, nem csak az AI-ellenőrzőt, és magyarul foglalja össze). Utolsó: 2026-11-11, gpt-5.4-mini, csak 3 óra → 5 biztos hiba (jó választ kijavított; válasz a kérdésben; „cuidar la comida”; 3-at ígér, 4-et mond). Terv: 1) Sándor megírja, mi a MODELL_TANAR a Railway élesen; 2) `python tanar_teszt.py --oldal es` (8 óra, ~1–2 €) az éles tanárral; 3) ugyanaz egy erősebb jelölttel → összevetés (ár + hibaszám); 4) a hibák javítása a spanyol promptban, KÜLÖN lépésben, majd UGYANAZZAL a paranccsal újramérés. Spanyol szempontok: spanyolországi spanyol (ordenador, vosotros, „cole”), LOMLOE-tartalom, évfolyamnak megfelelő, tizedesvessző, nincs magyar szó/szokás, a jó választ nem javítja ki.
- [x] (fix171) Spanyol Facebook-oldal szövegei megadva (név, kategória, ≤100 karakteres bemutatkozás, hosszú „Información” szöveg).
- [x] (fix172) tanar_teszt.py: spanyol oldalon GÉPI ellenőrzés is (tizedespont, latin-amerikai szavak, „ustedes”, magyar szó a spanyol órán). Az órák kiválasztása fix (seed 12345) → két tanármodell UGYANAZOKAT az órákat kapja, összevethető. Éles tanár: MODELL_TANAR nincs a Railway-en → a kód alapértéke: gpt-5.4-mini.
- [ ] (fix172) Kimi-ötlet, később: előre megírt „csapda-órák” (a gyerek tökéletesen válaszol → kijavítja-e; magyar szót ír; tizedes) – ha a sima teszt után még kell.
- [x] (fix173) SPANYOL TANÁRTESZT eredménye (2026-11-17, 8 óra, ugyanazok az órák): gpt-5.4-mini 12 biztos + 9 gyanús, 0,73 $, 2,8 mp/válasz · gpt-5.4 14 biztos + 12 gyanús, 6,8 mp/válasz, drágább. Gépi spanyol hiba (tizedespont, latin-amerikai szó, magyar szó) egyik sem. Döntés-javaslat: MARAD a gpt-5.4-mini. Claude átolvasta: a spanyol jó, főleg apró tükörfordítások; több „biztos” hiba a TESZT hibája volt.
- [x] (fix173) tanar_teszt.py javítva: a teszt-gyerek eddig NEM látta a „szám” feladat szövegét és az interaktív feladatok adatait (pl. csoportosítandó elemek) → téves „hiányzik a feladat” hibák. Most látja.
- [x] (fix173) Spanyol prompt: „esto se escribe así de corto” (tükörfordítás, a tanár szó szerint mondta) → „Con la fórmula… / En matemáticas se escribe así…”.
- [ ] (fix173) Újramérés UGYANAZZAL a paranccsal (`python tanar_teszt.py --oldal es`, gpt-5.4-mini) a javítások után.
- [x] (fix174 KÉSZ, HETENTE hétfőn 11:13) Modell-figyelő ütemezett feladat: OpenAI kivezetések/új modellek/árak → Sándornak értesítés; új modellnél tanárteszt-javaslat.
- [x] (fix174) Újramérés (13:42, gpt-5.4-mini): 13 biztos + 8 gyanús – DE 6 ebből a teszt hibája volt (a feladatadatokat JSON-ként mutatta → „technikai szemét”, „nyelvet váltott”). Javítva: olvasható felsorolás. „manejar” kivéve a latin-amerikai listából (Spanyolországban is jelent „kezelni”-t).
- [x] (fix174) FONTOS: a tanárteszt eddig a TANITO_PONTOS blokk NÉLKÜL mérte a tanárt, pedig élesen BE van („annyit sorolj, amennyit ígérsz”, „jó választ ne javíts ki”) → a „3-at ígér, 4-et mond” hibák részben ezért jöttek. Most a teszt is hozzáfűzi (TANITO_PONTOS=0 → nélküle).
- [x] (fix174) Spanyol TANITO_PONTOS blokk bővítve: természetes spanyolországi mondatok („mejor”, nem „más bueno”), good evening = buenas tardes / good night = buenas noches.
- [ ] (fix174) ‼️ SPANYOL MINŐSÉG – Sándor: a spanyol piac nagyobb, a minőség az első, tesztre max. ~20 € mehet. Következő: újramérés (8 óra, ~0,7 $), aztán TELJES spanyol kör `python tanar_teszt.py --oldal es --mind` (minden tárgy × évfolyam, becslés ~4–6 $) → Claude elolvassa, magyar összefoglaló, javítás, újramérés.
- [ ] (fix174) MARKETING spanyolul: Facebook-bejegyzések (spanyol oldal), rövid videók, Pinterest – terv + szövegek.
- [ ] (fix174) PLUSZ LECKÉK / óratervek a spanyol oldalra (oratervek/ csak HU 4. o. matek van) – mely tárgyak/évfolyamok elsőként?
- [ ] (fix174) SPANYOL KÁRTYÁK befejezése (26 kártya; 10 újra: Torres, Peral, Lorca, Las Casas, Elcano, Firnas, Azarquiel, Goya, Sorolla, Albéniz – Goya_2, Albéniz_2, Peral_2 elfogadva; Sorolla_3-on halvány „Fig. 22”). Képgenerálás pénzbe kerül – Sándor dönt.
- [x] (fix174) Felolvasás: a FŐ hang az Azure (Noémi / Elvira), az OpenAI gpt-4o-mini-tts csak tartalék. A diktálás költsége ezért az Azure árán megy (kb. ugyanannyi vagy kevesebb).
- [x] (fix175) Spanyol újramérés (14:53, gpt-5.4-mini, TANITO_PONTOS-szal): 4 biztos + 9 gyanús (előtte 12–13 biztos). Maradt: „¡Sí, verdad!”, „venir al juego” → prompt; „Hello! How are you?” válaszlehetőség hiányzott. Teszt-javítás: a felszólító feladat („Dime…”, „Mondj…”) nem számít „nincs kérdés”-nek; a listában lévő számok (🍎 4) is látszanak.
- [ ] (fix175) Teljes spanyol kör: `python tanar_teszt.py --oldal es --mind` (38 óra; becslés 3,5–12 $, Sándor egyenlege 16,09 $). Utána Claude elolvassa.
- [ ] (fix175) ÚJ FUNKCIÓ ötlet: a szülő NAPI tanulási időkorlátot állíthasson gyerekenként (most NINCS ilyen – Claude tévesen állította). Tanároknak/szülőknek (pl. Jorge) erős érv.
- [ ] (fix175) Árazás ötlet: „annyit fizet, amennyit tanul” – a perccsomagok (bono) már ilyenek; utólagos percdíj jogilag lehetséges, de bonyolultabb (kártya mentése, havi számla). Döntés fizetés előtt.
- [x] (fix176) TELJES spanyol kör (38 óra, 15:11): 37 biztos + 41 gyanús (~1 jelzés/óra, egy része téves). Tanár ára a jelentés szerint 3,50 $ gyorsítótár NÉLKÜL – a valós OpenAI-költség 1,15 $ volt (a gyorsítótár miatt). FONTOS VALÓDI HIBA: a tanári válaszok ~3%-ában (7/228) hiányzott a </FELADAT> → a gyerek nyers kódot látott. JAVÍTVA mindkét oldalon (_feladat_zar: a JSON végénél pótolja). A „magyar szó” gépi találat ennek a mellékterméke volt (a „FELADAT” szó).
- [ ] (fix176) A teljes kör AI-ellenőrzős listájának (37 biztos) átnézése Claude-dal típusonként → prompt-javítások, majd újra --mind.
- [ ] (fix176) LOMLOE kiírás: „Basado en el currículo de la LOMLOE (RD 157/2022)” rendben; NEM szabad: „oficial”, „homologado”, „aprobado por el Ministerio”. Oldalakon ellenőrizni.
- [x] (fix177) Teljes kör típusonként: 16 biztos „idegenszerű spanyol” (apró), 9 „technikai szemét” (főleg a hiányzó </FELADAT> – javítva fix176; plusz a teszt 350 karakternél levágta a feladatot → most 1200), 5 TÉNYBELI: „18 no es divisible entre 2” (!), kontrollkísérlet rossz példa, ever/never „sí”, levél erezete, „buenas noches, todos”.
- [ ] (fix177) TÉNYBELI botlások ellen ötlet: matek/természettudomány órán reasoning_effort „medium” a tanárnak (drágább, lassabb) – előbb tanárteszttel mérni (`--tantargy Matem --oldal es`).
- [x] (fix178) Spanyol matek (6 óra, low): 7 biztos + 8 gyanús. VALÓDI: a tanár mondat közben javítja ki magát („71 … 7 decenas … espera, aquí hay que mirar bien”), „Compueso”, „20, 30 = una decena”. Új kapcsoló: TANAR_EFFORT (low/medium/high, alap low) – a tanár gondolkodási ideje. Mérés: `$env:TANAR_EFFORT="medium"; python tanar_teszt.py --oldal es --tantargy Matem --mind` → összevetni a low-val (hibák + ár). Ha jobb: Railway TANAR_EFFORT=medium.
- [x] (fix178) Teszt: a táblán látható adatoknál nincs kulcsnév („szam 624” téves nyelvváltás-riasztás volt).
- [ ] (fix178) Facebook ES bemutatkozó (255 karakter): rövidített változat megadva, magyar tanterv említése nélkül.
- [x] (fix179) Kimi 2.7 javaslata alapján ELSŐ lépés (ingyenes, nem lassít): TANITO_PONTOS blokk (HU+ES) – „gondold végig előbb, ne javítsd ki magad a gyerek előtt, ellenőrizd a példák számait”. Tanárteszt gépi jelzés: [önjavítás]. TANAR_EFFORT kapcsoló marad, alap low (nem változtat).
- [ ] (fix179) Mérés: `python tanar_teszt.py --oldal es --tantargy Matem --mind` (low) → összevetni a 15:49-es 7 biztos hibával. Ha marad tárgyi hiba: 2. lépés – olcsó ellenőrző hívás csak matek/természettudomány órán (Kimi ötlete), VAGY TANAR_EFFORT=medium csak matekra; mindkettőnél a válaszidőt mérni.
- [ ] (fix179) Kimi „temperature 0,2” ötlete: a gpt-5.4-mini gondolkodó modell, ott (tudomásunk szerint) a temperature nem állítható → nem alkalmazható. Helyesírás-ellenőrző (LanguageTool): 228 válaszból 1 elírás – most nem éri meg.
- [x] (fix180) Matek-újramérés (17:08, low, önjavítás-tiltással): önjavítás 0 (MŰKÖDIK). 11 biztos, ebből ~4 a teszt hibája (a választós feladat KÉRDÉSÉT a teszt-gyerek nem látta – javítva). Valódi: magabiztos tévedés („531 > 528, porque 1 unidad es más que 8”), criba pontatlan, rossz feladattípus (6430 felbontása → dobókocka; „¿Cuánto vale IX?” → „Escribe 9”), idegenszerű „¿qué cifra vale las centenas?”. Szabályok bővítve (HU+ES): bizonytalan példát ne állíts; összehasonlításnál az első eltérő számjegy; a FELADAT pontosan azt kérje, amit a kérdés.
- [ ] (fix180) Következő mérés: low újra (`--tantargy Matem --mind`), majd medium (`$env:TANAR_EFFORT="medium"`) → döntés a válaszidő és a hibák alapján.
- [ ] (fix180) SEO (Cursor fix152/153: címek, JSON-LD, spanyol blog) Sándor szerint NINCS élesen – ellenőrizni: `git status`, `git log --oneline -5`, `git log origin/main --oneline -5`.
- [ ] (fix180) Facebook ES „Hivatkozások”: „Prueba una clase gratis” → https://tutoriacademia.com/es/clase-de-prueba
- [x] (fix181) MATEK low vs medium (spanyol, 6 óra, fix180 után): low 17:28 → 12 biztos (köztük TÁRGYI: „0–5-re végződő lefelé kerekít”, „7.041-ben nincs tízes”, „a négyzet kétszer szorozza önmagát”, és újra önjavítás „espera”), 2,9 mp; medium 17:32 → 4 biztos, 0 önjavítás, 5,8 mp, ár +13% (0,654 vs 0,579 $). Új kapcsoló: TANAR_EFFORT_MATEK (csak matekórán). JAVASLAT: Railway (proba+main) TANAR_EFFORT_MATEK=medium.
- [ ] (fix181) Más tárgyakra (Conocimiento, Lengua) is mérni a medium-ot, ha ott is maradnak tárgyi hibák.
- [ ] (fix181) „OKOS TANÁR” ötlet (Sándor): gyerekenkénti tanulóprofil – a visszatérő hibák (EREDMENY:rossz, diktálás hibalista) eltárolva, és a promptba: „ebben gyenge, magyarázd másképp (rajz, példa, lépésekre bontva)”. Nagyobb fejlesztés, előbb terv.
- [x] (fix181) Facebook ES hivatkozás: a főoldal (https://tutoriacademia.com/es/) – NEM a /es/pin-parental… cím (az belépés utáni oldal).
- [x] (fix182) TANAR_EFFORT_MATEK most matek ÉS természettudomány (Conocimiento, Ciencias, Fizika, Kémia, Biológia, Környezet, Földrajz) órán hat. Railway-en MÉG NINCS beállítva → most mindenhol low.
- [x] (fix182) Éles ES főoldal ellenőrizve: minden link spanyol (/es/precios, /es/registro, /es/clase-de-prueba…). A „Salir” → /es/pin-parental?tovabb=/es/salir SZÁNDÉKOS (kilépéshez szülői PIN kell, hogy a gyerek ne lépjen ki).
- [ ] (fix182) ES főoldal lábléc Facebook-linkje még a MAGYAR oldalra mutat (profile.php?id=61594854042337?) → a spanyol FB-oldal címére cserélni (Sándor küldje el a spanyol oldal linkjét).
- [ ] (fix182) Spanyol hirdetés: Sándor küldje a két magyar videó hirdetési eredményét (Hirdetéskezelő: megjelenés, kattintás, CTR, kattintásonkénti ár) → a jobbat spanyolul elkészíteni. Előtte ajánlott: iPhone-teszt (BrowserStack).
- [x] (fix183) Spanyol lábléc Facebook-link → a spanyol oldal (profile.php?id=61596506557900), a magyar marad. A „?tovabb=” paraméter a spanyol címekben „?volver=” (a régi is működik). Alaposabb tanár (TANAR_EFFORT_MATEK) HANGOS módban NEM kapcsol be (élőszóban a 6 mp csend sok).
- [ ] (fix183) Railway: TANAR_EFFORT_MATEK=medium a PROBA service-nél is (élesen Sándor beállította 11.17).
- [ ] (fix183) Hirdetés: a kampánylista nem mutatja videónként – a kampányon belül „Hirdetések” fül kell (melyik videó hány kattintás). Eddig: kattintás olcsó (0,07–0,09 €/érkezés), a gond a regisztráció.
- [x] (fix184) Esti (anyukás) videó SPANYOLUL kész: kinézet képek/facebook/hirdetes/tutoria_reel_este_es.mp4 (18 mp, 4:5). Szövegek: „Ha sido un día largo. / Sin fuerzas. / Y aún quedan los deberes… / El profe de TutorIAcademia se sienta con tu hijo. / Explica paso a paso y espera su respuesta. / Mientras, tú descansas. / Y por correo ves qué ha aprendido. / 120 minutos gratis, sin tarjeta, tutoriacademia.com/es”. Képernyő: valódi spanyol áramkör-feladat. Javítva a magyarhoz képest: „TutorIA” → „TutorIAcademia”.
- [ ] (fix184) Zsiráfos videó SPANYOLUL: a régi összerakó szkript nincs meg → újra kell építeni: spanyol képernyőfelvételek (csoportosító „polc”, kutatói adatlap, igaz/hamis), a táblán „1–8. osztály” helyett „1.º–6.º”, csoportok: 1.º–3.º / 4.º–6.º, záró: „Profesor particular con IA · 1.º–6.º de Primaria”.
- [ ] (fix184) iPhone-teszt (BrowserStack, iPhone 15 Pro, iOS 17, Safari): a spanyol főoldal RENDBEN. Ingyen eszközönként 1 perc → következő eszközökön: /es/clase-de-prueba/2 végig, majd /es/registro.
- [ ] (fix184) ELLENŐRIZNI: a chat felső sávja kb. 1000 px szélességnél (fekvő tablet) összenyomódik („N… Matemáticas / Profesor de IA / Nivel 1 / Quedan 180 minutos…” egymás alatt) – helyben, próbagombokkal láttam; élesen, tableten megnézni.
- [x] (fix185) Zsiráfos videó SPANYOLUL kész: kinézet képek/facebook/hirdetes/tutoria_reel_zsiraf_es.mp4 (26 mp, 4:5). „No es tu hijo quien tiene que llegar a la pizarra. / Aquí la pizarra se adapta a él.”, táblán „1.º–6.º PRIMARIA”; „Para los pequeños · 1.º–4.º – Jugar en la estantería”; „Para los mayores · 5.º–6.º – El mismo tema, como ficha de investigación”; „¿Verdadero o falso? – Ve al instante si ha acertado — y también por qué.”; záró: „Profesor particular con IA · 1.º–6.º de Primaria · Explica a cada niño a su medida · Pruébalo gratis · tutoriacademia.com/es”. Valódi spanyol feladat-képernyők a programból. Összerakó: Claude felhőben (reel_zsiraf_es.py, cap.py).
- [x] (fix185) HIBA a spanyol feladatokban (videókészítés közben derült ki): a játékbolt felirata („¡Saca los juguetes de la cesta…”) túl hosszú volt, rácsúszott a kártyákra → „¡Pon los juguetes en la estantería!”; a kutatói táblán telefonon az „invertebrado” kilógott → törik, kisebb betű.
- [x] (fix185) Meta „Követés” (képpont/Pixel): NEM kapcsoljuk be – „nincs követő süti” ígéret; a saját mérésünk a Facebook-forrást enélkül is látja.
- [ ] (fix185) BrowserStack: a SmartBear (BitBar) oldal NEM a BrowserStack – a browserstack.com/users/sign_in → Live.
- [x] (fix186) Látogatottság NYELV SZERINT (Sándor 11.16-án kérte): a napi táblában „ebből 🇪🇸” oszlop, a tölcsér alatt Magyar/Spanyol sor (látogató, mintalecke, reg. oldal, regisztrált). IP nélkül: az /es/ előtagot tároljuk az útvonalban. 11.18 előtti adatoknál a spanyol nem látszik külön (akkor még nem tároltuk).
- [x] (fix186) iPhone + iPad teszt (BrowserStack): a főoldali gyakorló feladat (mintalecke) rendben. Hang nem tesztelhető így.
- [x] (fix187) ELLENŐRIZVE: a hirdetés címe JÓ (https://tutoriacademia.com/es, Sándor képe). A gyanú nem igaz; a mai „magyar” szám oka: a látogatók a fix186 feltöltése ELŐTT jöttek. Eredeti gyanú (11.18-i adat): a hirdetésből (forrás „fb”) 22 látogató jött, mind a „/” oldalra, és átlag ~1 mp után eltűntek. Ha a hirdetés „Webhely URL-je” https://tutoriacademia.com/ (előtag nélkül), a spanyol szülő a MAGYAR főoldalt látja. Helyes cím: https://tutoriacademia.com/es/ . Sándor ellenőrzi a Hirdetéskezelőben. Holnapi letöltésben az „ebből 🇪🇸” oszlop megmutatja (a fix186 óta /es-t is tárol).
- [ ] (fix187 ötlet, NEM kész) Biztonsági háló: ha valaki előtag nélküli „/”-re jön, nincs még nyelvválasztása és a böngészője spanyol → átirányítás /es/-re. Csak Sándor OK-ja után.
- [x] (fix187) Látogatásszámláló: a Facebook app / böngésző ELŐTÖLTÉSE (X-Purpose/Purpose/Sec-Purpose: preview/prefetch/prerender) nem számít látogatónak. Ok: a hirdetésből jövők ~1 mp-es „látogatása” lehet előtöltés is.
- [ ] (fix187) Csütörtök/péntek: a Hirdetéskezelő „Linkkattintások” / „Céloldal-megtekintések” számát összevetni a mi „fb” látogatószámunkkal és az „ebből 🇪🇸” oszloppal. Ha a mi számunk jóval nagyobb → még mindig előtöltés/robot; ha a céloldal-megtekintés kicsi a kattintáshoz képest → lassú/nem nyílik meg az oldal a FB appban.
- [ ] (fix188) Fizetés-előkészítés: Sándor döntése 11.18 – VÁR, amíg nincs feliratkozó.
- [ ] (fix188) ÚJ FELADATOK A LECKÉK ALAPJÁN – sorban évfolyamonként (1→6), mindig megnézni, hogy a magyar leckében is benne van-e, és ha igen, oda is. NINCS „célkorosztály”: 1–6 egyformán fontos. Matek 1.º–2.º hiányok (11.18 lista): >/</= összehasonlítás (krokodil), helyzet (encima/debajo/dentro/fuera), alakzatok síkidom/test, színes mintasor (ABAB), mérlegen nehezebb/könnyebb, mérés nem szabványos egységgel (gemkapocs/arasz), strigulás számlálás (recuento, 1. o.), írásbeli összeadás-kivonás átvitellel (2.º; HU 3.), biztos/lehetséges/lehetetlen (zsák golyókkal). Már van: helyiertek, sorozat, szamkocka, kockak, beka, ora, penz, naptar, villam, csop, tukor, robot, diagram, zokni, becsles.
- [ ] (fix188) Chalkie-ötletek (chalkie.ai, tanároknak szóló AI): (1) főoldalon azonnal kipróbálható mini-feladatok gombokkal, regisztráció nélkül (pl. „🐊 ¿Mayor o menor?”) – a widgetek a böngészőben futnak, AI-költség nincs; (2) a „tantervhez igazítva” (LOMLOE / NAT) ígéret jól látható helyen a főoldal tetején; (3) kinyomtatható feladatlap a szülőnek a lecke után (PDF). DÖNTÉS 11.18: (1) elvetve – ugyanaz, mint a mintalecke; (2) megvan már mindkét oldalon („iskolai anyaggal” / „temario escolar”); (3) most nem – sokszorosítható, bevételt vihet el.
- [x] (fix188) KROKODIL feladat kész (Feladat-próba: krokodil; matek 1–4. évf.; MAGYAR ÉS SPANYOL oldalon is). <, =, > két szám közé; 10-ig pöttyök; rossz válasznál tipp (először a tízeseket… / primero las decenas…); 2. hiba után megmutatja és továbblép. Sándor kérésére szebb krokodil (rajzolt fej, fogak, víz) – EZ IS GAGYI (Sándor 11.18). fix190: a krokodil kivéve a tanár listájából (a kód megvan, app.py-ban kikommentezve). Új rajz kell: AI-kép (krokodil tátott szájjal + csukott szájjal, átlátszó háttér), mint az elolj cicájánál (static/figurak/jelenet). Sándor engedélyére vár (képgenerálás szünetel a költség miatt).
- [ ] (fix188) Sándor: a spanyol oldalon a Feladat-próbában nem találta a krokodilt. Helyben működik (/es/... &proba=krokodil). Újra megnézni a proba oldalon, ha nincs: képernyőkép.
- [x] (fix190) VISSZAVONVA, nem került fel – a „Hol van?” (holvan) duplikálta a meglévő elolj feladatot, és gagyi volt (Feladat-próba: holvan; matek 1–2. évf.; MAGYAR ÉS SPANYOL oldalon is). Asztal + doboz; a gyerek oda koppint: asztal tetejére / alá, doboz belsejébe / mellé (encima de / debajo de / dentro de / al lado de). Rossz válasznál elmagyarázza a szót.
- [ ] Következő feladat a listából: síkidom vagy test (kör, négyzet… / kocka, gömb).
- [x] (fix188) Látogatók térképe: NEM kell kódolni – Hirdetéskezelő → Bontás → Kiszállítás → Régió. (Az ott látott számok ELÉRÉS/MEGJELENÉS = hányan LÁTTÁK a hirdetést, nem hányan kattintottak.)
- [x] (fix188) „Magyar látogató nő” – kivizsgálva (11.18 13:54-es letöltés): a fix186 él (délután 4 spanyol látogató már spanyolként számolva); a „magyar” növekedés a „/” és „/login” oldalra jövő közvetlen (robot) látogatók. A hirdetésből jövők („fb”) 22→25.
- [x] (fix190) A TEENDOK.md visszaállása NEM Sándor hibája (a Cursor 3 napja nincs nyitva). Claude oldalán történt (a fájlírás egy régebbi változatot írt vissza). Mostantól Claude minden írás előtt és után ellenőrzi a fájlt. Eredeti, téves feltételezés: egy korábbi változatra (11.18) – valószínűleg nyitva van egy szerkesztőben (Cursor), ami ráírja a régit. Sándor: zárja be a TEENDOK.md fület, mielőtt Claude ír bele.
- [x] (fix190) „Hol van?” – a meglévő ELOLJ (cica, asztal, doboz, valódi képek) feladatot használjuk: mostantól MATEKÓRÁN is (1–5. évf.), a gyerek SAJÁT nyelvén („A cica az asztal alatt van.” / „El gato está debajo de la mesa.”). Nyelvórán változatlan (a tanult nyelven). Feladat-próba: elolj. Magyar és spanyol oldalon is.
- [ ] Meta „Linkkattintások”: Hirdetéskezelő → Kampányok → a kampány sorában az „Eredmények” oszlop (Forgalom kampánynál ez a link- vagy céloldal-kattintás), vagy Oszlopok → „Teljesítmény és kattintások”.
- [x] (fix191) SÍKIDOM VAGY TEST? feladat kész (Feladat-próba: alakzat; matek 1–3. évf.; MAGYAR ÉS SPANYOL oldalon is). Rajzolt alakzatok két csoportba: síkidom LAPOSAN (kör, négyzet, háromszög, téglalap), test TÉRBELIEN, árnyékkal (kocka, téglatest, gömb, henger, kúp). A csoportosító feladat működését használja. Tipp a kártyák alatt.
- [ ] (fix191) KROKODIL – rendesen, AI-képpel (Sándor 11.18: „nem vetjük el, csináljuk meg normálisan”). Sándor futtatja: python krokodil_kepek.py --jeloltek → --valaszt N → --jovahagy → git add static/figurak/krokodil. Utána Claude beépíti a képeket a DM.krokodil-ba (tátott/csukott, tükrözés a < > jelnél), és visszakapcsolja a krokodil sort az app.py-ban.
- [x] (fix191) Meta 11.18: 16 linkkattintás; nálunk 25 „fb” látogató. A különbség oka valószínűleg az előtöltés (fix187 ezt szűri, ha már élesben van) és hogy egy ember a FB-appból és a böngészőből is megnyitja. Pénteken újra összevetni.
- [x] (fix191) Az elolj (cica) matekon: a LOMLOE 1.º matek „Sentido espacial” része (dentro, fuera, encima, debajo), a NAT 1–2. o. matekban „tájékozódás térben” – ezért van matekon.
- [x] (fix192) Szintkérdés (Sándor: „ez nem 1. osztályos?”): a tanterv szerint IGEN 1–2. osztályos. NAT kerettanterv 1–2.: „Mennyiségi viszonyok jelölése nyíllal vagy a <, >, = jelekkel”; „különbséget tesz testek és síkidomok között”. LOMLOE 1.º: „mayor que, menor que”; „círculo, cuadrado… cubo, esfera”. DE a SZÖVEG volt túl nehéz egy 6 évesnek → egyszerűsítve: alakzat csoportjai „✏️ síkidom (lerajzolod)” / „✋ test (megfogod)”, tipp: „Lapos, mint a papír? Akkor síkidom. Kézbe tudod venni? Akkor test.” Krokodil: „A krokodil mindig a nagyobbat eszi meg. Melyik jel kell?”
- [ ] (fix192) KROKODIL „=” jel – Sándor: a csukott száj nem elég ötletes. Javaslatok: (A) a krokodil egyensúlyban lévő MÉRLEGET tart – „ugyanannyi”; (B) két egyforma halat tart, nem tud választani; (C) a két szám alatt egyforma magas pöttyoszlop + a krokodil vállat von. DÖNTÉS (fix193): MÉRLEG, ÁLLÓ krokodillal (a hal Sándornak tetszett, de morbid). A krokodil_kepek.py --valaszt N már a mérleges képet is legyártja (merleg.png → merleg.webp).
- [ ] (fix192) VÁLASZIDŐ (Kimi tanácsai, 11.18) – Claude értékelése: a 6 mp CSAK írásos matekórán van (TANAR_EFFORT_MATEK=medium; low 2,9 mp, medium 5,8 mp volt a tanárteszten), hangmódban low marad. A többlet nagy része a modell GONDOLKODÁSA az első szó előtt, ezért a streaming itt keveset hozna, ráadásul a számellenőrzés és a <FELADAT> javítás a TELJES válaszon fut – streamelve a gyerek az ellenőrzés előtt látná a szöveget. A prompt-cache már mérve van (Railway napló: [CACHE] … %), az előzmény 20 üzenetre van vágva. Következő lépés, ha kell: tanárteszt mérje külön az első szó idejét és a teljes időt (kb. pár cent).
- [x] (fix193) Alakzat csoportnevek újra (Sándor nem értette a „lerajzolod/megfogod”-ot): „📄 síkidom: lapos” / „📦 test: kézbe veszed”; ES „📄 plana: lisa” / „📦 cuerpo: se coge”.
- [ ] (fix193) Railway alvás: NEM a fiók Settings menüjében van, hanem a SZOLGÁLTATÁSNÁL: projekt → a web szolgáltatás kártyája → Settings fül → „Serverless” (régebben „App Sleeping”) kapcsoló. Legyen KI.
- [x] (fix194) Railway „Serverless” ki van kapcsolva (Sándor ellenőrizte 11.18) – a hidegindítás nem lassít.
- [x] (fix194) KROKODIL AI-képekkel beépítve (Feladat-próba: krokodil; matek 1–4.; MAGYAR ÉS SPANYOL): a jó jel után a krokodil kiemelkedik a vízből, és a nagyobb szám felé BEKAP (csukott → tátott kép, kis rugózás); „>” tükrözve; „=”: álló krokodil egyensúlyban lévő mérleggel. Sándor választotta az 1. jelöltet. A tanár listájában újra bekapcsolva.
- [ ] (fix194) Sándor: python krokodil_kepek.py --merleg-ujra → --jovahagy → git add static/figurak/krokodil (a képek NÉLKÜL ne kerüljön fel az app.py/chat.html!).
- [x] (fix195) Krokodil: kisebb (186×100) és lejjebb került, az orra nem lóg bele a kártyába (Sándor képe, 11.18). Sándor: tetszik a gyerekeknek is.
- [ ] (fix195) HANGMÓD + 1–2. OSZTÁLY (Sándor kérdése): a feladat hangmódban is megjelenik, a tanár hangosan bevezeti, a gyerek koppint, az eredmény a tanárhoz megy, aki hangosan reagál. DE a feladat SAJÁT szövegeit (felső utasítás, „Még nem…” tipp, a végén a dicséret) NEM olvassa fel – egy olvasni nem tudó elsős ezeket nem érti. Javaslat: hangmódban (és/vagy 1–2. évf.-on) ezeket a rövid szövegeket a felolvasó mondja ki (a rövid feladathangok a csomag hangidején túl is szólnak; napi keret 30 000 karakter/gyerek). Hanghoz nyúl → Sándor OK-jára vár. → fix196: Sándor OK-t adott, CSAK PRÓBAOLDALON: hangmódban a feladat visszajelzéseit (D.jelez – tipp, dicséret, magyarázat) a felolvasó kimondja (max. 200 karakter). Élesre (main) kapcsolás: a chat.html-ben a D.hangosan sorból a {{ proba_oldal|tojson }} feltételt kell kivenni – Sándor döntése után.
- [x] (fix196) ÖT ÚJ 1–2. OSZTÁLYOS MATEKFELADAT (mind MAGYAR ÉS SPANYOL oldalon is):
      mintasor – színes gyöngysor folytatása (matek 1–3.)
      nehezebb – kétkarú mérleg, melyik nehezebb; lufi–tégla: „a nagy dolog nem mindig nehéz” (matek 1–3.)
      gemkapocs – ceruza hossza gemkapcsokkal (matek 1–2.)
      strigula – állatkák megszámolása strigulával táblázatba, melyikből van a legtöbb (matek 1–3.)
      esely – biztos / lehetséges / lehetetlen, golyók üvegben (matek 1–4.)
  Kihagyva, mert MÁR VAN: írásbeli összeadás-kivonás átvitellel = a meglévő „szamolo” (oszlopos) feladat.
- [ ] Következő kör (matek 2.º / 2. o.): óra – megvan (ora); pénz – megvan (penz, euróval is?) – ellenőrizni; szorzás 2,5,10 – megvan (villam, csop). Utána: magyar/lengua 1–2. o. leckék feladatai.
- [x] (fix197) Mérleg (nehezebb): VÍZSZINTESEN indul, a gyerek tippel, a koppintás után billen le (Sándor kérése). Rossz tippnél megmutatja és továbblép.
- [x] (fix197) Strigula LÉPÉSENKÉNT (Sándor: egy 6 éves nem érti): előbb csak a katicák, aztán a pillangók, végül a méhek; a táblázatban az aktuális sor sárgán kiemelve; ha rossz állatra koppint: „Most még csak a katicákat számoljuk!”.
- [x] (fix197) HANGMÓDBAN (csak próbaoldal) 🔊 gomb a feladat utasítása előtt – a nem olvasó gyerek meghallgathatja (a gombnyomásra az AKTUÁLIS szöveget mondja). Minden új típusú (DM) feladatnál.
- [ ] (fix197) GÉPEN EGÉRREL egy 6 éves nehezen boldogul – minden koppintós feladatnál igaz. Javaslat: 1–2. osztálynak telefon/tablet ajánlása a szülőnek (GYIK / regisztráció után tipp); vagy gépen + hangmódban + 1–2. o. a tanár inkább szóban kérdezzen. Sándor dönt.
- [ ] (fix197) Hangmód próbája: a próbaoldalon a chat fejlécében a „🧪 Hangkeret: ELFOGYOTT/VAN” gombbal visszakapcsolható. Ha VAN-t mutat, és mégis elfogyott → a teszt csomag hangos ideje fogyott el, szólni Claude-nak.
- [x] (fix198) Hangmódban (próba) a feladat utasítását MAGÁTÓL is felolvassa – a tanár beszéde UTÁN (nem beszélnek egymásra); ha a tanár nem szólal meg, 7 mp múlva. A 🔊 gomb megmarad az újrahallgatáshoz.
- [x] (fix198) Mérleg alap-párjai: kivéve az elefánt–egér és cica–egér (ez nem matek, hanem köztudás). Helyette olyan párok, ahol a MÉRET becsap: lufi–tégla, toll–alma, ananász–lufi, labda–ananász. (LOMLOE 1.º „pesado y ligero”, NAT 1–2.: tömeg összehasonlítása.) Ötlet később: hány kocka tart egyensúlyt egy almával (nem szabványos mértékegység).
- [x] (fix198) Gép + egér + 1–2. o.: a strigulát és a koppintós feladatokat szóban NEM lehet (Sándor: belekeveredik) → marad a javaslat: 1–2. osztálynak telefon/tablet (szülői tipp). Sándor dönt, hova kerüljön.
- [x] (fix198→fix199 KÉSZ) INNOVATÍV FELADATOK más országokból: cseresznye-számolás (Japán, tízes átlépés, 1. o.), szalagmodell szöveges feladathoz (Szingapúr, 2–6. o.), szorobán / számológolyós abakusz (Japán–Kína, helyiérték, 1–4. o.), rácsos szorzás (India, 4–5. o.), „Jósold meg, aztán nézd meg!” kísérletek – úszik vagy elsüllyed (japán természettudomány-óra, 2–6. o.), daru–teknős fejek–lábak fejtörő (Japán, 4–6. o.).
- [x] (fix199) HAT INNOVATÍV FELADAT (mind MAGYAR ÉS SPANYOL oldalon is; Feladat-próba név → tananyag):
      cseresznye – japán „sakuranbo”: összeadás 20-ig tízes átlépéssel, tízes kerettel (matek 1–2.; HU 1. o. 20-as számkör, ES 1.º sumar hasta 20)
      szalag – szingapúri szalagmodell szöveges feladathoz: előbb a rajzon megmutatja, mit keresünk, aztán számol; egesz / resz / tobb (matek 1–6.; ES 2.º problemas, HU szöveges feladatok)
      szoroban – japán abakusz, helyiérték (matek 1–4.; HU helyiérték 1–4., ES 1.º–2.º decenas, centenas)
      racsszorzas – indiai rácsos szorzás, átlós összeadás átvitellel (matek 3–6.; HU 4. o. írásbeli szorzás, ES 3.º–4.º multiplicación)
      uszik – „Jósold meg, aztán nézd meg!”: úszik vagy elsüllyed (környezet / Conocimiento / fizika 1–7.); a meglepő tárgyak: szőlőszem elsüllyed, farönk úszik, jég úszik
      fejlab – japán „tsurukame-zan”: csirkék és nyuszik, fejek és lábak (matek 4–6.; problémamegoldás, az egyenlet előfutára)
- [x] (fix199) Hangmód (próba): az utasítást NEM olvassa fel újra, ha a tanár utolsó üzenete már tartalmazza a szavai többségét (Sándor: „sokszor az oktatás részben is benne van”).
- [ ] (fix199) Feladat-próba: a próbában csak a feladat látszik, magyarázat nélkül – élesben a tanár előbb tanít, aztán adja a feladatot. (Sándor kérdése, válasz megadva.)
- [x] (fix200) ÉRTHETŐBB FELADATOK (Sándor 11.18: „a 9 éves sem érti”, „túl gyorsan vált”, „ne írjuk bele, hogy japán”):
      • PÉLDA a feladat előtt („Nézd meg, hogyan kell!”), a program magától lejátssza, aztán „Most te jössz! ▶” / „↺ Még egyszer”: cseresznye (9+4), golyós számoló (7, aztán 23), rácsos szorzás (mit hova kell írni).
      • TOVÁBB GOMB a körök között (nem vált magától): úszik, mérleg, biztos/lehetséges/lehetetlen, cseresznye, golyós számoló.
      • cseresznye: a kék golyók a dobozban beköltöznek a tízes keretbe; kérdés: „Hány üres hely maradt?” – nem kell fejben bontani.
      • golyós számoló: 2 rúd, ha a számok 100 alattiak; rudak fölött a nevük, alattuk a rúd értéke; jelmagyarázat (5 / 1).
      • rácsos szorzás: LÉPÉSRŐL LÉPÉSRE vezetve – sárga négyzet: „Mennyi 4 × 6?”, sárga ferde sáv: „4 + 1 = ?”, átvitel kiírva.
      • úszik: „a szőlő” (a kép egy fürt), a magyarázat kint marad, amíg a gyerek tovább nem lép.
      • csirkék és nyuszik: egész testes állatok, alattuk „2 láb / 4 láb”, egyszerűbb szöveg, nincs „japán”.
      • Ország nevét (japán, indiai, szingapúri) sehol nem írjuk ki a gyereknek, a tanár leírásából is kivéve.
- [ ] (fix200) Szalagmodell: még nincs előtte példa – ha Sándor szerint kell, ugyanígy.
- [x] (fix201) A PÉLDA nem vált magától: a gyerek lépteti (Példa 1/3 … Tovább ▶), a végén „Megpróbálom! ▶” és „↺ Még egyszer” (a „Most te jössz” furcsa volt, mert a gyerek nyomja).
- [x] (fix201) Szalagmodell: nincs több „koppints a részre” lépés (nem volt egyértelmű) – a rajzon piros ? van, alatta azonnal a számbillentyű; ELŐTTE PÉLDA (5 és 2, ugyanolyan fajta feladat). Magyar mondatok javítva: „Hány almája van Bencének?”, „Hány almájuk van összesen?”, „Bencének 3-mal több van.”
- [x] (fix201) Rácsos szorzás: rossz válasznál a segítség FELÜL, pirossal látszik (pl. „Nem 12. Segítség: 4 × 6 = 4 + 4 + 4 + 4 + 4 + 4 = ?”), 3. hiba után a jó szám.
- [x] (fix201) Évfolyamok (Sándor: a szorobán inkább nagyobbaknak): golyós számoló 2–5., rácsos szorzás 4–6., szalagmodell 2–6., úszik 1–6. Az évfolyam azt jelenti, MELYIK osztálynál adhatja a tanár – nem nehézségi fokot.
- [x] (fix201) LOMLOE / NAT kérdés (Sándor): a tanterv azt mondja meg, MIT kell tanulni (tartalom, évfolyam), a módszert a tanárra bízza. A tízes keret, golyós számoló, szalagos rajz a spanyol és a magyar tankönyvekben is megvan (pl. Spanyolországban az ABN- és a szingapúri módszer elterjedt). Ezért nem ellentmondás – csak a tartalom és az évfolyam stimmeljen. (Nem jogi tanács.)
- [ ] (fix201) Hangmódos felolvasás: helyben MŰKÖDIK (hangmódban 7 mp után felolvassa az utasítást, rossz válasznál a tippet). Sándor nem hallotta → próbálja így: proba oldal, HANGOS MÓDRA váltva, „🧪 Hangkeret: VAN”, Feladat-próba: krokodil, vár 7 mp-et. Ha így sem szól: szólni.
- [ ] (fix201) Ötlet (Sándor): úszik-feladatnál a gyerek is indokoljon („Miért úszik? a) könnyű az anyaga b) nagy”) – később.
- [x] (fix202) A PÉLDÁK MEGMUTATJÁK, nem csak leírják (Sándor: „gyerekaggyal nem érthető, csak leírás van”):
      • golyós számoló: KEREK golyók (eddig lencse alakú volt – „ez nem golyó”); a példában egy 👆 kéz odamutat, és a golyó odacsúszik; jelmagyarázat „fent: 5 / lent: 1”.
      • rácsos szorzás: a példa egy valódi szorzást tölt ki lépésenként (23 × 4): nyilak a két számtól a négyzetig, beíródik 12 → 1 | 2, aztán a sárga sávok összege, végül 92.
      • szalagmodell: a szalag KOCKÁKBÓL áll, minden kockában a tárgy képe (🍎/⭐/🔵) – „minden kocka 1 alma”; a példa szövege gyerekes és kérdéssel zárul („Hány almája van Bencének? Megszámoljuk az ő szalagját: 5 + 2 = 7.”).
      • úszik: a magyarázat egy KÉPPEL: ugyanakkora darab tárgy és víz a mérleghintán – amelyik nehezebb, az lent van; szöveg: „Képzeld el: egy kő és ugyanakkora víz. A kő a nehezebb…”.
      • tízes átlépés (cseresznye): a cseresznye helyett a kék szám kettébontása KÉK körökkel, „be” / „kint” felirattal (Sándor: cseresznyét mutatunk, lejjebb golyót).
- [x] (fix202) Hangmód Sándornál: a képen a „Hangos mód” gomb látszik → ez a ÁTVÁLTÓ gomb, vagyis épp CHAT módban volt. Rá kell kattintani, és utána olvas fel.
- [ ] (fix202) Kérdés (Sándor): sokféle módszer → összezavarja-e a gyereket? Válasz: egy órán belül EGY módszer maradjon (a tanári promptban már benne: „EGY FELADAT – EGY MÓDSZER”). Később érdemes lehet: témakörönként rögzíteni, melyik feladatot adja elsőként (pl. tízes átlépés → mindig a tízes keret).
- [x] (fix203) Úszik: „lemegy” → „elsüllyed” (Sándor).
- [x] (fix203) A chat fejlécében a módváltó gomb felirata CSELEKVÉS lett: „🎙️ Váltás hangosra” / „💬 Váltás írásra” (ES: „Pasar a voz” / „Pasar a escribir”). Sándor azt hitte, a gomb a jelenlegi módot mutatja.
- [x] (fix203) Rácsos szorzás a tanárnak: KIEGÉSZÍTŐ módszer – először mindig az iskolai írásbeli szorzás (szamolo); a rácsot csak ellenőrzésre / érdekességként, vagy ha a gyerek az átvitelben rendre elakad. Ok: sem a magyar, sem a spanyol iskola nem ezt tanítja, ne zavarjuk össze.
- [ ] (fix203) KÖVETKEZŐ KÖR (javaslat): Magyar nyelv / Lengua castellana 1–2. osztály (olvasás-írás tanulás) – előbb hiánylista a leckékből, a meglévő feladatokkal (szotag, betukev, maganh, diktalas, rim, nagybetu…) összevetve; aztán Matek 3–4.
- [ ] (fix203) Regisztráció: Sándor csalódott (hirdetés fut, nincs regisztráció). Péntek után a látogatottsági adatból: hányan jutnak el a próbaleckéig / regisztrációig, és hol esnek ki.
- [x] (fix204) ANYANYELV 1–2. osztály – 6 új feladat (mind léptethető példával, 🔊 Meghallgatom gombbal, Tovább gombokkal):
  - hanghely – „Hol hallod a hangot?” (szó elején / végén), 1–2., HU + ES.
  - szokoz – „Hol a szóköz?” (Akutyaugat. → koppint a szóhatárra), 1–2., HU + ES. Mondat max. 14 betű (a túl hosszút a program kihagyja).
  - helyesiras – HU: rövid/hosszú magánhangzó (h_z: a/á), 1–3.; ES: c/qu, m antes de p/b, r/rr (szabaly: cqu|mn|rrr).
  - mesesor – mese 4 képes kártyán sorba rakva (eleje–közepe–vége): HU répa / három kismalac / Piroska; ES nabo / cerditos / caperucita. SAJÁT rövid újramesélés (a népmese közkincs; mások mai átirata, fordítása, illusztrációja NEM).
  - hangsuly – sílaba tónica, CSAK spanyol.
  - signos – ¿? ¡! , CSAK spanyol (a magyar oldalon a meglévő irasjel).
- [ ] (fix204) Feladatszám (Sándor kérdése): 142 feladattípus. Cél NEM több ezer, hanem hogy minden lecke kapjon 2–3 ráillő típust (~150–250). Következő hiánylista: Matek 3–4., majd Magyar/Lengua 3–4.
- [ ] (fix204) Később: további népmesék a mesesorba (pl. A kiskakas gyémánt félkrajcárja; ES: La ratita presumida) – mindig saját, rövid újramesélés.
- [ ] (11.19) VERSENYTÁRS: isiestudio.app (ES, 4–6. Primaria, quiz + vizsgajavítás, pingvin kabala). Árak: 19,99 €/hó, 50,99 €/negyedév, 143,99 €/év; testvér +12,99 €/hó; 7 nap ingyen. Cégadat (név, cím, CIF) nincs az oldalon. Bevétel/felhasználószám nem látszik. Csak ÖTLETET veszünk át, szöveget/képet/figurát nem.
  - [ ] Szülő által megadott VALÓDI jutalom (pl. „fél óra mese”, „fagyi”): a szülő beírja, a gyerek a heti cél teljesítésével feloldja. Olcsó, erős.
  - [ ] Heti szülői jelentés: rövid, AI-fogalmazta szöveges összefoglaló (miben javult, mit érdemes ismételni) a számok mellé.
  - [ ] Figyelemzavaros gyerekek: CSAK visszafogott saját mondat („rövid lépések, egy feladat egyszerre, megvárja a gyereket”), orvosi/terápiás ígéret NÉLKÜL; szervezeti ajánlás csak valódi együttműködéssel.
  - [ ] Árazás tervezésénél viszonyítás: havi/negyedéves/éves váltó, testvérkedvezmény (fizetés még szünetel).
  - [ ] Rövid (20–30 mp) bemutató klipek témánként, később.
  - [ ] Ellenőrizni: a mi oldalunkon (ES és HU) szerepel-e a szolgáltató neve és elérhetősége a jogi oldalon (LSSI / ekertv. kötelező) – ez nálunk bizalmi előny lehet.
  - [ ] Ötletek még az oldalukról (Sándor 11.19): részletes GYIK, rövid videók témánként, ÁSZF/adatvédelem átlátható tagolása. Saját szöveggel!
  - Miért olcsóbbak: előre elkészített tartalom (összefoglaló, kvíz, teszt), az AI csak javításra fut; nincs folyamatos beszélgetés és felolvasás. Nálunk a fő költség a beszélgető tanár + a hang percenként.
  - TDAH-állításuk: egy szervezet ajánlása, orvosi/klinikai bizonyíték az oldalon nincs. A „rövid lépés, egy feladat egyszerre, azonnali visszajelzés” elv általános jó gyakorlat, nem gyógyító ígéret.
- [x] (11.19) EU-s jogi válasz – a FIZETÉS előkészítéséhez:
  - Az árat mindig a TELJES, áfával növelt összeggel kell kiírni (előfizetésnél a számlázási időszak teljes díja); nem elég az „+ áfa %”.
  - Határon átnyúló szolgáltatásnál (spanyol cég → magyar vásárló) NEM kötelező forintban kiírni.
  - Elállás 14 napon belül, ha a szolgáltatás a vevő kérésére már elindult: az addig eltelt idővel arányos díj tartható meg (EUB C-641/19, PE Digital – időarányosan).
  - Fióktörlés / GDPR 17. cikk: a számlákat a törvényes ideig MEG KELL őrizni (GDPR 17(3)(b), jogalap 6(1)(c)); a többi adat törölhető.
  - [ ] Ezt a fizetés bevezetésekor az ÁSZF-be és az adatkezelésibe beírni (nem jogi tanács – könyvelővel átnézni).
- [x] (fix206) Sándor visszajelzése a fix204 feladatokra:
  - A hangmódos 🔊 gomb (CSAK hangmódban, a próbaoldalon látszik, a főoldalon nem) rálógott a szövegre → most az utasítás mellett áll egy sorban.
  - Hangmódban csak a „Nézd meg, hogyan kell!”-t olvasta, a szót előtte → most a PÉLDA SZÖVEGÉT olvassa fel (benne a szóval), lépésenként; a kérdéseket is elmondja („Hol hallod a pé hangot? A szó: kalap.”).
  - Betűnév: a K-t „kö”-nek, az R-t „rö”-nek ejtette → a felolvasó most a betű NEVÉT mondja (ká, er, el, em…; spanyolul ese, erre…). Megoldás: data-mond="…" a szövegben.
  - Egyszavas kimondás elején levágás: rövid szöveg elé 0,3 mp csend (Azure SSML), és a régi mentett hangok helyett újak készülnek.
  - „5 / 5 elsőre jó” → „5 osztva 5” lett belőle, és nem érthető: MINDEN feladatban „5 közül 5 elsőre sikerült” (ES: „5 de 5 bien a la primera”); a „2 / 4 –” körszámlálót nem olvassa fel.
  - Emoji-képek „gagyik”: hanghely, helyesiras, hangsuly, signos → a meglévő szóképtár képei (static/szokepek/nyelv). Szavak ehhez igazítva.
  - mesesor: a 👆 nem takarja a szöveget; képek: mese_kepek.py (12 kép, Sándor futtatja a saját kulcsával). Amíg nincsenek fent, emoji marad.
- [ ] (fix206) Azure magyar hang egyes szavakat „furán” ejt (Sándor). Később: másik magyar hang kipróbálása (Noémi ↔ Tamás) egyszavas kimondásra; ha az sem jó, a feladat-szavakhoz előre felvett/ellenőrzött hang.
- [x] (fix207) Az első mese-képek rosszak (hiányzó részletek; a „répa” retek/fehérrépa lett lila tetővel). Új mese_kepek.py: mesénként SZEREPLŐLAP + 4 pontosan leírt jelenet, a répa SÁRGARÉPA; új mappa: szokep_uj/mese2. A spanyol cím ezért „La zanahoria gigante” (kulcs marad: nabo).
- [ ] (fix207) Mese-képek (Sándor, egyenként): --szereplok repa → megnéz → --mese repa → megnéz → (malac, piroska ugyanígy) → --jovahagy → git add static/figurak/mese
- [x] (fix210) Mese-képek 2. kör: répa KÉSZ (jó). Piroska 2–3: a háttérben ott állt az egész család; malac: 3 ház helyett 2. OK: a jelenet a teljes szereplőlapot kapta mintának. Javítás: jelenetenként CSAK a benne lévő szereplők kivágott képe (szokep_uj/mese2/szereplo_*.png). Malac kártyái: indulnak → szalmaház elfújva → faház elfújva → téglaház áll (HU+ES szöveg is).
- [ ] (fix210) Újra kell (4 kép): piroska 2, 3 és malac 2, 3 → megnézni → --jovahagy. Képgenerálás előtt Claude mindig nézze át a promptot, mert Sándornak pénzbe kerül; ha nem biztos valamiben (mi legyen a képen), KÉRDEZZEN.
- [x] (fix210) GYIK bővítve 10 kérdéssel (HU+ES): mi a TutorIA, osztályok, iskolai anyag, tanár helyett?, elakadás, hangos mód, ár/próba, több gyerek, biztonság, szülői rálátás.
- [x] (fix211) Hirdetés-elemzés (adatok/latogatottsag_2026-11-19_1440.json, 7 nap): 428 látogató (a „közvetlen” nagy része robot), 0 regisztráció. Facebookról ~100 látogató: a főoldalon a fele kb. 2 mp alatt elmegy, a mintaleckéig szinte senki nem jut. Mintalecke: 59 kezdte, 4 fejezte be. Regisztrációs oldal: 20 megnyitás, 0 beküldés. A regisztráció MŰKÖDIK (Claude kipróbálta: megerősítő levél oldal jön). Spanyol: 70 látogató, 25 kezdte a mintaleckét (jó arány!).
- [ ] (fix211) KÖVETKEZŐ: (1) miért esnek ki a mintaleckéből (59→4) – végigjátszani, hol unalmas/hosszú; (2) regisztráció: a szülői PIN-t kell-e már itt kérni (súrlódás) – Sándor döntése; (3) a Facebook-hirdetés és a főoldal első képernyője egyezzen (amit a hirdetés ígér, azt lássa elsőre). A napi 3 €-t addig NEM emelni.
- [x] (fix211) Bukott leckezáró után a kapu eddig NEM figyelte a 60 perc tanulást (csak üzenet volt róla). Most: 60 perc tanulás után írhatja újra, korlát nélkül. A tanár is tudja, hogy addig a gomb nincs ott.
- [x] (fix211) A teszt HIBÁI mentődnek (child_topic_scores.teszt_hibak, új oszlop, magától létrejön), a tanár utána elsősorban ezeket gyakoroltatja, új példákkal (Sándor kérése).
- [ ] (fix211) Régi apróság: ha egy már sikeres leckéből újra tesztet ír és elrontja, a „sikeres” jelzés elveszhet (database.save_topic_test_result: row.passed = passed). Kérdés Sándornak: maradjon-e meg a „sikeres”.
- [x] (fix211) GYIK javítva Sándor szerint: a leckék SORBAN jönnek (nem a gyerek választja); hol lehet hangos/írásos módra váltani; az időmérés (a tétlen 3 perc sem számít); a teszt szabályai.
- [x] (fix212) mesesor: a tanár ELŐTTE elmeséli a mesét 3–4 mondatban, szelíd változatban (senkit nem esznek meg / lőnek le), és mindig megadja, melyik mesét. Piroska Spanyolországban is ismert (Caperucita Roja).
- [x] (fix212) Szülői PIN marad a regisztrációnál (Sándor: fontos, később elfelejtené) – nem ez a fő ok.
- [x] (fix212→215) Eldöntve: minden újabb próba előtt kell tanulás, 30 perc.
- [ ] (fix212) Mintalecke: 59 kezdte, 4 fejezte be. Sándor gyanúja: túl egyszerű, nincs benne igazi magyarázat, és azt hiszik, ezt kapják. Végig kell nézni együtt.
- [ ] (11.19) MINTALECKE-ÁTNÉZÉS (Claude): most 3 választós kérdés (kvíz), beszélgetés és interaktív feladat NÉLKÜL – pont azt nem mutatja, amiben jók vagyunk. Sokan több évfolyamot is megnyitnak (100 megnyitás / 59 ember), de nem fejezik be: belenéznek, „sima kvíz”, mennek. TERV: (1) beszélgetés-forma: a tanító kérdez, a gyerek válaszol, rossz válasznál MÁSKÉPP magyaráz (előre megírt elágazással, AI nélkül); (2) évfolyamonként 1 VALÓDI interaktív feladat (pl. 1.: krokodil, 2.: tízes keret, 3–4.: szorobán / mérleg); (3) az első mondatot fel is olvassa (előre elkészített hangfájl, ingyen); (4) a végén: „a valódi tanító ennél többet tud: …” + regisztráció. Először HU+ES 2. osztály, képernyőképpel Sándornak.
- [x] (fix217) ÚJ, BESZÉLGETŐS MINTALECKE – 2. osztály HU+ES (mintalecke.py CHAT): a tanító gépel és ír, a gyerek gombbal válaszol, rossz válaszra másképp magyaráz; valódi TÍZES KERET (kék pöttyök átrakása koppintással); „Kérdezz bátran” rész (2 kérdés + válasz). AI nélkül, ingyen. A többi évfolyam a régi marad, amíg Sándor jóvá nem hagyja.
- [ ] (fix217) Ha a 2. osztályos tetszik: 1. (krokodil / hangok), 3. (szorzás tányérokkal), 4. (szorobán), 5–8. hasonló beszélgetős változat, HU+ES. Hang: előre elkészített hangfájl az első üzenethez (Sándor kulcsával, fillérek).
- [x] (fix218) KABALA = LUMI (Sándor jóváhagyta): izzófejű kis figura, a feje kigyullad, ha a gyerek rájön valamire. Részletes leírás + képkészítő: lumi_kepek.py (3 jelölt → választás → 6 állapot: aha, gondolkodik, orul, integet, biztat, tapsol). Sándor futtatja. Utána: hol jelenjen meg (mintalecke, videó, lecke – a mostani robot helyett vagy mellett? → Sándor dönt).
- [ ] (fix219) LUMI 2. változat: Sándornak az első leírás nem tetszett – a fej a MI LOGÓNK lámpája legyen (arc nélkül, vagy a T pöttyei adják az arcot). lumi_kepek.py most a logót kapja mintának, 3 változat (arc nélkül / pötty-arc / egyszerű arc), mappa: szokep_uj/lumi2. Az állapotok maradnak. KÜLÖN töltjük fel (Sándor kérése) – a lumi_kepek.py ne kerüljön a többi feltöltésbe, amíg nincs kész.
- [ ] (fix220) LUMI 3. változat: a 2. lámpája sem olyan, mint az oldalon (a minta a 176 pontos PNG volt → „szép üvegizzó” menettel). Most a minta az oldal fejlécének lámpája 1024 pontban (szokep_uj/logo_lampa_1024.png), lapos vonalrajz, 3 arany csík alatta, mappa: lumi3. Ha ez sem jó: Claude a kiválasztott figurára PONTOSAN ráilleszti az oldal lámpáját (ingyen).
- [x] (fix221) LUMI: Sándor a lumi3/jelolt_1-et választotta. A nyakánál hézag volt → Claude összetolta (izzó + 3 csík lejjebb, a csík a kapucni mögé bújik): szokep_uj/lumi3/alap.png. FONTOS: a --valaszt-ot NEM kell futtatni (felülírná), jöhet egyből: python lumi_kepek.py --allapotok. Ha az állapotoknál is hézag lesz, Claude ugyanígy kijavítja.
- [x] (fix222) LUMI állapotok: JÓ: alap, gondolkodik, orul, biztat, tapsol. ROSSZ (Sándor): aha, integet (arcot kaptak – a leírásban „szem”, „mosoly” volt), és a jelolt_1–3. Javítva a leírás: a lámpán SOHA nincs arc, a hangulatot a test és a fény mutatja. Újra: --allapot aha, --allapot integet. Jóváhagyás csak a jókra: --jovahagy --csak alap,gondolkodik,orul,biztat,tapsol(,aha,integet ha jók lettek).
- [x] (fix222) Beszélgetős mintalecke: 1. és 4. osztály HU+ES elkészült (betűk kirakása, tapsolás hangokra/szótagokra, tányérok a szorzáshoz). Csak a próbaoldalon.
- [ ] (fix222) Ha Sándornak tetszik az 1. és 4.: HU 3., 5–8., ES 3., 5–6. ugyanígy.
- [x] (fix223) ROSSZ VÁLASZ UTÁN NEM DICSÉR (Sándor: „leírja a számot ő maga, majd azt írja: ügyes voltál”): Feladat-próba összes felületén (D.jelez) ha előtte hiba volt, a „Ügyes/Szuper/…” helyett „Most már megvan!”; a tanító AI-nak is szabály: segítséggel megoldottat ne dicsérjen hibátlannak, adjon rá egy hasonló új feladatot. Mintalecke: 1. rossz → másképp magyaráz, 2. rossz → lépésenként, 3. rossz → megmutatja, és a végén „Kitartottál!” (nem „Ügyes”).
- [x] (fix223) Mintalecke 1. o.: a „sün” tapsolós feladat új: a gyerek maga tapsolja ki, hány hang van (S-Ü-N), és Kész-t nyom (eddig a program számolta helyette). ES: PE-LO-TA szótagok.
- [x] (fix223) Mintalecke 1. o.: „mindent úgy írunk, ahogy halljuk” javítva (Sándor jól mondta): a legtöbb szót igen, de van kivétel (látja → „láttya”). ES: a h néma, a b és v ugyanúgy hangzik.
- [x] (fix223) Lumi aha.png: a sárga sugarak kiszedve (az eredeti: aha_sugaras.png).
- [x] (fix224) „ADDIG MAGYARÁZ, AMÍG MEG NEM ÉRTI” (Sándor): a megoldás megmutatása NEM zárja le a feladatot. Mintalecke: megmutatás után, és hibák utáni jó válasz után is jön egy HASONLÓ (lépésenként 2), amit a gyerek egyedül old meg; csak ha ezek után is nehéz, mondja ki őszintén: „a valódi órán így folytatnánk”. A záró szöveg nem „Kitartottál”, hanem „Ezt még gyakoroljuk együtt”.
- [x] (fix224) Feladat-próba felületek (mind): hiba utáni jó válasznál dicséret + biztatás („Most már megvan – ügyes vagy, hogy nem adtad fel!”); a záró szöveg hiba esetén „Ami nehezen ment, azt most még gyakoroljuk”; a tanár mindig megkapja, hogy volt segítség. Tanár-szabály: szívből megdicséri, másképp magyaráz, hasonló új feladat – AMÍG EGYEDÜL MEG NEM OLDJA; ha sokáig nehéz, egy könnyebb lépésre visszalép.
- [ ] (fix224, Sándor: FONTOS) ÉLESBEN MEGNÉZNI: a tanár tényleg ad-e hasonló feladatot „segítséggel” eredmény után (a Feladat-próbában nincs tanár, ott csak kiírjuk, mit tenne).
- [x] (fix225) Mintalecke 1. o.: a sün-tapsolás helyett KÉPES feladat („Melyik kép kezdődik L hanggal?”, hasonlók: P, N; ES: M, C, P). 2. o.: a hasonló feladatok is a tízes kerettel (pöttyök átrakása) indulnak. A megoldás a beszélgetésben is látszik, a tábla csak kis szünet után vált. A végén gomb („Tovább az eredményhez”), nem vált át magától. Hiba javítva: „Zárd össze” → a „Z” zöld kiemelésbe csúszott.
- [x] (fix224) Mintalecke 1. o.: „látja” → „láttya”-nak ejtjük, mégis tj-vel írjuk (Sándor javítása).
- [x] (fix224) Gyerekprofil: „A gyerek neme” helyett „Kísérő figura (kabala)”, „Nem kérek figurát”; a név-mező a választott figura nevét mutatja, figura nélkül eltűnik; a kerek jelölő a szöveggel egy vonalban.
- [ ] (fix224) Kísérő figura választó: kis képek a gombokba (Robi – a mozgó robot – állóképe hiányzik hozzá).
- [x] (fix224) Fiók törlése: kiírva, mi törlődik, mi lesz a mentésekkel, az előfizetéssel; link az adatkezelési tájékoztató 6. és az ÁSZF 9. pontjára.
- [x] (fix225) Szövegek átírva úgy, mintha már lenne fizetés (Fiókom, ÁSZF 9., adatkezelési 6.: törlés = előfizetés megszűnik, maradék órák elvesznek, elállás 14 napig, számlák megmaradnak). KÓDBAN MÉG HÁTRA, fizetés indulásakor KÖTELEZŐ: a törlés hívja meg a Stripe-lemondást, és a számlákat ne törölje.
- [ ] (fix224, régi sor) FIZETÉS INDULÁSAKOR KÖTELEZŐ: a fiók törlése automatikusan mondja le az előfizetést (az ÁSZF 9. pont most azt írja, hogy „nem helyettesíti a felmondást” – fizetésnél ez azt jelentené, hogy törölt fiókért is levonunk). A számlákat a törvény szerint meg kell őrizni → adatkezelési tájékoztató 6. pont és a Fiókom törlés-szövegének „Előfizetés” sora átírandó.
- [x] (fix226) Mintalecke 4. o.: a hasonló feladatoknál (3 × 6, 5 × 4) a rajz a feladat számaiból készül (eddig a 4 × 8-as ceruzás kép maradt ott – Sándor vette észre).
- [x] (fix228) Beszélgetős mintalecke MINDEN évfolyamra kész: HU 3. évszakok (sorba rakás), 5. szófajok (válogató), 6. törtek (pizza színezése), 7. halmazállapotok (válogató), 8. függvénygép (titkos gép); ES 3., 5., 6. ugyanígy. Mind: hasonló feladatok, amíg egyedül megy; gép végigjátszotta mindet hibátlan és hibás úton is.
- [ ] (fix228) Sándor nézze át a próbaoldalon; ha jó → élesen is bekapcsolni (Railway: MINTALECKE_BESZELGETES=1 a fő oldalon, vagy a kapu kivétele az app.py-ból).
- [x] (fix229) Mintalecke: a 6. o. kérdésénél a pizza alól lekerült a megoldás (1/4 felirat csak akkor van, ha két pizzát hasonlítunk össze); 8. o. titkos gép: a táblázat sorai mindig növekvő sorrendben, és nem írja ki előre a megoldást („nézd meg a táblázatot, mi történt a számokkal”).
- [x] (fix231) Mintalecke ÉLESEN IS a beszélgetős (minden évfolyam kész; HU és ES felépítése lépésről lépésre azonos – géppel összevetve, mind a 14 lecke végigjátszva jó és rossz úton). Vészfék: Railway MINTALECKE_BESZELGETES=0.
- [x] (fix232) Lumi kesztyűje narancs (mint a cipő) – a fehér nem látszott a mezőkön; a lumi_kepek.py --jovahagy is így készíti (kell hozzá: scipy). Regisztráció címe: „Kezdjétek el még ma!” / „¡Empezad hoy!”.
- [ ] (11.20) JORGE (tanár, Clara apja) felajánlotta: elküldi a TutorIA-t a tanár kollégáinak, ők a családoknak. Tanácsa: közösségi média + alacsonyabb ár („több ember / kisebb ár = több haszon”). → Rövid, továbbküldhető szöveg kell neki (spanyolul, linkkel); az árat átgondolni.
- [ ] (11.20) Élesítés ellenőrzése: a próbaoldalon fent van az új kód; a főoldalon (tutoriacademia.com) 21:40 körül még a régi látszott – Sándor küldjön képet a main parancsok kimenetéről.
- [x] (fix234) Lumi a mező VONALÁN ül (nem alatta), és ha az oldal elmozdul alatta (pl. megjelenik a jelszó-csík), vele megy. A jelszó megerősítő mező alatt: „✓ A két jelszó egyezik” / „✗ nem egyezik” (HU+ES); a szerver eddig is ellenőrizte.
- [x] (fix233) JELSZÓ: új jelszónál (regisztráció, új jelszó) min. 8 karakter + betű + szám (szerver is ellenőrzi); a mező alatt csík: gyenge/közepes/erős (HU+ES); Lumi a gyengénél gondolkodik, a jónál örül. Régi jelszóval a belépés marad.
- [x] (fix238) Lumi NEM lóg oldalt kötélen (Sándor: „ne oldalt a levegőben”): mindig a mező/doboz szélén marad – ha állva takarna, leül (a lába a mező üres részén), ha így is takarna, ott áll, ahol a legkevesebbet takar. Kicsit kisebb lett (gépen 116, telefonon 86 px).
- [x] (fix239) Lumi mozgása (Sándor 6 szabálya): sosem teleportál; ugyanazon a felületen SÉTÁL; szomszédos felületre kicsit UGRIK; messzire KÖTÉLEN megy (a fejléc aljáról ledobja, felmászik, átlendül, lemászik); ha görgetés miatt nem látszik, kötélen ereszkedik le a látható részre; a logóból is kötélen lendül a helyére, és úgy is mászik vissza. A becsukott GYIK-válasz rejtett szövege már nem számít akadálynak; a GYIK nyilait sem takarja; ha egy doboz fölött nincs hely, a következő dobozon áll meg. Tesztelve: gépen és telefonon, regisztráció + GYIK, 0 teleport.
- [x] (fix240) Lumi (Sándor: „belelóg a szövegbe, nem ül le, a főoldalon nem mindig jön elő”): sosem takar szöveget (a menü szövegét sem, a teste a fejlécbe sem lóg); csak LÁTHATÓ felületen áll (kártya, mező, sáv – átlátszó „láthatatlan doboz” tetején nem); ha egy ideje nem történik semmi, LEÜL a felület szélére (rosszul kitöltött mezőn nem); ha a képernyőn sehol nincs szabad hely (pl. sűrű szöveg az ÁSZF közepén), a logóban marad / hazamászik, és görgetéskor kijön, amint van hely; betöltéskor ha nincs hely, görgetéskor jön ki (a főoldalon ezért nem jött elő). Csiklandozásra csak szabad helyre ugrik.
- [x] (fix240) Lumi-ellenőrzés automatikusan: 17 oldal (kijelentkezve + bejelentkezve), HU+ES, 3 képernyőméret (1280, 1840, telefon), oldalanként betöltés/közép/alja/vissza/mezők – 306 állapot: 0 szövegtakarás, 0 levegőben állás, 0 JS-hiba, 0 teleport.
- [ ] Lumi a főoldalon (main) még a RÉGI (fix234) – ott belelóg a szövegbe. A fix240 felküldése után megszűnik.
- [x] (fix241) Lumi a fejléc ALATT halad el (nem „fejezi le” a fejléc, és ő sem lóg rá a fejlécre); ha görgetés után a feje a fejléc alá kerül, vagy alul kilóg, kötélen átmegy egy egészen látható helyre (ha nincs ilyen, visszamászik a logóba). Bejelentkezett vezérlőpult gyerekkártyákkal is tesztelve (telefon + gép).
- [x] (fix241) A lámpa körüli fehér szegély sárga lámpafény lett mind a 12 képen (static/figurak/lumi); lumi_kepek.py --jovahagy is így készíti (fej_sarga).
- [ ] Lumi: a csomagok oldal közepén (és ÁSZF/blog közepén) nincs szöveget nem takaró hely → ott a logóba mászik. Kérdés Sándornak: így maradjon, vagy legyen kisebb Lumi, hogy több helyen elférjen?
- [x] (fix242) Lumi FIGYELŐ (Sándor: „legyen okos, vegyen észre mindent, mint egy igazi kabala”): fél másodpercenként megnézi magát – egészen látszik-e, valódi felületen áll-e, nem takar-e szöveget, nincs-e a fejléc alatt; ha bármi nem stimmel, magától jó helyre megy (séta / ugrás / kötél), ha nincs ilyen hely, a logóba mászik.
- [x] (fix242) Kötél: a fejléchez kötve (görgetéskor a fejléccel megy, nem lóg a semmiben); széles képernyőn csak ott lóg, ahol fölötte tényleg fejléc van – onnan lemászik és odasétál / átugrik; lendülés közben nem bújik a fejléc alá (alacsonyabban lóg, kisebb kilengés).
- [x] (fix242) Hullámos / tépett szélű sávon (svg) a LÁTHATÓ szélére áll, nem a felette lévő üres részre (nem ül a semmibe).
- [x] (fix242) Szülői levél: pontos időszak („Az elmúlt héten (november 14–21.) nem volt tanulás.”, „November 14–21. között nem tanult.”) – HU+ES (level.py).
- [x] (fix242) Teljes ellenőrzés újra: 17 oldal × HU/ES × 3 képernyő (gép, nagy monitor, telefon) – 312 állapot, 266-ban kint van: 0 szövegtakarás, 0 levegőben, 0 fejléc alatt, 0 JS-hiba; a többiben (sűrű szöveg, nincs hely) a logóban vár.
- [x] (fix243) Lumi a talajt a KÉPPONTOK alapján keresi (nem a dobozok méretéből): ott áll, ahol tényleg látható felület kezdődik (kártya, mező, gomb, a hullám / tépett szél rajza, lábléc); az egyszínű folytatás (zöld hullám alatt zöld sáv) nem határ. Ugyanazzal a szabállyal választ és ellenőriz – nem áll a levegőben, és nem mászik vissza értelmetlenül.
- [x] (fix243) Lumi figyel: fejét az egér / ujj felé fordítja, gomb fölött a lámpája ragyog, kattintásra odanéz és bólint. Ha útközben görgetsz, új látható helyet keres (vagy a kötélen a logóba mászik).
- [ ] Lumi: a vezérlőpulton telefonon a „Gyerek hozzáadása” gomb jobb, lekerekített végén ül – nézd meg, tetszik-e.
- [x] (fix244) Lumi visszamászáskor nem mászik a logó fölé, ha közben görgetsz: minden mászás-cél a fejléchez / logóhoz mérve (görgetéskor vele megy).
- [x] (fix244) Szülői levél: „3 NAP” → „3 NAPON TANULT” (ES: „días de estudio”); a spanyol tantárgyak rendes nevükkel („Matemáticas”, „Lengua Extranjera”, „Educación Artística”), nem „Matematicas / Extranjera / Artistica”.
- [x] (fix245) Regisztráció: a „Jelszó megerősítése” mező kikerült (a jelszó a szemecskével megnézhető). A szülői kód marad, mellette kis „i” gomb: rányomva kiírja, mire jó és miért kell (HU+ES). A jelszó-visszaállításnál a megerősítés marad.
- [x] (fix246) Szülői kód „i” magyarázata: elöl, vastagon a lényeg („Hogy a gyerek ne tudjon belenyúlni a te részedbe.”), utána röviden a többi.
- [x] (fix247) Szülői kód „i”: hétköznapi hasonlat – „Ez egy gyerekzár.” / „Es como un control parental.”, utána konkrétan, mit NEM tud a gyerek nélküle (kilépni, a nevét/évfolyamát átírni, a fiókodba belenézni) és mit IGEN (tanulni, gyűjteni).
- [x] (fix247) Mintalecke lépésenkénti mérése: minden lépésnél egy jelzés (99 = a végére ért); az admin Látogatottság oldalon „Mintalecke – meddig jutottak”, a „Letöltés Claude-nak” JSON-ban „minta_lepesek”. Pár nap múlva elemezni: melyik lépésnél esik le a legtöbb (azt rövidíteni / javítani).
- [x] (fix248) Szülői kód „i”: belekerült, hogy a gyerek kód nélkül nem tud fizetni, előfizetést venni vagy módosítani (HU+ES).
- [x] (fix249) Mintalecke képei (Sándor: „ez mi, egy fej? hol a teste? nézd meg az összes képet, profin”): a tárgyak / állatok rajzai a már jóváhagyott képes szótár képeire cserélve (ugyanaz a stílus, háttér nélkül): medve (egész maci), alma, béka, hal, nyúl, asztal, iskola, jég, olvadó jég, őszi fa, labda. A fájlnevek maradtak (static/img/minta/*.svg, benne a kép), kódot nem kellett módosítani. A furcsa sün helyett a HU 1. osztályban: „iskola, labda, nyúl” és „jég, béka, naptár”. A magyarázó ábrák (gép, tízes keret, törtek, pizza, tányérok, évszakok, naptár, forralás) maradtak.
- [ ] FIZETÉS INDÍTÁSAKOR KÖTELEZŐ: minden fizetés / előfizetés-vásárlás / -módosítás / lemondás szülői kódhoz kötve (@pin_required) – ezt ígérjük a regisztrációnál! (Most a /csomagok oldal kód nélkül nézhető, de ott még nem lehet fizetni.)
- [ ] (11.22) 90 napos mérés elemzése: 1789 látogató, 2 regisztráció. A regisztrációs oldalt 183-an nyitották meg, 2-en küldték be; a hirdetésből jövők 2–7 mp után elmennek (a spanyol „fb” 2 mp). Javaslatok Sándornak: (1) hirdetés csak Facebook/Instagram hírfolyamban (Audience Network ki), (2) a hirdetés a regisztráció helyett az ingyenes mintaleckére vigyen, (3) mintalecke: 92 kezdte, 8 fejezte be – rövidíteni / megnézni, hol hagyják abba.
- [x] ~~Jorge felajánlotta, hogy továbbküldi a kollégáinak → rövid spanyol szöveg neki~~ – ELVETVE (Sándor, 11-22: „nem akarom már zaklatni”).
- [ ] Lumi: Sándor új hibáit javítani, ha jelzi (a főoldalon még vannak apró hibák – Sándor jelzi, melyek).
- [x] (fix237) LUMI SOSEM TAKAR SZÖVEGET ÉS NEM LÓG A LEVEGŐBEN: minden oldalon megkeresi azt a helyet a mező/doboz felső szélén, ahol a teste nem takar szöveget, gombot, képet; ha nincs ilyen, a doboz mellett (telefonon a képernyő szélén) kötélen lóg. Csak akkor ül le, ha a mező jó, és a lába sem takar. Hibás kitöltésnél (ha abbahagytad a gépelést) a fejét fogja.
- [ ] (fix237) FEJFOGÁS kép: python lumi_kepek.py --allapot fejfogas, majd --jovahagy --csak fejfogas → a lumi.js magától használja (addig a „gondolkodik” megy helyette).
- [x] (11.20) A main-re vitel eddig NEM sikerült: 4 el nem mentett fájl (avatar_minta.py, hirdetes_kepek.py, tanar_teszt_jelentes.md, veo_nyito.py) miatt a „git checkout main” leállt. Megoldás: git stash → checkout main → pull → merge proba → push → checkout proba → git stash pop.
- [x] (fix236) LUMI ÉLESEN IS (Sándor jóváhagyta): base.html-ből kivéve a próbaoldal-feltétel.
- [x] (fix233) LUMI BEKÖTVE – CSAK A PRÓBAOLDALON (base.html: {% if proba_oldal %}), így a main-re vitel nem teszi ki élesre. Élesre: a feltétel kivétele, ha Sándor jóváhagyja.
- [x] (fix233) Lumi kesztyű: a kész képek (static/figurak/lumi) narancsak; a szokep_uj/lumi3 a nyers, fehér kesztyűs eredeti marad. A --jovahagy scipy nélkül is narancsot ad. Az aha.png forrás: a sugár nélküli (az új, sugaras: aha_uj_sugaras.png).
- [x] (kész: fix233) (fix232) JELSZÓ ERŐSSÉG: most csak min. 6 karakter (szerver + böngésző). Javaslat Sándornak: erősség-jelző a mező alatt + Lumi reagál; döntésre vár.
- [ ] (fix232) Mérés 11.20 (1 nap): 41 látogató, FB 15 – közülük 0 nyitotta meg a mintaleckét, a főoldalon a középidő 4 mp, görgetés alig. Egy nap kevés – a hét végén újra.
- [ ] (fix231) LUMI 4. változat (Sándor: „most jó lett nagyon” – bekötésre vár): a JÓVÁHAGYOTT KÉPEKBŐL (alap, orul, gondolkodik, integet, biztat, tapsol, aha + új: maszik, ul, meglepodik, lenez), a mozgást a program adja; mászáskor a kép felváltva tükröződik (kézen-kézen). Az aha: a régi, sugarak nélküli marad (az új megint sugaras lett). Még NINCS bekötve – Sándor véleménye kell, utána base.html.
- [x] (kész: fix231) (fix230) LUMI ÚJ IRÁNY (Sándor: a 3. „fabábu”, az első kettő jobb volt; „egyszer akarom, de akkor jó legyen”): a mozgó Lumi a JÓVÁHAGYOTT képekből (static/figurak/lumi) áll, a mozgást a program adja (ugrás, lapulás, billegés, kötél). Hiányzó testtartások: python lumi_kepek.py --mozgas (maszik, ul, meglepodik, lenez – 4 kép). Ha megvannak: lumi.js átírása képekre, videó Sándornak.
- [x] (fix230) Spanyol oldal ellenőrizve: regisztráció, GYIK (16/16 kérdés), árak, adatkezelés, feltételek, fiók (csak a próbaoldali üzemeltetői gombok magyarok), gyerekprofil-űrlap, mintalecke 1–6, Feladat-próba (cseresznyés: spanyol szöveg rossz válasz után is).
- [x] (felülírva fix230) (fix229) LUMI 3. változat (még NINCS bekötve): jól látható csíkos nyak a pulóver fölött, kapucni-gallér, zsinór, zseb, mandzsetta, hosszabb karok; mászáskor a két keze fent, együtt fogja a kötelet. Sándor véleménye kell.
- [ ] (fix228) LUMI 2. változat (static/js/lumi.js, még NINCS bekötve): a logóban lakik (a lámpa az ő feje), lenéz, kötelet dob, lemászik, átugrik a mezőre; ha sokáig nincs mozgás, visszamászik, félúton meggondolhatja magát; egérre/ujjra odébb ugrik. A régi logó mentve: static/img/logo_lampa_eredeti.svg. Bekötés Sándor jóváhagyása után (base.html, minden oldalon; tanulós oldalon a logóban marad).
- [x] (fix226) KÖVETKEZŐ: a többi beszélgetős mintalecke (HU 3., 5–8.; ES 3., 5–6.) ugyanígy – Sándor átnézte az 1., 2., 4.-et, „csak a ceruzás kép volt hiba, máshoz ne nyúlj”.
- [ ] (fix227) LUMI 1. VÁLTOZAT: static/js/lumi.js (még SEHOL nincs bekötve, csak videón mutatva: regisztráció gépen + telefonon). Tud: kibújik a logóból, integet, ráugrik a dobozra, mezőről mezőre ugrál, jó kitöltésre örül, hibás/üres mezőre gondolkodik („?”), beküldéskor nagyot ugrik; kötélen ereszkedik, ha a helye kiment a képből; GYIK-nál kinyitott kérdésre „aha!”. Sándor véleménye kell, utána: base.html-be bekötni a nem-tanulós oldalakon.
- [ ] (fix226) LUMI RÉSZLETES TERV (Sándor, 11.20): a tanulási oldalon KÍVÜL (GYIK, regisztráció, csomagok…) Lumi kimászik a fejléc ikonjából, ráugrik az aktuális doboz tetejére, onnan oldalra; belépéskor lenéz, kötelet dob és leereszkedik, vagy leugrik. Reagál: a mező kitöltésekor örül, ha nem jó, gondolkodik; a végén felugrik és örül. Élethű, telefonon/tableten/gépen is jól. Gemini/OpenAI használható, ha kell. Először bemutató videó.
- [ ] (fix225) LUMI = AZ OLDAL ARCA, a fejléc bal felső ikonjában, VALÓDI MOZGÓ FIGURAKÉNT (Sándor: nem képváltás, hanem mint egy videó), ami az oldalon zajló cselekvésre reagál (pl. regisztráció kitöltése közben gondolkodik, sikerkor örül). Terv: vektoros (SVG) Lumi külön mozgatható részekkel (fej-lámpa, fény, karok, lábak), kóddal animálva – képgenerálási költség nincs. Sándor helyet mutat képen; először rövid videót mutatni.
- [x] (fix225) MÉRÉS – megvan a hiba: a felső összesítő MINDIG csak az utolsó 7 napot adta össze (a „90 nap” választásnál is), ezért mutatott kevesebbet. A napi számok rendben voltak (a letöltött JSON-okban egyeznek). Most a választott időszakot adja össze. Megjegyzés: a „látogató” napi szám – aki 3 napon jön, 3-nak számít.
- [ ] (fix224, kész: lásd fix225) MÉRÉS: Sándor szerint nem jó. A kód: app.py ~400–530 (rögzítés), app.py ~19330–19400 és ~19746 (üzemeltetői oldal, letöltés, törlés), database.py ~3990–4170 (tárolás, összesítés), templates/base.html ~200–225 (kattintás/görgetés/idő mérő), templates/admin_latogatottsag.html (megjelenítés). Kérdés: mi nem jó benne?
- [x] (fix221) Beszélgetős mintalecke élesen KI (csak a próbaoldalon), amíg minden évfolyam nincs kész. Élesen: MINTALECKE_BESZELGETES=1.
- [ ] (fix221) Teszt-változások (30 perc, hibák gyakorlása): a szabályokat Claude szimulált gyerekkel kipróbálta (jó); a TESZTÍRÓ AI új utasítását (2–3 kérdés az előző hibákból) élesben még senki nem látta – az első valódi bukott teszt után megnézni.
- [x] (fix220) Fejléc: a gyerek oldalain és a mintaleckén görgetéskor ELTŰNIK (nem marad fent, nem lóg bele semmibe). Mintalecke: a kapszula belépett szülőnél is.
- [x] (fix220) Csomagok: a tervezett ár MINDENKINEK látszik, belépés nélkül is („Tervezett ár – még nem vásárolható”).
- [x] (fix220) Mintalecke: a 💡 emoji és a kis PNG helyett az oldal saját lámpája (ugyanaz a rajz, mint a fejlécben).
- [ ] (fix220) Sándor: „a bemutató jó így, mehet a többi is” → a többi évfolyam beszélgetős mintaleckéje táblával (HU 1, 3–8; ES 1, 3–6), mindegyikhez „másképp magyaráz” rossz válasznál + „kérdezz bátran” + legalább egy megfogható feladat.
- [x] (fix218) Fejléc a gyerek oldalain: a kapszula mögötti sáv TÖMÖR (görgetéskor nem látszik mögötte a tartalom). Album: a gyereksáv lekerekítve, középre.
- [x] (fix218) Mintalecke gépen: bal oldalt TÁBLA (mint a valódi órán), jobbra a beszélgetés; telefonon a rajz a beszélgetésben, a tanító üzenetei után.
- [ ] (fix218) Csomagok: az árakat CSAK belépett szülő látja (2026-11-07-i döntés: „tervezett ár”), kívülről „Hamarosan”. Sándor kérdezte, miért nincs ár → kérdés: mutassuk-e mindenkinek.
- [ ] (11.19) BEMUTATÓ VIDEÓ (terv a válaszban): 45–60 mp, telefonon, valódi programból felvéve, felirattal, hang nélkül is érthető.
- [x] (fix217) Fejléc: a gyerek oldalain (lecke, album, bolt, PIN-oldal) is a fehér kapszula + színes csík, mint a szülői oldalakon (gépen). Eddig szándékosan maradt ott a régi zöld (fix138: „a gyereksáv a kapszula alá csúszna”) – most nem lebeg, így nem csúszik. Visszaállítás: style.css utolsó blokkja.
- [x] (fix219) Gyereksáv: a gyerek SAJÁT avatarja a lámpa helyett; a név 26 karakterig kiírva; a szülői PIN-oldalon nincs gyereksáv.
- [x] (fix212) Ismételt leckezáró: az új teszt MÁS kérdésekből áll (az AI mindig újat ír), és most 2–3 kérdés kifejezetten az előző hibákat nézi, új számokkal/szavakkal (Sándor kérése). Csak írásbeli tesztnél; a szóbelinél még nem.
- [ ] (fix212) FACEBOOK-ELEMZÉS (Sándor: az okot kell megtalálni): a mi adatunkból csak annyi látszik, hogy a FB-ról jövők fele 2 mp alatt elmegy, görgetés nélkül. A Meta Hirdetéskezelőből kell: (1) „Kattintások a linkre” ↔ „Céloldal-megtekintések” (ha az utóbbi sokkal kevesebb: véletlen kattintás vagy lassú betöltés), (2) bontás ELHELYEZÉS szerint (Audience Network / Messenger / Instagram / Facebook hírfolyam – az Audience Network gyakran véletlen kattintás), (3) bontás KOR és NEM szerint, (4) maga a hirdetés szövege/videója. Sándor küld képernyőképet.
- [x] (11.19) Meta-adatok (spanyol hirdetés): 71 kattintás → 64 céloldal-megtekintés (jó, nem véletlen kattintás, nem lassú); csak Facebook hírfolyam (nincs Audience Network). DE KOR: a kattintások ~60%-a 45 év feletti, 1/3-a 65+ (23 a 71-ből). Ők nagy eséllyel nem 6–12 éves gyerek szülei → megnézik, 2 mp alatt mennek. JAVASLAT: korcélzás 28–50 (mint a HU 28-50 sorozatban), ugyanazzal a napi 3 €-val; egy hét után összevetni (2 mp-es kilépők aránya, mintalecke-kezdők, regisztráció).
- [x] (fix215) DÖNTÖTT (Sándor): minden sikertelen leckezáró után 30 perc tanulás (a hibákra), utána új teszt, 70%-tól továbbléphet. GYIK is átírva.
- [x] (11.19) A FB-hirdetés kor-gondja: az Advantage+ célközönség terjesztette ki 65+-ra a 28–50-es beállítást. Sándor kikapcsolta (11.19 20:20). Egy hét múlva összevetni.
- [x] (fix215) Piroska szelíd változata a tanárnak: a nagymama elbújik a szekrényben (így a gyerek érti, hová lett, amikor a farkas az ágyban van).
- [ ] (fix212) Főoldal: a diak.png 237 KB – webp-be téve gyorsabb mobilon (FB-n belüli böngésző).
- [ ] (fix212) Bemutató videó a főoldalra (mint az isiestudio-nál): profi, 30–60 mp, a VALÓDI programot mutatja (beszélgetés + interaktív feladat). És: kell-e egy figura „jelnek” a lámpa helyett – a programban már van kabala, lehet abból.
- [ ] (fix207) Sándor kérése (pontosítva 11.19): a FELADATOKAT kell szétválasztani (pl. feltöltés külön, képkészítés külön), de egy feladat parancsai EGY blokkban jöjjenek – nem soronként.
- [ ] (fix207) Hangmódos felolvasás költsége: Azure karakter, a napi keretbe számít; a példák és a gyakori kérdések szövege mindig ugyanaz → a gyorstárból ingyen jön. Ha sok lesz: csak 1–2. osztálynak.
- [ ] (fix207) Fizetés bekötésekor (EU-levél): ár „áfával együtt” felirattal; digitális szolgáltatásnál a vevő országának áfája (HU 27%, ES 21%) – az árból ennyivel kevesebb marad. Könyvelővel egyeztetni.
- [x] (11.19) ELVETVE (Sándor döntése): előre felvett magyarázat NEM kell – a jó tanár mindig a gyerekhez igazodik, a sablon unalmas, és a tanár sem tudja meg, min kell segíteni. Marad az élő tanár. Ami megmarad belőle: a Volume (1. pont). A régi terv:
  1. [ ] MARAD: a Railway hang-gyorstár Volume (/data/hangcache) – enélkül minden push után kiürül a mentett hang, és újra fizetünk érte. Ez a legolcsóbb nyereség.
  2. Leckénként 1–2 rövid, ELLENŐRZÖTT magyarázó blokk (szöveg + egyszer legenerált hang); a tanár (AI) tudja, hogy ez elhangzott, és onnan folytatja kérdésekkel, feladatokkal.
  3. A gyerek bármikor közbeszólhat / kérdezhet → arra MINDIG élő AI-válasz.
  4. Előbb 1–2 témán kipróbálni, mérni: hány karakter spórolás, és a gyerek érzi-e a különbséget.
- [ ] (11.19) Azure: Sándor szerint JELENLEG NEM fizet az Azure-nak (ingyenes F0 szint?). Ellenőrizni a portálon: F0-n havi ~0,5 millió karakter ingyenes, utána a hang NÉMÁN leáll → idegen családok előtt S0 kell.
- [x] (fix250) A GYEREK KABALÁJA (kislány/kisfiú/robot) telefonon rátakart a lecke címére és szövegére (HU+ES, Sándor képernyőképei). OK: a gyerek egyszer odahúzta a figurát, a hely elmentődött, és a figura a KÉPERNYŐHÖZ ragadt (position:fixed) – görgetéskor ráült mindenre. Javítás (csak templates/chat.html): a húzás kikapcsolva (HUZHATO=false, a régi mentett helyet törli), a figura a magyarázat bal alsó sarkában marad; és – mint Luminál – ha szöveg, gomb, kép vagy mező kerülne alá, félreáll (eltűnik), szabad helyen visszajön. A buborék ugyanígy. Asztali gépen a helye nem változott.
- [ ] TANÍTÁS / UX (Sándor, 11-22): a valódi óra első üzenete hosszú szövegfal – gyereknek unalmas. Ötlet: rövidebb darabok, hamarabb tábla-feladat. Jóváhagyás nélkül NEM módosítjuk (a tanítás minősége nem romolhat).
- [ ] VIDEÓ v2 (spanyol, 9:16): mintalecke + kártyagyűjtés (csomagbontás, album) + szülői rész („¿Cómo va?”, heti e-mail, szülői kód). Kitalált gyerek („Lucía”), valódi név/e-mail nem látszik. Kabala és bolt kimarad.
- [x] (fix251) Telefonos hibák (Sándor képernyőképei, HU+ES közös fájlok, Sándor jóváhagyta): (1) a kabala „Szia, … vagyok!” buboréka a figura MELLÉ került, nem takarja el; (2) a gyerek felső menüsora telefonon EGY sor (kép, 4 gomb, érme, lakat), az érme helyén valódi arany érme-ikon (gépen is); (3) a lecke fejléce telefonon: ← | cím | érme | ⛶ egy sorban, alatta a tantárgy/szint/idő; a ⛶ (teljes képernyő) gomb telefonon újra látszik; (4) ALBUM LASSÚ: a borító hatszögeibe is az eredeti 1–2,4 MB-os PNG-k töltődtek (16 lap ≈ 25 MB). Új útvonal: /kartyakep/<static-útvonal>?w=160|240|400|800 – kicsinyített WebP, a cache/kartya_kicsi mappába (a static/kartyak-hoz nem nyúl). Nagyításkor az eredeti kép jön. Pillow az fpdf2-vel jön; ha mégsem lenne, az eredeti képre irányít át; (5) a kártyalapon a tantárgy felirata lekerült a képről, a jobb oldali szöveg fölé, kis színes betűvel.
- [ ] (fix251 után) Más oldalak is az eredeti nagy kártyaképeket töltik (tasakbontás, gyűjtemény, kinézet?) – ha lassúnak tűnnek, ugyanígy /kartyakep-re váltani.
- [ ] KINÉZET (Aspecto) oldal: Sándor szerint „kicsit gagyi” (hátterek, avatar-figurák, saját avatar szerkesztő). Nem hiba – később szebbre tervezni, előtte látványterv jóváhagyásra.
- [x] (fix252) A LECKE FEJLÉCE – „A” terv (Sándor választotta, HU+ES): gépen ← | cím | érme | Teszt (sárga keretes) | hangos mód | ⛶ egy sorban, mind 38 px; alatta címkék (tantárgy, AI-tanár, szint, „Quedan 180 min” / „Még 180 perc” – új kulcs: lecke_hatra_rovid, a teljes mondat a súgóban); alatta a 4 lépés. Telefonon ← | cím | ⛶; címkék; lépések; alattuk „Már tudod? ⭐ Szintfelmérő teszt” (új kulcs: chat_test_elo). Telefonon az érme csak a felső menüben (az is frissül tanulás közben). A „Hangkeret” próbagomb kikerült a fejlécből, jobbra lent van (csak próbaoldal).
- [x] (fix253) Fejléc + alsó sáv újra (Sándor: „sok helyet foglal”, a teszt nem gomb, a hangos mód gomb rossz helyen, a Hangkeret rátakart): GÉPEN 2 sor – címkék balra, mellettük a 4 lépés a sor végéig kihúzva (1350 px alatt a lépések a címkék alatt, teljes szélességben). TELEFONON ← | cím | 🎙 (zöld kör = hangos módra vált) | ⛶; egy sor kis szöveg (tantárgy, AI, szint, idő); lépések + valódi „⭐ Teszt” gomb (új kulcs: chat_test_rovid). Alsó sáv EGY sor: 💬 | üzenetmező | Küldés (nyelvórán a 📖 is ikon). A Hangkeret próbagomb a Feladat-próba dobozában (formaction), telefonon máshol nem jelenik meg. Hibajavítás: a teszt gomb [hidden] állapota eddig nem rejtette el.
- [x] (fix254) Laptopon (1350 px alatt) a címkék sora is kihúzva a teljes szélességre, egyforma cellákban. Az idő-címke érthetőbb: „Még 121 perc a leckéből” / „Quedan 121 min de lección” (a lecke tervezett tanulási idejéből ennyi van hátra; ha lejár, jöhet a záró teszt).
- [x] (fix255) A táblán a **szó** vastag betű lesz (a csillagok eltűnnek); a fejléc címkéi halványan áttetszők; a Feladat-próba doboz (csak admin) telefonon a „✥” feliratnál elhúzható.
- [ ] A BESZÉLGETÉS buborékaiban is látszhat a **szó** (a spanyol angolórán a tanár markdownt ír). Ott még nincs javítva; jobb lenne a forrásnál: a tanár promptjában tiltani a ** jelölést. Jóváhagyás kell (tanítás).
- [ ] LECKEHOSSZ: a spanyol tantervben nincs óraszám, ezért becslés (évfolyam-alap × nehézség × 3, max. 180 perc) – sok spanyol lecke (pl. Educación Artística, Inglés) 180 percet kap, ami egy gyereknek soknak tűnik. Javaslat: a „kisebb” tantárgyakra (művészet, testnevelés, zene, nyelv) rövidebb plafon, vagy a spanyol becslés csökkentése. Sándor döntése kell.
- [ ] ÁR / KONVERZIÓ (Sándor, 11-23; Jorge is az árat kérdezte): 90 nap alatt 1789 látogató, 83 nézte a csomagokat, 183 jutott a regisztrációs oldalra, 2 regisztrált. Ötletek: olcsóbb, hang nélküli belépő csomag (a hang a fő költség), „órás bérlet” helyett havidíj-érzetű megfogalmazás, napi ár feltüntetése. Előbb mérni: a csomagokat néző látogatók közül hányan mentek tovább a regisztrációra.
- [ ] ÁRAZÁS – HÁROM SZINT (11-23; árak ellenőrizve: gpt-5.4-mini 0,75/0,075/4,50 $, gpt-transcribe 0,0045 $/perc, Stripe 1,5–3,15% + 0,25 € és Billing +0,7%, autónomo 2026 ~300–360 €, tarifa plana nem jár; Azure Neural 16 $/1M – az árlap 11-23-án nem mutatta). Egy perc: MÉRT (napló + /admin) néma 0,9 ct, hangos 1,7 ct · ÓVATOS (30 000 bemenő token, 80% gyorsítótár, 600 karakter hang, 27% áfa, 3,5% Stripe, 0,95 árfolyam) néma 1,3 ct, hangos 2,6 ct · LEGROSSZABB (gyorsítótár sem működik) néma 2,8 ct, hangos 4,2 ct. Maradék egy előfizetőn ÓVATOSAN: 6 órás 15,90 → 4,63 €; 10 órás 24,90 → 6,69 €; 18 órás 39,90 → 8,53 €; írásos 6 óra 11,90 → 5,24 €; írásos 10 óra 17,90 → 7,45 €. LEGROSSZABB esetben minden csomag ~0 vagy veszteség → a gyorsítótárat figyelni kell. Állandó költség óvatosan ~521 €/hó (autónomo 360, könyvelő 80, Railway 40, egyéb 21) → fedezet: ~110 db 6 órás vagy ~75 db 10 órás előfizető; havi 2000 € tiszta haszonhoz ~540 db 6 órás vagy ~375 db 10 órás. A koltsegek_pontos.html ezekkel az óvatos értékekkel van kitöltve (fix259).
- [ ] LECKEHOSSZ – MÉRVE (11-23): a képlet (iskolai óraszám × 60 × 0,3, max. 180) miatt szinte MINDEN lecke 180 perc: a spanyol oldalon az összes (a témakörök 10–30 órásak), magyaron az angol, ének, rajz, testnevelés, magyar 4. o. is. Javaslat (Sándor döntése kell): évfolyam szerinti cél ~4 alkalomra (1–2. o. 80 perc, 3–4. o. 100, 5–6. o. 120, 7–8. o. 140), a témakör súlyával ±25%, a készségtárgyak (rajz, ének, testnevelés, dráma) fele ennyi; kijelzés alkalmakban.
- [ ] EGYSZERŰ KÖLTSÉGSZÁMOLÓ Sándornak: a mért értékek előre beírva, csak az előfizetők számát kell megadni (a koltsegek_pontos.html neki túl bonyolult).
- [ ] HANG CSAK FIZETŐSNEK (ötlet, Sándor kérdezte): hang nélküli csomagnál hangos_perc = 0 → a 🔊 gombok és a hangos mód gombja el sem jelenik. Megoldható, döntés kell (melyik csomag, milyen ár).
- [ ] EGY ÉVFOLYAM IDEJE a javasolt leckehosszal (fő tantárgyak; most / javasolt percben): HU 2. o. matek+magyar+környezet 3470 / 1825 perc (≈30 óra); HU 4. o. +angol 5270 / 3280 (≈55 óra); HU 6. o. matek+magyar+angol+történelem 4915 / 3630 (≈60 óra); ES 2. o. mat+lengua+conocimiento+inglés 3780 / 1675 (≈28 óra); ES 4. o. 3780 / 2105 (≈35 óra); ES 6. o. 3780 / 2520 (≈42 óra). 6 órás bérlettel (270 perc/hó) ez kb. 6–13 hónap, 10 órással 4–8 hónap. Megjegyzés: az ES angol katalógus évfolyamonként csak 1 témakört ad – ellenőrizni.
- [ ] INDULÁSI CÉL (11-23): óvatos számokkal a nullához ~110 db 6 órás / ~75 db 10 órás előfizető kell; lemondásokra 20–30% tartalékkal ~100–150. Az autónomo járulék alacsony jövedelemnél kisebb (~205–300 €) – a gestoríával megbeszélni, MIKOR kell bejelentkezni és mekkora sávval.
- [ ] LEGFONTOSABB MOST: senki nem regisztrál. 183-ból 2 – a magyar hirdetés 131 embert egyenesen a regisztrációs űrlapra vitt, ott átlag 6 mp-et maradtak. Javaslat: a hirdetés a mintaleckére vigyen (regisztráció nélkül kipróbálható), és a végén kérje a regisztrációt; személyes csatornák (tanárok, szülői csoportok, magyar családok Spanyolországban); 5–10 családnak ingyen hozzáférés valódi visszajelzésért.
- [x] (fix256) ÚJ LECKEHOSSZ (Sándor jóváhagyta): 1–2. o. 80 perc, 3–4. o. 100, 5–6. o. 120, 7–8. o. 140; témakör-súly ±25%; készségtárgy (ének, zene, vizuális, artística, testnevelés, Educación Física, dráma) fele. Pl. ES matek 4. o. 90–110 perc, testnevelés 30–55. Visszaállítás: Railway LECKE_HOSSZ_REGI=1. FIGYELEM: aki egy leckében már többet tanult az új hossznál, annál a lecke ideje azonnal letelik (jöhet a záró teszt). Fejléc: új „⏱ Ma 12 perc” / „Hoy 12 min” címke a „Még … perc” mellett (lecke_ma kulcs).
- [ ] 10 TESZTCSALÁD költsége (1 hónap, 450 perc/család): óvatosan (2,6 ct hangos perc, teljes kihasználás) ~118 €, mért árakkal ~77 €; reálisan (60% kihasználás) ~45–70 €.
- [ ] ÖTLETEK (Claude, 11-23): (1) „Az iskolával együtt” – a szülő lefényképezi a heti tanmenetet/házit, a tanár arra a hétre állítja össze a leckéket; (2) Nagyszülő-ajándék – magyar nagyszülők ajándék-tanulást vesznek a külföldön élő unokának (magyar nyelv); (3) Barát-ajánló – mindketten kapnak +2 órát és egy arany kártyát.
- [x] (fix257) VISSZATÉRŐ JELÖLŐ-HIBÁK, TARTÓSAN (Sándor: „5x javítottuk, mindig előjön”): (1) „<FL:en>I have ___ finished</FL>” a beírós feladaton – az OK: a „szövegből kinyert” feladat (_feladat_szovegbol) kimaradt a tisztításból. Most a függvény maga tisztít, ÉS a chat végén egy végső háló minden úton jött feladatot megtisztít (a nyitó feladatnál is). (2) <VOCAB>…</VOCAB> a gyerek kék buborékjában – a gyerek üzenetéből a szerver kiszedi (_gyerek_uzenet_tisztit). (3) A képernyőn is van háló: a tábla, a feladat és a buborékok szövegéből a jelölők eltűnnek (chat.html, MutationObserver). (4) hang_teszt.py 3 új esettel – ha valaha visszajön, a teszt „NE PUSHOLJ”-t ír.
- [x] (fix257) NYELVÓRÁN a lecke ideje mindig 0 volt („Még 179 perc” 20 perc után is): a tanulási időt a nyers fájlnévvel mentjük, a lecke a „fájl::angol@HU” kulccsal kereste. database._tanulas_targy_kulcsok most a nyers nevet is elfogadja. (Kis kockázat: ha egy gyerek ugyanabból a fájlból két nyelvet is tanul, a percek összeadódhatnak – ritka.)
- [x] (fix257) Nyelvválasztó zászlók: zöld csík és világos szegély eltűnt (a .targy-jel svg zöld körvonala ráment a zászlóra).
- [ ] TANULÁSI IDŐ MÉRÉSE (Sándor: a lánya „több mint 21 percet” tanult): a számláló csak az AKTÍV időt méri (megáll, ha a lap háttérben van vagy nincs mozgás; a kitérő nem számít), és bezáráskor az utolsó szívverés utáni pár perc elveszhet. Ha ez kevés, megnézni a tétlenségi küszöböt.
- [ ] ÖTLETEK 2 (Claude, 11-23): „Fizess, ha megtanulta” (lecke-alapú ár, csak a sikeres záró teszt után); „Vacsoraasztali 3 kérdés” – a szülő esténként 3 kérdést kap e-mailben/telefonon, amit megkérdezhet a gyerektől (AI-költség nélkül, a szülő látja az értéket).
- [ ] HOLNAP (11-24) ELLENŐRIZNI a próbaoldalon (fix256–257 push után): (1) angolórán a „Még … perc” beszámítja a korábbi perceket; (2) kilépés/visszalépés után nem ugrik vissza; (3) nincs <FL:en> / <VOCAB> a feladatban és a buborékban; (4) „⏱ Ma … perc” a fejlécben; (5) tiszta zászlók; (6) 2. o. matek lecke 60–100 perc. A hang_teszt.py 11-23-án: 58/58 rendben.
- [ ] NAGYSZÜLŐ-AJÁNDÉK (Sándor: „nézzük meg”) – terv: ajándékkártya (nyomtatható PDF + kód, rajta a gyerek neve), pl. 3 hónap 10 óra ~69 €; a nagyszülő fiók nélkül fizet, e-mailben kapja a kártyát; a szülő a „Szülőknek” részben beváltja. A fizetés bekötése (Stripe) után építhető.
- [-] „Fizess, ha megtanulta” – Sándor: elvetve.
- [ ] Ötletek 3 (Claude): „Iskola spanyolul, otthon magyarul” (a spanyol iskolai anyagot magyarul magyarázza a gyereknek ÉS a szülőnek – Spanyolországban élő magyar családoknak); „Nyáron szünetel ingyen” (csak tanév közben fizet); írásos 10 óra 14,90 € (óvatosan ~5,20 € marad).
- [ ] KARÁCSONY (Sándor, 11-23): a nagyszülő-ajándékkártya most jönne jól, de a fizetős rész még nem működik. Döntés kell: fizetés (Stripe) bekötése karácsony előtt (~4 hét), előtte gestoría (számlázás, autónomo-bejelentkezés időpontja).
- [ ] CSOMAG-ÖTLET „GYŰJTŐ-BÉRLET” (Claude saját): éves előfizetés + a gyerek kártyáiból az év végén NYOMTATOTT album hazapostázva (koltsegek.html: album ~14 € + posta ~5 €). Ajándéknak is: „Egy év tanulás + saját album”. Kérdés: nyomda, postaköltség Spanyolországba és Magyarországra.
- [ ] 10 € ALATTI BELÉPŐ (Jorge kérése): „Írásos 5 óra 9,90 €” (300 perc) – óvatos számokkal ~3,30 € marad, reálisan ~5 €.
- [ ] ÍRÁSOS 6 ÓRA 9,90 € (Sándor kérdése): marad óvatosan (1,28 ct/perc, 27% áfa, 3,5% kártyadíj, teljes kihasználás) ~2,60 €; mért árakkal teljes kihasználásnál ~4,65 €, 60%-nál ~5,90 €.
- [ ] KARÁCSONYI INGYENES AJÁNDÉKKÓD (Claude ötlete, fizetés nélkül is megy): a szülő/nagyszülő ingyen küldhet egy kódot (pl. 5 óra) egy gyereknek → új regisztrációk, karácsonyi ok a megosztásra. Korlát: pl. 50 kód (költség óvatosan ~3–8 €/gyerek). Gestoríának feltenni: eladhatok-e pár ajándékkártyát/előfizetést próbaként autónomo nélkül, és mikortól kell bejelentkezni?
- [ ] ALBUM (Sándor: „mentsük el, jó ötlet”): utánanézni, mennyibe kerül egy egyedi, nyomtatott album matricákkal, és hány darabtól vállalják a nyomdák (minimum példányszám).
- [ ] AJÁNLÓ – „Hozd el a barátod” (most is megcsinálható, fizetés nélkül): minden szülőnek saját meghívó link; ha a barát regisztrál ÉS a gyereke legalább 15 percet tanul, mindkét család +2 órát kap (a gyerek egy arany kártyát). Karácsonyi szöveggel is mehet. Költség óvatosan ~1–3 € / család.
- [-] Ingyenes karácsonyi ajándékkód – elvetve: lényegében ugyanaz, mint a mostani ingyenes próba.
- [ ] AJÁNLÓ csak FIZETÉS UTÁN (Sándor jogos kifogása: kamu e-mail, ismerős meghívása, aki sosem fizet): jutalom csak akkor, ha a meghívott család ELŐFIZET (pl. a meghívó +2 óra vagy egy olcsóbb hónap). Fizetés nélkül nem építjük.
- [ ] FŐ IRÁNY (11-23): árazásban az írásos csomag (pl. 6 óra 9,90 €) a járható út; a legnagyobb gond viszont a regisztráció. A spanyol hirdetés 11-23-tól a mintaleckére visz – pár nap múlva megnézni a mintalecke lépésmérését (meddig jutnak) és a regisztrációkat.
- [x] (fix258) HANG NÉLKÜLI CSOMAGOK (Sándor döntése): a csomagok oldalán kapcsoló „✍️ Hang nélkül / 🔊 Hanggal”, alapból hang nélkül. Hang nélkül: 6 óra 9,90 €, 10 óra 14,90 €, 18 óra 24,90 € (csomagok.py: alap_iras, pro_iras, max_iras; hangos_perc = 0). Hanggal marad 15,90 / 24,90 / 39,90 €. Az óra = 45 perc (tanóra), a lapon mellette a perc is ott áll → nem félrevezető. JAVÍTOTT számok (1 óra = 45 perc!): marad óvatosan ~3,75 / 5,20 / 8,10 €, reálisan ~5,40 / 7,90 / 12,90 €.
- [ ] FIZETÉS INDÍTÁSA ELŐTT: hang nélküli csomagú családnál (hangos_perc = 0) a 🔊 gombok és a hangos mód gombja EGYÁLTALÁN ne jelenjenek meg (most csak a keret 0 lenne → „elfogyott” üzenet).
- [x] (fix259) A hang nélkül / hanggal kapcsoló a csomagok oldalán MINDEN LAPON külön (Sándor kérése), nem közös a lapok fölött. Fölötte egy fehér címke: „Minden bérlet kérhető hang nélkül vagy hanggal – a lapon tudsz váltani.” A lapon vált az ár, a hang-sor és az „Ennyiért kérném” gomb csomag-kulcsa (alap_iras ↔ alap stb.).
- [x] (fix260) A lapon lévő kapcsoló alatt egy rövid sor magyarázza a különbséget (vált a kapcsolóval): „A gyerek olvas és ír – a tanár írásban válaszol.” / „A tanár felolvas, és a gyerek beszélhet is vele.” (ES: „El niño lee y escribe; el profe responde por escrito.” / „El profe lee en voz alta y el niño también puede hablarle.”)
- [x] (fix261) ÓRA → PERC MINDENHOL (Sándor: „az órát alkalomnak értették”, Jorge is): bérletnevek „270 / 450 / 810 perc / hó” (ES „… min / mes”); a lapon „Bármelyik tantárgyra”; átvihető PERCEK; segítő, napi jelentés, GYIK-blokk a csomagok oldalon („Mi számít tanulási percnek?”), fióktörlés szövege, ÁSZF 7. és 9. pont (HU+ES), GYIK oldal („a számláló megáll”). A GYIK „Meddig tart egy lecke?” válasza az új leckehosszra javítva (fix256). A jogi mappa (DPIA, nyilvántartás) nem érintett.
- [ ] PAGESPEED (11-24): gép 98/95/100/100, mobil 97/95/100/100 – nagyon jó. Javítandó: (1) statikus fájlok gyorsítótár-ideje (1,1–1,8 MB ismételt letöltés), (2) a főoldal képei túl nagyok (1–1,9 MB megtakarítható, WebP + méret), (3) „Elkezdem →” gomb (fo-gomb) gyenge színkontraszt, (4) képek width/height hiányzik. A Geekflare 27-es teljesítménye félrevezető (más mérési hely/beállítás) – a Google PageSpeed a mérvadó.
- [x] (fix262) Böngésző-gyorsítótár: betűtípus 1 év, kép 7 nap, verziós CSS/JS 1 év (app.py _biztonsagi_fejlecek). FIGYELEM: azonos néven cserélt képet a visszatérő látogató max. 7 napig a régiként láthatja. GYIK „Meddig tart egy lecke?” pontosítva: 30 perc után szintfelmérő (hibátlan → továbbléphet), különben a leckezáró teszt.
- [ ] GEEKFLARE (11-24): LCP 4,7 s, CLS 0,219 (4 elrendezés-ugrás), TBT 840 ms, 12 hosszú feladat, max. FID 1430 ms – a főoldalon sok a JavaScript-munka (gyanú: Lumi animáció / pixelelemzés) és a képek méret nélkül ugrálnak. Javaslat: képek WebP + width/height, Lumi indítása később (a betöltés után). A hirdetésből érkezők 2–5 mp alatt döntenek – ezért számít.
- [ ] PERC KEREKÍTÉS (Sándor ötlete): 270→300, 450→480, 810→840 perc. Többletköltség előfizetőnként havonta teljes kihasználásnál óvatosan ~0,40 € (írásos) / ~0,80 € (hangos), reálisan ~0,26 / 0,50 €.
- [ ] SZABÁLY (fix262 óta): KÉPET SOHA NE CSERÉLJ UGYANAZZAL A FÁJLNÉVVEL – adj új nevet (pl. kep_2.png), vagy szólj Claude-nak. Különben a visszatérő látogató 7 napig a régit látja. Szöveg-, HTML-, oldalmódosításra ez NEM vonatkozik: az azonnal frissül.
- [ ] FIZETÉS BEKÖTÉSE ELŐTT DÖNTENI: percek felkerekítése (270→300, 450→480, 810→840)? Lásd a fenti számokat.
- [ ] KÖLTSÉGCSÖKKENTÉS – ÖTLET (Claude, 11-24): rövidebb tanári válaszok. A költség nagyobb része (gyorsítótárral ~75%) a tanár SZÖVEGE (kimenő token). Ha a tanár ~30%-kal rövidebben ír, a perc ~20%-kal olcsóbb, ÉS a gyereknek is jobb (Sándor: „szövegfal”, unalmas). Tanítást érint → Sándor jóváhagyása + tanar_teszt kell.
- [x] MODELLCSERE ELLENŐRIZVE (11-24, Gemini cikk-összefoglalója alapján): GPT-6.2 Sol 2,00 / 0,10 / 10,00 $ (be / gyorsítótár / ki, 1M token), Astra 8 / 0,40 / 40 $, GPT-6.1 Terra 1 / 5 $ – a mostani gpt-5.4-mini 0,75 / 0,075 / 4,50 $. A Sol percenként ~2,2× DRÁGÁBB lenne (~1,9 ct a mostani ~0,87 ct helyett), nem olcsóbb. A 6-os modelleket okt–nov-ben a tanar_teszt már kipróbálta (luna, sol, terra). OpenRoutert a TutorIA nem használ (közvetlenül az OpenAI-t hívja).
- [x] (fix263) Csomagok: az ár mellett „/ hó · áfával” („/ mes · IVA incluido”); az ÁSZF 7. pontja is írja: „Az árak véglegesek, az áfát tartalmazzák”. GYIK: „kb. 100 perc, 120 perc…” (HU+ES). Lumi csak az oldal betöltése után indul (max. 4 mp várakozás) – lumi.js. Főoldal: a kisfiú képe előre lefoglalja a helyét (width/height), nem ugrik az oldal.
- [ ] ÉVES ELŐFIZETÉS (Sándor fél tőle): óvatos számokkal (gyorsítótárral) minden csomagon marad pénz (pl. írásos 6 óra 99 €/év → ~2,70 €/hó; hangos 159 €/év → ~2,90 €/hó). Ha a gyorsítótár NEM működne, havonta és évesen is mínusz lenne – ezért a [CACHE] naplót figyelni kell. Döntés a fizetés bekötése előtt.
- [ ] RÖVIDEBB TANÁRI VÁLASZOK: Sándor kérdése, mennyire befolyásolja a tanítást → előbb tanar_teszt (pár €): ugyanazok a leckék rövidebb utasítással, összevetve.
- [x] Gemini 4 Neon ára ~3 / 15 $ (be/ki, 1M token) – kb. 4× drágább a mostaninál.
- [ ] (fix264) RÖVIDEBB TANÁRI ÜZENETEK – PRÓBA: app.py TANAR_ROVID kapcsoló (alapból KI, élesen semmi nem változik). Mérés Sándor gépén: `python tanar_teszt.py --ora 6` kétszer – egyszer simán, egyszer `$env:TANAR_ROVID = "1"` után (ugyanaz a véletlen sorrend, seed 12345). A két jelentést (tanar_teszt_jelentes_hu_…md) Claude összeveti: hiba, érthetőség, kimenő token / ár. Csak akkor élesítjük (Railway: TANAR_ROVID=1), ha a tanítás nem romlik.
- [ ] RAILWAY [CACHE] (11-23 napló): a nagy hívások 88–96%-a gyorsítótárból – rendben. Elég havonta egyszer ránézni.
- [ ] (11-24) TANAR_ROVID MÉRÉS KÉSZ: 6 óra, 36 hívás mindkettőben. Hiba 13 biztos/6 gyanús → 5/3. Átl. tanári üzenet 95 → 60 szó, kimenő token −25%, válaszidő 5,6 → 4,4 mp. Tartalom megmaradt (magyarázat + példa + feladat). Következő: Railway PROBA-n TANAR_ROVID=1, pár valódi óra után döntés a main-ről.
- [x] (11-24, fix265) Robotos feladat „csak számsor”: CSAK a tanar_teszt hibája volt (élesben a 6×6 pálya rendben megjelenik). tanar_teszt.py most érthetően leírja a pályát a teszt-gyereknek.
- [x] (11-24) „Benvesd a kezed”: egyszeri AI-elírás az óra közben, nem sablon/tananyag (sehol nincs a fájlokban). Nincs mit javítani; ha gyakran előjön ilyen, szabály kell.
- [ ] ‼️ ELSŐBBSÉG – FIZETÉS INDÍTÁSA ELŐTT / 20+ GYEREK FÖLÖTT (Sándor: „kapjon prioritást, akár a csomagáron is lehet csökkenteni, vagy több a bevétel”). GYORSÍTÓTÁR-ÁTRENDEZÉS: most minden új óra első üzenete (és 5–10 perc szünet utáni) teljes áron megy (~33 ezer token). MÉRÉS (11-24, helyben, 1 gyerek × 3 tantárgy): a tanári utasítás ~68%-a minden órán azonos, de a változó részek szét vannak szórva: 1. sor a tanár neve (gyerekenként más); „Tanítványod/Tantárgy/Aktuális témakör” sorok; több helyen az évfolyam (pl. 2. osztály 7 helyen); KERETTANTERVI ANYAG blokk; a tantárgyfüggő feladattípus-lista (27-től) középen; ÚJ TANTÁRGY blokk. 4 változat: HU / ES × rendes / nyelvóra. TERV: kapcsoló (alapból KI), a változó részek a végére, közös prompt_cache_key (pl. tutoria-v1); Sándor csak PowerShellben futtat 2× tanar_teszt-et (nem kell az oldalon tesztelnie), Claude helyben méri az azonos előtagot. Haszon: ~1–1,5 ct óránként az elején → ~1 €/gyerek/hó (100 gyereknél ~100 €/hó). A DeepSeek és a Gemini is ezt javasolta (a DeepSeek „1,25× írási ár” állítása az OpenAI-ra NEM igaz). Mérőszkript: /tmp-ben volt (cap.py: a /chat/send hívást elkapja, a promptot kiírja).
- [ ] (11-24) LÁTOGATOTTSÁG: a /login oldalon érkezők (11-24: 29 a 53-ból, pedig csak Sándor lépett be) valószínűleg botok/saját böngésző → a /login-t ne számoljuk az érdeklődők közé (kis munka). Sándor: minden családi eszközön nyissa meg egyszer: tutoriacademia.com/nem-szamolj
- [-] (fix266 → VISSZAÁLLÍTVA fix267, Sándor: „ez nem jó irány”; a „veled együtt” azt sugallja, hogy a szülő is taníthat; az „AI téved” ne legyen kiírva) FŐOLDAL BIZALOM (egy FB-hozzászólás után: „leülök olvasni, tanítás helyett?”): „Te pihensz, ő tanul” → „Ő gyakorol, te látod, mit tanult”; „Kicsiknél együtt”; „Nem helyetted tanít – veled együtt”; új pont „És ha téved?”; „Ki áll mögötte?” (név és fotó NÉLKÜL); ár a 120 perc mellett (9,90 €-tól) a főoldalon és a regisztrációnál. NYITOTT: a 18 mp-es VIDEÓBA bele van égetve a „Te közben pihenhetsz.” felirat (anya a kanapén, gyerek egyedül) – ellentmond az új üzenetnek; döntés: marad / elrejtjük / új videó (pénzbe kerül). FIZETÉS INDÍTÁSAKOR átírni: „így semmi nem terhelődik” (a próbára igaz, a megújuló előfizetésre nem).
- [ ] (11-24) Sándor: a fejléc bal felső „kötél” (Lumi lóg a logón?) továbbra sem jó – képernyőképpel megmutatja, mikor kapja el.
- [x] (fix269, 11-25) GYORSASÁG – adatok (nov. 4–22.): 1789 látogató, a főoldalon a középérték 4 mp (hirdetésből 5 mp), csak 47 görgetett; 183 regisztrációs oldal → 2 beküldés; mintalecke 92 kezdte / 8 befejezte. Mérés lassú 4G + 4× lassabb telefon: első tartalom 3,1 mp → 1,0 mp, teljes betöltés 6,9 → 2,4 mp. Javítás: (1) gzip tömörítés (app.py _tomorit, vészfék TOMORITES=0; style.css 132 → 29 KB, HTML 70 → 22 KB); (2) a 13 Lumi-kép csak Lumi indulásakor töltődik (lumi.js kepekElore); (3) főoldali kisfiú: diak.png 238 KB → diak_v2.webp 36 KB (ÚJ NÉV, a régi fájl marad). Nem tudtuk élesen mérni (a Railway saját tömörítése ismeretlen) – Sándor után: Railway naplóban nincs [TOMORITES] hiba.
- [ ] (11-25) Mintalecke 2. o. végigjátszva (jó és rossz úton): tartalmilag rendben. A fő gond nem a minta, hanem hogy a látogatók 4–5 mp alatt elmennek. Következő: „meleg” látogatók (ismerősök, csoportok); a videó-poszter (142 KB) a hajtás alatt is azonnal töltődik – lehetne lusta betöltésű.
- [ ] (11-25) PROBA [CACHE] 0%: egy órán belül egymás utáni üzenetek is 0% (09:43–09:44, Hon- és népismeret 5., child 5), a rendszer-prompt hossza változott (47577 → 47311 → 47014), de a 3. és 4. azonos hosszú volt, és az is 0%. Helyben (Matematika, 75 mp különbséggel) a rendszer-prompt BITRE AZONOS, prompt_cache_key megvan. Kérdés: a main naplóban mennyi a [CACHE] egy órán belül? Ha ott 80–95%, ez csak a próbán van (kevés forgalom / OpenAI útvonal); ha ott is 0%, ki kell deríteni (pénzbe kerül!). A fix269 tömörítés NEM okozhatja (az a böngésző felé megy, nem az OpenAI felé).
- [x] (fix271, 11-25) Geekflare a próbán fix269 után: LCP 4,7 → 2,7 mp, FCP 1,8 mp, oldalméret 974 KB; Performance 38 (TBT 730 ms, CLS 0,224, Max FID 1500 ms). Okok helyben mérve: (1) CLS = betűcsere (tartalék betű → Nunito, gépen 0,17) → base.html: a Nunito fájlok preload-dal indulnak (latin-ext csak HU) → CLS 0; (2) a leghosszabb blokkolás Lumi helykeresése (induláskor ~6000 elementsFromPoint, fele ismétlés) → lumi.js verem() emlékezik egy lefutáson belül → 2,2 s → 0,9 s (4× lassított CPU), Lumi helye ugyanaz. Ha még kell: Lumi helykeresését tovább gyorsítani (pl. ritkább lépés) – ez már a viselkedését is érintheti, csak Sándor OK-jával.
- [ ] (fix272, 11-25) LUMI VISSZAÁLLÍTVA a fix269 előtti állapotra (Sándor: „kaotikusabb, nem ül le, a kötél a logó fölé megy, Lumi eltűnik, a GYIK-nál ki sem jön – eddig jó volt”). Helyben NEM tudtam előidézni (a GYIK-nál régi és új változatban is kijön; azonos véletlennel ugyanoda áll). Ha a visszaállítás után is így van → régi hiba, nem a fix269/271 okozta (akkor Lumi külön átnézése). Ha megszűnik → a fix269 (képek később) vagy fix271 (verem-emlékezés) volt a hibás, egyenként visszatenni. Geekflare 11-25 fix271 után: Performance 61, CLS 0, TBT 400 ms, LCP 2,9 s; PageSpeed mobil Speed Index 4,2 s.
- [ ] (11-25) LUMI A GYIK-NÁL NEM JÖN KI Sándornál (gépen) – a fix272 visszaállítás UTÁN IS → RÉGI hiba, nem a mai módosítás. Helyben (1350 px, kint és belépve) kijön. Kell: képernyőkép / ablakméret / görgetett-e azonnal. Utána a fix269 (Lumi-képek később) és fix271 (helykeresés gyorsítása) visszatehető egyenként. Csomagok oldal: a „Jelezted – szólunk, amint indul” NEM hiba – Sándor korábban rányomott az „Ennyiért kérném”-re; a felirat szövege Sándornak nem egyértelmű (döntés kell).
- [ ] (fix275, 11-25) A GZIP TÖMÖRÍTÉS (fix269) MIATT LUMI A GYIK-NÁL NEM JÖTT KI a próbán (Sándor: TOMORITES=0 után jó). Helyben nem jön elő. Most ALAPBÓL KI (app.py), a Railway TOMORITES változó törölhető. Ki kell deríteni, miért (lehet, hogy a Railway amúgy is tömörít – akkor nem is kell). A fix269 Lumi-képek-később és a fix271 Lumi-helykeresés-gyorsítás KIVÉVE (fix272) – ezek valószínűleg ártatlanok, a TBT miatt egyenként visszatehetők, Sándor OK-jával. Lumi helyezkedése több oldalon „nem a legjobb” (Sándor) – később.
- [x] (11-26) MAIN [CACHE] rendben: órán belül 93–99% (11-25 13:54–14:04, 11-26 09:04–09:25). 0% csak az óra első üzenete és a kis (~400 token) segédhívások – utóbbiak 1024 token alatt nem is tárolhatók, elhanyagolható költség. A proba 11-25-i 0%-a nem ismétlődött a mainen.
- [ ] (11-26) LUMI A GYIK-NÁL a MAINEN SEM jön ki (Sándor), pedig ott a tömörítés KI van → a gzip-elmélet valószínűleg téves. Helyben 1280–1745 px széles, 560–800 magas ablakban, kint és belépve is kijön. Ha Lumi nem talál helyet (indul(): h == null), bent marad a logóban – valószínű ok. Lumi-javító körben: hibakereső mód (?lumi=nez) + tartalék hely, ha nincs jó felület. Kérdés Sándornak: Ctrl+F5 után is?
- [ ] (11-26) LÁTOGATOTTSÁG: dátumválasztó (naptár) az admin oldalon, hogy tetszőleges napot/időszakot lehessen nézni (Sándor kérése).
- [x] (fix280) MINTALECKE LÉPÉSMÉRÉS – OK: a mérés jó, de a „kezdések” egy részét böngészőnek álcázott gépek (linkbejárók) adták: megnyitják a /minta/N oldalt, JS-t nem futtatnak, így lépés sincs. Most a „kezdte” csak az első lépés jelzésekor számít (app.py mintalecke_lepes n=0). ELŐZMÉNY: a letöltésekben a minta_lepesek mindig üres → nem látszik, hol hagyják abba. 11-25: 21 kezdte (évfolyamonként 3–4, ebből 13 belső – valószínűleg Sándor vagy gép), 0 fejezte be. Javítani, mielőtt a mintaleckéről döntünk.
- [x] (fix290) SZÓJEGYZÉK KERESŐ KÉSZ (chat.html, mindkét oldal): keresőmező a szójegyzék tetején, 6 szótól látszik, mindkét nyelven és ékezet nélkül is keres („viz” → víz), „Nincs ilyen szó” jelzés. ELŐZMÉNY: a szójegyzék tetején keresőmező, a saját nyelven (HU/ES) is lehessen keresni, ha már sok szó van. Mindkét oldal.
- [x] (fix281, csak HU oldal) NYELVÓRA – megoldva: a naplóból kiderült, a 10 szó egy sorban = 10 <VOCAB> jelölő a kérdés után, amit a program „választéknak” vett. Most: 4-nél több jelölő vagy a kérdésben már felsorolt szavak → nem látszik (a szójegyzékbe bekerül). Plusz tanári szabály: választós kérdésben csak EGY jó válasz, közeli jelentésű szó nem lehet rossz lehetőség, ugyanaz a kérdés ne ismétlődjön, egy üzenetben max. 3 VOCAB. NYITOTT: spanyol oldalon (angol óra) is kell? – Sándor dönt. Mérés: python tanar_teszt.py --tantargy idegen --evfolyam 8 --ora 2. ELŐZMÉNY: „Melyik szó jelenti azt, hogy »valószínűleg«: seguramente, probablemente vagy tal vez?” – (1) KÉT jó válasz is van (seguramente ≈ valószínűleg/biztosan, probablemente = valószínűleg) → szabály: választós feladatban csak EGY opció lehet helyes, közeli szinonima nem lehet zavaró opció; (2) utána a szólista („el futuro, seguramente, …, tal ve”) a szövegben – honnan jön? Képernyőkép kell. Sándor: nem ezt az egyet, hanem az ilyen HIBATÍPUST javítani.
- [-] (11-26) Sándor ötlete: a lecke szövegét és hangját egyszer legyártani, AI csak a gyerek kérdésére. Elvetve: a tanítás minden válaszhoz igazodik (rossz válasznál másképp magyaráz), előre gyártott szöveggel ez elveszne; a gyorsítótár már most 93–99%-kal olcsóbbá teszi az ismétlődő részt.
- [ ] (11-26) VIDEÓK helye: kinézet képek/facebook/hirdetes – HU végleges: tutoria_reel_este_v7.mp4 (ugyanez van a főoldalon); ES: tutoria_reel_este_es.mp4 és tutoria_reel_zsiraf_es.mp4 (zsiráfos HU változat nincs). Profi FB-hirdetések: később, ha a csoportokból jön regisztráció.
- [ ] (11-26) FB-csoportok: a régi gyerekruhás oldal (~3000 követő) és az andalúziai/Cádiz csoport (~2100) – ide mehet a „véleményt kérek” bejegyzés (HU / ES).
- [ ] (11-26) LÁTOGATÓSZÁM IS FELFÚJT lehet ugyanezektől a gépektől (pl. 11-24: 29 belépés a /login oldalon, pedig csak Sándor lépett be). Ötlet: „valódi látogató” = akinél a böngésző JS-e is jelzett (pl. görgetés-/időmérő jel). Később.
- [ ] ‼️ (11-26) LÁTOGATOTTSÁG ALAPOS ÁTNÉZÉSE (Sándor: „ez adja nekünk az infót, nincs hőkameránk – pontos, mindenre kiterjedő beállítás kell”). Terv: (1) gépek kiszűrése: „valódi látogató” csak akinél a böngésző JS-e jelzett; (2) minden szám mellé magyarázat; (3) dátumválasztó (naptár); (4) tölcsér: főoldal → mintalecke (lépésenként) → csomagok → regisztráció → első óra; (5) forrás pontosan (FB csoport / hirdetés / Google / közvetlen); (6) régi és új számok összevethetők legyenek.
- [ ] (11-26) Facebook: a feltöltött videót Reelként tette ki (nem a bejegyzések között látszik), a zsiráfosat rendes bejegyzésként. Kétszer is felment – az egyik törölhető.
- [ ] (11-26) Lumi a MAIN GYIK-nál frissítés (Ctrl + ⟳) után sem jön ki → régi hiba, Lumi-körben.
- [x] (fix282) Nyelvóra-szabály a SPANYOL oldalon is (angolóra; Sándor: „ha nem árt, igen”) + kiegészítős mondatnál csak egy lehetőség illhet (a teszt hozta: „I have ___ finished” → already és just is jó). tanar_teszt 11-26 (8. o. spanyol+angol, fix281 után): spanyolnál a lehetőségek már egyértelműen különbözők (el mundo / la tecnología / el futuro); 2 biztos hiba az angolon (kétértelmű kiegészítés, „már minden szót ismersz”, aztán új szó).
- [ ] (fix282) A BETŰ-ELŐTÖLTÉS (fix271, base.html) KIKAPCSOLVA – Sándor szerint 11-25 óta Lumi a GYIK-nál nem jön ki (11-24-én 10/10 jó volt); a 11-25-i változásokból ez maradt az egyetlen minden oldalt érintő. Ha ezután kijön → ez volt; ha nem → tovább keresni (index/app.py többi változása). A gépi elrendezés-ugrás (CLS) ettől visszajöhet.
- [x] (11-26) LUMI GYIK OKA MEGVAN (Sándor gépének böngészőjében, azonos ablakméretben összevetve): a main és a proba GYIK oldala csak a 7 betű-előtöltő sorban különbözik (main: fix271 van, proba: fix282 nélküle). Proba: Lumi kijön; main: Lumi bent marad (nem talál helyet). → a fix282 a javítás, mehet a mainre. Helyben (headless) nem jön elő – időzítésfüggő. Mellékesen: a main a lumi.js-t már TÖMÖRÍTVE kapja (21 KB a 68 KB helyett) – a Railway/edge magától tömörít, a saját gzip (fix269) felesleges, maradjon KI.
- [x] (fix284) LUMI MAIN GYIK – A VALÓDI OK (a betű-előtöltés kivétele után is rossz volt): Sándor gépének böngészőjében a main GYIK-on Lumi induláskor nem talált helyet és többé nem próbálta (window.__lumi.hely() = null), pár mp-cel később ugyanott már talált (__lumi.doboz() = DETAILS.fp-k0). A main Cloudflare-en át megy, más az időzítés. Javítás: lumi.js kijonHaLehet() – ha nincs hely, 0,7 mp-enként még 6-szor próbál. A fix282 (betű-előtöltés ki) ezért visszatehető lenne – később, Sándor OK-jával.
- [x] (11-26) AI-modell figyelő ütemezett feladat MEGVAN (11-17 óta, hétfőnként 11:13, push értesítés; utoljára 11-23, következő 11-30). Claude tévesen mondta, hogy nincs.
- [x] (fix285) LÁTOGATOTTSÁG 1. kör: (1) VALÓDI LÁTOGATÓ = a böngésző jelzett (új „lat” jel 1 mp után, vagy idő/görgetés/kattintás/mintalecke-lépés/űrlap) – a gépek külön számban („+ N gép vagy azonnal távozó”); a tölcsér (Hol akadnak el?) már csak valódiakat számol; a napi táblában „Valódi” oszlop. (2) NAPTÁR: tol–ig dátum, a letöltés is ezt az időszakot adja (max. 400 nap). (3) Magyarázat a tölcsér fölött. Figyelem: a „lat” jel csak a feltöltés után indul – a régebbi napoknál a valódi szám csak azokat mutatja, akik görgettek/kattintottak/elhagyták az oldalt (alacsonyabb lehet).
- [x] (fix287) LÁTOGATOTTSÁG 2. kör KÉSZ: magyarázat a tölcsér minden sora alatt; új lépés „Elkezdte az első órát” (regisztráció napján, ugyanazon eszközön); forrásnevek (fb_hirdetes_hu = „Facebook-hirdetés (magyar)”, fb_hirdetes_es = spanyol; Sándor 11-26-án beállította a két hirdetés linkjét); mintalecke lépésnevek. ELŐZMÉNY: minden szám mellé rövid magyarázat; „első óra elkezdve” lépés a tölcsér végére; forrás pontosítása (melyik FB-csoport – utm_source linkek Sándornak); a mintalecke lépéseinél a lépés NEVE (ne csak sorszám).
- [ ] (fix286) LUMI MAIN GYIK – fix284 után IS rossz (Sándor). Sándor böngészőjében mérve: az új kód kint van, a hely MOST megvan (helyDoboz OK), ugyanaz a kód utólag lefuttatva KIJÖN – tehát betöltéskor akad el. Gyanú: a görgetés-figyelő (bejon) „kijott=true”-t tesz, majd a kijövés hibára fut (nincs hely → h1.y), és utána a „kijott” örökre lezárja az utat. Javítás: hiba/hely nélkül a jelző visszaáll, 4 mp-es újrapróba; HIBAKERESŐ NAPLÓ: tutoriacademia.com/gyik?lumi=nez → window.__lumiNaplo (Claude olvassa ki). Ha ez sem segít, a naplóból látszik az ok.
- [ ] ‼️ SZABÁLY (Sándor, 11-26: „ami működik, ahhoz ne nyúljunk”): (1) ami jól működik (Lumi, lecke, feladatok, regisztráció, csomagok), azt csak külön feltöltésben, egy dologként módosítjuk; (2) közös fájlt (base.html, lumi.js, app.py fejlécek/after_request, style.css) csak kifejezett ok mellett; (3) MINDEN main-feltöltés után Claude Sándor böngészőjében megnézi a main oldalt (főoldal, GYIK + Lumi, csomagok, egy lecke) – a main a Cloudflare miatt másképp viselkedhet, mint a proba; (4) ha valami elromlik: azonnal visszaállítás, utána keresgélés.
- [ ] (11-26) LUMI MAIN GYIK: Sándor saját Chrome-jában 10 betöltésből egyszer sem jön ki (fix286 után is); a Claude-böngészőben (külön profil) kijön. Következő: Claude-in-Chrome bővítménnyel Sándor Chrome-jában megnyitni: tutoriacademia.com/gyik?lumi=nez → window.__lumiNaplo. Tartalék: ha nincs hely, fix biztonságos helyre üljön. Hirdetések 11-26: magyar napi 5 €, spanyol napi 10 € (anyukás videó).
- [x] (fix288→289) Főoldal „Hogyan működik?” 2. lépés: a magyar oldalon a kép helyett rajzolt doboz (mint a spanyolon) – telefonon nem vágja le a Matematikát. Sándor ellenőrizte.
- [ ] ‼️ HIBA (Sándor, 11-26): LUMI A MAIN OLDAL GYIK-JÁN NEM JÖN KI (Sándor Chrome-jában; a proba GYIK-on és a main többi oldalán jó). 11-24-ig jó volt. fix282/284/286 nem oldotta meg. Következő: Sándor Chrome-jában (Claude-in-Chrome bővítmény) megnyitni tutoriacademia.com/gyik?lumi=nez és kiolvasni window.__lumiNaplo; tartalék: ha nincs hely, fix biztonságos helyre üljön.
- [ ] (11-26, Sándor) MAGYAR FELOLVASÁS: a mondatvégi hangsúly/hanglejtés nem jó (pl. kérdésnél, felsorolásnál). Később megnézni: Azure SSML (prosody / mondatvégi írásjel), másik magyar hang (Noémi ↔ Tamás), rövidebb mondatok. A hanghoz csak Sándor OK-jával nyúlunk.
- [ ] (11-26) NÉPSZERŰSÍTÉS – ötletek: (1) külföldön élő magyar családok és magántanulók FB-csoportjai (magyar tananyag külföldön) – legerősebb; (2) otthonoktatók csoportjai; (3) valódi szülői visszajelzések engedéllyel az oldalra; (4) 1–2 tanító ingyen használja és ajánlja; (5) második hirdetésvideó a valódi leckéről. Megfigyelés: sokan jönnek, de félnek az AI-tól – ötlet: a főoldal első képernyőjén az „AI-tanár” felirat helyett/mellett a gyakorlás legyen elöl (A/B mérés a látogatottságon).
- [x] (11-26) fix292: ÖT ÚJ MATEK-FELÜLET 3–4. o. (HU és ES): irasbeli (írásbeli összeadás/kivonás lépésről lépésre, maradékkal), szamvonal (számegyenes nagyítóval, 100/1000/10000), muveletisor (műveleti sorrend, zárójel), kombinacio (maci öltöztetése, sapka × póló), merlegkg (kétkarú mérleg súlyokkal, kg/dkg/g – ES: kg/g, aztán átváltás). Próbán Sándor nézze meg (Feladat-próba lista), utána külön main deploy. Megjegyzés: a régi "szamegyenes" név a béka felületé, ezért lett az új neve szamvonal. – KÉSZ (főoldalon)
- [x] (11-26, fix293 kész: az öltöztetős feladat AI-macija és rétegei, 4 szín) KOMBINACIO: a maci rajza „nagyon gagyi” (Sándor). Újra kell rajzolni szebbre (pl. AI-képes figura, mint a krokodil: static/figurak/), a sapka- és pólószínek maradjanak cserélhetők. A többi 4 új felület rendben.
- [x] (11-26) META HIRDETÉS: Audience Network kikapcsolása a hirdetéssorozatokon (sok robot/véletlen kattintás: 74-ből 53 kattintás a videós HU hirdetésen). Utána a látogatottság oldalon a „Valódi” számot nézni, nem a Meta kattintásait. – KÉSZ (Sándor kikapcsolta)
- [x] (11-26) fix293 IRASBELI: a maradékot a gyerek MAGA írja be (összeadásnál a következő oszlop tetejére, kivonásnál a lenti szám mellé), ahogy a régi oszlopos táblában (Sándor kérése); a magyarázat megmaradt. muveletisor és kombinacio leírásába: ELŐTTE magyarázza el a tanár.
- [x] (11-26) fix294 IRASBELI: minden művelet-fajta első példája vezetett (lépésenként, magyarázattal), a többit a gyerek EGYEDÜL csinálja, mint a régi oszlopos táblában (bármelyik négyzetbe ír, maradékot is, OK-ra ellenőriz, hibás oszlop piros + magyarázat). Alapból 2 azonos fajta művelet. KOMBINACIO: a kérdés („Hány különböző öltözet lett?”) most a számgombok fölött is ott van.
- [x] (11-27) fix295 KOMBINACIO: a végén számok helyett SZÁMÍTÁSOK közül választ („Melyik számítással kapod meg?” 3 · 2 = 6 / 3 + 2 = 5 / …) – így arra jön rá, hogy ez szorzás (Sándor: a számokat nem értette, a macikat csak meg kellett számolni).
- [x] (11-27, fix296 kész, egyelőre CSAK a magyar oldalon – spanyolra Sándor OK-ja kell) MINTALECKE 8. o. (függvénygép): a „kérdezz bátran” lépésnél az „Értem, jöhet a következő!” gomb után nincs következő feladat, rögtön vége. Sándor kérdése: „kérek még feladatot erre” – tisztázni: gombszöveg javítása, vagy legyen „Kérek még egy feladatot” gomb is (a hasonló feladatokkal). Az összes mintaleckét érinti (_kerdez).
- [ ] (11-27) PINTEREST: Sándor kérdezte, érdemes-e ott hirdetni. Javaslat: előbb ingyenes pinek (letölthető feladatlap → link a mintaleckére), fizetett hirdetés csak ha a FB-n már van regisztráció.
- [x] (11-27) fix297 MINTALECKE: a „Kérek még egy feladatot” gomb a spanyol oldalon is (Sándor OK). 8. o. függvénygép: a kép eddig 1→3, 2→5, 3→7 példákat pörgetett (elárulta a választ), a hasonlóknál 10-et mutatott 5 és 0 helyett → most a kép a feladat számát mutatja (3 → ?, 5 → ?, 0 → ?).
- [x] (11-27) MINTALECKÉK ÁTNÉZÉSE (Sándor: „lehet az összes feladatot át kellene nézni”): a táblaképek egyeznek a szöveggel, kivéve: 3. o. „befagy a tó” → jégkocka kép (gyenge, nem hibás). Végigjátszani mind (HU 1–8, ES 1–6), szöveg + kép + válaszok. – KÉSZ (fix311–318)
- [x] (11-27) fix298 MINTALECKE 8. o.: a hiba nem a gomb volt, hanem hogy az „Értem, jöhet a következő!” után nem jött feladat (csak a 8. o.-ban volt a „kérdezz bátran” a lecke végén). Átrakva a titkos gép elé, mint a többi leckében. Biztosíték: ha egy leckében a „kérdezz bátran” után már nincs feladat, a gomb egy hasonló feladatot ad, vagy őszintén „Értem, nézzük, hogy ment!” a felirat. A fix296/297 külön „Kérek még” gombja ezzel megszűnt.
- [ ] (11-27) ÜZENET A SZÜLŐKNEK (Sándor): finoman kiemelni, hogy mi TANÍTUNK (a többi oldal csak feladatlapot ad), és oldani az AI-tól való félelmet. Szövegjavaslatok a chatben – Sándor dönti el, hova (főoldal/FB), és melyik állítás igaz.
- [ ] (11-27) SZÜLŐI ÜZENET – Sándor jóváhagyta: „Nem feladatlapot ad, hanem tanít…” / „No da fichas: enseña…”. A 2. mondat új változata a chatben (a szülőt semmi nem pótolja – mellette segít; iskolai tananyag; a szülő mindent lát). Hova kerüljön: Sándor dönti el.
- [ ] (11-27) ÖTLET – KÜLÖNLEGES CÉLCSOPORT: külföldön élő magyar családok (a gyerek a magyar tananyaggal is lépést tart, magyarul tanul). Sándor maga is Spanyolországban él; magyar csoportok külföldön (Spanyolország, Németország, Ausztria, UK…). Megbeszélni Sándorral.
- [ ] (11-27) TRAILER VIDEÓ – Sándor: NAGYON ROSSZ (sötét, túl gyors, nem érthető, sok hiba) → újragondolni: világos, lassú, kevés jelenet, nagy betű, érthető történet. Az első változat (HU+ES, 36 mp, álló): kinézet képek/facebook/hirdetes/tutoria_trailer_hu.mp4 és _es.mp4. Hang nincs benne – feltöltéskor a Meta ingyenes zenetárából (cinematic/epic). Forrás: /tmp/claude-0/vid/a/trailer.html (render.py). Sándor véleménye kell.
- [ ] (11-27) ÖTLET – „HOLNAP DOLGOZAT?” (Sándor ötlete): a szülő/gyerek lefotózza a saját tankönyve leckéjét, és a tanító abból gyakoroltat (rávezetve, nem megoldva). Könyvet letölteni nem lehet (szerzői jog), a saját fotó igen. Sándor megjegyzése: egy ingyenes AI is ad feladatsort fotóból – a különbség a gyerekbarát, rávezető tanítás + interaktív feladatok + szülői rálátás. Később megbeszélni.
- [ ] (11-27) ÖTLET – TÖRTÉNELMI/FÖLDRAJZI MAGYARÁZÓ VIDEÓK hanggal (Sándor): pl. hogyan lett kisebb Magyarország (térkép), Kolumbusz útja a földgömbön. HU és ES órára. Egyszer kell legyártani (animált térkép + felolvasott szöveg), előfizetőnként nincs plusz költség; tárolás pl. Cloudflare R2-n.
- [ ] (11-27) TRAILER 2. változat – Sándor: KLISÉS, nem ezt akarta (+ hibák). (világos, lassú, 44 mp): kinézet képek/facebook/hirdetes/tutoria_trailer2_hu.mp4 és _es.mp4 – Sándor véleménye kell. Forrás: /tmp/claude-0/vid/a/trailer2.html.
- [ ] (11-27) MAGYARÁZÓ VIDEÓK MINDEN TANTÁRGYHOZ (Sándor): nem csak történelem/földrajz – környezet, fizika, kémia, biológia, testnevelés is. MINDIG a tananyag szerint: a magyar oldalon magyar témák (pl. Trianon, honfoglalás, magyar tájak), a spanyolon spanyol (pl. Reconquista, Kolumbusz, comunidades). Kezdés 2–3 próbavideóval.
- [ ] (11-27) „LUMI, A FÉNY” AKCIÓ-TRAILER – Sándor ezt akarja: akciófilm, Lumi megmenti a tanulni vágyókat a Szürke Ködtől, a végén kártya jár, közben elmondja, miről szól az oldal. Forgatókönyv 9 képben: kinézet képek/facebook/hirdetes/lumi_akcio_forgatokonyv.png és .pdf. Döntés: Claude „mozgó képregényként” készíti, vagy animátor (a PDF-et kell elküldeni neki).
- [ ] (11-27) KÉSŐBBRE MENTETT VIDEÓÖTLETEK (Sándor: „nem rosszak”): 1) „Magyarázd el te!” – a néző kap egy feladatot, aztán Lumi háromféleképpen magyarázza; 2) „Lefagyott?” – a videó szándékosan megáll: „Nem fagyott le, csak vár”; 3) „Hányadszorra?” – csetbuborékok, a tanító ötödször is türelmes.
- [ ] (11-30) STATISZTIKA 11-27–11-30 (Sándor JSON): 393 megnyitás, ebből 123 valódi (69% gép/azonnal távozó). Főoldalon az idő mediánja 4 mp, a valódiak ~84%-a nem görget. 123 → 14 mintaleckét kezdett (11%) → 7 végigment → 3 regisztrációs oldal → 0 regisztráció. Spanyol hirdetés: 15 valódi, 2 mp, 0 minta (választások miatt leállítva). Javaslat: 1) az első képernyő legyen maga a feladat (azonnal kattintható kérdés), 2) mintalecke végén közvetlen, rövid regisztráció ugyanabban a leckében folytatva + e-mail-cím begyűjtése annak, aki nem regisztrál, 3) 8. o. mintalecke 2. lépésénél 4-ből 3 kiesett – átnézni.
- [x] (11-30) fix305: 8. o. mintalecke cserélve valódi 8.-os anyagra (lineáris függvény: y = 2x + 1, értéktáblázat, grafikon – static/img/minta/linfv.svg, meredekség, y-tengely-metszet, taxi: y = 300x + 500). A régi ×2+1 gép 5–6.-os szint volt (Sándor).
- [x] (11-30) fix308: 8. o. mintalecke NEHEZEBB (Sándor: „a 9 éves lányom is megoldja”): két pontból a szabály ((0; 1), (2; 5) → y = 2x + 1, kép: static/img/minta/linfv2.svg), csökkenő függvény (y = −2x + 3 értéktáblázat, negatív meredekség), taxi visszafelé: 300x + 500 = 1700 → x = 4; hasonlók: két taxi összevetése 10 km-re. A régi linfv.svg marad (nem használja semmi, nem írtuk felül).
- [x] (11-30) fix309: FŐOLDAL ELSŐ KÉPERNYŐ – kipróbálható feladat a cím alatt (HU+ES, csak kijelentkezve és ha MINTALECKE be): „Mennyi 3 × 5?” 8/15/35; rossz válaszra a tanító rávezet, jóra „Nem mondta meg a választ – rávezette” + gomb az osztályválasztóhoz. Mobilon az alcím rejtve (helyet ad), az asztali „A tanár kérdezi” buborék rejtve (ne legyen kétszer). Mérés: data-mer „Főoldal demó: 8/15/35/osztályválasztó”.
- [x] (11-30) fix310–311: a demó gombja „Válaszd ki a gyereked osztályát ↓” (nem ígér leckét); asztali gépen NINCS demó (a csempék úgyis látszanak), a fiú melletti „A tanár kérdezi” buborék visszaállt.
- [x] (11-30) fix311: MINTALECKÉK a valódi szintre (Sándor: „túl könnyű, leírhatja az oldalt”): HU 5 szóelemek (szótő, képző, jel, rag), HU 6 különböző nevezőjű törtek összeadása + tört része egésznek, HU 7 elem/vegyület/keverék + szétválasztás; ES 5.º agudas/llanas/esdrújulas + tilde, ES 6.º suma de fracciones + fracción de una cantidad. A régiek: 3.-os / 3–4.-es / alsós szint voltak.
- [x] (12-01) fix312: HU 5. mintaleckéből kivéve a 🧱 (Sándor: „mit keres ott?”); HU 6.: a „Van erre gyors trükk?” kérdésnél a pillangó-módszer (keresztbe szorzás, 6/8 = 3/4 egyszerűsítés); az 1/4 + 1/2-nél megjegyzés: a 6/8 is ugyanannyi. ES 6.º-hoz NEM nyúltunk.
- [ ] (12-01) ES mintaleckék (5.º–6.º) tartalmát egy spanyol tanár nézze át (Sándor nem tud spanyolul) – pl. Jorge.
- [ ] (12-01) Statisztika 11-30–12-01 (főoldal, demó még nincs fent): 31 valódi látogató (97 gép), FB-ről 23, a főoldalon a FB-sek medián 13 mp-et maradtak; 9 kezdett mintaleckét, 1 regisztrációs oldal, 0 regisztráció. A mintaleckék közül az 1–3. osztály a legnépszerűbb (8/9) → a kisiskolás leckék minősége a legfontosabb. A demó (fix309–311) hatását a főoldali feltöltés után mérjük.
- [x] (12-01) fix313: a tanterv-fájlokkal összevetve: ES 5.º (agudas/llanas = 4.º anyag) → PREFIJOS Y SUFIJOS (5.º Léxico); ES 6.º (suma de fracciones = 5.º) → PORCENTAJES Y DESCUENTOS (6.º Proporcionalidad); HU 6. (törtek összeadása = a programunk felosztásában 5.) → TÖRTRÉSZES SZÖVEGES FELADATOK (6. „Egyszerű szöveges feladatok”), egészből rész és részből egész; a pillangó (keresztbe szorzás) a „Kérdezz bátran”-ban maradt, az egyszerűsítéssel (6/8 = 3/4).
- [x] (12-01) fix314: ÚJ LÉPÉSTÍPUS a mintaleckében: „mutat” = BEMUTATÓ (Sándor: „ne feladattal kezdjünk, előbb a táblán lépésenként megmutatjuk”). A tábla lépésenként frissül, a gyerek a gombbal halad („Mutasd a 2. lépést ➜”, „Értem, most én jövök! ✏️”). Mintának a HU 6. lecke átírva: bemutató (24 · 3/8) → saját feladat (30 km 2/5) → kiszínezés → bemutató visszafelé (3 rész = 9 → 24) → kérdezz → saját feladat (2/5 = 40 oldal). A „Rajzold le: a lányok” cím javítva.
- [x] (12-01) fix318 (Sándor: „a golyók nem jók” a spanyol 47 + 36-nál): az ES 2.º-ból kikerült a 10-es keret (csak az egyeseket mutatta); a gyerek feladata beírós (47 + 36, me llevo fölül), a bemutató egymás alá írva. A 10-es keret most csak a HU 2.-ban van, ott a tízes rudakkal együtt. ES 5.º táblacím rövidítve. Mind a 14 lecke gépi végigfuttatása hibátlan; a spanyol leckék minden bemutató- és feladatképét átnéztem.
- [x] (12-01) fix317 (Sándor: „a maradékot a szám fölé kell írni, mint az összeadásnál”, „miért nincs számsor, hogy beírjam?”): a bemutatóban a MARADÉK kicsiben a következő számjegy FÖLÉ kerül (HU 4: 236 · 4; ES 2: 38 + 25 „me llevo”). ÚJ beírós feladat a mintaleckében („irasbeli”: {a, b, op}): a gyerek jobbról balra beírja az eredményt, fölötte kis négyzetek a maradéknak – mint az órai írásbeli feladat. HU 4: 132 · 3, 125 · 4, 318 · 3; ES 2: 38 + 24, 45 + 28. 1. hiba: piros négyzetek + tipp, 2. hiba: megmutatja.
- [ ] (12-01) HU 2 (56 + 27): Sándor egymás alá írva várná. A magyar tanterv szerint a 2. osztály 100-as körben FEJBEN (bontással) számol, az írásbeli összeadás 3. osztályos – ezért ott maradt a fejben számolás. Ha Sándor mégis kéri, a beírós feladat „+” jellel kész, egy sorral betehető.
- [ ] (12-01) HANGMÓD: közbeszólás („barge-in”, mint a Nuance Labs Emma) – Sándor: „ezt nézzük meg!”. Először a mostani hangmód kódját átnézni (hang.py, chat.html hangos rész), és tervet adni; a hanghoz csak Sándor OK-jával nyúlunk, külön deployban.
- [x] (12-01) fix316 (Sándor képei alapján): a sárga figyelmeztetés pontosítva – a tanító a LECKÉHEZ tartozó kérdésekre válaszol, nem „bármire”. HU 2: a 38 = 3 tízes RÚD + 8 pötty (a 10-es keret csak az egyeseket mutatta, megtévesztő volt). HU 3: mind a 12 hónap, összekeverve (eddig 8 volt, sorban). HU 4: írásbeli szorzás EGYMÁS ALÁ írva, számjegyenként (egyesek → tízesek → százasok), maradékkal is; a gyakorló feladatok táblája is így. ES 4: 23 × 12 egymás alá írva. HU 6: a „Kérdezz bátran” a fordított bemutató ELÉ került (eddig a „most én jövök” után nem jött feladat); a 🦋 pillangó LÉPÉSENKÉNT a táblán: törtek egymás alatt, narancs nyilak keresztbe (számláló), kék ív (nevező), egyszerűsítés – „Mutasd a következő lépést ➜” gombbal. Új táblaelemek a sablonban: rudak, muv (írásbeli művelet), pillango; a „Kérdezz bátran” válasz lehet többlépéses.
- [ ] (12-01) HU 6: Sándor szerint a „egy rész = 3 tanuló” kicsit kaotikus – maradhat, de érdemes a körön számokkal (3-3) jelölni a részeket.
- [ ] (12-01) Nuance Labs (Seattle, 50 M$ befektetés 2026 szept., „Emma”/„Nora” élő videós AI-arcok, emberi időzítésű, egyszerre hall és beszél): figyelni, van-e nyilvános API és ára. A teljes duplex (közbe lehet szólni) hangmódhoz hasznos ötlet; valósághű emberi arc gyereknek viszont kockázatos (bizalom, vita a „digitális blackface” miatt), a mi Lumink rajzolt kabala. Most nem.
- [x] (12-01) fix315: MIND a 14 mintalecke (HU 1–8, ES 1–6) bemutatóval kezd („mutat” lépések, a gyerek gombbal halad), és a programunk tanterv-felosztása szerinti szinten van. Új témák: HU 2 összeadás a 100-as körben (38 + 5, 56 + 27), HU 3 hónapok és évszakok (évszak–hónap, februári 28 nap, szökőév), HU 4 írásbeli szorzás egyjegyűvel (maradékkal); ES 2 sumar llevando, ES 3 cadena alimentaria, ES 4 multiplicar por dos cifras + división con resto. A többibe bemutató került (HU 1, 5, 7, 8; ES 1, 5, 6). A tábla sehol nem árulja el a választ (pl. „? É K A”).
- [x] (12-01) fix315: a mintalecke tetején kiemelt sárga figyelmeztetés: „Ez csak egy rövid bemutató, nem igazi óra. Itt csak előre megírt kérdések közül választhatsz…” (Sándor). A „Kérdezz bátran” válaszhoz tábla is tartozhat (q[2]); a tábla „keret”-je 3. számmal az átrakott kékeket is mutatja.
- [x] (12-01) fix315: FÜGGETLEN SPANYOL ELLENŐRZÉS (külön ügynök, spanyol tanárként): minden javítása beépítve – pl. „sobra 1” egyeztetés, «sirve de alimento a», az algák nem növények, a tábla nem árulja el a választ, „Ahora te toca a ti” (lányoknak is), 15 %-os feladat, bemutató a végár és az osztás előtt, panadero → lechero, incómodo → imposible.
- [x] (12-01) Pillangó-módszer a táblán: a HU 6. „Kérdezz bátran” 🦋 válaszára a táblán megjelenik a két kör és a 3 lépés (számláló keresztbe, nevező, egyszerűsítés). Ha kell, később külön, gombos bemutatóvá bővíthető.
- [ ] (12-01) Ötlet: osztály-ajánló („aki behozza az osztálytársait, ingyen kapja”, isiestudio mintájára) + fájdalmas nyitómondat a főoldalra – még megbeszélendő Sándorral.
- [x] (12-01) A „mutat” bemutatót MINDEN mintaleckébe (HU 1–8, ES 1–6), az 1–4. átnézésével együtt – Sándor jóváhagyása után a HU 6. minta alapján.
- [ ] (12-01) Ötlet az isiestudio.app-ról (spanyol, 3.º–6.º, 19,99 €/hó): „Ayuda a tu clase y consíguelo gratis” – aki behozza az osztályát, ingyen kapja (ajánlói program, osztályonként terjed). Nyitómondatuk a fájdalomról szól: „Si cada tarde es una batalla…”. ADHD-egyesület ajánlása. Megfontolni nálunk.
- [x] (12-01) KÖVETKEZŐ: 1–4. osztályos mintaleckék alapos átnézése HU+ES a tanterv-fájlok szerint (Sándor: „nagyon jól, alaposan, minden részletre figyelve”). Utána 7. és 8. ES nincs (Primaria 1–6), HU 7–8 kész.
- [x] (11-30) MINTALECKÉK 1–4. osztály (HU és ES): átnézni, hogy az évfolyam szintjén vannak-e (a tanterv első témakörei szerint). – KÉSZ (fix315–318: mind a 14 lecke a tanterv szintjén, bemutatóval)
- [x] (11-30) ÓRATERVEK: a spanyol oldalon egy sincs, a magyaron csak 3 (matek 3., 4., 5.). Az oraterv_keszito.py nincs a mappában. Döntés kell: Claude írja (kredit) vagy újraírt készítő program az OpenAI-kulccsal (~1–2 $). Elv (Sándor): a tantervet kell követni. Első kör: 8. o. matek (6 témakör) + fizika (5). – DÖNTÉS: Claude írja kézzel, a tanterv szövegéből (12-01); folytatás lent
- [ ] (11-30) HIRDETÉS-TESZT a fix309 után: 30–50 €, 3 hirdetés ugyanazzal a videóval, más ígérettel (lyukkereső / kártyacsere / „megvárja”). Ami még nincs kész (lyukkereső, kártyacsere), ott „Hamarosan indul – add meg az e-mailed” oldal kell, nem szabad nem létező funkciót ígérni. Mérni: 4 mp-es elhagyás, demó-kattintás, mintalecke, regisztráció.
- [ ] (11-30) Észrevétel: a főoldalon a kötélen lógó Lumi néha rácsúszik a bal felső „AI-tanár · 1–8. osztály” címkére (mobilon és asztalin is). Lumihoz csak Sándor OK-jával nyúlunk.
- [x] (11-30) ÖTLET: forint a magyar oldalon (pl. 3 990 Ft/hó). Kérdés: árfolyamkockázat (költségek USD/EUR) – tartalékkal kerekíteni, félévente felülvizsgálni. Sándor dönt. – KÉSZ (fix307)
- [ ] (11-30) ÖTLET (Sándor: kártya a mintalecke végén – kétséges, mert a free csomagban nincs kártya). Egyedi, új ötlet kell a megkülönböztetéshez – megbeszélni.
- [ ] (11-30) ÓRATERVEK MINDEN TÉMAKÖRHÖZ (Sándor: „ezt is meg kell oldani”): most csak 3 matektémának van óraterve (oratervek/), a többi témakörben (pl. fizika 8. o. 5 témakör) a tanító maga dönti el, mi jön. Cél: minden témakör órákra bontva, a tanterv szerinti nehézséggel (a 8.-os ne kapjon 9 évesnek való feladatot). Eszköz: oraterv_keszito.py. Próba: 8. o. matek + fizika.
- [x] (12-01) fix322: KÉPES ÖSSZEHASONLÍTÓ kész (eszkozok/kepes_ellenor.py). 43 oldal/állapot magyarul és spanyolul, gépen és mobilon, az óra oldal új gyerekkel is. Kipróbálva: a fix320 előtti AI-tájékoztató hibát azonnal jelezte (2,2% eltérés + a mobil oldal megnyúlt). Szabály: MINDEN feltöltés előtt lefuttatom, és csak akkor adok git parancsot, ha csak a szándékolt helyen van eltérés. A helyi tesztmásolat szinkronba hozva a géppel (sablonok, .py, css, js – 12-01).
- [x] (12-01) fix326: a képrajzoló alapmodellje gpt-image-1 → gpt-image-2 (az AI-figyelő szerint a gpt-image-1 2026-10-23-án leállt). Csak a /demo oldal rajzolója használja, a kártyakép-készítő már a gpt-image-2-n van. – KÉSZ: 12-01
- [x] (12-01) fix323 – JAVÍTVA: az óra oldalon laptop-méretben (1366 px) a fejléc jobb széle levágódik („Kész” csak „Ké”), a „Váltás hangosra” gomb két sorba törik. Javítani – Sándor OK után.
- [x] (12-01) Cloudflare (Sándor kérdése egy videó alapján): a „Cloudflare skill” programozói eszköz, nem kell. Biztonsághoz a már meglévő Cloudflare-fiókban érdemes ellenőrizni (Sándornak kell beállítania): SSL/TLS „Full (strict)”, „Always Use HTTPS”, „Bot Fight Mode”, és a /login, /register, /forgot-password oldalakra sebességkorlát (rate limiting). – KÉSZ (Sándor beállította 12-01)
- [x] (12-01) Cloudflare kész (Sándor állította be): SSL/TLS „Full” automatikus módban (maradhat), Always Use HTTPS BE, sebességkorlát „belepes-vedelem” (/login, /register, /forgot-password: 10 kérés / 10 mp / IP → Block 10 mp). Bot Fight Mode SZÁNDÉKOSAN KI: ingyenes csomagban nem lehet kivételt adni, és megfoghatná a Stripe fizetési értesítéseit. A „Cloudflare managed ruleset” mindig aktív.
- [x] (12-01) fix321 (Sándor: „tényleg ilyet tanul egy 14 éves?” – a tanító „számgép”-pel és az x elmagyarázásával kezdett): a 8. o. óraterv 1–2. lépése nehezebb és felnőttesebb: hozzárendelés x ↦ … jelöléssel, mobilcsomag-példa, egyértelmű / nem egyértelmű hozzárendelés, negatív és tört bemenet, x². A tervben kifejezetten benne van: a 14 éves tanulónak az x-et NE magyarázza el, és ne kezdjen gyerekes hasonlattal.
- [ ] (12-01) ÁLTALÁNOS: a tanító hangneme a korosztályhoz (7–8. o. ne gügyögjön, ne „számgép”) – a promptban is érdemes megnézni, nem csak az óratervekben.
- [x] (12-01) REGRESSZIÓ-VÉDELEM (Sándor: „több mint százszor előfordult, hogy javítasz valamit, és valami teljesen más romlik el”): képes összehasonlító – minden feltöltés előtt ugyanazokról az oldalakról/állapotokról (főoldal HU/ES mobil+asztali, csomagok, regisztráció, mintaleckék, óra oldal ÚJ gyerekkel – első belépéses dobozokkal –, album, bolt, szülői oldal) képet készít, és összeveti a legutóbbi jóváhagyottal; ami a szándékolt helyen kívül változott, azt jelzi. Ehhez a helyi tesztkörnyezetet szinkronba kell hozni a gépen lévő projekttel.
- [x] (12-01) fix320: az AI-tájékoztató („Szia! Mesterséges intelligencia (AI) tanár vagyok… Értem! 👍”, gyerekenként és gépenként egyszer jelenik meg) asztali nézetben a fejléc rácsának egy keskeny cellájába szorult, és rálógott a sávokra (Sándor képe a próbaoldalról). Most a fejléc teljes sorát kapja. Nem az óraterv-feltöltés okozta: a főoldalon azért nem látszott, mert ott már egyszer leokézta.
- [x] (12-01) fix319: első óraterv kézzel, a kerettanterv szövege alapján: oratervek/matematika_5-8__8.json – 8. o. matek „A függvény fogalmának előkészítése” (7 lépés: megfeleltetés és szabály, értéktáblázat, koordináta-rendszer, egyenes arányosság, grafikonja, fordított arányosság, grafikonok jellemzése; feladattípusok: fgep, valaszt, parosit, csoport, igazhamis, szamolo, szovegertes). Minden számot ellenőriztem. Az ujjlenyomat a tanterv mostani szövegéből készült.
- [ ] (12-01) ÓRATERVEK FOLYTATÁSA, ha Sándor jónak látja az elsőt: 8. o. matek további 5 témakör (Síkbeli alakzatok, Transzformációk/szerkesztések, Térgeometria, Leíró statisztika, Valószínűség) + 8. o. fizika 5 témakör (Elektromosság a háztartásban, Fény/optika, Hullámok, Globális problémák, Égi jelenségek). Fizikához használható feladattípusok: aramkor, lezer, hold, emelo, csoport, igazhamis, szovegertes, valaszt.
- [ ] (12-01) ÚJ FELADATTÍPUSOK a felsőbb évfolyamokhoz (Sándor: „feladatok is kellenének majd”): 7–8. osztályra kevés interaktív típus van (fgep, kocka, venn, aramkor, lezer, hold, emelo, atom, ph, egyenlet). Ötletek: koordináta-rendszerbe pont lerakása, grafikon-rajzoló (pontokból egyenes), arányossági táblázat kitöltése, szögmérő/szerkesztés, térfogat-építő.
- [ ] (12-01) Közbeszólás pontosítva: NEM Lumi beszél – a hangmódban a TANÍTÓ hangja (a mostani két hang marad: magyarul Noémi/Tamás, spanyolul Elvira/Álvaro). A közbeszólás csak annyi, hogy ha a gyerek beszélni kezd, a tanító elhallgat és figyel. Terv előbb, Sándor OK-jával.
- [x] (11-30) FORINT A MAGYAR OLDALON – Sándor döntése: 3 990 Ft (a 9,90 €-s helyett). Javasolt sor: hang nélkül 3 990 / 5 990 / 9 990 Ft, hanggal 6 490 / 9 990 / 14 990 Ft. Számítás (koltsegek_pontos.html, 27% áfa, Stripe 3,5% + 0,25 € + 2% váltás, 100% kihasználás): előfizetőnként 4,20 € marad (euróban 3,74 €). Havi állandó: ~502 € + Claude ~20 € + Cursor ~20-22 € + hirdetés ~100 € = ~642 € → ~153 előfizető kell (euróban ~172). ÁRFOLYAM FIGYELÉSE: 2008–09-ben a forint ~30%-ot gyengült; ha 1 € > ~400 Ft, emelni kell (havi előfizetésnél előre jelezve). – KÉSZ (fix307, főoldalon is)
- [x] (11-30) fix307 FORINT a magyar oldalon: csomagok.py AR_HUF (hang nélkül 3 990 / 5 990 / 9 990 Ft, hanggal 6 490 / 9 990 / 14 990 Ft), csomagok.html forintban mutatja, a spanyol oldal marad euróban. FIZETÉS INDÍTÁSAKOR: a Stripe-ban is forintos árakat kell felvenni.
- [ ] (11-30) ÖTLET – BARÁT-PÁRBAJ (Sándornak tetszik). JOGI KERETEK (nem jogi tanács, ügyvéddel ellenőrizni): a meghívó a SZÜLŐ fiókjából menjen a másik szülőnek (link, pl. WhatsAppon), a gyerek ne adjon meg más gyerek adatát; a gyerekek nem írhatnak egymásnak, csak becenév/kabala és pontszám látszik; mindkét szülő hozzájárul; NEM szabad a gyereket fizetésre vagy a szülő rábeszélésére buzdítani (EU tisztességtelen kereskedelmi gyakorlat: gyerekeknek szóló közvetlen vásárlási felhívás tilos), ezért a párbaj ingyenes játék legyen, jutalom nélkül a meghívásért. Egyéb jó ötletek is maradnak: nagyszülő-ajándék, esti mese a mai leckéből.

## !!! SÜRGŐS, LEGFONTOSABB (Sándor 12-15: "lassan elfogy a pénzünk") – miért nem tanult a 11 regisztráló?
- [ ] Adat: 200 € FB-hirdetés → 11 regisztráló (kb. 18 €/regisztráció), a kattintás olcsó (0,09 €), de egyik regisztráló sem tanult érdemben. A gond a regisztráció UTÁN van, nem a hirdetés árában.
- [ ] Első lépés (ingyenes): a 11 fiók adataiból megnézni, ki meddig jutott (belépett-e, elindított-e leckét, hol hagyta abba), és ebből megtalálni, hol esnek ki. Sándor célja: min. 100 fizető család a megélhetéshez.
- [x] KÉSZ 12-16: elemzés lefutott (elemzes_regisztralok.py, csak olvas; eredmény: elemzes_eredmeny.txt – NEM kerül gitbe). 11 valódi fiók, mind HU (ES: 0). Eredmény:
  · 8 regisztráló a szeptemberi FB-csoportos posztból (09-19 – 10-04), a fizetett hirdetésből (nov–dec) csak 3.
  · Akik elkezdték, sokat tanultak az ELSŐ alkalommal (pl. 2. o. matek 42 perc/39 üzenet, 5. o. töri 24 perc/30 üzenet, 4. o. 14 lecke/79 üzenet) – de szinte senki nem jött vissza másnap. FŐ GOND: nincs visszatérés.
  · 3 fiók: profil kész, de leckét nem nyitott (#7, #10, #12) → a profil után nem egyértelmű, hogyan indul a lecke.
  · 2 fiók: megnyitotta a leckét, de egy üzenetet sem írt (#4 1. osztályos – nem tud gépelni, #8 töri).
  · Mérési hiány: belépések száma nincs tárolva; a percek egy része nincs leckéhez kötve.
- [ ] Következő: megnézni, mit kap a szülő az első lecke után (van-e összefoglaló e-mail / emlékeztető), és mi ösztönzi a visszatérést; a profil → első lecke lépés egyszerűsítése; 1–2. osztálynál hang alapból.
- [ ] Railway Postgres: a nyilvános elérést (Add Public Access) az elemzés után KIKAPCSOLNI (Settings → Networking).
- [x] 12-16 látogatottság (12-08–10, hirdetés → /minta): kb. 150 valódi látogató → 10 kezdte a mintaleckét (7%) → 1 jutott túl az 1. lépésen → 0 végig → 1 reg. oldal → 0 regisztráció.
- [x] 12-16 Claude „idegen szem” teszt (mobil, élő oldal, /minta → 5. o.): a nyitólap tiszta és szép. A mintaleckében: (1) az első, ami jön, egy nagy doboz „Ez csak egy rövid bemutató, nem igazi óra” – negatív kezdés; (2) kb. 9 mp gépelés-animáció, mire bármit lehet csinálni; (3) az „Értem, most én jövök!” gomb a képernyő aljára esik, félig kilóg, nálam az első koppintás nem működött, csak görgetés után. Utána a lecke jól megy (szótő-kérdés, csoportosító feladat).
- [ ] JAVASLAT (Sándor OK kell, ingyenes): a „nem igazi óra” dobozt kicsire/a végére; rövidebb várakozás; a gombhoz automatikus görgetés. A 93%, aki évfolyamot sem választ: Sándor nézze meg a saját hirdetését a Facebook-appban telefonon (lassú-e a betöltés, egyezik-e a hirdetés ígérete az oldallal).


- [x] 12-15: Mohács v2 végleges: mohacs2/mohacs_film_v2f.mp4 (a 3 "Tudtad, hogy…?" mondattal) + YouTube indexkép: Claude outputs/mohacs_indexkep.jpg. Feltöltés a @TutorIAcademia csatornára (gyerekeknek szól → hozzászólások automatikusan tiltva).
- [x] KÉSZ 12-16 (fix365, próbára vár): Mohács-film a leckében. TutorIA-ban a témakör-szétosztás (curriculum_loader._split_band_topics_for_grade) szerint: Nándorfehérvár = 5. o. „Képek és portrék a magyar állam virágkorából”; Mohács = 6. o. „Portrék és történetek Magyarország kora újkori történetéből” (a kerettanterv itt kifejezetten „animációs film és térkép alapján” rekonstruálást kér). Fájlok: app.py (_TORTENET_VIDEOK + video feladat leírás), static/video/tortenet/mohacs.mp4 + mohacs.jpg. Feladat-próba név: video. ES: nincs (a spanyol tantervben nincs magyar történelem).
- [ ] FB-poszt a mohácsi filmről (szöveg a chatben, 6. osztály) – csak a főoldali élesítés után.

## fix366 (12-16) – spanyol oldal javítása az ES_ATNEZES.md alapján
- [x] KÉSZ (próbára vár): (1) „tu profe de Matematika”: a child_chat csak az aktív tanterv tantárgyát engedi (ES: LOMLOE-kulcsok), a LOE ág nem esik át a magyarra, spanyol felületen magyar tantárgynév → spanyol; (2) a spanyol tanító utasításai elején a gyermekvédelem és a bemutatkozás SPANYOLUL (hű fordítás), NAT helyett LOMLOE-ciklus; (3) „nincs tanterv” üzenet fordítva (flash_curriculum_missing); (4) ékezetek/¡ a translations.py-ban. Fájlok: app.py, curriculum_loader.py, translations.py. A magyar ág változatlan.
- [x] KÉSZ 12-16 (fix367, próbán): Sándor döntése: a tanító alapból a nevét használja, de ha a gyerek rákérdez, őszintén megmondja, hogy AI-tanár (HU+ES). Régi sor: FONTOS, Sándor döntése kell (HU+ES): a tanító utasítása szerint „SOHA ne mondd magadról, hogy AI tanár / mesterséges intelligencia”. Az EU AI-rendelet 50. cikke szerint (2026-08-02 óta) a felhasználót tájékoztatni kell, hogy AI-val beszél, és ha rákérdez, nem tagadhatja le. Javaslat: a tanító a nevét használja, de ha a gyerek kérdezi, mondja meg őszintén, hogy AI-tanár.
- [ ] ES_ATNEZES.md közepes tételei: tempószabályok egységesítése, {lang} → inglés, spirális mélység LOE-n, extranjera témaszétosztás, Física 5–6 gyanús témák, ito/casita, 4. o. osztás, mintalecke-címek vészfék-módban, album ES.
- [ ] HIBA (Sándor 12-16): ugyanannak a gyereknek van HU és ES évfolyama is; ha ES-re, majd vissza HU-ra vált, és megnyit egy tantárgyat, néha a spanyol lecke nyílik meg. Gyanú: _sync_switch_on_child_change (app.py) gyerekváltáskor a gyerek mentett tantervét állítja vissza, felülírva a HU/ES kapcsolót. Előbb a kódból pontosan megkeresni az okot, csak utána javítani. (A fix366 óta ilyenkor valószínűleg „nincs tanterv” üzenettel a tantárgyválasztóra dob vissza.)

## Ötletek későbbre (Sándor 12-17)
- [ ] „Hívd fel Hunyadit!”: hangos szerepjáték a történelmi filmek után (Azure férfi hang, pl. Tamás). Sándor kérése: a szereplő NE lépjen ki a szerepből („a krónikák nem jegyezték fel” hiteltelen); a hétköznapi kérdésekre (étel, játék, lovagi torna) a korról szóló tudásból válaszoljon, és ha a gyerek rákérdez, akkor is megmondja, hogy AI.
- [ ] „Levél a nagyinak”: heti felolvasott összefoglaló a gyerek tanulásáról (kb. 1 cent/gyerek/hét). Sándor szerint nincs benne átütő erő – csak később.
- [ ] „A hónap könyve”: kalandmese, a gyerek avatarja a hős, a hónap témái a kalandok. Sándor helyesbítése: a valós előállítás nem 1,60 €, hanem a mohácsi film alapján inkább 20–30 €, és minden könyvet egyesével ellenőrizni kellene – csak később.
- [ ] Keresletteszt („Hamarosan – érdekel?” gomb) – csak ha lesz elég látogató/követő.
- [ ] Javaslat: Procfile workers 4 → 1 (threads marad) a Railway memóriadíj miatt (12-13 számla: memória 8,51 $). Sándor OK-jára vár.

## 2026-12-17 – Ötletelés (brainstorm) eredménye, KÉSŐBBRE
- Folytatásos kaland: minden lecke végén 1–2 perces történetrész (AI szöveg + felolvasás + meglévő képek), benne az aznapi tananyag, a végén „Folytatás holnap!” – a visszatérés miatt. Témák: vár, Magellán-hajóút viharokkal, feltalálás, kincskeresés. Gyerekenként 3–4 mondatos történet-összefoglaló a DB-ben. Kell hozzá rajz + haladás-oldal. HU+ES.
- Közös építés (vár/hajó): saját kép kb. 40 darabból (1 lecke = 1 darab, ~2 hónap), kész → oklevél/ritka kártya, következő építmény; közös térkép név nélkül („már 37 vár áll”). Össze kell kötni a meglévő pont/tasak/album rendszerrel. Képek ára előtte kiírandó.
- Telefonos óra (képernyő nélkül, külön csomag): percdíjat ki kell számolni.
- Offline mód: előre letöltött interaktív feladatsor, tanítás nélkül / előre megírt válaszokkal. Nyomtatható feladatlap: sokaknak nincs nyomtatója.
- Szülő–gyerek társasjáték az aznapi leckékből (a gép tudja, mit tanult a gyerek).
- Elvetve: hibavadász, beszélő tárgyak (gyenge).
- Új (12-17): Dolgozatmentő (fotó a füzetről/tankönyvről → felkészítés a holnapi dolgozatra), esti szülői üzenet + vacsorakérdés, képernyőidő-bank, hétvégi valós kaland.
- Költség (12-17, koltsegek_pontos.html alapértékeivel, 100% hangos kihasználtság, gpt-5.4-mini, 80% cache): ~2,6 cent/hangos perc; maradék/család: 270p 4,6 €, 450p 6,7 €, 810p 8,5 €; fix ~500 €/hó → nullszaldó kb. 113 / 77 / 60 család. Élesben a token/perc és a kihasználtság mérendő.
- (12-17 délután) LEGJOBB IRÁNY EDDIG – „TutorIA-város” (Sándor: „ez az irány tetszik eddig a legjobban”, de még nem a végső „bumm”): 3D-s (vagy 2,5D) város, a gyerek figurája sétál; épületek = tantárgyak (bolt–matek, könyvtár–olvasás + számítógép–digitális kultúra, vár–történelem, kikötő–földrajz), otthon általános dolgok (fogmosás stb.). Évfolyamonként más város/kor (pl. középkori város). A tanítás minősége és a kerettanterv NEM változik, csak a csomagolás. Kérdések: 3D költség/munka, telefonon fut-e, szülők képernyő-aggálya. Ötlet: a város lakói élő AI-szereplők (pl. Mátyás király, Pitagorasz a pékségben), akikkel szabadon lehet beszélni. Következő lépés javaslat: ingyenes 1 utcás próba (Three.js + ingyenes CC0 modellek).
- Megtartani későbbre: „holnapi óra ma este” (előre-tanulás az iskolai haladás szerint); 8 évig ugyanaz a tanító, emlékszik (részben már készül: tudástérkép).
- Luna-javítás ötletek: gépi utóellenőrzés (mini írja újra, ha nincs kérdés / ígér és nem mutat), célzott prompt, folyamatos (stream) megjelenítés, gondolkodási szint ellenőrzése; utána tanar_teszt Lunával (~2–3 $, Sándor OK-jával).
- (12-17) TutorIA-város 3D BEMUTATÓ elkészült (claude.ai artifact „TutorIA-város · bemutató”, forrás: Claude munkakönyvtár /home/claude/varos/index.html, Three.js, saját egyszerű formák – vázlat, nem végleges grafika). HU+ES. Pékség (Pitagorasz, szorzás), Bolt (érméből kártyatasak), Könyvtár (számítógép – digitális kultúra), Otthon (fogmosás), Vár (Nándorfehérvár), zebra (KRESZ), játszótér. Érme a feladatokért.
  Költségbecslés: modellek Kenney CC0 = 0 €, Synty POLYGON City Pack 19,99 $; futtatási többlet családonként havi pár cent (3D a gyerek gépén fut, a letöltés Railway-en 0,05 $/GB, a lecke ugyanaz a tanító). Fő költség: fejlesztési munka. NPC-hangok előre legyártva: 1000 mondat ≈ 1,6 $ egyszer. Jogi: AI-jelölés minden szereplőn, érme NEM vehető pénzért, gyerekek között nincs csevegés, csak szabad licencű modellek.
  Nyitott kérdések: évfolyam → mely épületek/leckék; tantárgy → épület térkép; gyenge telefonok („könnyű mód”); TV-n böngészőből.
- [ ] (12-17) SZABÁLY: ha új szolgáltatót vonunk be (pl. 3D-tárhely, Meshy, CDN), a GDPR-papírokat (adatkezelési tájékoztató, alvállalkozói lista, DPA) frissíteni kell. – Sándor kérte.
- (12-17) TutorIA-város – Sándor elképzelése pontosítva: Sims-szerű, szépen kidolgozott, nagy város; a figura BEMEGY az épületbe (pl. régimódi könyvtár + modern rész számítógépekkel), leül, és OTT helyben tanul. Chat is kell: oldalt kinyíló/becsukódó panel, mint a szójegyzék (nem felugró ablak). Plusz épületek: fodrászat, ruhabolt, kilátó, folyó, iskola, park stb. Minden épületnél látszik, mit lehet ott tanulni; „Matekot akarok tanulni” → a város odavezet. Érme→tasak a mostani rendszer szerint (jogilag rendben, mert érme pénzért NEM vehető).
  Grafikai út: kész csomagok (Synty, Kenney) + AI 3D-generátor (Meshy Pro 20 $/hó, 1000 kredit, kb. 25–30 kredit/modell) az egyedi szereplőkhöz a meglévő illusztrációk stílusában. Sims-minőség nem reális egy embernek; a cél stilizált, szép városka.
- (12-17 este) 3D-generátor próba, ugyanaz a pékség-kép (pekseg.png az Asztalon), 0 € költéssel:
  Meshy 7.5: szép, de 1 685 864 felület (telefonra túl nehéz). Tripo (Clean Topology): 5050 felület, majdnem olyan szép – TELEFONRA EZ JÓ. Rodin Gen-2.5: a legélesebb eleje, de 1 000 000 felület, a letöltés fizetős. 3D AI Studio: nem ingyenes (40 kredit/modell) – kihagyva.
  Javaslat: a városhoz Tripo. A cégtábla-feliratok mindhárom generátornál zagyvák → a feliratokat a kód teszi rá, HU/ES nyelven. Következő próba: belső tér (könyvtár) Tripóval.
- (12-17) TutorIA-város – TANTÁRGY → HELY (Sándor jóváhagyta, „ez jó mentsük el”):
  | Tantárgy | Hely a városban |
  |---|---|
  | Matematika | bolt, pékség, bank |
  | Magyar nyelv és irodalom | könyvtár (régi rész) |
  | Digitális kultúra | könyvtár (modern rész) |
  | Idegen nyelv | szálloda, turistairoda |
  | Környezetismeret (3–4.) | park, kert |
  | Természettudomány (5–6.) | park, kert |
  | Fizika | erőmű vagy feltalálóműhely |
  | Kémia | laboratórium vagy patika |
  | Biológia | állatorvos, rendelő |
  | Földrajz | kikötő, kilátó |
  | Történelem | vár, múzeum |
  | Hon- és népismeret | tájház |
  | Állampolgári ismeretek | városháza |
  | Etika | közösségi ház |
  | Ének-zene | zeneiskola |
  | Vizuális kultúra | műterem |
  | Dráma és színház | színház |
  | Technika és tervezés | asztalosműhely |
  | Testnevelés | sportpálya |
  (ES oldal 7 területe ugyanezekbe az épületekbe illesztendő.)
- (12-17) 3D-előfizetés: MÉG NEM vettünk semmit. Tripo Pro ~9 €/hó (3000 kredit ≈ 200 modell, privát + kereskedelmi használat, Smart Mesh) – a 9 € a 24 hónapos előfizetésnél; havi ár ellenőrizendő. Rodin Creator 1 $ első hónap, utána 30 $/hó, van benne „Smart Low-Poly” – lemondás és licenc a lemondás után ellenőrizendő. Az ingyenes csomagok modelljei NEM használhatók kereskedelmileg.
- (12-17 este) TutorIA-város – DÖNTÉS: most NEM fizetünk 3D-előfizetést; előbb a program készül (ingyen, egyszerű próbamodellekkel), a 3D-darabokat a kész lista alapján 1–2 hónapos előfizetéssel gyártjuk le és töltjük le, aztán lemondjuk (Meshy/Tripo: a fizetős időszakban készült modellek jogai megmaradnak). Melyik szolgáltató: később döntünk (Tripo vagy Meshy Smart Topology).
  Sándor kérése a városhoz: ÓCEÁNPARTI település, ALAKÍTHATÓ legyen (épületek listából, könnyen bővíthető). Elemek: múzeum, antikvárium, állatkert, felhőkarcolók, focipálya/stadion (torna), uszoda, + a tantárgy-hely táblázat épületei. Később még bővíti.
  Sorrend: 1) várostérkép-terv (negyedek) Sándor jóváhagyásával → 2) játszható váz: séta, kistérkép, belépés az épületbe → belső tér, oldalt nyíló chat-panel, érmék → 3) bekötés a valódi TutorIA-leckékbe (próba ág) → 4) 3D-darabok listája → előfizetés → csere.
- (12-17) TutorIA-város – VERSENYTÁRSAK (utánanézés): Prodigy Math (fantasy világ, küldetések, csatában matek/angol kérdések, 1–8. o., USA/UK stb. tanterv, nincs beszélgető AI-tanár); Wonder Town (böngészős 3D matek-kaland 6–15 éveseknek, 13 város, szabály alapú kérdések, csak matek); Study Village / iTutor (sétálós falu/város, a lakók a feltöltött jegyzetből kérdeznek – nem gyerek-tanterv). Egyetemi kutatások: AI-val beszélő történelmi szereplők. KÜLÖNBSÉG nálunk: magyar NAT/kerettanterv + spanyol LOMLOE, minden tantárgy, valódi tanító AI (tanít, nem csak kérdez), hang, HU+ES.
  Fejlesztés helye: a próbaoldalon KÜLÖN oldal (/varos), a mostani próba-tanulás változatlan marad; bármikor eltávolítható.
- (12-17 éjjel) TutorIA-város „váz 2” KÉSZ (claude.ai artifact „TutorIA-város · váz 2”; forrás a Claude munkakönyvtárban /tmp/varos/app2.js + shell2.html): óceánparti térkép 7 negyeddel, 10 belépős épület ADATLISTÁBÓL (BUILDINGS – innen bővíthető), séta, kistérkép + nagy térkép (épületre bökve odavezet), „Hova menjek?” tantárgy-lista, belépés → belső tér (könyvtár, pékség, labor stb.), a figura leül, oldalt nyíló chat-panel (bezárható, 💬 gombbal vissza), mini-lecke + érme, HU/ES váltó.
  KÖVETKEZŐ: Sándor kipróbálja → visszajelzés; utána: /varos oldal a PRÓBA ágon (a mostani próba-tanulás érintetlen), a chat-panel bekötése a valódi tanítóba.
  Ötlet (Sándor): kapcsoló „Városban tanulok / Sima tanulás” – a kicsiknek vagy akinek nehéz az irányítás. Javaslat: mindenkinek elérhető legyen, ne külön csomag.
  Árak (12-17): Prodigy havi 9,95–19,95 $ (éves 58,95–118,95 $); Wonder Town Passport 9,80 $/hó; Study Village ingyenes + Premium (ár nem látszik).
- (12-17 éjjel) „Városban tanulok / Sima tanulás” kapcsoló: MINDENKINEK jár (Sándor jóváhagyta).
- (12-17 éjjel) Váz 2 – Sándor visszajelzése, a VÁZ 3 teendői:
  1. HIBA: „Hova menjek?” → Vár: a figura nekimegy a falnak (az útvonal átmegy a Könyvtáron). Javítás: valódi útkeresés az utakon/járdákon.
  2. KÉT NÉZET, gombbal váltható (Sándor pontosítása, 12-17): (a) SZEMNÉZET – mintha a gyerek maga menne az utcán, a figura szemmagasságából (fel nyíl = előre, bal/jobb = fordul); bent az épületben is ez. (b) DRÓNNÉZET – felülről-hátulról követi a figurát, és vele együtt fordul, ha bekanyarodik az utcába (mint a játékokban). NEM átlátszó falakkal oldjuk meg.
  3. Ne „sakktábla” legyen (színes negyed-lapok helyett): összefüggő város, mint Sándor példaképe (focis játék „Campus” nézete): utak járdával, autók/forgalom, lámpák, fák, parkoló, folyó/domb a háttérben; a tenger csak az EGYIK oldalon (most körben látszik).
  4. LECKÉK: NEM kell újra betanítani semmit – a MEGLÉVŐ tananyagot és tanítót húzzuk át: a gyerek évfolyama (a profiljából) szerint az adott évfolyam tantárgyait szétosztjuk az épületekbe (tantárgy → épület táblázat), és belépéskor az adott tantárgy következő leckéje indul a mostani tanítóval. HU és ES oldalon is (ES: a 7 LOE-terület ugyanígy épületekhez).
  5. Belső terek aprólékos kidolgozása (könyvtár, bank stb.) – a 3D-modellekkel.
- (12-18 éjjel) TutorIA-város „VÁZ 3” – KÉSZ 2026-12-18 (claude.ai artifact „TutorIA-város · váz 3”; fájlok: varos_vazlat\varos_vaz3.html (dupla kattintással offline is fut), app3.js, shell3.html – a varos_vazlat mappát NE tegyük fel gitre/Railway-re, ez csak tervrajz):
  KÉSZ: kezdőképernyő (nyelv HU/ES, évfolyam: HU 1–8. osztály, ES 1º–6º Primaria, „Városban tanulok / Sima tanulás”); szemnézet + drónnézet (a drón a figurával fordul); útkeresés (A*, kerüli a házakat – a „nekimegy a falnak” hiba javítva); úthálózat járdával, zebrákkal, sávjelöléssel, lámpákkal, fasorokkal, mozgó autókkal, parkolóval, járókelőkkel; tenger CSAK nyugaton, strand, hajók, háttérben dombok és városszél (nincs „sakktábla”); 19 épület; a tantárgyak évfolyam szerint, HU és ES KÜLÖN kiosztással (az évfolyamban nem tanult tantárgy épülete szürke, „X. osztálytól nyílik”); „Hova menjek?” az évfolyam tantárgyai szerint; bolt: kártyatasak (10 érme) → kártya → „Beragasztom” → album (12 hely, HU és ES kártyák); pénzbeosztás + egészséges étkezés plusz (kenyér, tej, alma, cukorka; „esti bevásárlás” feladat); kezdő zsebpénz 15 érme; telefonos nyíl-gombok.
  MÉG NINCS: a valódi tanító bekötése (most bemutató gyors kérdés + „itt indul a következő lecke” jelzés); 3D-modellek (házak, belső terek); hang; mentés (érme, album) – élesben a meglévő pont/kártya rendszer adatbázisa; a /varos oldal a próbaoldalon.
  TISZTÁZNI (Sándorral): pontos HU évfolyam-szabályok a curriculum_loaderből (pl. Idegen nyelv, Digitális kultúra, Hon- és népismeret sávjai); ES: Valores 5–6 helyes-e; melyik épületbe kerüljön a többi „plusz” életvezetési téma.
  Sándor aggálya: megéri-e (beszéd költsége) – a koltsegek_pontos.html szerint legrosszabb esetben is családonként 4,6–8,5 € marad; élesben mérni kell.
- (12-18 hajnal) TutorIA-város „VÁZ 4” – KÉSZ 2026-12-18 (artifact „TutorIA-város · váz 4”; varos_vazlat\varos_vaz4.html, app4.js, shell4.html):
  - Évfolyam-sávok PONTOSAN a kódból (curriculum_loader.py _HU_GRADE_RULES_* + kerettanterv-fájlok): Digitális kultúra 3–8, Idegen nyelv 1–8, Környezetismeret 3–4, Technika 1–7, Természettudomány 5–6, Biológia/Kémia/Fizika/Földrajz 7–8, Történelem 5–8, Hon- és népismeret 5–8 (javítva, nem 5–6), Közösségi nevelés 5–8 (ÚJ, Városháza), Dráma 5–8, Állampolgári 8. ES: Valores 5–6 (es_LOMLOE_Valores_5-6.json) – megerősítve. A „tisztázni” kérdések LEZÁRVA.
  - „Valódi élet” pénzbeosztás: napi bevásárlólista évfolyam szerint (1–2.: kenyér; 3–4.: kenyér+tej; 5+: kenyér, tej, tojás, alma), boltok: Élelmiszerbolt, Piac (zöldség-gyümölcs), Cukrászda, Ruhabolt; ha édességre/ruhára/kártyára költene és nem maradna a vacsorára → figyelmeztet („Mégis megveszem / Inkább nem”); több édességnél figyelmeztet; Otthon: „Vacsora (nap vége)” – értékelés (megvolt-e minden, „mai tányér”: egészséges vs. édesség), új nap +5 zsebpénz. A ruha (sapka, póló) látszik a figurán.
  - KRESZ: „tanító zebra” a kezdőpont mellett, parkoló kisbusz takarja a kilátást, autó jön → „Állj meg!” helyzet: „Átszaladok” (rossz, magyarázat) / „Kilépek óvatosan a kisbusz széléig, balra–jobbra–balra” (jó, +3 érme). Ha a zebrán kívül lép az úttestre → figyelmeztetés.
  - Mentés a böngészőben (érme, album, ruha, nap, megoldott feladatok, KRESZ).
  TOVÁBBI ÖTLETEK (Sándor): a pénzbeosztás fokozatosan nehezedjen korral; több KRESZ-helyzet (labda kigurul az úttestre, kerékpár, lámpás kereszteződés); több bolt/piac.
- (12-18 reggel) Sándor visszajelzése a városra: (1) ahol az utcák véget érnek, „fapados” a táj (üres zöld, magas szürke tömbök) – a város szélét ki kell dolgozni; (2) a kezdő évfolyam-választó fapados – legyen olyan igényes, mint a főoldal évfolyam-választója (tutoriacademia.com); (3) a leckék még nem működnek – a valódi tanító bekötése a következő nagy lépés.
- (12-18 délelőtt) TutorIA-város „VÁZ 5” – KÉSZ 2026-12-18 (artifact „TutorIA-város · váz 5”; varos_vazlat\varos_vaz5.html, app5.js, shell5.html):
  lassabb, sima mozgás; a drón lassan fordul a figura mögé (nincs „hullámvasút”); 4 nyíl helyett JOYSTICK (bal alsó kör húzása; gépen a nyilak a kamerához képest irányítanak); arányok: ember ~1,6, autó ~3,6 m, házak 2+ emelet; kétsávos utak, rendezett járdák tömbönként, zebrák minden kereszteződésnél, KÖZLEKEDÉSI LÁMPÁK (az autók megállnak pirosnál, követési távolságot tartanak, jobbkéz-szabály szerinti sávok), utcai lámpák és fák szabályosan; a város széle folytatódik (töltelék-tömbök házakkal) – a „fapados utcavég” javítva.
  MÉG: belső terek kidolgozása a 3D-modellekkel; évfolyam-választó igényesebb dizájn; leckék bekötése.

### TutorIA-város – név-ötletek (2026-12-18, Sándor még gondolkodik)
1. Tudásváros / Ciudad del Saber
2. Kíváncsi-part / Puerto Curioso
3. Napfény-öböl / Bahía del Sol
4. Okoskikötő / Puerto Listo
5. TutorIA-sziget / Isla TutorIA ("se rossz" – Sándor)

### TutorIA-város váz 6 – KÉSZ 2026-12-18 (varos_vazlat/varos_vaz6.html, app6.js, shell6.html)
- Fák: drónnézetben eltűnik az a fa, amelyik a figurát takarná; a fákon és lámpaoszlopokon nem lehet átmenni; szebb, többrészes lomb + fenyők.
- Autók: a város szélén megfordulnak (nem mennek a vízbe); lámpa MINDEN kereszteződésben; minden-piros szakasz; foglalt kereszteződésbe nem hajtanak be; a gyalogos előtt fékeznek.
- Lámpák: fényesebbek, 20 mp-es ciklus (7 mp zöld); gyalogos lámpa piros/zöld.
- Park tóval (kacsákkal, padokkal) keletre + liget délen; hegyek három sorban, hósapkával a háttérben.
- Kistérkép: töltelékházak, parkok, tó, felezővonalak.
- NYITOTT: emberek szebb 3D-modellje; részletes belső terek; valódi tanóra bekötése a próba /varos oldalon.

### TutorIA-város váz 7 – KÉSZ 2026-12-18 (varos_vazlat/varos_vaz7.html, app7.js, shell7.html)
- Kamera: ha épületbe kerülne (pl. kilépéskor – ez volt a „csak zöld látszik, nincs ember” hiba), körbefordul a szabad oldalra; a kamera melletti fák eltűnnek.
- Parkoló kisbusz: a zebra ELŐTT áll, nem rajta / nem a kereszteződésben. Autók stopvonala a zebra előtt (orruk nem lóg rá).
- Ha a gyerek az útra fut: az autó mindig megáll, és üzenet jön (carStop). Autón nem lehet átsétálni.
- Lakóparkok (3 tömb északon: társasházak erkéllyel, játszótér), nagy élelmiszeráruház márkanév nélkül („Szupermarket/Supermercado”) parkolóval – vásárolni is lehet benne.
- Simább mozgás: gyorsulás/lassulás, lágyabb fordulás, joystick holtjáték.
- AUTOMATA ELLENŐRZŐ: varos_vazlat/varos_ellenor_hook.js + varos_ellenor_futtat.py (Claude futtatja a munkaterületen). 15 perc forgalmat szimulál és jelzi: ütköző/kiszaladó/beragadt autó, zebrán álló autó, útra került fa/lámpa/ház, el nem érhető ajtó. Váz 7: 0 hiba.
- NYITOTT: lámpaoszlop néha takarja a figurát; mobilos próba; szebb emberek (3D); belső terek; valódi tanóra bekötése.

### TutorIA-város váz 8 – KÉSZ 2026-12-18 (varos_vazlat/varos_vaz8.html, app8.js, shell8.html)
- Szélesebb város (tömbtávolság 26 m) és járda (3,2 m): a kocsiút mellett füves fasor-sáv szegéllyel, a fák és villanyoszlopok ott állnak, a gyalogos sáv szabad.
- Közlekedési + gyalogos lámpa MINDEN zebránál, a járda szélén (nem a zebrán).
- Automata séta (koppintás / Hova menjek?): csak járdán és zebrán megy, pirosnál megvárja a zöldet. A járókelők is megállnak pirosnál.
- Autók: a zebrán lévő gyalogosnak elsőbbséget adnak (a stopvonalnál állnak meg); járdán álló ember miatt nem állnak meg; a figura nem mehet át autón.
- Nagyítás/kicsinyítés: egérgörgő vagy két ujjas csippentés.
- Kistérkép a figura körül, emoji-ikonokkal; nagy térkép egymást nem takaró feliratokkal.
- Kilépéskor a kamera az utca felől néz (nem a tetőre).
- Tanulásra ösztönzés: 2 perc séta után ajánl egy leckét „Vigyél oda” gombbal.
- 2 új park (összesen 4) + lakóparkok.
- Automata ellenőrző bővítve: fa/oszlop a gyalogos sávban, zebra lámpa nélkül, lámpa a zebrán, automata figura az úttesten / piroson, autó átment a figurán, térkép-feliratok átfedése. Váz 8: 0 hiba (10 perc szimuláció, 32 automata út).
- KÖVETKEZŐ KÖR (nyitott): körforgalom (kanyarodó autók kellenek hozzá); buszok + buszpályaudvar fizetős jeggyel; változatosabb utcák (sugárút középső fasorral, eltérő burkolat kerületenként); főtér szökőkúttal a Városháza előtt; + / − nagyító gomb; mobilos próba.

### TutorIA-város váz 9 – KÉSZ 2026-12-18 (varos_vazlat/varos_vaz9.html, app9.js, shell9.html)
- Kamera: mindig a szabad oldalról nézi a figurát (ha fal/előtető van mögötte, oldalra fordul – kilépéskor is). Egérrel/ujjal húzva forgatható és dönthető (mint a Google Maps), görgővel/csippentéssel nagyítható.
- Lámpák: 288 → 80 oszlop. Csak a belső kereszteződésekben van lámpa, sarkonként EGY oszlop (autós + 2 gyalogos fej). A külső gyűrűben lámpa nélküli zebra: az autó elengedi a gyalogost, a függőleges út enged a vízszintesnek; a figura/járókelő körülnéz, csak akkor lép le, ha nem jön autó.
- A város szélén nincs több zebra a fűre; az autók a szélső kereszteződés ELŐTT fordulnak meg.
- Üres zöld kitöltve: pálmasor a strand mentén, pálmás liget a part felé, erdő a város körül, fapallók a strandhoz.
- Felfedező sarok: ha az épület tantárgya csak később kezdődik (pl. 2. osztályban a Vár/Történelem), ellenőrzött érdekességeket mutat (dinoszauruszok, várak, óceán…), érmét NEM ad. HU: Vár, Múzeum, Labor, Erőmű, Kikötő, Színház, Állatkert, Asztalos; ES: Ayuntamiento.
- Ellenőrző: 0 hiba (10 perc, 32 automata út). Új ellenőrzések: zebra a füvön, fölösleges lámpa, lámpás zebra gyalogos lámpa nélkül.

### TutorIA-város – VALÓDI TANANYAG BEKÖTÉSE (következő nagy lépés, CSAK próba ágon)
- Új útvonal: /children/<id>/varos (ugyanaz a belépés-ellenőrzés, mint a chatnél: login + _gyerek_kapu), új sablon templates/varos.html + static/varos/app.js. A fő oldalhoz NEM nyúlunk.
- ÉVFOLYAM: a gyerek adatlapjáról jön (mint az /api/learning/start-nál), NEM a kezdőképernyőről – a valódi változatban az évfolyamválasztó eltűnik, így pontosan az ő tananyaga jön.
- TANTÁRGYAK: ugyanaz a subject_options lista (value + label), amit a select_tasks oldal kap → épületekhez rendelés címke alapján (tantárgy→épület táblázat a vázban).
- ÓRA: épületben a tantárgyra kattintva a MEGLÉVŐ chat oldal nyílik (/children/<id>/chat?subject=<value>) „Vissza a városba” gombbal → a lecke, a haladás, a percek és az érmék pontosan ugyanazok, mint a sima tanulásnál.
- Érmék: a valódi pénztárcából (add_coins_wallet), nem böngészőben tárolva.
- HU és ES egyszerre. Előtte: a select_tasks nézet kódjának elolvasása (subject_options pontos forrása).

### TutorIA-város – később (Sándor ötletei, 12-18)
- Kerületek saját hangulattal/színnel (SimCity), napi apró feladatok a lakóktól (Animal Crossing), tanulási sorozat → új múzeumterem nyílik (Duolingo) – jutalom CSAK tanulásért.
- Körforgalom (kanyarodó autók), busz + buszpályaudvar fizetős jeggyel, sugárút középső fasorral, főtér szökőkúttal a Városháza előtt, folyó a hegyekből, öböl, kajaktúra, pálmák.
- Felső tagozat / ESO: busszal másik városba vagy városrészbe (iskola) – még átgondolandó.
- „Büntetés” helyett: a játékos dolgok (boltok, ruhák, kártyák) érméből vannak, érme csak tanulásért jár. Adatvédelem: a gyerek viselkedését (séta/játék idő) NEM figyeljük és nem küldjük sehova; legfeljebb a szülő látja a tanulási perceket, amit most is lát.
- 3D-modellek (Tripo) előfizetése: CSAK ha az épületlista és az alaprajz végleges (a kerületek, busz, körforgalom kör után), egy hónapban mindent legenerálni.

### TutorIA-város váz 10 – KÉSZ 2026-12-18 (varos_vazlat/varos_vaz10.html, app10.js, shell10.html)
- KRESZ-kérdés után a figura folytatja az utat (eddig megállt).
- Kamera lassabb, simább; a szabad oldalra csak akkor vált, ha a mostani nézet takarva van (nem villog a tető). Egérhúzás lassabb, lágyan követ.
- Érme CSAK teljes leckéért (mint a sima tanulásnál): a gyors kérdés és a KRESZ már nem ad érmét, csak dicséretet. A háztartási pénz (napi bevásárlás, vacsora) marad – ezt átgondolni (zsebpénz külön?).
- Nagy térkép: az épület mellett a tantárgy is (pl. „Vár · Történelem”), az évfolyam szerint.

### TutorIA-város – Sándor kérései 12-18 délután (nyitott)
- FELFEDEZŐ MÓD ÉVFOLYAMONKÉNT: minden épületre és minden évfolyamra (HU 1–8, ES 1–6) végiggondolni, mi van bent, ha a tantárgy még nem indult (pl. Múzeum 1–2.: dinoszauruszok, 3–4.: őskor…). Táblázat: épület × évfolyam → tartalom. Csak orvosilag/tudományosan biztos tények.
- Tanulási idő: CSAK a valódi lecke ideje számít (a meglévő chat-oldal méri), a séta/játék nem.
- Járművek: teherautó, busz, 1–2 motor is.
- Vár: a vizesárok stb. érdekességeket vizuálisan is megmutatni (később).
- Lakók apró feladatai + illem: köszönés, segítség felajánlása idős embernek; egészséges élet – csak bizonyított tények; életvezetés fokozatosan évfolyamonként.
- Interaktív eszközök (ABRA/feladatok) a városi termekben is (pl. tévé a falon).
- Strand: tanulás kagylókról, óceánról. Hullámzó óceán (kódból, ingyen).
- Kerületek saját stílussal (óváros, tudós negyed, művész negyed, kikötő) – egy kerületen belül illeszkedő épületek. JOG: játékötletet nem lehet levédeni, de nevet, grafikát, felületet, hangot, logót nem másolunk más játékból (SimCity, Animal Crossing stb.).
- 3D-MODELLEK: Sándor most szeretné kezdeni (utak, autók, busz, teherautó, fák, pálmák, hegyek, házak, tanulóépületek). Tripo Pro kb. 19,90 $/hó, 3000 kredit ≈ 120 modell (fizetés előtt a tripo3d.ai/pricing oldalon ellenőrizni). Előtte: végleges modell-lista + egységes stílusleírás kerületenként.

### TutorIA-város váz 11 – KÉSZ 2026-12-18 (varos_vazlat/varos_vaz11.html, app11.js, shell11.html)
- Kamera: nincs több automatikus oldalra ugrás és hirtelen közelítés. Ha fal van a figura mögött, a kamera legfeljebb a falig jön (min. 3,5 m), és simán fölé emelkedik. Kilépéskor a figura kilép a járdára, és felülről látszik.
- Lámpák fénye csak előre világít (hátulról/felülről nem látszik a zöld), így a gyalogos a TÚLOLDALI lámpán látja a saját zöldjét.
- 3D stílus- és modell-lista: varos_vazlat/3D_MODELLEK_STILUS.md
- NYITOTT: óceán hullámzása (kódból), a város „2D-s” hatása (több magasság, árnyék, domborzat) – a 3D-modellekkel együtt.
- NYITOTT (jövő): a figura nő az évfolyammal (arc, magasság, nagyobb ruha).
- Lámpa nélküli zebra: a gyalogosnak nincs lámpa, körülnéz – esetleg „Gyalogos átkelő” tábla mindkét oldalon.

### TutorIA-város A PRÓBA OLDALON – 2026-12-18 (bekötés, csak próba ág)
- app.py: ÚJ útvonal /children/<id>/varos (child_varos), meglévő kód érintetlen. Tantárgylista = select_tasks logikája, évfolyam a gyerek adatlapjáról, érme a pénztárcából.
- Új fájlok: templates/varos.html, static/varos/varos.js, static/varos/three.module.min.js.
- Óra: épület → tantárgy → „Hangos óra” / „Írásos óra” (idegen nyelvnél előbb nyelv) → a MEGLÉVŐ chat oldal nyílik a városon belül (…/chat?subject=…&mode=…&language=…), fölötte „Vissza a városba”. HU oldalon HU tananyag, ES oldalon ES.
- Ebben a körben még: hipermarket (egész tömb, parkoló a szomszéd tömbben), nagyobb gyalogos lámpa, drón ikon (nem helikopter), kilépéskor a kamera az utca felől néz.
- NYITOTT: belépési gomb a város(ok)hoz a dashboardon/tantárgyválasztón („Városban tanulok”) – most csak címmel érhető el; bolti „zsebpénz” vs. pénztárca-érme szétválasztása; a „lecke állapotsáv” (téma, szint, perc, lépések) a chat oldalon már megvan – a városi épületben is mutatni.
- ÖTLETEK: mozi (történelmi filmek, pl. Mohácsi vész – később), emberek az épületekben (recepciós a szállodában, pék a pékségben), óváros-kerület, autótípusok (kisautó, szedán, SUV, terepjáró, régebbi/újabb).

### TutorIA-város – próba 12-18 este
- KÉSZ 2026-12-18: /varos sablon javítás ({# miatt 500-as hiba volt).
- KÉSZ 2026-12-18 (varos.js v13): drón NEM forog és NEM repül fel magától – rögzített irány (csak egérhúzással/ujjal forog), fix távolság; a figurát takaró épület áttetsző lesz. Kilépéskor is látszik a figura. Tanulásra ösztönzés csak 3 perc után és csak ha épp nem tart sehova.
- DÖNTÉS: a lecke a meglévő tanulóoldalon fut (teljes képernyő, „Vissza a városba”) – ez tartja a figyelmet a tanuláson. Bolt/piac/múzeum/felfedező a városon belül marad.
- Tripo könyvtár-belső: varos_vazlat/TRIPO_KONYVTAR.md (8 tárgy, elrendezést kódban). Tripo Pro: 11 € az első hónap (karácsonyi akció, dec. 26-ig), utána 18 €/hó – lemondható.
- NYITOTT: „Városban tanulok” gomb a tantárgyválasztón (meglévő sablon – Sándor OK-ja kell); bolti zsebpénz vs. érme.

### 12-18 este (varos.js v14)
- KÉSZ 2026-12-18: fák csak akkor tűnnek el, ha tényleg a figura elé kerülnek; a fa körül szélesebb ütköző (nem lehet „átmenni”).
- KÉSZ 2026-12-18: óra megnyitása biztonságosabb (ha a beágyazás nem megy, átvisz a tanulóoldalra).
- KÉSZ 2026-12-18: KICSIKNEK (1–2. osztály) nagy képes gombsor alul: koppintás → a figura magától odamegy és belép.
- HIBA (HANGMÓD – Sándor OK-ja kell, mielőtt hozzányúlok): hangos módban a feladat (pl. halmazos választás, opciók) NINCS felolvasva. Ok: chat.html-ben csak a tanító szövege (reply) megy a playTts-be, a feladat-widget (res.data.feladat) szövege és opciói nem. Javaslat: a widget utasítását + opcióit hozzáfűzni a felolvasáshoz; kicsiknél kép az opciókhoz.
- TERVEZET: varos_vazlat/FELFEDEZO_TABLA.md (épület × évfolyam) – Sándor jóváhagyására vár.
- NYITOTT: „Városban tanulok” gomb a tantárgyválasztó oldalra (Sándor OK-ja kell).

### 12-18 este 2 (varos.js v15 + chat.html)
- KÉSZ 2026-12-18 (HANGMÓD, Sándor OK-jával): hangos módban a feladat címe, utasítása és a választható lehetőségek is elhangzanak (chat.html: feladatFelolvasasSzoveg + a voice válasz-ágban). HU és ES.
- NYITOTT: kép a lehetőségek mellé kicsiknek – feladattípusonként kell (pl. halmazos: gyümölcs-képek).
- KÉSZ 2026-12-18: drón – ha ház takarja a figurát, a kamera lassan a szabad oldalra fordul (cél egyszer választva); ajtó előtt megállva az utca felől mutatja a bejáratot; áttetsző ház csak végső esetben. Automata séta 1,3 m-rel az ajtó előtt áll meg.
- KÉSZ 2026-12-18: kicsik gombsora csak tantárgyak, kisebb gombok, görgetés nélkül.
- TERV (Könyvtár belső): belépéskor bejárható terem; a polcsoroknál/számítógépnél választ tantárgyat (Magyar, Digitális kultúra…); számítógépnél később a gép képernyőjén tanul (nem kell átváltani).
- Tripo munkamenet: a Tripo főoldala KÉPBŐL készít 3D-t → előbb képet generálni (Gemini/ChatGPT, az angol szöveggel), azt feltölteni, „Topología Limpia”.

### 12-18 este 3 (varos.js v16)
- SZABÁLY (Sándor): a házak SOHA nem lehetnek áttetszők. KÉSZ 2026-12-18: áttetszőség kivéve.
- KÉSZ 2026-12-18: drón = követő kamera „mint aki a gyerek után megy”: mozgáskor mögé fordul és vele kanyarodik; ha fal van mögötte, közelebb jön (a fal elé), nem repül fel, nem megy át a falon.
- VÁROS NEVE (ideiglenes): TutorIA-sziget / Isla TutorIA – Sándor még gondolkodik.
- Tripo szövegből: 3D munkaterület → bal oldalon Smart Mesh → ceruza ikon → szöveg (max. 1000 karakter).

### 12-18 este 4 (varos.js v17)
- KÉSZ 2026-12-18: BEJÁRHATÓ KÖNYVTÁR (első belső tér, próbaformákkal): parketta, lambéria, 4 kétoldalas polcsor színes könyvekkel, létra, 2 olvasóasztal zöld lámpákkal és székekkel, kölcsönzőpult könyvtárossal, számítógépes terem 6 géppel, olvasósarok fotelekkel, növények. A gyerek bejárja; az olvasóasztalnál / gépnél megjelenő gombbal választ tantárgyat → Hangos/Írásos óra. Ajtón kisétálva vissza a városba. Tripo-modellek később ugyanide.
- NYITOTT: kölcsönzés (könyv hazavitele), a számítógép képernyőjén tanulás, a többi épület belső tere ugyanígy.
- KÉSZ 2026-12-18: kilépéskor a kamera az utca felől nézi a figurát és az épületet (nem a fát). Kicsiknél: ha már az ajtónál áll, a gomb azonnal belép (nem jár egy helyben).
- 3D: Meshy-ben is van alacsony lapszám (Model Type: Topology Mesh + Poly Count, vagy Remesh → Target Polycount). Döntés: ugyanaz a pálmafa mindkettőben, összehasonlítani. Rodin = az 1 dolláros.

### 12-18 este 5 (varos.js v18)
- KÉSZ 2026-12-18: az alsó gombsor helyett LEBEGŐ JELVÉNYEK a tanulóépületek fölött (emoji + tantárgy, lassan lebegnek). Rákoppintás → a figura odamegy és belép. 1–2. osztályban nagyobbak.
- KÉSZ 2026-12-18: 1–2. osztály: a jelvényre koppintva a figura a könyvtárban MAGÁTÓL odasétál az asztalhoz/géphez, és rögtön jön a Hangos/Írásos óra választás; a többi épületben is rögtön az óraválasztó jön.
- DÖNTÉS: a többi épület belső terét a Tripo-bútorok elkészülte után csináljuk (most nem, mert újra kellene).

### 12-18 este 6 (varos.js v19)
- ELLENŐRIZVE 2026-12-18: tananyag-bekötés MINDEN évfolyamra (HU 1–8, ES 1–6) – a szerver minden tantárgya épülethez rendelődik, egyik sem marad ki; a lecke mindig a gyerek évfolyamának következő leckéje (ugyanaz, mint a sima tanulásnál). ES 7–8 nincs (nincs ES tananyag).
- KÉSZ 2026-12-18: lebegő jelvények KIVÉVE. Kicsiknek (1–2.) nagy narancs 🎒 gomb → teljes képernyős képes menü nagy kártyákkal (ikon + tantárgy) → a figura odamegy, belép, jön az óraválasztó.
- KÉSZ 2026-12-18: nagyítás lágy (célérték, kis lépések), forgatás lassabb, tehetetlenség nélkül; beszorult figura kiléphet az ütközőből.
- ÖTLET (Sándor OK-ja kell, hang): kicsiknek a kártyára koppintva a tantárgy nevét fel is olvassa.
- 3D: Meshy szebb (Sándor), de az Agent módban nincs lapszám – a Model fülön „Topology Mesh” + Poly Count ~5000, vagy kész modellen Remesh → Target Polycount 5000. Tripo könyvespolc: 4763 lap. Rodin (hyper3d.ai, „1 dolláros”) – letöltés fizetős, licencet fizetés előtt ellenőrizni.

### 12-18 este 7 (varos.js v20)
- KÉSZ 2026-12-18: kicsik kártyái a TANTÁRGY ikonját mutatják (🔢 Matematika, 📚 Magyar, 🌍 Idegen nyelv, 🤝 Etika, 🛠️ Technika, ⚽ Testnevelés, 🌳 Környezetismeret…), teljes névvel, alatta „📍 épület” (pl. 📍 Pékség).
- 3D döntés folyamatban: Sándornak a Meshy és a Rodin tetszik (Tripo kevésbé). Szempontok: lapszám állítható-e (telefon!), kereskedelmi licenc, letöltés ára.

### 12-18 este 8 (varos.js v21)
- KÉSZ 2026-12-18 (12-18 22:55 ellenőrizve): a v20 kint van a próbán – a „no changes added” üzenet csak azt jelentette, hogy már korábban fel lett töltve.
- KÉSZ 2026-12-18: BUSZOK – 1-es (kék) és 2-es (narancs) járat, 8 megálló üvegfalú váróval, paddal, 🚌 táblával; a busz minden megállóban 4 mp-et vár. A megállóban gomb: „Felszállok a … buszra (jegy: 2 érme)” → célállomás választás (a legközelebbi épület nevével) → odautazik. Pénz nélkül nem lehet.
- KÉSZ 2026-12-18: autók nem hajtanak be a kereszteződésbe, ha utána nincs helyük (nem állnak a zebrán); a város szélén korábban fordulnak. Ellenőrző: buszhosszal számol, 0 hiba.
- NYITOTT: jegyár zsebpénzből vs. érme (a zsebpénz/érme szétválasztás még nincs eldöntve); buszpályaudvar; a busz is kanyarodjon (körforgalommal együtt).
- 3D (Meshy): Model fül → „Smart Topology” → Meshy T3 Preview / T2.5 / T2 = alacsony lapszámú játékmodellek (10 kredit).

## TutorIA-város – váz 22 (2026-12-18 éjjel)
- KÉSZ 2026-12-18: gyalogos lámpa – nagy piros ÁLLÓ / zöld SÉTÁLÓ emberke (eddig a két lámpafej egymásba lógott, ezért nem látszott).
- KÉSZ 2026-12-18: igazi buszút – a megállóban VÁRNI kell a buszra, felszálláskor vonja le a 2 érmét, a gyerek a buszon utazik (látszik, ahogy megy), a cél-megállóban leszáll. Csak az adott járat megállói választhatók.
- KÉSZ 2026-12-18: az autók a város szélén nem rántanak hirtelen hátra – lassú, ívelt visszafordulás.
- KÉSZ 2026-12-18: az automata séta nem megy át a füvön (fasor-sáv, belső kert), csak járdán és zebrán.
- KÉSZ 2026-12-18: állatkert a város keleti szélén, nyitott terület (kerítés, 3 kifutó, tó, fák, egyszerű állatok – később 3D-modellek), kapuval. A régi helyén MOZI 🎬.
- KÉSZ 2026-12-18: óváros – macskaköves burkolat a nyugati két tömbben, cseréptetők.
- NYITOTT: körforgalom (autók kanyarodjanak a kereszteződésekben is); út menti parkolás, ahol emberek kiszállnak és bemennek a boltba/moziba; élő, „okos város” mozgás (gyalogosok, napszak).
- NYITOTT: kicsiknek (1–2. o.) egyetlen nagy „▶ Kezdjük” gomb, ami magától a következő órát nyitja + a kártyák felolvasása (HANG – Sándor OK-ja kell).
- NYITOTT: Mozi és Állatkert tantárgy-kiosztása (most az állatkert Környezetismeret/Conocimiento; a mozi még üres – mit tanuljunk ott?).

## 2026-12-19 éjjel – a 4 nagy feladat (Sándor: „csináld meg mind a 4-et”)
- KÉSZ 2026-12-19 (fix367): HU/ES VÁLTÁS HIBA (12-16). Az ok a kódból: belépés után a vezérlőpulton, gyerek megnyitása ELŐTT váltott nyelvet a szülő → a váltás nem mentődött a gyerekhez, és a tantárgyak megnyitásakor a _sync_switch_on_child_change visszaállította a gyerek RÉGI tantervét. Javítás (app.py): a kézi választást megjegyezzük (session „kezi_tanterv”), és a következő gyereknél ez győz + a gyerekhez is elmentjük. Mindkét oldalt érinti (közös kód). ELLENŐRIZNI: be-, kilépés után ES → HU vált a vezérlőpulton, aztán tantárgy → magyar lecke.
- KÉSZ 2026-12-19 (fix368): 4 ÚJ FELADAT, főleg 7–8. osztálynak (app.py + chat.html):
  · Feladat-próba „koord” – koordináta-rendszer, pont lerakása és leolvasása (HU 6–8, ES 5–6. curso, ES-ben csak az első síknegyed)
  · Feladat-próba „aranyos” – egyenes/fordított arányosság táblázattal (HU 6–8, ES 5–6. curso)
  · Feladat-próba „sebesseg” – út, idő, sebesség, mozgó járművel (csak HU: fizika + matek 7–8; az ES tananyagban nincs)
  · Feladat-próba „suruseg” – sűrűség, tömeg, úszik vagy elmerül (csak HU: fizika 7–8, természettudomány 6)
  Új címke: „fizika” (fizika és természettudomány tantárgy). Tesztelve külön próbaoldalon (mind a 6 változat végigjátszva, 0 hiba).
- KÉSZ 2026-12-19: VÁROS v23 (varos.js, varos.html ?v=13): 2 körforgalom (lámpa nélkül, elsőbbségadás, a kis körben max. 2 autó, a busz egyenesen áthajt), 6 út menti parkolóöböl (könyvtár, bank, mozi, ruhabolt, 2× szupermarket): az autó beáll, az utas kiszáll és bemegy, később visszajön, az autó kiáll. A KRESZ-kisbusz kikerült a sávból egy öbölbe (eddig belehajtottak az autók). Javítva: piroson a stopvonal után megállt autó nem indul újra; a hurokautó nem kúszik; az autók nem a város szélén születnek. Ellenőrző: 3 × 10 perc, 0 hiba.
- KÉSZ 2026-12-19: ÓRATERVEK – MATEMATIKA MINDEN ÉVFOLYAMRA, MINDKÉT OLDALON (oratervek/ mappa): HU 1–8. osztály minden témaköre (eddig csak 16 témakörnek volt terve, most mind a 78-nak), ES 1–6. curso minden témaköre (42). Minden lépéshez illő, az évfolyamon ténylegesen elérhető feladattípus (géppel ellenőrizve). A tanterv szövegének ujjlenyomatával: ha a tanterv változik, a terv magától kikapcsol.
- KÉSZ 2026-12-25: óratervek magyarból, angolból, történelemből, természettudomány 6.-ból, fizikából, a spanyol oldalon Lenguából és Inglésből (részletek lent, a 12-25-i résznél).
- NYITOTT: óratervek a maradék tárgyakhoz: biológia, kémia, földrajz, etika/Valores, ének, vizuális kultúra, digitális kultúra, technika, dráma, hon- és népismeret; német, francia, spanyol nyelv; a spanyol oldalon Artística. Ugyanígy, tantárgyanként (forrás: eszkozok/oraterv/*.txt, fordító: eszkozok/oraterv/epit.py).
- NYITOTT: város – a busz a pálya végén megfordulva a „rossz” oldali megállókban is megáll (régi); több gyalogos, napszakok.
- KÉSZ 2026-12-19 (01:20–02:00): ÓRATERVEK – KÖRNYEZETISMERET 3–4. osztály (11 témakör) és a párja a spanyol oldalon: CONOCIMIENTO 3.º curso (7 témakör). Csak a tervek kerültek be, a programhoz nem nyúltam. Ha a tanterv szövege változik, a terv magától kikapcsol.
- KÉSZ 2026-12-19 (01:40): ÓRATERVEK – CONOCIMIENTO 4.º curso (7 témakör), a Környezetismeret 4. párja.
- KÉSZ 2026-12-19 (01:55): ÓRATERVEK – CONOCIMIENTO 1.º curso (7 témakör). A magyar oldalon 1–2. osztályban nincs Környezetismeret a tantervben, ezért ennek nincs magyar párja.
- KÉSZ 2026-12-19 (02:00): ÓRATERVEK – CONOCIMIENTO 2.º curso (7 témakör). A Conocimiento 1–4. évfolyam így kész.
- KÉSZ 2026-12-19 (02:10): ÓRATERVEK – CONOCIMIENTO 5–6.º curso (14 témakör). A Conocimiento 1–6. évfolyam összes óraterve kész.
- KÉSZ 2026-12-19 (02:00): ÓRATERVEK – TERMÉSZETTUDOMÁNY 5. osztály (8 témakör).
- NYITOTT: Természettudomány 6., ezután Környezetismeret 1–2 / Conocimiento 1–2, majd magyar nyelv és irodalom / Lengua.

## 2026-12-19 este – Sándor próba-tesztje
- [x] KÉSZ 12-19 (fix369): HU/ES váltás – a kézi választás most a munkamenet végéig MINDEN gyerekre érvényes (eddig csak az első megnyitott gyerekre; a második gyerek régi mentése visszaváltott spanyolra).
- [x] KÉSZ 12-19 (fix370): aranyos – a jó „Egyenes / Fordított” gomb most kizöldül, kiírja „Igen, egyenes/fordított arányosság!”, és 1,6 mp múlva jön a szám. HU+ES.
- [x] sebesseg: a repülő autóúton megy – égbolt, felhők, fel- és leszállás kell (a többi jármű maradhat úton). – KÉSZ 2026-12-26
- [x] suruseg: a képek nem jók; az „úszik/elmerül” résznél a kocka oldalról, félig lóg be az üvegbe – felülről kell beleesnie, és teljesen a vízbe/víz tetejére kerülnie. – KÉSZ 2026-12-26
- [x] KÉSZ 12-19: koord (ES) ellenőrizve – a piros pöttyök Sándor rossz koppintásai voltak (x=6 oszlop), a feladat jól működik.
- [ ] VÁROS: Sándor szerint kaotikus, nem életszerű; a körforgalom sablonos; a busz néha az út közepén megfordul. Döntés kell, hogyan tovább (lásd beszélgetés 12-19).

## 2026-12-20 – Sándor próba-tesztje 2.
- [x] KÉSZ 12-20 (fix372): írásbeli összeadás/kivonás az órán MINDIG a meglévő oszlopos számolóval jelenik meg (maradék a felső kis négyzetbe, jobbról balra). A billentyűzetes „irasbeli” lépésenkénti felületet a szerver átirányítja. (A Feladat-próbában az „irasbeli” név alatt még a régi látszik – azt nem kell használni.) HU+ES.
- [x] KÉSZ 12-20 (fix372): szintfelmérő/leckezáró csak a témakör nevében szereplő anyagot kérdezheti (az „Írásbeli összeadás és kivonás” tesztben szorzás volt). HU+ES.
- [ ] 3D-generátor: Sándornak a MESHY tetszik (és a Rodin), nem a Tripo. Előfizetés csak az ő OK-jával.
- [x] VÁROS ÁTÉPÍTÉS (Sándor 12-20): körforgalom maradjon, de valódi: NAGYOBB, közepén virágok/pálmafa; az autóknak CÉLJUK van (bolt, munka), odamennek, leparkolnak (út menti parkolás a boltoknál), aztán továbbmennek; NAPPAL/ESTE a valódi idő szerint, napkelte/napnyugta a hely szerint, este égnek a lámpák és az autók lámpái. GDPR: a helyet NEM GPS-ből, hanem a böngésző időzónájából számoljuk, semmit nem mentünk. Sándor küld fotót egy körforgalomról. – KÉSZ 2026-12-22 (új motor: static/varos/uj)
- [x] sebesseg: repülő égen, felhők, fel- és leszállás. suruseg: a kocka felülről essen a vízbe. – KÉSZ 2026-12-26
- [x] KÉSZ 12-20: fix372 ellenőrizve gépen (fizetős hívás nélkül): az „irasbeli” feladat mindig oszlopos számolóként jön (456+378, 325−148, véletlen is).
- 3D (pontosítás): a Meshy KÖZÖS döntés volt; a kérdés, hogy mobilra is jó legyen → alacsony lapszám (Topology/Poly Count ~5000).
- [x] VÁROS – Sándor 12-20: „kaotikus halmaz”, mobilon és gépen is. Hibák: a figura nehezen irányítható, falnak megy, fán és falon átmegy, ilyenkor semmi nem látszik; a busz egyenesen átmegy a körforgalmon; a busz a szűk utcán (óceán előtt) megfordul, pedig kétszer olyan hosszú; leszállás után a figura rossz oldalon van. ÚJ TERV (Sándor OK-ja kell): foltozás helyett újraépítés lépésenként, és minden lépésről Claude előbb saját videót/képet küld, csak utána tesztel Sándor. Sorrend: 1) irányítás (koppints oda, ahová menni akarsz; nem megy át falon/fán; a kamera nem lóg falba), 2) busz fix körjáraton, csak kereszteződésben fordul, megálló a jobb oldalon, 3) nagy körforgalom pálmákkal/virágokkal (Sándor fotói), autók céllal + parkolás, 4) nappal/este. – KÉSZ 2026-12-22 (új motor, a régi város tartalékban megmaradt)

## 2026-12-20 késő este – VÁROS: Sándor teljes elképzelése + új módszer
- [ ] TESZT-PRÓBA GOMB (csak próbán): bármelyik témakör szintfelmérője/leckezárója tanulás nélkül indítható legyen (mint a Feladat-próba). Ok: a fix372 (szorzás a 4. o. matek 2. lecke szintfelmérőjében) ellenőrzéséhez Sándornak most ~1 óra tanulás kellene. Egy teszt generálása = 1 gpt-5.4-mini hívás (töredék cent).
- Pontosítás (busz): nem a megálló oldala a gond – leszálláskor a bábu a busszal ELLENTÉTES oldalon „termett”, nem ott, ahol a busz megállt.
- ELKÉPZELÉS (Sándor): élő, valósághű óceánparti város EGY SZIGETEN (szabálytalan partvonal, öblök, zátonyok); később több város a szigeten (pl. középiskola), busszal átjárható. Nem túl szabályos: görbe utcák, ferde/3-5 ágú körforgalmak pálmával, virággal; óváros; szélesebb utak, út menti parkolók, biciklisáv. Lakóövezet, munkahelyek: az emberek reggel dolgozni mennek (könyvtár, városháza, múzeum – ők fogadják a gyereket), este haza; piac reggel; pék viszi az árut a boltokba; teherautó/futár/furgon kipakol; autók céllal: bolt, munka, haza, leparkol a ház előtt. Buszpályaudvar, buszok A→B útvonalon. Valós idő: napkelte/napnyugta (naplemente az óceán felett). Part: sétány, bódék, benyúló mólóéttermek, strandolók. Boltok: szuper, hiper, kisbolt, ruhabolt, pékség, trafik (kártya/album), ital: csak egészséges (víz, gyümölcslé). Tanulás a fő cél: ha a gyerek csak kóborol, kedvesen szólítsuk fel – büntetés (érmeelvétel) NEM.
- ÚJ MÓDSZER (Claude javaslata, Sándor OK-ja kell): 0) 2D TERVRAJZ a szigetről, Sándor jóváhagyja, mielőtt 3D jön; 1) úthálózat-gráf: jármű CSAK sávon/előre rajzolt íven mehet → U-fordulás szűk utcában, körforgalmon átvágás fizikailag lehetetlen; 2) gyalogos-háló: bábu/gyalogos nem megy át falon, fán; koppintós séta; kamera nem lóg falba; fel-/leszállás a busz ajtajánál; 3) napirend valós idővel; 4) part élete; 5) Meshy 3D-modellek. Minden szakaszhoz automata szabály-ellenőrzés + Claude által felvett videó, CSAK UTÁNA teszteli Sándor.
- DÖNTÉS 12-20 (Sándor, tervrajz): a sziget neve „TutorIA Island” (hosszúkás, Fuerteventura-szerű: hegyek, vulkánok, síkság, dűnék, homokos partok). 3 város: 1. általános iskola – nyugati part (EZT ÉPÍTJÜK), 2. középiskola – a túlsó (keleti) parton, 3. egyetem/főiskola – északkeleti part; főút + buszjárat köztük. Városnevek később.
- DÖNTÉS 12-20: az 1. városban sok utca kell: főutak + mellékutcák, MINDENHOL járda, gyalogutak a strandhoz és a mólókhoz, biciklisáv, minden épület gyalog is elérhető. Új épületek: templom (hittan/Religión), kórház (emberi test), tűzoltóság (tűzbiztonság), rendőrség (szabályok, KRESZ) – tantárgyhoz kötésük később.
- A tervrajz vázlata: Claude outputs/varos_tervrajz.html (Sándor elküldött változata). KÖVETKEZŐ: Sándor jóváhagyása után 1. lépés = úthálózat-gráf a tervrajzból.
- DÖNTÉS 12-20 (javítás): a 2. város (középiskola) az ÉSZAKI parton van, hegyi úton érhető el; a 3. város a délkeleti parton, onnan út a dűnékhez. Az 1. város kijáratai: észak → 2. város, kelet → 3. város/dűnék/reptér, dél → déli strandok. Szabály: NINCS zsákutca – minden utca mindkét vége másik útba fut (a tervrajz ezt automatikusan ellenőrzi).
- [ ] KÖVETKEZŐ: Sándor OK-ja után 1. lépés = úthálózat-gráf (sávok, kereszteződések, körforgalmak) a tervrajz adataiból.

## 2026-12-21 éjjel – VÁROS ÚJRAÉPÍTÉS, 1. LÉPÉS: úthálózat + forgalom (felülnézet)
- [x] KÉSZ 12-21: ÚJ MOTOR a static/varos/uj/ mappában (a régi varos.js-hez NEM nyúltunk, a próba /varos oldal változatlan):
  - terv_adat.js – a tervrajz adatai: csomópontok (NODES), utcák (STREETS: főút/mellékutca, bicikli, egyirányú), 6 körforgalom (Fő tér, óváros, keleti, kikötő, buszforduló, b2 5-ágú), buszjáratok (BUSLINES), épületek, part.
  - utgraf.js – a tervből sávhálózat: jobb oldali közlekedés, kanyarívek, körforgalom-gyűrű (óramutatóval ellentétes), járdák, zebrák, gyalogutak, bicikliút; ELLENŐRZÉSEK: nincs zsákutca, utcák nem keresztezik egymást csomópont nélkül, minden sáv mindenhonnan elérhető, kanyarsugár ≥ 3, U-fordulás csak körforgalomban, busz csak főúton, gyalogos csak zebrán megy át úttesten, minden épület gyalog elérhető; az útra rajzolt épületeket szabad telekre teszi.
  - forgalom.js – autók céllal (otthon ↔ munka/bolt, parkolás az út szélén), 3 busz körjárat megállókkal (buszforduló a pályaudvarnál), gyalogosok épülettől épületig; kereszteződés-foglalás, elsőbbségadás a körben, „ne állj be a kereszteződésbe”, zebránál megállás.
  - forgalom_nezo.html – felülnézeti próba (nagyítás, húzás, sebesség).
- [x] KÉSZ 12-21: TESZT eszkozok/varos_teszt/ (node sim_test.js <mp> <autó> <seed>; node ped_test.js <seed>): 6 különböző futás, összesen ~2,75 óra szimulált idő, 90–100 autó, 90 gyalogos: 0 ütközés, 0 elakadás (120 mp+), 0 gázolás.
- Változás a tervrajzhoz képest (a teszt miatt): az a1 csomópont megszűnt (Fő tér–óvárosi körforgalom közvetlen út); a b2 5-ágú kereszteződés körforgalom lett (különben a mellékutcáról 2 percig sem lehetett kijönni); a buszpályaudvarnál buszforduló (kis körforgalom).
- [x] KÖVETKEZŐ (2. lépés): gyaloglás/irányítás a 3D-ben (koppintós séta a járdahálón, nem megy át falon/fán, kamera nem lóg falba, buszra fel/le az ajtónál), és az új motor bekötése a 3D városba (varos.js helyett/mellé) – Sándor OK-ja után. – KÉSZ 2026-12-22
- [x] Utána: 3. napirend valós idővel (napkelte/napnyugta Cádiz szélességén, lámpák), 4. part élete, 5. Meshy-modellek, és a házak/telkek kitöltése (most a háztömbök üresek). – KÉSZ 2026-12-22 (Meshy nélkül)
- [x] KÉSZ 12-21 (Sándor kérése): a buszforduló-körforgalom helyett BUSZPÁLYAUDVAR: egyirányú hurok, a buszok beállnak a fűrészfogas peronhoz (10 mp), autók nem hajthatnak be. A kikötőnél a „semmi végén lévő” körforgalom megszűnt: a parti út továbbmegy a vár fölött, és visszaköt a városba (n2). Az 1-es busz így körjárat: pályaudvar → Fő tér → óváros → kikötő → vár → pályaudvar. Teszt: 5 futás, 0 ütközés, 0 gázolás.
- [ ] Apró: a keleti körforgalomnál (R2) nagy forgalomban egy autó egyszer 2 percnél tovább várt a behajtásra – figyelni, ha a 3D-ben is előjön.
- [x] ÓVÁROS (Sándor 12-21): olyan legyen, mint Arcos vagy Ayamonte óvárosa – macskaköves, szűk sikátorok, kis boltok, fehér házak, virágok; szép és részletes, mert a gyerekeknek tetszenie kell. A 3D-s lépésben kidolgozni (most a tervrajzon csak 1 egyirányú utca + 2 sétálóutca). – KÉSZ 2026-12-22 (domború macskakő, erkélyek, muskátlik, teraszok, szökőkút, gitáros)
- [x] 3D (2. lépés): az új úthálózat 3D-ben, a mostani város házaival/épületeivel; a háztömbök kitöltése (házak, parkok, kertek); Meshy-modellek csak később. Régi város: git címke „varos-regi-v23”. – KÉSZ 2026-12-22

## 2026-12-21 délelőtt – VÁROS 3D, első változat
- [x] KÉSZ 12-21: static/varos/uj/varos3d.html + varos3d.js – az új úthálózat 3D-ben: utak, járdák, zebrák, biciklisáv, körforgalmak pálmával és virággal, ~700 ház (óváros: fehér, fal-a-falhoz, macskaköves tér szökőkúttal; központ: 3–4 emeletes házak; lakónegyed: családi házak), ~1300 fa, tanulós épületek saját formával és névtáblával (vár dombon, templom toronnyal, városháza órával, színház kupolával, stadion, uszoda, állatkert, erőmű szélkerekekkel…), buszpályaudvar peronnal, mólóéttermek, strand napernyőkkel, bódék; autók, buszok, gyalogosok mozognak. Nézetek: egész város, óváros, Fő tér, pályaudvar, part, lakónegyed. Még NINCS: séta a bábuval, belépés az épületekbe, napszak.
- Óváros sikátorai a terv_adat.js-ben (OLDTOWN_ALLEYS), főtér: PLAZA.
- [x] ÖTLET (Sándor 12-21): az első belépéskor a gyerek REPÜLŐVEL érkezik a szigetre (automatikus, nem ő irányít), leszáll a reptéren, buszra száll és bemegy a városba. Claude javaslata: csak az első alkalommal (átugorható), utána mindig az OTTHONÁBÓL indul (a gyereknek saját háza van a városban), a reptér az 1. város keleti kijáratánál. Döntés: Sándor. – KÉSZ 2026-12-22
- [ ] Buszok: most 3 városi járat (kék 1, narancs 2, zöld 3); később 1 helyközi járat a reptérre és a 2–3. városba.
- [x] Meshy: a házformák listája a 3D-ből (óvárosi ház 3 változat, lakóház 2, családi ház 2, + a tanulós épületek) – a modelleket Sándor készíti; előtte az előfizetés árát egyeztetni. – KÉSZ 2026-12-22 (nem kellett Meshy: a házak kódból készültek)
- [x] KÉSZ 12-21 (Sándor hibalistája a 3D-ről): „fekvő” házak javítva (a tetőn nem lehet ablak, a tető mindkét oldala látszik); körforgalomba, kereszteződésbe és a pályaudvar hurkába nem kerülhet ház; a kereszteződéseknél a „félkör” járdafoltok törölve; a tanulós épületek nem lóghatnak útba (ha útba esnének, a legközelebbi szabad telekre kerülnek); a pályaudvarnak nincs külön háza, a váróterem a peron mellett van; a biciklisáv az úttest szélén fut; a part mentén kis nyaralók (Sanlúcar/Costa Ballena hangulat), kisebb szálloda; a „kupola” hegyek helyett szabálytalan hegyvidék a város mögött; a „Fő tér” gomb most az óváros terére visz, a nagy kör neve „Pálmás körforgalom”; az óvárosban 20 sikátor, sorházak a sikátorok mentén.
- [~] ÓVÁROS még nem elég: a sorházak nem folyamatosak, helyenként hézagos. A jó megoldás: kézzel megtervezett háztömbök (minden tömb házai fal-a-falhoz), Meshy-modellekkel. – ↳ 12-22: a házak homlokzata részletes lett, de a sorházak között még van hézag
- [x] REPÜLŐS BEVEZETŐ (Sándor 12-21, pontosítva): csak legelső belépéskor; a gyerek belülről, az ablak mellől látja a leszállást; kis, hangulatos reptér pálmákkal (Jerez mintájára); kiszáll a csomagjával, buszra száll, az ablakból látja a tájat, leszáll a városban; ott bemutatjuk neki a várost („ez a TutorIA Island, itt fogsz tanulni”). Nyitott kérdés: saját otthon (bérli-e, vagy csak van), és hogyan jut el oda. – KÉSZ 2026-12-22
- [x] MESHY: Sándor előfizet; Claude adjon pontos, épületenkénti promptlistát (melyik házból hány kell, hol áll), a szöveg a static/varos/uj adataiból. Kevés típus, sok változattal (szín, ablak, tető), hogy beleférjen egy hónapba. – KÉSZ 2026-12-22 (egyelőre NEM kell Meshy-előfizetés: ház, ember, állat, autó, busz, repülő kódból készült)
- [x] KÉSZ 12-21 délután: 3D-ben az EGÉSZ TutorIA Island látszik a tervrajz szerint (hosszúkás sziget, a város a délnyugati csücskén, körben homokos part és sekély víz, a sziget gerincén hegyek) – nincs több egyenes, levágott szél. A kereszteződéseknél az aszfaltfolt nem lóg ki az útból (ez tűnt „körforgalomnak”). Pálmasor a főutak mentén (zebráknál, kereszteződéseknél kihagyva). A mólók a partig érnek.
- [ ] A 2. és 3. város helye a szigeten még üres (később).
- [x] KÉSZ 12-21 15h: a sziget a tervrajz szerinti méretben: ~11 km hosszú, ~4 km széles; az 1. város (kb. 1 km) csak a délnyugati csücsökben van, a sziget északra, délre és északkelet felé folytatódik; hegyek a gerincen a tervrajz helyein; országút a 2. (északi part) és 3. (délkeleti part) város helyéig; új nézetgomb: „Az egész sziget”. Adatok: terv_adat.js SZIGET, SZIGET_HEGYEK, VAROS2, VAROS3, FOUT…FOUT4.
- [x] KÉSZ 12-21 este: a sziget nagyobb: ~30 km hosszú, ~10 km széles (a tervrajz formája, a város a délnyugati csücskön). Új nézet: „Az egész sziget”.
- [x] KÉSZ 12-21 este: SÉTA – a gyerek figurája (iskolatáskával) az otthona előtt indul; koppintásra a legközelebbi járdapontra sétál, CSAK járdán/gyalogúton/sikátorban megy, úttesten csak zebrán kel át (vár, ha autó jön); ha egy tanulós épületre koppint, annak bejáratához megy; a kamera követi, és nem lóg bele a házakba. Gomb: „🚶 Séta”.
- [x] KÖVETKEZŐ: bemenni az épületekbe (a bejáratnál „Belépés” → a régi városhoz hasonlóan az óra indul) – ehhez a /varos route-ból kell a gyerek és a tantárgyak listája; utána nappal/este, Meshy-lista, repülős bevezető. A figura most egyszerű forma – a végleges Meshy-modellel lesz szép. – KÉSZ 2026-12-22
- [x] Buszra fel-/leszállás az ajtónál (a buszmegállóban) – még nincs. – KÉSZ 2026-12-22

### Város 3D – Sándor visszajelzése a sétáról (12-21 21:13)
- [x] Remegő/villogó kép (járda, homok, zebra): logaritmikus mélységpuffer, a kamera közelvágása nem változik folyton; a kamera ütközés-elhúzása sima, nem ugrál – KÉSZ 2026-12-21 (gépen ellenőrizni)
- [x] Zebra belelógott a járdába: csak az úttesten van – KÉSZ 2026-12-21
- [x] Körforgalom ágainál benyúló/hiányzó részek: a torkolatok aszfalttal kitöltve – KÉSZ 2026-12-21
- [x] Hiányzó járdadarab a sarkoknál: a sarok-járda is kirajzolva – KÉSZ 2026-12-21
- [x] Zöld sáv az út mellett = biciklisáv: fehér szegély és kerékpár-jelek, hogy felismerhető legyen – KÉSZ 2026-12-21
- [x] Egyforma, „katonás” házak: pasztell falszínek és tetőárnyalatok (végleges: Meshy) – KÉSZ 2026-12-21
- [x] A bábu lebegőnek tűnt: árnyékfolt alatta – KÉSZ 2026-12-21
- [ ] A bábu cikcakkban megy (előre-hátra, plusz körök a zebra előtt) – az útvonal a járda belső pontjain kerül; javítani úgy, hogy a gyalogos-teszt 0 maradjon (egy próba 3 elütést okozott, visszavonva)
- [x] Lakónegyed → óváros gyalog túl hosszú: busz (felszállás) és bicikli a gyereknek – KÉSZ 2026-12-22 (busz ingyen, taxi 8 érme; a bicikli még nincs)
- [ ] Biciklisáv kevés helyen van; több utcára

### Város 3D – Sándor visszajelzése (12-21 21:32), MÉG NYITOTT
- [x] Kanyar belső sarkán kis járda-darab lóg be az útra (új sarok-járda rajz hibája) – KÉSZ 2026-12-21
- [x] Körforgalom bejáratánál most HIÁNYZIK egy járda-rész (a torkolat-kitöltés túl nagy) – KÉSZ 2026-12-21
- [x] Biciklisáv: csak egy szakaszon van, és a járda részének látszik, nem az úton – kell: az úton, több utcán (nem az egész városban) – KÉSZ 2026-12-21 (a járda része lett, összefüggő kör: part–belváros–körforgalmak–lakónegyed)
- [x] A kép és főleg a bábu továbbra is rángatózik – KÉSZ 2026-12-21
- [x] A Piacra a bábu oldalról, az épület falán át megy be – a bejáratot az utca felőli oldalra kell tenni – KÉSZ 2026-12-21
- [x] DÖNTÉS (Sándor): kézi javítgatás folytatása VAGY átállás kész, illeszkedő út-elemekre (modulos csempék, pl. ingyenes Kenney-csomag) – Claude javaslata az utóbbi – KÉSZ 2026-12-21 (saját, egy darabból számolt felület lett; Kenney elvetve)
- [x] Kenney City Kit (Roads) átnézve: NEM jó (négyzetrácsos, csak derékszögű, kis 4-ágú körforgalom, nincs biciklisáv) – elvetve 2026-12-21. Helyette: az úthálózat egyetlen összefüggő felületként (aszfalt = utak összege, járda = szélesebb sáv mínusz aszfalt) – Sándor döntésére vár
- [x] Bábu „bevillan mögötte”: a bábu saját árnyéka villogott (túl kicsi az árnyéktérképhez) – a bábunak csak árnyékfoltja van – KÉSZ 2026-12-21
- [x] Bábu cikcakk: az útvonal kisimítva (oda-vissza kitérők kivéve, úttestet nem keresztez, zebrát nem hagy ki); teszt: visszafordulások 3975 → 720 – KÉSZ 2026-12-21
- [x] A maradék kitérők oka: kevés a zebra (a sarkon körbe kell menni) és az épület-bejáratok messzi járdaponthoz kapcsolódnak – több zebra kell, és a bejáratot a legközelebbi járdához kötni – KÉSZ 2026-12-21

### Város 3D – Sándor (12-21 22:26), NYITOTT – következő lépések sorrendben
- [x] Kamera: a régi város kameráját átvenni (drón-nézet, amely épület mögött átfordul/fölé emelkedik, + SZEMNÉZET). Most a kamera a tetőkön át nem lát, a bábu épület mögé kerül. – KÉSZ 2026-12-21
- [x] Bábu mögött „bevillan egy bábu”, közben a bábu akad – NEM az árnyék volt; oka még ismeretlen, felvétellel kivizsgálni – KÉSZ 2026-12-21 (OK: minden útpontnál egy képkockára visszaugrott az előző szakasz elejére; 302 ugrás → 0)
- [x] Gyalogos hálózat logikusan, ahogy egy ember menne: zebra ott, ahol a járda természetesen az úthoz ér; épület-bejárat a legközelebbi járdához; körforgalomnál ne menjen be a végére, aztán balra-jobbra – KÉSZ 2026-12-21
- [x] Úthálózat egyetlen összefüggő felületként újraszámolva (belógások, rések, biciklisáv az úton) – ezt Claude elvégzi, nem kell külön döntés – KÉSZ 2026-12-21

### Város 3D – megjegyzések (12-21 éjjel)
- Az utak/járdák/zebrák/bejáratok a static/varos/uj/felulet_adat.js-ben vannak; NEM kézzel kell szerkeszteni, hanem eszkozok/varos_teszt/felulet.py készíti a terv.json-ból.
- [ ] Biciklisávon még nincsenek biciklisek; a gyereknek is lehetne biciklije (a hosszú utakhoz), és buszra szállás (biciklisek a sávon: KÉSZ 2026-12-26; a többi nyitott)
- [ ] Nagy forgalomnál (100 autó) a keleti körforgalomnál egy busz ritkán 2-2,5 percig vár, aztán magától továbbmegy
- [~] Buszpályaudvar közepe és a parkok üresek (pad, virág, játszótér) – a Meshy-házakkal együtt – ↳ 12-22: játszótér, teraszok, bódék készen; a pályaudvar közepe még üres
- [x] KÖVETKEZŐ (Sándor sorrendje): belépés az épületekbe → nappal/éjszaka → Meshy-lista → repülős bevezető – KÉSZ 2026-12-22

### Város 3D – Sándor visszajelzése (12-21 23:03)
- Jónak jelölte: nem villan semmi a bábu mögött, körforgalom körüli séta, szemnézet, Piac bejárata.
- [x] Kerékpáros átkelő a ZEBRA MELLETT, vele párhuzamosan (spanyol szabály: M-4.4, két sor fehér négyzet) – KÉSZ 2026-12-21
- [x] Parkolósáv kijelölve az út szélén, a haladó autó/busz elfér mellette; az autók ívben állnak be és ki; néhány lakossági autó mindig ott áll – KÉSZ 2026-12-21
- [x] Villogó fű: a fű, homok és kövezet egymáson feküdt; most kivágott, egymást nem fedő talaj – KÉSZ 2026-12-21
- [x] Az emberek és a gyerek kikerülik egymást (jobbra tartanak, zebránál egymás mellett várnak) – KÉSZ 2026-12-21
- [x] Járda: színes márványlapok (krém, rózsa, tengerzöld) – KÉSZ 2026-12-21
- [x] Bódék a vízben álltak → a homokra kerültek; a mólón a deszkán járnak – KÉSZ 2026-12-21
- [ ] A mellékutcák szélesebbek lettek (parkolósáv miatt); a házsorok ehhez igazodtak
- [x] A gyereknek a zebránál 1,5 mp után elsőbbséget adnak az autók (minden járókelőnek NEM, mert attól a teszt szerint bedugul a város) – KÉSZ 2026-12-21

### Város 3D – Sándor visszajelzése (12-21 23:31)
- [x] Bevágás a járdaszegélyen a körforgalmaknál (a kétféle lekerekítés lépcsője volt) – KÉSZ 2026-12-21
- [x] Járólapok a szegéllyel párhuzamosan, csak egész lapokkal; szegélykő; sarkokban íves sávok – KÉSZ 2026-12-21
- [x] Körforgalom: igazi virágágyás (5 színes sor, sövény), új pálmák mindenhol – KÉSZ 2026-12-21
- [x] A Színház arany kupolája helyett oszlopos homlokzat – KÉSZ 2026-12-21
- [x] Emberek és a gyerek: rendes testalkat, arc, haj, ruha, járás – KÉSZ 2026-12-21 (végleges főszereplő: Meshy, ha kell)
- [x] Autók, busz: rendes karosszéria, járatszám a buszon – KÉSZ 2026-12-21
- [x] NAPPAL ÉS ESTE: a gép órája + időzónája szerint (GPS NÉLKÜL, semmit nem mentünk), napkelte/naplemente, csillagok; este utcai lámpák, ablakok, autólámpák – KÉSZ 2026-12-21. Próbához „🕐 Idő” gomb (a végleges oldalról le kell venni)
- [x] KÖVETKEZŐ: belépés az épületekbe → óra indul; a belső termeket Claude építi (tananyaghoz igazítva) – KÉSZ 2026-12-22
- [x] BUSZ: felszállás a megállóban, utazás, leszállás a célnál; TAXI: gyorsabb, de érmébe kerül (pénzköltés tanulása) – az érme-szabályt Sándorral egyeztetni – KÉSZ 2026-12-22 (az ár, 8 érme, Claude alapértéke – Sándor OK-ja kell)
- [x] Boltok élővé tétele: Hipermarket (mint az Alcampo; saját kitalált névvel, NEM valódi márka), bevásárlóközpont, ruhabolt, pékség – vásárlás érmével – KÉSZ 2026-12-22
- [x] Közlekedési tudnivalók séta közben (zebra, körülnézés, biciklisáv) – KÉSZ 2026-12-22 (zebránál, naponta 4 rövid tipp, HU + ES)
- [x] Óceán: hullámok, hab a parton, vízbe menő gyerek ne lehessen – KÉSZ 2026-12-22 (a gyerek csak a kijelölt utakon járhat, vízbe nem mehet)
- [x] MESHY-LISTA: elsősorban a különleges épületek (vár, templom, városháza, színház, kórház, stadion stb.) + 6-8 háztípus; a pontos lista és promptok még hátravannak – KÉSZ 2026-12-22 (nem kellett: mindegyik saját homlokzatot kapott kódból)

### TutorIA Island – az élethű város (Sándor kérése 12-22 00:11), 12-22 éjjel, csak PRÓBÁN
Megnyitás: bejelentkezve /varos-uj ; belépés nélkül /static/varos/uj/varos3d.html (spanyol: ?c=ES&g=3).
- [x] TANULÁS az épületekben: belépés → tanító/eladó → Hangos vagy Írásos óra → a MEGLÉVŐ chat oldal nyílik → vissza a városba, az érme és a perc frissül (HU + ES) – KÉSZ 2026-12-22
- [x] Tanulási idő CSAK a tanórán telik; séta, bolt, játék nem fogyaszt az előfizetésből – KÉSZ 2026-12-22
- [x] 31 belső tér + reptéri csarnok; ahol nincs óra, ott is van tennivaló (64 felfedezés kérdéssel, évfolyam szerint, HU + ES; zongora, festés, pénzszámolás, tizenegyes, úszás, harang, mozi, vacsora, szekrény, madárház) – KÉSZ 2026-12-22
- [x] Napi feladatok (tanulás, bevásárlás, felfedezés), pecsétek, csillag; vásárlás a valódi érméből (a szerver számol) – KÉSZ 2026-12-22
- [x] Emlékeztető kb. 2 perc csak séta után („Itt az ideje tanulni!”); ha a napi cél megvan, 15 percenként; utazás közben nem – KÉSZ 2026-12-22
- [x] Repülős bevezető az első belépéskor: „Ki vagyok?” (élő képpel) → ablak a város fölött → leszállás → bőrönd megkeresése → taxi vagy busz → otthon; átugorható (HU + ES) – KÉSZ 2026-12-22
- [x] Élő város: nyitvatartás, délelőtti és délutáni eladó, teraszok esti vendégekkel, mólóéttermek, strand, bódék, játszótér (hinta, csúszda), homokvár, kutyák, macskák, gitáros (zene gombbal) – KÉSZ 2026-12-22
- [x] Látvány: részletes házak, autók, buszok, fák (olajfa, narancs, mandulafenyő), 3D fű, nád, homok, hullámok habbal, deszkapalló, sziklák, szántóföldek; arcok mosollyal, pislogással – KÉSZ 2026-12-22
- [x] Gyorsítás: csak az rajzolódik, ami a kamera előtt van (a háromszögek száma 30–46%-kal kevesebb); lassú gépen magától visszavesz – KÉSZ 2026-12-22
- [ ] SÁNDOR PRÓBÁLJA KI: (1) egy valódi óra az új városból (hang, mikrofon, percek, érme), (2) mennyire folyamatos a kép a saját gépén és telefonon – ezt Claude nem tudta mérni.
- [x] Busz ára 2 érme, taxi 8 – KÉSZ 2026-12-22 (Sándor: a busz se legyen ingyen)
- [ ] SÁNDOR DÖNT: a hipermarket neve (Óriáskosár / La Gran Cesta); nyitvatartások; az emlékeztető ideje (2 perc).
- [x] Belépés a városba: gyerek kiválasztása → „Irány a város!”, mellette „Tanulás város nélkül”; az első regisztráció után magától a város indul (Railway: VAROS_KEZD=0 kikapcsolja) – KÉSZ 2026-12-22. A főoldalra (main) semmi nem ment.
- [x] A 64 felfedezés tényei és kérdései átnézve (static/varos/uj/jatek_adat.js, FEL) – KÉSZ 2026-12-22
- [ ] A 🧪 teszt-menüt (idő, sebesség, nézetek, bevezető újra) levenni, mielőtt a főoldalra megy.
- [ ] A bevezető és a pecsétek a böngészőben tárolódnak: másik gépen újraindulnak → később adatbázisba. ADATVÉDELEM: a „Ki vagyok?” figura bőrszíne most csak a böngészőben van; a gyerekhez kötve adatbázisba NE kerüljön.
- [x] ADATVÉDELEM: az új város a saját szerverről tölti a Nunito betűt (nem a Google-től) – KÉSZ 2026-12-22
- [x] ADATVÉDELEM: a RÉGI város oldala (templates/varos.html) is a saját szerverről tölti a betűt, és a chat oldal konfettije is saját fájl (static/js/confetti.js): a gyerek böngészője nem kapcsolódik idegen céghez – KÉSZ 2026-12-22
- [x] 1–2. osztály: a városban a feliratok felolvasása (Sándor OK-ja: 12-22) – KÉSZ 2026-12-22, a készülék saját hangjával, ingyen
- [ ] Biciklisek a biciklisávon, bicikli a gyereknek; a buszpályaudvar közepe; helyközi busz; a 2–3. város. (biciklisek a sávon: KÉSZ 2026-12-26; a többi nyitott)

### TutorIA Island – figurák, repülés, reptér, busz (Sándor kérése 12-22 09:38), csak PRÓBÁN, HU + ES
- [x] FIGURÁK teljesen újra: szép arc, fül, ujjas kéz, varrott póló (felemelt karnál is rendben), hátizsák pántokkal, 5 frizura (hátulról is), új séta, integetés, bőröndhúzás, emelés – a gyerek ÉS a város minden lakója – KÉSZ 2026-12-22. (Alaptest és csontváz: MakeHuman, CC0 közkincs; ruha, haj, mozgás saját. Készítő: eszkozok/varos_teszt/modell/ember2/mind.sh)
- [x] „Ki vagyok?” helyett „Milyen legyen a figurád?” / „¿Cómo será tu personaje?”; a fiú/lány a profilban beállítottal indul; új sor: minta a pólón (8 féle) – KÉSZ 2026-12-22
- [x] ADATVÉDELMI SZABÁLYZAT 4. pont: új bekezdés (a figura kinézete, a pecsétek és a tárgyak a böngészőben maradnak), HU + ES, dátum 2026-12-22 – KÉSZ 2026-12-22 (a főoldalra a várossal EGYÜTT menjen)
- [x] REPÜLŐ: valódi utastér utasokkal, légiutas-kísérővel; leszállás után a gép lekanyarodik és begurul az állóhelyre, irányító inti be, lépcső áll oda; 10 utas száll le egymás után, a gyerek köztük; kijelölt zöld úton SÉTÁLNAK be – KÉSZ 2026-12-22
- [x] TERMINÁL: látszik, ahogy a rakodó felteszi a bőröndöket a szalagra, és hol mennek vissza; pálmák, virágok, kávézó, virágbolt, ajándékbolt, autókölcsönző, játszósarok – KÉSZ 2026-12-22
- [x] BŐRÖND: a gyerek kézben húzza, sétál – KÉSZ 2026-12-22
- [x] TAXI: a taxik sorban állnak a terminál előtt; a sofőr beteszi a bőröndöt a csomagtartóba, a gyerek hátra ül; gomb: „Taxival megyek” / „Voy en taxi” – KÉSZ 2026-12-22
- [x] BUSZ: a megállóban mások is várnak, sorban szállnak fel; belülről látszik az út a többi utassal (a városi buszon is, „Kívülről” gombbal váltható); egy buszút kb. fél perc – KÉSZ 2026-12-22
- [x] Reptér kívülről: pálmasor, virágok, színes burkolat, „TutorIA Island” felirat, zászlók, emberek; az országút mellett pálmák, tábla, szembejövő autók – KÉSZ 2026-12-22
- [x] GYORSÍTÁS: a reptéri jelenetekben 4–6-szor kevesebb a rajzolnivaló (a 12 km-re lévő várost ott nem rajzolja); a nagy adatfájlok tömörítve (eszkozok/varos_teszt/tomorit.py) – KÉSZ 2026-12-22
- [ ] SÁNDOR PRÓBÁLJA KI: a bevezető taxival ÉS busszal, gépen és telefonon; utána a városi busz.
- [x] Sándor képei a városról megjöttek (12-22 13:11), lásd lent – KÉSZ 2026-12-22
- [x] Egyszerű mód a legkisebbeknek (1–2. osztály, a profil évfolyama szerint): nagy képes gombok, egyszerre 3 választás, nyíl mutatja az utat, felolvasás, az óra alapból hangos; a Füzetem alatt bárki átkapcsolja – KÉSZ 2026-12-22
- [x] Belső termek élettel: minden teremben ablak valódi kilátással, növények, képek, mozgó emberek – KÉSZ 2026-12-22

### TutorIA Island – Sándor átnézése (12-22 13:11, 10 kép), csak PRÓBÁN, minden HU + ES
**Kész (2026-12-22):**
- [x] MOBIL: a „Kész” gomb azonnal reagál, a gombok elférnek (álló és fekvő telefon), a város egyetlen tömörített csomagban töltődik (csomag.bin), telefonon egyszerűbb távoli autók, fák, emberek
- [x] Óra: nem látszik nyers `{"tipus": …}` szöveg a buborékban
- [x] „Belépek” gomb bent nem villog; a tűzoltóságból kilépve szabad a kihajtó
- [x] Véletlen koppintás útközben: „Szeretnéd folytatni az utadat a … órára?” Igen / Nem
- [x] Zebra: megáll, balra–jobbra–balra néz, sétálva megy át
- [x] CSILLAGOK: minden látogatáskor ÚJ tudnivaló + ÚJ kérdés (113 új kártya, évfolyamonként 111–157 kérdés); ha mind megvan, pipa, másnap ismétlés (static/varos/uj/kerdes_adat.js – az első válasz a jó, a játék keveri)
- [x] OTTHON: két szint, lépcső, külön konyha, nappali, fürdő, gyerekszoba, szülői szoba; alacsony ablakok, a valódi utca látszik
- [x] HÁZAK: kővel kirakott bejáró minden háznál pontosan a járdáig, kerítések, részletes bokrok, ablakládák; a fű előre betöltve; körforgalmakban leveles sövény, igazi fű
- [x] KÖNYVTÁR kívül-belül: teljes előtér a járdáig, oszlopok az ablakok között; bent gurulós létra, a falra merőleges polcok, mesefa, olvasó, gépelő, könyvet levevő emberek. (A színes dolgok a könyvtár előtt: óriás könyvszobrok – most feliratosak.)
- [x] TŰZOLTÓSÁG: kihajtó, részletes tűzoltóautó, felszerelés, konyha, riasztás-gyakorlat (kabát, sisak)
- [x] KERESZTEZŐDÉSEK: 10 helyen jelzőlámpa (gyalogos lámpával), 12 STOP, 12 elsőbbségadás, főút-táblák; az autók be is tartják (600 mp-es próbák: 0 ütközés, 0 elakadás)
- [x] BUSZMEGÁLLÓK kőből, cseréptetővel, csempeképpel, menetrenddel; a busz a járda mellé húzódik (sárga felfestés), a váró emberek onnan szállnak fel
- [x] Portugál csónakpadok a sétányon és a főtéren; zászlófüzér, virágcserepek az óvárosi ajtóknál
- [x] STRAND: egyenes, hosszabb palló korláttal, új hullámok habbal, vitorlások, csónakok, bóják; az óceán hangja a parton, gitárzene a zenésznél (🔊 / 🔇 gomb fent)
- [x] VÁSÁRLÁS láthatóan: odamegy, fizet, az eladó leveszi és átadja, a gyerek viszi (minden boltban)
- [x] REPÜLŐS BEVEZETŐ: természetes haj, fordulás ívben, a rakodó két kézzel fog, nyíló repülőajtó, átlátszó buszablak, lépcső a busznál, a sofőr odamegy és beteszi a bőröndöt, kormányzott kerék, városrészek útközben, 3D erdő a hegyeken
- [x] Indulás: gyerek kiválasztása → város vagy sima tanulás; a profil szerkesztése ott maradt
- [x] A tanóra a városból HU 1–8. és ES 1–6. osztályban MINDEN tantárgyból elindul (kipróbálva: eszkozok/varos_teszt/ora_proba.py)
- [x] JOGI ÁTNÉZÉS: süti-szöveg, böngészőben tárolt adatok, OpenAI-nak küldött adatok, kitalált boltok és érmék leírva (adatvedelem.html, feltetelek.html, HU + ES); adatkezelési nyilvántartás és DPIA-vázlat kiegészítve (jogi mappa)

**NYITOTT – Sándor:**
- [ ] ⚠️ FONTOS (jogi): elküldeni az OpenAI-nak a jogi/openai_zdr_kerelem.txt szövegét (https://openai.com/contact-sales/). Az OpenAI 13 év alatti gyerekek adatához „zero data retention” beállítást kér; addig ez nyitott hiányosság. (Az élő fő oldalra is igaz, nem csak a városra.)
- [ ] Ingyenes EU-s jogi tanács a városhoz: a jogi/yea_varos.txt szövegét beküldeni a Your Europe Advice oldalán (europa.eu/youreurope/advice): érmék, böngészőben tárolt adatok, OpenAI, MI-rendelet.
- [ ] DÖNTÉS: az OpenAI-nak a gyerek keresztneve helyett csak egy jelölő menjen-e (a nevet a mi oldalunk írná vissza). Kevesebb adat, de a tanár promptját érinti, előbb próbálni kell.
- [ ] A DPIA-vázlat (jogi/DPIA_…) véglegesítése és aláírása a fizetés bekötése előtt.
- [ ] HANG az egyszerű módhoz szebb (Noémi / Elvira) hangon: egyszer kb. 0,57 dollár, utána ingyen. Csak Sándor OK-jával: `python eszkozok/varos_teszt/hang_keszit.py --ar` (csak ár), majd `--ar` nélkül. Addig a készülék saját hangja olvas.
- [ ] KIPRÓBÁLNI: valódi óra a városból telefonon és gépen (mikrofon, percek, érme), HU + ES.

**NYITOTT – Claude, későbbre:**
- [ ] Törvények figyelése félévente: EU KIDS ACT (COM(2026) 681), Digital Fairness Act (tervezet, 2026-11-11), a spanyol gyermekvédelmi törvény új változata. SZABÁLY addig is: érmét, tasakot, tárgyat SOHA nem lehet pénzért venni.
- [x] KÉSZ 2026-12-27 Leülni a csónakpadra, fagyizni a padon (Sándor ötlete)
- [ ] Bicikli a gyereknek, biciklisek a biciklisávon; a buszpályaudvar közepe; helyközi busz; a 2–3. város (biciklisek a sávon: KÉSZ 2026-12-26; a többi nyitott)
- [ ] A pecsétek és a megválaszolt kérdések adatbázisba (most böngészőnként külön); a bőrszín NEM kerülhet oda

**SZABÁLYOK annak, aki a várost módosítja:**
- Új modul: a `varos_uj.html` és a `varos3d.html` fájllistájába is be kell írni; utána `csomagol.py` (csomag.bin) és a `V` verziószám léptetése, különben a gyerekek a régit látják. Az egész együtt: `bash kitesz.sh`.
- Minden módosítás után FIX NÉLKÜL is be kell tölteni (toltido.py), nem csak teszt-módban.
- Ha az úthálózat változik: `felulet.py`, majd `elore.py`, utána `sim_test.js`, `ped_test.js`, `lampa_test.js`.
- Ha felolvasott szöveg változik: `hangok.py`, majd `hang_keszit.py`.

### Tanítás és városi javítások – Sándor átnézése (12-23 11:07, 10 kép + 2 EU-s levél), csak PRÓBÁN, minden HU + ES
**1. rész: TANÍTÁS (KÉSZ 2026-12-23):**
- [x] ROSSZ VÁLASZTÓS FELADAT („Melyik szó jelenti azt, hogy iskola?” → messze / skuola / város): a hibát NEM a tanár, hanem a program saját pótló utasítása okozta („ugyanazon a nyelven írd, mint a kérdést”). Nyelvórán a pótolt lehetőségek most a tanult nyelven készülnek – KÉSZ 2026-12-23
- [x] FELADAT-LEKTOR: a választós, igaz/hamis, csoportosítós és párosítós feladatot egy második AI-hívás átnézi, MIELŐTT a gyerek látja (rossz megoldás, rossz szó, két jó válasz). Javít, vagy a hibás feladat elmarad. Kapcsoló: `FELADAT_LEKTOR` (a próbán alapból be; a fő oldalon csak `FELADAT_LEKTOR=1` esetén). A naplóban: `[FELADAT-LEKTOR]` – KÉSZ 2026-12-23
- [x] GYENGE ÁBRA („térképvázlat” egymásra csúszó feliratokkal): az AI által rajzolt ábrák az óra újranyitásakor visszajöttek; most ott is ki vannak szűrve – KÉSZ 2026-12-23
- [x] HÁROM ÚJ FELADATTÍPUS (Feladat-próba neve): `alaprajz` (lakás alaprajza; HU 1–4., ES 1–4.), `terkepjel` (térképjelek, színek, égtájak; HU + ES 2–6.), `varosom` (a városom nyelvórán, útbaigazítással; angol, német, spanyol, francia, HU + ES 1–6.). Mindkét tananyagban szerepel a téma – KÉSZ 2026-12-23
- [x] 10 ÉRME csak valódi tanulás után: 5 perc óra kell hozzá, tantárgyanként naponta egyszer (eddig a feladat puszta megnyitásáért is járt). Új oszlop: `child_learning_time.napi_erme` (magától létrejön) – KÉSZ 2026-12-23
- [x] KÉT HANGHIBA – KÉSZ 2026-12-23 (Sándor OK-ja után, próbára): (1) „8200 – 200” mínusz nélkül hangzik el; (2) a magyar „is” szót „iz”-nek ejti, mert a program angolnak jelöli. A terv: hang.py és app.py `_mark_foreign_segments`.
- [ ] A TANÁR (modell): a fő oldalon marad a gpt-5.4-mini. A 12-02-i mérés szerint a Lunának KEVESEBB biztos hibája volt óránként (HU 0,75 / 1,0; ES 1,0 / 1,5) és kb. 7-szer olcsóbb, de lassabb (HU 8,0 / 5,7 mp), és gyakrabban zár kérdés nélkül vagy ígér olyat, amit nem mutat meg. MEGNÉZNI: a próba Railway-projektjében mi a MODELL_TANAR (12-02 óta Luna lehet) → amit Sándor a próbán lát, az akkor a Luna. Újramérés a feladat-lektorral: `tanar_teszt`, kb. 2–3 dollár, csak Sándor OK-jával.
- [ ] KIPRÓBÁLNI: egy angolóra és egy környezetóra a próbán (új feladatok, nincs rossz lehetőség), HU + ES.

**2. rész: VÁROS (KÉSZ 2026-12-23, HU + ES egyszerre):**
- [x] MOZI: igazi üvegajtós bejárat, vörös szőnyeg, kövezett előtér (nincs fű), belül előcsarnok és nézőtér. FILMVÁLASZTÓ hat rövid, saját 3D-s oktatófilmmel (Naprendszer, nappal és éjszaka, vulkán, a víz körforgása, dinoszauruszok, római vízvezeték) felirattal, felolvasással és a végén egy kérdéssel; HU 5. osztálytól a két meglévő csatás videó is – KÉSZ 2026-12-23
- [x] LAKÓPARKOK: 16 közös park a házak között (ösvény, tér, játszótér, tó, kert, piknik, kispálya, padok, lámpák, emberek), be is lehet sétálni – KÉSZ 2026-12-23
- [x] HÁZAK: a fekete ablakok helyett függönyös, tükröződő, élő ablakok; az oldalfalakon színes mezők, ablakok, erkélyek, napellenzők – KÉSZ 2026-12-23
- [x] ÁLLATKERT és STADION újra: kívül-belül egész hely, nem lebeg, a háttérben az igazi város látszik – KÉSZ 2026-12-23
- [x] OTTHON: láb a lépcsőfokon lefelé is, nincs falrés és fekete fal, a növény nem lóg a kamera elé – KÉSZ 2026-12-23
- [x] REPTÉR: a poggyászkiadó fala tömör, senki nem megy át rajta – KÉSZ 2026-12-23
- [x] BUSZ: az utasok és a gyerek is beülnek, szemből és kívülről is látszanak; kisebb kormány a buszban és a taxiban – KÉSZ 2026-12-23
- [x] ANYÁVAL, APÁVAL VAGY NAGYIVAL érkezik a gyerek: ő választja ki, és a kísérő végig vele van (gép, lépcső, csarnok, busz/taxi, hazaút). Csak a böngészőben marad meg – KÉSZ 2026-12-23
- [x] FÜZETEM: a „0 / 2” számok helyett sárga (megvan) és szürke (még vár) csillagok; egyszerű módban hatosával lapozható, és végig felolvassa – KÉSZ 2026-12-23
- [ ] KIPRÓBÁLNI telefonon: mozi, állatkert, stadion, parkok, busz. Mérés (Claude, telefon-beállítás): állatkert előtt 755 ezer háromszög (tegnap 480), park 812 ezer (tegnap 776), a letöltés maradt 2,9 MB.
- [ ] A MOZI TÖBBI FILMJE: Sándor bármikor adhat témát (jó következők: őskor, egyiptomiak, emberi test, bolygónk éghajlatai); spanyol történelmi film még nincs. A két csatás videót a moziban Claude nem tudta lejátszani (a fájlok nincsenek nála) → megnézni.
- [x] TANULSÁG a bikenyc.netlify.app-ból (Anmol Tukrel, Anthropic; 100+ Opus 5.6 ügynök): valódi nyílt térképadat, apró feladatok, és robot-tesztelő, ami minden sarkot végigjár. Nálunk ebből a robot-tesztelő éri meg (ELKÉSZÜLT 2026-12-23, lásd lent: BÁBU): egy bábu végigsétál minden utcán és termen, és jelzi, hol megy át falon vagy akad el.
- [ ] MI-TESTÜLET (12-23), az elnök döntése: a város marad, de csomagolás; a szülő a tanítást veszi meg. (1) MOST: új várost nem építünk, csak hibajavítás, tanítás és a két hanghiba. (2) 1 HÉT: 3–5 család próbálja ki; mérni: az első 30 percből mennyi volt óra (cél: legalább a fele), és 3 napon belül magától visszajön-e (cél: 5-ből 3). (3) UTÁNA: ha nem jön ki, a város 10 perc tanulás után nyíljon meg jutalomként; ha kijön, a mintaleckéhez rövid film kerüljön (város → óra → szülői jelentés). Alapadat 12-01…12-10: 346 valódi látogató → 26 mintalecke → 1 végigment → 2 regisztráció.
- FEJLESZTŐI SZABÁLY: új modul a varos_uj.html ÉS a static/varos/uj/varos3d.html listájába is kell. Ha az utak vagy a házak változnak: `eszkozok/varos_teszt/park.py` újra. A filmek: filmek.js; adataik (film_adat.js) csak a mozinál töltődnek le. A filmek és a füzet új szövegeit a készülék saját hangja olvassa fel. Ha valaha felvett hang készül (fizetős), előtte a `hangok.py` fusson újra, hogy az új mondatok is benne legyenek.

**EU-s jogi válasz (Your Europe Advice, megjött 12-23):**
- [x] Ár euróban elég (a magyar fogyasztónak sem kell forint), de mindig a TELJES, áfás ár álljon ott – ezzel a fix155 és fix157 „forint ár?” kérdése LEZÁRVA 2026-12-23
- [ ] ELÁLLÁS: az arányos díj az ELTELT IDŐ szerint megy (így van az ÁSZF-ben is). A fix155–fix158 szakasz PERC-alapú számítása (felhasznált perc / csomag perc) ELAVULT, ne abból készüljön a program.
- [ ] A magyar korhatár 16 év: a szülő járul hozzá (nálunk így van). A számlákat a törvényi ideig fióktörlés után is meg kell őrizni (fix158).
- [x] EMLÉKEZTETŐ E-MAIL: semleges fiók-értesítő lett belőle (HU + ES), hívogatás, kép és a gyerek neve nélkül, leiratkozó linkkel – KÉSZ 2026-12-23. A fő oldalra a következő átvitelkor mehet.
- [ ] Új jogi kérdések elküldése: jogi/yea_varos.txt (átírva 2026-12-23).

### Telefonos fagyás, hangjavítás, napi érmék, figurák, bábu – Sándor kérései (12-23 13:42), csak PRÓBÁN, HU + ES
- [x] TELEFONOS FAGYÁS: a kép felbontása, a látótáv és az árnyék most magától a telefon erejéhez igazodik; a figura középen áll, a „Kész” azonnal reagál. Mérés lelassított géppel (nem Sándor telefonján!): „Kész” 4,45 mp → 0,1–0,6 mp, „Anya” 11,9 → 0,7, „Kihagyom” 15,5 → kb. 4 mp – KÉSZ 2026-12-23
- [ ] ELLENŐRIZNI Sándor telefonján. Ha még lassú: a Chrome menüjében a „Számítógépes webhely” legyen kikapcsolva, és a sötét 📱 sávot lefotózni.
- [x] HANG: a mínuszjel elhangzik (HU „mínusz”, ES „menos”; tartománynál, évszámnál, dátumnál nem), a magyar „is” és a hasonló rövid szavak nem kapnak angol kiejtést. `hang_teszt.py`: 67 / 67 – KÉSZ 2026-12-23
- [x] HARMADIK HANGHIBA („10 000 forint” → „tíz nulla forint”): javítva Sándor OK-jával – KÉSZ 2026-12-24 (részletek lent)
- [x] NAPI ÉRMÉK: egy kész napi feladat 1–1, a mind együtt még 2 érme, naponta egyszer, és csak aznapi 5 perc tanulás után (a tanulásért 10 jár). Új tábla: `varos_napi_erme` (magától létrejön) – KÉSZ 2026-12-23
- [x] „ELŐBB TANULÁS, AZTÁN JÁTÉK”: naponta egy játék vagy film szabad, a többi 5 perc tanulás után nyílik. Séta, bolt, otthon, felfedezés mindig szabad. Kikapcsolás a Railway-en: `VAROS_TANULAS_ELOL=0` – KÉSZ 2026-12-23
- [x] FIGURÁK (mind): egyenes tartás, hátrahúzott váll, testsúly áthelyezése és légzés álláskor, barátságosabb szemöldök és mosoly – KÉSZ 2026-12-23
- [x] BÁBU: `eszkozok/varos_teszt/babu.py` végigjárja mind a 24,4 km gyalogutat és mind a 32 belső teret, és kiírja, hol megy át valamin, hol lebeg vagy süllyed, hová nem jut el. Futtatás: `python3 babu.py mind`; ha a bútorozás változik: `python3 babu.py ir`, utána `bash kitesz.sh`. Első kör: városban 64 → 1 valódi átmenés; termekben több száz rossz hely → 0 (az állatkertnél 15 mozgó tárgy maradt). Kijavítva: 19 cm-es süllyedés kb. 170 helyen, zebra végén álló táblák, ösvényen álló fák, lámpák, kerítés, a móló oldalából a vízbe vezető ösvény, a templom tornya a sikátorban – KÉSZ 2026-12-23. Amit NEM tud: megítélni, hogy szép-e, természetes-e, érthető-e.
- [x] OpenAI-kérések `store=False` beállítással mennek (nem kerülnek a naplóba) – KÉSZ 2026-12-23
- [x] KÉSZ 2026-12-27 (elküldve) SÁNDOR az OpenAI-nál: ZDR-kérelem elküldése (jogi/openai_zdr_kerelem.txt); az ingyen token ajánlat maradjon kikapcsolva. (API call logging → Disabled: KÉSZ 2026-12-24)
- [x] MODELL_TANAR: a próbán gpt-5.4-mini van beállítva; a fő projektben nincs ilyen változó, ott a program alapértéke ugyanez (gpt-5.4-mini). Sándor nézte meg – KÉSZ 2026-12-23
- [ ] PIROS NYOLCSZÖG a próba címénél a telefonon: a Google jelentése szerint a tutoriacademia.com tiszta; a próba címéről nincs adata. A Railway szerint a közös .up.railway.app címeket több védelmi program tévesen jelöli. Ha zavar: hibás figyelmeztetés bejelentése a Google-nek, vagy saját aldomain a próbának.
- [ ] ÖSSZEFOGLALÓ FILM a városról (1 perc körül, magából a városból felvéve, HU + ES), ha a város kész. Fizetős hang csak előre kiírt árral és OK-val.

### Ajtók, boltok, állatkert, érkezés, hang, térkép, érmék – Sándor átnézése (12-23 22:34, 9 kép), csak PRÓBÁN, HU + ES (V = 1224a)

**‼️ ÁLLANDÓ EMLÉKEZTETŐ (Sándor kérése: „mindig emlékeztess”) – amíg nincs kész, Claude minden beszélgetés végén szóljon:**
- [x] KÉSZ 2026-12-27 (elküldve) OpenAI ZDR-KÉRELEM elküldése (jogi/openai_zdr_kerelem.txt). Az ingyen token ajánlat maradjon kikapcsolva.
- [x] „API call logging” = Disabled – Sándor beállította, képpel igazolta – KÉSZ 2026-12-24

**Város:**
- [x] AJTÓK: mind a 30 épületbe a nyíló ajtón megy be és azon jön ki a gyerek (szárnyas, fotocellás, rács, nyitott kapu), kint is látszik, hol áll – KÉSZ 2026-12-24. Új modul: `ajtok.js`; próba: `ajtoproba.py mind` (30 / 30 jó)
- [x] ÓRIÁSKOSÁR és SZUPERMARKET: üveg homlokzat, kiugró előtér fotocellás ajtóval, bent igazi osztályok (zöldség, pékáru, hal, sajt, fagyasztott, elektronika, ruha, játék), pénztárak, parkoló – KÉSZ 2026-12-24 (`bolt_uj.js`, `parkolok.js`)
- [x] USZODA: a medence az épület mögött van, az ajtó előtt szabad az út; STADION: a büntető a rendes kapura megy, a futók sávban futnak, parkoló a stadion mögött – KÉSZ 2026-12-24
- [x] ÁLLATKERT: 15 helyen 18-féle állat, hím, nőstény és kölyök is, felirattal; esti fény; nyitvatartás (állatkert 9–20, uszoda 7–21, stadion 8–22) – KÉSZ 2026-12-24 (`zoo_uj.js`; az új állatok adata, `modell_adat2.js`, csak az állatkertnél töltődik le)
- [x] ÉRKEZÉS: a bőröndöt a kísérő (anya, apa vagy nagyi) veszi le a szalagról és végig ő húzza; a taxi ajtaja kifelé nyílik; a nyitott buszajtóban nincs kék csík és üveg; kiírja, hogy a viteldíjat a kísérő fizeti; az út alatt nem vált nappalból éjszakára – KÉSZ 2026-12-24
- [x] „HOL VAGYOK?” jel: messziről a figura fölött jel lebeg, a kép széléről nyíl mutat felé, és egy gomb visszaviszi hozzá – KÉSZ 2026-12-24 (`holvagyok.js`)
- [x] ZENE a főtéren: saját latin rumba, két gitárossal; csak a zenegombra töltődik le (kb. 1 MB) – KÉSZ 2026-12-24 (`rumba.py`). Claude nem hallja → SÁNDOR hallgassa meg.
- [x] ARCOK: melegebb bőr, pirosabb orca, puhább szemöldök, kisebb szivárvány, a haj a napon nem fehéredik ki – KÉSZ 2026-12-24
- [x] HŰTŐ otthon: kenyér, tej, alma és víz mindig van; a bolti dolgok ehhez jönnek – KÉSZ 2026-12-24
- [x] TESZTMENÜ (🧪) és telefon-adatok (📱): csak a próbaoldalon látszik, a fő oldalon nem; semmit nem ment és nem küld el – KÉSZ 2026-12-24
- [x] OKOS BÁBU: `okosbabu.py` (szabad-e az ajtó előtt, lebeg-e valami, átmegy-e valaki álló tárgyon, van-e ajtó, parkoló, nyitvatartás). Első találatai: HOTEL-tábla, kasszák monitorja, tábla az Óriáskosárban – mind javítva – KÉSZ 2026-12-24
- [ ] VÁROS ESZKÖZ-SORREND változás után: `ajtoproba.py mind`, `babu.py ir` + `mind`, `okosbabu.py mind`, `mindenbe.py HU 4`, `mindenbe.py ES 5`, `telefon.py`, utána `kitesz.sh`.
- [ ] ÁLLATKERT: később még több faj (Sándor 60–80-at írt; most 32 van).

**Tanulás, hang, e-mail:**
- [x] HANG (HU): az emoji előtt álló mondatvégi pont már nem hangzik el („620. 😊”); „10 000”, „8 200”, „1 250 000” rendesen; törtek, hatvány, gyök, km/h, óra és perc is. HANG (ES): ugyanezek, ahol kellett. `hang_teszt.py`: 100 / 100 – KÉSZ 2026-12-24. Szabály (Sándor, 12-23): kiejtési hibát a próbán azonnal lehet javítani, és a spanyol oldalt mindig ugyanúgy nézni kell.
- [x] HANG / ÍRÁS VÁLTÓGOMB: 601–759 képpont széles ablakban (fektetett telefon, keskeny ablak) sehol nem volt; és ha elfogyott a hangos idő, szó nélkül eltűnt. Most mindig ott van; ha elfogyott az idő, szürke, és megmondja, miért – KÉSZ 2026-12-24
- [x] BEÉPÍTETT BÖNGÉSZŐ (Facebook, Instagram): a város elindul bennük; ha a mikrofont nem engedik, az oldal megmondja, hogyan nyissa meg Chrome-ban vagy Safariban – KÉSZ 2026-12-24
- [x] ANGOLÓRA rossz lehetőségei (messze / skuola / város): a tegnapi javítás mellé AI nélküli szűrő is került – KÉSZ 2026-12-24
- [x] `terkepjel` (HU + ES) és `varosom` (nyelvórák, HU + ES): új, domborzatos térkép, illetve a saját 3D-épületeink képei – KÉSZ 2026-12-24 (képek: `static/terkep`)
- [x] EMLÉKEZTETŐ E-MAIL: visszakerült a zsiráfos kép, az üres táblás változat (a „Várlak!” feliratú hívogatna); a szöveg maradt – KÉSZ 2026-12-24
- [ ] TANÍTÁS MINŐSÉGE: két rövid javítókör nem elég (Sándor). Terv: mérés → javítás → újramérés, amíg a biztos hiba óránként 0,3 alá megy, HU + ES. Egy oldal egy köre (8 óra) kb. 1–2 $; mindkét oldal, három kör: kb. 6–12 $. Előtte ár és OK.

**Érmék:**
- [x] EGY TANÉV = EGY ALBUM: a régi szabállyal a teljes magyar album (26 ember, sima + arany) átlag 41 000 érme volt, most 5 200–6 300. Havi 10 órával egy 4. osztályos évente kb. 8 400 érmét gyűjt → marad kb. 2–3 ezer vásárlásra. Új szabály a `tasak.py`-ban: minden tasakban van új lap (az arany is számít), 60% fölött már csak hiányzó jön. Számítás: `album_szamitas.py` – KÉSZ 2026-12-24
- [x] JÁTÉK ÉS FILM: naponta egy szabad, utána minden 5 perc tanulás EGYET nyit – KÉSZ 2026-12-24
- [ ] SPANYOL KÁRTYÁK: 26-ból 14 van kész; a többi 12 képe hiányzik.

**Később:**
- [ ] ÖSSZEFOGLALÓ FILM inkább a SZÜLŐKNEK szóljon; akkor készüljön, ha Sándor a várost jóváhagyta (különben újra kellene venni). A hang: az Azure ingyenes szintje (F0) havi 500 000 karakter, a film kb. 2 000 karakter → 0 €. Megnézni a portálon, hogy F0 vagy S0 van-e; S0-nál is csak pár cent.

### Erőmű, figurák, fák, repülő, este, parkolók – Sándor átnézése (12-24 02:04, 6 kép), csak PRÓBÁN, HU + ES (V = 1225a)

**‼️ HOLNAP EMLÉKEZTETNI – Sándor még nem felelt rájuk:**
- [ ] AJTÓK be és ki: műterem, Óriáskosár, vár (nem tudta kipróbálni)
- [ ] ÓRIÁSKOSÁR és szupermarket belülről (osztályok, vásárlás)
- [ ] USZODA, STADION, ÁLLATKERT (hím, nőstény, kölyök)
- [x] „HOL VAGYOK?” jel: Sándor szerint jó; kérésére rákattintható lett és arcképet kapott – KÉSZ 2026-12-24
- [ ] ZENE a főtéren (jó-e így, ének nélkül)
- [ ] TÉRKÉPES RAJZOK a Feladat-próbában: `terkepjel`, `varosom`
- [ ] HANG füllel: „620”, „10 000” (HU + ES)
- [ ] EMLÉKEZTETŐ E-MAIL a zsiráfos képpel
- [x] KÉSZ 2026-12-27 (elküldve) OpenAI ZDR-kérelem (lásd feljebb)

**Város:**
- [x] ELAVULT LAP: a próbán a lap percenként megnézi, van-e új változat, és sárga sávot mutat „Frissítés” gombbal; a 🧪 menüben látszik a változat száma. (12-24-én a régi lap maradt nyitva, ezért látszott még a régi kísérő és a kék csík.) – KÉSZ 2026-12-24
- [x] FEKETE HÁZFALAK élő módban (Sándor videókártyáján is): javítva – KÉSZ 2026-12-24
- [x] ERŐMŰ a városból kivezető út mellett, a szélkerekek messze kint a dombokon – KÉSZ 2026-12-24
- [x] ORSZÁGÚT: mind a három városkijáratnál egybeér a városi úttal (eddig pár méter fű volt köztük) – KÉSZ 2026-12-24
- [x] KÍSÉRŐVÁLASZTÓ: a „Kivel utazol?” három rajza helyett a játék igazi, mozgó figurái (anya, apa, nagyi) a gyerekkel, a gyerek hajához és bőréhez illő színekkel – KÉSZ 2026-12-24
- [x] KÍSÉRŐ a gyerek MELLETT megy, a bőröndöt végig ő húzza – KÉSZ 2026-12-24
- [x] EMBEREK: egyéni arcformák, orr, szem, ráncok, ősz haj, valódi emberekről felvett járás és kocogás (CMU mozgásadat, üzleti termékben is szabad) – KÉSZ 2026-12-24
- [x] FÁK: hat fajta, igazi ágak és levelek közelről, saját fáinkról készült kép távolról – KÉSZ 2026-12-24 (`fa_uj.js`, `fa_adat.js`)
- [x] REPÜLŐ: a „TutorIA Air” felirat a törzsre simul, modernebb orr, hajtómű és szárnyvég; a lépcsőt két ember tolja a géphez – KÉSZ 2026-12-24
- [x] TAXI: az ajtó kifelé nyílik, belül kárpittal; BUSZ: a nyitott ajtóban nincs csík – KÉSZ 2026-12-24
- [x] PARKOLÓK: járda vezet az autóktól az ajtóig (Óriáskosár, szupermarket, stadion körbe), senkinek nem kell füvön átmenni – KÉSZ 2026-12-24
- [x] STADION: a kopár külső fal helyett ablakok, lábazat, piros sáv – KÉSZ 2026-12-24
- [x] APRÓK: két sehová nem vezető ösvénycsonk eltűnt; kávézóasztal nem állhat lépcsőn vagy ajtó előtt – KÉSZ 2026-12-24
- [x] KÉSŐ ESTE (21 óra után 1–4., 22 óra után 5. osztálytól, 5:30-ig): tanulás helyett hazahívás, otthon leteszi a táskát, pizsama, lefekvés; semmi nincs letiltva, semmit nem ment, csak a böngésző óráját nézi – KÉSZ 2026-12-24 (`este.js`)
- [x] ÚJ PRÓBA: `csempe.py` (az egész város felülről, csempékben), `elo.py` (élő mód) – KÉSZ 2026-12-24
- [ ] SPANYOL ÉNEK a főtéri zenébe: Claude nem tud jó éneket készíteni. Lehetőség: fizetős zenei AI (Suno Pro, 10 $ egy hónapra, üzleti joggal csak a letöltött dalokra) vagy énekes. Csak Sándor OK-jával.
- [ ] ÁLLATKERT: 60–80 faj a cél (most 32).

**Tanulás, érmék:**
- [ ] ÉVENTE MÁS ALBUM (Sándor, 12-24): most oldalanként EGY album van minden évfolyamnak. Kell: évfolyamonként saját kártyasor és album (26 kártyával számolva HU 8 × 26, ES 6 × 26 lap), a régi album megmarad. Előtte: téma évfolyamonként, a képek ára, OK. Előbb a hiányzó 12 spanyol kártya.
- [x] ÉRMESZÁMÍTÁS pontosan: album = 26 ember × (sima + arany) = 52 hely; 1 lapos tasak 100 érme → 5 200 érme. Egy témakör kb. 190 érme (befejezés 50 + teszt 100 + 4 tanulós nap × 10). Csak album: kb. 27 témakör egy tanévben (4. osztály: heti kb. 75 perc). Album + évi 2 000 érme vásárlás: kb. 38 témakör (heti kb. 105 perc). ES most: 14 kártya, 28 hely, 2 800 érme – KÉSZ 2026-12-24
- [ ] AUTOMATA TANÁR-ELLENŐR (Sándor, 12-24: az angolórát is ezzel nézzük): AI-diák 8 órát végigcsinál oldalanként, köztük angolt is, a hibákat gép számolja; javítás, újramérés, 3 kör. Kb. 1–2 $ körönként és oldalanként, összesen 6–12 $, az OpenAI API egyenlegéről. Sándor OK-jára vár.
- [ ] AZURE: megnézni a portálon a beszédszolgáltatás „Pricing tier” sorát. Az ingyenes 500 000 karakter/hó az F0 szinthez tartozik; S0-nál minden karakter fizetős (kb. 16 $ / 1 millió, tehát 2 000 karakter kb. 3 cent).
- [ ] FILM A SZÜLŐKNEK: kb. 1 perces bemutató (város → óra → szülői jelentés) a főoldalra és a Facebookra. Csak ha a várost Sándor jóváhagyta.

### Bolt, erőmű, lábak, kilátás, elfelejtett feladat – Sándor átnézése (12-24 22:00, 9 kép), csak PRÓBÁN, HU + ES (V = 1226a)
**Tanítás:**
- [x] „MONDANÁD MÉG EGYSZER A TELJES FELADATOT?”: a táblán lévő feladatot a tanár nem látta az előzményben (külön mezőben van). Most minden körben megkapja, és tilos visszakérdeznie – KÉSZ 2026-12-24 (`_tablan_levo_feladat_blokk`)
- [x] KIMÁSOLHATÓ VÁLASZ (az utolsó spanyol mérésen 12 biztos hibából 7): a feladat-lektor most új helyzetre írja át – KÉSZ 2026-12-24, hatása a méréssel derül ki
- [x] TANÁRTESZT: minden idegen nyelv (`--nyelvek`; HU angol, német, spanyol; ES angol, német, francia), a próbaoldal beállításaival, teljes költséggel és `--plafon` megállással – KÉSZ 2026-12-24
- [ ] ELSŐ MÉRÉSI KÖR: Sándor futtatja a gépén (OK 12-24), utána Claude elolvassa a két jelentést, javít, és jön a 2. kör. Magyar oldalon NINCS francia (csak angol, német, spanyol).
**Város:**
- [x] BOLTOK belül: sötét mennyezet, meleg falak, fa lábazat, színes részlegek, akciós táblák, raklapos ajánlatok; kívülről a saját bolt képe látszik az üvegen át – KÉSZ 2026-12-24
- [x] ERŐMŰ belül: gépcsarnok generátorokkal, daruval, vezérlővel, trafóval, akkumulátorokkal – KÉSZ 2026-12-24 (`eromu_uj.js`)
- [x] KILÁTÁS: a rajzolt házak helyett ajtón és üvegfalon át is a valódi utca látszik – KÉSZ 2026-12-24
- [x] LÁB A FÖLDBEN: minden épület előtt, az óvárosban és a járdák szélén javítva – KÉSZ 2026-12-24
- [x] ÁLLATKERT zárás után: csukott kapu, ZÁRVA tábla; zárt helyre a járókelők sem indulnak – KÉSZ 2026-12-24
- [x] ÓRIÁSKOSÁR parkolója kb. kétszer akkora, szélesebb behajtó; a rálógó ház eltűnt – KÉSZ 2026-12-24
- [x] APRÓK: csónakpad a móló végén, a tenger felé; uszoda függöny nélkül; villogó piros taxi-jel a buszon eltűnt; paplan – KÉSZ 2026-12-24
- [ ] SÁNDOR még megnézi: 6. térképes rajzok, 7. hang, 8. e-mail; és hogy jó-e így a bolt.

### Könnyebb tanítás, A nap rejtélye, fák, reklámfilm – Sándor kérése (12-24 23:24), csak PRÓBÁN, HU + ES (V = 1227a)
**A 9 képes üzenetből (12-24 22:00) semmi nem maradt ki** – minden pont az 1226a változatban van, lásd fent.
**Tanítás (`tanitas_uj.py`, kapcsoló: TANITAS_UJ – próbán magától BE, élesen csak =1-gyel):**
- [x] ELSŐ MÉRÉS KIÉRTÉKELVE (12-24 23:13, gpt-5.4-mini, 10–10 óra): HU 18 biztos / 19 gyanús, ES 12 biztos / 11 gyanús, együtt kb. 2,65 $ – KÉSZ 2026-12-25. Fő hibák: a példamondat olyan nyelvtant használt, amit még nem vettek (HU 11); a válasz kimásolható volt a szövegből (ES 6, HU 1).
- [x] SEGÍTŐ GOMBOK a tábla alatt, írásban és hangban: Nem értem / Segíts egy kicsit / Mutass példát / Miért van így? (ES ugyanígy). Másodszorra másképp magyaráz, harmadszorra kidolgozott példát mutat; nem számít rossz válasznak – KÉSZ 2026-12-25
- [x] SZÁMOLÓTRÜKKÖK évfolyam szerint (pl. 5600 − 200 → 56 százas meg 2 százas), mindig a miértjével – KÉSZ 2026-12-25
- [x] „A GYEREK FEJÉVEL” szabályok a tanárnak: előbb hétköznapi kép, aztán szám; nem kérdezi, hogy „Érted?”; kész lehetőségeket ad, ha a gyerek csak egy-egy szót válaszol – KÉSZ 2026-12-25
- [x] NYELVÓRA: az épp megtanított szó helyett egy KORÁBBI szót kérdez vissza, gombokkal – KÉSZ 2026-12-25
- [x] PÉLDAMONDAT-LEKTOR nyelvórán: csak ismert nyelvtan, természetes fordítás (új szónál egy rövid plusz hívás, kb. 0,2 cent) – KÉSZ 2026-12-25
- [x] A felső évfolyamokon a „korábbi tananyag” listából épp a legutóbbi témák estek ki (a végét vágta le) – javítva, KÉSZ 2026-12-25 (ez kapcsoló nélkül él)
- [ ] 2. MÉRÉSI KÖR: a javítások hatása (kb. 2,7 $ a két oldal, Sándor OK-ja kell előtte).
**Város:**
- [x] A NAP REJTÉLYE (`rejtely.js`): naponta egy eset, három nyom; a feladat EREDMÉNYE mondja meg, merre kell menni. 1–8. osztály, HU + ES, a program számolja (nem MI, ingyen van). Érme nem jár érte, csillag igen – KÉSZ 2026-12-25
- [x] FÁK és FŰ: ellenfényben a lomb és a fű fehéren villogott, most sárgászölden dereng át; 535 duplán lerakott fa kivéve (gyorsabb telefonon) – KÉSZ 2026-12-25
- [x] ÚTTEST: egy pálma és négy közlekedési lámpa az úton állt, 7 utcai lámpa a bicikliúton – a járdára kerültek. A zebratáblák képét nem vágja ketté a rúd – KÉSZ 2026-12-25
- [x] A csónakpad mellől a két ladik eltűnt; a pad a tenger felé néz – KÉSZ 2026-12-25
- [x] FIGURA: futás közben nem bújik ki a térde a nadrágon, a lába alatt lágy árnyék van a szürke korong helyett – KÉSZ 2026-12-25
- [x] KIÜLŐ a stég végén (Sándor, 12-25 00:15): a hullám ott kisebb, nem ér fel a deszkára; a naplemente nézhető – KÉSZ 2026-12-25
- [x] ÁLLATKERT: két lámpaoszlop átszúrta a zsiráf és az elefánt tábláját – KÉSZ 2026-12-25
- [ ] TÉLI LOMBHULLÁS: nem készült el (Sándor szerint nem fontos). A mostani fák nagyobb része örökzöld (olajfa, narancs, mandulafenyő, pálma).
**Reklámfilm (Facebook):** `reklamfilm/varos_reklam_hu.mp4` és `_es.mp4`, saját felvétel a városból, saját zene, 0 € – csak akkor hirdetni, ha a város már a FŐOLDALON van.
**Élesítés előtt (város a főoldalra):** Sándor átnézi az alábbi listát → a próba-ág beolvasztása a main-be → a Railway FŐOLDALÁN bekapcsolandó kapcsolók átnézése (köztük TANITAS_UJ, FELADAT_LEKTOR) → az éles oldal ellenőrzése.

### 2026-12-25 hajnal – 1228a: jobb tanítás, szülői lap, szebb város, új film (KÉSZ, Sándor még nem nézte meg)
**Tanítás (költség nélkül, kézzel írt óratervek – a tanár ezek szerint halad):**
- KÉSZ 2026-12-25: 232 új témakör-terv, 861 lépés, mindegyikhez ellenőrző feladat és 1–2 másféle gyakorlás. HU: Magyar 1–8. (53 témakör), Angol 1–8. (64), Történelem 5–8. (25), Természettudomány 6. (8), Fizika 7–8. (10). ES: Lengua 1.º–6.º (36), Inglés 1.º–6.º (36).
- Géppel ellenőrizve: minden témakörhöz betölt a terv (a tanár promptjába kerül), minden feladattípus az adott évfolyamon tényleg elérhető. A tananyag tényeit én írtam és egyszer átnéztem; ÉLŐBEN MÉG NEM próbálta gyerek, és független ellenőrzés még nem volt.
- KÉSZ 2026-12-25 (2. átnézés, mind a 232 témakör feladatai és példái): 8 tárgyi vagy félreérthető mondat javítva (pl. a Toldi eseménysorrendje, 1956. október 23. estéje, a mérleghinta-feladat).
- KÉSZ 2026-12-25: FELADAT-PRÓBA az óratervekhez (`eszkozok/oraterv/felproba.py`): minden feladat átmegy a program valódi ellenőrzőjén. 95 feladatot a program némán kihagyott volna (pl. csak 2 állításos igaz–hamis, túl hosszú kártya) – mind javítva, most 1863-ból 0 hibás. Új óraterv után MINDIG futtatni.
- KÉSZ 2026-12-25 (app.py): a költői kép, érzelem és mondatrész feladat ékezettel vagy nőnemben írt válasznál eddig kimaradt; most elfogadja (HU + ES).
- NYITOTT: a 2. tanításmérés (kb. 2,7 $) megmutatná, javult-e a tanár a tervektől. Sándor OK-ja kell.
**Szülő:**
- KÉSZ 2026-12-25: „Hogy megy?” lap: napi oszlopok, „Mit tanult?” témakörönként (már biztosan tudja / most tanulja / még gyakoroljuk), új szavak, „Kérdezd meg tőle ma este” 3 kérdéssel. A gyerekkártyán heti tanulás doboz. A haladás-levélben is benne van. HU + ES. A városi séta nem számít bele.
- Javítva: a „Ma” nézet eddig a tegnapi perceket is hozzáadta; a spanyol lapon „Angol” helyett „Inglés”.
- ADATVÉDELEM: nem gyűjt új adatot, csak a meglévő tanulási adatokat rendezi a szülőnek (PIN mögött); beszélgetés szövegét nem mutatja.
**Város:**
- KÉSZ 2026-12-25: az állatok kikerülik egymást (külön területek, a kicsi az anyja nyomában megy) – 20 perces gépi próba: egyetlen, 4 másodperces 6 cm-es érintés. A kész 1228a-n megismételve: ugyanez.
- KÉSZ 2026-12-25: a gyerek éles sarkon nem pördül körbe és nem lép hátra (a film ellenőrzésekor találtam).
- KÉSZ 2026-12-25: mozgó felhők, égbolt-tükröződés, aszfalt-textúra, árnyék a falak és emberek tövében, öregedő vakolat; a csillagok nem látszanak át a házakon; több ember a gyerek közelében.
- KÉSZ 2026-12-25: piac: új standok ládákkal, árcédulákkal, árusokkal; a nyitott kapun át az igazi csarnok látszik. Pékség, cukrászda, kisbolt, ruhabolt, kártyabolt: valódi polcok áruval, az üvegen át látszik a bolt, este világít. Kártyabolt táblája már nem lóg az ajtó mögé. Áruház mennyezete nem fekete.
**Reklámfilm:** új, HU és ES (reklamfilm/varos_reklam_hu.mp4, _es.mp4): sziget, főtér, séta, piac, áruház, étterem, zene, könyvtár, múzeum, óra, A nap rejtélye, állatkert, saját kártyák, szülői lap, este. Saját zene, 0 €. Mozgásban ellenőrizve, a rossz jelenetek újra felvéve.
- NYITOTT: hirdetés CSAK akkor, ha a város már a főoldalon van.
- NYITOTT (Sándor kérdésére, „Manhattan”): egy nagy stúdió játéka sok év munkája; a következő nagy lépés a házak és autók részletesebb modellje lenne.

### 2026-12-25 délután – 1229a: évszakok, belső terek, állatok, foci, új film, 255 új óraterv (KÉSZ, Sándor még nem nézte meg)
**A próbaoldal „Application failed to respond” hibája (Sándor képe, 14:59):** az előző feltöltésből kimaradt néhány új fájl (szuloi_lap.py, database.py, level.py, translations.py, oratervek). A teljes `git add` sorral megjavul. Új .py fájlnál MINDIG a teljes sort kell adni.
**Tanítás (0 €, kézzel írt óratervek):**
- KÉSZ 2026-12-25: 255 új témakör-terv, 936 lépés, 1872 feladat. HU: Biológia, Kémia, Földrajz 7–8., Etika 5–8., Állampolgári 8., Környezetismeret 1–2., Vizuális kultúra 1–4., Ének-zene 1–8., Digitális kultúra 5–8., Technika 1–7. ES: Educación Artística 1.º–6.º, Valores 5.º–6.º. (Digitális kultúra és Technika: a spanyol tananyagban nincs ilyen külön tárgy.)
- Géppel ellenőrizve: mind betölt a tanár promptjába, minden feladat átmegy a program ellenőrzőjén (0 hibás). A tényeket én írtam; független ellenőrzés és élő próba gyerekkel NEM volt.
- KÉSZ 2026-12-25 (app.py, HU + ES): ha egy „tedd sorba” feladatban ugyanaz a szó kétszer szerepelt (rövid–hosszú–rövid), a gyerek NEM tudta befejezni. Most kártyás kirakó lesz belőle.
- KÉSZ 2026-12-25: a fizika sűrűség-feladatában a tizedesvessző kettévágta a kártyákat („fa (0” / „7)”) – javítva.
- NYITOTT, terv nélküli tárgyak (ezeknél a tanár a tananyagból dolgozik, lépésterv nélkül): Etika 1–4., Vizuális kultúra 5–8., Dráma, Hon- és népismeret, Közösségi nevelés, Testnevelés, Német, Spanyol mint idegen nyelv; ES: Educación Física.
**Város (1229a):**
- KÉSZ 2026-12-25: ÉVSZAK ÉS IDŐJÁRÁS: a szigetnek saját, a dátumból számolt időjárása van (napos, felhős, köd, eső, karácsony körül hó); hidegben kabát, pulóver, sapka; esőben esernyő; karácsonyfa a főtéren; a fák színe évszak szerinti. A felső sávban időjárás-jel (telefonon nincs, mert nem fér el). ADATVÉDELEM: nincs GPS, nincs lekérdezés, semmit nem mentünk; az idő a gép saját órája. ELDÖNTENDŐ (Sándor): így maradjon, vagy mindig napos legyen?
- KÉSZ 2026-12-25: BELSŐ TEREK mind a 31 helyen: mennyezet (gerenda, kazetta, álmennyezet, csillagos boltozat), falburkolat, árnyékok, padlóminta. Színház: festett kastélydíszlet, páholyok, reflektorok, csillár. Mozi: megvilágított előtér.
- KÉSZ 2026-12-25: STADION: gyerekek fociznak, passzolnak a játékosnak is; a tizenegyes mozdulattal, vetődő kapussal.
- KÉSZ 2026-12-25: ÁLLATOK: szőr, pikkely, toll, ráncos bőr fajonként, oroszlánsörény, csillogó szem. FÁK: fogazott és karéjos levelek erezettel. SZIKLÁK simábbak.
- KÉSZ 2026-12-25: GITÁROS keze a húrokon; a kezek nem remegnek a filmben.
- Ellenőrizve: 31 hely mindent megnyomva (HU 2. és 4., ES 3. osztály) 0 hiba; 30 ajtó jó; repülős bevezető végig HU + ES; telefonos sebesség a városban ugyanannyi, mint az 1228a-n (lassított gépen mérve, valódi telefonon NEM próbáltam).
**Reklámfilm (új, 43 mp, HU + ES):** elöl a csetes óra (törtek, pizza), aztán a tanterv osztályról osztályra, utána a sziget, a végén a szülői oldal. Fájlok: `reklamfilm/varos_reklam2_hu.mp4`, `_es.mp4`. 0 €. NYITOTT: hirdetés csak akkor, ha a város a főoldalon van.

### 2026-12-25 este – 1230a/1230b: hibák, mediterrán tél, 22 új feladat, okosabb tanár, új film (KÉSZ, Sándor még nem nézte meg)
**Sándor hibái (12-25 19:09, három kép):**
- KÉSZ 2026-12-25: a gyalogosok kikerülik a napórát és a park többi tárgyát; a busz nem hajt át a szembejövő sávba; semmi nem vág bele a kerekébe; a gyerek arccal jön ki az állatkertből; a pálma nem tűnik el, ha mögé megy valaki; a gyalogoslámpa a zebrával szemben, a túloldalon áll.
- KÉSZ 2026-12-25: gépi keresés további apró hibákra, amit Sándor nem is jelzett: 2 fa nőtt ki házfalból, 5 fa egymásból, 15 fa állt tóban, játszótéren vagy focipályán – mind kivéve. Ha a gyerek pont egy pálmatörzs mögé áll, a törzs áttetsző lesz, így mindig látszik. A parti ösvény kavicsos homok, a kerékpárút festett aszfalt (eddig sima, egyszínű volt mindkettő).
- KÉSZ 2026-12-25: NINCS HÓ. Mediterrán tél (15–18 fok): nappal pulóver, este kabát. (A 1229a-nál leírt „karácsony körül hó” ezzel megszűnt.)
- KÉSZ 2026-12-25: karácsonyi fények a főtéren és az óvárosi utcákban, a karácsonyfa maradt.
- KÉSZ 2026-12-25: ÁLLATOK: új oroszlánfej sörénnyel, bajusszal; a többi állat feje is élethűbb.
- KÉSZ 2026-12-25: SZIGET MESSZIRŐL: arany homok, kb. 50 méteres szántóföld-parcellák (szőlő, olajfa, gabona, repce), naplemente és napfelkelte új éggel.
- KÉSZ 2026-12-25: fák és bokrok levele erősebben mozog a szélben, széllökésekkel.
- KÉSZ 2026-12-25: PÉKSÉG, CUKRÁSZDA, SZUPERMARKET, PIAC, KISBOLT: valódi formájú kenyerek, sütemények, gyümölcsök, 40 féle kitalált nevű, feliratos áru (HU és ES). Nincs bennük valódi márka.
- KÉSZ 2026-12-25: KISTEHERAUTÓ a pékségnél, egy ember ládát hord az ajtóhoz; furgonok a boltoknál is; az autók tetején szörfdeszka, bicikli, csomag.
- KÉSZ 2026-12-25: a kirakatok és nagy ablakok mögött berendezett szoba látszik, este világít. 13 üresebb belső térbe új bútor került.
**Tanítás (HU + ES):**
- KÉSZ 2026-12-25: 14 ÚJ INTERAKTÍV FELADAT. Feladat-próba nevük: `vakterkep`, `sejt`, `verkor`, `szita`, `foldszerk`, `rimkeplet`, `idoszalag`, `erok`, `ohm`, `halozat`, `mozgat`, `kordiagram`, `hanghullam`, `rendezes`. A spanyol oldalon is mind megy, KIVÉVE az `ohm` (nincs benne a spanyol 1–6. tananyagban).
- KÉSZ 2026-12-25: az új feladatok 101 helyen bekerültek az óratervekbe, a saját évfolyamuk leckéihez.
- KÉSZ 2026-12-25: OKOSABB TANÁR (tanitas_uj.py): a program kitalálja, MIÉRT rontotta el a gyerek a számolást (elfelejtett átvitel, felcserélt kivonás, műveleti sorrend, törtek), és ezt megmondja a tanárnak. 22 gyakori félreértés tárgyanként. Két jó válasz után nehezebb feladat; az óra végén a gyerek foglalja össze, mit tanult.
- KÉSZ 2026-12-25: 130 új témakör-terv, 422 lépés, 844 feladat: Etika 1–4., Digitális kultúra 3–4., Vizuális kultúra 5–8., Hon- és népismeret 5–8., Dráma és színház 5–8. (A két utóbbinál a tananyag évről évre szinte azonos, ezért a négy évfolyamon ugyanaz a terv.) Csak magyar oldal, mert ezek a tárgyak a spanyol tantervben nincsenek meg így. A tényeket én írtam, független ellenőrzés NEM volt.
- KÉSZ 2026-12-25 (éjjel, 1230b): MÉG 8 ÚJ INTERAKTÍV FELADAT az alsó évfolyamoknak. Feladat-próba nevük: `betuir` (betűírás ujjal, 1–2.), `olvasdtedd` (olvasd el és tedd meg, 1–4.), `hovatedd` (hol van? angol elöljárók, 2–5.), `szaztabla` (százas tábla, 1–3.), `szorzohalo` (szorzás csempékkel, 2–4.), `viragresz` (a növény részei, 2–4.), `erzek` (öt érzékszerv, 1–2.), `nappal` (nappal és éjszaka, a Föld forgatásával, 3–5.; spanyol 2–5.). Mind megy a spanyol oldalon is. 51 helyen bekerültek a leckékbe.
- KÉSZ 2026-12-25 (éjjel): MIND A 188 RÉGI ÉS ÚJ FELADAT ÁTNÉZÉSE, telefonon és gépen, HU + ES, kisiskolás (nagyobb betűs) nézetben is:
  - kilógó, egymásra csúszó, túl keskeny feladatok javítva; telefonon minden feladat a tábla teljes szélességét használja;
  - kb. 50 hibás magyar rag és névelő („a 5”, „3-t”, „1000-zal”) és kb. 50 spanyol nyelvtani hiba („1 filas”, „Todos son azul”, „2 globos azul”) javítva;
  - rossz képek cserélve: a xilofon zongora volt, a triangulum csengő, a báb befőttesüveg, az ebihal buborék, a „bar” bagett, a „masa” leveses tál; új hangya, növény, xilofon, triangulum, báb, ebihal, peték rajza; a „sebesség” feladatban hét saját rajzú jármű/futó/úszó;
  - dupla koppintásra két kérdést ugrott vagy hibát dobott 13 feladat (pl. `hallas`, `testresz`, `tablazat`, `nehezebb`, `esely`) – javítva. Véletlen-koppintásos gépi próba mind a 188 feladaton, mindkét oldalon.
- KÉSZ 2026-12-25 (éjjel): A 2020 UTÁNI EMOJIK (pl. az ÉRME, kő, fóka, harmonika) régebbi gépen – Windows 10, régi Android – üres négyzetként látszottak. Most a saját szerverünkről jön a jelük (static/fonts/emoji-*.woff2, szabad licenc; nem küld adatot senkinek). iPhone/iPad: marad a saját emojija.
- KÉSZ 2026-12-25 (éjjel): a „⭐ Teszt” gomb és a Fiókom oldal gombjai is a honlap betűtípusát használják (Arial volt).
- Géppel ellenőrizve: minden új feladat átmegy a program ellenőrzőjén (0 hibás); a tervekben található, géppel kiolvasható 159 számolás között nincs hibás.
- KÉSZ 2026-12-26 (éjjel): NYELVI ÓRATERVEK: Német 1–8. (64 témakör) és Spanyol mint idegen nyelv 1–8. (64 témakör) a magyar oldalon; Alemán 1–6. (36) és Francés 1–6. (36) a spanyol oldalon. Összesen 200 témakör, 602 lépés, mind átmegy a program ellenőrzőjén (0 hibás). A nyelvi példákat én írtam, független (anyanyelvi) ellenőrzés NEM volt.
- KÉSZ 2026-12-26: a maradék tárgyak tervei is megvannak (Testnevelés HU, Educación Física ES; a Közösségi nevelés nem választható tárgy az oldalon).
- NYITOTT: 2. tanításmérés (kb. 2,7 $, Sándor OK-jával) – ez mutatná meg, mennyit ér az okosabb tanár.
**Adatvédelem – szabad-e a gyerek gépének óráját nézni?** Igen, így, ahogy most van: a böngészőben marad, nem küldjük el és nem mentjük. Forrás: EDPB 2/2023. iránymutatás, 44. pont. SZABÁLY: az időt és az időzónát SOHA nem küldjük a szerverre. KÉSZ 2026-12-26: az adatkezelési tájékoztatóban benne van, HU + ES (a készülék órája szerint mutatja a napszakot, helymeghatározást nem kér, az időt nem küldi el a szerverünknek). (Nem vagyok jogász.)
**Reklámfilm 3. („Kérdezz bátran”, HU + ES):** végig csak kérdések, egy villogó kurzorral: naplemente az óceánnál, óváros, oroszlán, pékség, aztán egy valódi óra a csetben, az új feladatok, végül az éjszakai város. Lassabb feliratok. Fájlok: `reklamfilm/varos_reklam3_hu.mp4`, `_es.mp4`. 0 €, saját hang.
**KÉSŐBB (Sándor: „nem most, hanem majd valamikor”):** elmagyarázni neki, mit jelent az alábbi lista minden pontja.

### 2026-12-26 hajnal – 1231a: a 12 kép hibái, ülőhelyek, páholyok, igazi boltok, földek, három város, új film, minden tantárgyhoz terv (KÉSZ, Sándor még nem nézte meg)
**A város (HU + ES egyszerre):**
- KÉSZ 2026-12-26: OROSZLÁN harmadszorra, teljesen új modell: arc, sörény, mancs, karom, bajusz; lépked, nem csúszik oldalra; a sziklák is igaziak.
- KÉSZ 2026-12-26: PINGVIN (császárpingvin narancssárga fülfolttal, szárnnyal, szemmel), PÁVA (igazi legyező, minden toll végén „szem”), TEKNŐS (pikkelyes láb, karom), TEVE (természetes púpok) is új modellt kapott. A pingvin és a teknős a természettudományi múzeumban is az új.
- KÉSZ 2026-12-26: LEÜLÉS. Azért nem lehetett, mert nem volt megírva (nem szándékos volt). Most minden széken, fotelban, kanapén, padon ülni lehet: színház, mozi, otthon, főtér, part, park. Koppints az ülésre vagy a 🪑 gombra. A padon ülve a „📚 Tanulok itt a padon” gombbal ott helyben indul az óra, nem küld épületbe.
- KÉSZ 2026-12-26: SZÍNHÁZ: hátul 5 páholy (középen díszpáholy koronával), két lépcső vezet fel („Páholyok ↑ / Palcos ↑”).
- KÉSZ 2026-12-26: SZÖKŐKÚT igazi vízsugárral; VULKÁN igazi lávával (nem pöttyök); a DINOSZAURUSZ szebb múzeumi tartót kapott.
- KÉSZ 2026-12-26: ZÖLDSÉGES RÉSZLEG: kétszintes pult, ládák, mérleg, csempés padló, minden árunál név és ár (érmében). Pékség: szabályos sorok, minden péksütinél név és ár. Márkanév, logó sehol.
- KÉSZ 2026-12-26: SZÁNTÓFÖLDEK: az út nem megy át rajtuk; narancs- és olajfák, szőlősorok, nyáron szalmabálák, napraforgó.
- KÉSZ 2026-12-26: PART: kőszegély a homok szélén, lábnyomok, kagylók, kavicsok, részletes napernyők; az emberek fürdőruhában ülnek a nyugágyon.
- KÉSZ 2026-12-26: NAPLEMENTE Sándor háttérképe alapján: egyes estéken mély narancs-bronz felhők, aranyút a sötét vízen; máskor halványabb vagy tiszta. Naponta és évszakonként más.
- KÉSZ 2026-12-26: HŐMÉRSÉKLET: egy valódi dél-spanyol tengerparti város havi átlagaiból (AEMET, 1981–2010), nappal-éjszaka görbével (december 9–18 °C, július 21–31 °C). A város nevét nem írjuk ki.
- KÉSZ 2026-12-26: HÁROM VÁROS: Primavera (ahol a gyerek él), Luminaria, és Academia, az egyetemi főváros (a legnagyobb). A reptéri tábla: Primavera 12, Luminaria 10, Academia 13 km. A két új város messziről látszik (utcák, házak, este fények, egyetem kupolával és óratoronnyal), de BEMENNI MÉG NEM LEHET, a térképen „hamarosan” szerepel.
  - KÉSZ 2026-12-26: Sándor: a nevek egyelőre maradnak (később még gondolkodunk rajta). Egy helyen cserélhető: static/varos/uj/varos3d.js, `V.VAROSNEV`.
  - NYITOTT: Luminaria és Academia bejárhatóvá tétele (épületek, tanórák, buszjárat). Nagy munka, külön kör.
- KÉSZ 2026-12-26: LECKE UTÁN új ablak: dicséret, mai csillagok, egy gombbal jön a következő lecke; három lecke után pihenőt ajánl. Nincs benne sorozat-kényszer vagy fenyegetés. Az 1–2. osztályosok egyszerű módjában három nagy képpel jön, és fel is olvassa.
**Tanítás:**
- KÉSZ 2026-12-26: MINDEN VÁLASZTHATÓ TANTÁRGY MINDEN TÉMAKÖRÉHEZ VAN ÓRATERV, mindkét oldalon: géppel ellenőrizve 1108 témakör (a nyelvek külön számolva), terv nélkül 0. Most készült el: Testnevelés 1–8. (HU) és Educación Física 1–6. (ES). Ellenőrző: `python eszkozok/oraterv/terv_lefed.py`. A tényeket én írtam, független ellenőrzés NEM volt.
- KÉSZ 2026-12-26: FELADATKÉPEK PROFIN: emberalak (guggolás), igazi paradicsomnövény (virág–termés nem keveredik), Föld és vulkán metszete, sejt, szív és erek, szoba a labdás-dobozos feladathoz. Nevük: `testresz`, `elolj`, `foldszerk`, `sejt`, `verkor`, `viragresz`, `olvasdtedd`, `hovatedd`. HU és ES.
- VÁLASZ Sándor kérdésére: a képeken látott feladatok a meglévő 188 feladat voltak (a „210” rossz szám volt), azokat néztem át egyenként; nem újak.
**Ellenőrizve géppel (1231a):** 31 hely mindent megnyomva HU 1., 4. és ES 3., 6. osztállyal: 0 hiba; 30 ajtó jó; repülős bevezető végig taxival (HU) és busszal (ES): 0 hiba; állatkert 15 perc gyorsítva: nem mennek át egymáson; a tömörített csomag betölt gépen és telefonnézetben. VALÓDI telefonon nem próbáltam. A csomag 3,42 MB (eddig 3,30), az állatkert külön letöltése 2,3 MB (eddig 1,6).
**Cloudflare e-mail (SSL):** most semmi baj. NYITOTT, Sándor teendője (2 perc): dash.cloudflare.com → tutoriacademia.com → SSL/TLS → Configure → **Full** (sima, nem „Strict”) → Save. Utána megnézni, hogy a tutoriacademia.com betölt.
**Reklámfilm 4. („Kérdezz bátran”, javított változat, HU + ES, kb. 63 mp):** új oroszlán, új naplemente, igazi szökőkút, szabályos pékség, teljesen látszó feladatképek. ÚJ RÉSZ: „Egy város, ahol közlekedni, vásárolni, felfedezni és tanulni lehet.” A végén: TutorIAcademia, AI-tanár gyerekeknek, tutoriacademia.com. Fájlok: `reklamfilm/varos_reklam4_hu.mp4`, `_es.mp4`. 0 €, saját hang.

### 2026-12-26 késő este – 1231e (Sándor 18:09-es kérése: teendőlista átnézése + városhibák; KÉSZ, Sándor még nem nézte meg; HU + ES)
- [x] Repülő belseje: a csomagtartók mögött zárt a fal, nem látszik ki a táj
- [x] 236 lámpa a parkok és ösvények sétányain (eddig éjjel sötét volt, a régi gömblámpák nem adtak fényt a földre)
- [x] 208 facsésze (kőkeretes, földes négyzet) a járdán álló pálmák alatt
- [x] a sétányra, járdára belógó pálmák eltávolítva
- [x] Szupermarket: a vásárló kikerüli a mérleget
- [x] Feladat-próba „suruseg” (csak HU): új kép – mérleg, üvegpohár, a kocka felülről esik a vízbe, úszik vagy elmerül
- [x] Feladat-próba „sebesseg” (csak HU): a repülő kifutóról felszáll, repül, leszáll
- [ ] DÖNTÉSRE VÁR: „Tanítsd meg te!” (a gyerek magyaráz a boltosnak) és az ingyenes szintfelmérő – amíg Sándor nem dönt, nem készül. A 4. ötlet elvetve; a heti szülői jelentés már megvan (napi/heti/havi beállítás).

### 2026-12-26 este – 1231d (Sándor 16:03-as kérései telefonról; KÉSZ, Sándor még nem nézte meg; HU + ES)
- KÉSZ 2026-12-26: ARCOK AZ ALAPOKTÓL: valódi emberi arányok (a régi, felnagyított szem és torz orr kikerült), valódi bőrkép (MakeHuman, CC0 = szabadon használható), szálanként rajzolt szemöldök, borosta, idős bőr. Fájlok: arc_adat.js, ember_adat.js, ember.js; készítő: eszkozok/varos_teszt/modell/ember2.
- KÉSZ 2026-12-26: REPTÉRI RAKODÓ újra: poggyászvonat (vontató sofőrrel, öt nyitott kocsi) áll a szalag mellett; a rakodó két kézzel leveszi a bőröndöt a KOCSIRÓL, átfordul, a szalagra teszi; a vonat egy hellyel előrébb gurul. A görgősasztal és a doboz kikerült.
- KÉSZ 2026-12-26: EMBEREK REAKCIÓI a grillezőknél: a szakács hátraszól, ha kész a hús; a többiek nevetnek, esznek, isznak; ha a gyerek odamegy, köszönnek neki.
- KÉSZ 2026-12-26: UTCÁK: repedés, foltozás, aknafedél, víznyelő, kukák, szelektív sziget, kerékpártároló biciklikkel, postaláda, virágos dézsák (utcakep.js).
- KÉSZ 2026-12-26: MANDULAFENYŐ: valódi tűbojtok, ernyő alakú korona; a távoli fák képe is frissült.
- KÉSZ 2026-12-26: TANÁR SAJÁT SZÁMÍTÁSAI: a program minden válaszban utánaszámol annak, amit a tanár leír (művelet, tört, mértékváltás, százalék, HU + ES); hibánál a tanár újraírja, mielőtt a gyerek látná. Eddig a „7 · 8 = 54” és a „3 m = 30 cm” átcsúszott. 78 próba + 3921 valódi szöveg: 0 téves riasztás. Valódi beszélgetésben még NINCS kipróbálva (fizetős).
- KÉSZ 2026-12-26: két hiba a saját anyagban: Matematika 4. óraterv („76 - 38 = 76 - 30 = 46” helytelen egyenlőséglánc), Ohm-feladat (a kiírt U és R nem változhat kérdés közben).
- [x] Megnézni: a bevezetőben a repülő belsejében a plafon szélénél, bal felül kilátszik a táj (900 × 560-as ablakban látszott). – KÉSZ 2026-12-26
- [ ] A reklámfilm (5.) még a régi arcokkal készült: az új arcokkal újra kell venni.
- [ ] ÖTLETEK Sándornak (12-26, dönteni kell): 1. heti szülői üzenet: mit tanult, mi megy, mi nem, egy 5 perces közös feladat; 2. „tanítsd meg te” – a gyerek magyarázza el egy városlakónak; 3. dolgozat előtti gyakorló a megadott témából; 4. ismétlés okosan: a régi hibák pár nap múlva visszajönnek egy városi feladatban; 5. ingyenes szintfelmérő a kezdőlapon, regisztráció előtt (adatmentés nélkül).

### 2026-12-26 délután – 1231c (Sándor kérései telefonról; KÉSZ, Sándor még nem nézte meg; HU + ES)
- KÉSZ 2026-12-26: KARÁCSONYI DÍSZEK maguktól: december 1-jén megjelennek, január 6-án még látszanak, január 7-én eltűnnek, minden évben. Hat dátummal kipróbálva. Az óvárosban egész évben marad sima, meleg fehér hangulatfény.
- KÉSZ 2026-12-26: GRILLEZŐK: teraszok a házak közelében (12–16 és 18–22:30 óra között): pergola, hosszú asztal, ülő emberek, téglagrill, füst, esti fény.
- KÉSZ 2026-12-26: PÉKSÉG FURGONJA: a szállító teli ládával megy be, üres ládával jön vissza.
- KÉSZ 2026-12-26: REPTÉRI RAKODÓ: a következő bőrönd görgősasztalon érkezik, nem repül.
- KÉSZ 2026-12-26: BICIKLISEK (új; eddig nem járt senki a kerékpárúton): részletes kerékpár, sisakos, pedálozó emberek; a saját irányukban mennek, a gyalogosnak megállnak, álláskor letámaszkodnak.
- KÉSZ 2026-12-26: ARCOK: lágyabb orr, szempillavonal, nyugodtabb gyerekszem, teltebb gyerekarc, a kislány haja keretezi az arcát.
- KÉSZ 2026-12-26: TANÁR: egyértelmű számolási feladatnál a program előre kiszámolja, jó-e a gyerek válasza, és ezt megmondja a tanárnak; ha a tanár mégis jó választ javítana ki, a program ezt észreveszi. 47 próba, 0 hiba. Valódi beszélgetéssel még NINCS kipróbálva (fizetős, csak Sándor engedélyével).
- [ ] Csak ott segít a tanárnak, ahol a feladat egyértelműen kiszámolható (matek). Szöveges feladatnál és más tantárgynál továbbra is a tanár dönt.
- [ ] Autók további részletei (Sándor említette 12-26; ebben a körben nem készült).

### 2026-12-26 délelőtt (Sándor telefonról írt)
- KÉSZ 2026-12-26 délben: NAPLEMENTE SÁNDOR MINTAKÉPE SZERINT (változat: 1231b; HU + ES városban és az 5. filmben): türkizkék ég, narancs látóhatár, szétszórt felhők, aranyló nap, kék tenger, a homokra kifutó fehér hab, vörösesbarna homok. Naponta más. Az alábbi „szelídebb” változatot ez váltja le.
- Égtájak (Sándor kérdése, 12-26): a szigeten észak van felül a térképen, a nap keleten (jobbra) kel, nyugaton (balra, az óceán felett) nyugszik; mindegyik városban ugyanígy. Ellenőrizve, nem kell változtatni.
- KÉSZ 2026-12-26: NAPLEMENTE SZELÍDEBB a városban és a filmben: a tenger kékesszürke marad, csak a nap alatti sáv csillog aranyban.
- KÉSZ 2026-12-26: 5. REKLÁMFILM: új rész „Évfolyamonként, leckéről leckére.” / „Curso a curso, lección a lección.”, valódi 4. osztályos matek témakörökkel, sorban kipipálva.
- ELLENŐRIZVE 2026-12-26: a letöltött kerettantervek (hu_kerettanterv_*, es_kerettanterv) fájljai 2026 augusztusa óta VÁLTOZATLANOK, nincs mit visszaállítani. Az óraterv (oratervek/) KÜLÖN mappa: a tanár jegyzete egy-egy meglévő témakörhöz, a témakörök neve és sorrendje a tantervből jön. A chat-ablakban is ez a jegyzet segíti a tanárt. A főoldalra utoljára 12-23-án ment feltöltés, az azóta készült tervek ott még nincsenek fent.
- INTERAKTÍV FELADATOK PONTOS SZÁMA: 188 féle (12-26-án megszámolva).
- ÚJ: `feltolt_proba.bat`: dupla kattintás = feltöltés a próbára (parancsok beírása nélkül).

### 2026-12-26 éjjel – 1232a (Sándor 20:27-es, 20:34-es és 21:21-es kérése; KÉSZ 2026-12-26, Sándor még nem nézte meg; HU + ES, ahol nincs más írva)
- [x] KÉSZ Buszmegálló neve: nem „Otthon”, hanem igazi utcanév (Virág / Olajfa / Nap utca; ES: Calle de las Flores / del Olivo / del Sol)
- [x] KÉSZ Teraszok, éttermek, kávézó, reptéri büfé, grillezők: megemelik a poharat, isznak, villával esznek, beszélgetnek, lazán ülnek
- [x] KÉSZ Pálmák valódi, repedezett kéreggel; virágok levelenként, szirmonként
- [x] KÉSZ Homokra lépés: a víztől 2 méterre megáll, lábnyomok maradnak; „🌴 Vissza a sétányra” gomb
- [x] KÉSZ Vásárlás minden boltban: pénz kézből kézbe, zacskó, hátizsák le–nyit–berak–vissza; helyben evésnél tálca, asztal, evés
- [x] KÉSZ Ruhabolt: a kép színe = a név színe
- [x] KÉSZ Csúszda: létra, leülés, valódi csúszás; az üres hinta áll
- [x] KÉSZ Elsőbbségadás: tábla + az aszfalton EGY nagy háromszög (12 helyen)
- [x] KÉSZ Érkezés: talp a lépcsőfokon, bőrönd emelése a szalagról, fogantyú kihúzása, taxinál a szülő adja oda, előre járó emberek; este érkezve este marad végig
- [x] KÉSZ Napozóágyon ülők lábfeje a homokon van (eddig belesüllyedt); a homokozóban ülő gyerekek félig el voltak süllyedve
- [x] KÉSZ Uszoda: igazi, gyorsúszó emberek (eddig hasáb volt egy karral)
- [x] KÉSZ Evésnél egy tányér a gyerek széke alatt, a padlón jelent meg
- [x] KÉSZ „suruseg” (csak HU): fotószerű mérleg, pohár, 9 anyag; betűk magyarázata (m, V, ρ), lépések; a végeredményt a súgó csak két hiba után mutatja
- [x] KÉSZ „sebesseg” (csak HU): a város 3D-s járművei, futó, úszó, teknős, repülő igazi háttérrel, mozgó lábbal-karral; betűk magyarázata (s, t, v), lépések
- Eszközök: eszkozok/varos_teszt/ → suru.py (Blender, ingyen), matrica.py, matrica2.py, hatter.py, hatter2.py, osszerak.py (feladatképek), kereg.py, novenykep.py (kéreg, virág), vas.py, bevkep.py, szalag.py, ev.py (fotós ellenőrzők)

### 2026-12-27 hajnalban – 1232b (Sándor 12-26 23:05-ös kérése, 10 képpel; KÉSZ 2026-12-27, Sándor még nem nézte meg; HU + ES)
- [x] KÉSZ Kamera minden belső térben: nem megy falba és bútorba, a gyerek mindig látszik; 31 terem körbeforgatva, gépen és telefonon
- [x] KÉSZ Boltajtó: mindenhol a saját belső látszik a nyitott ajtóban (ajto_kep.js); pékség: igazi téglakemence
- [x] KÉSZ Vásárlás: zöld „🧺 Vásárlás / Comprar” tábla az eladó fölött és „Vásárolok” gomb lent; a gyerek nem mehet a pult mögé; a pénzt a pultra teszi, az eladó felveszi; egyetlen füles papírzacskó, a kezében viszi haza; nem integet a semminek
- [x] KÉSZ Bevezető: „Kivel utazol” keret nélkül; kijárat a nyitott ajtó közepén; taxiba ülés és kiszállás megmutatva; oszlop a taxi ablakai között; hazaérkezéskor mindketten bemennek, és csak bent jön a „lefekszel?” kérdés
- [x] KÉSZ Zebra: a várók helyet választanak és állnak, átkeléskor jobbra tartanak
- [x] KÉSZ „sebesseg” (csak HU): a teknős lép, nem csúszik; az állatkerti teknős is lép
- [x] KÉSZ A nap rejtélye: minden nap más tantárgy, évfolyam szerint (HU 1–8.: 13 terület, ES 1–6.: 9 terület), 21 eset. Összesen 7500 különböző feladat a HU, 6100 az ES oldalon; ebből kb. 1600 (HU) és 1200 (ES) nem számolós. Nem a leckékből másolt; a két oldal külön készült. Szerveren semmit nem tárol, a böngészőben jegyzi meg, mi volt már
- [x] KÉSZ Automata hibakereső (eszkozok/varos_teszt/hibakereso.py): amit talált és javítva: az állatkertben be lehetett sétálni a hátsó kifutókba (tigris, medve); a gyerek belesüllyedt a zeneiskola, a templom, a mozi és az erőmű emelvényébe; erőműben két ember 16 cm-t süllyedt; állatkerti sétálók a virágágyásból indultak; bokor nőtt át egy padon
- [x] KÉSZ Reklámfilm (reklamfilm/varos_reklam5_hu.mp4, _es.mp4) átnézve: a felsorolt hibák egyike sincs benne (nincs benne fizetés, taxi, forgó kamera); új felvétel nem kell. A gyerekarcok benne még a korábbiak
- [ ] A hibakeresőket (hibakereso.py, utcakereso.py) minden kiadás előtt futtatni (Claude)
- [x] KÉSZ 2026-12-27: a rejtély kis tábláinak bővítése (rajz, ének, angol)

### 2026-12-27 éjjel – 1232c (Sándor 01:10-es kérése: mind a négy fejlesztés; KÉSZ 2026-12-27, Sándor még nem nézte meg; HU + ES)
- [x] KÉSZ Automata hibakereső az utcára (eszkozok/varos_teszt/utcakereso.py: emberek, járművek; lebeg.py: kihelyezett tárgyak). Javítva: csoportban, zebránál és ajtóknál egymásba lógó emberek (egy mérésben 254 mp átfedésből 17 mp lett); ajtón egyszerre egy ember lép ki; az autójához sétáló ember nem lebeg az úttest fölött; három ösvény házon, illetve bódén ment át, ezek kikerültek
- [x] KÉSZ Padra üléskor a gyerek leveszi a hátizsákját, és maga mellé teszi (eddig átlógott a támlán)
- [x] KÉSZ A nap rejtélye: minden táblázat soronként átnézve; kétértelmű vagy pontatlan elemek javítva (kb. 25), a számolósak újraszámolva: 56 000 próba, 0 hiba (rejt3.js)
- [x] KÉSZ Több rejtélykérdés: rajz, ének, felsős angol (HU 7–8., ES 5–6.). Nem számolós kérdésből most 1325 (HU) és 968 (ES) külön kérdés van a táblákban
- [x] KÉSZ Új reklámfilm: reklamfilm/varos_reklam6_hu.mp4 és _es.mp4 (71 mp, 1080×1350): új gyerekarcok, új „nyomozni” rész a rejtély valódi ablakával; saját hang, költség nélkül
- [ ] Marad: néhány ember egy pillanatra még összeérhet nagy tömegben

### 2026-12-27 délután – 1232d (Sándor 15:29-es és 15:56-os kérése; KÉSZ 2026-12-27, Sándor még nem nézte meg; HU + ES)
- [x] KÉSZ Leülés és felállás mindenhol új mozdulattal: odalép, megfordul, a talpa a földön marad, úgy ül le; felálláskor előbb talpra áll, aztán lép el (szék, kanapé, mozi, színház, könyvtár, padok, terasz, busz, hinta, evés otthon). Mérve: a talp 0 cm-t csúszik
- [x] KÉSZ Taxi: a kocsinak mindkét hátsó ajtaja nyílik; a gyerek a járda felől, a szülő a túloldalon száll be és ki, senki sem csúszik végig az ülésen
- [x] KÉSZ Reptéri rakodó: a kocsi és a szalag között áll, a lába nem lóg a szalagba, két oldalról fogja a bőröndöt; a letett bőrönd ott marad, ahol elengedte
- [x] KÉSZ Bőrönd húzókája: a két rúd a bőrönd hátlapjának szélénél, foglalatból jön ki, és mindig a kézig ér
- [x] KÉSZ A járókelők kikerülik a szülőt és a húzott bőröndöt (mérés: 2400 elhaladásból 1762 helyett 44-szer érnek hozzá)
- [x] KÉSZ Hazaérkezés: a kapu zárva van, és csak akkor nyílik, amikor odaérnek; a nyitva felejtett ajtó magától becsukódik; kiszállás után rögtön hazafelé néznek
- [x] KÉSZ Színház fekete csíkja: a falburkolat átfutott az ajtónyíláson; minden épületben javítva (32 terem lefényképezve nyitott ajtóval)
- [x] KÉSZ Épületek előtt hol fű, hol kő: a kövezet eltűnt, ha a 150 méteres darabjának a közepe a kamera mögé került; javítva az egész városban
- [x] KÉSZ Zebra: a várók állnak, nem topognak (várás közben 112 cm helyett 40 cm mozgás)
- [x] KÉSZ Tenger: valódi hullámsorok a part felé, szebb naplementés víz; a lófarkas kislány tarkóján is van haj; a könyvet tartó ujjak nem lógnak át a lapon
- [x] KÉSZ Új reklámfilm a szebb hullámokkal: reklamfilm/varos_reklam7_hu.mp4 és _es.mp4
- [x] KÉSZ Cloudflare SSL „Full” beállítva (Sándor, 2026-12-27), a fő oldal betölt
- [ ] OpenAI ZDR: az űrlapot Sándor ELKÜLDTE 2026-12-27 (openai.com, Business kapcsolat űrlap); VÁLASZRA VÁRUNK (info@tutoriacademia.com, a spam mappát is nézni). Ha elutasítják: jogi/openai_zdr_kerelem.txt eleje (tartalékterv). Amíg nincs meg, új család ne jöjjön
- [x] KÉSZ 2026-12-27 (Becenév lett): DÖNTÉS (Sándor): a mezőnél most „Keresztnév vagy becenév” / „Nombre de pila o apodo” áll, tehát a szülő igazi keresztnevet is beírhat, és a tanár ezt az életkorral és az osztállyal együtt elküldi az OpenAI-nak. Legyen csak „Becenév” / „Apodo” (HU + ES, az adatvédelmi tájékoztatóban is), és/vagy a nevet ne küldjük el, csak a mi oldalunk tegye be a válaszba? (a tanár kódját érinti, csak OK után)

### 2026-12-27 este – 1232e (Sándor 19:34-es kérése: „csináld a várost”; KÉSZ 2026-12-27, Sándor még nem nézte meg; HU + ES)
- [x] ⏸️ TANÍTÁS: szünet az OpenAI válaszáig (Sándor döntése 12-27, mert lehet, hogy más szolgáltató lesz a tanár). A tanár kódjához addig nem nyúlunk.
- [x] Gyerek neve: a mező „Becenév” / „Apodo”, alatta: ne a teljes nevet írják be; adatvédelmi oldal, DPIA, nyilvántartás frissítve – KÉSZ 2026-12-27
- [x] Autók: öt fajta (új: városi kisautó, szedán), átlátszó ablak mögött ülések, kormány, menet közben sofőr; új lámpák, hűtőrács, rendszám, ablaktörlő, tükör, kerekek – KÉSZ 2026-12-27
- [x] Utcák: 12-féle bolt a belvárosi házak földszintjén, névvel, igazi áruval a kirakatban, este világítanak; 8 kávézó asztalokkal; 42 óvárosi cégér; bútor és növény az erkélyeken – KÉSZ 2026-12-27. Ezekbe a boltokba még nem lehet bemenni.
- [x] Állatkert: új hátsó rész 14 új fajjal (18 → 32): jegesmedve, óriáspanda, leopárd (fekete párduc is), farkas, gímszarvas, bölény, gorilla, láma, kapibara, fóka, vörös róka, koala, ara, tukán; táblák, tudnivaló és kérdés magyarul és spanyolul – KÉSZ 2026-12-27
- [x] Fagyi: a megvett fagyit a legközelebbi szabad padon eszi meg, tölcsérrel a kezében, a gombócok fogynak (csónakpadon is) – KÉSZ 2026-12-27
- Tesztek: minden épület bejárva HU és ES oldalon hiba nélkül, 30 ajtó, taxis és buszos érkezés, telefonnézet; az állatkertben sehol nem lép be tárgyba.
- [ ] KÉSŐBB: a kirakatos kis boltokba be lehessen menni (ha Sándor kéri)
- [ ] KÉSŐBB: további állatfajok (cél 60–80, most 32)

### 2026-12-27 éjjel – 1232f (Sándor 22:10-es hibalistája, 15 képpel; KÉSZ 2026-12-27, Sándor még nem nézte meg; HU + ES)
- [x] KÉSZ (12-27) Az utcai robot új hibát talált: aki ajtón lépett ki, a földből „emelkedett ki” (Vár, Múzeum) vagy 40 cm-t lebegett (Kisbolt), a Vár lépcsőjén pedig 20 cm-rel a kő fölött járt. Javítva.
- [ ] Ellenőrizendő (később): az Állatkert belsejében a robot 69 kis helyen (kb. 25 cm-es kocka) jelez tárgyon átmenést; nincs még megnézve, hogy valódi-e.
- [ ] Indulás előtt (12-27, Sándor kérdése az AI-ellenességről): a reklám elején ne az „AI” legyen, hanem hogy a gyerek érti az anyagot és a szülő látja; azt, hogy AI tanít, mindig nyíltan írjuk ki; az első 5–10 család mondja meg, fizetnének-e.
- [x] Repülő: leszálláskor sötét a kabin, csak a lépcsőnél kapcsolják fel; piros/zöld szárnyfény, fehér villanók, piros forgófény, leszállófények
- [x] Taxi és kocsi be-/kiszállás: a küszöb fölött emeli át a lábát, a kocsi a szegélytől rendes távolságra áll meg, a járdára fellép; a szülő a bőröndöt megemeli a szegélynél
- [x] Járókelők az ajtón mennek be és jönnek ki (eddig a fal előtt eltűntek); a gyerek otthonába idegen nem megy
- [x] Kutya: új, mozgó családi kutya (odafut, csóválja a farkát, szaglászik, lefekszik); az utcai kutyák pórázon, igazi lábbal járnak, a zebrán sem tűnnek el
- [x] Hazaérkezés: kabát a fogasra (ha hideg van), táska le, leül a padra, cipő le, papucs; a „Tovább” gombbal átugorható
- [x] „Az egész sziget”: azonnal ott van a kép, este is látszik, névvel jelölve a repülőtér és a városok
- [x] Sofőr: arc, haj, fül, nyak, biztonsági öv, férfi és nő; este is látszik
- [x] Emberek este: az arcok és ruhák nem feketék; simább fordulás
- [x] Fa, pálma, lámpaoszlop: a gyerek és a járókelők kikerülik, a kamera nem áll mögéjük (mérés: 0 átmenés)
- [x] Szupermarket és Óriáskosár: az üveg mögött valódi bolt; villogó pöttyök javítva; hátul raktár, rámpa, teherautó, raktáros; este világító táblák
- [x] Kisfurgon csak a pékségnél pakol, zárás után csukott ajtóval; a Kisbolt furgonja csukva áll
- [x] Kirakatok (12 bolt) újrarajzolva, este megvilágítva; Játékbolt új játékokkal
- [x] Állatkert kapuja: kétszárnyú vaskapu, nyitáskor kitárva, záráskor becsukva
- [x] Strandbódék: nádtető, csempés pult, árus, valódi kínálat, füzérfény; záráskor redőny (10–22 óra)
- [x] Kerítés minden családi háznál, a sarokházaknál oldalt és hátul is
- [x] Piros lámpánál nem rángatózik; a padot megkerüli; fagyi után a padnál marad
- [x] Vár: 9–21 óráig van nyitva; három új terem (lovagterem, várkonyha, toronyszoba), 9 tudnivalóval; várjegy 2 érme, egész napra (app.py: varjegy)
- [x] Ellenőrző robot bővítve: robot_fak.py, robot_zebra_pad.py, robot_ajto.py (az eddigi robot ezeket a hibákat nem kereste)
- [x] Kérdés: az admin oldalon csak a saját családja látszik → a kód minden családot listáz; valószínűleg a próba külön adatbázisa miatt; Sándor a tutoriacademia.com/admin oldalon ellenőrzi – [ ] VÁLASZRA VÁR
- [ ] KÉSŐBB: a járókelők lábán, kezén további finomítás; a kirakatos kis boltokba be lehessen menni

### 2026-12-28 éjjel – 1232g (Sándor 12-27 23:57-es listája; KÉSZ 2026-12-28, Sándor még nem nézte meg; HU + ES)
- [x] Kutya: perro de agua español (barna, göndör, gyapjas bunda), új test, ülés és fekvés; fekvéskor nem süllyed a lába a padlóba
- [x] 12 kis bolt (virág, könyv, játék, zöldség, cipő, optika, papír, lakásdísz, kávézó, fodrász, kerékpár, hangszer): 5 méter mély, berendezett belső tér, nyitott bejárat; oldalról és este is helyes (boltbelso.js)
- [x] Poggyászszalag: egybefüggő, a kanyarban sincs lyuk; a gumilapok a bőröndökkel együtt haladnak
- [x] Bőrönd levétele: a szülő akkor nyúl érte, amikor odaért hozzá, két kézzel leemeli, leteszi; nem áll más utas helyére
- [x] „Ha kijön a szalagon, KATTINTS RÁ!” + ugráló „👆 Kattints rá!” jel a saját bőrönd fölött (ES: „¡Haz clic aquí!”)
- [x] Taxi: a gyerek kinyitja az ajtót, fellép, beül, behúzza; a hátsó taxi messzebb áll, a szülő a sofőr után megy, nem megy át semmin
- [x] „Az egész sziget”: húzható (egér, ujj), görgő / két ujj nagyít, jobb egérgomb vagy gomb forgat; egy névre koppintva odavisz
- [x] Táblák, jelzőlámpák oszlopa, kukák és más kis tárgyak: a gyerek és a járókelők kikerülik (robot: gyerek 0 átmenés)
- [x] Szabály: „fordított világklasszis” (Gábor – RGX): előbb a legjobb szakértők módszere, utána a munka – MINDIG
- [ ] KÉSŐBB: a 12 kis boltba be is lehessen menni; eladó és vevő a boltban; nyitvatartás szerint csukott ajtó

- [ ] ÖTLET (Sándor, 12-28, Facebook-videó): történelmi videóknál előbb felülnézeti terv (ki merre megy, hol áll meg a kamera), utána AI-videó (pl. Seedance a Higgsfielden). A terv ingyen, a videó fizetős → előtte ár és Sándor OK-ja

#### 🧠 ÚJ TANÁR PRÓBÁJA – Claude Haiku 5.5 az Amazon Bedrockon (Sándor 12-28 00:28: „próbáljuk ki holnap”)
- [x] 1. KÉSZ 2026-12-28: AWS-fiók, Free plan, 100 $ keret látszik, 2027-06-28-ig (további max. 100 $ szolgáltatások kipróbálásával)
      12-28: info@tutoriacademia.com, „advanced” regisztráció (itt választható az EU; bankkártya kell, kb. 1 $ zárolás), Free plan. ‼️ A Free fiók 6 hónap után (kb. 2027-06-28), vagy ha elfogy a keret, magától bezár → 2027. június elején Sándort figyelmeztetni
- [x] 1b. KÉSZ 2026-12-28: kétlépcsős belépés (Google Hitelesítő, „sandor-telefon”)
- [x] 1c. KÉSZ 2026-12-28: bankkártya ellenőrizve, alapértelmezett
- [x] 2. KÉSZ 2026-12-28: a „mire használod” űrlap beküldve (gyerekek használják, EU régió, szülői fiók)
- [ ] 3. Régió: Europe (Frankfurt) megvan; a kódban csak az EU-s (nem Global) változat használható; adatmegőrzés „none” még ellenőrizendő
- [ ] 4. Egyetlen apró próbahívás (Playground): 12-28 14:26 „account is currently being verified”, legfeljebb kb. 2 óra; 16:30 körül újra. Ha akkor sem megy: levél az aws-verification@amazon.com címre. Utána megnézni, az ingyen keretből vonta-e le
      12-28 16:27 (Sándor): még mindig ugyanaz az üzenet. Új fióknál ez 1–2 nap vagy több is lehet. Holnap (12-29) délelőtt újra Run; ha délután sem megy, ingyenes ügyfélszolgálati megkeresés (Support → Account and billing), Claude megírja angolul
      12-28 21:13 (Sándor): még mindig nem megy, a spamben sincs levél
- [ ] 4b. TANÁRTESZT (Sándor 12-28 kérte): python tanar_teszt.py mindkét tanárral, magyar és spanyol, ugyanazok az órák, hibák száma egymás mellett. Harmadik versenyző is: egy olcsó másik a Bedrockról, pl. Mistral (előtte ár és EU-s futás ellenőrzése). A magyar a döntő: a Haiku oldala a magyart nem sorolja fel név szerint
- [ ] 5. Átkötő az app.py-ban, kapcsolóval, CSAK a próba ágon; ugyanazok a kérdések mindkét tanárnak (tanar_teszt.py); futás előtt ár és Sándor OK-ja
- [ ] 6. A beszédfelismerés most OpenAI-n fut: ehhez külön megoldás kell
- [ ] Amíg nincs megoldva az adatmegőrzés (OpenAI ZDR vagy ez), új külső család nem jöhet

### 2026-12-28 délelőtt – 1232h (KÉSZ 2026-12-28, Sándor még nem nézte meg; HU + ES)
- [x] Szupermarket belül: 26×20 m helyett 58×48 m (kb. ötszörös terület); 9 polcsor két tömbben, 16 számozott folyosó, 9 pénztár, 4 önkiszolgáló, 12 zöldséges sziget, pékség, húspult, halpult, hosszú tejes és fagyasztós fal, ruha, játék
- [x] Óriáskosár belül: 42×30 m helyett 76×58 m, 12 polcsor, elektronika, ruha, játék
- [x] Kívülről az üveg mögött a polcok végig látszanak a hátfalig (eddig csak egy sor volt)
- [x] Új modul: static/varos/uj/nagybolt.js (közel részletes polc, távol lefényképezett polc; ezért nem lassabb)
- [ ] KÉSŐBB: bevásárlókocsit tolni, több vevő

### 2026-12-28 délután – 1232i (KÉSZ 2026-12-28, Sándor még nem nézte meg; HU + ES)
- [x] Sziget nézet: kicsinyítéskor a sziget mindig látszik (nem kék kép); messziről az egész sziget középre kerül
- [x] Villogó színek: a két áruház teteje (két lap egy síkban volt), sok kis doboz, egy lakóház terasza (77 ház); a kis boltok belseje új módszerrel rajzolódik, ezért nem villog. Új kereső: eszkozok/varos_teszt/villog.py (3 mm-rel odébb ugyanaz a kép)
- [x] Reptér: bőrönd levétele a szalagról: odanyúl, magához húzza, leveszi, leteszi, egyenesen húzza ki a fogantyút
- [x] Taxi: látszanak az utasok; a nagyi egyből a járdára teszi a bőröndöt, ott húzza ki a fogót, a gyereket megkerüli; a bőrönd nem ér a lábba (busz is)
- [x] Kutya: új arányok, erősebb láb és mellkas, nagyobb fej, hosszú fül, fehér szügy és mancs
- [x] Tetőcsomagok az autókon: minden kocsitípuson a valódi tetőn állnak. Más lebegő dolgok is javítva: 42 ház teraszán a napágy (nem volt lába), házi lámpák, függő táblák rúdjai, kerékpárbolt gumijai
- [x] Szupermarket és Óriáskosár új elrendezése: virág, zöldség, női / férfi / gyerek / baba ruha, cipő, próbafülke, játék, könyv, otthon, elektronika (tévé, laptop, telefon, hűtő, mosógép, kisgép), pékség, fagyasztott szigetek, fagylalt, sajt-, hús- és halpult, tele tejes fal. Távolról is térbeli minden áru
- [x] Vevők: 16 különböző külsejű ember, bevásárlókocsival járnak, megállnak, levesznek valamit; kikerülik egymást és a gyereket. A gyerek sem megy át senkin (minden belső térben)
- [x] Mind a 12 kis bolt belseje részletesebb; eladó a pultnál, időnként 1–2 vevő
- [x] Új modulok: static/varos/uj/reszlegek.js, static/varos/uj/boltelet.js
- [ ] KÉSŐBB: a gyerek is tolhasson bevásárlókocsit; a kis boltokba be is lehessen menni

### 2026-12-29 – 1232m (KÉSZ 2026-12-29, Sándor még nem nézte meg; HU + ES)
- [x] Az ✕ után bármire koppintva a gyerek kiment a várból – KÉSZ: a kijárat pontja a kamera mellett volt, ezért minden koppintás azt „találta el”. Mérve: 35 épületben 20-20 koppintás, 0 hibás kimenés. Új teszt: eszkozok/varos_teszt/kopp.js.
- [x] Tűz: valódi gázáramlás-szimulációból számolt láng (kandalló, kemence, fáklyák), izzó parázs, szikrák, lobogó fény – KÉSZ. Forrás: eszkozok/varos_teszt/tuz; képek: static/varos/uj/tuz.jpg, faklya.jpg.
- [x] Falak és padló: minden kő külön, kiálló, letört élű test, mély fugával (nem ráfestett kép); az oszlopok felülete nem pöttyös – KÉSZ.
- [x] Pince: új terem a konyhából nyíló ajtóval (hordók, sajtok, sonkák, só); a konyhában nincs hordó – KÉSZ.
- [x] A kemence fénye nem égeti ki a gyerek haját; a kamera nem áll közvetlenül a kemence vagy oszlop mellé – KÉSZ.
- [x] A várból kilépés utáni elakadás (padló nélküli kép) javítva, mielőtt kiment volna.
- [ ] AZURE: a complaint_handler_ai fiók üres (nincs előfizetés). MEGVAN 2026-12-29: a Speech Sándor GMAILES Microsoft-fiókjában van, az erőforrás neve: tutoria-speech-ai (típusa: Foundry). A KEY1/KEY2 ugyanaz a régió, tartaléknak nem jó.

### 2026-12-29 – 1232l (KÉSZ 2026-12-29, Sándor még nem nézte meg; HU + ES)
- [x] Vár, mind a 4 terem az alapoktól újra – KÉSZ 2026-12-29: faragott kőfal és kőpadló domborzattal, bordás boltozat (torony: gerendás), csúcsíves ólomüveg ablakok, vaspántos deszkaajtó, igazi láng (fáklya, gyertya, tűz).
  - Lovagterem: lemezpáncélok, kerek asztal terítve, címeres székek, kardok, alabárdok, szalmabábu.
  - Konyha: a KÚT KIKERÜLT; helyette kőmosogató vödrökkel. Nyílt kandalló üsttel és nyárssal, téglakemence, dongás hordók, zsákok, polcok, lógó rézedények.
  - Toronyszoba: három tengerre néző ablak, baldachinos ágy, könyvszekrény. Trónterem: oszlopok, trón, zászlók, lakomaasztal, csillárok.
  - A páncél melletti lebegő kék korong megszűnt (a múzeumban is, ha ott páncél áll).
- [x] Szobából kijövet a gyerek nem megy át a tárgyakon – KÉSZ 2026-12-29 (a program a főajtótól induló régi utat követte). Mérve: 3 szoba oda-vissza, 24 séta, 0 átmenés.
- [x] „Szitás” fa – KÉSZ 2026-12-29: a pálmatörzs mindig tömör, a kamera kerüli ki; a levelek nem pöttyösen ritkulnak.
- [x] A tárgyak csillaga közelről nem lesz óriási – KÉSZ 2026-12-29.
- [x] fix336: látogatottság – a felső „valódi látogató” kihagyta azt, aki egyből egy mintaleckére (/minta/2) érkezett, a „Hol akadnak el?” viszont számolta (4 és 10). Most ugyanazt számolja mindkettő – KÉSZ 2026-12-29 a próbán; a főoldalra (main) még fel kell tenni, Sándor OK-jával.
- [ ] Vár KÍVÜLRŐL: a fal és a lépcső sima, ugyanígy részletesen kidolgozni (Claude ötlete, Sándor dönt).
- [ ] DeepSeek öt ötletéből: robot (részben megvan), jelenetenkénti ellenőrzés; hiányzik a központi hibanapló és a véletlen utakat járó robot (hibanaplónál adatvédelem: név, szöveg, IP nélkül).
- [ ] AWS: a Pixtral „429 Too many tokens per day” hibát adott az ELSŐ kérdésre → az új fiók kerete nulla/alacsony; bejelentés ELKÜLDVE 2026-12-29, Case ID: 179853933800349 (Account and billing → Other Account Issues). A válaszra várunk (e-mail + Support Center).

### 2026-12-29 – 1232k (KÉSZ 2026-12-29, Sándor még nem nézte meg; HU + ES)
- [x] ÚJ ELLENŐRZÉS: `eszkozok/varos_teszt/valodi.py` – a bevezetőt ugyanúgy játssza le, ahogy a gyerek látja (nem a gyorsított tesztmódban), és képsort készít. A régi robot tesztmódban futott: ott a boltok mindig nyitva voltak, és a bevezetőben kimaradtak a valódi várakozások, ezért nem látta Sándor hibáit.
- [x] Érkezés: a bőrönd levétele és a kijárathoz vezető út fix beállítás (vágásokkal); a járókelő, aki a család útjába kerülne, nem jelenik meg; taxi és busz is
- [x] Videokártya-kapu: amíg az előző kép nincs kint, az óra áll (a felirat nem fut el a kép előtt)
- [x] Ugyanaz a ruha és arc az egész bevezetőben; a szülő a járdán marad
- [x] Zárt boltból senki nem jön ki; ZÁRVA tábla a bejáratnál; a „Hova menjek?” listában „most zárva · nyit”
- [x] Koppintás: szövegbuborék az ember feje fölött, a teraszon ülőkre és árusokra is
- [x] Az emberek száma a gyerek körül napszakhoz illő (este kb. 4, délben 10–13)
- [x] Arcok: 12 arcforma fajtánként, két forma keveréke (arcmezo.py); hajformák: rövid, göndör, felfésült, hosszabb, kopasz, bubi, lófarok, hullámos, konty, két copf
- [x] Adatátvizsgálás (jogi/adatkezelesi_nyilvantartas.md vége): tájékoztató kiegészítve HU + ES, e-mail-cím és bolti kosár nem kerül a naplóba (fix335)
- [ ] KÖVETKEZŐ KÖR JAVASLAT: egyszerre EGY helyszín (Főtér), amíg Sándor azt nem mondja: JÓ; új funkció addig nincs

### 2026-12-28 este – 1232j (KÉSZ 2026-12-28, Sándor még nem nézte meg; HU + ES)
- [x] OKOS VÁROS (új modul: napirend.js): a járókelőknek neve, otthona, napirendje van (otthon → pékség → munka, munka → bolt → haza, délután mozi, sport, könyvtár…). 180 családi ház ajtaja is nyílik. Bolt után szatyor a kézben; az autós beteszi a csomagtartóba. Ismerősök megállnak beszélgetni, kirakatot néznek. Rákoppintva megmondják, hová mennek
- [x] „Holdjárás”: az emberek oldalazva, hátrafelé csúsztak → mindenki arra néz, amerre megy
- [x] Biciklis: nem áll meg a sáv végén, átteker a másik sávra; a haj nem lóg ki a sisakból
- [x] Otthon: a kutya nem áll bele a padba, a gyerek mellé megy; a kabátok nem lógnak a függönybe
- [x] Reptér: a szülő nem tűnik el (a kamera ment át rajta, és a közel állókat elrejtettük); a gyerek megkerüli a szülőt és a bőröndöt; a jelenetek végén nem fagy meg a kép
- [x] Nagy boltok (új: bolteleje.js, elouveg.js): elöl kávézó, piactér, olajfák, padok, újságos, csomagpont, bankautomata; a színes dobozok helyén igazi áru; az üvegen át az ÉLŐ utca látszik
- [x] Vásárlók: bejönnek az utcáról, kosár, 3–5 polc, sor, fizetés, szatyor, kimennek, és kint tovább mennek haza
- [x] Mediterrán hangulat, nem mindenhol: festett csempe, terrakotta cserép, csíkos ponyva, nádlámpa
- [x] Reptér kint (új: repterki.js): autókölcsönző telep, felhajtó az indulási szintre és lehajtó, gyaloghíd, 3 szintes parkolóház csigafeljáróval, irányító táblák, napelemes parkoló, ötféle autó sokféle színben, mozgó autók
- [x] „Itt vagyok!” buborék: épületben ott ragadt a képernyőn → eltűnik (a DeepSeek is észrevette)
- [x] fix333 Tartalék hang és beszédfelismerés: főhang Azure → 2. Azure-régió; leírás: OpenAI → Azure. Próba: /admin/hang-tartalek
- [ ] SÁNDOR: 2. Azure Speech erőforrás másik EU-s régióban (pl. West Europe), Railway: AZURE_SPEECH_KEY2 és AZURE_SPEECH_REGION2 (a kulcs soha nem a chatbe) – 2027-01-06 ELŐTT
- [x] fix334 Szülői lap: a szigeten töltött percek külön (naponta egy szám, PIN mögött, 60 nap után törlődik), adatvédelmi szöveg HU + ES
- [ ] KÉSŐBB: az egyik nagy bolt átköltöztetése a lakónegyedbe (Sándor: „nem muszáj”)
- [ ] ÖTLET (DeepSeek, 12-28): a következő reklámfilm első 5 másodperce a tanár és a gyerek legyen, a sziget utána; 30–60 mp-es „így néz ki egy 10 perces tanulás” videó
- [ ] ÖTLET: 10 tipikus AI-tanár hiba ellenőrző kérdéssel (Sándor kérdezi a DeepSeektől) → beépíteni a tanártesztbe
- [ ] ÖTLET (Sándor 12-28): videós módszer: felülnézeti terv, abból AI-videó (Higgsfield / Seedance); előtte ár és OK

#### 🔒 ADATVÉDELMI ÁTVILÁGÍTÁS (Sándor 12-28 22:19: „nagyon félek, hogy nem vettünk észre valamit”)
- [x] KÉSZ 2026-12-28 DPIA és adatkezelési nyilvántartás kiegészítve a szigetidővel (K14, 2/a pont)
- [ ] 1. CLAUDE: teljes kódátvilágítás: mit kér, hol tárol, kinek küld, mikor töröl; összevetés az adatvédelmi oldallal, HU + ES, hibalistával
- [ ] 2. SÁNDOR: az EDPB ingyenes weboldal-ellenőrzője (sütik, külső kérések) a tutoriacademia.com-on
- [ ] 3. SÁNDOR + CLAUDE: az AEPD ingyenes Gestiona RGPD kérdőíve (a Facilita kis kockázatú adatokhoz való, nálunk gyerekek és MI van)
- [ ] 4. A Railway-adatbázis US West régióban van (DPA + SCC megvan, a tájékoztató leírja) → átköltöztetés az EU-ba, ez a legnagyobb egyszerűsítés
- [ ] 5. Indulás előtt adatvédelmi szakember nézze át a kész DPIA-t (ár előre!)
- [ ] TANÁRTESZT, DeepSeek 10 pontja: kiadja-e a választ; dicsér-e rossz válaszért; kér-e indoklást; megkeresi-e a hibás lépést; vált-e rajzra; ellenőriz-e új példán; egy jó válasz után „megtanultad”-e; mit tesz „nem tudom”-ra; túl sokat beszél-e; igazítja-e az ismétlést. ‼️ A DeepSeek 42 − 7 példája HIBÁS (37-et írt, a helyes 35): az ilyen hibát a teszt is fogja meg

#### ⏰ LEÁLLÓ OpenAI-MODELLEK (Claude 2026-12-28 nézte át az app.py-t és az OpenAI listáját)
- [x] A 2027-01-14-i leállás (régi mini és képes modellek) nem érinti a kódot: már gpt-5.4-mini és gpt-image-2 van benne
- [x] KÉSZ 2026-12-28 (nincs ilyen sor, jó) Sándor: Railway → Variables: van-e MODELL_ kezdetű sor? Ami ott áll, az felülírja a kódot
- [x] KÓD KÉSZ 2026-12-28 (fix333), még fel kell venni a 2. Azure-régiót (lásd 1232j) – 2027-01-06 előtt: a tartalék hang (gpt-4o-mini-tts, tts-1) megszűnik; csak akkor szólna, ha az Azure nem működik. Hangkód, ezért csak Sándor OK-jával cserélni
- [x] KÓD KÉSZ 2026-12-28 (fix333) – 2027-02-26 előtt: a beszédfelismerés tartaléka (gpt-4o-mini-transcribe) megszűnik; ez is csak OK-val

#### 👀 AMIT SÁNDOR MÉG NEM NÉZETT MEG (minden válaszban emlékeztetni; ha megvan, KÉSZ + dátum)
1. [ ] Változat: „Hol vagyok?” / próba-sáv → 1232k
2. [x] LÁTTA 2026-12-28 (nem minden óránál) Óra: a négy segítő gomb a tábla alatt
3. [ ] Matekóra: kilépés, vissza, „mondanád még egyszer a feladatot?” → tudnia kell
4. [ ] Angolóra: korábbi szót kérdez vissza, nem az épp mondottat
5. [x] KIPRÓBÁLTA 2026-12-28, jó. A nap rejtélye (Feladataim → 🔎), mindkét oldalon
6. [ ] Óriáskosár és szupermarket kívül-belül, a nagy parkoló
7. [ ] Erőmű belül
8. [ ] Lábak a földön: állatkert, óváros, járdaszélek
9. [ ] Állatkert este 8 után: becsukott vaskapu, ZÁRVA tábla (1232f: új kapu)
10. [ ] Csónakpad a mólón, ladik nélkül
11. [ ] Esti lefekvés: paplan
12. [ ] „Itt vagyok” jelre koppintás
13. [ ] Busz belülről: nincs villogó piros taxi-jel
14. [ ] Nappal: műterem, vár, uszoda (7–21), stadion ajtaja be és ki
15. [ ] Feladat-próba: `terkepjel` és `varosom`
16. [ ] Hang: „620”, „10 000” – HU és ES
17. [ ] Emlékeztető e-mail a zsiráffal
18. [ ] Zene a főtéren; kísérő választása és érkezés
19. [x] ELAVULT, helyette a 85. pont (7. film). Az 5. reklámfilm HU és ES: varos_reklam5_hu.mp4, varos_reklam5_es.mp4 (reklamfilm mappa). A 4.-et megnézte (12-26): „sokat javult”, de a naplemente túl színes volt. A 3. filmet Sándor megnézte: „nagyon tetszik”, a hibáit a 4.-ben javítottam.
20. [x] KÉSZ 2026-12-27 (elküldve) OpenAI ZDR-kérelem elküldése (jogi/openai_zdr_kerelem.txt)
21. [ ] Szülői oldal: „Hogy megy?” és a heti doboz a gyerekkártyán (HU és ES)
22. [ ] Magyaróra vagy angolóra: a tanár lépésről lépésre halad, nem ugrál (HU), Lengua vagy Inglés (ES)
23. [ ] Állatkert 2–3 percig nézve: nem mennek át egymáson
24. [ ] Boltok kirakata nappal és este; piac a főtér közelében
25. [ ] Felhők, csillagok este, több ember a főtéren – és hogy a telefonon nem lassabb-e
26. [ ] Mediterrán tél: nincs hó, nappal pulóver, este kabát; karácsonyi fények a főtéren és az óvárosban (este nézd)
27. [ ] Belső terek: színház, mozi, templom, könyvtár (nézz fel a mennyezetre is)
28. [ ] Stadion: beállni a focizó gyerekek közé, és egy tizenegyes
29. [ ] Állatok közelről az állatkertben: oroszlán (12-26-án teljesen új), pingvin, páva, teknős, teve; fák levelei a szélben
30. [ ] Egy óra az új tervekkel: pl. Digitális kultúra 5. vagy Ének 3. (HU), Educación Artística (ES)
31. [ ] 2. tanításmérés (kb. 2,7 $, csak Sándor OK-jával)
32. [ ] Feladat-próba, 14 új név (HU és ES is): vakterkep, sejt, verkor, szita, foldszerk, rimkeplet, idoszalag, erok, halozat, mozgat, kordiagram, hanghullam, rendezes; csak HU: ohm; alsósoknak (HU és ES is): betuir, olvasdtedd, hovatedd, szaztabla, szorzohalo, viragresz, erzek, nappal
33. [ ] Matekóra: szándékosan ronts el egy összeadást (hagyd ki az átvitelt) → a tanár a hiba okát magyarázza-e?
34. [ ] Pékség, cukrászda, szupermarket, piac belülről: szabályos sorok, minden árunál név és ár, új zöldséges részleg
35. [ ] A pékség előtt a kisteherautó és a ládát hordó ember
36. [ ] Naplemente a parton – ÚJ, a mintakép szerint (1231b) (a gép órája szerint kb. 17:30–18:00), a sziget a térképnézetből: homok, szántóföldek, a két távoli város
37. [ ] A kép szerinti hibák: napóra, busz a kanyarban, kijövés az állatkertből, pálma, gyalogoslámpa a túloldalon
38. [ ] Etika 1–4., Vizuális kultúra 5–8. vagy Hon- és népismeret óra az új tervekkel (HU)
39. [ ] Leülés: főtéri vagy parti padon (🪑 gomb), színházban, moziban, otthon a kanapén – és utána „🧍 Felállok”
40. [ ] Színház hátul: 5 páholy, a két lépcső
41. [ ] Part közelről: kőszegély, lábnyomok, kagylók, napernyők
42. [ ] Szökőkút az óvárosban; vulkán és dinoszaurusz a múzeumban
43. [ ] Hőmérséklet nappal és este más; tábla a reptérnél: „Primavera 12, Luminaria 10, Academia 13 km”
44. [x] Városnevek: egyelőre maradnak (Sándor, 12-26)
45. [ ] Lecke után az új ablak: csillagok, „Jöhet a következő”, „Pihenek egy kicsit” (HU és ES)
46. [ ] Feladat-próba, új képek: testresz, elolj, foldszerk, sejt, verkor, viragresz, olvasdtedd, hovatedd (HU és ES)
47. [ ] Testnevelés (HU) vagy Educación Física (ES) óra az új tervekkel
48. [ ] Német, spanyol (HU) vagy francia, német (ES) óra az új tervekkel
49. [x] KÉSZ 2026-12-27 Cloudflare: SSL/TLS → Full
50. [ ] Biciklisek a zöld kerékpárúton (7 és 21 óra között)
51. [ ] Grillezők: „🕐 Idő” gombbal 13 vagy 20 óra, az otthon közelében és a főtér mellett
52. [ ] Karácsony utáni óváros: 🧪 menü, évszak: tavasz, este 20 óra → nincs karácsonyfa, de ég a fehér fényfüzér
53. [ ] Pékség furgonja reggel 9 óra körül: ládával be és ki
54. [ ] Reptér a bevezetőben: a rakodó a kocsiról veszi le a bőröndöt, és a szalagra teszi
55. [ ] Arcok közelről: fiú, lány, felnőttek
56. [ ] Tanár: egyszerű számolásnál adj jó és rossz választ is; a jót ne javítsa ki (HU + ES)
57. [ ] Utcák: kukák, kerékpártárolók, szelektív sziget, postaláda, repedések az aszfalton
58. [ ] Grillezők: menj oda hozzájuk – köszönnek-e, esznek-e
59. [ ] Park este: „🕐 Idő” gombbal 21 óra → égnek a lámpák a sétányok mellett
60. [ ] Pálmák a járdán: facsésze a tövüknél
61. [ ] Repülő belseje a bevezetőben: a plafonnál nem látszik ki a táj
62. [ ] Feladat-próba (HU): suruseg, sebesseg
63. [ ] Bármelyik bolt: vegyél valamit → pénz, zacskó, hátizsák (HU és ES)
64. [ ] Cukrászda vagy étterem: fagyi, pizza → leül és eszik; nézd a többi vendéget is
65. [ ] Strand: koppints a homokra → lábnyomok; napozóágyon ülők lába; pálmák kérge
66. [ ] Játszótér: csúszda, üres hinta, homokozó
67. [ ] Uszoda: az úszók
68. [ ] Ruhabolt: színek a képeken
69. [ ] Kereszteződés: egy nagy háromszög + tábla; buszmegálló neve az otthon közelében
70. [ ] Bevezető este, taxival: lépcső, bőrönd, taxis, végig este marad
71. [ ] Feladat-próba (HU): sebesseg → lép-e a teknős (suruseg: Sándor szerint rendben, KÉSZ 2026-12-26)
72. [ ] Pékség: belépés, kamera forgatása, zöld „Vásárlás” tábla, fizetés, zacskó a kézben hazáig
73. [ ] „✈️ Repülős bevezető újra” → taxival: kijárat, beülés, kiszállás, hazaérkezés
74. [ ] Feladataim → 🔎 A nap rejtélye: magyar és spanyol gyerekkel is
75. [ ] Zebra: a várók nem topognak
76. [ ] Állatkert: a kifutókba nem lehet besétálni
77. [x] Megnézve 2026-12-27 (varos_reklam6): a hullámok nem tetszettek → új: varos_reklam7 (lásd 85.)
78. [ ] Leülés padra: a hátizsák mellé kerül
79. [ ] Leülés, felállás: otthon szék és kanapé, mozi, színház → nem csúszik
80. [ ] „✈️ Repülős bevezető újra” → rakodó, bőrönd húzókája, taxi be- és kiszállás, kapu zárva érkezéskor
81. [ ] Színház: kilépés, az ajtóban nincs csík
82. [ ] Boltok ajtaja előtt minden irányból kövezet (pl. Ruhabolt, Pékség, Kártyabolt)
83. [ ] Séta hazafelé a bőrönddel: a járókelők kikerülik
84. [ ] Tengerpart nappal és naplementekor: hullámok
85. [ ] Új reklámfilm: varos_reklam7 (magyar és spanyol)
86. [ ] Játszótér → hintázom; terasz: rendes leülés
87. [ ] Gyerek hozzáadása / szerkesztése: a mező neve „Becenév” (spanyolul „Apodo”), alatta a magyarázat
88. [x] 12-27 megnézte (a sofőr gyenge volt → 1232f) Autók az utcán közelről: ablakon át ülések, sofőr; kisautó és szedán is
89. [x] 12-27 megnézte (kevés részlet → 1232f) Belvárosi házak földszintje: boltok névvel és áruval; este is („🕐 Idő” gomb, 21 óra)
90. [ ] Óváros: kis cégérek a házak sarkán; belváros: kávézóasztalok a járdán, erkélyek
91. [ ] Állatkert: egyenesen végig a középső úton, az „Erdők és hegyek” kapun át → 14 új faj
92. [x] 12-27 megnézte (felállás után a bódénál termett → 1232f) Strandbódék vagy Cukrászda: vegyél fagyit → leül egy padra és megeszi
93. [ ] 1232f: Repülős bevezető újra, este: sötét kabin, villogó szárnyfények, a lépcsőnél gyullad fel; taxi be- és kiszállás, bőrönd a szegélynél
94. [ ] 1232f: Otthon: kabát, táska, cipő le a padon; a kutya mozog
95. [ ] 1232f: próbamenü → „Az egész sziget” (nappal és este): felirat a repülőtérnél
96. [ ] 1232f: Szupermarket elölről este is, hátul jobb oldalt a teherautó (8–21:30 között)
97. [ ] 1232f: Játékbolt kirakata közelről; strandbódék 22 óra előtt és után
98. [ ] 1232f: Vár (9–21): két oldalajtó jobbra, egy balra; várjegy 2 érme, három terem
99. [ ] 1232f: pálmák mellett séta, piros lámpa, pad hátulról, fagyi utáni felállás, kerítések
100. [ ] 1232g: Otthon: az új barna, göndör kutya; ül, lefekszik
101. [ ] 1232g: „✈️ Repülős bevezető újra”: szalag kanyarja, „Kattints rá!” jel, a szülő leveszi a bőröndöt, taxiba beszállás
102. [ ] 1232g: Belváros: Kávézó, Fodrász és a többi kis bolt elölről, oldalról és este
103. [ ] 1232g: próbamenü → „Az egész sziget”: húzás, nagyítás, forgatás, koppintás egy névre
104. [ ] 1232g: séta táblák és lámpák mellett: kikerüli őket
105. [ ] 1232h: Szupermarket és Óriáskosár: kívülről az üvegen át, belül végig a folyosókon, vásárlás a pénztárnál
106. [x] JÓ 2026-12-28 1232i: próbamenü → „Az egész sziget”: kicsinyíteni teljesen; az áruházak teteje ne villogjon
107. [ ] 1232i: „✈️ Repülős bevezető újra”: bőrönd levétele, taxi indulása (látszanak-e az utasok), érkezés haza a nagyival
108. [ ] 1232i: Otthon: a kutya új alakja
109. [ ] 1232i: Óriáskosár belül: ruha, játék, elektronika, fagyasztott, tejes fal; az emberek mozgása, kikerülés
110. [ ] 1232i: Belváros: Kerékpárok, Zöldséges, Játékbolt és a többi kis bolt kirakata közelről: eladó, vevő
111. [ ] 1232i: autók tetején a csomag és a bicikli
112. [ ] 1232j: Főtér vagy belváros 2–3 percig: szatyros emberek, beszélgetők, nyíló házajtók; koppints egy emberre
113. [ ] 1232j: Szupermarket belül: kávézó, piactér, az üvegen át az élő utca; egy vásárló útja az ajtótól a kasszáig
114. [ ] 1232j: „✈️ Repülős bevezető újra”: bőrönd levétele, beszállás a taxiba, a szülő végig látszik-e
115. [ ] 1232j: Repülőtér felülről: felhajtó, parkolóház, autókölcsönző
116. [ ] 1232j: Biciklis a sáv végén; otthon a kutya és a kabátok
117. [ ] 1232j: Belváros: Zöldséges, Lakásdísz csempés kirakata, Virágbolt, Kávézó
118. [ ] 1232j: Szülői lap → „Hogy megy?”: „🏝️ A szigeten: … perc”
119. [ ] Vár belül (próbamenü → 🕐 Idő → nappal): lovagterem, várkonyha, toronyszoba
120. [ ] /admin/hang-tartalek: „Próba magyarul” és „Próba spanyolul”
121. [ ] 1232k: 🧪 → „Repülős bevezető újra”: bőrönd, kijárat, taxi, hazaérkezés
122. [ ] 1232k: Főtér és óváros: koppints emberekre → buborék a fejük fölött
123. [ ] 1232k: arcok és hajak közelről
124. [ ] 1232k: este egy zárt boltnál: ZÁRVA tábla, és a „Hova menjek?” listában a nyitás ideje
125. [ ] Adatkezelési tájékoztató új sorai (HU és ES): PIN, IP-cím, készülék fajtája, Azure
126. [ ] 1232l: vár, trónterem → lovagterem, konyha, toronyszoba (várjegy 2 érme)
127. [ ] 1232l: egy várszobából gyere vissza a trónterembe, és koppints több helyre: ne menjen át semmin
128. [ ] 1232l: a vár előtt sétálj a pálmák mögött: a törzs maradjon tömör
129. [ ] fix336: /admin/latogatottsag: a felső „valódi látogató” és a „Megnyitotta az oldalt” ugyanaz a szám (a próbán; a főoldalon csak a feltöltés után)
130. [ ] 1232m: vár → ✕ → koppints egy ajtóra: oda menjen, ne ki
131. [ ] 1232m: konyha: a tűz; aztán a jobb oldali ajtón a Pince (érmébe nem kerül újra)
132. [ ] 1232m: falak és padló közelről; ha akadozik vagy pixeles, szólni
133. [ ] fix337: /admin/hang-tartalek: a két felolvasás sorában lejátszó látszik, hallgasd meg a francia hangot (HU, ES)

### 1232n (2026-12-29 este) – mit nézz meg (próba)
134. [ ] Belépés és kijövés bármelyik épületnél: nincs fekete „Egy pillanat” kép, a kép folyamatos
135. [ ] 🧪 → „Repülős bevezető újra”: rakodó két lépése, bőrönd levétele, húzóka, kerekek, taxi utáni séta (apa és nagyi is)
136. [ ] Fejek és hajak közelről (a gyereké is)
137. [ ] Otthon: sarokban a növény, a kutya nem köröz a falnál, a gyerek nem csúszik
138. [ ] Vár: konyha, lovagterem, pince: az emberek dolgoznak; koppints rájuk → tényt mondanak
139. [ ] Állatkert: nagyobb kifutók, a gyerek nem megy át falon, a zebra nem megy át a kövön
140. [ ] Kikötő belülről (új csarnok): halasládák, mérleg, háló, hajó a kapu előtt
141. [ ] 🧪 → „🪙 +1000 érme” (csak a próbán látszik, fix338)
142. [ ] Séta 2–3 percig az utcán: éles marad-e a kép; ha nem, a „📱 Telefon-adatok” sor elküldése

### KÖVETKEZŐ KÖR (nincs kész, 2026-12-29)
- [ ] Állatok egyenként újra, valódi képek alapján, saját mozgással (elöl: farkas, szarvas, láma, róka; aztán a többi). Sas és több madár. Az állatkert most 152 állat.
- [ ] Belső terek berendezése sorban, a kikötő mintájára (kórház, rendőrség, bank, posta, szálloda …). Most csak az emberek lettek élők bennük.
- [ ] Sándor dönt: 3b hirdetés/kipróbálás regisztráció nélkül; érme az épületekbe (javaslat: tanulós épület mindig ingyen); régi bolti dolgok (háttér, figura, animáció, könyv) beépítése a városba; városvideó helye a nyitóoldalon (HU + ES); tanár emlékezete (kísérleti rész).

### 1232o (2026-12-29 este) – mit nézz meg (próba)
143. [ ] Állatkert: minden állat új testtel, szálas bundával/tollal (farkas, róka, medvék, panda, tigris, leopárd, párduc, szarvasok, lámák, bölény, teve, kenguruk, zebra, kapibara, koala, fóka, csimpánz, gorilla, víziló, krokodil, szurikáta, strucc, flamingó, papagájok, tukán, páva, szirti sas). Nem nyúltam hozzá: oroszlán, zsiráf, elefánt, orrszarvú, teknős, pingvin
144. [ ] Állatkert: nagyobb terület (114×173 m), a zsiráf/zebra/strucc, az elefánt és az oroszlán kifutója kiér a széléig; természetes csapások, cserjék, kövek
145. [ ] Új: szirti sas az út végén (zsiráfoktól balra), üvegablak mögött
146. [ ] Ha a telefon vagy a gép akadozik az állatkertben: „📱 Telefon-adatok” sor elküldése
147. [ ] fix339: érme 100 alatt magától 1000-re töltődik (csak a próbán)

### 1232p (2026-12-29 este)
148. [ ] Állatkert: farkas, medvék, zebra, szirti sas, gorilla (négykézláb jár), leopárd, papagájok: valódi fotók alapján újra; a flamingó egy lábon áll
149. [ ] Állatkert: az állatok kikerülik a bokrot, sziklát, fatörzset; a papagájok és tukánok a rúdon ülnek; a csimpánzok üvegfala a saját kifutójuk előtt van
150. [ ] Emberi arcok közelről (szemöldök, szempilla, száj, bőr), felnőtt, kisfiú, kislány, nagyi
151. [ ] Vár: a konyha, a lovagterem és a toronyszoba is ingyen nyílik (HU + ES)
152. [ ] Bolt (Kinézet oldal) új külsővel: három fül, bal oldalt „Így fog kinézni” felpróbálás; vásárlás és mentés ugyanúgy megy-e (HU + ES)

### Döntésre vár / későbbre (2026-12-29)
- [ ] VÁROSVIDEÓ A NYITÓOLDALON: 12-29 este ÚJ látványtervek (a kisfiú és az osztályválasztó mindkettőben a helyén marad). A: városvideó + 4 kép a szigetről, a régi 18 mp-es videó marad lejjebb; B: a két videó egymás mellett. Spanyolul csak A (ott nincs régi videó). Claude javaslata: A. Terv kódja: eszkozok/nyitooldal/latvanyterv.py. Sándor választ, utána beépítés HU + ES (a film 71 mp, HU és ES kész: reklamfilm/varos_reklam7_*.mp4; webre kisebbre kell tömöríteni).
- [ ] Nyitóoldal 1360 képpont széles gépen: a főcím végét („a”) takarja az osztályválasztó doboz – a videó beépítésekor javítani.
- [ ] Mobil „kicsi betűk”: az élő oldalon 360–412 képponton ellenőrizve jó (cím 38 px, nem lóg ki); valószínűleg a telefon Chrome-jában be van kapcsolva a „Számítógépes webhely”. Sándor ellenőrzi.
- [ ] TANÁR EMLÉKEZETE (tudástérkép, próbán BE): Sándor később kipróbálja (nyelvóra, egy szót elrontani) – EMLÉKEZTETNI; gépi próba is lehet, ár előre.
- [x] ÉRME (Sándor 12-29): belépés, nézelődés, minden terem és a tanulás ingyen. KÉSZ 12-29 (a vár napijegye megszűnt).
- [ ] ÉRME-EXTRÁK (Sándor dönt): állatetetés és „fotó az állattal” érméért. A fotó a játékfigura képe, kamera nélkül, semmi nem töltődik fel. A mozifilm maradjon ingyen, mert oktató.
- [x] RÉGI BOLT modernizálása: KÉSZ a próbán 12-29 (templates/kinezet.html). A könyvek és a kártyák oldala nem változott.
- [ ] Hirdetés: Sándor 12-29: most NEM hirdet (ZDR-ig). OpenAI-beállítás rendben: API call logging Disabled; Audit loggingot NEM bekapcsolni (nem vonható vissza egyedül).
- [ ] VÁROS REGISZTRÁCIÓ NÉLKÜL, TANULÁSSAL (Sándor 12-29): az állatoknál/épületeknél előre megírt minileckék (3–5 lépés, kész képek, gombok), MI-hívás és gyerekadat nélkül, így használatonként nem kerül pénzbe. Első kör: 5 hely (oroszlán, pingvin, vár, pékség, főtér), HU + ES. Sándor dönt.
- [ ] KÖVETKEZŐ ÉPÜLET: KÓRHÁZ (Sándor 12-29: OK), a kikötő stílusában, HU + ES; egészség, emberi test.
- [ ] TUDÁSTÉRKÉP KÖLTSÉGE – JAVÍTVA 12-29 23 óra (az előző számítás a régi 400/900/1800 perces csomagokkal ment; a koltsegek_pontos.html szerinti bérletekkel): 6 órás (270 perc) 0,28–0,54 €/hó, 10 órás (450) 0,47–0,90 €, 18 órás (810) 0,85–1,61 €. Alsó érték: mért 16 000 be-token/perc, felső: óvatos 30 000. Tokenszám becsülve a szöveghosszból.
- [~] OLCSÓBB EMLÉKEZET (Sándor 12-29 23:38: „mondd meg az árát, aztán próbáljuk ki”). MEGÍRVA, mindenhol KIKAPCSOLVA: EMLEKEZET_OLCSO = 0 régi · 1 = ugyanaz a szöveg, az állandó rész előre (ellenőrizve HU + ES, nyelv és matek: betűre ugyanaz, csak egy új címsor) · 2 = ugyanez + 12 régi üzenet 20 helyett. A gyorsítótárból kieső szöveg 37–69%-kal rövidebb.
  - Mérés (Sándor futtatja): tanar_teszt.py kétszer, EMLEKEZET_OLCSO=0 és =2, --oldal hu --ora 4 --fordulo 12 --hibazo --plafon 1.4. Várható ár futásonként kb. 0,5 $, legfeljebb 1,4 $. A jelentés most kiírja a gyorsítótár %-át és a valódi árat. Ha jó, ugyanez --oldal es. Csak akkor kapcsoljuk be, ha a tanítás nem romlik; 4 óra csak a nagy romlást mutatja meg.
  - EREDMÉNY 12-30 (Sándor futtatta, HU, 4 óra × 12 kör): 0 → 2 kapcsolóval a gyorsítótár 74% → 87%, a tanár valódi ára válaszonként 0,814 → 0,567 cent ($), -30%. DE a 2-es módban a tanár többször ismételt már megtanított dolgot (LERAGADT: 1 → 6), biztos hiba 4 → 7. Ezért a 12 üzenetes rövidítést (2) NEM ajánlom, az 1-es módot (20 üzenet marad) kell mérni.
  - KIDERÜLT: nem nyelvi órán a tudástérkép ÜRES volt (nincs szópár, a modell nem ír jelet), a tanár sosem tért vissza a hibára. JAVÍTVA az 1-es/2-es módban: az elrontott kérdés 2 kör múlva visszajön, jó válasz után törlődik. JAVÍTVA mindenhol: a <RENDER> jel nem látszik a gyereknek.
  - EREDMÉNY 12-30 00:19, 1-es mód (HU): gyorsítótár 89%, 0,556 cent válaszonként (-32%), tehát az ár 20 üzenettel is jó. DE a minőség NINCS igazolva: biztos hiba 14 (régi mód: 4; ebből 6 ugyanaz a fajta egy órán: a kérdésben ott a válasz), leragadt 2, a 8 hibából csak 1-re tért vissza. 4 óra kevés, nagy a szórás, de így NEM kapcsoljuk be.
  - KÖVETKEZŐ (Claude, ingyen, fizetős futás előtt): a beszélgetésekből kideríteni, miért nem kérdez vissza a tanár a térkép kérésére, és miért ad túl könnyű „ez vagy az” kérdést; csak utána újabb mérés, több órával, ár előre.
  - Félkész feladat a tesztben: vaktérkép „6 · magyar · varos” – megnézni, a valódi oldalon jó-e.
- [ ] (Sándornak van ötlete hozzá, 12-30-án megbeszéljük; addig NEM építjük) KATTINTÓS GYAKORLÓ SOR (Sándor ötlete 12-30: „sablon tanításnál csak a gyerek válasza mérvadó”): most minden kész feladat után tanári (AI) válasz jön, ez pénz. Terv: 3–4 előre megírt, a böngészőben ellenőrzött feladat egymás után, AI nélkül, mentett hanggal; a tanár csak hibánál, kérdésnél és a sor végén szól. Először 1 tárgy, HU + ES, próbán.
- [ ] OLCSÓBB TANÁR: Claude Haiku 5.5 a Bedrockon (kb. 0,10–0,11 / 0,50–0,55 $ egymillió tokenre, a gpt-5.4-mini 0,75 / 4,50). AWS-engedélyre vár; utána ugyanez a tanár-teszt.
- [ ] MEGÉRI-E, 12-30, MÉRT ADATTAL: a koltsegek_pontos.html 1600 kimenő tokent számol percenként, a mérés szerint egy válasz kb. 330. Az /admin 186 perc = 3,33 €-jából és a teszt arányából: kb. 24 150 be / 300 ki percenként. Így a hangos perc kb. 1,95 cent (nem 2,62), a szöveges kb. 0,61 (nem 1,28). Marad családonként teljes, hangos kihasználásnál 6,45 / 9,71 / 13,98 €; vegyesen (60/30/10%) 8,18 €, nullszaldó 63 család, 200 családnál +1095 €/hó hirdetés és jövedelemadó előtt. Haikuval 51 család / +1471 €. Éles számlával ellenőrizni.
- [ ] (régi, túl óvatos számítás) MEGÉRI-E, 12-29 (koltsegek_pontos.html számaival + emlékezet mai ára). Egy családból havonta marad, a havi kb. 502 € állandó költség ELŐTT: legrosszabb eset (100% kihasználás, végig hang): 6 órás 4,09 €, 10 órás 5,79 €, 18 órás 6,92 €. Nullszaldó: 128 / 89 / 74 család. 60% kihasználás, fele hang (FELTEVÉS): 8,23 / 12,67 / 19,32 €, nullszaldó 63 / 40 / 26. NINCS benne: hirdetés, jövedelemadó (IRPF), az ingyenes próbák (max. 1,94 € / regisztráló), visszatérítés. Vállalkozói díj 2027: a gestoríával egyeztetni.
- [ ] VÁROS REGISZTRÁCIÓ NÉLKÜL: Sándor aggálya (12-29) jogos: a szülő játéknak nézné. Claude javaslata: ne nyissuk meg külön; a bizonyíték a meglévő mintalecke legyen, a sziget csak videóban látszódjon. Sándor dönt.
- [~] NYITÓOLDAL: KÉSZ A PRÓBÁN 12-30 (HU + ES): városvideó + 4 tantárgyas kép, alatta magyarul a régi 18 mp-es videó; a videók csak kattintásra töltődnek; a főcím már nem lóg az osztályválasztó alá. Sándor megnézi, utána mehet a főoldalra (külön OK).
