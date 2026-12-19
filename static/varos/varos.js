(async function () {
const CFG = window.VAROS_CFG || null;   // a próba oldalon a szerver tölti ki (évfolyam, tantárgyak, chat cím)
const THREE = await import(CFG ? CFG.three : URL.createObjectURL(new Blob([document.getElementById('threesrc').textContent], {type: 'text/javascript'})));
const $ = id => document.getElementById(id);

// ===================== SZÖVEGEK (HU / ES) =====================
const T = {
  hu: {title: 'TutorIA-város · váz 23', coins: 'Érme', demo: 'Működési váz – egyszerű próbaformák; a végleges város 3D-modellekből készül',
    help: 'Nyilak vagy a bal alsó kör húzása: mozgás · vagy koppints oda, ahova mennél', kidGo: 'Tanulni megyek!', busGo: n => `🚌 Felszállok a ${n}-es buszra (jegy: 2 érme)`, busWhere: 'Hova utazol?', busWait: 'Várd meg a buszt a megállóban! 🚏', busOn: 'Felszálltál, a jegy 2 érme. Jó utat! 🚌', busArrived: n => `Megérkeztél: ${n} 🚌`, noMoney: 'Nincs elég pénzed a jegyre.', enter: 'Belépek', exit: 'Kilépés a városba', computers: 'Számítógépek', pcSoon: 'Itt hamarosan a számítógépen is tanulhatsz!', lend: 'Kölcsönzés', lendSoon: 'Szia! Hamarosan könyvet is kölcsönözhetsz, és hazaviheted.', libHi: 'Szia! Sétálj az olvasóasztalhoz vagy a számítógépekhez, és ott válaszd ki, mit tanulsz.',
    where: 'Hova menjek?', close: 'Bezárás', ai: '🤖 AI-tanító', send: 'Küldés', ph: 'Írj a tanítónak…',
    mock: 'A kész változatban itt a valódi TutorIA-tanító válaszol, a kerettanterv szerint, írásban vagy hangosan.',
    eye: '👁️ Szemnézet', drone: 'Drónnézet', album: '📒 Album', start: 'Indulás a városba', grade: 'Hányadik osztályos vagy?', gradeN: n => `${n}. osztály`,
    mode: 'Hogyan tanulsz ma?', cityMode: '🏙️ Városban tanulok', plainMode: '📘 Sima tanulás',
    plainMsg: 'Sima tanulás: a kész változatban itt a mostani TutorIA-tanulóoldal nyílik meg, ugyanazokkal a leckékkel.',
    today: 'Itt ezeket tanulhatod:', next: s => `▶ Itt indul a(z) ${s} következő leckéje, a mostani tanítóval (a próbaoldalon kötjük be).`,
    goodSticker: 'Ügyes! ✅ (Érme a teljes leckéért jár – az órán.)', voiceLesson: '🎙️ Hangos óra', chatLesson: '💬 Írásos óra', whichLang: 'Melyik nyelvet tanulod?', backCity: 'Vissza a városba', closed: (s, g) => `Ez az épület ${g}. osztálytól nyílik (${s}).`, explore: g => `🔭 Felfedező sarok! Az igazi óra itt ${g}. osztálytól kezdődik – addig nézz körül, érdekességek várnak.`, moreFact: 'Még egy érdekességet! 💡', nothere: 'Ebben az évfolyamban itt most nincs tantárgy.',
    quick: 'Gyors próba:', good: 'Ügyes! +', again: 'Majdnem! Gondold végig még egyszer.', done: 'Ezt már megoldottad. 🙂',
    shopHi: 'Szia! Mit vennél? Gondold meg, mire költöd az érméidet!', buy: 'Megveszem', nomoney: 'Ehhez most nincs elég érméd.',
    pack: 'Kártyatasak', bread: 'Kenyér', apple: 'Alma', candy: 'Cukorka', milk: 'Tej',
    bought: x => `Megvetted: ${x}.`, healthy: 'Jó választás, ez egészséges! 💪', sweet: 'Finom, de csak néha – a cukor nem tesz jót a fogaknak. 🦷',
    newCard: 'Új kártya!', stick: 'Beragasztom az albumba', stuck: 'Beragasztva! 📒', albumT: 'Gyűjtőalbum', empty: '?',
    lifeT: 'Esti bevásárlás (pénzbeosztás)', life: 'Anya kért kenyeret és tejet estére. Ennyi érméd van – mire jut?', lifeOk: 'Ügyes! Megvan, ami kellett, és maradt is. +3 érme 🪙',
    pocket: 'Kezdő zsebpénz: 15 érme'},
  es: {title: 'Ciudad TutorIA · esqueleto 12', coins: 'Monedas', demo: 'Esqueleto de prueba – formas simples; la ciudad final usará modelos 3D',
    help: 'Flechas o arrastra el círculo de abajo: moverse · o toca donde quieras ir', kidGo: '¡Voy a aprender!', busGo: n => `🚌 Subo al autobús ${n} (billete: 2 monedas)`, busWhere: '¿A dónde viajas?', busWait: '¡Espera el autobús en la parada! 🚏', busOn: '¡Has subido, el billete cuesta 2 monedas. ¡Buen viaje! 🚌', busArrived: n => `Has llegado: ${n} 🚌`, noMoney: 'No tienes dinero suficiente para el billete.', enter: 'Entrar', exit: 'Salir a la ciudad', computers: 'Ordenadores', pcSoon: '¡Pronto podrás aprender también en el ordenador!', lend: 'Préstamo', lendSoon: '¡Hola! Pronto podrás llevarte libros prestados a casa.', libHi: '¡Hola! Camina hasta la mesa de lectura o los ordenadores y elige allí qué aprendes.',
    where: '¿Adónde voy?', close: 'Cerrar', ai: '🤖 Profesor IA', send: 'Enviar', ph: 'Escribe al profesor…',
    mock: 'En la versión final aquí responde el profesor real de TutorIA, según el currículo, por escrito o en voz alta.',
    eye: '👁️ Primera persona', drone: 'Vista dron', album: '📒 Álbum', start: 'Entrar en la ciudad', grade: '¿En qué curso estás?', gradeN: n => `${n}º de Primaria`,
    mode: '¿Cómo aprendes hoy?', cityMode: '🏙️ Aprendo en la ciudad', plainMode: '📘 Aprendizaje normal',
    plainMsg: 'Aprendizaje normal: en la versión final aquí se abre la página actual de TutorIA, con las mismas lecciones.',
    today: 'Aquí puedes aprender:', next: s => `▶ Aquí empieza la siguiente lección de ${s}, con el profesor actual (se conecta en la página de pruebas).`,
    goodSticker: '¡Muy bien! ✅ (Las monedas se ganan al completar una lección entera, en clase.)', voiceLesson: '🎙️ Clase con voz', chatLesson: '💬 Clase escrita', whichLang: '¿Qué idioma estudias?', backCity: 'Volver a la ciudad', closed: (s, g) => `Este edificio se abre a partir de ${g}º (${s}).`, explore: g => `🔭 ¡Rincón explorador! La clase de verdad aquí empieza en ${g}º; mientras tanto, descubre curiosidades.`, moreFact: '¡Otra curiosidad! 💡', nothere: 'En este curso aquí no hay asignatura.',
    quick: 'Prueba rápida:', good: '¡Muy bien! +', again: '¡Casi! Piénsalo otra vez.', done: 'Esto ya lo has resuelto. 🙂',
    shopHi: '¡Hola! ¿Qué quieres comprar? ¡Piensa bien en qué gastas tus monedas!', buy: 'Comprar', nomoney: 'Ahora no tienes monedas suficientes.',
    pack: 'Sobre de cartas', bread: 'Pan', apple: 'Manzana', candy: 'Caramelos', milk: 'Leche',
    bought: x => `Has comprado: ${x}.`, healthy: '¡Buena elección, es sano! 💪', sweet: 'Rico, pero solo a veces: el azúcar no es bueno para los dientes. 🦷',
    newCard: '¡Carta nueva!', stick: 'Pegar en el álbum', stuck: '¡Pegada! 📒', albumT: 'Álbum de cartas', empty: '?',
    lifeT: 'Compra de la tarde (administrar el dinero)', life: 'Mamá pidió pan y leche para la cena. Mira tus monedas: ¿te alcanza?', lifeOk: '¡Muy bien! Tienes lo necesario y te sobra. +3 monedas 🪙',
    pocket: 'Paga inicial: 15 monedas'}
};
Object.assign(T.hu, {cityName: 'TutorIA-város', citySub: 'Sétálj be az épületekbe, és ott tanulj!', cityModeS: 'séta a városban, épületekben tanulsz', plainModeS: 'a megszokott TutorIA-leckék', many: 'Ez már a sokadik édesség ma… a gyomrod és a fogaid is pihennének. 🙂', needT: '🧾 Ma estére kell:', dinner: '🍽️ Vacsora (nap vége)', dinnerOk: 'Kész a vacsora! Ügyesen beosztottad a pénzed. +3 érme 🪙', dinnerMiss: x => `Ma hiányzik a vacsorához: ${x}. Semmi baj, ez gyakorlás! Holnap előbb az élelmiszert vegyük meg, utána jöhet a többi.`,
  plate: (h, s) => `A mai tányérod: ${h} egészséges, ${s} édesség.` + (s > h ? ' Holnap legyen több gyümölcs és zöldség! 🍎' : ' Szép! 💪'), newDay: n => `☀️ ${n}. nap – zsebpénz: +5 érme`,
  warnBuy: (x, need) => `Várj csak! Ha most megveszed: ${x}, lehet, hogy nem marad pénzed estére (${need}). Biztos?`, yesBuy: 'Mégis megveszem', noBuy: 'Inkább nem', wise: 'Okos döntés! 👍',
  wear: 'Felveszed? Jól áll! 😎', eggs: 'Tojás', cheese: 'Sajt', carrot: 'Répa', tomato: 'Paradicsom', banana: 'Banán', choco: 'Csoki', ice: 'Fagyi', cake: 'Sütemény',
  capR: 'Piros sapka', capB: 'Kék sapka', shirtY: 'Sárga póló', shirtP: 'Lila póló', marketHi: 'Friss zöldség és gyümölcs, olcsón!', sweetsHi: 'Édességek – finomak, de csak néha!', clothesHi: 'Ruhák – de előbb a vacsora legyen meg!',
  kresz: '🚸 Állj meg a zebra előtt!', kresz1: 'A parkoló kisbusz eltakarja az utat – az autós sem lát téged, és te sem látod az autót. Mit csinálsz?',
  kreszRun: 'Átszaladok gyorsan', kreszLook: 'Kilépek óvatosan a kisbusz széléig, és balra–jobbra–balra nézek', kreszBad: 'Ez veszélyes! Az autós nem lát a kisbusz mögül. Soha ne fussunk ki az úttestre. Próbáld újra! 🙂',
  kreszGood: 'Pontosan! Most már látod az utat, és az autós is lát téged. Ha nincs autó, átmehetsz. ✅', roadWarn: '⚠️ Az úttesten csak a zebrán kelünk át!', carStop: '🚗 Az autónak hirtelen fékeznie kellett miattad! Csak a zebrán menj át, és előtte nézz körül.', superHi: 'Szia! Ez a nagy élelmiszeráruház: itt minden egy helyen van. Mit veszel?', save: 'A haladásod ebben a böngészőben megmarad.'});
Object.assign(T.es, {cityName: 'Ciudad TutorIA', citySub: '¡Entra en los edificios y aprende allí!', cityModeS: 'paseas y aprendes en los edificios', plainModeS: 'las lecciones de TutorIA de siempre', many: 'Ya es el tercer dulce de hoy… tu tripa y tus dientes necesitan descanso. 🙂', needT: '🧾 Para la cena:', dinner: '🍽️ Cena (fin del día)', dinnerOk: '¡La cena está lista! Has administrado bien tu dinero. +3 monedas 🪙', dinnerMiss: x => `Hoy falta para la cena: ${x}. ¡No pasa nada, es práctica! Mañana compramos primero la comida y luego lo demás.`,
  plate: (h, s) => `Tu plato de hoy: ${h} sano, ${s} dulce.` + (s > h ? ' ¡Mañana más fruta y verdura! 🍎' : ' ¡Genial! 💪'), newDay: n => `☀️ Día ${n} – paga: +5 monedas`,
  warnBuy: (x, need) => `¡Espera! Si compras ahora: ${x}, quizá no te quede dinero para la cena (${need}). ¿Seguro?`, yesBuy: 'Lo compro igual', noBuy: 'Mejor no', wise: '¡Buena decisión! 👍',
  wear: '¿Te lo pones? ¡Te queda bien! 😎', eggs: 'Huevos', cheese: 'Queso', carrot: 'Zanahoria', tomato: 'Tomate', banana: 'Plátano', choco: 'Chocolate', ice: 'Helado', cake: 'Pastel',
  capR: 'Gorra roja', capB: 'Gorra azul', shirtY: 'Camiseta amarilla', shirtP: 'Camiseta morada', marketHi: '¡Fruta y verdura fresca y barata!', sweetsHi: 'Dulces: ricos, ¡pero solo a veces!', clothesHi: 'Ropa, ¡pero primero la cena!',
  kresz: '🚸 ¡Para antes del paso de cebra!', kresz1: 'La furgoneta aparcada tapa la calle: el conductor no te ve y tú no ves el coche. ¿Qué haces?',
  kreszRun: 'Cruzo corriendo', kreszLook: 'Avanzo con cuidado hasta el borde de la furgoneta y miro izquierda–derecha–izquierda', kreszBad: '¡Es peligroso! El conductor no te ve detrás de la furgoneta. Nunca salgas corriendo a la calzada. ¡Inténtalo otra vez! 🙂',
  kreszGood: '¡Exacto! Ahora ves la calle y el conductor te ve a ti. Si no viene ningún coche, puedes cruzar. ✅', roadWarn: '⚠️ ¡La calzada solo se cruza por el paso de cebra!', carStop: '🚗 ¡El coche ha tenido que frenar de golpe por ti! Cruza solo por el paso de cebra y mira antes a los dos lados.', superHi: '¡Hola! Este es el supermercado grande: aquí lo tienes todo en un mismo sitio. ¿Qué compras?', save: 'Tu progreso se guarda en este navegador.'});
let L = CFG ? (CFG.curr === 'ES' ? 'es' : 'hu') : 'hu', grade = CFG ? CFG.grade : 3;
const t = k => T[L][k];
const loc = o => (o && typeof o === 'object' && !Array.isArray(o)) ? (o[L] || o.hu) : o;

// ===================== TANTÁRGYAK → ÉPÜLETEK (HU és ES külön) =====================
// g: [tól, ig] évfolyam – a curriculum_loader.py _HU_GRADE_RULES_* szabályai és a kerettanterv-fájlok szerint (ES: es_kerettanterv, Valores 5–6).
const SUBJECTS = {
  hu: [
    {n: 'Magyar nyelv és irodalom', g: [1, 8], b: ['konyvtar']}, {n: 'Matematika', g: [1, 8], b: ['pekseg', 'bank']},
    {n: 'Digitális kultúra', g: [3, 8], b: ['konyvtar']}, {n: 'Környezetismeret', g: [3, 4], b: ['allatkert']},
    {n: 'Természettudomány', g: [5, 6], b: ['allatkert', 'labor']}, {n: 'Biológia', g: [7, 8], b: ['allatkert']},
    {n: 'Kémia', g: [7, 8], b: ['labor']}, {n: 'Fizika', g: [7, 8], b: ['eromu']}, {n: 'Földrajz', g: [7, 8], b: ['kikoto']},
    {n: 'Történelem', g: [5, 8], b: ['var']}, {n: 'Hon- és népismeret', g: [5, 8], b: ['muzeum']}, {n: 'Közösségi nevelés', g: [5, 8], b: ['varoshaza']},
    {n: 'Állampolgári ismeretek', g: [8, 8], b: ['varoshaza']}, {n: 'Etika', g: [1, 8], b: ['varoshaza']},
    {n: 'Idegen nyelv', g: [1, 8], b: ['szalloda']}, {n: 'Ének-zene', g: [1, 8], b: ['zeneiskola']},
    {n: 'Vizuális kultúra', g: [1, 8], b: ['muterem']}, {n: 'Dráma és színház', g: [5, 8], b: ['szinhaz']},
    {n: 'Technika és tervezés', g: [1, 7], b: ['asztalos']}, {n: 'Testnevelés', g: [1, 8], b: ['stadion', 'uszoda']}
  ],
  es: [
    {n: 'Lengua Castellana y Literatura', g: [1, 6], b: ['konyvtar']}, {n: 'Matemáticas', g: [1, 6], b: ['pekseg', 'bank']},
    {n: 'Conocimiento del Medio Natural, Social y Cultural', g: [1, 6], b: ['allatkert', 'labor', 'eromu', 'kikoto', 'var', 'muzeum', 'asztalos']},
    {n: 'Educación Artística', g: [1, 6], b: ['muterem', 'zeneiskola', 'szinhaz']}, {n: 'Educación Física', g: [1, 6], b: ['stadion', 'uszoda']},
    {n: 'Lengua Extranjera', g: [1, 6], b: ['szalloda']}, {n: 'Educación en Valores Cívicos y Éticos', g: [5, 6], b: ['varoshaza']}
  ]
};
const GRADES = {hu: 8, es: 6};
// Felfedező sarok: ha a gyerek évfolyamán itt még nincs tantárgy, rövid, ellenőrzött érdekességeket mutatunk (érmét NEM ad – az a tanulásért jár)
const FACTS = {
  hu: {var: ['A középkori várak falai sokszor 2–3 méter vastagok voltak.', 'A vár körüli vizesárok megnehezítette, hogy az ellenség a falhoz jusson.', 'Egy lovag teljes páncélja nagyjából 20–25 kilogramm volt.'],
    muzeum: ['A nagy dinoszauruszok kb. 66 millió éve haltak ki.', 'A Tyrannosaurus rex kb. 12 méter hosszú volt.', 'A ma élő madarak a dinoszauruszok rokonai.'],
    labor: ['A víz tengerszinten 100 °C-on forr.', 'A jég úszik a vízen, mert könnyebb, mint ugyanannyi víz.', 'A levegő nagyobbik része nitrogén, nem oxigén.'],
    eromu: ['A napelem a napfényből áramot készít.', 'A szélkerék a szél erejét alakítja árammá.', 'Konnektorba sosem nyúlunk: az áram veszélyes!'],
    kikoto: ['A Föld felszínének kb. 70%-át víz borítja.', 'A legnagyobb óceán a Csendes-óceán.', 'Az apályt és a dagályt főleg a Hold vonzása okozza.'],
    szinhaz: ['Az ókori görög színházban a színészek maszkot viseltek.', 'A bábszínházban a bábokat kézzel, pálcával vagy zsinórral mozgatják.', 'Egy színdarabot a színészek hetekig próbálnak.'],
    allatkert: ['A zsiráf a legmagasabb szárazföldi állat.', 'A pingvin madár, de repülni nem tud – úszni viszont nagyon jól.', 'A kolibri szárnya másodpercenként sokszor csap, ezért zümmög.'],
    asztalos: ['A fa évgyűrűiből megszámolható, hány éves volt.', 'A fát a rostjai mentén könnyebb hasítani.']},
  es: {varoshaza: ['En el ayuntamiento trabajan el alcalde o la alcaldesa y los concejales.', 'Las normas de convivencia nos ayudan a vivir juntos y respetarnos.']}
};
const factsFor = bid => (FACTS[L] || {})[bid] || null;
const norm = s => (s || '').toLowerCase().normalize('NFD').replace(/[\u0300-\u036f]/g, '').replace(/[^a-z]/g, '');
// valódi módban: a szerver tantárgyait (pontos value + címke) épületekhez rendeljük a táblázat alapján
const REAL = CFG ? CFG.subjects.map(o => { const k = norm(o.label), row = SUBJECTS[L].find(s => { const m = norm(s.n); return k.startsWith(m.slice(0, 10)) || m.startsWith(k.slice(0, 10)); }); return {n: o.label, value: o.value, b: row ? row.b : ['konyvtar']}; }) : null;
const subjFor = (bid) => REAL ? REAL.filter(s => s.b.includes(bid)) : SUBJECTS[L].filter(s => s.b.includes(bid) && grade >= s.g[0] && grade <= s.g[1]);
const minGrade = (bid) => { const g = SUBJECTS[L].filter(s => s.b.includes(bid)).map(s => s.g[0]); return g.length ? Math.min(...g) : null; };

// ===================== VÁROS ELRENDEZÉSE =====================
// Utak: függőleges x-ek és vízszintes z-k. Tömbök a köztük lévő négyszögek.
const RX = [-28, -2, 24, 50, 76], RZ = [-39, -13, 13, 39], RW = 5, SW = 3.2;
// buszjáratok: 1-es a RZ[1] úton kelet felé (déli sáv), 2-es a RZ[2] úton nyugat felé (északi sáv); megálló minden tömb közepén
const BUS_STOPS = [];
for (let i = 0; i < RX.length - 1; i++) { BUS_STOPS.push({x: (RX[i] + RX[i + 1]) / 2, z: RZ[1] + RW / 2 + 0.8, road: RZ[1], line: 1}); BUS_STOPS.push({x: (RX[i] + RX[i + 1]) / 2, z: RZ[2] - RW / 2 - 0.8, road: RZ[2], line: 2}); } // két sávos utak, járda
const BUILDINGS = [ // col: oszlop (0..3), row: sor (0..2), side: -1 bal fél / 0 közép / 1 jobb fél
  {id: 'kikoto', emo: '⚓', hu: 'Kikötő', es: 'Puerto', col: 0, row: 0, side: -1, w: 5.4, d: 5.4, h: 4, c: 0xcfe3ec, roof: 0x2f6f8f, room: 'office'},
  {id: 'uszoda', emo: '🏊', hu: 'Uszoda', es: 'Piscina', col: 0, row: 1, side: 0, w: 10, d: 7, h: 4, c: 0xd7eef5, roof: 0x3d8fb8, room: 'pool', kind: 'flat'},
  {id: 'otthon', emo: '🏠', hu: 'Otthon', es: 'Casa', col: 0, row: 2, side: -1, w: 5, d: 5, h: 4, c: 0xffc4c4, roof: 0x9b3d3d, room: 'home'},
  {id: 'var', emo: '🏰', hu: 'Vár', es: 'Castillo', col: 1, row: 0, side: -1, w: 6, d: 6, h: 5, c: 0xd9cfbd, roof: 0x2f4f8f, room: 'castle', kind: 'castle'},
  {id: 'muzeum', emo: '🏛️', hu: 'Múzeum', es: 'Museo', col: 1, row: 0, side: 1, w: 6, d: 6, h: 5, c: 0xefe6d6, roof: 0xb86a4b, room: 'museum'},
  {id: 'pekseg', emo: '🥖', hu: 'Pékség', es: 'Panadería', col: 1, row: 1, side: -1, w: 5.2, d: 5.5, h: 4.2, c: 0xf7d9a6, roof: 0xc0573e, room: 'bakery'},
  {id: 'bolt', emo: '🧺', hu: 'Bolt', es: 'Tienda', col: 1, row: 1, side: 1, w: 5.2, d: 5.5, h: 4, c: 0xa9d8c9, roof: 0x3f7f73, room: 'shop', kind: 'flat'},
  {id: 'allatkert', emo: '🦁', hu: 'Állatkert', es: 'Zoo', col: 4, row: 2, xr: [RX[4], RX[4] + 26], zr: [RZ[2], RZ[3]], side: 0, w: 6, d: 3.2, h: 2.6, c: 0xe8d9a8, roof: 0x6b8f3a, room: 'zoo', kind: 'gate'},
  {id: 'mozi', emo: '🎬', hu: 'Mozi', es: 'Cine', col: 1, row: 2, side: -1, w: 5.6, d: 5, h: 3.4, c: 0x3a3f58, roof: 0xd94f4f, room: 'theater'},
  {id: 'ruhabolt', emo: '👕', hu: 'Ruhabolt', es: 'Tienda de ropa', col: 1, row: 2, side: 1, w: 5.2, d: 5.5, h: 4, c: 0xf7cde0, roof: 0xc04a7a, room: 'clothes', kind: 'flat'},
  {id: 'piac', emo: '🍎', hu: 'Piac', es: 'Mercado', col: 0, row: 0, side: 1, w: 5.2, d: 5.5, h: 3.4, c: 0xfff0c9, roof: 0x4f9a44, room: 'market'},
  {id: 'cukraszda', emo: '🍰', hu: 'Cukrászda', es: 'Pastelería', col: 0, row: 2, side: 1, w: 5, d: 5, h: 4, c: 0xfde2e4, roof: 0xe07a9a, room: 'sweets'},
  {id: 'konyvtar', emo: '📚', hu: 'Könyvtár', es: 'Biblioteca', col: 2, row: 0, side: -1, w: 6, d: 6, h: 6, c: 0xc9c0ec, roof: 0x5c4b9c, room: 'library'},
  {id: 'zeneiskola', emo: '🎵', hu: 'Zeneiskola', es: 'Escuela de música', col: 2, row: 0, side: 1, w: 5.2, d: 5.5, h: 4.6, c: 0xf6d6e4, roof: 0xa03d6b, room: 'music'},
  {id: 'varoshaza', emo: '🏢', hu: 'Városháza', es: 'Ayuntamiento', col: 2, row: 1, side: -1, w: 6, d: 6, h: 6.5, c: 0xeeeadf, roof: 0x7a6a4f, room: 'hall'},
  {id: 'muterem', emo: '🎨', hu: 'Műterem', es: 'Taller de arte', col: 2, row: 1, side: 1, w: 5.2, d: 5.5, h: 4.2, c: 0xfbe7b5, roof: 0xd98b2b, room: 'art'},
  {id: 'szinhaz', emo: '🎭', hu: 'Színház', es: 'Teatro', col: 2, row: 2, side: -1, w: 6, d: 6, h: 5.5, c: 0xf2d0c4, roof: 0x8e2f3a, room: 'theater'},
  {id: 'asztalos', emo: '🪚', hu: 'Asztalosműhely', es: 'Carpintería', col: 2, row: 2, side: 1, w: 5.2, d: 5.5, h: 4, c: 0xe3c9a6, roof: 0x7a5232, room: 'workshop'},
  {id: 'bank', emo: '🏦', hu: 'Bank', es: 'Banco', col: 3, row: 0, side: -1, w: 6, d: 6, h: 9, c: 0xd6dbe6, roof: 0x48566e, room: 'office', kind: 'flat'},
  {id: 'szalloda', emo: '🏨', hu: 'Szálloda', es: 'Hotel', col: 3, row: 0, side: 1, w: 6, d: 6, h: 12, c: 0xf1d7c4, roof: 0x8a4e3a, room: 'office', kind: 'flat'},
  {id: 'stadion', emo: '🏟️', hu: 'Stadion', es: 'Estadio', col: 3, row: 1, side: 0, w: 11, d: 8, h: 3.2, c: 0xd9c9a6, roof: 0x85c06f, room: 'gym', kind: 'stadium'},
  {id: 'labor', emo: '🔬', hu: 'Laboratórium', es: 'Laboratorio', col: 3, row: 2, side: -1, w: 5.6, d: 5.5, h: 4.4, c: 0xcfc2ea, roof: 0x8069b8, room: 'lab'},
  {id: 'szuper', emo: '🛒', hu: 'Szupermarket', es: 'Supermercado', col: 2, row: 3, zr: [RZ[3], RZ[3] + 26], side: 0, w: 12.6, d: 8.6, h: 5.5, c: 0xf2f4f6, roof: 0xd9534f, room: 'shop', kind: 'flat'},
  {id: 'eromu', emo: '⚡', hu: 'Erőmű', es: 'Central eléctrica', col: 3, row: 2, side: 1, w: 5.6, d: 5.5, h: 5, c: 0xd5d0dd, roof: 0x5d5a6e, room: 'lab', kind: 'flat'}
];
// helyezés: az 1. sor ajtaja délre (z+), a 2–3. sor ajtaja északra (z−) néz, a járdára
for (const b of BUILDINGS) {
  b.w *= 1.15; b.d *= 1.15; b.h = b.kind === 'stadium' ? b.h * 1.6 : b.kind === 'gate' ? 4.2 : Math.max(6.2, b.h * 1.6); // arányok: ember ~1,6, emelet ~3
  const x0 = b.xr ? b.xr[0] : RX[b.col], x1 = b.xr ? b.xr[1] : RX[b.col + 1], z0 = b.zr ? b.zr[0] : RZ[b.row], z1 = b.zr ? b.zr[1] : RZ[b.row + 1], cx = (x0 + x1) / 2, half = (x1 - x0) / 2 - RW / 2 - SW;
  b.x = b.side === 0 ? cx : cx + b.side * (half / 2 + 0.2);
  b.face = b.row === 0 ? 1 : -1;
  const edge = b.face === 1 ? z1 - RW / 2 - SW : z0 + RW / 2 + SW;
  b.z = edge - b.face * (b.d / 2 + 0.6);
  b.door = {x: b.x, z: edge - b.face * 0.2};
}

// körforgalmak: ezekben a kereszteződésekben nincs lámpa, az autók körbe mennek, és elsőbbséget adnak a körben haladóknak
const RB = [[RX[2], RZ[1]], [RX[1], RZ[2]]], RBR = 1.95, RBO = Math.sqrt(RBR * RBR - (RW / 4) ** 2);
const rbAt = (x, z) => RB.find(r => Math.abs(r[0] - x) < 0.01 && Math.abs(r[1] - z) < 0.01);
const TAU = Math.PI * 2, angM = v => ((v % TAU) + TAU) % TAU;
// út menti parkolóhelyek a boltok, a mozi és a piac előtt: ide állnak be az autók, az utas kiszáll, és bemegy
const PARK = [];
for (const [id, dx] of [['konyvtar', 0], ['bank', 0], ['mozi', 3.5], ['ruhabolt', 1.5], ['szuper', 0], ['szuper', 6]]) { const b = BUILDINGS.find(q => q.id === id); if (!b) continue;
  const rz = b.face === 1 ? (b.zr ? b.zr[1] : RZ[b.row + 1]) : (b.zr ? b.zr[0] : RZ[b.row]), sgn = b.face === 1 ? -1 : 1, dir = b.face === 1 ? -1 : 1;
  PARK.push({x: b.door.x + dx, z: rz + sgn * (RW / 2 + 0.85), lane: rz + dir * RW / 4, dir, b, car: null}); }
const VAN = {x: RX[1] - RW / 2 - 0.95, z: RZ[1] - RW / 2 - 1.4 - 3.9};   // a KRESZ-jelenet kisbusza: az út mellett, öbölben parkol (eddig a sávban állt, és belehajtottak az autók)
const inBay = (x, z, m = 0) => PARK.some(p => Math.abs(x - p.x) < 3.4 + m && Math.abs(z - p.z) < 1.5 + m) || (Math.abs(x - VAN.x) < 1.6 + m && Math.abs(z - VAN.z) < 3.4 + m);

// ===================== RENDERER, SEGÉDEK =====================
const app = $('app');
const renderer = new THREE.WebGLRenderer({antialias: true});
renderer.setPixelRatio(Math.min(devicePixelRatio, 2)); renderer.shadowMap.enabled = true; renderer.shadowMap.type = THREE.PCFSoftShadowMap;
renderer.outputColorSpace = THREE.SRGBColorSpace; renderer.toneMapping = THREE.ACESFilmicToneMapping; app.appendChild(renderer.domElement);
const camera = new THREE.PerspectiveCamera(55, 1, 0.1, 400);
const matCache = {};
const M = (c, o) => { const k = c + JSON.stringify(o || {}); return matCache[k] || (matCache[k] = new THREE.MeshStandardMaterial(Object.assign({color: c, roughness: 0.85, flatShading: true}, o || {}))); };
function mesh(geo, mat, x = 0, y = 0, z = 0, cast = true) { const m = new THREE.Mesh(geo, mat); m.position.set(x, y, z); m.castShadow = cast; m.receiveShadow = true; return m; }
function lights(scene, e) {
  scene.add(new THREE.HemisphereLight(0xffffff, 0x8fb37a, 1.1));
  const s = new THREE.DirectionalLight(0xfff1d6, 2.2); s.position.set(30, 50, 20); s.castShadow = true; s.shadow.mapSize.set(2048, 2048);
  Object.assign(s.shadow.camera, {left: -e, right: e, top: e, bottom: -e, near: 1, far: 160}); s.shadow.bias = -0.0005; scene.add(s); scene.add(s.target); return s;
}
function signTex(text, bg, fg = '#3b2a1a') {
  const c = document.createElement('canvas'); c.width = 512; c.height = 128; const g = c.getContext('2d');
  g.fillStyle = bg; g.beginPath(); g.roundRect(4, 4, 504, 120, 26); g.fill(); g.fillStyle = fg;
  let fs = 58; g.font = `bold ${fs}px "Trebuchet MS", system-ui, sans-serif`; while (g.measureText(text).width > 470 && fs > 26) { fs -= 4; g.font = `bold ${fs}px "Trebuchet MS", system-ui, sans-serif`; }
  g.textAlign = 'center'; g.textBaseline = 'middle'; g.fillText(text, 256, 68);
  const tx = new THREE.CanvasTexture(c); tx.colorSpace = THREE.SRGBColorSpace; return tx;
}

// ===================== VÁROS JELENET =====================
const city = new THREE.Scene(); city.background = new THREE.Color(0xbfe3ff); city.fog = new THREE.Fog(0xcfe6f7, 90, 420);
const sun = lights(city, 45);
const COAST = RX[0] - RW / 2 - 9;                                       // a tengerpart vonala (nyugaton)
const EX = [...RX, RX[RX.length - 1] + 26], EZ = [RZ[0] - 26, ...RZ, RZ[RZ.length - 1] + 26]; // a város „gyűrűje” is
const AX0 = EX[0] - RW / 2, AX1 = EX[EX.length - 1] + RW / 2, AZ0 = EZ[0] - RW / 2, AZ1 = EZ[EZ.length - 1] + RW / 2;
city.add(mesh(new THREE.BoxGeometry(300, 1, 600), M(0x6fb0dc, {roughness: 0.25}), COAST - 150, -0.75, 0, false));          // tenger
city.add(mesh(new THREE.BoxGeometry(400, 1, 600), M(0x9dcf7a), COAST + 200, -0.5, 0, false));                               // zöld táj
city.add(mesh(new THREE.BoxGeometry(6, 1.02, 600), M(0xf0dca6), COAST + 3, -0.49, 0, false));                               // strand
{ let seed = 7; const rnd = () => (seed = (seed * 16807) % 2147483647) / 2147483647;
  for (let ring = 0; ring < 3; ring++) for (let k = 0; k < 26; k++) {           // három hegysor: közel dombok, távolabb hegyek
    const ang = -Math.PI * 0.55 + (k / 25) * Math.PI * 1.1 + (rnd() - 0.5) * 0.08, R = [150, 220, 300][ring] + rnd() * 40;
    const x = 20 + Math.cos(ang) * R, z = Math.sin(ang) * R * 1.15, h = [22, 48, 85][ring] * (0.6 + rnd() * 0.7), r = h * (1.1 + rnd() * 0.5);
    city.add(mesh(new THREE.ConeGeometry(r, h, 6 + (k % 3)), M([0x7fae60, 0x6f9a7a, 0x8ea3b8][ring]), x, h / 2 - 2, z, false));
    if (ring === 2 && h > 75) city.add(mesh(new THREE.ConeGeometry(r * 0.28, h * 0.25, 6), M(0xf4f6f8), x, h - h * 0.125 - 2, z, false));   // hósapka
  } }
city.add(mesh(new THREE.BoxGeometry(AX1 - AX0, 0.04, AZ1 - AZ0), M(0x585d68, {roughness: 0.95}), (AX0 + AX1) / 2, 0.02, (AZ0 + AZ1) / 2, false)); // aszfalt alap
// segéd: sok egyforma elem egy rajzolásban (gyors)
function inst(geo, mat, list, cast = false) { const m = new THREE.InstancedMesh(geo, mat, list.length), o = new THREE.Object3D(); list.forEach((p, i) => { o.position.set(p[0], p[1], p[2]); o.rotation.set(0, p[3] || 0, 0); o.scale.set(p[4] || 1, p[4] || 1, p[4] || 1); o.updateMatrix(); m.setMatrixAt(i, o.matrix); }); m.castShadow = cast; m.receiveShadow = true; city.add(m); return m; }
const colliders = [];
const addCol = (x, z, w, d, h = 0) => colliders.push({x0: x - w / 2, x1: x + w / 2, z0: z - d / 2, z1: z + d / 2, h});
// tömbök: járda-lap + belső fű/térkő; a külső gyűrűben „töltelék” házak
const white0 = M(0xf4f1e6);
function carMesh0(col) { const g = new THREE.Group(); g.add(mesh(new THREE.BoxGeometry(3.6, 0.75, 1.6), M(col, {roughness: 0.4}), 0, 0.6, 0)); g.add(mesh(new THREE.BoxGeometry(1.9, 0.6, 1.45), M(0xcfe6f2, {roughness: 0.1}), -0.2, 1.25, 0)); for (const [x, z] of [[-1.1, -0.8], [1.1, -0.8], [-1.1, 0.8], [1.1, 0.8]]) { const w = mesh(new THREE.CylinderGeometry(0.32, 0.32, 0.22, 12), M(0x222222), x, 0.32, z); w.rotation.x = Math.PI / 2; g.add(w); } return g; }
const stripM = M(0x8fc46a), curbM = M(0xbdb6a8);
const cobbleM = (() => { const c = document.createElement('canvas'); c.width = c.height = 256; const g = c.getContext('2d'); g.fillStyle = '#a8957a'; g.fillRect(0, 0, 256, 256);
  for (let y = 0; y < 256; y += 21) for (let x = (y / 21) % 2 ? -10 : 0; x < 256; x += 21) { const v = 175 + ((x * 7 + y * 13) % 40); g.fillStyle = `rgb(${v},${v - 18},${v - 42})`; g.beginPath(); g.roundRect(x + 2, y + 2, 17, 17, 5); g.fill(); }
  const t = new THREE.CanvasTexture(c); t.wrapS = t.wrapT = THREE.RepeatWrapping; t.repeat.set(6, 6); t.colorSpace = THREE.SRGBColorSpace; return new THREE.MeshStandardMaterial({map: t, roughness: 0.95}); })();
const walkM = M(0xd9d3c7), grassM = M(0xa9d27f), paveM = M(0xcdc6b6);
const trees = [], lamps = [], fillers = [], parks = [];
const isPark = (c, r) => (c === EX.length - 2 && r === 2) || (c === 1 && r === EZ.length - 2) || (c === EX.length - 2 && r === 0) || (c === EX.length - 2 && r === EZ.length - 2);
const isLako = (c, r) => r === 0 && c >= 1 && c <= 3, isSuper = (c, r) => (c === 2 || c === 3) && r === EZ.length - 2, lots = [];
const isZoo = (c, r) => c === EX.length - 2 && r === 3, isOld = (c, r) => c <= 1 && r === 1;
const isMain = (c, r) => c < RX.length - 1 && r >= 1 && r < EZ.length - 2;
for (let c = 0; c < EX.length - 1; c++) for (let r = 0; r < EZ.length - 1; r++) {
  const x0 = EX[c] + RW / 2, x1 = EX[c + 1] - RW / 2, z0 = EZ[r] + RW / 2, z1 = EZ[r + 1] - RW / 2, cx = (x0 + x1) / 2, cz = (z0 + z1) / 2;
  city.add(mesh(new THREE.BoxGeometry(x1 - x0, 0.15, z1 - z0), isOld(c, r) ? cobbleM : walkM, cx, 0.075, cz, false));
  city.add(mesh(new THREE.BoxGeometry(x1 - x0 - 2 * SW, 0.17, z1 - z0 - 2 * SW), isOld(c, r) ? cobbleM : isZoo(c, r) ? grassM : (c + r) % 3 === 0 ? paveM : grassM, cx, 0.085, cz, false));
  // fák és lámpák a járda szélén, váltakozva
  const edges = [[x0, z0, x1, z0, 0], [x0, z1, x1, z1, 0], [x0, z0, x0, z1, 1], [x1, z0, x1, z1, 1]];
  for (const [ax, az, bx, bz, vert] of edges) { const len = vert ? bz - az : bx - ax, inw = vert ? (ax === x0 ? 1 : -1) : (az === z0 ? 1 : -1), S0 = 4.4, SL = len - 2 * S0;
    // füves fasor-sáv a kocsiút mellett (szegéllyel); a sarkokban térkő marad a zebráknak és lámpáknak
    const gx = vert ? ax + inw * 0.75 : ax + S0 + SL / 2, gz = vert ? az + S0 + SL / 2 : az + inw * 0.75;
    city.add(mesh(new THREE.BoxGeometry(vert ? 1.3 : SL, 0.2, vert ? SL : 1.3), stripM, gx, 0.1, gz, false));
    city.add(mesh(new THREE.BoxGeometry(vert ? 0.12 : SL, 0.24, vert ? SL : 0.12), curbM, vert ? ax + inw * 1.46 : gx, 0.12, vert ? gz : az + inw * 1.46, false));
    let k = 0; for (let s = S0 + 1.6; s < len - S0 - 1; s += 6, k++) { const px = vert ? ax + inw * 0.75 : ax + s, pz = vert ? az + s : az + inw * 0.75; if (!BUS_STOPS.some(b => Math.hypot(b.x - px, b.z - pz) < 3.4)) if (!inBay(px, pz)) (k % 2 ? lamps : trees).push([px, pz]); } }
  if (isPark(c, r)) { // park: tó, sétaút, fák, padok
    const pw = x1 - x0 - 2 * SW, pd = z1 - z0 - 2 * SW, pond = c === EX.length - 2 && r === 2; parks.push({x0: x0 + SW, x1: x1 - SW, z0: z0 + SW, z1: z1 - SW, cx, cz, pw, pd, pond});
    if (pond) { const p = mesh(new THREE.CylinderGeometry(1, 1, 0.12, 40), M(0x5fb0de, {roughness: 0.15, flatShading: false}), cx, 0.2, cz, false); p.scale.set(pw * 0.26, 1, pd * 0.22); city.add(p);
      const rim = mesh(new THREE.TorusGeometry(1, 0.06, 6, 40), M(0xcfc6b2), cx, 0.25, cz, false); rim.rotation.x = Math.PI / 2; rim.scale.set(pw * 0.265, pd * 0.225, 1); city.add(rim);
      addCol(cx, cz, pw * 0.5, pd * 0.42);
      for (let i = 0; i < 2; i++) city.add(mesh(new THREE.SphereGeometry(0.22, 8, 6), M(0xffffff), cx - 2 + i * 3, 0.32, cz + 1 - i, false)); }
    for (let i = 0; i < 16; i++) { const a = i / 16 * Math.PI * 2, rr = 0.42 + (i % 3) * 0.03; trees.push([cx + Math.cos(a) * pw * rr, cz + Math.sin(a) * pd * rr]); }
    for (const [bx, bz, ry] of [[cx, z0 + SW + 1.2, 0], [cx, z1 - SW - 1.2, Math.PI]]) { const b = new THREE.Group(); b.position.set(bx, 0.17, bz); b.rotation.y = ry; b.add(mesh(new THREE.BoxGeometry(2, 0.12, 0.6), M(0xb07a4f), 0, 0.5, 0)); b.add(mesh(new THREE.BoxGeometry(2, 0.5, 0.1), M(0xb07a4f), 0, 0.8, -0.28)); city.add(b); }
  } else if (isZoo(c, r)) {
    const ix0 = x0 + SW + 0.3, ix1 = x1 - SW - 0.3, iz0 = z0 + SW + 0.3, iz1 = z1 - SW - 0.3, fM = M(0x7a5232);
    for (const [ax, az, bx, bz] of [[ix0, iz1, ix1, iz1], [ix0, iz0, ix1, iz0], [ix0, iz0, ix0, iz1], [ix1, iz0, ix1, iz1]]) { const L = Math.hypot(bx - ax, bz - az), f = mesh(new THREE.BoxGeometry(L, 1.1, 0.12), fM, (ax + bx) / 2, 0.7, (az + bz) / 2); f.rotation.y = az === bz ? 0 : Math.PI / 2; city.add(f); }
    const pens = [[cx - 5.5, cz - 2.5, 0xd8c08a], [cx + 5.5, cz - 2.5, 0xa9c98a], [cx, cz + 4, 0x9fc0d6]];
    for (const [px, pz, col] of pens) { city.add(mesh(new THREE.BoxGeometry(8, 0.06, 6), M(col), px, 0.2, pz, false)); for (const [w, d, ox, oz] of [[8, 0.08, 0, -3], [8, 0.08, 0, 3], [0.08, 6, -4, 0], [0.08, 6, 4, 0]]) city.add(mesh(new THREE.BoxGeometry(w, 0.8, d), M(0x8d8d8d), px + ox, 0.55, pz + oz)); addCol(px, pz, 8.2, 6.2, 1); }
    const body = (x, z, col, w, h, d, y) => city.add(mesh(new THREE.BoxGeometry(w, h, d), M(col), x, y, z));
    body(cx - 6, cz - 2.5, 0x9a9a9a, 2.2, 1.6, 1.3, 1.3); body(cx - 4.7, cz - 2.5, 0x9a9a9a, 1.1, 1.1, 1.1, 1.7); body(cx - 4.1, cz - 2.5, 0x8a8a8a, 0.3, 1.2, 0.3, 1.1);   // elefánt
    body(cx + 5, cz - 2.5, 0xe0b84a, 1.6, 1, 0.8, 1.5); body(cx + 5.7, cz - 2.5, 0xe0b84a, 0.3, 2.2, 0.3, 2.9); body(cx + 5.9, cz - 2.5, 0xe0b84a, 0.6, 0.4, 0.4, 4.1);   // zsiráf
    body(cx - 1, cz + 4, 0xd98b3a, 1.4, 0.8, 0.7, 0.8); city.add(mesh(new THREE.SphereGeometry(0.55, 10, 8), M(0x8a5a2b), cx - 0.2, 1.15, cz + 4));   // oroszlán
    city.add(mesh(new THREE.CylinderGeometry(1.8, 1.8, 0.1, 24), M(0x5fb0de, {roughness: 0.2}), cx + 1.8, 0.24, cz + 4.6, false));
    for (const [tx, tz] of [[cx - 6, cz + 5], [cx + 6, cz + 5.2], [cx - 6.2, cz - 6], [cx + 6.2, cz - 6], [cx + 2.5, cz - 6.2], [cx - 2.5, cz - 6.2]]) trees.push([tx, tz]);
    for (const [rx, rz] of [[cx - 7.5, cz - 1], [cx + 7, cz - 1.2]]) city.add(mesh(new THREE.DodecahedronGeometry(0.8, 0), M(0x9c9488), rx, 0.6, rz));
    parks.push({x0: ix0, x1: ix1, z0: iz0, z1: iz1, cx, cz, pw: ix1 - ix0, pd: iz1 - iz0, pond: false});
  } else if (isLako(c, r)) { // lakópark: két társasház erkélyekkel, köztük játszótér
    const cols2 = [0xf4d7b5, 0xd8e6f0, 0xf1c9b8];
    for (const sx of [-1, 1]) { const w = 5.2, d = (z1 - z0) - 2 * SW - 2.4, h = 12 + ((c + (sx > 0 ? 1 : 0)) % 2) * 3, hx = cx + sx * 4.7;
      city.add(mesh(new THREE.BoxGeometry(w, h, d), M(cols2[(c + sx + 2) % 3]), hx, h / 2, cz)); city.add(mesh(new THREE.BoxGeometry(w + 0.3, 0.35, d + 0.3), M(0x7d838c), hx, h + 0.17, cz));
      for (let fl = 1; fl * 3 < h - 0.5; fl++) for (let k = -1; k <= 1; k++) { const zz = cz + k * d / 3.2;
        city.add(mesh(new THREE.BoxGeometry(0.06, 1.1, 1.3), M(0x9fd4ff, {roughness: 0.15}), hx - sx * (w / 2 + 0.02), fl * 3 - 0.5, zz, false));
        city.add(mesh(new THREE.BoxGeometry(0.7, 0.12, 1.8), M(0xe9e4da), hx - sx * (w / 2 + 0.35), fl * 3 - 1.15, zz, false)); city.add(mesh(new THREE.BoxGeometry(0.06, 0.55, 1.8), M(0xe9e4da), hx - sx * (w / 2 + 0.68), fl * 3 - 0.85, zz, false)); }
      for (const ez of [-1, 1]) city.add(mesh(new THREE.BoxGeometry(1.1, 2, 0.12), M(0x6b4a33), hx, 1, cz + ez * (d / 2 + 0.06), false));   // kapuk
      addCol(hx, cz, w + 1.4, d, h); fillers.push([hx, cz, w + 1.4, d, '#e9b98f']); }
    const pg = M(0xe76f51), pb = M(0x2a9d8f);   // játszótér: csúszda + hinta + homokozó
    city.add(mesh(new THREE.BoxGeometry(2.6, 0.12, 4.2), M(0xe7c98f), cx, 0.2, cz - 3, false));
    city.add(mesh(new THREE.BoxGeometry(1, 1.6, 1), pb, cx, 0.95, cz + 2)); const sl = mesh(new THREE.BoxGeometry(0.7, 0.08, 2.4), pg, cx, 0.95, cz + 3.4); sl.rotation.x = 0.55; city.add(sl);
    for (const sx of [-0.9, 0.9]) city.add(mesh(new THREE.CylinderGeometry(0.06, 0.06, 2.2, 6), pb, cx + sx, 1.25, cz - 0.5));
    { const bar = mesh(new THREE.CylinderGeometry(0.06, 0.06, 2, 6), pb, cx, 2.35, cz - 0.5); bar.rotation.z = Math.PI / 2; city.add(bar); }
    for (const sx of [-0.45, 0.45]) city.add(mesh(new THREE.BoxGeometry(0.5, 0.06, 0.3), pg, cx + sx, 0.75, cz - 0.5));
    addCol(cx, cz + 2.6, 1.2, 3.2); parks.push({x0: cx - 1.6, x1: cx + 1.6, z0: z0 + SW, z1: z1 - SW, cx, cz, pw: 3.2, pd: 1, pond: false, play: true});
  } else if (isSuper(c, r)) { // a nagy áruház parkolója (az épületet a belépős épületek közt rakjuk le)
    if (c === 3) {   // a 2. tömbben maga a hipermarket áll, itt a parkolója
    const lz0 = z0 + SW + 0.3, lz1 = z1 - SW - 0.3; city.add(mesh(new THREE.BoxGeometry(x1 - x0 - 2 * SW - 0.4, 0.04, lz1 - lz0), M(0x6b7079), cx, 0.19, (lz0 + lz1) / 2, false)); lots.push([cx, (lz0 + lz1) / 2, x1 - x0 - 2 * SW - 0.4, lz1 - lz0]);
    for (let x = x0 + SW + 1.2; x < x1 - SW - 1; x += 2.6) city.add(mesh(new THREE.BoxGeometry(0.1, 0.02, 3), white0, x, 0.22, lz1 - 2, false));
    const pc = [0x3d6fb4, 0xe9e4da, 0x2b2b2b, 0xc23b3b]; for (let i = 0; i < 4; i++) { const pk = carMesh0(pc[i]); pk.position.set(x0 + SW + 2.5 + i * 2.6 * 1.5, 0, lz1 - 2); pk.rotation.y = Math.PI / 2; city.add(pk); addCol(pk.position.x, pk.position.z, 1.8, 3.8); } }
  } else if (!isMain(c, r)) { // töltelék házak (a város folytatódik)
    const cols = [0xf3e3cf, 0xe9d7c3, 0xdfe6ee, 0xf6d9d0, 0xe4e9d6, 0xd9d2e6];
    for (const [ox, oz] of [[-1, -1], [1, -1], [-1, 1], [1, 1]]) { const w = 5.4, d = 5.4, h = 5 + ((c * 7 + r * 13 + ox * 3 + oz) & 7) * 1.4, hx = cx + ox * (x1 - x0 - 2 * SW) / 4, hz = cz + oz * (z1 - z0 - 2 * SW) / 4;
      if (Math.abs(hx - COAST) < 12) continue;
      city.add(mesh(new THREE.BoxGeometry(w, h, d), M(cols[(c + r + ox + 3 * oz + 9) % cols.length]), hx, h / 2, hz)); city.add(mesh(new THREE.BoxGeometry(w + 0.3, 0.3, d + 0.3), M(0x8a8f99), hx, h + 0.15, hz));
      for (let fl = 1; fl * 3 < h - 0.5; fl++) for (const sx of [-1, 1]) for (const sz of [-1, 1]) city.add(mesh(new THREE.BoxGeometry(0.8, 0.8, 0.06), M(0x9fd4ff, {roughness: 0.15}), hx + sx * 1.4, fl * 3 - 0.6, hz + sz * (d / 2 + 0.02), false));
      addCol(hx, hz, w, d, h); fillers.push([hx, hz, w, d]); }
  }
}
// sávjelölés (szaggatott) a kereszteződések között
const white = M(0xf4f1e6), dashH = [], dashV = [], zebH = [], zebV = [];
for (const z of EZ) for (let x = AX0 + 1; x < AX1; x += 3.2) if (!EX.some(rx => Math.abs(rx - x) < RW / 2 + 3)) dashH.push([x, 0.05, z]);
for (const x of EX) for (let z = AZ0 + 1; z < AZ1; z += 3.2) if (!EZ.some(rz => Math.abs(rz - z) < RW / 2 + 3)) dashV.push([x, 0.05, z]);
inst(new THREE.BoxGeometry(1.6, 0.02, 0.15), white, dashH); inst(new THREE.BoxGeometry(0.15, 0.02, 1.6), white, dashV);
// zebrák minden kereszteződés négy oldalán (a csíkok a forgalommal párhuzamosak)
const zebraOK = (x, z) => x > AX0 + 1 && x < AX1 - 1 && z > AZ0 + 1 && z < AZ1 - 1;   // csak a városon belül
for (const x of EX) for (const z of EZ) for (const s of [-1, 1]) for (let k = 0; k < 5; k++) {
  if (zebraOK(x, z + s * (RW / 2 + 1.4))) zebV.push([x - RW / 2 + 0.55 + k * 0.97, 0.05, z + s * (RW / 2 + 1.4)]);   // a függőleges úton át
  if (zebraOK(x + s * (RW / 2 + 1.4), z)) zebH.push([x + s * (RW / 2 + 1.4), 0.05, z - RW / 2 + 0.55 + k * 0.97]);   // a vízszintes úton át
}
inst(new THREE.BoxGeometry(0.5, 0.02, 2.2), white, zebV); inst(new THREE.BoxGeometry(2.2, 0.02, 0.5), white, zebH);
// fák és utcai lámpák (példányosítva)
for (let z = AZ0 - 30; z <= AZ1 + 30; z += 6) trees.push([COAST + 3 + (z % 12 ? 0 : 2.5), z, 3]);   // pálmasor a strand mentén
{ let sd = 11; const rnd = () => (sd = (sd * 16807) % 2147483647) / 2147483647;   // erdő és pálmás liget a város körül (nem marad üres zöld)
  for (let x = COAST + 8; x < AX1 + 70; x += 6.5) for (let z = AZ0 - 70; z < AZ1 + 70; z += 6.5) { const jx = x + (rnd() - 0.5) * 4, jz = z + (rnd() - 0.5) * 4;
    if (jx > AX0 - 4 && jx < AX1 + 4 && jz > AZ0 - 4 && jz < AZ1 + 4) continue; if (rnd() < 0.3) continue;
    trees.push([jx, jz, jx < AX0 + 10 ? 3 : (rnd() < 0.45 ? 2 : 1)]); } }
for (const z of RZ) { city.add(mesh(new THREE.BoxGeometry(AX0 - COAST + 4, 0.12, 2), M(0xb08a5a), (AX0 + COAST - 4) / 2, 0.12, z, false)); }   // fapalló a parthoz
const TREE = (() => {   // többrészes lombkorona + fenyők; egy fa elrejthető, ha eltakarná a figurát
  const N = trees.length, leafG = new THREE.IcosahedronGeometry(1, 1), coneG = new THREE.ConeGeometry(1, 1, 7);
  const parts = [[new THREE.CylinderGeometry(0.11, 0.17, 1, 7), M(0x7a5232), 0, 1.5, 0, [1, 3, 1], -3],
    [new THREE.CylinderGeometry(0.1, 0.2, 1, 7), M(0x9b7a52), 0, 2.6, 0, [1, 5.2, 1], 3], [new THREE.ConeGeometry(1, 1, 7), M(0x3f9b4a), 0, 5.3, 0, [2.4, 0.55, 2.4], 3], [new THREE.ConeGeometry(1, 1, 5), M(0x55b25a), 0, 5.6, 0, [1.6, 0.6, 1.6], 3],
    [leafG, M(0x4f9a44), 0, 3.5, 0, [1.25, 1.1, 1.25], 1], [leafG, M(0x62b052), 0.55, 4.2, 0.2, [0.95, 0.9, 0.95], 1], [leafG, M(0x74c262), -0.45, 4.0, -0.35, [0.85, 0.8, 0.85], 1],
    [coneG, M(0x2f7a45), 0, 2.9, 0, [1.4, 2.2, 1.4], 2], [coneG, M(0x3a8a50), 0, 4.1, 0, [1.05, 1.8, 1.05], 2]];
  const meshes = parts.map(p => { const m = new THREE.InstancedMesh(p[0], p[1], N); m.castShadow = true; m.receiveShadow = true; city.add(m); return m; });
  const o = new THREE.Object3D(), kind = trees.map((t, i) => t[2] || ((i * 7) % 5 === 0 ? 2 : 1)), sc = trees.map((_, i) => 0.85 + ((i * 13) % 7) * 0.05);
  function set(i, vis) { parts.forEach((p, k) => { const show = vis && (p[6] === 0 || p[6] === kind[i] || (p[6] === -3 && kind[i] !== 3)), s = sc[i];
    o.position.set(trees[i][0] + p[2] * s, p[3] * s + 0.15, trees[i][1] + p[4] * s); o.rotation.set(0, i * 1.7, 0);
    o.scale.set(show ? p[5][0] * s : 1e-4, show ? p[5][1] * s : 1e-4, show ? p[5][2] * s : 1e-4); o.updateMatrix(); meshes[k].setMatrixAt(i, o.matrix); }); }
  for (let i = 0; i < N; i++) set(i, true);
  return {N, set, hidden: new Uint8Array(N), flush() { meshes.forEach(m => m.instanceMatrix.needsUpdate = true); }};
})();
for (const [x, z] of trees) if (x > AX0 - 1 && x < AX1 + 1 && z > AZ0 - 1 && z < AZ1 + 1) addCol(x, z, 0.9, 0.9);                    // a fákon és lámpaoszlopokon nem lehet átmenni
for (const [x, z] of lamps) addCol(x, z, 0.3, 0.3);
inst(new THREE.CylinderGeometry(0.06, 0.08, 4, 8), M(0x3b3f4a), lamps.map(p => [p[0], 2.15, p[1]]), true);
inst(new THREE.SphereGeometry(0.22, 10, 8), M(0xfff2b0, {emissive: 0xffe9a0, emissiveIntensity: 0.6}), lamps.map(p => [p[0], 4.2, p[1]]));
// strand, stég, hajók
city.add(mesh(new THREE.BoxGeometry(16, 0.3, 1.6), M(0xa77b52), COAST - 6, 0.1, RZ[0] + 8));
const boats = [];
for (const [x, z] of [[COAST - 10, RZ[0] + 12], [COAST - 22, 0], [COAST - 15, RZ[2] + 6]]) { const g = new THREE.Group(); g.add(mesh(new THREE.BoxGeometry(4.5, 1, 1.8), M(0xe05a47), 0, 0.25, 0)); g.add(mesh(new THREE.ConeGeometry(1.1, 3.2, 3), M(0xffffff), 0, 2.3, 0)); g.position.set(x, 0, z); city.add(g); boats.push(g); }
// ---------- forgalom: autók, közlekedési lámpák ----------
const carCols = [0xe76f51, 0x2a9d8f, 0xe9c46a, 0x264653, 0xf4a261, 0x8ab17d, 0x5c6bc0];
function car(col) { const g = new THREE.Group(); g.add(mesh(new THREE.BoxGeometry(3.6, 0.75, 1.6), M(col, {roughness: 0.4}), 0, 0.6, 0)); g.add(mesh(new THREE.BoxGeometry(1.9, 0.6, 1.45), M(0xcfe6f2, {roughness: 0.1}), -0.2, 1.25, 0)); for (const [x, z] of [[-1.15, -0.75], [1.15, -0.75], [-1.15, 0.75], [1.15, 0.75]]) { const w = mesh(new THREE.CylinderGeometry(0.34, 0.34, 0.22, 12), M(0x222222), x, 0.34, z); w.rotation.x = Math.PI / 2; g.add(w); } return g; }
// lámpafázis: 0 = vízszintes úton zöld, 1 = sárga, 2 = függőleges úton zöld, 3 = sárga
const LM = c => new THREE.MeshStandardMaterial({color: 0x1b1b1b, emissive: c, emissiveIntensity: 0, roughness: 0.4});
const LIGHT = {x: [LM(0xff2a2a), LM(0xffc020), LM(0x22ff66)], z: [LM(0xff2a2a), LM(0xffc020), LM(0x22ff66)]};
const pedTex = go => { const c = document.createElement('canvas'); c.width = c.height = 64; const g = c.getContext('2d'); g.fillStyle = '#111'; g.fillRect(0, 0, 64, 64); g.fillStyle = go ? '#33ff77' : '#ff3333';
  g.beginPath(); g.arc(32, 12, 6, 0, 7); g.fill(); if (go) { g.fillRect(28, 20, 9, 20); g.save(); g.translate(32, 40); g.rotate(0.45); g.fillRect(-3, 0, 6, 18); g.restore(); g.save(); g.translate(32, 40); g.rotate(-0.45); g.fillRect(-3, 0, 6, 18); g.restore(); g.save(); g.translate(30, 22); g.rotate(0.7); g.fillRect(-2, 0, 5, 14); g.restore(); }
  else { g.fillRect(26, 20, 12, 22); g.fillRect(27, 42, 4, 18); g.fillRect(33, 42, 4, 18); g.fillRect(21, 21, 4, 16); g.fillRect(39, 21, 4, 16); }
  const t = new THREE.CanvasTexture(c); t.colorSpace = THREE.SRGBColorSpace; return new THREE.MeshBasicMaterial({map: t, side: THREE.DoubleSide}); };
const PED = {x: [pedTex(false), pedTex(true)], z: [pedTex(false), pedTex(true)]};   // gyalogos lámpa: piros álló / zöld sétáló emberke   // gyalogos lámpa (az adott úton való átkeléshez)
const poleM = M(0x2f333b);
const litAt = (x, z) => RX.includes(x) && RZ.includes(z) && !rbAt(x, z);   // lámpás kereszteződés (a külső gyűrűben nincs lámpa)
const poles = [];   // [x, z, autós irány, autós fej forgatása, [gyalogos irány, forgatás]...]
for (const x of RX) for (const z of RZ) if (!rbAt(x, z)) for (const ox of [-1, 1]) for (const oz of [-1, 1]) {
  const cax = ox * oz < 0 ? 'x' : 'z';
  poles.push([x + ox * (RW / 2 + 0.4), z + oz * (RW / 2 + 0.4), cax, cax === 'x' ? (ox > 0 ? Math.PI / 2 : -Math.PI / 2) : (oz > 0 ? 0 : Math.PI),
    [['z', ox > 0 ? -Math.PI / 2 : Math.PI / 2], ['x', oz > 0 ? Math.PI : 0]]]);
}
{ const parts = []; const P = (geo, mat, list) => parts.push([geo, mat, list]);
  const o = new THREE.Object3D(), ch = new THREE.Object3D(); o.add(ch);
  const at = (x, y, z, ry, lx, ly, lz) => { o.position.set(x, y, z); o.rotation.set(0, ry, 0); ch.position.set(lx, ly, lz); o.updateMatrixWorld(true); return ch.matrixWorld.clone(); };
  const L = {pole: [], head: [], phead: [], lx: [[], [], []], lz: [[], [], []], px: [[], []], pz: [[], []]};
  for (const [x, z, ax, ry, peds] of poles) {
    L.pole.push(at(x, 1.7, z, 0, 0, 0, 0)); L.head.push(at(x, 3.4, z, ry, 0, 0, 0)); [0, 1, 2].forEach(i => L['l' + ax][i].push(at(x, 3.4, z, ry, 0, 0.44 - i * 0.44, 0.165)));
    for (const [pax, pry] of peds) { L.phead.push(at(x, 2.2, z, pry, 0, 0, 0.3)); [0, 1].forEach(i => L['p' + pax][i].push(at(x, 2.2, z, pry, 0, 0.22 - i * 0.44, 0.42))); }   /* a két gyalogos lámpa nem takarja egymást */
    addCol(x, z, 0.3, 0.3); }
  const IM = (geo, mat, ms) => { const m = new THREE.InstancedMesh(geo, mat, ms.length); ms.forEach((mm, i) => m.setMatrixAt(i, mm)); m.castShadow = true; city.add(m); };
  IM(new THREE.CylinderGeometry(0.08, 0.08, 3.4, 8), poleM, L.pole); IM(new THREE.BoxGeometry(0.5, 1.4, 0.32), poleM, L.head); IM(new THREE.BoxGeometry(0.5, 0.95, 0.22), poleM, L.phead);
  const sph = new THREE.CircleGeometry(0.15, 16), sq = new THREE.PlaneGeometry(0.42, 0.42);
  [0, 1, 2].forEach(i => { IM(sph, LIGHT.x[i], L.lx[i]); IM(sph, LIGHT.z[i], L.lz[i]); }); [0, 1].forEach(i => { IM(sq, PED.x[i], L.px[i]); IM(sq, PED.z[i], L.pz[i]); });
}
let lightPhase = 0; const pedGo = {x: false, z: false};   // pedGo.x: átkelhet a vízszintes úton; pedGo.z: a függőlegesen
const roadAt = (x, z) => { if (x < AX0 || x > AX1 || z < AZ0 || z > AZ1) return null; const v = EX.some(rx => Math.abs(x - rx) < RW / 2), h = EZ.some(rz => Math.abs(z - rz) < RW / 2); return v && h ? 'c' : v ? 'z' : h ? 'x' : null; };   // 'z': függőleges úton, 'x': vízszintesen, 'c': kereszteződés közepe
const zebraAt = (x, z, tol = 1.15) => zebraOK(x, z) && EX.some(rx => EZ.some(rz => (Math.abs(x - rx) < RW / 2 + 0.1 && Math.abs(Math.abs(z - rz) - (RW / 2 + 1.4)) < tol) || (Math.abs(z - rz) < RW / 2 + 0.1 && Math.abs(Math.abs(x - rx) - (RW / 2 + 1.4)) < tol)));
// ciklus (20 mp): vízszintes zöld 7 → sárga 1,5 → mindenhol piros 1,5 → függőleges zöld 7 → sárga 1,5 → piros 1,5
function updLights(time) { const tt = time % 20; lightPhase = tt < 7 ? 0 : tt < 8.5 ? 1 : tt < 10 ? 4 : tt < 17 ? 2 : tt < 18.5 ? 3 : 5;
  const st = {x: lightPhase === 0 ? 2 : lightPhase === 1 ? 1 : 0, z: lightPhase === 2 ? 2 : lightPhase === 3 ? 1 : 0};
  for (const ax of ['x', 'z']) LIGHT[ax].forEach((m, i) => m.emissiveIntensity = i === st[ax] ? 2.4 : 0.05);
  // gyalogos: a vízszintes úton (x-forgalom) akkor mehet át, ha a függőleges irány zöld, és fordítva
  pedGo.x = lightPhase === 2; pedGo.z = lightPhase === 0;
  for (const ax of ['x', 'z']) { PED[ax][0].color.setScalar(pedGo[ax] ? 0.12 : 1); PED[ax][1].color.setScalar(pedGo[ax] ? 1 : 0.12); } }
const greenFor = ax => ax === 'x' ? lightPhase === 0 : lightPhase === 2;
// tanító zebra (KRESZ): a kezdőpont melletti függőleges úton; parkoló kisbusz takarja a kilátást
const ZX = RX[1], ZZ = RZ[1] - RW / 2 - 1.4;
{ const van = new THREE.Group(); van.add(mesh(new THREE.BoxGeometry(1.8, 2.3, 4.6), M(0xf4f1e6, {roughness: 0.5}), 0, 1.35, 0)); van.add(mesh(new THREE.BoxGeometry(1.7, 0.8, 0.1), M(0x9fd4ff, {roughness: 0.1}), 0, 1.8, -2.31)); for (const [x, z] of [[-0.9, -1.5], [0.9, -1.5], [-0.9, 1.5], [0.9, 1.5]]) { const w = mesh(new THREE.CylinderGeometry(0.36, 0.36, 0.24, 12), M(0x222222), x, 0.36, z); w.rotation.z = Math.PI / 2; van.add(w); } van.position.set(VAN.x, 0.2, VAN.z); city.add(van); addCol(VAN.x, VAN.z, 1.8, 4.6); city.add(mesh(new THREE.BoxGeometry(1.95, 0.22, 5.2), M(0x55585e, {roughness: 0.9}), VAN.x, 0.11, VAN.z, false)); }
const cars = [];
// vízszintes utak: kelet felé a déli sáv, nyugat felé az északi; függőlegesek: dél felé a nyugati, észak felé a keleti sáv (jobbkéz-szabály)
EZ.forEach((z, ri) => { for (const dir of [1, -1]) for (let n = 0; n < 2; n++) { const c = car(carCols[(ri * 3 + n + (dir > 0 ? 0 : 4)) % 7]); c.userData = {ax: 'x', dir, lane: z + dir * RW / 4, sp: 7}; { const L0 = EX[0] + RW / 2 + 12, L1 = EX[EX.length - 1] - RW / 2 - 12; let sx = L0 + ((ri * 37 + n * 61 + (dir > 0 ? 0 : 29)) % (L1 - L0)); if (RB.some(r => Math.abs(r[1] - z) < 1 && Math.abs(r[0] - sx) < 7)) sx += 9; c.position.set(sx, 0, z + dir * RW / 4); } c.rotation.y = dir > 0 ? 0 : Math.PI; city.add(c); cars.push(c); } });
EX.forEach((x, ci) => { if (x === ZX) return; for (const dir of [1, -1]) { const c = car(carCols[(ci * 2 + (dir > 0 ? 1 : 5)) % 7]); c.userData = {ax: 'z', dir, lane: x - dir * RW / 4, sp: 7}; { const L0 = EZ[0] + RW / 2 + 12, L1 = EZ[EZ.length - 1] - RW / 2 - 12; let sz = L0 + ((ci * 41 + (dir > 0 ? 7 : 53)) % (L1 - L0)); if (RB.some(r => Math.abs(r[0] - x) < 1 && Math.abs(r[1] - sz) < 7)) sz += 9; c.position.set(x - dir * RW / 4, 0, sz); } c.rotation.y = dir > 0 ? -Math.PI / 2 : Math.PI / 2; city.add(c); cars.push(c); } });
const vcar = car(0xd62828); vcar.userData = {ax: 'z', dir: -1, lane: ZX + RW / 4, sp: 7, loop: true}; vcar.position.set(ZX + RW / 4, 0, AZ1); vcar.rotation.y = Math.PI / 2; city.add(vcar); cars.push(vcar);
// --- buszok és megállók ---
function busMesh(col) { const g = new THREE.Group(); g.add(mesh(new THREE.BoxGeometry(8, 2.4, 2.1), M(col, {roughness: 0.45}), 0, 1.55, 0)); g.add(mesh(new THREE.BoxGeometry(8.02, 0.7, 2.12), M(0xcfe6f2, {roughness: 0.1}), 0, 2.05, 0)); g.add(mesh(new THREE.BoxGeometry(0.05, 1.2, 1.8), M(0xcfe6f2, {roughness: 0.1}), 4.01, 1.9, 0)); g.add(mesh(new THREE.BoxGeometry(8, 0.12, 2.1), M(0xffffff), 0, 2.8, 0));
  for (const [x, z] of [[-2.8, -1], [2.8, -1], [-2.8, 1], [2.8, 1]]) { const w = mesh(new THREE.CylinderGeometry(0.45, 0.45, 0.3, 14), M(0x222222), x, 0.45, z); w.rotation.x = Math.PI / 2; g.add(w); } return g; }
for (const [line, z, dir, col] of [[1, RZ[1], 1, 0x2F8FD8], [2, RZ[2], -1, 0xE07B39]]) { const b = busMesh(col); b.userData = {ax: 'x', dir, lane: z + dir * RW / 4, sp: 5.5, half: 4, bus: line}; b.position.set(dir > 0 ? 12 : 37, 0, z + dir * RW / 4); b.rotation.y = dir > 0 ? 0 : Math.PI;
  for (let i = cars.length - 1; i >= 0; i--) { const o = cars[i]; if (o.userData.ax === 'x' && Math.abs(o.userData.lane - b.userData.lane) < 0.5 && Math.abs(o.position.x - b.position.x) < 12) { city.remove(o); cars.splice(i, 1); } }   // a busz helyén ne álljon autó
  city.add(b); cars.push(b); }
const busName = s => { let best = null, bd = 1e9; for (const b of BUILDINGS) { const d = Math.hypot(b.x - s.x, b.z - s.z); if (d < bd) { bd = d; best = b; } } return best ? loc(best) : ''; };
for (const s of BUS_STOPS) { const g = new THREE.Group(); g.position.set(s.x, 0.17, s.z); g.rotation.y = s.line === 1 ? 0 : Math.PI; city.add(g);
  g.add(mesh(new THREE.BoxGeometry(3.2, 0.12, 1.2), M(0x2F8FD8), 0, 2.4, 0.15)); g.add(mesh(new THREE.BoxGeometry(3.2, 2.3, 0.06), M(0xbfe3ff, {roughness: 0.1, transparent: true, opacity: 0.55}), 0, 1.2, 0.7, false));
  for (const x of [-1.5, 1.5]) g.add(mesh(new THREE.BoxGeometry(0.08, 2.4, 0.08), M(0x5b6770), x, 1.2, 0.7)); g.add(mesh(new THREE.BoxGeometry(2.2, 0.1, 0.45), M(0xb07a4f), 0, 0.5, 0.45));
  const c = document.createElement('canvas'); c.width = c.height = 128; const x2 = c.getContext('2d'); x2.fillStyle = '#2F8FD8'; x2.fillRect(0, 0, 128, 128); x2.font = '84px system-ui'; x2.textAlign = 'center'; x2.textBaseline = 'middle'; x2.fillText('🚌', 64, 70);
  const tx = new THREE.CanvasTexture(c); tx.colorSpace = THREE.SRGBColorSpace; g.add(mesh(new THREE.BoxGeometry(0.08, 2.8, 0.08), M(0x5b6770), 1.9, 1.4, -0.2)); const sg = mesh(new THREE.PlaneGeometry(0.7, 0.7), new THREE.MeshBasicMaterial({map: tx, side: THREE.DoubleSide}), 1.9, 2.9, -0.2, false); g.add(sg); }
for (const [cx, cz] of RB) {   // körforgalom: kis füves sziget virágokkal, fehér körfelfestés, kék tábla
  city.add(mesh(new THREE.CylinderGeometry(0.78, 0.86, 0.26, 24), M(0xbdb6a8), cx, 0.13, cz, false)); city.add(mesh(new THREE.CylinderGeometry(0.7, 0.7, 0.28, 24), M(0x6fbf5a), cx, 0.15, cz, false));
  for (let i = 0; i < 6; i++) { const t = i / 6 * TAU; city.add(mesh(new THREE.SphereGeometry(0.12, 8, 6), M([0xf28482, 0xf6bd60, 0xffffff][i % 3]), cx + Math.cos(t) * 0.42, 0.34, cz + Math.sin(t) * 0.42, false)); }
  city.add(mesh(new THREE.CylinderGeometry(0.05, 0.05, 1.3, 6), M(0x8a8f99), cx, 0.9, cz, false));
  const sc = document.createElement('canvas'); sc.width = sc.height = 128; const sg = sc.getContext('2d'); sg.fillStyle = '#1f6fd1'; sg.beginPath(); sg.arc(64, 64, 62, 0, 7); sg.fill(); sg.strokeStyle = '#fff'; sg.lineWidth = 10;
  for (let i = 0; i < 3; i++) { const t0 = i * 2.09 + 0.3; sg.beginPath(); sg.arc(64, 64, 34, t0, t0 + 1.4); sg.stroke(); const ex = 64 + Math.cos(t0 + 1.4) * 34, ey = 64 + Math.sin(t0 + 1.4) * 34; sg.fillStyle = '#fff'; sg.beginPath(); sg.arc(ex, ey, 9, 0, 7); sg.fill(); }
  const st = new THREE.CanvasTexture(sc); st.colorSpace = THREE.SRGBColorSpace; for (const r of [0, Math.PI / 2]) { const p = mesh(new THREE.CircleGeometry(0.34, 24), new THREE.MeshBasicMaterial({map: st, side: THREE.DoubleSide}), cx, 1.6, cz, false); p.rotation.y = r; city.add(p); }
  const ring = mesh(new THREE.RingGeometry(RBR + RW / 4 - 0.06, RBR + RW / 4, 48), new THREE.MeshBasicMaterial({color: 0xffffff}), cx, 0.162, cz, false); ring.rotation.x = -Math.PI / 2; city.add(ring); }
for (const p of PARK) {   // parkolóöböl: aszfalt, fehér keret, P tábla
  city.add(mesh(new THREE.BoxGeometry(5.4, 0.22, 1.8), M(0x55585e, {roughness: 0.9}), p.x, 0.11, p.z, false));
  for (const ox of [-2.7, 2.7]) city.add(mesh(new THREE.BoxGeometry(0.1, 0.225, 1.8), M(0xffffff), p.x + ox, 0.112, p.z, false));
  const pc = document.createElement('canvas'); pc.width = pc.height = 64; const pg = pc.getContext('2d'); pg.fillStyle = '#1f6fd1'; pg.fillRect(0, 0, 64, 64); pg.fillStyle = '#fff'; pg.font = 'bold 48px system-ui'; pg.textAlign = 'center'; pg.textBaseline = 'middle'; pg.fillText('P', 32, 35);
  const pt = new THREE.CanvasTexture(pc); pt.colorSpace = THREE.SRGBColorSpace; const sx = p.x - 3.1, sz = p.z + Math.sign(p.z - p.lane) * 0.7;
  city.add(mesh(new THREE.CylinderGeometry(0.04, 0.04, 2, 6), M(0x8a8f99), sx, 1, sz, false)); const pl = mesh(new THREE.PlaneGeometry(0.5, 0.5), new THREE.MeshBasicMaterial({map: pt, side: THREE.DoubleSide}), sx, 2.1, sz, false); pl.rotation.y = Math.PI / 2; city.add(pl); }
const riders = [];   // a parkoló autóból kiszálló / oda visszasétáló emberek
function rider(from, to, onDone) { const c = chibi({shirt: [0xe76f51, 0x2a9d8f, 0xe9c46a, 0x6d597a, 0x457b9d][(Math.random() * 5) | 0], pants: [0x264653, 0x4a4e69, 0x6b705c][(Math.random() * 3) | 0], hair: [0x2b2b2b, 0x8a5a2b, 0xd4a373][(Math.random() * 3) | 0]});
  c.scale.setScalar(PS); c.position.set(from.x, 0.17, from.z); city.add(c); riders.push({c, to, onDone}); }
function tickRiders(dt) { for (let i = riders.length - 1; i >= 0; i--) { const r = riders[i], dx = r.to.x - r.c.position.x, dz = r.to.z - r.c.position.z, d = Math.hypot(dx, dz);
  if (d < 0.15) { city.remove(r.c); riders.splice(i, 1); if (r.onDone) r.onDone(); continue; } const s = Math.min(d, 1.25 * dt); r.c.position.x += dx / d * s; r.c.position.z += dz / d * s; r.c.rotation.y = Math.atan2(dx, dz); animate(r.c, true, dt); } }
const headTo = (hx, hz) => Math.atan2(-hz, hx);   // menetirány → az autó forgatása
const rbExits = (cx, cz) => [{ax: 'x', dir: 1, x: cx + RBO, z: cz + RW / 4}, {ax: 'x', dir: -1, x: cx - RBO, z: cz - RW / 4}, {ax: 'z', dir: 1, x: cx - RW / 4, z: cz + RBO}, {ax: 'z', dir: -1, x: cx + RW / 4, z: cz - RBO}].map(e => ({...e, th: Math.atan2(e.z - cz, e.x - cx)}));
const rbClear = (cx, cz, th, c) => !cars.some(o => { if (o === c) return false; const pp = o.userData.rbPend; if (pp && pp.cx === cx && pp.cz === cz) return true; const r = o.userData.rb; if (r && r.cx === cx && r.cz === cz) { const d = angM(r.th - th); return d < 2.7 || d > TAU - 2.6; }
  return false; });
function tickRing(c, u, dt, ped) { const r = u.rb; let go = true;
  for (const o of cars) if (o !== c && o.userData.rb && o.userData.rb.cx === r.cx && o.userData.rb.cz === r.cz) { const d = angM(r.th - o.userData.rb.th); if (d > 0 && d < 2.6) go = false; }   // előtte a körben (a kis körben legfeljebb 2 autó fér el)
  for (const o of cars) { const pp = o.userData.rbPend; if (o !== c && pp && pp.cx === r.cx && pp.cz === r.cz) { const d = angM(r.th - pp.th); if (d > 0.05 && d < 2.6) go = false; } }   // a már behajtó autót beengedi
  const blocked = ex => cars.some(o => o !== c && o.userData.ax === ex.ax && Math.abs(o.userData.lane - (ex.ax === 'x' ? ex.z : ex.x)) < 0.5 && (o.position[ex.ax] - (ex.ax === 'x' ? ex.x : ex.z)) * ex.dir > -0.5 && (o.position[ex.ax] - (ex.ax === 'x' ? ex.x : ex.z)) * ex.dir < (o.userData.half || 1.8) + 2 * (u.half || 1.8) + 3.4 + ((o.userData.v || 0) < 1 ? 3 : 0));
  let ex = r.exit, left = angM(r.th - ex.th);
  if (left < 0.5 && blocked(ex) && u.loop) go = false;
  else if (left < 0.5 && blocked(ex)) { const nx = rbExits(r.cx, r.cz).filter(e => !(e.ax === ex.ax && e.dir === ex.dir)).sort((p, q) => angM(r.th - p.th) - angM(r.th - q.th))[0]; r.exit = ex = nx; left = angM(r.th - ex.th); }   // ha a kijáratnál dugó van, még egy kört megy (mint a valóságban) (ne álljon a zebrán); álló sor előtt nem hajt ki
  if (ped && Math.hypot(ped[0] - c.position.x, ped[1] - c.position.z) < 2.9) go = false;
  if (ped && left < 0.6 && Math.hypot(ped[0] - ex.x, ped[1] - ex.z) < 4.2) go = false;   // a kijárat zebráján gyalogos: vár
  u.v = (u.v || 0) + ((go ? Math.min(u.sp, 3.2) : 0) - (u.v || 0)) * Math.min(1, dt * (go ? 2 : 6));
  const dth = Math.min(u.v * dt / RBR, left); r.th -= dth;
  c.position.x = r.cx + Math.cos(r.th) * RBR; c.position.z = r.cz + Math.sin(r.th) * RBR; c.rotation.y = headTo(Math.sin(r.th), -Math.cos(r.th));
  if (go && (angM(r.th - ex.th) < 0.02 || dth >= left - 1e-6)) { u.rb = null; u.ax = ex.ax; u.dir = ex.dir; u.lane = ex.ax === 'x' ? ex.z : ex.x; c.position.set(ex.x, 0, ex.z); c.rotation.y = ex.ax === 'x' ? (ex.dir > 0 ? 0 : Math.PI) : (ex.dir > 0 ? -Math.PI / 2 : Math.PI / 2); } }
function tickPark(c, u, dt, ped) { const p = u.park, s = p.s, sm = k => k * k * (3 - 2 * k);
  if (ped && (p.ph === 'in' || p.ph === 'out') && Math.hypot(ped[0] - c.position.x, ped[1] - c.position.z) < 3 && (p.pw = (p.pw || 0) + dt) < 4) return;   // gyalogos mellette: megvárja (legfeljebb pár mp-ig)
  if (p.ph === 'in') { p.k = Math.min(1, p.k + dt / 2.2); const e = sm(p.k); c.position.x = s.x; c.position.z = s.lane + (s.z - s.lane) * e; c.rotation.y = (s.dir > 0 ? 0 : Math.PI) + Math.sin(Math.PI * p.k) * 0.35 * Math.sign(s.z - s.lane) * -s.dir;
    if (p.k >= 1) { p.ph = 'park'; u.ax = 'park'; u.v = 0; const side = {x: s.x - s.dir * 0.4, z: s.z + Math.sign(s.z - s.lane) * 1.25}; rider(side, {x: s.b.door.x + (Math.random() - 0.5), z: s.b.door.z}, null); p.t = 9 + Math.random() * 9; } }
  else if (p.ph === 'park') { p.t -= dt; if (p.t <= 0 && !p.back) { p.back = true; rider({x: s.b.door.x, z: s.b.door.z}, {x: s.x - s.dir * 0.4, z: s.z + Math.sign(s.z - s.lane) * 1.25}, () => { p.ph = 'wait'; }); } }
  else if (p.ph === 'wait') { p.ww = (p.ww || 0) + dt; if (!cars.some(o => o !== c && !o.userData.park && Math.hypot(o.position.x - s.x, o.position.z - s.lane) < 4.5) && p.ww > 15 || !cars.some(o => o !== c && ((o.userData.ax === 'x' && Math.abs(o.userData.lane - s.lane) < 0.5 && (o.position.x - s.x) * s.dir > -11 && (o.position.x - s.x) * s.dir < 6) || (!o.userData.park && Math.hypot(o.position.x - s.x, o.position.z - s.lane) < 6.5)))) { p.ph = 'out'; p.k = 1; u.ax = 'x'; u.lane = s.lane; u.dir = s.dir; } }
  else if (p.ph === 'out') { p.k = Math.max(0, p.k - dt / 2.2); const e = sm(p.k); c.position.z = s.lane + (s.z - s.lane) * e; c.rotation.y = (s.dir > 0 ? 0 : Math.PI) + Math.sin(Math.PI * p.k) * 0.35 * Math.sign(s.z - s.lane) * s.dir;
    if (p.k <= 0) { c.position.z = s.lane; c.rotation.y = s.dir > 0 ? 0 : Math.PI; u.park = null; s.car = null; u.v = 0; u.parkCool = 25; } } }
let pedBrake = false, pedList = [];
function moveCars(dt, ped) { tickRiders(dt); pedBrake = false; const pedAll = ped; if (ped && !roadAt(ped[0], ped[1])) ped = null;   // járdán álló gyalogos miatt nem kell megállni
  for (const c of cars) { if (c.userData.ut) { const t = c.userData.ut; t.k = Math.min(1, t.k + dt / 1.6); const e = t.k * t.k * (3 - 2 * t.k), oth = t.ax === 'x' ? 'z' : 'x';
      c.position[oth] = t.l0 + (t.l1 - t.l0) * e; c.rotation.y = t.r0 + t.dr * e; c.position[t.ax] = t.p0 - c.userData.dir * Math.sin(Math.PI * e) * 1.6; if (t.k >= 1) c.userData.ut = null; continue; }
    if (c.userData.rb) { tickRing(c, c.userData, dt, ped); continue; } if (c.userData.park) { tickPark(c, c.userData, dt, pedAll); continue; } if (c.userData.parkCool) c.userData.parkCool = Math.max(0, c.userData.parkCool - dt);
    const u = c.userData, axis = u.ax, other = axis === 'x' ? 'z' : 'x', pos = c.position[axis], stops = axis === 'x' ? EX : EZ, cross = axis === 'x' ? EZ : EX; let go = true;
    const crossC = cross.reduce((b, v) => Math.abs(v - u.lane) < Math.abs(b - u.lane) ? v : b, cross[0]);   // ezen az úton halad
    let enterRb = null;
    for (const s of stops) { const ahead = (s - u.dir * (RW / 2 + 3 + (u.half || 1.8)) - pos) * u.dir;   // stopvonal a zebra ELŐTT (az autó orra nem lóg rá)
      const lit = axis === 'x' ? litAt(s, crossC) : litAt(crossC, s), rb = axis === 'x' ? rbAt(s, crossC) : rbAt(crossC, s);
      if (rb) { const cx = rb[0], cz = rb[1];
        const ent = axis === 'x' ? {x: cx - u.dir * RBO, z: cz + u.dir * RW / 4} : {x: cx - u.dir * RW / 4, z: cz - u.dir * RBO}, th = Math.atan2(ent.z - cz, ent.x - cx), dd = (s - pos) * u.dir;
        const clear = u.bus ? !cars.some(o => o !== c && ((o.userData.rb && o.userData.rb.cx === cx && o.userData.rb.cz === cz) || (o.userData.rbPend && o.userData.rbPend.cx === cx && o.userData.rbPend.cz === cz))) : rbClear(cx, cz, th, c);
        if (ped && ahead > 0 && ahead < 2.5) { const pa = ped[axis === 'x' ? 0 : 1], po = ped[axis === 'x' ? 1 : 0]; if (Math.abs(po - crossC) < RW / 2 + 0.6 && [-1, 1].some(q => Math.abs(pa - (s + q * (RW / 2 + 1.4))) < 1.4)) go = false; }
        if (!u.rbPend && dd > RBO && ahead < 1.5) { if (clear && go) u.rbPend = {cx, cz, th}; else go = false; }   // a stopvonalnál vár, amíg a körben szabad az út
        if (u.rbPend && u.rbPend.cx === cx && u.rbPend.cz === cz) { if (!u.bus && dd > 0 && dd <= RBO + 0.12) enterRb = {cx, cz, th, ent}; if (u.bus && dd < -(RBO + (u.half || 1.8))) u.rbPend = null; }   // a busz egyenesen áthajt a kis szigeten
        continue; }
      if (lit && !greenFor(axis) && ahead > 0 && ahead < 1.5) go = false;
      if (lit && !greenFor(axis) && ahead <= 0 && (s - pos) * u.dir > RW / 2 + (u.half || 1.8) + 1.6 && (u.v || 0) < 0.8) go = false;   // a stopvonal után megállt autó csak zöldnél indul újra                                   // pirosnál, sárgánál megáll a stopvonalnál
      if (!lit && axis === 'z' && ahead > 0 && ahead < 1.5) for (const o of cars) if (o.userData.ax === 'x' && Math.abs(o.userData.lane - s) < RW / 2 + 0.5) { const dd = (crossC - o.position.x) * o.userData.dir; if (dd > -RW / 2 - 2.2 && dd < 15) go = false; }   // lámpa nélkül: elsőbbségadás
      if (ped && ahead > 0 && ahead < 2.5) { const pa = ped[axis === 'x' ? 0 : 1], po = ped[axis === 'x' ? 1 : 0];   // gyalogos a zebrán → elsőbbség
        if (Math.abs(po - crossC) < RW / 2 + 0.6 && [-1, 1].some(q => Math.abs(pa - (s + q * (RW / 2 + 1.4))) < 1.4)) go = false; }
      if (ahead > 0 && ahead < 1.5) { const exitC = s + u.dir * (RW / 2 + 2.6 + 2 * (u.half || 1.8) + 0.6);   // csak akkor hajt be, ha a kereszteződés+zebra UTÁN van helye (nem áll meg a zebrán)
        for (const o of cars) if (o !== c && o.userData.ax === axis && Math.abs(o.userData.lane - u.lane) < 0.5 && (o.position[axis] - s) * u.dir > 0 && (o.position[axis] - u.dir * (o.userData.half || 1.8) - exitC) * u.dir < 0) go = false; }
      if (ahead > 0 && ahead < 1.5) for (const o of cars) if (o.userData.ax === other && Math.abs(o.position[axis] - s) < RW / 2 + (o.userData.half || 1.8) && Math.abs(o.position[other] - crossC) < RW / 2 + 2.2) go = false; } // foglalt kereszteződésbe nem hajt be
    for (const o of cars) if (o !== c && o.userData.ax === axis && (Math.abs(o.userData.lane - u.lane) < 0.5 || (o.userData.ut && Math.abs(o.userData.ut.l0 - u.lane) < 0.5))) { const d = (o.position[axis] - pos) * u.dir; if (d > 0 && d < (u.half || 1.8) + (o.userData.half || 1.8) + 1.8) go = false; } // követési távolság
    if (ped) { const d = (ped[axis === 'x' ? 0 : 1] - pos) * u.dir, side = Math.abs(ped[axis === 'x' ? 1 : 0] - u.lane); if (d > -1.2 - (u.half || 1.8) + 1.8 && d < 4.2 + (u.half || 1.8) && side < 1.9) { go = false; if (u.v > 1.5 && d < 5) pedBrake = true; } } // gyalogos előtte → fékez
    if (u.bus) { for (const st of BUS_STOPS) if (st.line === u.bus) { const dd = (st.x - pos) * u.dir; if (dd > 0 && dd < 0.8 && u.last !== st) { go = false; u.wait = (u.wait || 0) + dt; if (u.wait > 4) { u.last = st; u.wait = 0; } } } }   // megállóban 4 mp-et vár
    if (go && enterRb) { const ex = rbExits(enterRb.cx, enterRb.cz).filter(e => !(e.ax === axis && e.dir === -u.dir)), straight = ex.find(e => e.ax === axis && e.dir === u.dir);
      const pick = (u.bus || u.loop || Math.random() < 0.45) ? straight : ex[(Math.random() * ex.length) | 0];
      u.rb = {cx: enterRb.cx, cz: enterRb.cz, th: enterRb.th, exit: pick}; u.ax = 'rb'; u.rbPend = null; u.v = Math.min(u.v || 0, 3.2); c.position.set(enterRb.ent.x, 0, enterRb.ent.z); continue; }   // behajt a körforgalomba
    if (!u.bus && !u.loop && !u.parkCool && axis === 'x' && (u.half || 1.8) <= 1.8) for (const p of PARK.filter(q => q.dir === u.dir && Math.abs(q.lane - u.lane) < 0.3 && (q.x - pos) * u.dir > -0.5).sort((q, w) => (q.x - w.x) * u.dir).slice(0, 1)) if (!p.car) { const d = (p.x - pos) * u.dir;   // beáll a parkolóba
      const behind = cars.some(o => o !== c && o.userData.ax === 'x' && Math.abs(o.userData.lane - u.lane) < 0.3 && (pos - o.position.x) * u.dir > 0 && (pos - o.position.x) * u.dir < 30);   // csak akkor áll be, ha nem tartja fel a mögötte jövőt
      if (d > 0 && d < 9 && u.pk !== p) { u.pk = p; u.pkYes = Math.random() < 0.5 && !behind; } if (u.pk === p && u.pkYes && behind && d > 1) u.pkYes = false; if (u.pk === p && u.pkYes && d > -0.5) { if (d < 3) u.v = Math.max(0, Math.min(u.v || 0, 0.8 + d)); if (d <= 0.25 && !cars.some(o => o !== c && Math.abs(o.position.x - p.x) < 6 && Math.abs(o.position.z - (p.lane + p.z) / 2) < 2.2)) { p.car = c; u.park = {s: p, ph: 'in', k: 0}; u.v = 0; c.position.x = p.x; } } }
    if (u.park) continue;
    u.v = (u.v || 0) + ((go ? u.sp : 0) - (u.v || 0)) * Math.min(1, dt * (go ? 1.5 : 5)); c.position[axis] += u.dir * u.v * dt;
    const ends = axis === 'x' ? EX : EZ, lo = ends[0] + RW / 2 + 10, hi = ends[ends.length - 1] - RW / 2 - 10;   /* a szélső kereszteződés ELŐTT fordul meg */   // a város szélén megfordul (nem megy ki a vízbe)
    if (u.loop && c.position[axis] < lo) { if (!cars.some(o => o !== c && Math.abs(o.position.x - c.position.x) < 6 && Math.abs(o.position.z - hi) < 6)) c.position[axis] = hi; else c.position[axis] = lo - 0.05; u.v = 0; continue; }   // vár, de nem kúszik tovább   // csak szabad helyre ugrik vissza
    if ((u.dir > 0 && c.position[axis] > hi) || (u.dir < 0 && c.position[axis] < lo)) {
      const nl = crossC + (axis === 'x' ? -u.dir : u.dir) * RW / 4;   // a szemközti sáv: csak akkor fordul meg, ha ott szabad a hely
      if (cars.some(o => o !== c && o.userData.ax === axis && Math.abs(o.userData.lane - nl) < 0.5 && Math.abs(o.position[axis] - c.position[axis]) < 7)) { u.v = 0; c.position[axis] = u.dir > 0 ? Math.min(c.position[axis], hi + 0.3) : Math.max(c.position[axis], lo - 0.3); continue; }   // vár a fordulással, de nem kúszik előre
      const l0 = c.position[other], r0 = c.rotation.y; u.dir = -u.dir; u.lane = crossC + (axis === 'x' ? u.dir : -u.dir) * RW / 4; const r1 = axis === 'x' ? (u.dir > 0 ? 0 : Math.PI) : (u.dir > 0 ? -Math.PI / 2 : Math.PI / 2);
      u.ut = {k: 0, l0, l1: u.lane, r0, dr: Math.atan2(Math.sin(r1 - r0), Math.cos(r1 - r0)) || Math.PI, ax: axis, p0: c.position[axis]}; u.v = 0; }   // lassú, ív menti visszafordulás (nem hirtelen)
  }
}

// --------- a belépős épületek ---------
const doors = [], signs = [];
for (const b of BUILDINGS) {
  const g = new THREE.Group(); g.position.set(b.x, 0, b.z); g.rotation.y = b.face === 1 ? 0 : Math.PI; city.add(g); b.grp = g;
  if (b.kind === 'stadium') {
    g.add(mesh(new THREE.CylinderGeometry(b.w / 2, b.w / 2 + 0.4, b.h, 24, 1, true), M(0xd9c9a6, {side: THREE.DoubleSide}), 0, b.h / 2, 0)); g.children[0].scale.z = b.d / b.w;
    const f = mesh(new THREE.CylinderGeometry(b.w / 2 - 0.6, b.w / 2 - 0.6, 0.1, 24), M(0x6fbf5a), 0, 0.12, 0, false); f.scale.z = b.d / b.w; g.add(f);
  } else if (b.kind === 'gate') {
    for (const s of [-1, 1]) g.add(mesh(new THREE.BoxGeometry(1, b.h, 1), M(0x8a6a4a), s * (b.w / 2 - 0.5), b.h / 2, 0)); g.add(mesh(new THREE.BoxGeometry(b.w + 0.6, 0.9, 1.3), M(0x6b8f3a), 0, b.h - 0.2, 0));
  } else {
    g.add(mesh(new THREE.BoxGeometry(b.w, b.h, b.d), M(b.c), 0, b.h / 2, 0));
    if (b.col <= 1 && b.row === 0 && b.kind !== 'castle') { const rf = mesh(new THREE.CylinderGeometry(0.01, Math.max(b.w, b.d) * 0.75, 2.4, 4), M(0xb85c38), 0, b.h + 1.2, 0); rf.rotation.y = Math.PI / 4; rf.scale.set(b.w / Math.max(b.w, b.d), 1, b.d / Math.max(b.w, b.d)); g.add(rf); }   // óváros: cseréptető
    if (b.kind === 'flat') g.add(mesh(new THREE.BoxGeometry(b.w + 0.3, 0.35, b.d + 0.3), M(b.roof), 0, b.h + 0.17, 0));
    else if (b.kind === 'castle') for (const sx of [-1, 1]) { g.add(mesh(new THREE.CylinderGeometry(1.1, 1.2, b.h + 2, 10), M(0xcdbfa8), sx * b.w / 2, (b.h + 2) / 2, b.d / 2 - 0.5)); g.add(mesh(new THREE.ConeGeometry(1.4, 1.8, 10), M(b.roof), sx * b.w / 2, b.h + 2.9, b.d / 2 - 0.5)); }
    else { const r = mesh(new THREE.ConeGeometry(Math.max(b.w, b.d) * 0.76, 2.2, 4), M(b.roof), 0, b.h + 1.1, 0); r.rotation.y = Math.PI / 4; r.scale.set(1, 1, b.d / b.w); g.add(r); }
    for (let fl = 1; fl * 3 < b.h - 0.5; fl++) for (const sx of [-1, 1]) g.add(mesh(new THREE.BoxGeometry(0.9, 0.9, 0.1), M(0x9fd4ff, {roughness: 0.15}), sx * (b.w / 2 - 1.1), fl * 3 - (fl === 1 ? 1.1 : 0.2), b.d / 2 + 0.02));
  }
  if (b.id === 'szuper') { g.add(mesh(new THREE.BoxGeometry(b.w - 1.2, 2.6, 0.08), M(0x9fd4ff, {roughness: 0.1}), 0, 1.6, b.d / 2 + 0.03, false)); g.add(mesh(new THREE.BoxGeometry(b.w + 0.6, 0.5, 1.6), M(0xd9534f), 0, 3.2, b.d / 2 + 0.8)); }
  const fz = b.kind === 'stadium' ? b.d / 2 : b.d / 2 + 0.02;
  g.add(mesh(new THREE.BoxGeometry(1.3, 2.2, 0.18), M(0x8a5a3c), 0, 1.1, fz)); g.add(mesh(new THREE.BoxGeometry(1.7, 0.12, 0.7), M(0x8a8f99), 0, 2.35, fz + 0.35));
  const mat = new THREE.MeshBasicMaterial({map: signTex(loc(b), '#fff4dc')}); const s = new THREE.Mesh(new THREE.PlaneGeometry(3.4, 0.85), mat); s.position.set(0, b.kind === 'stadium' ? 5.6 : 3.2, fz + 0.08); g.add(s); signs.push({mat, b});
  addCol(b.x, b.z, b.w + 0.4, b.d + 0.4, b.h + (b.kind === 'flat' || b.kind === 'stadium' ? 0.4 : 2.4)); doors.push(b);
}

// ===================== FIGURA =====================
function chibi(o) {
  const g = new THREE.Group(); const skin = M(0xf2c7a5, {flatShading: false});
  g.add(mesh(new THREE.CapsuleGeometry(0.42, 0.55, 4, 12), M(o.shirt, {flatShading: false}), 0, 1.05, 0));
  const head = new THREE.Group(); head.position.y = 2.05; g.add(head);
  head.add(mesh(new THREE.SphereGeometry(0.58, 24, 18), skin));
  const hair = mesh(new THREE.SphereGeometry(0.61, 24, 18, 0, Math.PI * 2, 0, Math.PI * 0.55), M(o.hair, {flatShading: false}), 0, 0.04, -0.03); hair.rotation.x = -0.25; head.add(hair);
  for (const sx of [-0.2, 0.2]) head.add(mesh(new THREE.SphereGeometry(0.075, 10, 8), M(0x2b2b2b, {flatShading: false}), sx, 0.02, 0.52, false));
  if (o.backpack) g.add(mesh(new THREE.BoxGeometry(0.6, 0.7, 0.3), M(0xf4a261), 0, 1.15, -0.45));
  const limbs = [];
  for (const sx of [-1, 1]) {
    const arm = new THREE.Group(); arm.position.set(sx * 0.5, 1.45, 0); g.add(arm); arm.add(mesh(new THREE.CapsuleGeometry(0.12, 0.45, 4, 8), M(o.shirt, {flatShading: false}), 0, -0.3, 0));
    const leg = new THREE.Group(); leg.position.set(sx * 0.2, 0.55, 0); g.add(leg); leg.add(mesh(new THREE.CapsuleGeometry(0.14, 0.3, 4, 8), M(o.pants, {flatShading: false}), 0, -0.22, 0));
    limbs.push({arm, leg, s: sx});
  }
  g.userData = {limbs, phase: 0}; return g;
}
function animate(ch, moving, dt, sitting) { const u = ch.userData; u.phase += dt * (moving ? 9 : 2); const a = moving ? Math.sin(u.phase) * 0.7 : 0; for (const l of u.limbs) { l.arm.rotation.x = sitting ? -0.9 : a * l.s; l.leg.rotation.x = sitting ? -1.5 : -a * l.s * 0.9; } }
const player = chibi({shirt: 0x2a9d8f, pants: 0x264653, hair: 0x5a3825, backpack: true});
const PS = 0.62; player.scale.setScalar(PS); player.position.set(RX[1] - RW / 2 - 2.4, 0.17, RZ[1] + RW / 2 + 1.2); player.rotation.y = Math.PI; city.add(player);
const cap = new THREE.Group(); cap.add(mesh(new THREE.SphereGeometry(0.63, 18, 10, 0, Math.PI * 2, 0, Math.PI * 0.42), M(0xd62828), 0, 0.08, 0)); cap.add(mesh(new THREE.BoxGeometry(0.6, 0.06, 0.45), M(0xd62828), 0, 0.3, 0.5)); cap.position.y = 2.05; cap.visible = false; player.add(cap);
let outfit = {cap: null, shirt: null};
function wear(k) {
  if (k === 'capR' || k === 'capB') { outfit.cap = k; const c = k === 'capR' ? 0xd62828 : 0x1d4e89; cap.children.forEach(m => m.material = M(c)); cap.visible = true; }
  if (k === 'shirtY' || k === 'shirtP') { outfit.shirt = k; const c = k === 'shirtY' ? 0xf2c230 : 0x7b4fb8; player.children[0].material = M(c, {flatShading: false}); player.userData.limbs.forEach(l => l.arm.children[0].material = M(c, {flatShading: false})); }
}
const walkers = []; // néhány járókelő a járdán
[[RX[2] + RW / 2 + 2.4, -20, 1], [RX[3] - RW / 2 - 2.4, 18, -1], [-12, RZ[1] - RW / 2 - 2.4, 1], [30, RZ[2] + RW / 2 + 2.4, -1]].forEach(([x, z, d], i) => { const c = chibi({shirt: [0xe9c46a, 0x8e9aaf, 0xf28482, 0x6d9dc5][i], pants: 0x4a4e69, hair: [0x2b2b2b, 0x8a5a2b][i % 2]}); c.scale.setScalar(PS); c.position.set(x, 0.17, z); c.userData.v = i % 2 === 0 && i < 2 || i === 1 ? {axis: 'z', d} : {axis: 'x', d}; city.add(c); walkers.push(c); });

// ===================== BELSŐ TEREK =====================
const room = new THREE.Scene(); room.background = new THREE.Color(0x2b2f3a); lights(room, 14);
const props = new THREE.Group(); room.add(props);
const ROOMS = {
  bakery: [0xc99b6d, 0xf3e2c4], library: [0x8a5a3c, 0xe9e0cf], castle: [0x9c9384, 0xcdbfa8], office: [0xb7b2a8, 0xe6e9ef], zoo: [0x9cc77a, 0xdcefd0], lab: [0xd6d6de, 0xf0eef7],
  market: [0xbfa57a, 0xfff6dd], sweets: [0xf3d6e0, 0xfff0f4], clothes: [0xd8cfe0, 0xfbf3fa],
  gym: [0xc79b5c, 0xe8e4da], home: [0xc6a07a, 0xfbe9dc], shop: [0xd8d2c4, 0xeaf4ef], museum: [0xb8a88a, 0xf1ead9], music: [0x8a5a3c, 0xf6e1ea], hall: [0xa79c88, 0xeeeadf],
  art: [0xd8c3a0, 0xfff6e0], theater: [0x6b2a33, 0x3a2430], workshop: [0xb08a5e, 0xefe3cf], pool: [0xcfe6ee, 0xe9f6fa]
};
function buildRoom(b) {
  props.clear(); const [fl, wl] = ROOMS[b.room];
  props.add(mesh(new THREE.BoxGeometry(14, 0.2, 12), M(fl), 0, -0.1, 0, false)); props.add(mesh(new THREE.BoxGeometry(14, 6, 0.3), M(wl), 0, 3, -6));
  for (const sx of [-1, 1]) props.add(mesh(new THREE.BoxGeometry(0.3, 6, 12), M(wl), sx * 7, 3, 0));
  props.add(mesh(new THREE.BoxGeometry(2.4, 0.12, 1.3), M(0x9b6b43), 0, 1.25, 0.6)); for (const [x, z] of [[-1, 0.1], [1, 0.1], [-1, 1.1], [1, 1.1]]) props.add(mesh(new THREE.BoxGeometry(0.1, 1.25, 0.1), M(0x6b4a2b), x, 0.62, z));
  props.add(mesh(new THREE.BoxGeometry(0.9, 0.05, 0.65), M(0xf4f1e6), 0.4, 1.34, 0.5)); // füzet
  const shelf = (x, z, cols) => { props.add(mesh(new THREE.BoxGeometry(2.4, 3.4, 0.6), M(0x7a5232), x, 1.7, z)); for (let i = 0; i < 4; i++) for (let k = 0; k < 6; k++) props.add(mesh(new THREE.BoxGeometry(0.22, 0.5, 0.4), M(cols[(i + k) % cols.length]), x - 0.9 + k * 0.36, 0.5 + i * 0.78, z + 0.12, false)); };
  const R = b.room;
  if (R === 'library') { [-5, -2.2, 2.2, 5].forEach(x => shelf(x, -5.4, [0xc0573e, 0x2f6f8f, 0xe9c46a, 0x5c4b9c])); props.add(mesh(new THREE.BoxGeometry(1.4, 0.9, 0.08), M(0x222222), 4.5, 1.8, -2)); props.add(mesh(new THREE.BoxGeometry(2.2, 1, 1), M(0xd6dbe6), 4.5, 0.5, -1.6)); }
  else if (R === 'bakery' || R === 'shop') { props.add(mesh(new THREE.BoxGeometry(9, 1.2, 1.2), M(0xb07a4f), 0, 0.6, -4)); for (let i = 0; i < 11; i++) props.add(mesh(new THREE.SphereGeometry(0.28, 10, 8), M(R === 'shop' ? carCols[i % 7] : 0xd9a45b), -4 + i * 0.8, 1.45, -4)); if (R === 'shop') [-5, 5].forEach(x => shelf(x, -5.4, [0xe76f51, 0x8ab17d, 0xe9c46a, 0xffffff])); }
  else if (R === 'market') { for (const x of [-4, 0, 4]) { props.add(mesh(new THREE.BoxGeometry(3, 1, 1.4), M(0x8b5e3c), x, 0.5, -4)); props.add(mesh(new THREE.BoxGeometry(3.2, 0.1, 1.8), M(x ? 0xe76f51 : 0x2a9d8f), x, 2.6, -4)); for (let k = 0; k < 5; k++) props.add(mesh(new THREE.SphereGeometry(0.22, 8, 6), M([0xd94f3d, 0xf0a030, 0x6cbf58][(k + x) & 1 ? 0 : 2]), x - 1.1 + k * 0.55, 1.15, -4)); } }
  else if (R === 'sweets') { props.add(mesh(new THREE.BoxGeometry(8, 1.2, 1.2), M(0xffffff, {roughness: 0.3}), 0, 0.6, -4)); for (let i = 0; i < 9; i++) props.add(mesh(new THREE.CylinderGeometry(0.3, 0.3, 0.3, 12), M([0xf4a6c0, 0x8b5e3c, 0xfff1c9][i % 3]), -3.6 + i * 0.9, 1.35, -4)); }
  else if (R === 'clothes') { for (const x of [-4, 0, 4]) { props.add(mesh(new THREE.BoxGeometry(2.6, 0.08, 0.08), M(0x888888), x, 2.4, -4)); for (let k = 0; k < 4; k++) props.add(mesh(new THREE.BoxGeometry(0.5, 0.9, 0.1), M(carCols[(k + x + 7) % 7]), x - 0.9 + k * 0.6, 1.9, -4)); } }
  else if (R === 'lab') { for (const x of [-4, 4]) { props.add(mesh(new THREE.BoxGeometry(3, 1.1, 1.2), M(0xf5f5f5), x, 0.55, -4)); props.add(mesh(new THREE.CylinderGeometry(0.15, 0.3, 0.6, 10), M(0x7fd3c3, {transparent: true, opacity: 0.8}), x, 1.4, -4)); } }
  else if (R === 'zoo') { for (const x of [-4, 4]) props.add(mesh(new THREE.IcosahedronGeometry(1.2, 0), M(0x5fae4f), x, 1.4, -4.5)); props.add(mesh(new THREE.BoxGeometry(13, 1, 0.15), M(0x8b5e3c), 0, 0.5, -3)); }
  else if (R === 'castle' || R === 'museum') { for (const x of [-4.5, 4.5]) props.add(mesh(new THREE.BoxGeometry(1.6, 2.4, 0.1), M(x < 0 ? 0xc8302f : 0x2f8a3a), x, 3.2, -5.8)); if (R === 'museum') for (const x of [-3, 0, 3]) props.add(mesh(new THREE.BoxGeometry(1, 1.2, 1), M(0xf1ead9), x, 0.6, -3.5)); }
  else if (R === 'gym' || R === 'pool') props.add(mesh(new THREE.BoxGeometry(11, 0.06, 6), M(R === 'pool' ? 0x7fc8e8 : 0x85c06f, {roughness: 0.2}), 0, 0.03, -2.5, false));
  else if (R === 'music') { props.add(mesh(new THREE.BoxGeometry(3, 1.4, 1.4), M(0x1d1d1d, {roughness: 0.3}), -3.5, 0.7, -4)); props.add(mesh(new THREE.BoxGeometry(2.6, 0.1, 0.5), M(0xffffff), -3.5, 1.45, -3.4)); }
  else if (R === 'art') { for (const x of [-4, 4]) { props.add(mesh(new THREE.BoxGeometry(1.6, 2, 0.1), M(0xffffff), x, 1.8, -4)); props.add(mesh(new THREE.BoxGeometry(1.2, 1.2, 0.05), M(x < 0 ? 0xe9c46a : 0x2a9d8f), x, 2, -3.93)); } }
  else if (R === 'theater') { props.add(mesh(new THREE.BoxGeometry(12, 0.8, 4), M(0x5a3a2a), 0, 0.4, -4)); for (const x of [-5, 5]) props.add(mesh(new THREE.BoxGeometry(2, 5, 0.2), M(0x9b1d2a), x, 2.9, -2.2)); }
  else if (R === 'workshop') { props.add(mesh(new THREE.BoxGeometry(6, 1, 1.4), M(0xc9a77c), 0, 0.5, -4)); for (let i = 0; i < 4; i++) props.add(mesh(new THREE.BoxGeometry(0.15, 0.6, 0.15), M(0x6b4a2b), -2 + i * 1.3, 1.3, -4)); }
  else if (R === 'hall') { props.add(mesh(new THREE.BoxGeometry(6, 1.1, 1.2), M(0x8a6b4f), 0, 0.55, -4)); props.add(mesh(new THREE.BoxGeometry(1.6, 1, 0.1), M(0x2f5aa0), 0, 3.5, -5.8)); }
  else if (R === 'home') { props.add(mesh(new THREE.BoxGeometry(2, 1, 1), M(0xffffff), -4.5, 0.5, -5)); props.add(mesh(new THREE.BoxGeometry(1.4, 1, 0.1), M(0x9fd4ff, {roughness: 0.1}), -4.5, 2, -5.8)); }
  else props.add(mesh(new THREE.BoxGeometry(6, 1.1, 1.2), M(0x9aa5b8), 0, 0.55, -4));
}

// ===================== ÚTKERESÉS (rács A*) =====================
const GX0 = COAST + 1, GX1 = AX1 + 2, GZ0 = AZ0 - 2, GZ1 = AZ1 + 2, CELL = 1, NX = (GX1 - GX0) / CELL | 0, NZ = (GZ1 - GZ0) / CELL | 0;
const blocked = new Uint8Array(NX * NZ);
for (let i = 0; i < NX; i++) for (let j = 0; j < NZ; j++) { const x = GX0 + (i + 0.5) * CELL, z = GZ0 + (j + 0.5) * CELL; blocked[i * NZ + j] = colliders.some(c => x > c.x0 - 0.7 && x < c.x1 + 0.7 && z > c.z0 - 0.7 && z < c.z1 + 0.7) ? 1 : 0; }
const noWalk = (x, z) => { if (x < AX0 || x > AX1 || z < AZ0 || z > AZ1 || roadAt(x, z)) return false;
  const dx = Math.min(...EX.map(r => Math.abs(x - r) - RW / 2).filter(d => d > -0.01)), dz = Math.min(...EZ.map(r => Math.abs(z - r) - RW / 2).filter(d => d > -0.01));
  if (dx < 4.4 && dz < 4.4) return false; const d = Math.min(dx, dz); return d > 3.4 || (d > 0.1 && d < 1.45); };   // fasor-sáv és belső kert: az automata ne ott menjen
const pblocked = new Uint8Array(NX * NZ);   // az automata útvonalhoz: az úttest tiltott, kivéve a zebrát
for (let i = 0; i < NX; i++) for (let j = 0; j < NZ; j++) { const x = GX0 + (i + 0.5) * CELL, z = GZ0 + (j + 0.5) * CELL; pblocked[i * NZ + j] = blocked[i * NZ + j] || (roadAt(x, z) && !zebraAt(x, z, 0.95)) || noWalk(x, z) ? 1 : 0; }
const cellOf = (x, z) => [Math.max(0, Math.min(NX - 1, (x - GX0) / CELL | 0)), Math.max(0, Math.min(NZ - 1, (z - GZ0) / CELL | 0))];
function findPath(sx, sz, tx, tz) {
  const [si, sj] = cellOf(sx, sz), [ti_, tj] = cellOf(tx, tz), N = NX * NZ, g = new Float32Array(N).fill(1e9), prev = new Int32Array(N).fill(-1), open = [];
  const h = (i, j) => Math.hypot(i - ti_, j - tj); const s = si * NZ + sj; g[s] = 0; open.push([h(si, sj), s]);
  const closed = new Uint8Array(N);
  while (open.length) {
    let bi = 0; for (let k = 1; k < open.length; k++) if (open[k][0] < open[bi][0]) bi = k; const [, cur] = open.splice(bi, 1)[0];
    if (closed[cur]) continue; closed[cur] = 1; const ci = cur / NZ | 0, cj = cur % NZ;
    if (ci === ti_ && cj === tj) break;
    for (let di = -1; di <= 1; di++) for (let dj = -1; dj <= 1; dj++) { if (!di && !dj) continue; const ni = ci + di, nj = cj + dj; if (ni < 0 || nj < 0 || ni >= NX || nj >= NZ) continue; const n = ni * NZ + nj; if (pblocked[n] && !(ni === ti_ && nj === tj)) continue; if (di && dj && (pblocked[ci * NZ + nj] || pblocked[ni * NZ + cj])) continue; const ng = g[cur] + (di && dj ? 1.414 : 1); if (ng < g[n]) { g[n] = ng; prev[n] = cur; open.push([ng + h(ni, nj), n]); } }
  }
  const tgt = ti_ * NZ + tj; if (prev[tgt] < 0 && tgt !== s) return null;
  const pts = []; for (let c = tgt; c >= 0; c = prev[c]) { pts.unshift(new THREE.Vector3(GX0 + ((c / NZ | 0) + 0.5) * CELL, 0, GZ0 + (c % NZ + 0.5) * CELL)); if (c === s) break; }
  // egyszerűsítés: kihagyja a felesleges töréspontokat, ha az egyenes szabad
  const free = (a, b) => { const n = Math.ceil(a.distanceTo(b) / 0.15); for (let k = 1; k < n; k++) { const x = a.x + (b.x - a.x) * k / n, z = a.z + (b.z - a.z) * k / n, [i, j] = cellOf(x, z); if (blocked[i * NZ + j] || (roadAt(x, z) && !zebraAt(x, z, 0.9)) || noWalk(x, z)) return false; } return true; };
  const out = [new THREE.Vector3(sx, 0, sz)]; let k = 0; while (k < pts.length - 1) { let m = pts.length - 1; while (m > k + 1 && !free(out[out.length - 1], pts[m])) m--; if (m === k + 1 && !free(out[out.length - 1], pts[m])) out.push(pts[k]); out.push(pts[m]); k = m; }
  out.push(new THREE.Vector3(tx, 0, tz)); out.shift(); return out;
}

// ===================== ÁLLAPOT, VEZÉRLÉS =====================
let waitLight = false;
// automata menet: ha a következő lépés az úttestre vezet, csak zöldnél lép le a járdáról
function mayStep(x, z, nx, nz) { const now = roadAt(x, z), nxt = roadAt(nx, nz); if (now || !nxt || nxt === 'c') return !(!now && nxt === 'c');
  const rx = EX.reduce((b, v) => Math.abs(v - nx) < Math.abs(b - nx) ? v : b, EX[0]), rz = EZ.reduce((b, v) => Math.abs(v - nz) < Math.abs(b - nz) ? v : b, EZ[0]);
  if (litAt(rx, rz)) return nxt === 'x' ? pedGo.x : pedGo.z;
  // lámpa nélküli zebra: csak akkor lép le, ha a közelben nem közeledik autó (balra-jobbra néz)
  if (cars.some(c => c.userData.ax === 'rb' && Math.hypot(c.position.x - nx, c.position.z - nz) < 4.5)) return false;
  return !cars.some(c => { const u = c.userData; if (u.ax !== (nxt === 'x' ? 'x' : 'z')) return false; const along = nxt === 'x' ? nx - c.position.x : nz - c.position.z, side = nxt === 'x' ? Math.abs(c.position.z - rz) : Math.abs(c.position.x - rx); return side < RW && along * u.dir > -3 && along * u.dir < 16 && (u.v || 0) > 0.3; }); }
let mode = 'start', view = 'drone', current = null, coins = 15, path = [];
const solved = {}, album = []; let pending = null;
const keys = {};
addEventListener('keydown', e => { if (e.target.tagName === 'INPUT') return; keys[e.key.toLowerCase()] = true; if (e.key.startsWith('Arrow')) e.preventDefault(); });
addEventListener('keyup', e => keys[e.key.toLowerCase()] = false);
const joy = {x: 0, y: 0};
{ const base = $('joy'), knob = $('knob'); let id = null; const R = 46;
  const set = e => { const r = base.getBoundingClientRect(); let dx = e.clientX - (r.left + r.width / 2), dy = e.clientY - (r.top + r.height / 2); const d = Math.hypot(dx, dy); if (d > R) { dx *= R / d; dy *= R / d; } knob.style.transform = `translate(${dx}px,${dy}px)`; joy.x = dx / R; joy.y = -dy / R; };
  base.addEventListener('pointerdown', e => { e.preventDefault(); id = e.pointerId; base.setPointerCapture(id); set(e); });
  base.addEventListener('pointermove', e => { if (e.pointerId === id) set(e); });
  const end = e => { if (e.pointerId !== id) return; id = null; joy.x = joy.y = 0; knob.style.transform = ''; }; base.addEventListener('pointerup', end); base.addEventListener('pointercancel', end); }
const ray = new THREE.Raycaster(), plane = new THREE.Plane(new THREE.Vector3(0, 1, 0), 0), v2 = new THREE.Vector2(), hit = new THREE.Vector3();
const marker = mesh(new THREE.RingGeometry(0.35, 0.5, 24), new THREE.MeshBasicMaterial({color: 0xffffff}), 0, 0.2, 0, false); marker.rotation.x = -Math.PI / 2; marker.visible = false; city.add(marker);
function goTo(x, z) { walkT = 0; const p = findPath(player.position.x, player.position.z, x, z); if (p) { path = p; marker.position.set(x, 0.2, z); marker.visible = true; } }
function tapGo(e) {
  if (mode !== 'city') return; const r = renderer.domElement.getBoundingClientRect();
  v2.set((e.clientX - r.left) / r.width * 2 - 1, -(e.clientY - r.top) / r.height * 2 + 1); ray.setFromCamera(v2, camera);
  if (ray.ray.intersectPlane(plane, hit)) goTo(hit.x, hit.z);
}
function blockedAt(x, z) { if (x < COAST + 1 || x > GX1 || z < GZ0 || z > GZ1) return true; return colliders.some(c => x > c.x0 - 0.35 && x < c.x1 + 0.35 && z > c.z0 - 0.35 && z < c.z1 + 0.35); }

// ===================== FELÜLET =====================
function setCoins(n) { coins = n; $('coins').textContent = CFG ? CFG.coins : coins; $('coinbox').classList.remove('pop'); void $('coinbox').offsetWidth; $('coinbox').classList.add('pop'); }
function addMsg(who, text) { const d = document.createElement('div'); d.className = 'msg ' + who; d.textContent = text; $('msgs').append(d); $('msgs').scrollTop = 1e6; return d; }
function addRow(btns) { const row = document.createElement('div'); row.className = 'opts'; for (const [label, fn, cls] of btns) { const b = document.createElement('button'); b.type = 'button'; b.textContent = label; if (cls) b.className = cls; b.onclick = () => fn(b); row.append(b); } $('msgs').append(row); $('msgs').scrollTop = 1e6; return row; }
function openChat(o) { $('panel').classList.toggle('open', o); $('chatbtn').classList.toggle('hide', o || mode !== 'room'); }
const QUICK = { // gyors próbakérdések a vázhoz, nyelvenként
  hu: {pekseg: ['3 tálcán 4-4 kifli van. Hány kifli ez összesen?', ['7', '12', '10'], 1], bank: ['20 érméd van, 8-at elköltesz. Mennyi marad?', ['12', '28', '10'], 0], konyvtar: ['Melyik gombbal törlöd a kurzor ELŐTTI betűt?', ['Enter', 'Backspace', 'Shift'], 1], var: ['Melyik várat védték meg 1456-ban?', ['Eger', 'Nándorfehérvár', 'Szigetvár'], 1], szalloda: ['Hogy mondod angolul: „Jó reggelt”?', ['Good night', 'Good morning', 'Goodbye'], 1], kikoto: ['Melyik óceán van Európától nyugatra?', ['Csendes', 'Atlanti', 'Indiai'], 1], allatkert: ['Mit eszik a zsiráf?', ['Faleveleket', 'Halat', 'Húst'], 0], labor: ['Hány fokon forr a víz?', ['50 °C', '100 °C', '200 °C'], 1], stadion: ['Mit csinálunk edzés előtt?', ['Bemelegítünk', 'Eszünk sokat', 'Alszunk'], 0], otthon: ['Hány percig mossunk fogat?', ['½', '2', '10'], 1]},
  es: {pekseg: ['Hay 3 bandejas con 4 cruasanes. ¿Cuántos hay?', ['7', '12', '10'], 1], bank: ['Tienes 20 monedas y gastas 8. ¿Cuántas quedan?', ['12', '28', '10'], 0], konyvtar: ['¿Qué palabra es un verbo?', ['mesa', 'correr', 'azul'], 1], var: ['¿Para qué servía un castillo?', ['Para jugar', 'Para proteger', 'Para vender pan'], 1], szalloda: ['¿Cómo se dice «Buenos días» en inglés?', ['Good night', 'Good morning', 'Goodbye'], 1], kikoto: ['¿Qué océano baña la costa de Cádiz?', ['Pacífico', 'Atlántico', 'Índico'], 1], allatkert: ['¿Qué come la jirafa?', ['Hojas', 'Pescado', 'Carne'], 0], labor: ['¿A cuántos grados hierve el agua?', ['50 °C', '100 °C', '200 °C'], 1], stadion: ['¿Qué hacemos antes de entrenar?', ['Calentamos', 'Comemos mucho', 'Dormimos'], 0], otthon: ['¿Cuántos minutos nos lavamos los dientes?', ['½', '2', '10'], 1]}
};
const CARDS = {hu: [['👑', 'Mátyás király'], ['📐', 'Pitagorasz'], ['✒️', 'Petőfi Sándor'], ['⛵', 'Kolumbusz'], ['🔭', 'Galilei'], ['🧪', 'Marie Curie'], ['🎻', 'Liszt Ferenc'], ['🏰', 'Hunyadi János'], ['💡', 'Edison'], ['🌍', 'Magellán'], ['🎨', 'Munkácsy'], ['🦁', 'Oroszlán']],
  es: [['👑', 'Isabel la Católica'], ['📐', 'Pitágoras'], ['✒️', 'Cervantes'], ['⛵', 'Colón'], ['🔭', 'Galileo'], ['🧪', 'Marie Curie'], ['🎻', 'Albéniz'], ['🏰', 'El Cid'], ['💡', 'Edison'], ['🌍', 'Elcano'], ['🎨', 'Velázquez'], ['🦁', 'León']]};
// ===================== BEJÁRHATÓ KÖNYVTÁR (első belső tér) =====================
// Egyszerű próbaformák: a Tripo-modellek (polc, asztal zöld lámpával, pult, számítógépes asztal…) később ugyanide kerülnek.
// A gyerek bejárja a termet; az olvasóasztalnál / a számítógépnél választja ki, mit tanul.
const inside = new THREE.Scene(); inside.background = new THREE.Color(0x2a2420); lights(inside, 14);
inside.add(new THREE.AmbientLight(0xffe7c4, 0.35));
const ig = new THREE.Group(); inside.add(ig);
let kidTarget = null, glide = null, icols = [], ispots = [], curSpot = null, cityPos = new THREE.Vector3(), cityYaw = 0, insideB = null;
const icol = (x, z, w, d, tall) => icols.push({x0: x - w / 2, x1: x + w / 2, z0: z - d / 2, z1: z + d / 2, tall});
const iblocked = (x, z) => icols.some(c => x > c.x0 - 0.35 && x < c.x1 + 0.35 && z > c.z0 - 0.35 && z < c.z1 + 0.35);
function buildLibrary(b) {
  ig.clear(); icols = []; ispots = [];
  const W = 12, Dz = 10, H = 4.4, wood = M(0x7a4e2d), dark = M(0x4a2e1c), cream = M(0xefe4cf), green = M(0x2f6b45);
  // padló (parketta-csíkok), falak lambériával, mennyezeti gerendák
  for (let i = -W; i < W; i += 1.2) ig.add(mesh(new THREE.BoxGeometry(1.18, 0.1, 2 * Dz), M(((i / 1.2) | 0) % 2 ? 0x9a6a44 : 0x8c5f3c), i + 0.6, -0.05, 0, false));
  const wall = (x, z, w, d) => { ig.add(mesh(new THREE.BoxGeometry(w, H, d), cream, x, H / 2, z)); ig.add(mesh(new THREE.BoxGeometry(w + 0.02, 1.1, d + 0.02), wood, x, 0.55, z, false)); icol(x, z, w, d, true); };
  wall(0, -Dz, 2 * W, 0.3); wall(-W, 0, 0.3, 2 * Dz); wall(W, 0, 0.3, 2 * Dz); wall(-6.75, Dz, 10.5, 0.3); wall(6.75, Dz, 10.5, 0.3);   // bejárat középen
  for (let x = -W + 2; x < W; x += 4) ig.add(mesh(new THREE.BoxGeometry(0.35, 0.35, 2 * Dz), dark, x, H - 0.2, 0, false));
  ig.add(mesh(new THREE.BoxGeometry(5, 0.02, 7), M(0x8e2f35), 1, 0.02, 1, false));   // nagy szőnyeg
  // könyvespolc-sorok (bal oldal), kétoldalas, színes könyvekkel; köztük széles folyosó
  const books = [], bookCols = [0xb23a48, 0x2f5d8a, 0x3d7a4f, 0xd9a441, 0x6b4c9a, 0x8c5a2b, 0x1f7a7a, 0xc96f3b];
  const shelfRow = (z) => { const x0 = -W + 0.6, len = 7.6, cx = x0 + len / 2; ig.add(mesh(new THREE.BoxGeometry(len, 2.8, 0.7), wood, cx, 1.4, z)); ig.add(mesh(new THREE.BoxGeometry(len + 0.2, 0.15, 0.85), dark, cx, 2.87, z));
    for (let lv = 0; lv < 5; lv++) for (const side of [-1, 1]) { let x = x0 + 0.15; while (x < x0 + len - 0.3) { const w = 0.1 + ((x * 37 + lv * 11 + side) % 7 + 7) % 7 * 0.015, h = 0.32 + (((x * 53 + lv) % 5 + 5) % 5) * 0.04; books.push([x + w / 2, 0.22 + lv * 0.53 + h / 2, z + side * 0.36, w, h, bookCols[Math.abs((x * 91 + lv * 7 + side * 3) | 0) % 8]]); x += w + 0.01; } }
    icol(cx, z, len, 0.8); };
  for (const z of [-8, -4.8, -1.6, 1.6]) shelfRow(z);
  { const bm = new THREE.InstancedMesh(new THREE.BoxGeometry(1, 1, 0.24), new THREE.MeshStandardMaterial({roughness: 0.8, flatShading: true}), books.length), o = new THREE.Object3D(), c = new THREE.Color();
    books.forEach(([x, y, z, w, h, col], i) => { o.position.set(x, y, z); o.scale.set(w, h, 1); o.updateMatrix(); bm.setMatrixAt(i, o.matrix); bm.setColorAt(i, c.set(col)); }); ig.add(bm); }
  ig.add(mesh(new THREE.BoxGeometry(0.08, 3, 0.08), M(0xb08d57), -6, 1.5, -3.2)); ig.add(mesh(new THREE.BoxGeometry(0.08, 3, 0.08), M(0xb08d57), -5.4, 1.5, -3.2));   // gördülő létra
  for (let k = 0; k < 7; k++) ig.add(mesh(new THREE.BoxGeometry(0.6, 0.05, 0.08), M(0xb08d57), -5.7, 0.3 + k * 0.4, -3.2, false));
  // olvasóasztalok zöld lámpákkal
  const table = (x, z) => { ig.add(mesh(new THREE.BoxGeometry(4.2, 0.12, 1.5), wood, x, 0.95, z)); for (const [dx, dz] of [[-1.9, -0.6], [1.9, -0.6], [-1.9, 0.6], [1.9, 0.6]]) ig.add(mesh(new THREE.BoxGeometry(0.12, 0.95, 0.12), dark, x + dx, 0.47, z + dz));
    for (const dx of [-1, 1]) { ig.add(mesh(new THREE.CylinderGeometry(0.12, 0.16, 0.06, 12), M(0xc9a24a), x + dx, 1.04, z)); ig.add(mesh(new THREE.CylinderGeometry(0.03, 0.03, 0.4, 8), M(0xc9a24a), x + dx, 1.25, z));
      const shade = mesh(new THREE.CylinderGeometry(0.1, 0.32, 0.2, 16, 1, true), new THREE.MeshStandardMaterial({color: 0x1f7a44, emissive: 0x1f7a44, emissiveIntensity: 0.5, side: THREE.DoubleSide}), x + dx, 1.45, z); shade.rotation.z = Math.PI / 2; ig.add(shade);
      const pl = new THREE.PointLight(0xfff0c8, 1.2, 4); pl.position.set(x + dx, 1.3, z); ig.add(pl); }
    ig.add(mesh(new THREE.BoxGeometry(0.5, 0.04, 0.35), M(0xf4ecd8), x - 0.3, 1.03, z + 0.3)); ig.add(mesh(new THREE.BoxGeometry(0.35, 0.18, 0.25), M(0xb23a48), x + 0.4, 1.1, z - 0.3));
    for (const dx of [-1.3, 0, 1.3]) for (const s of [-1, 1]) { ig.add(mesh(new THREE.BoxGeometry(0.5, 0.08, 0.5), green, x + dx, 0.55, z + s * 1.15)); ig.add(mesh(new THREE.BoxGeometry(0.5, 0.6, 0.08), wood, x + dx, 0.85, z + s * 1.4)); }
    icol(x, z, 4.4, 1.6); };
  table(1.5, -3.5); table(1.5, 2.5);
  // kölcsönzőpult + könyvtáros
  ig.add(mesh(new THREE.BoxGeometry(3.4, 1.1, 1.1), wood, 7.5, 0.55, 6)); ig.add(mesh(new THREE.BoxGeometry(3.6, 0.08, 1.3), dark, 7.5, 1.14, 6));
  ig.add(mesh(new THREE.BoxGeometry(0.7, 0.45, 0.05), M(0x22262d), 8.3, 1.42, 6.3)); ig.add(mesh(new THREE.CylinderGeometry(0.08, 0.1, 0.08, 12), M(0xc9a24a), 6.8, 1.22, 6.1)); icol(7.5, 6, 3.6, 1.3);
  { const lib = chibi({shirt: 0x6b4c9a, pants: 0x2b2b3a, hair: 0x8a8a8a}); lib.position.set(7.5, 0, 5); lib.rotation.y = Math.PI; ig.add(lib); }
  // számítógépes terem (hátul jobbra), ajtónyílással
  for (const [x, w] of [[5.25, 2.5], [10.75, 2.5]]) { ig.add(mesh(new THREE.BoxGeometry(w, H, 0.25), M(0xdfe7ee), x, H / 2, -2.2)); icol(x, -2.2, w, 0.25, true); }
  ig.add(mesh(new THREE.BoxGeometry(0.25, H, 7.8), M(0xdfe7ee), 4, H / 2, -6.1)); icol(4, -6.1, 0.25, 7.8, true);
  for (const x of [6, 8.3, 10.6]) for (const z of [-8.6, -5.2]) { ig.add(mesh(new THREE.BoxGeometry(1.6, 0.08, 0.8), M(0xd8c3a0), x, 0.8, z)); ig.add(mesh(new THREE.BoxGeometry(0.08, 0.8, 0.7), M(0x9aa3ad), x - 0.7, 0.4, z)); ig.add(mesh(new THREE.BoxGeometry(0.08, 0.8, 0.7), M(0x9aa3ad), x + 0.7, 0.4, z));
    ig.add(mesh(new THREE.BoxGeometry(0.8, 0.5, 0.05), M(0x1d2330), x, 1.15, z - 0.25)); ig.add(mesh(new THREE.PlaneGeometry(0.72, 0.42), new THREE.MeshStandardMaterial({color: 0x5aa9e6, emissive: 0x3d8fd0, emissiveIntensity: 0.8}), x, 1.15, z - 0.22));
    ig.add(mesh(new THREE.BoxGeometry(0.5, 0.06, 0.5), M(0x2f6fb4), x, 0.5, z + 0.7)); icol(x, z, 1.6, 0.9); }
  // olvasósarok: fotelek, állólámpa, növények
  for (const [x, z, r] of [[-9.5, 7, 0.4], [-7.3, 7.6, -0.4]]) { const a = new THREE.Group(); a.position.set(x, 0, z); a.rotation.y = r; a.add(mesh(new THREE.BoxGeometry(1.1, 0.5, 1), green, 0, 0.35, 0)); a.add(mesh(new THREE.BoxGeometry(1.1, 0.9, 0.25), green, 0, 0.8, -0.45)); for (const s of [-1, 1]) a.add(mesh(new THREE.BoxGeometry(0.2, 0.7, 1), green, s * 0.55, 0.5, 0)); ig.add(a); icol(x, z, 1.2, 1.2); }
  ig.add(mesh(new THREE.CylinderGeometry(0.03, 0.03, 1.8, 8), M(0x2b2b2b), -11, 0.9, 8.8)); ig.add(mesh(new THREE.ConeGeometry(0.3, 0.35, 16, 1, true), new THREE.MeshStandardMaterial({color: 0xf3e2b0, emissive: 0xf3d58a, emissiveIntensity: 0.6, side: THREE.DoubleSide}), -11, 1.9, 8.8));
  for (const [x, z] of [[-11, -9.2], [11, 9], [3.5, 9], [-3.5, 9]]) { ig.add(mesh(new THREE.CylinderGeometry(0.3, 0.24, 0.5, 12), M(0xd9c7a8), x, 0.25, z)); ig.add(mesh(new THREE.IcosahedronGeometry(0.55, 0), M(0x3d8a4a), x, 0.95, z)); icol(x, z, 0.7, 0.7); }
  // helyek, ahol tanulni lehet (a szerver tantárgyai szerint)
  const subs = subjFor(b.id), digi = subs.find(s => /digit|inform/i.test(s.n)), rest = subs.filter(s => s !== digi);
  const spot = (x, z, label, act, s, via) => ispots.push({x, z, label, act, s, via});
  if (rest[0]) spot(1.5, -1.9, '📖 ' + rest[0].n, () => sitLesson(rest[0]), rest[0], [[-1.4, 6], [-1.4, -1.9]]);
  if (rest[1]) spot(1.5, 4.1, '📖 ' + rest[1].n, () => sitLesson(rest[1]), rest[1], [[1.5, 6]]);
  for (let i = 2; i < rest.length; i++) spot(-2.6, -3.2 + (i - 2) * 3.2, '📚 ' + rest[i].n, () => sitLesson(rest[i]), rest[i], [[-2.6, 6]]);
  spot(8.3, -3.6, '💻 ' + (digi ? digi.n : t('computers')), () => digi ? sitLesson(digi) : (openChat(true), $('msgs').innerHTML = '', addMsg('t', t('pcSoon'))), digi, [[4.6, 7.4], [4.6, -1], [8.3, -1]]);
  spot(7.5, 4.4, '🛎️ ' + t('lend'), () => { openChat(true); $('msgs').innerHTML = ''; addMsg('t', t('lendSoon')); });
  if (!subs.length && factsFor(b.id)) spot(1.5, -1.9, '💡 ' + t('moreFact'), () => { openChat(true); $('msgs').innerHTML = ''; lessonChat(b); });
}
function sitLesson(s) { openChat(true); $('msgs').innerHTML = ''; addMsg('t', t('today'));
  const foreign = /idegen|extranjera/i.test((s.value || '') + ' ' + s.n);
  const modes = lang => addRow([[t('voiceLesson'), () => openLesson(s, 'voice', lang)], [t('chatLesson'), () => openLesson(s, 'chat', lang)]]);
  addMsg('me', s.n);
  if (!REAL) { addMsg('t', t('next')(s.n)); return; }
  if (foreign) { addMsg('t', t('whichLang')); addRow((L === 'es' ? [['angol', 'Inglés'], ['nemet', 'Alemán'], ['francia', 'Francés']] : [['angol', 'Angol'], ['nemet', 'Német'], ['spanyol', 'Spanyol']]).map(([v, n]) => [n, () => { addMsg('me', n); modes(v); }])); }
  else modes(null); }
function enterInside(b) {
  mode = 'inside'; current = b; insideB = b; buildLibrary(b); cityPos.copy(player.position); cityYaw = camYaw;
  inside.add(player); player.position.set(0, 0, 8.6); player.rotation.y = Math.PI; camYaw = Math.PI; camera.position.set(0, 5.5, 13); camLook.set(0, 0.8, 7);
  $('enter').classList.remove('show'); $('exit').classList.add('show'); for (const id of ['mini', 'wherebtn', 'viewbtn']) $(id).classList.add('hide'); $('joy').classList.remove('hide');
  $('ptitle').textContent = loc(b); $('pai').textContent = t('ai'); $('msgs').innerHTML = ''; addMsg('t', t('libHi')); openChat(false); walkT = 0; curSpot = null;
  if (kidTarget) { const sp = ispots.find(s => s.s && s.s.n === kidTarget) || ispots.find(s => s.s); kidTarget = null; if (sp) glide = {pts: [...(sp.via || []), [sp.x, sp.z]], sp}; } }
function tickInside(dt) {
  let ix = (keys['arrowright'] || keys['d'] ? 1 : 0) - (keys['arrowleft'] || keys['a'] ? 1 : 0) + joy.x, iy = (keys['arrowup'] || keys['w'] ? 1 : 0) - (keys['arrowdown'] || keys['s'] ? 1 : 0) + joy.y;
  const im = Math.min(1, Math.hypot(ix, iy)); let moving = false;
  if (glide) { const [gx, gz] = glide.pts[0], dx = gx - player.position.x, dz = gz - player.position.z, d = Math.hypot(dx, dz);   // automata séta (kicsik)
    if (d < 0.15) { glide.pts.shift(); if (!glide.pts.length) { const sp = glide.sp; glide = null; sp.act(); } } else { player.rotation.y = Math.atan2(dx, dz); const st = Math.min(d, 2.4 * dt); player.position.x += dx / d * st; player.position.z += dz / d * st; moving = true; } }
  else if (im > 0.15 && !$('panel').classList.contains('open')) { const want = camYaw + Math.atan2(-ix, iy); let dr = want - player.rotation.y; dr = Math.atan2(Math.sin(dr), Math.cos(dr)); player.rotation.y += dr * Math.min(1, dt * 7);
    const sp = 2.6 * im * dt, nx = player.position.x + Math.sin(player.rotation.y) * sp, nz = player.position.z + Math.cos(player.rotation.y) * sp;
    if (!iblocked(nx, player.position.z)) player.position.x = nx; if (!iblocked(player.position.x, nz)) player.position.z = nz; moving = true; }
  if (player.position.z > 9.6) { leave(); return; }   // kisétált az ajtón
  animate(player, moving, dt);
  if (moving) { let dy = player.rotation.y - camYaw; dy = Math.atan2(Math.sin(dy), Math.cos(dy)); camYaw += dy * Math.min(1, dt * 1.8); }
  const p = player.position, fx = Math.sin(camYaw), fz = Math.cos(camYaw); let dist = 5.5;
  for (let s = 1; s <= 14; s++) { const d = s * 0.4, x = p.x - fx * d, z = p.z - fz * d; if (Math.abs(x) > 11.6 || Math.abs(z) > 9.6 || icols.some(c => c.tall && x > c.x0 - 0.3 && x < c.x1 + 0.3 && z > c.z0 - 0.3 && z < c.z1 + 0.3)) { dist = Math.max(1.6, d - 0.4); break; } }
  camera.position.lerp(tmp.set(p.x - fx * dist, 2.2 + dist * 0.75, p.z - fz * dist), Math.min(1, dt * 4)); camLook.lerp(tmp.set(p.x + fx * 1.5, 0.9, p.z + fz * 1.5), Math.min(1, dt * 5)); camera.lookAt(camLook);
  let sp = null; for (const s of ispots) if (Math.hypot(p.x - s.x, p.z - s.z) < 1.5) sp = s;
  if (sp !== curSpot) { curSpot = sp; const el = $('enter'); if (sp) { el.textContent = sp.label; el.classList.add('show'); } else el.classList.remove('show'); }
  renderer.render(inside, camera);
}

function enter(b) {
  if (b.id === 'konyvtar') return enterInside(b);
  mode = 'room'; current = b; buildRoom(b); $('enter').classList.remove('show'); $('exit').classList.add('show');
  for (const id of ['mini', 'wherebtn', 'viewbtn', 'joy']) $(id).classList.add('hide');
  $('ptitle').textContent = loc(b); $('pai').textContent = SHOPS[b.id] ? '🛒' : t('ai'); $('msgs').innerHTML = '';
  if (!SHOPS[b.id]) walkT = 0;
  if (SHOPS[b.id]) shopChat(b); else lessonChat(b);
  openChat(true);
}
function lessonChat(b) {
  if (b.id === 'otthon') { addRow([[t('dinner'), () => dinner()]]); }
  const subs = subjFor(b.id);
  if (!subs.length && factsFor(b.id)) { const f = factsFor(b.id), mg = minGrade(b.id); addMsg('t', t('explore')(mg)); let k = 0; const show = () => { addMsg('t', '💡 ' + f[k % f.length]); k++; }; show(); addRow([[t('moreFact'), () => show()]]); return; }
  if (!subs.length) { if (b.id === 'otthon') return; const mg = minGrade(b.id); addMsg('t', mg ? t('closed')(SUBJECTS[L].find(s => s.b.includes(b.id)).n, mg) : t('nothere')); return; }
  if (REAL && grade <= 2 && kidTarget) { const s = subs.find(x => x.n === kidTarget) || subs[0]; kidTarget = null; sitLesson(s); return; }
  if (REAL) { addMsg('t', t('today')); for (const s of subs) { const foreign = /idegen|extranjera/i.test(s.value + ' ' + s.n);
      addRow([[s.n, () => { addMsg('me', s.n);
        const modes = lang => addRow([[t('voiceLesson'), () => openLesson(s, 'voice', lang)], [t('chatLesson'), () => openLesson(s, 'chat', lang)]]);
        if (foreign) { addMsg('t', t('whichLang')); addRow((L === 'es' ? [['angol', 'Inglés'], ['nemet', 'Alemán'], ['francia', 'Francés']] : [['angol', 'Angol'], ['nemet', 'Német'], ['spanyol', 'Spanyol']]).map(([v, n]) => [n, () => { addMsg('me', n); modes(v); }])); }
        else modes(null); }]]); }
    return; }
  addMsg('t', t('today')); addRow(subs.map(s => [s.n, () => { addMsg('me', s.n); addMsg('t', t('next')(s.n)); }]));
  const q = QUICK[L][b.id]; if (!q) return;
  addMsg('t', t('quick') + ' ' + q[0]);
  addRow(q[1].map((o, i) => [o, bt => { addMsg('me', o); if (i === q[2]) { bt.classList.add('good'); if (!solved[L + b.id]) { solved[L + b.id] = 1; save(); addMsg('t', t('goodSticker')); } else addMsg('t', t('done')); } else { bt.classList.add('bad'); addMsg('t', t('again')); } }]));
}
function openLesson(s, mdl, lang) { try { openLesson0(s, mdl, lang); } catch (e) { console.error(e); location.href = CFG.chatBase + '?subject=' + encodeURIComponent(s.value) + '&mode=' + encodeURIComponent(mdl) + (lang ? '&language=' + encodeURIComponent(lang) : ''); } }
function openLesson0(s, mdl, lang) {
  const url = CFG.chatBase + '?subject=' + encodeURIComponent(s.value) + '&mode=' + encodeURIComponent(mdl) + (lang ? '&language=' + encodeURIComponent(lang) : '');
  const ov = document.createElement('div'); ov.id = 'lessonov'; ov.style.cssText = 'position:fixed;inset:0;z-index:50;background:#fff;display:flex;flex-direction:column';
  const bar = document.createElement('div'); bar.style.cssText = 'display:flex;align-items:center;gap:10px;padding:8px 12px;background:#17342C;color:#fff;font:700 15px Nunito,system-ui';
  const back = document.createElement('button'); back.type = 'button'; back.textContent = '🏙️ ' + t('backCity'); back.style.cssText = 'background:#2F8FD8;color:#fff;border:0;border-radius:12px;padding:10px 16px;font:800 15px Nunito,system-ui;cursor:pointer';
  const tt = document.createElement('span'); tt.textContent = (current ? loc(current) + ' · ' : '') + s.n; bar.append(back, tt);
  const fr = document.createElement('iframe'); fr.src = url; fr.title = s.n; fr.style.cssText = 'flex:1;border:0;width:100%'; fr.allow = 'microphone; autoplay';
  ov.append(bar, fr); document.body.append(ov); const prev = mode; mode = 'lesson';
  back.onclick = () => { ov.remove(); mode = prev; };
}
// ---------- „valódi élet”: napi bevásárlólista, boltok, pénzbeosztás ----------
const ITEMS = {bread: ['🍞', 2, 'food'], milk: ['🥛', 2, 'food'], eggs: ['🥚', 2, 'food'], cheese: ['🧀', 3, 'food'], apple: ['🍎', 1, 'healthy'], carrot: ['🥕', 1, 'healthy'], tomato: ['🍅', 1, 'healthy'], banana: ['🍌', 1, 'healthy'],
  candy: ['🍬', 3, 'sweet'], choco: ['🍫', 3, 'sweet'], ice: ['🍦', 3, 'sweet'], cake: ['🍰', 4, 'sweet'], pack: ['🎴', 10, 'card'], capR: ['🧢', 6, 'wear'], capB: ['🧢', 6, 'wear'], shirtY: ['👕', 8, 'wear'], shirtP: ['👕', 8, 'wear']};
const SHOPS = {szuper: {hi: 'superHi', items: ['bread', 'milk', 'eggs', 'cheese', 'apple', 'banana', 'carrot', 'choco']}, bolt: {hi: 'shopHi', items: ['bread', 'milk', 'eggs', 'cheese', 'pack']}, piac: {hi: 'marketHi', items: ['apple', 'carrot', 'tomato', 'banana']},
  cukraszda: {hi: 'sweetsHi', items: ['choco', 'ice', 'cake', 'candy']}, ruhabolt: {hi: 'clothesHi', items: ['capR', 'capB', 'shirtY', 'shirtP']}};
let day = 1, bought = {}, eatenH = 0, eatenS = 0;
const needsFor = g => g <= 2 ? ['bread'] : g <= 4 ? ['bread', 'milk'] : ['bread', 'milk', 'eggs', 'apple'];
const missing = () => needsFor(grade).filter(k => !bought[k]);
const missingCost = () => missing().reduce((s, k) => s + ITEMS[k][1], 0);
function renderNeeds() { const el = $('needs'); el.innerHTML = ''; const s = document.createElement('span'); s.textContent = t('needT') + ' '; el.append(s); for (const k of needsFor(grade)) { const b = document.createElement('b'); b.textContent = ITEMS[k][0] + (bought[k] ? '✔' : '✗'); b.className = bought[k] ? 'ok' : 'no'; el.append(b); } }
function doBuy(k) {
  const [e, p, kind] = ITEMS[k]; setCoins(coins - p); bought[k] = (bought[k] || 0) + 1; addMsg('me', `${e} ${t(k)}`); addMsg('t', t('bought')(t(k)));
  if (kind === 'healthy') { eatenH++; addMsg('t', t('healthy')); } if (kind === 'sweet') { eatenS++; addMsg('t', t('sweet')); if (eatenS >= 2) addMsg('t', t('many')); }
  if (kind === 'card') openPack(); if (kind === 'wear') { wear(k); addMsg('t', t('wear')); }
  renderNeeds(); save();
}
function shopChat(b) {
  const sh = SHOPS[b.id]; addMsg('t', t(sh.hi));
  if (missing().length) addMsg('t', t('needT') + ' ' + missing().map(k => ITEMS[k][0] + ' ' + t(k)).join(', '));
  addRow(sh.items.map(k => [`${ITEMS[k][0]} ${t(k)} · ${ITEMS[k][1]} 🪙`, () => {
    const [, p, kind] = ITEMS[k];
    if (coins < p) { addMsg('t', t('nomoney')); return; }
    const luxury = kind === 'sweet' || kind === 'wear' || kind === 'card';
    if (luxury && missing().length && coins - p < missingCost()) {   // figyelmeztet, ha a „luxus” miatt nem jutna vacsorára
      addMsg('t', t('warnBuy')(t(k), missing().map(x => t(x)).join(', ')));
      addRow([[t('yesBuy'), () => doBuy(k)], [t('noBuy'), bt => { bt.classList.add('good'); addMsg('t', t('wise')); }]]); return;
    }
    doBuy(k);
  }]));
}
function dinner() {
  const miss = missing();
  if (!miss.length) { setCoins(coins + 3); addMsg('t', t('dinnerOk')); } else addMsg('t', t('dinnerMiss')(miss.map(k => t(k)).join(', ')));
  addMsg('t', t('plate')(eatenH, eatenS));
  day++; bought = {}; eatenH = 0; eatenS = 0; setCoins(coins + 5); addMsg('t', t('newDay')(day)); renderNeeds(); save();
}
function openPack() {
  const list = CARDS[L], free = list.map((c, i) => i).filter(i => !album.includes(i)); const idx = free.length ? free[Math.random() * free.length | 0] : Math.random() * list.length | 0; pending = idx;
  $('pcard').innerHTML = `<div class="big-e"></div><div class="cn"></div>`; $('pcard').children[0].textContent = list[idx][0]; $('pcard').children[1].textContent = list[idx][1];
  $('ptitle2').textContent = t('newCard'); $('stick').textContent = t('stick'); $('packm').classList.add('show');
}
$('stick').onclick = () => { if (pending != null && !album.includes(pending)) album.push(pending); save(); pending = null; $('packm').classList.remove('show'); showAlbum(true); addMsg('t', t('stuck')); };
function showAlbum(flash) {
  const g = $('agrid'); g.innerHTML = ''; CARDS[L].forEach(([e, n], i) => { const d = document.createElement('div'); d.className = 'slot' + (album.includes(i) ? ' full' : ''); d.innerHTML = '<span></span><small></small>'; d.children[0].textContent = album.includes(i) ? e : t('empty'); d.children[1].textContent = album.includes(i) ? n : ''; if (flash && i === album[album.length - 1]) d.classList.add('flash'); g.append(d); });
  $('atitle').textContent = t('albumT') + ` (${album.length}/${CARDS[L].length})`; $('aclose').textContent = t('close'); $('albumm').classList.add('show');
}
$('albumbtn').onclick = () => showAlbum(false); $('aclose').onclick = () => $('albumm').classList.remove('show');
function leave() { if (mode === 'inside') { city.add(player); player.position.copy(cityPos); camYaw = cityYaw; curSpot = null; }
  if (current && current.face) { player.rotation.y = current.face === 1 ? 0 : Math.PI; camYaw = player.rotation.y + Math.PI; userHold = 0; player.position.z += current.face * 0.6; /* kilép a járdára; a kamera az utca felől néz rá */ const p = player.position, D = 8.5 * zoom; camOff = 0; camDist = D; camH = (2.6 + D * 0.58) * tilt; camera.position.set(p.x - Math.sin(camYaw) * D, camH, p.z - Math.cos(camYaw) * D); camLook.set(p.x, 0.8, p.z); }   // kilépéskor háttal az ajtónak, a kamera az utca felől
  mode = 'city'; current = null; $('exit').classList.remove('show'); for (const id of ['mini', 'wherebtn', 'viewbtn', 'joy']) $(id).classList.remove('hide'); openChat(false); $('chatbtn').classList.add('hide'); nearDoor = null; }
$('exit').onclick = leave; $('pclose').onclick = () => openChat(false); $('chatbtn').onclick = () => openChat(true);
$('enter').onclick = () => { if (mode === 'inside') { if (curSpot) curSpot.act(); return; } if (nearDoor) enter(nearDoor); };
$('send').onclick = () => { const v = $('inp').value.trim(); if (!v) return; addMsg('me', v); $('inp').value = ''; addMsg('t', t('mock')); };
$('inp').addEventListener('keydown', e => { if (e.key === 'Enter') $('send').click(); });
$('viewbtn').onclick = () => { view = view === 'drone' ? 'eye' : 'drone'; applyLang(); };
// „Hova menjek?”: az évfolyam tantárgyai, mindegyik a saját épületéhez vezet
$('wherebtn').onclick = () => {
  const l = $('wlist'); l.innerHTML = '';
  const subs = REAL || SUBJECTS[L].filter(s => grade >= s.g[0] && grade <= s.g[1]);
  for (const s of subs) for (const bid of s.b) { const b = BUILDINGS.find(x => x.id === bid); const bt = document.createElement('button'); bt.type = 'button'; bt.innerHTML = '<b></b><span></span>'; bt.children[0].textContent = s.n; bt.children[1].textContent = loc(b); bt.onclick = () => { $('where').classList.remove('show'); goTo(b.door.x, b.door.z + b.face * 1.3); }; l.append(bt); }
  for (const sid of Object.keys(SHOPS)) { const shop = BUILDINGS.find(x => x.id === sid); const bt = document.createElement('button'); bt.type = 'button'; bt.innerHTML = '<b></b><span></span>'; bt.children[0].textContent = '🛒 ' + loc(shop); bt.children[1].textContent = SHOPS[sid].items.map(k => ITEMS[k][0]).join(' '); bt.onclick = () => { $('where').classList.remove('show'); goTo(shop.door.x, shop.door.z); }; l.append(bt); }
  { const h = BUILDINGS.find(x => x.id === 'otthon'); const bt = document.createElement('button'); bt.type = 'button'; bt.innerHTML = '<b></b><span></span>'; bt.children[0].textContent = '🏠 ' + loc(h); bt.children[1].textContent = t('dinner'); bt.onclick = () => { $('where').classList.remove('show'); goTo(h.door.x, h.door.z); }; l.append(bt); }
  $('wtitle').textContent = t('where') + ' · ' + t('gradeN')(grade); $('wclose').textContent = t('close'); $('where').classList.add('show');
};
$('wclose').onclick = () => $('where').classList.remove('show');
// térkép
const MW0 = COAST - 4, MW1 = AX1 + 2, MZ0 = AZ0 - 2, MZ1 = AZ1 + 2;
let mapLabels = [];
function drawMap(cv, big) {
  const g = cv.getContext('2d'), w = cv.width, h = cv.height;
  let X0 = MW0, X1 = MW1, Z0 = MZ0, Z1 = MZ1;
  if (!big) { const R = 34, px = player.position.x, pz = player.position.z; X0 = px - R; X1 = px + R; Z0 = pz - R * h / w; Z1 = pz + R * h / w; }   // kistérkép: a környék, a figura középen
  const k = w / (X1 - X0), sx = x => (x - X0) * k, sz = z => (z - Z0) * k;
  g.save(); g.fillStyle = '#a9d27f'; g.fillRect(0, 0, w, h);
  const sea = g.createLinearGradient(sx(COAST - 40), 0, sx(COAST), 0); sea.addColorStop(0, '#3f8fc4'); sea.addColorStop(1, '#6fb6e0'); g.fillStyle = sea; g.fillRect(0, 0, Math.max(0, sx(COAST)), h);
  g.fillStyle = '#f0dca6'; g.fillRect(sx(COAST), 0, 6 * k, h);
  g.fillStyle = '#dcd6ca'; g.fillRect(sx(AX0), sz(AZ0), (AX1 - AX0) * k, (AZ1 - AZ0) * k);
  for (let c = 0; c < EX.length - 1; c++) for (let r = 0; r < EZ.length - 1; r++) { const x0 = EX[c] + RW / 2 + SW, z0 = EZ[r] + RW / 2 + SW, ww = EX[c + 1] - EX[c] - RW - 2 * SW, dd = EZ[r + 1] - EZ[r] - RW - 2 * SW; g.fillStyle = '#c4dea5'; g.fillRect(sx(x0), sz(z0), ww * k, dd * k); }
  g.fillStyle = '#5c616b'; for (const x of EX) g.fillRect(sx(x - RW / 2), sz(AZ0), RW * k, (AZ1 - AZ0) * k); for (const z of EZ) g.fillRect(sx(AX0), sz(z - RW / 2), (AX1 - AX0) * k, RW * k);
  g.strokeStyle = 'rgba(255,255,255,.75)'; g.lineWidth = Math.max(1, k * 0.15); g.setLineDash([k * 1.6, k * 1.6]); g.beginPath(); for (const x of EX) { g.moveTo(sx(x), sz(AZ0)); g.lineTo(sx(x), sz(AZ1)); } for (const z of EZ) { g.moveTo(sx(AX0), sz(z)); g.lineTo(sx(AX1), sz(z)); } g.stroke(); g.setLineDash([]);
  for (const pk of parks) { g.fillStyle = pk.play ? '#e7c98f' : '#8fcf6a'; g.fillRect(sx(pk.x0), sz(pk.z0), (pk.x1 - pk.x0) * k, (pk.z1 - pk.z0) * k); if (pk.pond) { g.fillStyle = '#5fb0de'; g.beginPath(); g.ellipse(sx(pk.cx), sz(pk.cz), pk.pw * 0.26 * k, pk.pd * 0.22 * k, 0, 0, 7); g.fill(); } }
  for (const [x, z, fw, fd] of lots) { g.fillStyle = '#7d828b'; g.fillRect(sx(x - fw / 2), sz(z - fd / 2), fw * k, fd * k); }
  g.fillStyle = '#4f9a44'; for (const [x, z] of trees) { g.beginPath(); g.arc(sx(x), sz(z), Math.max(1.2, 0.8 * k), 0, 7); g.fill(); }
  for (const [x, z, fw, fd, fc] of fillers) { g.fillStyle = fc || '#c9c4bb'; g.fillRect(sx(x - fw / 2), sz(z - fd / 2), fw * k, fd * k); }
  for (const b of BUILDINGS) { const on = SHOPS[b.id] || b.id === 'otthon' || subjFor(b.id).length || factsFor(b.id); g.fillStyle = on ? '#' + b.roof.toString(16).padStart(6, '0') : '#b9b9b9'; g.fillRect(sx(b.x - b.w / 2), sz(b.z - b.d / 2), b.w * k, b.d * k); g.strokeStyle = '#fff'; g.lineWidth = 1.5; g.strokeRect(sx(b.x - b.w / 2), sz(b.z - b.d / 2), b.w * k, b.d * k); }
  // ikonok + feliratok (a nagy térképen egymást nem takaró címkék)
  const es = Math.max(12, Math.min(22, k * 4.2)); g.font = `${es}px system-ui`; g.textAlign = 'center'; g.textBaseline = 'middle';
  for (const b of BUILDINGS) g.fillText(b.emo || '•', sx(b.x), sz(b.z));
  mapLabels = [];
  if (big) { const fs = Math.max(11, Math.round(w / 78)); g.font = `700 ${fs}px Nunito,system-ui`; const placed = [];
    const hitp = r => placed.some(q => r.x < q.x + q.w && r.x + r.w > q.x && r.y < q.y + q.h && r.y + r.h > q.y);
    for (const b of [...BUILDINGS].sort((p, q) => p.z - q.z)) { const subl = subjFor(b.id).map(s => s.n).join(', '), lab = subl ? `${loc(b)} · ${subl}` : loc(b), tw = g.measureText(lab).width + 10, th = fs + 6, cx = sx(b.x), cy = sz(b.z);
      for (const dy of [es * 0.6 + th / 2 + 1, -(es * 0.6 + th / 2 + 1), es * 0.6 + th * 1.5 + 2, -(es * 0.6 + th * 1.5 + 2)]) { const r = {x: cx - tw / 2, y: cy + dy - th / 2, w: tw, h: th};
        if (!hitp(r)) { placed.push(r); mapLabels.push(r); g.fillStyle = 'rgba(255,255,255,.95)'; g.beginPath(); g.roundRect(r.x, r.y, r.w, r.h, th / 2); g.fill(); g.fillStyle = '#1f2937'; g.fillText(lab, cx, cy + dy + 1); break; } } }
    g.fillStyle = '#17342C'; g.font = `bold ${fs + 2}px system-ui`; g.fillText('É ▲', w - 30, 18); }
  else { g.font = '700 10px Nunito,system-ui'; g.fillStyle = '#17342C'; g.fillText('É ▲', w - 16, 10); }
  const px = sx(player.position.x), pz = sz(player.position.z), a = player.rotation.y, r = big ? 12 : 9;
  g.fillStyle = '#e76f51'; g.strokeStyle = '#fff'; g.lineWidth = 2; g.beginPath(); g.moveTo(px + Math.sin(a) * r, pz + Math.cos(a) * r); g.lineTo(px + Math.sin(a + 2.5) * r * 0.7, pz + Math.cos(a + 2.5) * r * 0.7); g.lineTo(px + Math.sin(a - 2.5) * r * 0.7, pz + Math.cos(a - 2.5) * r * 0.7); g.closePath(); g.fill(); g.stroke();
  if (path.length && marker.visible) { g.fillStyle = '#fff'; g.strokeStyle = '#e76f51'; g.beginPath(); g.arc(sx(marker.position.x), sz(marker.position.z), big ? 7 : 5, 0, 7); g.fill(); g.stroke(); }
  g.restore();
}
$('mini').onclick = () => { const cv = $('bigcv'); cv.width = Math.min(innerWidth * 0.88, innerHeight * 0.78 * (MW1 - MW0) / (MZ1 - MZ0), 900); cv.height = cv.width * (MZ1 - MZ0) / (MW1 - MW0); drawMap(cv, true); $('mclose').textContent = t('close'); $('bigmap').classList.add('show'); };
$('mclose').onclick = () => $('bigmap').classList.remove('show');
$('bigcv').onclick = e => { const cv = $('bigcv'), r = cv.getBoundingClientRect(), px = (e.clientX - r.left) / r.width * (MW1 - MW0) + MW0, pz = (e.clientY - r.top) / r.height * (MZ1 - MZ0) + MZ0;
  let best = null, bd = 6; for (const b of BUILDINGS) { const d = Math.hypot(b.x - px, b.z - pz); if (d < bd) { bd = d; best = b; } } $('bigmap').classList.remove('show'); if (best) goTo(best.door.x, best.door.z); else goTo(px, pz); };
// kezdőképernyő: nyelv, évfolyam, tanulási mód
function drawStart() {
  $('sname').textContent = '🏙️ ' + t('cityName'); $('ssub').textContent = t('citySub'); $('sgrade').textContent = t('grade'); $('smode').textContent = t('mode'); $('sgo').textContent = t('start') + ' →'; $('spocket').textContent = '🪙 ' + t('pocket');
  $('scity').innerHTML = '<span></span><small></small>'; $('scity').children[0].textContent = t('cityMode'); $('scity').children[1].textContent = t('cityModeS');
  $('splain').innerHTML = '<span></span><small></small>'; $('splain').children[0].textContent = t('plainMode'); $('splain').children[1].textContent = t('plainModeS');
  const gb = $('sgrades'); gb.innerHTML = ''; if (grade > GRADES[L]) grade = GRADES[L];
  for (let n = 1; n <= GRADES[L]; n++) { const b = document.createElement('button'); b.type = 'button'; b.innerHTML = '<b></b><span></span>'; b.children[0].textContent = n + (L === 'es' ? 'º' : '.'); b.children[1].textContent = L === 'es' ? 'curso' : 'osztály'; b.className = 'g' + n + (n === grade ? ' on' : ''); b.onclick = () => { grade = n; drawStart(); }; gb.append(b); }
}
$('splain').onclick = () => { $('splain').classList.add('on'); $('scity').classList.remove('on'); $('splainmsg').textContent = t('plainMsg'); };
$('scity').onclick = () => { $('scity').classList.add('on'); $('splain').classList.remove('on'); $('splainmsg').textContent = ''; };
$('sgo').onclick = () => { $('startm').classList.remove('show'); mode = 'city'; setCoins(coins); refreshSigns(); renderNeeds(); save(); toast(t('save')); };
function refreshSigns() { for (const s of signs) { const on = SHOPS[s.b.id] || s.b.id === 'otthon' || subjFor(s.b.id).length || factsFor(s.b.id); s.mat.map.dispose(); s.mat.map = signTex(loc(s.b), on ? '#fff4dc' : '#d9d9d9', on ? '#3b2a1a' : '#8a8a8a'); s.mat.needsUpdate = true; } }
function applyLang() {
  document.documentElement.lang = L; document.title = t('title'); $('ttl').textContent = t('title'); $('clabel').textContent = t('coins'); $('demo').textContent = t('demo'); $('help').textContent = t('help');
  for (const id of ['lang', 'slang']) $(id).textContent = L === 'hu' ? 'Español' : 'Magyar';
  $('wherebtn').textContent = '🧭 ' + t('where'); $('exit').textContent = '🚪 ' + t('exit'); $('chatbtn').textContent = '💬 Chat'; $('send').textContent = t('send'); $('inp').placeholder = t('ph');
  if (view === 'drone') $('viewbtn').textContent = t('eye'); else { $('viewbtn').innerHTML = '<svg width="22" height="16" viewBox="0 0 44 32" style="vertical-align:-3px;margin-right:6px"><g fill="none" stroke="#334" stroke-width="3"><path d="M10 8 L18 14 M34 8 L26 14 M10 26 L18 18 M34 26 L26 18"/></g><g fill="#9fb3c8"><ellipse cx="8" cy="6" rx="7" ry="2.4"/><ellipse cx="36" cy="6" rx="7" ry="2.4"/><ellipse cx="8" cy="27" rx="7" ry="2.4"/><ellipse cx="36" cy="27" rx="7" ry="2.4"/></g><rect x="16" y="12" width="12" height="8" rx="3" fill="#e76f51"/></svg>'; $('viewbtn').append(t('drone')); } $('albumbtn').textContent = t('album');
  refreshSigns(); nearDoor = null; drawStart(); renderNeeds(); if (current) enter(current);
}
$('lang').onclick = $('slang').onclick = () => { L = L === 'hu' ? 'es' : 'hu'; applyLang(); };

// a figurát takaró épület áttetszővé válik (a kamera nem repül fel, nem kerül oldalra)
function prepFade() { for (const b of BUILDINGS) if (b.grp) { b.mats = []; b.grp.traverse(o => { if (o.isMesh && !o.material.map) { o.material = o.material.clone(); o.material.transparent = true; b.mats.push(o.material); } }); b.fade = 1; } }
function blocks(b, cx, cy, cz) { const p = player.position; for (let k = 0.08; k < 0.95; k += 0.06) { const x = cx + (p.x - cx) * k, y = cy + (1 - cy) * k, z = cz + (p.z - cz) * k; if (y < b.h + 1 && Math.abs(x - b.x) < b.w / 2 + 0.3 && Math.abs(z - b.z) < b.d / 2 + 0.3) return true; } return false; }
function occludedAt(yaw) { const p = player.position, D = camDist; const cx = p.x - Math.sin(yaw) * D, cz = p.z - Math.cos(yaw) * D; return BUILDINGS.some(b => b.mats && blocks(b, cx, camH, cz)); }
// ha ház takarja a figurát: a kamera LASSAN, simán a legközelebbi szabad oldalra fordul (cél egyszer választva, nem ugrál); áttetsző csak, ha nincs szabad oldal
let rotT = null, occT = 0;
function camSteer(dt, moving) {
  if (userHold > 0) { rotT = null; occT = 0; return; }
  if (rotT === null) { if (occludedAt(camYaw)) { occT += dt; if (occT > 0.5) { for (const o of [0.5, -0.5, 1, -1, 1.5, -1.5, 2.1, -2.1, Math.PI]) if (!occludedAt(camYaw + o)) { rotT = camYaw + o; break; } occT = 0; } } else occT = 0; }
  if (rotT === null && nearDoor && !moving && !path.length) { const w = nearDoor.face === 1 ? Math.PI : 0; let d = Math.atan2(Math.sin(w - camYaw), Math.cos(w - camYaw)); if (Math.abs(d) > 0.05) rotT = camYaw + d; }   // ajtó előtt: a kamera az utca felől mutatja a bejáratot
  if (rotT !== null) { const d = rotT - camYaw, st = Math.sign(d) * Math.min(Math.abs(d), dt * 1.1); camYaw += st; if (Math.abs(d) < 0.01) rotT = null; }
}
function updFade(dt) { const p = player.position, c = camera.position;
  for (const b of BUILDINGS) { if (!b.mats) continue; let hit = false;
    hit = rotT === null && blocks(b, c.x, c.y, c.z);   // forgás közben nem halványít
    const tgt = hit ? 0.22 : 1; if (Math.abs(b.fade - tgt) > 0.01) { b.fade += (tgt - b.fade) * Math.min(1, dt * 6); for (const m of b.mats) { m.opacity = b.fade; m.depthWrite = b.fade > 0.9; } } } }
let autoEnter = null;
const badges = [];
function badgeTex(emo, label) { const c = document.createElement('canvas'); c.width = 256; c.height = 300; const g = c.getContext('2d');
  g.fillStyle = '#ffffff'; g.beginPath(); g.arc(128, 118, 106, 0, 7); g.fill(); g.lineWidth = 14; g.strokeStyle = '#2F8FD8'; g.stroke();
  g.beginPath(); g.moveTo(98, 214); g.lineTo(158, 214); g.lineTo(128, 252); g.closePath(); g.fillStyle = '#2F8FD8'; g.fill();
  g.font = '110px system-ui'; g.textAlign = 'center'; g.textBaseline = 'middle'; g.fillText(emo, 128, 122);
  g.font = '800 30px Nunito,system-ui'; const tw = g.measureText(label).width + 28; g.fillStyle = '#17342C'; g.beginPath(); g.roundRect(128 - tw / 2, 262, tw, 36, 18); g.fill(); g.fillStyle = '#fff'; g.fillText(label, 128, 281);
  const t = new THREE.CanvasTexture(c); t.colorSpace = THREE.SRGBColorSpace; return t; }
// tantárgy-ikonok a kicsik kártyáihoz (a TANTÁRGYAT mutatja, nem az épületet)
const SUBJ_ICONS = [[/matemat/, '🔢'], [/magyar|lengua cast/, '📚'], [/idegen|extranj/, '🌍'], [/etika|valores/, '🤝'], [/enek|music|artistica/, '🎵'], [/vizual/, '🎨'], [/technika/, '🛠️'], [/testnev|fisica/, '⚽'], [/kornyezet|conocimiento/, '🌳'], [/digit/, '💻'], [/tortenel/, '🏰'], [/termeszet/, '🔬'], [/biolog/, '🦋'], [/kemia/, '⚗️'], [/fizika/, '⚡'], [/foldrajz/, '🗺️'], [/drama/, '🎭'], [/hon/, '🏺'], [/allampolg/, '🏛️']];
const subjIcon = n => { const k = (n || '').toLowerCase().normalize('NFD').replace(/[\u0300-\u036f]/g, ''); const f = SUBJ_ICONS.find(([r]) => r.test(k)); return f ? f[1] : '📘'; };
function kidBar() { if (grade > 2) return;
  const btn = document.createElement('button'); btn.type = 'button'; btn.id = 'kidgo'; btn.textContent = '🎒'; btn.title = t('kidGo');
  btn.style.cssText = 'position:fixed;right:16px;bottom:96px;z-index:7;width:96px;height:96px;border-radius:50%;border:5px solid #fff;background:#F59E0B;font-size:50px;box-shadow:0 10px 26px rgba(0,0,0,.3);cursor:pointer;animation:kidp 1.6s ease-in-out infinite';
  const st = document.createElement('style'); st.textContent = '@keyframes kidp{0%,100%{transform:scale(1)}50%{transform:scale(1.08)}}'; document.head.append(st);
  btn.onclick = () => { if (mode !== 'city') return; const ov = document.createElement('div'); ov.id = 'kidmenu'; ov.style.cssText = 'position:fixed;inset:0;z-index:40;background:rgba(23,52,44,.88);display:flex;flex-wrap:wrap;gap:16px;align-content:center;justify-content:center;padding:20px;overflow:auto';
    const seen = new Set(), cols = ['#2F8FD8', '#8A5CD6', '#F59E0B', '#0EA5B7', '#5B6CE0', '#D9467F', '#22A06B', '#E07B39'];
    for (const b of BUILDINGS) { const s = subjFor(b.id); if (!s.length || seen.has(s[0].n)) continue; seen.add(s[0].n);
      const c = document.createElement('button'); c.type = 'button'; c.style.cssText = `width:160px;height:170px;border-radius:28px;border:5px solid #fff;background:${cols[seen.size % cols.length]};color:#fff;font:800 17px Nunito,system-ui;display:flex;flex-direction:column;align-items:center;justify-content:center;gap:6px;cursor:pointer;box-shadow:0 8px 20px rgba(0,0,0,.3)`;
      const e = document.createElement('span'); e.style.fontSize = '60px'; e.textContent = subjIcon(s[0].n); const n = document.createElement('span'); n.textContent = s[0].n; n.style.cssText = 'font-size:' + (s[0].n.length > 14 ? 13 : 16) + 'px;line-height:1.1;text-align:center;padding:0 6px'; const w = document.createElement('span'); w.textContent = '📍 ' + loc(b); w.style.cssText = 'font-size:12px;opacity:.9'; c.append(e, n, w);
      c.onclick = () => { ov.remove(); badgeGo(b); }; ov.append(c); }
    const x = document.createElement('button'); x.type = 'button'; x.textContent = '✕'; x.style.cssText = 'position:fixed;top:14px;right:18px;width:56px;height:56px;border-radius:50%;border:0;background:#fff;font-size:26px;cursor:pointer'; x.onclick = () => ov.remove(); ov.append(x);
    document.body.append(ov); };
  document.body.append(btn); }
function badgeGo(b) { if (mode !== 'city') return; if (grade <= 2) { const s = subjFor(b.id); kidTarget = s.length ? s[0].n : null; } if (Math.hypot(player.position.x - b.door.x, player.position.z - b.door.z) < 2.4) { enter(b); return; } goTo(b.door.x, b.door.z + b.face * 1.3); autoEnter = b; }
let nearStop = null, ride = null;
function rideTick() { if (!ride) return; const bus = cars.find(c => c.userData.bus === ride.line); if (!bus) { ride = null; return; } const u = bus.userData;
  if (ride.state === 'wait') { if (Math.hypot(player.position.x - ride.from.x, player.position.z - ride.from.z) > 5) { ride = null; return; }
    if (u.wait > 0 && Math.abs(bus.position.x - ride.from.x) < 1.5) { if (coins < 2) { toast(t('noMoney')); ride = null; return; } setCoins(coins - 2); save(); ride.state = 'on'; ride.bus = bus; player.visible = false; toast(t('busOn')); } }
  else if (ride.state === 'on') { player.position.set(bus.position.x, 0.17, bus.position.z); player.rotation.y = u.dir > 0 ? Math.PI / 2 : -Math.PI / 2;
    if (u.wait > 0 && Math.abs(bus.position.x - ride.to.x) < 1.5) { player.visible = true; player.position.set(ride.to.x + 2.2, 0.17, ride.to.z + (ride.to.line === 1 ? 1.4 : -1.4)); toast(t('busArrived')(busName(ride.to))); ride = null; } } }
function busRide(from) { if (coins < 2) { toast(t('noMoney')); return; } const ov = document.createElement('div'); ov.style.cssText = 'position:fixed;inset:0;z-index:40;background:rgba(23,52,44,.9);display:flex;flex-direction:column;gap:12px;align-items:center;justify-content:center;padding:20px;font:800 18px Nunito,system-ui;color:#fff';
  const h = document.createElement('div'); h.textContent = t('busWhere'); ov.append(h);
  for (const s of BUS_STOPS) { if (s === from || s.line !== from.line) continue; const b = document.createElement('button'); b.type = 'button'; b.textContent = '🚌 ' + s.line + ' · ' + busName(s); b.style.cssText = 'min-width:260px;padding:12px 18px;border-radius:16px;border:0;background:' + (s.line === 1 ? '#2F8FD8' : '#E07B39') + ';color:#fff;font:800 16px Nunito,system-ui;cursor:pointer';
    b.onclick = () => { ov.remove(); ride = {from, to: s, line: from.line, state: 'wait'}; path = []; marker.visible = false; toast(t('busWait')); }; ov.append(b); }
  const x = document.createElement('button'); x.type = 'button'; x.textContent = '✕'; x.style.cssText = 'margin-top:10px;width:52px;height:52px;border-radius:50%;border:0;font-size:22px;cursor:pointer'; x.onclick = () => ov.remove(); ov.append(x); document.body.append(ov); }
{ const bb = document.createElement('button'); bb.type = 'button'; bb.id = 'busbtn'; bb.style.cssText = 'position:fixed;left:50%;transform:translateX(-50%);bottom:170px;z-index:6;display:none;padding:12px 20px;border-radius:16px;border:0;background:#2F8FD8;color:#fff;font:800 17px Nunito,system-ui;box-shadow:0 6px 16px rgba(0,0,0,.25);cursor:pointer'; bb.onclick = () => nearStop && busRide(nearStop); document.body.append(bb); }
// ===================== CIKLUS =====================
function resize() { const w = app.clientWidth, h = app.clientHeight; renderer.setSize(w, h); camera.aspect = w / h; camera.fov = w < h ? 68 : 55; camera.updateProjectionMatrix(); }
addEventListener('resize', resize); resize();
let kreszDone = false, kreszOpen = false, lastWarn = -99, kreszGo = null;
function toast(m) { const el = $('toast'); el.textContent = m; el.classList.add('show'); clearTimeout(el._t); el._t = setTimeout(() => el.classList.remove('show'), 4500); }
function openKresz() {
  kreszOpen = true; kreszGo = path.length && marker.visible ? [marker.position.x, marker.position.z] : null; path = []; marker.visible = false; for (const k in keys) keys[k] = false;
  $('ktitle').textContent = t('kresz'); $('ktext').textContent = t('kresz1'); $('kres').textContent = '';
  const r = $('kbtns'); r.innerHTML = '';
  for (const [lab, ok] of [[t('kreszRun'), false], [t('kreszLook'), true]]) { const b = document.createElement('button'); b.type = 'button'; b.textContent = lab; b.onclick = () => {
    if (ok) { b.classList.add('good'); $('kres').textContent = t('kreszGood'); kreszDone = true; save(); setTimeout(() => { $('kreszm').classList.remove('show'); kreszOpen = false; if (kreszGo) { goTo(kreszGo[0], kreszGo[1]); kreszGo = null; } }, 2600); }
    else { b.classList.add('bad'); $('kres').textContent = t('kreszBad'); } }; r.append(b); }
  $('kreszm').classList.add('show');
}
// mentés ebben a böngészőben (érmék, album, ruha, nap, megoldott feladatok)
const KEY = CFG ? 'tutoria_varos_c' + CFG.childId + '_' + L : 'tutoria_varos_v12';
function save() { try { localStorage.setItem(KEY, JSON.stringify({coins, album, solved, day, bought, eatenH, eatenS, outfit, kreszDone, grade, L})); } catch (e) {} }
function load() { try { const d = JSON.parse(localStorage.getItem(KEY) || 'null'); if (!d) return; coins = d.coins ?? coins; (d.album || []).forEach(x => album.push(x)); Object.assign(solved, d.solved || {}); day = d.day || 1; bought = d.bought || {}; eatenH = d.eatenH || 0; eatenS = d.eatenS || 0; kreszDone = !!d.kreszDone; grade = d.grade || grade; L = d.L || L; if (d.outfit) { if (d.outfit.cap) wear(d.outfit.cap); if (d.outfit.shirt) wear(d.outfit.shirt); } } catch (e) {} }
load();
const clock = new THREE.Clock(); let nearDoor = null; applyLang(); if (CFG) { $('lang').style.display = 'none'; mode = 'city'; setCoins(coins); refreshSigns(); renderNeeds(); kidBar(); } else $('startm').classList.add('show');
let zoom = 1, zoomT = 1; const setZoom = z => { zoomT = Math.max(0.6, Math.min(2.6, z)); };
addEventListener('wheel', e => { if (mode !== 'city' || e.target !== renderer.domElement) return; e.preventDefault(); setZoom(zoomT * Math.exp(Math.max(-0.12, Math.min(0.12, e.deltaY * 0.0012)))); }, {passive: false});
{ const pts = new Map(); let d0 = 0, z0 = 1, moved = false, sx0 = 0, sy0 = 0; const cv = renderer.domElement;
  cv.addEventListener('pointerdown', e => { pts.set(e.pointerId, [e.clientX, e.clientY]); if (pts.size === 2) { const [p, q] = [...pts.values()]; d0 = Math.hypot(p[0] - q[0], p[1] - q[1]); z0 = zoom; moved = true; } else { moved = false; sx0 = e.clientX; sy0 = e.clientY; } });
  cv.addEventListener('pointermove', e => { if (!pts.has(e.pointerId)) return; const old = pts.get(e.pointerId); pts.set(e.pointerId, [e.clientX, e.clientY]);
    if (pts.size === 1 && moved && mode === 'city' && view === 'drone') { camYaw -= Math.max(-0.05, Math.min(0.05, (e.clientX - old[0]) * 0.0025)); tilt = Math.max(0.7, Math.min(1.8, tilt + (e.clientY - old[1]) * 0.002)); userHold = 4; }   /* húzás: forgatás (mint a Google Maps) */ if (pts.size === 2 && d0) { const [p, q] = [...pts.values()]; setZoom(z0 * d0 / Math.max(20, Math.hypot(p[0] - q[0], p[1] - q[1]))); } else if (Math.hypot(e.clientX - sx0, e.clientY - sy0) > 10) moved = true; });
  const up = e => { const was = pts.size; pts.delete(e.pointerId); if (pts.size < 2) d0 = 0; if (was === 1 && !moved) tapGo(e); }; cv.addEventListener('pointerup', up); cv.addEventListener('pointercancel', e => { pts.delete(e.pointerId); moved = true; }); }
const camPos = new THREE.Vector3(), camLook = new THREE.Vector3(), tmp = new THREE.Vector3();
let camH = 7.5, camDist = 8.5, camOff = 0, offT = 0, tilt = 1, userHold = 0, dragYaw = 0;
let bigCols = null; const inB = (x, z) => (bigCols || (bigCols = colliders.filter(c => c.x1 - c.x0 > 2))).some(c => x > c.x0 - 0.8 && x < c.x1 + 0.8 && z > c.z0 - 0.8 && z < c.z1 + 0.8);
function offFree(yaw, o, D) { const p = player.position, a = yaw + o, fx = Math.sin(a), fz = Math.cos(a); for (let s = 1; s <= D * 2; s++) if (inB(p.x - fx * s * 0.5, p.z - fz * s * 0.5)) return false; return true; }
function freeOff(yaw, D) { const p = player.position; for (const o of [0, 0.45, -0.45, 0.9, -0.9, 1.35, -1.35, 1.8, -1.8, 2.3, -2.3, Math.PI]) { const a = yaw + o, fx = Math.sin(a), fz = Math.cos(a); let ok = true; for (let s = 1; s <= D * 2; s++) if (inB(p.x - fx * s * 0.5, p.z - fz * s * 0.5)) { ok = false; break; } if (ok) return o; } return null; }
let camYaw = player.rotation.y; camera.position.set(player.position.x, 8, player.position.z + 8); camLook.copy(player.position);
let walkT = 0, nudged = false;
function nudge() { const opts = BUILDINGS.filter(b => subjFor(b.id).length); if (!opts.length) return; const b = opts[(Math.random() * opts.length) | 0], s = subjFor(b.id)[0];
  let el = $('nudge'); if (!el) { el = document.createElement('div'); el.id = 'nudge'; el.style.cssText = 'position:fixed;left:50%;bottom:120px;transform:translateX(-50%);z-index:6;background:#fff;border:3px solid #2F8FD8;border-radius:16px;padding:10px 14px;font:600 15px Nunito,system-ui;box-shadow:0 8px 24px rgba(0,0,0,.2);display:flex;gap:10px;align-items:center;max-width:92vw'; document.body.append(el); }
  el.innerHTML = ''; const tx = document.createElement('span'); tx.textContent = (L === 'es' ? `📚 ¿Aprendemos algo? En ${loc(b)} te espera: ${s.n}` : `📚 Tanuljunk egy kicsit! A(z) ${loc(b)} épületben vár: ${s.n}`); const go = document.createElement('button'); go.type = 'button'; go.textContent = L === 'es' ? 'Llévame' : 'Vigyél oda'; go.style.cssText = 'background:#2F8FD8;color:#fff;border:0;border-radius:10px;padding:8px 12px;font:700 14px Nunito,system-ui;cursor:pointer'; go.onclick = () => { el.remove(); goTo(b.door.x, b.door.z + b.face * 1.3); }; const x = document.createElement('button'); x.type = 'button'; x.textContent = '✕'; x.style.cssText = 'background:none;border:0;font-size:18px;cursor:pointer'; x.onclick = () => el.remove(); el.append(tx, go, x); }
let lastBrake = -99, pv = 0, pdir = 0;
const carAt = (x, z) => cars.some(c => { if (c.userData.ax === 'rb') return Math.hypot(x - c.position.x, z - c.position.z) < 2.1; const ax = c.userData.ax === 'park' ? 'x' : c.userData.ax, h = (c.userData.half || 1.8) + 0.5, w = c.userData.bus ? 1.6 : 1.3, dx = Math.abs(x - c.position.x), dz = Math.abs(z - c.position.z); return ax === 'x' ? dx < h && dz < w : dx < w && dz < h; });
function tick() {
  const dt = Math.min(clock.getDelta(), 0.05), time = clock.elapsedTime;
  updLights(time); moveCars(dt, mode === 'city' && !(ride && ride.state === 'on') ? [player.position.x, player.position.z] : null);
  { const kg = $('kidgo'); if (kg) kg.style.display = mode === 'city' ? '' : 'none'; }
  rideTick();
  { let ns = null; if (mode === 'city' && !ride) for (const s of BUS_STOPS) if (Math.hypot(player.position.x - s.x, player.position.z - s.z) < 3.4) ns = s; if (ns !== nearStop) { nearStop = ns; const bb = $('busbtn'); bb.style.display = ns ? 'block' : 'none'; if (ns) bb.textContent = t('busGo')(ns.line); } }
  if (mode === 'city' && !path.length) { walkT += dt; if (walkT > 180) { walkT = 0; nudge(); } }
  for (const b of boats) b.position.y = Math.sin(time * 1.5 + b.position.z) * 0.08;
  if (mode === 'city' && !kreszDone && !kreszOpen && Math.abs(player.position.z - ZZ) < 1.4 && Math.abs(Math.abs(player.position.x - ZX) - (RW / 2 + 0.9)) < 1) openKresz();
  if (mode === 'city' && time - lastWarn > 20) { const px = player.position.x, pz = player.position.z;
    const onRoad = EZ.some(z => Math.abs(pz - z) < RW / 2 - 0.1) || EX.some(x => Math.abs(px - x) < RW / 2 - 0.1);
    const atZebra = EX.some(x => EZ.some(z => Math.abs(px - x) < RW / 2 + 2.8 && Math.abs(pz - z) < RW / 2 + 2.8));
    if (onRoad && !atZebra) { lastWarn = time; toast(t('roadWarn')); } }
  if (mode === 'city' && pedBrake && time - lastBrake > 6) { const px = player.position.x, pz = player.position.z;
    const onZeb = EX.some(x => EZ.some(z => (Math.abs(px - x) < RW / 2 && Math.abs(Math.abs(pz - z) - (RW / 2 + 1.4)) < 1.3) || (Math.abs(pz - z) < RW / 2 && Math.abs(Math.abs(px - x) - (RW / 2 + 1.4)) < 1.3)));
    if (!onZeb) { lastBrake = time; lastWarn = time; toast(t('carStop')); } }
  for (const w of walkers) { const v = w.userData.v, nx = w.position.x + (v.axis === 'x' ? v.d * 1.2 : 0), nz = w.position.z + (v.axis === 'z' ? v.d * 1.2 : 0), ok = mayStep(w.position.x, w.position.z, nx, nz); if (ok) w.position[v.axis] += v.d * 1.2 * dt; if (Math.abs(w.position[v.axis] - (v.axis === 'x' ? 20 : 0)) > 36) v.d *= -1; w.rotation.y = v.axis === 'z' ? (v.d > 0 ? 0 : Math.PI) : (v.d > 0 ? Math.PI / 2 : -Math.PI / 2); animate(w, ok, dt); }
  if (mode === 'inside') { tickInside(dt); } else if (mode === 'room') {
    animate(player, false, dt, true);
    const wide = innerWidth > 760; camera.position.lerp(tmp.set(wide ? 1.6 : 0, 2.2, 3.2), Math.min(1, dt * 3)); camera.lookAt(wide ? 1.6 : 0, 1.4, -4);
    renderer.render(room, camera);
  } else {
    let moving = false;
    if (mode === 'city') {
      // bemenet: billentyű vagy joystick → irány a kamerához képest (drón) / előre-fordulás (szemnézet)
      let ix = (keys['arrowright'] || keys['d'] ? 1 : 0) - (keys['arrowleft'] || keys['a'] ? 1 : 0) + joy.x, iy = (keys['arrowup'] || keys['w'] ? 1 : 0) - (keys['arrowdown'] || keys['s'] ? 1 : 0) + joy.y;
      if (ride && ride.state === 'on') { ix = 0; iy = 0; path = []; }   // a buszon utazik
      const im0 = Math.min(1, Math.hypot(ix, iy)), im = im0 > 0.15 ? Math.pow((im0 - 0.15) / 0.85, 1.3) : 0; let want = null, spd = 0;
      if (im0 > 0.15) { path = []; marker.visible = false;
        if (view === 'drone') { want = camYaw + camOff + Math.atan2(-ix, iy); spd = im; }
        else { player.rotation.y -= ix * 1.25 * dt; spd = Math.max(0, iy) * im; if (iy < -0.3) spd = -0.45; } }
      else if (path.length) { const tg = path[0], dx = tg.x - player.position.x, dz = tg.z - player.position.z, d = Math.hypot(dx, dz);
        if (d < 0.4) { path.shift(); if (!path.length) marker.visible = false; } else { const la = Math.min(1.2, d) / d; waitLight = !mayStep(player.position.x, player.position.z, player.position.x + dx * la, player.position.z + dz * la); want = Math.atan2(dx, dz); spd = waitLight ? 0 : 1; } }
      if (want !== null) { let dr = want - player.rotation.y; dr = Math.atan2(Math.sin(dr), Math.cos(dr)); player.rotation.y += dr * Math.min(1, dt * 5); if (Math.abs(dr) > 1.4) spd *= 0.3; }
      pv += (spd - pv) * Math.min(1, dt * (Math.abs(spd) > Math.abs(pv) ? 3.5 : 6));
      if (Math.abs(pv) > 0.03) { const sp = 3.1 * pv * dt, nx = player.position.x + Math.sin(player.rotation.y) * sp, nz = player.position.z + Math.cos(player.rotation.y) * sp;
        const stuck = blockedAt(player.position.x, player.position.z);   // ha beszorult, szabadon kiléphet
        if ((stuck || !blockedAt(nx, player.position.z)) && !carAt(nx, player.position.z)) player.position.x = nx; if ((stuck || !blockedAt(player.position.x, nz)) && !carAt(player.position.x, nz)) player.position.z = nz; moving = true; }
      let nd = null; for (const b of doors) if (Math.hypot(player.position.x - b.door.x, player.position.z - b.door.z) < 2.2) nd = b;
      if (autoEnter && nd === autoEnter && !path.length) { const b = autoEnter; autoEnter = null; enter(b); }
      if (nd !== nearDoor) { nearDoor = nd; const el = $('enter'); if (nd) { const s = subjFor(nd.id); el.textContent = `${t('enter')}: ${loc(nd)}` + (SHOPS[nd.id] ? ' 🛒' : s.length ? ' · ' + s.map(x => x.n).join(', ') : ''); el.classList.add('show'); } else el.classList.remove('show'); }
      marker.rotation.z += dt * 2; drawMap($('mini'), false);
    }
    animate(player, moving, dt); player.visible = view === 'drone' && !(ride && ride.state === 'on');
    // a drón lassan, simán fordul a figura mögé (nincs „hullámvasút”)
    userHold = Math.max(0, userHold - dt);
    if (view === 'eye' || (moving && userHold <= 0)) { let dy = player.rotation.y - camYaw; dy = Math.atan2(Math.sin(dy), Math.cos(dy)); camYaw += dy * Math.min(1, dt * (view === 'eye' ? 20 : 2.2)); }   // drón: mint aki a gyerek után megy – mögé fordul, vele együtt kanyarodik
    zoom += (zoomT - zoom) * Math.min(1, dt * 4); const D = 8.5 * zoom; camOff = 0;
    if (Math.abs(dragYaw) > 1e-4) { const k = dragYaw * Math.min(1, dt * 6); camYaw += k; dragYaw -= k; }
    const a = camYaw + camOff, fx = Math.sin(a), fz = Math.cos(a), p = player.position;
    if (view === 'eye') { camPos.set(p.x + Math.sin(player.rotation.y) * 0.15, 1.5, p.z + Math.cos(player.rotation.y) * 0.15); camLook.set(p.x + Math.sin(player.rotation.y) * 10, 1.3, p.z + Math.cos(player.rotation.y) * 10); camera.position.lerp(camPos, Math.min(1, dt * 14)); }
    else { // a kamera mindig a szabad oldalról nézi a figurát (ha mögötte fal van, oldalra kerül), magasság = dőlés
      // akadály a figura mögött? a kamera legfeljebb a falig jön közel (min. 3,5 m), ha ennél közelebb a fal, a tető fölé emelkedik és onnan néz le – simán, ugrálás nélkül
      // „rugós kar”: ha fal van a figura mögött, a kamera közelebb jön (a fal elé), sosem megy át rajta és nem repül fel
      let d0 = 0; for (let s = 1; s <= D * 2.5 && !d0; s++) { const d = s * 0.4, x = p.x - fx * d, z = p.z - fz * d; if (inB(x, z)) d0 = d; }
      const want = d0 ? Math.max(1.4, d0 - 0.6) : D; camDist += (want - camDist) * Math.min(1, dt * (want < camDist ? 10 : 2)); camH += ((2.2 + camDist * 0.62) * tilt - camH) * Math.min(1, dt * 6);
      camPos.set(p.x - fx * camDist, camH, p.z - fz * camDist); camLook.lerp(tmp.set(p.x + fx * 2, 0.8, p.z + fz * 2), Math.min(1, dt * 3)); camera.position.lerp(camPos, Math.min(1, dt * 1.6)); }
    camera.lookAt(camLook);
    { let ch = false; const cx = camera.position.x, cz = camera.position.z, px = p.x, pz = p.z, vx = px - cx, vz = pz - cz, L2 = vx * vx + vz * vz || 1;
      for (let i = 0; i < TREE.N; i++) { const tx = trees[i][0], tz = trees[i][1]; let k = ((tx - cx) * vx + (tz - cz) * vz) / L2;
        const hide = view === 'drone' && k > 0.45 && k < 0.97 && Math.hypot(cx + vx * k - tx, cz + vz * k - tz) < 1.5 ? 1 : 0;
        if (hide !== TREE.hidden[i]) { TREE.hidden[i] = hide; TREE.set(i, !hide); ch = true; } }
      if (ch) TREE.flush(); }
    sun.position.set(p.x + 30, 50, p.z + 20); sun.target.position.set(p.x, 0, p.z);
    renderer.render(city, camera);
  }
  requestAnimationFrame(tick);
}
tick(); $('loading').remove();
})().catch(e => { const l = document.getElementById('loading'); if (l) l.textContent = 'Hiba: ' + e.message; console.error(e); });
