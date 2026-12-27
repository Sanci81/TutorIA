/* TutorIA Island – A NAP REJTÉLYE: tananyag-táblák (HU 1–8., ES 1–6. osztály; 1232b).
   K = csoportok (Melyik …?), P = párok, S = kész kérdések. A kérdéseket a rejtely.js rakja össze ezekből, ezért több ezer különböző lehet belőlük.
   Nem leckéhez kötött, nem a tananyagfájlokból másolt; a két oldal külön készült. Ellenőrzés: eszkozok/varos_teszt/rejt.js */
window.REJT_ADAT = (function () {
  var T; const sor = s => s.trim().split('\n').map(x => x.trim()).filter(Boolean), db = s => s.split('|').map(x => x.trim());
  // tanu: 0 = csak kérdés, 1 = „három tanú” formában is mehet
  const K = (t, a, b, q, s, tanu) => T.push({f: 'K', t, a, b, q, c: sor(s).map(x => { const i = x.indexOf(':'); return [x.slice(0, i).trim(), db(x.slice(i + 1))]; }), tanu: tanu === undefined ? 1 : tanu});
  const P = (t, a, b, q, r, s) => T.push({f: 'P', t, a, b, q, r, p: db(sor(s).join('|')).map(x => x.split('=').map(y => y.trim()))});
  const S = (t, a, b, s) => sor(s).forEach(x => { const r = x.split('#').map(y => y.trim()); T.push({f: 'S', t, a, b, q: r[0], jo: r[1], rossz: [r[2], r[3]], s: r[4]}); });

  // ==================== MAGYAR OLDAL ====================
  T = []; const HU = {tabla: T, targy: {ny: '✏️ Magyar nyelvtan', ir: '📖 Irodalom', ma: '🔢 Matematika', kt: '🌿 Környezet', te: '🌿 Természettudomány', fo: '🌍 Földrajz', bi: '🧬 Biológia', fi: '⚡ Fizika', ke: '⚗️ Kémia', to: '🏺 Történelem', an: '🇬🇧 Angol', en: '🎵 Ének-zene', mu: '🎨 Rajz és művészet'}};
  // --- magyar nyelvtan ---
  K('ny', 1, 2, 'Melyik szó kezdődik ezzel a betűvel: {k}?', `
    B: baba|busz|bagoly|banán|bicikli|bogár
    K: kutya|kalap|körte|kanál|kakas|kecske
    M: maci|málna|medve|mese|mókus|méz
    S: sapka|sün|sárkány|saláta|sajt|sas
    T: tej|torta|teve|tulipán|toll|tojás
    V: virág|vonat|víz|vaj|veréb|villa`, 0);
  K('ny', 1, 3, 'Hány szótagos szót keresünk? Ennyi szótagja van: {k}', `
    1: ház|fa|kéz|nap|hal|tó|szék|kert
    2: alma|kutya|cica|labda|könyves|madár|kapu|virág
    3: málnalé|iskola|katica|pillangó|iskolás|kakaó
    4: paradicsom|vakáció|elefántok|csokoládé|teknősbéka`, 0);
  P('ny', 1, 2, 'Mi az ellentéte? „{a}”', '', `nagy=kicsi|hideg=meleg|fent=lent|nappal=éjszaka|gyors=lassú|vidám=szomorú|hosszú=rövid|könnyű=nehéz|sötét=világos|új=régi|nyit=csuk|kemény=puha|sok=kevés|erős=gyenge|tiszta=piszkos|vastag=vékony|kint=bent|előtte=mögötte`);
  K('ny', 2, 4, 'Egy hang hiányzik a cetliről (_). Melyik szóba kell {k}?', `
    „ly”: gó_a|bago_|kirá_|ibo_a|osztá_|komo_|fo_osó|sú_|páho_
    „j”: ba_usz|fe_|pa_ta|ha_ó|va_|ba_nok|sa_t|to_ás|ka_ak`, 0);
  K('ny', 1, 3, 'Melyik szó mit nevez meg? Ezt keressük: {k}', `
    személy: orvos|tanító|pék|nagymama|tűzoltó|barát
    állat: róka|gólya|ponty|egér|csiga|farkas
    növény: tölgy|pipacs|fű|rózsa|búza|fenyő
    tárgy: asztal|olló|vödör|kulcs|lámpa|párna`);
  K('ny', 3, 5, 'Melyik szó {k}?', `
    főnév: asztal|barátság|Duna|kutya|öröm|iskola|felhő|szabadság
    ige: szalad|gondolkodik|énekel|esik|olvasunk|írnánk|kopogtat|alszik
    melléknév: magas|bátor|gyors|okos|kíváncsi|savanyú|óvatos|szorgalmas`);
  K('ny', 5, 7, 'Melyik szó {k}?', `
    határozószó: tegnap|messze|otthon|holnap|régen|gyakran
    névmás: ő|ez|senki|valami|melyik|magam
    számnév: három|ötödik|kétharmad|tizenkettő|hatodik|száz
    névutó: mellett|alatt|után|iránt|helyett|között`);
  K('ny', 3, 5, 'Milyen mondat van a cetlin? Ezt keressük: {k} mondat', `
    kijelentő: Tegnap esett az eső.|A macska a padon alszik.|Holnap kirándulunk.|Peti megette az almát.
    kérdő: Hol van a kulcsom?|Ki járt itt az éjjel?|Miért van nyitva az ablak?|Hány lábnyomot látsz?
    felszólító: Nyisd ki az ajtót!|Kövesd a nyomokat!|Ne nyúlj hozzá!|Írd le a neved!
    óhajtó: Bárcsak itt lenne már!|De jó volna megtalálni!|Bár sütne a nap!`, 0);
  P('ny', 3, 5, 'Mi a rokon értelmű párja? „{a}”', '', `lakás=otthon|bátor=merész|siet=rohan|szép=gyönyörű|mérges=dühös|okos=eszes|beszél=társalog|sír=zokog|ragyog=csillog|fél=retteg|kicsi=apró|néz=bámul|eldob=elhajít|vidám=jókedvű`);
  K('ny', 4, 6, 'Milyen szó ez? Ezt keressük: {k}', `
    összetett szó: napraforgó|hóember|kézmosás|almafa|esőkabát|könyvespolc|vasút|tűzoltó
    képzővel alkotott szó: barátság|sós|kertész|halász|szépség|városi|erős
    egyszerű szó, toldalék nélkül: asztal|kert|ablak|felhő|madár|ceruza`, 0);
  K('ny', 5, 7, 'Milyen toldalék van a szó végén? Ezt keressük: {k}', `
    jel: házak|könyvünk|szebb|füzeteim|virágok|magasabb
    rag: házban|asztalra|kertből|barátomnak|várostól|iskolához
    képző: vidámság|tanító|budapesti|kutyás|álmos|festő`, 0);
  K('ny', 6, 8, '„A bátor nyomozó este megtalálta a kulcsot.” Melyik szó ebben: {k}?', `
    alany: nyomozó
    állítmány: megtalálta
    tárgy: kulcsot
    jelző: bátor
    határozó: este`, 0);
  K('ny', 6, 8, '„Az öreg kapitány a kikötőben régi térképet rajzolt.” Melyik szó ebben: {k}?', `
    alany: kapitány
    állítmány: rajzolt
    tárgy: térképet
    helyhatározó: kikötőben`, 0);
  K('ny', 7, 8, 'Melyik mondat {k} mellérendelő összetett mondat?', `
    kapcsolatos: Esett az eső, és fújt a szél.|Kinyílt az ajtó, és belépett a tanú.
    ellentétes: Kerestem, de nem találtam.|Sütött a nap, mégis fáztunk.|Kicsi volt, ám nagyon erős.
    választó: Vagy elbújt, vagy elszaladt.|Hazamegyünk, vagy maradunk még?
    következtető: Elfogyott a kenyér, ezért boltba megyek.|Beborult, tehát viszek esernyőt.
    magyarázó: Nem jött el, ugyanis beteg volt.|Siessünk, hiszen mindjárt zárnak!`, 0);
  K('ny', 7, 8, 'Melyik ige áll {k} módban?', `
    kijelentő: olvasok|mentek|látjuk|írtál
    feltételes: olvasnék|mennének|látnánk|írnál
    felszólító: olvass|menjenek|lássuk|írj`);
  S('ny', 2, 4, `
    Melyik van jó betűrendben?#alma, banán, citrom#banán, alma, citrom#citrom, alma, banán#Az ábécé így kezdődik: a, á, b, c…
    Melyik van jó betűrendben?#madár, nyúl, őz#őz, madár, nyúl#nyúl, őz, madár#Sorban: m, n, ny, o, ó, ö, ő.
    Melyik szót kell nagy kezdőbetűvel írni?#duna#folyó#híd#A tulajdonneveket írjuk nagybetűvel.
    Melyik szót kell nagy kezdőbetűvel írni?#budapest#város#utca#A városok neve tulajdonnév.
    Hogyan választjuk el: kutya?#ku-tya#kut-ya#k-utya#A „ty” egyetlen hang, nem szakad szét.
    Hogyan választjuk el: asztal?#asz-tal#as-ztal#a-sztal#Az „sz” egyetlen hang, nem szakad szét.
    Melyik a helyes?#Nem tudom, hol van.#Nem tudom hol van.#Nemtudom, hol van.#A „nem” külön szó, és a „hol” elé vessző kell.`);
  S('ny', 5, 8, `
    Melyik van helyesen írva?#egyelőre#egyenlőre#egy előre#„Egyelőre” = most még. Az „egyenlőre” azt jelenti: ugyanakkorára.
    Melyik van helyesen írva?#muszáj#muszály#múszáj#Ez a szó j-vel végződik.
    Melyik van helyesen írva?#Petőfi Sándor utca#petőfi Sándor utca#Petőfi Sándor Utca#A név nagybetűs, az „utca” kicsi.
    Melyik van helyesen írva?#március 15-én#Március 15.-én#március 15.én#A hónap neve kisbetűs, a szám után kötőjel jön.
    Melyik a jó?#Ha sütne a nap, kimennénk.#Ha sütne a nap kimennénk.#Ha, sütne a nap kimennénk.#A két tagmondat határán áll a vessző.
    Melyik az igekötős ige?#megtalál#megye#meggy#Az igekötő: meg, el, ki, be, fel, le…
    Melyik szó hangalakja utánoz hangot?#csörög#asztal#szeret#Mondd ki hangosan: hallod benne a hangot?`);
  // --- irodalom ---
  P('ir', 1, 3, 'A versike vége lekopott. Melyik szó rímel erre: „{a}”?', '', `világ=virág|madár=határ|kerek=gyerek|tenger=henger|róka=móka|szél=dél|hal=dal|út=kút|méz=réz|hegy=egy`);
  P('ir', 1, 4, 'Melyik mesére illik ez a nyom? „{a}”', '', `egy piros sapka és egy kosár=Piroska és a farkas|három ház: szalmából, fából, téglából=A három kismalac|egy ház mézeskalácsból=Jancsi és Juliska|egy elveszett üvegcipő=Hamupipőke|hét kicsi ágy és egy alma=Hófehérke|egy csúnya, szürke madárfióka=A rút kiskacsa|egy csizmás állat=Csizmás Kandúr|egy borsószem a matracok alatt=Borsószem királykisasszony|száz évig tartó alvás=Csipkerózsika|négy állat, akik zenélni indulnak=A brémai muzsikusok`);
  P('ir', 3, 6, 'Mit jelent ez a mondás? „{a}”', '', `Itatja az egereket.=Sír.|Lógatja az orrát.=Szomorú.|Két legyet üt egy csapásra.=Egyszerre két dolgot intéz el.|Kibújik a szög a zsákból.=Kiderül az igazság.|Lóg az eső lába.=Mindjárt esni fog.|Majd kiugrik a bőréből.=Nagyon örül.|Borsot tör az orra alá.=Bosszantja.|Egy húron pendülnek.=Mindenben egyetértenek.|Hegyezi a fülét.=Nagyon figyel.|Kutyából nem lesz szalonna.=Nehezen változik meg valaki.|Álomba merül.=Elalszik.|Vaj van a füle mögött.=Rosszat tett, és titkolja.`);
  P('ir', 3, 5, 'Hogyan folytatódik a közmondás? „{a}…”', '', `Aki másnak vermet ás,=maga esik bele.|Lassan járj,=tovább érsz.|Ki korán kel,=aranyat lel.|Nem esik messze az alma=a fájától.|Addig nyújtózkodj,=amíg a takaród ér.|Sok lúd=disznót győz.|Jobb ma egy veréb,=mint holnap egy túzok.|Madarat tolláról,=embert barátjáról.|Jó munkához=idő kell.|A hazug embert hamarabb utolérik,=mint a sánta kutyát.`);
  P('ir', 5, 6, 'Ki írta? „{a}”', 'Melyik mű szerzője ő: {b}?', `János vitéz=Petőfi Sándor|Toldi=Arany János|A Pál utcai fiúk=Molnár Ferenc|Egri csillagok=Gárdonyi Géza|Tüskevár=Fekete István|Kincskereső kisködmön=Móra Ferenc|A kis herceg=Antoine de Saint-Exupéry|A Négyszögletű Kerek Erdő=Lázár Ervin`);
  P('ir', 7, 8, 'Ki írta? „{a}”', 'Melyik mű szerzője ő: {b}?', `Himnusz=Kölcsey Ferenc|Szózat=Vörösmarty Mihály|Nemzeti dal=Petőfi Sándor|A kőszívű ember fiai=Jókai Mór|Szent Péter esernyője=Mikszáth Kálmán|Tanár úr kérem=Karinthy Frigyes|Rómeó és Júlia=William Shakespeare|Nem tudhatom=Radnóti Miklós|Mama=József Attila|A walesi bárdok=Arany János|Ábel a rengetegben=Tamási Áron|Légy jó mindhalálig=Móricz Zsigmond`);
  P('ir', 5, 6, 'Melyik műben szerepel? „{a}”', '', `Nemecsek Ernő=A Pál utcai fiúk|Kukorica Jancsi=János vitéz|Bornemissza Gergely=Egri csillagok|Toldi Miklós=Toldi|Tutajos és Bütyök=Tüskevár|Gergő, a ködmön gazdája=Kincskereső kisködmön|a róka, akit megszelídítenek=A kis herceg|Mikkamakka=A Négyszögletű Kerek Erdő`);
  K('ir', 5, 7, 'Melyik sorban van {k}?', `
    megszemélyesítés: Táncolnak a fák.|Alszik a hegy.|Haragszik ránk a szél.|Nevet a patak.
    hasonlat: Olyan fürge, mint a mókus.|Fehér, akár a hó.|Úgy csillog, mint a gyöngy.|Csendes, mint az éjszaka.
    hangutánzó szó: Zümmög a méh.|Csattan az ajtó.|Kattog a vonat.|Kopog az eső.`, 0);
  P('ir', 5, 8, 'Melyik műfajról szól a feljegyzés? „{a}”', '', `rövid történet, állatok a szereplői, tanulsággal zárul=állatmese (fabula)|istenekről és a világ keletkezéséről szól=mítosz|egy valós helyhez vagy hőshöz kötődő csodás történet=monda|dalolják, szerzőjét nem ismerjük=népdal|hosszú, sokszereplős prózai mű=regény|rövid prózai mű, kevés szereplővel, csattanóval=novella|színpadra szánják, párbeszédekből áll=dráma|tragédia dalban elbeszélve=ballada|ünnepélyes, magasztos hangú vers=óda|egy ember saját életét írja le=önéletrajz|napról napra feljegyzett események=napló`);
  S('ir', 2, 4, `
    Miről ismered fel a verset?#Sorokba és versszakokba van szedve.#Mindig egy királyról szól.#Sosem lehet hangosan mondani.#Nézd meg, hogyan van leírva a lapra.
    Melyik szokott lenni a mesék kezdete?#Hol volt, hol nem volt…#Itt a vége, fuss el véle!#Tisztelt Igazgató Úr!#Az elejét keressük, nem a végét.
    Ki beszél a párbeszédben?#Legalább két szereplő.#Csak az író.#Senki.#A „pár” szó azt jelenti: kettő.
    Mi a dolga az elbeszélőnek?#Elmondja, mi történik.#Kiszínezi a képeket.#Kitalálja a szerző nevét.#Ő „beszél”, de nem szereplő.`);
  // --- matematika (szöveges, logikai; a számolósakat a program gyártja) ---
  K('ma', 2, 4, 'Melyik szám {k}?', `
    páros: 14|28|36|50|72|94|8|60
    páratlan: 15|27|33|49|71|95|9|61`, 0);
  K('ma', 5, 7, 'Melyik szám {k}?', `
    prímszám: 13|17|23|29|31|37|41|47
    négyzetszám: 16|25|36|49|64|81|121|144
    osztható 10-zel: 20|50|70|110|130|150`, 0);
  P('ma', 5, 7, 'Melyik ugyanannyi, mint {a}?', '', `1/2=50%|1/4=25%|3/4=75%|1/5=20%|1/10=10%|2/5=40%|3/5=60%|4/5=80%|9/10=90%|3/10=30%`);
  P('ma', 2, 5, 'Mennyi ez? {a}', '', `1 m=100 cm|1 kg=1000 g|1 óra=60 perc|1 nap=24 óra|1 dm=10 cm|1 hét=7 nap|1 cm=10 mm|1 év=12 hónap|1 km=1000 m|1 liter=10 dl`);
  P('ma', 2, 5, 'Melyik alakzat az? „{a}”', '', `három oldala van=háromszög|négy egyforma oldala és négy derékszöge van=négyzet|nincs egyetlen csúcsa sem, és lapos=kör|hat egyforma, négyzet alakú lapja van=kocka|gurul minden irányba=gömb|öt csúcsa van, és lapos=ötszög|két kör és egy palást határolja=henger|egy csúcsa van, és egy kör az alja=kúp`);
  K('ma', 5, 7, 'Milyen szög ez? Ezt keressük: {k}', `
    hegyesszög: 25°|40°|68°|85°|12°
    derékszög: 90°
    tompaszög: 95°|120°|145°|170°|110°
    egyenesszög: 180°`);
  // --- környezet (1–4.) ---
  K('kt', 1, 2, 'A lábnyom hol élő állaté? Ezt keressük: {k}', `
    vízben él: ponty|delfin|cápa|polip|harcsa
    erdőben él: őz|vaddisznó|róka|harkály|szarvas
    a ház körül él: tyúk|tehén|kecske|juh|szamár`);
  K('kt', 1, 3, 'Melyik évszakra illik? Ezt keressük: {k}', `
    tél: korcsolyázunk a tavon|hóembert építünk|a legrövidebbek a nappalok
    tavasz: nyílik a tulipán|visszatérnek a gólyák|rügyeznek a fák
    nyár: érik a dinnye|a leghosszabbak a nappalok|nagy a hőség, fürdünk a tóban
    ősz: hullanak a falevelek|szüretelik a szőlőt|délre indulnak a fecskék`, 0);
  K('kt', 1, 3, 'Melyik érzékszervünkkel vesszük észre? Ezt keressük: {k}', `
    szem: a szivárvány|a plakát színe|a villám fénye
    fül: a harangszó|a csengő|a madárdal
    orr: a friss kenyér illata|a füst szaga|a rózsa illata
    nyelv: a citrom savanyú íze|a fagyi édes íze|a sós íz
    bőr: a hideg víz|a puha takaró|a tűszúrás`, 0);
  K('kt', 3, 4, 'Melyik állat {k}?', `
    emlős: mókus|denevér|delfin|sün|bálna|ló|egér|farkas
    madár: pingvin|strucc|fecske|bagoly|gólya|cinke
    hüllő: teknős|kígyó|gyík|krokodil|vipera
    kétéltű: béka|szalamandra|gőte|varangy
    hal: ponty|csuka|cápa|harcsa|pisztráng
    rovar: hangya|méh|katicabogár|lepke|szúnyog`);
  K('kt', 3, 4, 'Mit eszik? Ezt keressük: {k}', `
    növényevő: őz|nyúl|ló|tehén|szarvas
    ragadozó: farkas|oroszlán|sas|csuka|hiúz
    mindenevő: vaddisznó|medve|ember|varjú`);
  K('kt', 3, 4, 'Milyen halmazállapotú? Ezt keressük: {k}', `
    szilárd: jégkocka|kő|fa|vas|kavics
    folyékony: tej|olaj|esővíz|méz|benzin
    légnemű: vízgőz|levegő|a léggömbben lévő gáz`);
  P('kt', 3, 4, 'A növény melyik része ez? „{a}”', '', `a földből szívja a vizet=gyökér|megtartja a növényt, és szállítja a vizet=szár|napfényből készít táplálékot=levél|színével és illatával hívja a méheket=virág|a magokat védi=termés|ebből nő ki az új növény=mag`);
  P('kt', 3, 4, 'Melyik szervünkről szól? „{a}”', '', `pumpálja a vért=szív|ezzel lélegzünk=tüdő|ezzel gondolkodunk=agy|ide kerül először a lenyelt étel=gyomor|tartja a testünket=csontváz|összehúzódik, és mozgatja a csontot=izom|beborítja és védi a testünket=bőr`);
  S('kt', 2, 4, `
    Merre kel fel a nap?#keleten#nyugaton#északon#Kelet és „kel” – nem véletlenül hasonlít.
    Mit mutat az iránytű?#az északi irányt#az időt#a hőmérsékletet#Erdőben is segít eligazodni.
    Hová dobjuk az újságpapírt?#a kék szelektív kukába#a zöld üveggyűjtőbe#a tűzhelybe#A papír színe a gyűjtőkön kék.
    Mivel mérjük a hőmérsékletet?#hőmérővel#mérleggel#vonalzóval#A neve elárulja.
    Mi lesz a vízből, ha megfagy?#jég#pára#eső#Nézz be a fagyasztóba!
    Melyik hívószám a segélyhívó?#112#212#100#Egész Európában ugyanaz.`);
  // --- természettudomány (5–6.) ---
  K('te', 5, 6, 'Melyik élőlény {k}?', `
    gerinces: ponty|béka|sas|egér|gyík|teknős
    ízeltlábú: méh|rák|pók|szöcske|hangya|szarvasbogár
    puhatestű: éti csiga|kagyló|polip|meztelencsiga
    gyűrűsféreg: földigiliszta|orvosi pióca`);
  K('te', 5, 6, 'Milyen változás ez? Ezt keressük: {k}', `
    olvadás: a jégkocka vízzé válik|a vaj a serpenyőben folyós lesz|a hóember eltűnik a napon
    fagyás: a tó vize jéggé válik|a vízből jégkocka lesz
    párolgás: a pocsolya felszárad|a kiteregetett ruha megszárad
    lecsapódás: bepárásodik a fürdőszoba tükre|harmat lesz a fűszálakon`, 0);
  P('te', 5, 6, 'Melyik tájra illik? „{a}”', '', `sűrű erdő, naponta esik, mindig meleg=trópusi esőerdő|homok, alig esik, nappal forró=sivatag|magas fű, elefántok és zsiráfok=szavanna|fenyvesek, hosszú, hideg tél=tajga|fátlan, fagyos talaj, rénszarvas=tundra|tölgyek és bükkök, négy évszak=lombhullató erdő`);
  P('te', 5, 6, 'Mit mér? „{a}”', '', `hőmérő=hőmérséklet|mérleg=tömeg|stopper=idő|mérőszalag=hosszúság|barométer=légnyomás|mérőhenger=térfogat|csapadékmérő=lehullott eső`);
  K('te', 5, 6, 'Milyen kőzet vagy anyag? Ezt keressük: {k}', `
    energiahordozó: kőolaj|földgáz
    vulkáni kőzet: bazalt|andezit
    üledékes kőzet: mészkő|homokkő|agyag
    érc: vasérc|rézérc|ólomérc`);
  S('te', 5, 6, `
    Mennyi idő alatt kerüli meg a Föld a Napot?#egy év alatt#egy nap alatt#egy hónap alatt#Ezért vannak évszakok.
    Mitől van nappal és éjszaka?#a Föld forog a tengelye körül#a Nap kialszik éjjel#a Hold eltakarja a Napot#Egy fordulat épp 24 óra.
    Melyik a legnagyobb bolygó a Naprendszerben?#Jupiter#Föld#Mars#Gázóriás, és van rajta egy nagy vörös folt.
    Mi tartja lent a lábunkat a földön?#a gravitáció#a szél#a mágnes#Ha elengeded a labdát, lefelé esik.
    A tápláléklánc elején mindig ez áll:#egy zöld növény#egy ragadozó#egy gomba#Ő készíti a táplálékot a napfényből.
    Mit termel a növény a fotoszintézis közben?#oxigént#füstöt#vasat#Mi is ezt lélegezzük be.
    Melyik térkép a legrészletesebb?#1 : 10 000#1 : 100 000#1 : 1 000 000#Minél kisebb a második szám, annál kevésbé kicsinyít.`);
  // --- földrajz (7–8.) ---
  P('fo', 7, 8, 'Mi a fővárosa? {a}', 'Melyik ország fővárosa ez: {b}?', `Ausztria=Bécs|Szlovákia=Pozsony|Románia=Bukarest|Horvátország=Zágráb|Lengyelország=Varsó|Csehország=Prága|Németország=Berlin|Franciaország=Párizs|Olaszország=Róma|Spanyolország=Madrid|Portugália=Lisszabon|Görögország=Athén|Svédország=Stockholm|Norvégia=Oslo|Egyiptom=Kairó|Japán=Tokió|Ausztrália=Canberra|Kanada=Ottawa|Brazília=Brazíliaváros|Finnország=Helsinki`);
  K('fo', 7, 8, 'Melyik ország fekszik itt: {k}?', `
    Európa: Portugália|Norvégia|Lengyelország|Görögország|Írország
    Ázsia: Japán|India|Vietnám|Mongólia|Thaiföld
    Afrika: Kenya|Egyiptom|Nigéria|Marokkó|Madagaszkár
    Dél-Amerika: Peru|Brazília|Argentína|Chile|Kolumbia
    Észak-Amerika: Kanada|Mexikó|Egyesült Államok`);
  K('fo', 7, 8, 'Keresd a térképen! Ez a név: {k}', `
    folyó: Nílus|Amazonas|Duna|Rajna|Volga|Tisza
    hegység: Himalája|Alpok|Andok|Kárpátok|Pireneusok
    sivatag: Szahara|Góbi|Atacama|Kalahári
    tó: Balaton|Bajkál|Ladoga|Huron
    félsziget: Ibériai|Appennini|Kamcsatka|Florida`);
  S('fo', 7, 8, `
    Melyik a legnagyobb óceán?#Csendes-óceán#Atlanti-óceán#Indiai-óceán#Ázsia és Amerika között terül el.
    Mi keletkezik, ha két kőzetlemez hirtelen elmozdul?#földrengés#apály#passzátszél#A talaj remeg.
    Mi okozza az árapályt?#a Hold vonzása#a vulkánok#a tengeráramlás#Egy égitest húzza a vizet.
    Hány fok az Egyenlítő szélessége?#0°#90°#180°#Innen kezdjük mérni észak és dél felé.
    Melyik délkör a kezdő délkör?#a greenwichi#a budapesti#a párizsi#London mellett húzódik.
    Hol van a leghidegebb éghajlat?#a sarkoknál#az Egyenlítőnél#a térítőknél#Ott a napsugarak nagyon laposan érkeznek.`);
  // --- biológia (7–8.) ---
  P('bi', 7, 8, 'Melyik szerv végzi? „{a}”', 'Mi a feladata? {b}', `vizeletet készít a vérből=vese|epét termel, és méregtelenít=máj|oxigént vesz fel a levegőből=tüdő|inzulint termel=hasnyálmirigy|felszívja a tápanyagokat=vékonybél|az egyensúlyt és a mozgást hangolja össze=kisagy|ide csapódik a kép a szemben=ideghártya|a vért keringeti=szív|savval kezdi bontani a fehérjét=gyomor`);
  K('bi', 7, 8, 'Hová tartozik? Ezt keressük: {k}', `
    keringés: artéria|véna|szívkamra|hajszálér
    légzés: légcső|hörgő|léghólyag|rekeszizom
    emésztés: nyelőcső|vékonybél|epehólyag|gyomor
    idegrendszer: agykéreg|gerincvelő|idegsejt|kisagy`);
  P('bi', 7, 8, 'A sejt melyik része ez? „{a}”', '', `itt van az örökítőanyag=sejtmag|energiát termel a sejtnek=mitokondrium|itt zajlik a fotoszintézis=zöld színtest|körülveszi a sejtet, és szűri, mi jut be=sejthártya|kívül merevíti a növényi sejtet=sejtfal|kitölti a sejt belsejét=sejtplazma`);
  S('bi', 7, 8, `
    Melyik vérsejt szállítja az oxigént?#vörösvérsejt#fehérvérsejt#vérlemezke#Ettől piros a vér.
    Melyik vérsejt harcol a kórokozók ellen?#fehérvérsejt#vörösvérsejt#vérlemezke#Ő a test őre.
    Hány kromoszóma van egy emberi testi sejtben?#46#23#92#23 pár, fele anyától, fele apától.
    Mire való a védőoltás?#megtanítja a szervezetet védekezni#azonnal lázat csillapít#vitamint ad#Az immunrendszer emlékezni fog.
    Melyik gyógyszer hat a baktériumokra, de a vírusokra nem?#az antibiotikum#a vitamin#a köhögéscsillapító#Ezért csak orvos írhatja fel.
    Mi a beporzás célja?#hogy termés és mag legyen#hogy lehulljon a levél#hogy megnőjön a gyökér#A méhek is ebben segítenek.`);
  // --- fizika (7–8.) ---
  P('fi', 7, 8, 'Mi a mértékegysége? {a}', 'Mit mérünk ezzel: {b}?', `erő=newton (N)|energia=joule (J)|teljesítmény=watt (W)|nyomás=pascal (Pa)|feszültség=volt (V)|áramerősség=amper (A)|ellenállás=ohm (Ω)|tömeg=kilogramm (kg)|frekvencia=hertz (Hz)|sebesség=m/s`);
  K('fi', 7, 8, 'Melyik anyag {k}?', `
    vezeti az áramot: réz|alumínium|grafit|sós víz|vas
    szigetelő: gumi|üveg|műanyag|porcelán|száraz fa`);
  K('fi', 7, 8, 'Hogyan terjed itt a hő? Ezt keressük: {k}', `
    hővezetés: a kanál nyele felforrósodik a levesben|a vasaló átadja a hőt a ruhának
    hőáramlás: a radiátor fölött felszáll a meleg levegő|a fazékban fel-le mozog a víz
    hősugárzás: a Nap átmelegíti a bőröd|a parázs mellett érzed a meleget`, 0);
  K('fi', 7, 8, 'Milyen energiája van főleg? Ezt keressük: {k}', `
    mozgási energia: a guruló labda|a száguldó vonat|a fújó szél
    helyzeti energia: a polcon lévő könyv|a víz a gát tetején|a magasba emelt kalapács
    rugalmas energia: a megfeszített íj|az összenyomott rugó`, 0);
  S('fi', 7, 8, `
    Egy autó 2 óra alatt 160 km-t tett meg. Mennyi az átlagsebessége?#80 km/h#320 km/h#62 km/h#Út osztva idővel.
    Egy test tömege 200 g, térfogata 100 cm³. Mennyi a sűrűsége?#2 g/cm³#0,5 g/cm³#20 000 g/cm³#Tömeg osztva térfogattal.
    12 V feszültség, 4 Ω ellenállás. Mekkora az áram?#3 A#48 A#8 A#I = U ÷ R.
    Mi tartja fenn a hajót a vízen?#a felhajtóerő#a súrlódás#a mágnesesség#Arkhimédész a kádban jött rá.
    Miért könnyebb hosszú kulccsal meghúzni a csavart?#nagyobb az erőkar#kisebb a súrlódás#nehezebb a kulcs#Forgatónyomaték = erő × erőkar.
    Milyen lencsét használ a nagyító?#domborút#homorút#síküveget#Középen vastagabb.
    Mi terjed gyorsabban?#a fény#a hang#a szél#Előbb látod a villámot, aztán hallod a dörgést.`);
  // --- kémia (7–8.) ---
  P('ke', 7, 8, 'Mi a vegyjele? {a}', 'Melyik elem jele ez: {b}?', `hidrogén=H|oxigén=O|szén=C|nitrogén=N|vas=Fe|réz=Cu|arany=Au|ezüst=Ag|nátrium=Na|kálium=K|kalcium=Ca|klór=Cl|kén=S|alumínium=Al|cink=Zn|hélium=He|magnézium=Mg|ólom=Pb`);
  K('ke', 7, 8, 'Melyik anyag {k}?', `
    elem: arany|oxigén|kén|vas|hélium
    vegyület: víz|konyhasó|szén-dioxid|ammónia|metán
    keverék: levegő|tengervíz|tej|bronz|benzin`);
  K('ke', 7, 8, 'Milyen kémhatású? Ezt keressük: {k}', `
    savas: ecet|citromlé|kóla|sósav
    lúgos: szappanos víz|szódabikarbónás víz|mészvíz|mosószeres víz
    semleges: tiszta víz|sós víz|cukros víz`);
  P('ke', 7, 8, 'Mi a képlete? {a}', '', `víz=H₂O|szén-dioxid=CO₂|konyhasó=NaCl|ammónia=NH₃|metán=CH₄|sósav=HCl|kénsav=H₂SO₄|oxigéngáz=O₂|ózon=O₃`);
  K('ke', 7, 8, 'Milyen változás? Ezt keressük: {k}', `
    kémiai: ég a gyertya|rozsdásodik a vas|megsavanyodik a tej|elszenesedik a cukor
    fizikai: elolvad a jég|összetörik a pohár|megszárad a ruha|feloldódik a cukor a teában`, 0);
  S('ke', 7, 8, `
    Hogyan kapod vissza a sót a sós vízből?#elpárologtatom a vizet#átszűröm papíron#mágnessel#A feloldott só átmegy a szűrőn.
    Melyik részecske töltése pozitív?#proton#elektron#neutron#A neutron neve elárulja, hogy ő semleges.
    Mitől ég hevesebben a parázs?#az oxigéntől#a nitrogéntől#a szén-dioxidtól#Ez a gáz táplálja az égést.
    Mi mutatja meg az atom rendszámát?#a protonok száma#a neutronok száma#a tömege grammban#A mag pozitív részecskéi.
    Mennyi a semleges oldat pH-ja?#7#1#14#Pont középen van.`);
  // --- történelem (5–8.) ---
  P('to', 5, 6, 'Mikor történt? {a}', '', `államalapítás, Szent István megkoronázása=1000 körül|tatárjárás=1241–1242|mohácsi csata=1526|az egri vár hősies védelme=1552|Amerika elérése Kolumbusszal=1492|nándorfehérvári győzelem=1456|Mátyás király megválasztása=1458|Buda visszafoglalása a töröktől=1686|honfoglalás=895 körül|Aranybulla=1222`);
  P('to', 7, 8, 'Mikor történt? {a}', '', `forradalom Pesten, március 15.=1848|kiegyezés=1867|az első világháború kezdete=1914|trianoni békediktátum=1920|a második világháború kezdete=1939|a második világháború vége=1945|forradalom Magyarországon, október 23.=1956|az első szabad választások a rendszerváltáskor=1990|belépés az Európai Unióba=2004|az aradi vértanúk kivégzése=1849`);
  P('to', 5, 6, 'Kiről szól? „{a}”', '', `az első magyar király=Szent István|a hét vezér közül a fejedelem=Árpád|az igazságos király, híres könyvtárral=Hunyadi Mátyás|a nándorfehérvári győző=Hunyadi János|az egri vár kapitánya=Dobó István|újjáépítette az országot a tatárok után=IV. Béla|az ezüstpénz után aranyforintot veretett=Károly Róbert|a szabadságharc vezetője, Erdély fejedelme=II. Rákóczi Ferenc`);
  P('to', 7, 8, 'Kiről szól? „{a}”', '', `a „legnagyobb magyar”, hidat és Akadémiát támogatott=Széchenyi István|1849-ben kormányzó-elnök=Kossuth Lajos|a „haza bölcse”, a kiegyezés előkészítője=Deák Ferenc|az első felelős kormány miniszterelnöke=Batthyány Lajos|az 1956-os kormány miniszterelnöke=Nagy Imre|a C-vitamin kutatója, Nobel-díjas=Szent-Györgyi Albert|az anyák megmentője=Semmelweis Ignác`);
  K('to', 5, 6, 'Melyik ókori néphez tartozik? Ezt keressük: {k}', `
    Egyiptom: piramis|fáraó|hieroglifa|múmia
    görögök: olimpia|Akropolisz|Zeusz|Spárta
    rómaiak: Colosseum|légió|vízvezeték (aquaeductus)|Julius Caesar`);
  K('to', 5, 8, 'Melyik korból való? Ezt keressük: {k}', `
    őskor: kőbalta|barlangrajz|a tűz első használata
    ókor: piramis|gladiátor|az első olimpia
    középkor: lovagi torna|kolostor kézzel írt könyvei|céhmester
    legújabb kor: internet|holdra szállás|televízió`);
  S('to', 5, 7, `
    Mit honosított meg Európában Gutenberg?#a könyvnyomtatást#a gőzgépet#az iránytűt#Azóta nem kézzel másolják a könyveket.
    Mi volt a céh?#mesteremberek szövetsége#katonai egység#adófajta#Pékek, kovácsok, takácsok tartoztak össze.
    Mit jelent a „jobbágy”?#a földesúr földjén élő paraszt#a király testőre#városi kereskedő#Terménnyel és munkával fizetett.
    Kik laktak a középkori várban?#a várúr és a katonái#a szerzetesek#a céhmesterek#Vastag fal, felvonóhíd: védelemre épült.
    Melyik században volt 1526?#a 16. században#a 15. században#a 26. században#Az 1501–1600 közötti évek tartoznak össze.`);
  // --- angol (4–8.) ---
  P('an', 3, 5, 'Mit jelent angolul? „{a}”', 'Mit jelent magyarul? “{b}”', `kutya=dog|ház=house|könyv=book|alma=apple|kék=blue|piros=red|zöld=green|nővér=sister|testvér (fiú)=brother|iskola=school|ajtó=door|ablak=window|kenyér=bread|víz=water|madár=bird|ló=horse|szék=chair|táska=bag|eső=rain|barát=friend`);
  P('an', 3, 5, 'Mennyi ez angolul? {a}', '', `11=eleven|12=twelve|13=thirteen|15=fifteen|20=twenty|30=thirty|40=forty|50=fifty|100=one hundred|8=eight`);
  P('an', 4, 6, 'What is the opposite of “{a}”?', '', `big=small|hot=cold|fast=slow|happy=sad|old=young|open=closed|full=empty|clean=dirty|long=short|early=late|easy=difficult`);
  P('an', 6, 8, 'Mi a múlt ideje (past simple)? “{a}”', '', `go=went|see=saw|take=took|find=found|write=wrote|come=came|buy=bought|eat=ate|run=ran|think=thought|leave=left|speak=spoke|give=gave|know=knew`);
  K('an', 4, 6, 'Which word belongs here: {k}?', `
    clothes: jacket|scarf|trousers|shoes|hat
    food: cheese|sandwich|soup|rice|butter
    jobs: doctor|teacher|baker|pilot|farmer
    animals: tiger|bear|sheep|snake|monkey`);
  S('an', 4, 6, `
    Finish the note: “She ___ my sister.”#is#are#am#She után mindig ugyanaz áll: is.
    Finish the note: “They ___ in the park.”#are#is#am#They = ők, többen vannak.
    Finish the note: “There ___ two cats on the roof.”#are#is#am#Two cats: több macska.
    Finish the note: “I ___ got a map.”#have#has#am#I have got, he has got.
    Finish the note: “The key is ___ the box.” (a dobozban)#in#on#under#Benne van, nem rajta.
    Finish the note: “The cat is ___ the table.” (az asztal alatt)#under#on#in#Alatta bújik.`);
  S('an', 6, 8, `
    Finish the note: “He ___ TV when I called.”#was watching#watch#is watching#Folyamatban volt a múltban: was + -ing.
    Finish the note: “She has ___ the letter.”#read#reads#reading#Present perfect: have/has + harmadik alak.
    Finish the note: “This road is ___ than that one.”#longer#long#the longest#Két dolgot hasonlítunk össze.
    Finish the note: “If it rains, we ___ at home.”#will stay#stayed#would stayed#If + jelen, majd will.
    Finish the note: “I ___ to London twice.”#have been#am#go#Tapasztalat: present perfect.
    Finish the note: “You ___ wear a seat belt.” (kötelező)#must#mustn’t#might#A „mustn’t” tiltást jelent.`);
  // --- ének, művészet ---
  K('en', 1, 6, 'Melyik hangszer {k}?', `
    vonós: hegedű|cselló|nagybőgő|brácsa
    fúvós: furulya|trombita|klarinét|fuvola|kürt
    ütős: dob|cintányér|triangulum|üstdob
    billentyűs: zongora|orgona|csembaló`);
  P('en', 3, 8, 'Mit jelent a kottában? „{a}”', '', `piano=halkan|forte=hangosan|crescendo=egyre hangosabban|allegro=gyorsan|largo=nagyon lassan|staccato=szaggatottan|legato=kötve|diminuendo=egyre halkabban`);
  P('en', 5, 8, 'Ki szerezte? {a}', '', `A magyar Himnusz zenéje=Erkel Ferenc|Kis éji zene=Wolfgang Amadeus Mozart|Örömóda=Ludwig van Beethoven|A négy évszak=Antonio Vivaldi|Háry János=Kodály Zoltán|A kékszakállú herceg vára=Bartók Béla|Magyar rapszódiák=Liszt Ferenc|Brandenburgi versenyek=Johann Sebastian Bach`);
  P('mu', 1, 4, 'Milyen színt kapsz, ha összekevered? {a}', '', `kék + sárga=zöld|piros + sárga=narancssárga|piros + kék=lila|piros + fehér=rózsaszín|fekete + fehér=szürke`);
  K('mu', 1, 5, 'Melyik szín {k}?', `
    meleg szín: piros|narancssárga|sárga
    hideg szín: kék|zöld|türkiz`);
  P('mu', 5, 8, 'Ki alkotta? {a}', '', `Mona Lisa=Leonardo da Vinci|Napraforgók=Vincent van Gogh|Dávid szobra=Michelangelo|Guernica=Pablo Picasso|Majális=Szinyei Merse Pál|Magányos cédrus=Csontváry Kosztka Tivadar|Tavirózsák=Claude Monet|Siralomház=Munkácsy Mihály`);
  P('mu', 5, 8, 'Melyik építészeti stílus? „{a}”', '', `csúcsívek, magas tornyok, színes üvegablakok=gótika|vastag falak, félköríves kis ablakok=román stílus|kupolák, szabályos arányok, antik minták=reneszánsz|gazdag díszek, arany, mozgalmas formák=barokk|virágindák, hajlékony vonalak 1900 körül=szecesszió`);

  // 1232c: több kérdés oda, ahol kevés volt (rajz, ének, felsős angol)
  P('mu', 5, 8, 'Mit jelent ez a szó a műteremben? „{a}”', '', `akvarell=vízfestékkel festett kép|freskó=nedves vakolatra festett kép|portré=egy ember képmása|csendélet=elrendezett tárgyak képe|tájkép=a természetet mutató kép|mozaik=apró kövekből kirakott kép|önarckép=a művész képe saját magáról|dombormű=a háttérből kiemelkedő szobrászati mű|vázlat=gyors, első rajz|perspektíva=a távolság ábrázolása sík lapon`);
  K('mu', 4, 8, 'Hová tartozik? Ezt keressük: {k}', `
    festészet: akvarell|freskó|olajkép
    szobrászat: mellszobor|lovas szobor|dombormű
    grafika: rézkarc|linómetszet|tusrajz
    építészet: katedrális|palota|kőhíd`);
  K('mu', 1, 4, 'Festék van a kilincsen. Melyik szín {k}?', `
    alapszín: piros|kék|sárga
    kevert szín: zöld|narancssárga|lila|barna`);
  P('mu', 1, 5, 'Kinek az eszköze ez? {a}', '', `ecset és festék=festő|véső és kalapács=szobrász|korong és agyag=fazekas|tű és cérna=szabó|gyalu és fűrész=asztalos|fényképezőgép=fotós|szövőszék=takács`);
  P('mu', 4, 8, 'Hol áll? {a}', '', `Eiffel-torony=Párizs|Colosseum=Róma|Sagrada Família=Barcelona|Országház és Lánchíd=Budapest|Parthenón=Athén|Big Ben=London|Brandenburgi kapu=Berlin|Szabadság-szobor=New York|Óriáskerék a Práterben=Bécs`);
  P('mu', 7, 8, 'Melyik stílus tartozik hozzá? {a}', '', `Claude Monet=impresszionizmus|Pablo Picasso=kubizmus|Salvador Dalí=szürrealizmus|Leonardo da Vinci=reneszánsz|Rembrandt=barokk|Gustav Klimt=szecesszió|Victor Vasarely=op-art`);
  P('en', 3, 8, 'Ki ő, vagy mi ez a zenében? „{a}”', '', `magas női hang=szoprán|mély női hang=alt|magas férfihang=tenor|mély férfihang=basszus|ugyanazt a dallamot egymás után kezdve éneklik=kánon|sokan énekelnek együtt=kórus|ő vezényli a zenekart=karmester|ő írja a zenét=zeneszerző|színpadi mű, amelyet énekelnek=opera|sok hangszeres együtt játszik=zenekar`);
  P('en', 2, 6, 'Hány ütésig tart, ha a negyed kotta egy ütés? {a}', '', `egész kotta=4|fél kotta=2|negyed kotta=1|pontozott fél kotta=3`);
  P('en', 6, 8, 'Melyik zenei korszakhoz tartozik? {a}', '', `Johann Sebastian Bach=barokk|Wolfgang Amadeus Mozart=bécsi klasszika|Liszt Ferenc=romantika|Bartók Béla=20. század`);
  S('en', 1, 5, `
    Hány vonalból áll egy kottasor?#öt#három#tíz#Ujjaid az egyik kezeden: ennyi vonal.
    Melyik jön a szolmizálásban: dó, ré, mi, …?#fá#lá#ti#Így megy: dó, ré, mi, fá, szó, lá, ti.
    Melyik hangszert szólaltatjuk meg vonóval?#a hegedűt#a dobot#a trombitát#Húrja is van.
    Melyik hangszerbe kell belefújni?#a furulyába#a zongorába#a triangulumba#A levegő szólaltatja meg.
    Mit mutat a szünetjel a kottában?#hogy csendben kell maradni#hogy hangosan kell énekelni#hogy vége a dalnak#A csend is a zene része.
    Milyen jel áll a kottasor elején?#violinkulcs#kérdőjel#nyíl#Kulcs, de nem ajtóhoz való.`);
  P('an', 6, 8, 'Hogyan mondják a detektívek angolul? „{a}”', 'Mit jelent magyarul? “{b}”', `nyomozó=detective|bizonyíték=evidence|gyanúsított=suspect|ujjlenyomat=fingerprint|tanú=witness|rejtély=mystery|nagyító=magnifying glass|titok=secret|lábnyom=footprint|térkép=map|kincs=treasure|jutalom=reward`);
  P('an', 7, 8, 'Mit jelent magyarul? “{a}”', '', `look for=keres|give up=felad|turn on=bekapcsol|turn off=kikapcsol|get up=felkel|look after=gondoskodik valakiről|put on=felvesz (ruhát)|find out=kiderít|come back=visszajön|run away=elfut|grow up=felnő`);
  P('an', 7, 8, 'Mi a harmadik alakja (past participle)? “{a}”', '', `go=gone|see=seen|take=taken|write=written|eat=eaten|do=done|give=given|speak=spoken|break=broken|know=known|begin=begun|drive=driven`);
  P('an', 6, 8, 'Mi a középfoka (comparative)? “{a}”', '', `good=better|bad=worse|far=further|big=bigger|happy=happier|interesting=more interesting|easy=easier|old=older`);
  P('an', 5, 7, 'Hány óra van? “{a}”', '', `half past three=3:30|quarter past two=2:15|quarter to five=4:45|ten o’clock=10:00|twenty past six=6:20|ten to eight=7:50`);
  P('an', 4, 7, 'Melyik sorszám ez angolul? {a}', '', `1.=first|2.=second|3.=third|5.=fifth|8.=eighth|9.=ninth|12.=twelfth|20.=twentieth`);
  K('an', 7, 8, 'Which sentence is in the {k}?', `
    present continuous: She is reading a note.|They are waiting outside.|I am looking for a key.
    past simple: We found a map.|He left at noon.|She opened the door.
    present perfect: I have lost my ticket.|She has just arrived.|They have never been here.
    present simple: He lives near the harbour.|Cats like milk.|I walk to school.`, 0);
  S('an', 7, 8, `
    Finish the note: “The letter ___ written yesterday.”#was#is#were#Szenvedő szerkezet, múlt idő, egy levél.
    Finish the note: “How ___ money do you have?”#much#many#any#A „money” nem megszámlálható.
    Finish the note: “How ___ keys are there?”#many#much#any#A kulcsokat meg lehet számolni.
    Finish the note: “She is the girl ___ found the map.”#who#which#where#Emberről van szó.
    Finish the note: “I am interested ___ history.”#in#on#at#Interested + egy kis szó: ugyanaz, mint „-ban”.
    Finish the note: “I ___ swim when I was six.”#could#can#will#A „can” múlt ideje kell.
    Finish the note: “If I ___ rich, I would travel.”#were#am#will be#Képzelt helyzet: If + múlt alak.
    Finish the note: “She enjoys ___.”#swimming#swim#to swimming#Az „enjoy” után -ing jön.
    Finish the note: “We have lived here ___ 2020.”#since#for#ago#Egy kezdőpont áll utána, nem időtartam.
    Finish the note: “He has been ill ___ two days.”#for#since#ago#Időtartam áll utána, nem kezdőpont.`);

  // ==================== SPANYOL OLDAL ====================
  T = []; const ES = {tabla: T, targy: {ny: '✏️ Lengua', ir: '📖 Lectura y literatura', ma: '🔢 Matemáticas', kt: '🌿 Conocimiento del medio', fo: '🌍 Geografía', to: '🏺 Historia', an: '🇬🇧 Inglés', en: '🎵 Música', mu: '🎨 Plástica'}};
  // --- lengua ---
  K('ny', 1, 1, '¿Qué palabra empieza por esta letra: {k}?', `
    M: mesa|mano|mono|miel|muñeca|manzana
    P: pato|pelota|pan|pez|puerta|piña
    S: sol|sapo|silla|sopa|seta|semana
    L: luna|lobo|leche|lápiz|libro|limón
    T: tomate|taza|tortuga|tigre|tren|tambor`, 0);
  K('ny', 1, 2, 'Buscamos una palabra con este número de sílabas: {k}', `
    1: sol|pan|tren|flor|pez|luz
    2: gato|mesa|árbol|libro|perro|playa
    3: camisa|tomate|ventana|pelota|zapato|caballo
    4: mariposa|bicicleta|chocolate|elefante|escalera`, 0);
  P('ny', 1, 3, '¿Cuál es el antónimo (lo contrario)? «{a}»', '', `grande=pequeño|frío=caliente|arriba=abajo|día=noche|rápido=lento|alegre=triste|largo=corto|abrir=cerrar|limpio=sucio|dentro=fuera|fuerte=débil|lleno=vacío|nuevo=viejo|fácil=difícil|encender=apagar|subir=bajar`);
  P('ny', 3, 5, '¿Cuál es un sinónimo? «{a}»', '', `bonito=hermoso|empezar=comenzar|contento=feliz|rápido=veloz|acabar=terminar|coche=automóvil|enfadado=enojado|valiente=audaz|camino=sendero|regalo=obsequio|mirar=observar|gritar=chillar|delgado=flaco|profesor=maestro`);
  K('ny', 2, 4, '¿Qué palabra es un {k}?', `
    sustantivo: mesa|perro|alegría|ciudad|nube|cuaderno|amistad
    verbo: correr|pensaba|cantan|escribimos|dormir|saltó
    adjetivo: alto|valiente|azul|simpática|ruidoso|estrecho`);
  K('ny', 4, 6, '¿Qué palabra es {k}?', `
    un adverbio: ayer|lejos|despacio|siempre|rápidamente|aquí
    una preposición: con|desde|hacia|sin|para|entre
    un pronombre personal: yo|ella|nosotros|vosotras|ellos|tú
    una conjunción: y|pero|ni|porque|aunque`);
  K('ny', 2, 4, 'En la nota falta una letra (_). ¿Qué palabra lleva {k}?', `
    «b»: _arco|a_uelo|escri_ir|sa_er|ca_allo|_otella
    «v»: _aca|hue_o|no_ela|_entana|a_ión|llu_ia`, 0);
  K('ny', 3, 5, 'En la nota falta una letra (_). ¿Qué palabra lleva {k}?', `
    «g»: _ente|_igante|reco_er|ima_en|_imnasio
    «j»: _irafa|via_e|tra_e|_efe|gara_e`, 0);
  K('ny', 4, 6, '¿Qué palabra es {k}?', `
    aguda: camión|reloj|café|pared|corazón|ciudad
    llana: árbol|mesa|lápiz|ventana|fácil|zapato
    esdrújula: pájaro|música|teléfono|brújula|médico|sábado`);
  K('ny', 2, 5, '¿Qué tipo de oración es? Buscamos una {k}', `
    enunciativa: Ayer llovió mucho.|El gato duerme en el banco.|Mañana vamos al museo.
    interrogativa: ¿Dónde está mi llave?|¿Quién ha pasado por aquí?|¿Cuántas huellas ves?
    exclamativa: ¡Qué bonito es este jardín!|¡Cuánta gente hay!
    imperativa: Abre la puerta, por favor.|Sigue las huellas.|Escribe tu nombre.`, 0);
  K('ny', 4, 6, '¿En qué tiempo está el verbo? Buscamos el {k}', `
    presente: canto|corremos|escriben|vives
    pretérito: cantó|comieron|escribieron|viviste
    futuro: cantaré|correremos|escribirán|vivirás`);
  K('ny', 5, 6, '«La valiente detective encontró una llave en el puerto». ¿Cuál es aquí {k}?', `
    el sujeto: la valiente detective
    el verbo: encontró
    el complemento directo: una llave
    el lugar: en el puerto`, 0);
  K('ny', 3, 5, '¿Qué palabra es {k}?', `
    compuesta: paraguas|sacapuntas|abrelatas|lavavajillas|girasol|telaraña
    un diminutivo: casita|perrito|florecilla|cochecito|gatito
    un aumentativo: perrazo|golazo|cochazo|casona`, 0);
  S('ny', 2, 4, `
    ¿Cuál está en orden alfabético?#abeja, burro, conejo#burro, abeja, conejo#conejo, abeja, burro#El abecedario empieza: a, b, c…
    ¿Cuál está en orden alfabético?#león, mono, oso#oso, león, mono#mono, oso, león#En orden: l, m, n, ñ, o.
    ¿Qué palabra se escribe con mayúscula?#sevilla#ciudad#calle#Los nombres propios llevan mayúscula.
    ¿Cómo se separa en sílabas «perro»?#pe-rro#per-ro#p-erro#La «rr» nunca se separa.
    ¿Cuál está bien escrito?#campo#canpo#kampo#Antes de p y b se escribe m.
    ¿Cuál está bien escrito?#hueso#ueso#gueso#Las palabras que empiezan por «hue-» llevan h.
    ¿Cuál es el plural de «pez»?#peces#pezes#pez#La z cambia a c delante de e.`);
  S('ny', 4, 6, `
    ¿Cuál está bien escrito?#Vamos a ver.#Vamos haber.#Vamos aver.#«Haber» es un verbo; aquí hay «a» + «ver».
    ¿Cuál está bien escrito?#Ahí hay un perro que dice ¡ay!#Hay ahí un perro que dice ¡hay!#Ay hay un perro que dice ¡ahí!#Ahí = lugar, hay = existe, ay = dolor.
    ¿Cuál está bien escrito?#No sé por qué lloras.#No sé porque lloras.#No se porqué lloras.#En las preguntas, también en las indirectas: por qué.
    ¿Cuál lleva tilde?#jardin#mesas#reloj#Es aguda y termina en n.
    ¿Cuál lleva tilde?#arbol#casa#joven#Es llana y no termina en vocal, n ni s.
    ¿Cuál es el prefijo de «deshacer»?#des-#-cer#ha-#Va delante y aquí significa «lo contrario».`);
  // --- literatura ---
  P('ir', 1, 3, '¿A qué cuento lleva esta pista? «{a}»', '', `una capa roja y una cesta=Caperucita Roja|tres casas: de paja, de madera y de ladrillo=Los tres cerditos|una casa de dulce en el bosque=Hansel y Gretel|un zapato de cristal=La Cenicienta|siete camas pequeñas y una manzana=Blancanieves|un pajarito gris y diferente=El patito feo|un animal con botas=El gato con botas|un guisante debajo de los colchones=La princesa y el guisante|un sueño de cien años=La bella durmiente|cuatro animales que quieren ser músicos=Los músicos de Bremen`);
  P('ir', 1, 3, 'Se ha borrado el final del verso. ¿Qué palabra rima con «{a}»?', '', `ratón=camión|luna=cuna|gato=zapato|estrella=botella|pino=molino|caracola=amapola|flor=color|ventana=campana|perro=cerro|abeja=oveja`);
  P('ir', 3, 6, '¿Qué significa esta expresión? «{a}»', '', `Estar en las nubes=Estar distraído|Ser pan comido=Ser muy fácil|Meter la pata=Equivocarse|Tener mala uva=Tener mal carácter|Costar un ojo de la cara=Ser muy caro|Ponerse las pilas=Empezar a esforzarse|Echar una mano=Ayudar|No pegar ojo=No dormir nada|Dar en el clavo=Acertar|Estar hecho polvo=Estar muy cansado|Llover a cántaros=Llover muchísimo|Tirar la toalla=Rendirse`);
  P('ir', 3, 5, '¿Cómo termina el refrán? «{a}…»', '', `A quien madruga,=Dios le ayuda.|Más vale pájaro en mano=que ciento volando.|Perro ladrador,=poco mordedor.|En boca cerrada=no entran moscas.|Dime con quién andas=y te diré quién eres.|A caballo regalado=no le mires el diente.|Ojos que no ven,=corazón que no siente.|En abril,=aguas mil.|Quien mucho abarca,=poco aprieta.`);
  P('ir', 5, 6, '¿Quién lo escribió? «{a}»', '¿Qué obra escribió {b}?', `Don Quijote de la Mancha=Miguel de Cervantes|Platero y yo=Juan Ramón Jiménez|Canción del pirata=José de Espronceda|Marinero en tierra=Rafael Alberti|El principito=Antoine de Saint-Exupéry|Bodas de sangre=Federico García Lorca|Rimas y leyendas=Gustavo Adolfo Bécquer|Campos de Castilla=Antonio Machado|Fuenteovejuna=Lope de Vega`);
  P('ir', 4, 6, '¿Qué tipo de texto es? «{a}»', '', `los animales hablan y al final hay una moraleja=fábula|explica con dioses cómo nació el mundo=mito|mezcla un lugar real con algo maravilloso=leyenda|se escribe para representarlo en un escenario=teatro|está escrito en versos=poema|cuenta la vida de una persona real=biografía|una historia larga con muchos capítulos=novela|explica cómo se cocina un plato=receta|cuenta hechos actuales en un periódico=noticia|alguien escribe lo que le pasa cada día=diario`);
  K('ir', 4, 6, '¿En qué frase hay {k}?', `
    una personificación: El viento susurra mi nombre.|La luna sonríe.|El río canta.|Las flores bailan.
    una comparación: Es rápido como un rayo.|Tus ojos brillan como estrellas.|Blanco como la nieve.
    una onomatopeya: El reloj hace tictac.|¡Pum!, se cerró la puerta.|El pollito dice pío, pío.`, 0);
  S('ir', 2, 4, `
    ¿Cómo suelen empezar los cuentos?#Érase una vez…#Colorín, colorado…#Estimado señor:#Buscamos el principio, no el final.
    ¿Cómo se llama cada línea de un poema?#verso#párrafo#capítulo#Varios juntos forman una estrofa.
    ¿Qué signo empieza un diálogo?#la raya (—)#el punto (.)#la coma (,)#Va delante de lo que dice el personaje.
    ¿Quién cuenta la historia?#el narrador#el índice#la portada#Su nombre viene de «narrar».`);
  // --- matemáticas ---
  K('ma', 1, 3, '¿Qué número es {k}?', `
    par: 14|28|36|50|72|94|8|60
    impar: 15|27|33|49|71|95|9|61`, 0);
  K('ma', 5, 6, '¿Qué número es {k}?', `
    primo: 13|17|23|29|31|37|41|47
    un cuadrado perfecto: 16|25|36|49|64|81|121|144
    múltiplo de 10: 20|50|70|110|130|150`, 0);
  P('ma', 5, 6, '¿Qué es lo mismo que {a}?', '', `1/2=50 %|1/4=25 %|3/4=75 %|1/5=20 %|1/10=10 %|2/5=40 %|3/5=60 %|4/5=80 %|9/10=90 %|3/10=30 %`);
  P('ma', 2, 4, '¿Cuánto es? {a}', '', `1 m=100 cm|1 kg=1000 g|1 hora=60 minutos|1 día=24 horas|1 dm=10 cm|1 semana=7 días|1 cm=10 mm|1 año=12 meses|1 km=1000 m|1 litro=10 dl`);
  P('ma', 2, 4, '¿Qué figura es? «{a}»', '', `tiene tres lados=triángulo|tiene cuatro lados iguales y cuatro ángulos rectos=cuadrado|es plana y no tiene ningún vértice=círculo|tiene seis caras cuadradas iguales=cubo|rueda en todas las direcciones=esfera|es plana y tiene cinco vértices=pentágono|tiene dos bases circulares=cilindro|tiene una punta y una base circular=cono`);
  K('ma', 4, 6, '¿Qué ángulo es? Buscamos uno {k}', `
    agudo: 25°|40°|68°|85°|12°
    recto: 90°
    obtuso: 95°|120°|145°|170°|110°
    llano: 180°`);
  // --- medio ---
  K('kt', 1, 2, '¿Dónde vive el animal? Buscamos: {k}', `
    en el agua: delfín|tiburón|pulpo|sardina|medusa
    en el bosque: ciervo|zorro|ardilla|búho|jabalí
    en la granja: gallina|vaca|cerdo|oveja|burro`);
  K('kt', 1, 2, '¿De qué estación habla? Buscamos: {k}', `
    invierno: los días son los más cortos|llevamos bufanda y guantes|puede nevar en la montaña
    primavera: salen las flores|vuelven las golondrinas|brotan hojas nuevas
    verano: los días son los más largos|comemos sandía|hace mucho calor y vamos a la playa
    otoño: caen las hojas|recogemos castañas|se hace la vendimia`, 0);
  K('kt', 1, 3, '¿Con qué sentido lo notamos? Buscamos: {k}', `
    la vista: el arcoíris|el color del cartel|la luz del faro
    el oído: las campanas|el timbre|el canto de un pájaro
    el olfato: el perfume de una rosa|el olor a pan recién hecho|el olor a humo
    el gusto: el sabor ácido del limón|el sabor dulce del helado
    el tacto: el agua fría|una manta suave`, 0);
  K('kt', 2, 5, '¿Qué animal es {k}?', `
    un mamífero: ballena|murciélago|caballo|ratón|lobo|delfín
    un ave: pingüino|avestruz|águila|cigüeña|gorrión
    un reptil: tortuga|serpiente|lagartija|cocodrilo
    un anfibio: rana|sapo|salamandra|tritón
    un pez: trucha|tiburón|atún|sardina
    un insecto: hormiga|abeja|mariposa|mosquito|escarabajo`);
  K('kt', 2, 4, '¿Cómo se alimenta? Buscamos un animal {k}', `
    herbívoro: conejo|vaca|ciervo|jirafa|oveja
    carnívoro: león|lobo|águila|tiburón|lince
    omnívoro: oso pardo|jabalí|cerdo|ser humano`);
  K('kt', 2, 4, '¿Cómo nace? Buscamos un animal {k}', `
    ovíparo: gallina|tortuga|rana|serpiente de agua|pingüino
    vivíparo: perro|caballo|delfín|elefante|gato`);
  K('kt', 3, 5, '¿En qué estado está? Buscamos algo {k}', `
    sólido: hielo|piedra|madera|hierro
    líquido: leche|aceite|agua de lluvia|zumo
    gaseoso: vapor de agua|aire|oxígeno`);
  P('kt', 2, 4, '¿Qué parte de la planta es? «{a}»', '', `toma el agua del suelo=raíz|sostiene la planta y lleva el agua=tallo|fabrica alimento con la luz del sol=hoja|atrae a las abejas con su color=flor|protege las semillas=fruto|de ella nace una planta nueva=semilla`);
  P('kt', 3, 6, '¿Qué órgano es? «{a}»', '', `bombea la sangre=corazón|con ellos respiramos=pulmones|con él pensamos=cerebro|allí llega primero la comida=estómago|filtran la sangre y forman la orina=riñones|allí se absorben los nutrientes=intestino delgado|cubre y protege el cuerpo=piel|produce la bilis=hígado`);
  K('kt', 5, 6, '¿A qué aparato pertenece? Buscamos: {k}', `
    circulatorio: arteria|vena|capilar|corazón
    respiratorio: tráquea|bronquio|alvéolo|pulmón
    digestivo: esófago|estómago|intestino grueso|boca
    locomotor: fémur|bíceps|rótula|cráneo`);
  K('kt', 4, 6, '¿Qué fuente de energía es {k}?', `
    renovable: sol|viento|agua de un embalse|calor del interior de la Tierra
    no renovable: petróleo|carbón|gas natural|uranio`);
  K('kt', 5, 6, 'En una cadena alimentaria, ¿quién es {k}?', `
    productor: hierba|encina|alga|trigo
    consumidor: conejo|zorro|saltamontes|águila
    descomponedor: seta|bacteria del suelo|moho`);
  K('kt', 5, 6, '¿Qué cambio es? Buscamos un cambio {k}', `
    químico: se quema un papel|se oxida un clavo|la leche se vuelve agria
    físico: se derrite el hielo|se rompe un vaso|se disuelve el azúcar`, 0);
  K('kt', 4, 6, '¿Qué material {k}?', `
    conduce la electricidad: cobre|hierro|aluminio|plata
    es aislante: goma|plástico|vidrio|madera seca|corcho`);
  S('kt', 2, 4, `
    ¿Por dónde sale el sol?#por el este#por el oeste#por el norte#Se pone por el oeste.
    ¿Qué señala la brújula?#el norte#la hora#la temperatura#Ayuda a orientarse en el campo.
    ¿Dónde tiramos el papel?#en el contenedor azul#en el amarillo#en el verde#El verde es para el vidrio.
    ¿Dónde tiramos una botella de plástico?#en el contenedor amarillo#en el azul#en el verde#También van ahí las latas y los briks.
    ¿Con qué se mide la temperatura?#con un termómetro#con una balanza#con una regla#Su nombre empieza por «termo-».
    ¿En qué se convierte el agua al congelarse?#en hielo#en vapor#en lluvia#Mira en el congelador.
    ¿A qué número llamamos en una emergencia?#112#212#100#Es el mismo en toda Europa.`);
  S('kt', 5, 6, `
    ¿Cuánto tarda la Tierra en dar la vuelta al Sol?#un año#un día#un mes#Por eso hay estaciones.
    ¿Por qué hay día y noche?#porque la Tierra gira sobre sí misma#porque el Sol se apaga#porque la Luna tapa el Sol#Una vuelta dura 24 horas.
    ¿Cuál es el planeta más grande del sistema solar?#Júpiter#la Tierra#Marte#Es un gigante gaseoso.
    ¿Qué fuerza nos mantiene en el suelo?#la gravedad#el viento#el magnetismo#Si sueltas una pelota, cae.
    ¿Qué gas producen las plantas en la fotosíntesis?#oxígeno#humo#helio#Nosotros lo respiramos.
    ¿Qué máquina simple es un balancín?#una palanca#una polea#un tornillo#Tiene un punto de apoyo.
    ¿Cómo separas la arena del agua?#con un filtro#con un imán#con una lupa#La arena no se disuelve.
    ¿Cómo recuperas la sal del agua salada?#evaporando el agua#con un filtro de papel#con un imán#La sal disuelta pasa por el filtro.`);
  // --- geografía ---
  P('fo', 5, 6, '¿Cuál es la capital? {a}', '¿De qué país es capital {b}?', `Francia=París|Portugal=Lisboa|Italia=Roma|Alemania=Berlín|Grecia=Atenas|Austria=Viena|Bélgica=Bruselas|Polonia=Varsovia|Suecia=Estocolmo|Irlanda=Dublín|Hungría=Budapest|Marruecos=Rabat|Países Bajos=Ámsterdam|Dinamarca=Copenhague`);
  P('fo', 4, 6, '¿Dónde está su capital? {a}', '', `Andalucía=Sevilla|Aragón=Zaragoza|Cataluña=Barcelona|Comunidad Valenciana=Valencia|Galicia=Santiago de Compostela|Asturias=Oviedo|Cantabria=Santander|Extremadura=Mérida|Castilla-La Mancha=Toledo|La Rioja=Logroño|Navarra=Pamplona|Islas Baleares=Palma|Región de Murcia=Murcia`);
  K('fo', 4, 6, 'Busca en el mapa. Este nombre es {k}:', `
    un río: Ebro|Tajo|Guadalquivir|Duero|Guadiana|Miño
    una cordillera: Pirineos|Cordillera Cantábrica|Sistema Central|Sierra Morena
    una isla: Tenerife|Mallorca|Ibiza|Lanzarote|Menorca`);
  K('fo', 5, 6, '¿Qué país está en {k}?', `
    Europa: Portugal|Noruega|Polonia|Grecia|Irlanda
    Asia: Japón|India|Vietnam|Mongolia
    África: Kenia|Egipto|Marruecos|Senegal
    América: Perú|Canadá|México|Argentina`);
  S('fo', 4, 6, `
    ¿Cuál es el pico más alto de España?#el Teide#el Mulhacén#el Aneto#Está en una isla y es un volcán.
    ¿Cuál es el río más largo de la península ibérica?#el Tajo#el Ebro#el Guadalquivir#Desemboca en Lisboa.
    ¿Qué mar baña Valencia?#el Mediterráneo#el Cantábrico#el Rojo#También baña Barcelona y Málaga.
    ¿Cuál es el océano más grande?#el Pacífico#el Atlántico#el Índico#Está entre Asia y América.
    ¿Con qué país limita España al oeste?#con Portugal#con Francia#con Italia#Comparten la península ibérica.
    ¿Cuántas comunidades autónomas tiene España?#17#50#12#Las provincias son 50.`);
  // --- historia ---
  K('to', 4, 6, '¿De qué época es? Buscamos: {k}', `
    Prehistoria: una pintura rupestre|un hacha de piedra|el descubrimiento del fuego
    Edad Antigua: un acueducto romano|una pirámide|un gladiador
    Edad Media: un caballero con armadura|un castillo con foso|la Alhambra
    Edad Contemporánea: un ordenador|una fábrica con luz eléctrica|un cohete a la Luna`);
  P('to', 5, 6, '¿Cuándo ocurrió? {a}', '', `el primer viaje de Colón a América=1492|la primera Constitución española, «la Pepa»=1812|la Constitución española actual=1978|llegada de los musulmanes a la Península=711|entrada de España en la Comunidad Europea=1986|la llegada del ser humano a la Luna=1969|inicio de la guerra civil española=1936`);
  P('to', 5, 6, '¿De quién habla? «{a}»', '', `llegó a América en 1492=Cristóbal Colón|reina de Castilla que apoyó aquel viaje=Isabel la Católica|completó la primera vuelta al mundo=Juan Sebastián Elcano|escribió el Quijote=Miguel de Cervantes|estudió las neuronas y ganó el Nobel=Santiago Ramón y Cajal|defendió el voto de las mujeres en España=Clara Campoamor|pintó Las meninas=Diego Velázquez`);
  K('to', 4, 6, '¿De qué pueblo es? Buscamos: {k}', `
    Egipto: una momia|un faraón|los jeroglíficos
    Grecia: los primeros Juegos Olímpicos|el dios Zeus|el Partenón
    Roma: una legión|el Coliseo|las termas|Julio César`);
  S('to', 4, 6, `
    ¿Qué construyeron los romanos para llevar agua?#acueductos#molinos#castillos#En Segovia hay uno muy famoso.
    ¿En qué siglo está el año 1492?#en el siglo XV#en el siglo XIV#en el siglo XVI#De 1401 a 1500.
    ¿Qué inventó Gutenberg?#la imprenta moderna#la máquina de vapor#la brújula#Desde entonces los libros no se copian a mano.
    ¿Qué descubrimiento permitió empezar a cocinar?#el fuego#la rueda#la escritura#También daba luz y calor.
    ¿Qué es un museo arqueológico?#un lugar con objetos muy antiguos#una tienda de juguetes#un parque de animales#Los arqueólogos los encuentran bajo la tierra.
    ¿Con qué invento empieza la Historia?#con la escritura#con el fuego#con la rueda#Lo anterior se llama Prehistoria.`);
  // --- inglés ---
  P('an', 1, 3, '¿Cómo se dice en inglés? «{a}»', '¿Qué significa? “{b}”', `perro=dog|gato=cat|casa=house|libro=book|manzana=apple|azul=blue|rojo=red|verde=green|hermana=sister|hermano=brother|escuela=school|puerta=door|ventana=window|pan=bread|agua=water|pájaro=bird|silla=chair|sol=sun|amigo=friend|leche=milk`);
  P('an', 1, 4, '¿Qué número es en inglés? {a}', '', `7=seven|8=eight|11=eleven|12=twelve|13=thirteen|15=fifteen|20=twenty|30=thirty|50=fifty|100=one hundred`);
  P('an', 3, 5, 'What is the opposite of “{a}”?', '', `big=small|hot=cold|fast=slow|happy=sad|old=young|open=closed|full=empty|clean=dirty|long=short|early=late|easy=difficult`);
  P('an', 5, 6, '¿Cuál es el pasado (past simple)? “{a}”', '', `go=went|see=saw|take=took|find=found|write=wrote|come=came|buy=bought|eat=ate|run=ran|think=thought|have=had|give=gave`);
  K('an', 2, 5, 'Which word belongs here: {k}?', `
    clothes: jacket|scarf|trousers|shoes|hat
    food: cheese|sandwich|soup|rice|butter
    jobs: doctor|teacher|baker|pilot|farmer
    animals: tiger|bear|sheep|snake|monkey`);
  S('an', 3, 6, `
    Finish the note: “She ___ my sister.”#is#are#am#Con she siempre va la misma forma: is.
    Finish the note: “They ___ in the park.”#are#is#am#They = ellos: son varios.
    Finish the note: “There ___ two cats on the roof.”#are#is#am#Two cats: más de uno.
    Finish the note: “I ___ got a map.”#have#has#am#I have got, he has got.
    Finish the note: “The key is ___ the box.” (dentro de la caja)#in#on#under#Está dentro, no encima.
    Finish the note: “The cat is ___ the table.” (debajo de la mesa)#under#on#in#Se esconde debajo.
    Finish the note: “He ___ to school every day.”#goes#go#going#Con he, she, it se añade -es o -s.`);
  // --- música y plástica ---
  K('en', 1, 6, '¿Qué instrumento es de {k}?', `
    cuerda: violín|guitarra|violonchelo|arpa|contrabajo
    viento: flauta|trompeta|clarinete|saxofón
    percusión: tambor|platillos|triángulo|castañuelas`);
  P('en', 3, 6, '¿Qué significa en la partitura? «{a}»', '', `piano=suave|forte=fuerte|crescendo=cada vez más fuerte|allegro=rápido|largo=muy lento|staccato=notas cortas y separadas|legato=notas unidas|diminuendo=cada vez más suave`);
  P('en', 5, 6, '¿Quién lo compuso? {a}', '', `Las cuatro estaciones=Antonio Vivaldi|Himno de la alegría=Ludwig van Beethoven|El amor brujo=Manuel de Falla|La flauta mágica=Wolfgang Amadeus Mozart|Concierto de Aranjuez=Joaquín Rodrigo|Suite Iberia=Isaac Albéniz`);
  P('mu', 1, 4, '¿Qué color sale si mezclas {a}?', '', `azul y amarillo=verde|rojo y amarillo=naranja|rojo y azul=morado|rojo y blanco=rosa|negro y blanco=gris`);
  K('mu', 1, 5, '¿Qué color es {k}?', `
    cálido: rojo|naranja|amarillo
    frío: azul|verde|turquesa`);
  P('mu', 4, 6, '¿Quién lo creó? {a}', '', `Las meninas=Diego Velázquez|Guernica=Pablo Picasso|La Sagrada Familia=Antoni Gaudí|La Gioconda=Leonardo da Vinci|La noche estrellada=Vincent van Gogh|La persistencia de la memoria=Salvador Dalí|El 3 de mayo en Madrid=Francisco de Goya|El Pensador=Auguste Rodin`);
  // 1232c: más preguntas donde había pocas (plástica, música, inglés de 5.º y 6.º)
  P('mu', 4, 6, '¿Qué palabra del taller es? «{a}»', '', `pintura hecha con agua y colores=acuarela|pintura sobre una pared húmeda=fresco|imagen de una persona=retrato|cuadro de objetos colocados=bodegón|cuadro de la naturaleza=paisaje|imagen hecha con piedrecitas=mosaico|retrato que el artista hace de sí mismo=autorretrato|escultura que sobresale del fondo=relieve|primer dibujo rápido=boceto`);
  K('mu', 3, 6, '¿A qué arte pertenece? Buscamos: {k}', `
    pintura: una acuarela|un fresco|un cuadro al óleo
    escultura: un busto|una estatua a caballo|un relieve
    arquitectura: una catedral|un palacio|un puente de piedra`);
  K('mu', 1, 4, 'Hay pintura en el picaporte. ¿Qué color es {k}?', `
    primario: rojo|azul|amarillo
    secundario: verde|naranja|morado`);
  P('mu', 1, 4, '¿Quién usa esto? {a}', '', `pincel y pinturas=pintor|cincel y martillo=escultor|torno y barro=alfarero|aguja e hilo=sastre|sierra y madera=carpintero|cámara de fotos=fotógrafo|telar=tejedor`);
  P('mu', 3, 6, '¿En qué ciudad está? {a}', '', `la Alhambra=Granada|la Sagrada Familia=Barcelona|el acueducto romano más famoso de España=Segovia|la Giralda=Sevilla|la Mezquita-Catedral=Córdoba|el Museo Guggenheim más famoso de España=Bilbao|el Museo del Prado=Madrid|la torre Eiffel=París|el Coliseo=Roma|el Partenón=Atenas|el Big Ben=Londres`);
  P('en', 3, 6, '¿Quién o qué es en la música? «{a}»', '', `voz aguda de mujer=soprano|voz grave de mujer=contralto|voz aguda de hombre=tenor|voz grave de hombre=bajo|cantan la misma melodía, pero empiezan uno tras otro=canon|muchas personas cantan juntas=coro|dirige la orquesta=director|escribe la música=compositora|obra de teatro cantada=ópera|muchos instrumentos tocan juntos=orquesta`);
  P('en', 2, 6, '¿Cuántos tiempos dura, si la negra vale uno? {a}', '', `la redonda=4|la blanca=2|la negra=1|la blanca con puntillo=3`);
  P('en', 3, 6, '¿De dónde es típico este baile? {a}', '', `la sardana=Cataluña|la muñeira=Galicia|las sevillanas=Andalucía|el chotis=Madrid|la jota más famosa=Aragón`);
  S('en', 1, 5, `
    ¿Cuántas líneas tiene un pentagrama?#cinco#tres#diez#«Penta» significa ese número.
    ¿Qué nota sigue: do, re, mi, …?#fa#la#si#La escala: do, re, mi, fa, sol, la, si.
    ¿Qué instrumento se toca con arco?#el violín#el tambor#la trompeta#También tiene cuerdas.
    ¿En qué instrumento hay que soplar?#en la flauta#en la guitarra#en el triángulo#El aire lo hace sonar.
    ¿Qué indica un silencio en la partitura?#que hay que callar un momento#que hay que cantar fuerte#que termina la canción#El silencio también es parte de la música.
    ¿Qué signo está al principio del pentagrama?#la clave de sol#un signo de pregunta#una flecha#Se llama como una nota.`);
  P('an', 5, 6, '¿Cómo lo dicen los detectives en inglés? «{a}»', '¿Qué significa? “{b}”', `detective=detective|pista=clue|prueba=evidence|sospechoso=suspect|huella dactilar=fingerprint|testigo=witness|misterio=mystery|lupa=magnifying glass|secreto=secret|huella de pie=footprint|mapa=map|tesoro=treasure`);
  P('an', 5, 6, '¿Qué hora es? “{a}”', '', `half past three=3:30|quarter past two=2:15|quarter to five=4:45|ten o’clock=10:00|twenty past six=6:20|ten to eight=7:50`);
  P('an', 4, 6, '¿Cómo se dice en inglés? {a}', '', `primero=first|segundo=second|tercero=third|quinto=fifth|octavo=eighth|noveno=ninth|duodécimo=twelfth`);
  P('an', 5, 6, '¿Cuál es el comparativo? “{a}”', '', `good=better|bad=worse|far=further|big=bigger|happy=happier|interesting=more interesting|easy=easier|old=older`);
  P('an', 4, 6, '¿Qué mes es en inglés? {a}', '', `enero=January|febrero=February|marzo=March|abril=April|junio=June|julio=July|agosto=August|octubre=October|diciembre=December`);
  K('an', 5, 6, 'Which sentence is in the {k}?', `
    present continuous: She is reading a note.|They are waiting outside.|I am looking for a key.
    past simple: We found a map.|He left at noon.|She opened the door.
    present simple: He lives near the harbour.|Cats like milk.|I walk to school.`, 0);
  S('an', 5, 6, `
    Finish the note: “How ___ keys are there?”#many#much#any#Las llaves se pueden contar.
    Finish the note: “How ___ water do you need?”#much#many#any#El agua no se cuenta por unidades.
    Finish the note: “There ___ a cat here yesterday.”#was#is#were#Fue ayer, y era un solo gato.
    Finish the note: “I ___ swim when I was six.”#could#can#will#Es el pasado de «can».
    Finish the note: “She is ___ to visit the museum tomorrow.”#going#go#goes#Un plan: to be + going to.
    Finish the note: “This tower is ___ than that one.”#taller#tall#the tallest#Comparamos dos cosas.
    Finish the note: “Did you ___ the map?”#find#found#finding#Después de «did», el verbo no cambia.
    Finish the note: “My birthday is ___ May.”#in#on#at#Con los meses se usa siempre esta.`);
  return {HU, ES};
})();
if (typeof module !== 'undefined') module.exports = window.REJT_ADAT;
