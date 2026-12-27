"""Kétnyelvű (magyar / spanyol) szövegek a TutorIA alkalmazáshoz."""

LANGUAGES = {
    "hu": "Magyar",
    "es": "Español",
}

DEFAULT_LANG = "hu"

# A 17 spanyol autonóm közösség (kód -> nyelvfüggő név)
SPANISH_REGIONS = [
    {"code": "AN", "hu": "Andalúzia", "es": "Andalucía"},
    {"code": "AR", "hu": "Aragónia", "es": "Aragón"},
    {"code": "AS", "hu": "Asztúria", "es": "Principado de Asturias"},
    {"code": "IB", "hu": "Baleár-szigetek", "es": "Islas Baleares"},
    {"code": "CN", "hu": "Kanári-szigetek", "es": "Canarias"},
    {"code": "CB", "hu": "Kantábria", "es": "Cantabria"},
    {"code": "CM", "hu": "Kasztília-La Mancha", "es": "Castilla-La Mancha"},
    {"code": "CL", "hu": "Kasztília és León", "es": "Castilla y León"},
    {"code": "CT", "hu": "Katalónia", "es": "Cataluña"},
    {"code": "VC", "hu": "Valenciai Közösség", "es": "Comunidad Valenciana"},
    {"code": "EX", "hu": "Extremadura", "es": "Extremadura"},
    {"code": "GA", "hu": "Galícia", "es": "Galicia"},
    {"code": "RI", "hu": "La Rioja", "es": "La Rioja"},
    {"code": "MD", "hu": "Madridi Közösség", "es": "Comunidad de Madrid"},
    {"code": "MC", "hu": "Murciai Régió", "es": "Región de Murcia"},
    {"code": "NC", "hu": "Navarra", "es": "Comunidad Foral de Navarra"},
    {"code": "PV", "hu": "Baszkföld", "es": "País Vasco"},
]

TRANSLATIONS = {
    # --- általános / navigáció ---
    "app_name": {"hu": "TutorIA", "es": "TutorIA"},
    "nav_home": {"hu": "Főoldal", "es": "Inicio"},
    # A menüpont a GYEREKVÁLASZTÓRA visz („ki tanul most?"), ezért a neve is
    # ezt mondja. Az „Áttekintés" nem árulta el, mi van mögötte.
    "nav_dashboard": {"hu": "Gyerekeim", "es": "Mis hijos"},
    "nav_register": {"hu": "Regisztráció", "es": "Registrarse"},
    "nav_login": {"hu": "Bejelentkezés", "es": "Iniciar sesión"},
    "nav_logout": {"hu": "Kijelentkezés", "es": "Cerrar sesión"},

    # --- landing / főoldal ---
    "landing_title": {
        "hu": "Személyre szabott tanulás a gyermekednek",
        "es": "Aprendizaje personalizado para tu hijo/a",
    },
    "landing_subtitle": {
        "hu": "A TutorIA segít követni és támogatni gyermeked iskolai fejlődését – egyszerűen, egy helyen.",
        "es": "TutorIA te ayuda a seguir y apoyar el progreso escolar de tu hijo/a, de forma sencilla y en un solo lugar.",
    },
    "landing_cta": {"hu": "Kezdjük el", "es": "Empezar"},
    "landing_login_prompt": {
        "hu": "Már van fiókod?",
        "es": "¿Ya tienes cuenta?",
    },
    "feature_1_title": {"hu": "Több gyerek profil", "es": "Varios perfiles"},
    "feature_1_text": {
        "hu": "Hozz létre profilt minden gyermekednek külön.",
        "es": "Crea un perfil para cada uno de tus hijos.",
    },
    "feature_2_title": {"hu": "Helyi tanterv", "es": "Currículo local"},
    "feature_2_text": {
        "hu": "Ország és régió szerinti testreszabás.",
        "es": "Personalización por país y región.",
    },
    "feature_3_title": {"hu": "Kétnyelvű", "es": "Bilingüe"},
    "feature_3_text": {
        "hu": "Magyar és spanyol nyelven is elérhető.",
        "es": "Disponible en húngaro y español.",
    },

    # --- regisztráció ---
    "register_title": {"hu": "Szülői regisztráció", "es": "Registro de padres"},
    "register_subtitle": {
        "hu": "Hozz létre egy fiókot a kezdéshez.",
        "es": "Crea una cuenta para empezar.",
    },
    "label_email": {"hu": "E-mail cím", "es": "Correo electrónico"},
    "label_password": {"hu": "Jelszó", "es": "Contraseña"},
    "label_password_confirm": {"hu": "Jelszó megerősítése", "es": "Confirmar contraseña"},
    "show_password": {"hu": "Jelszó megjelenítése", "es": "Mostrar contraseña"},
    "hide_password": {"hu": "Jelszó elrejtése", "es": "Ocultar contraseña"},
    "btn_register": {"hu": "Regisztráció", "es": "Registrarse"},
    "have_account": {"hu": "Van már fiókod?", "es": "¿Ya tienes cuenta?"},

    # --- bejelentkezés ---
    "login_title": {"hu": "Bejelentkezés", "es": "Iniciar sesión"},
    "btn_login": {"hu": "Bejelentkezés", "es": "Iniciar sesión"},
    "no_account": {"hu": "Nincs még fiókod?", "es": "¿No tienes cuenta?"},
    "forgot_password": {"hu": "Elfelejtett jelszó?", "es": "¿Olvidaste tu contraseña?"},
    "forgot_password_title": {"hu": "Elfelejtett jelszó", "es": "Contraseña olvidada"},
    "forgot_password_subtitle": {
        "hu": "Add meg az e-mail címedet, és küldünk egy visszaállító linket.",
        "es": "Introduce tu correo y te enviaremos un enlace para restablecerla.",
    },
    "reset_password_title": {"hu": "Új jelszó beállítása", "es": "Establecer nueva contraseña"},
    "reset_password_subtitle": {
        "hu": "Add meg az új jelszavadat.",
        "es": "Introduce tu nueva contraseña.",
    },
    "btn_send_reset_link": {"hu": "Link küldése", "es": "Enviar enlace"},
    "btn_reset_password": {"hu": "Jelszó mentése", "es": "Guardar contraseña"},
    "back_to_login": {"hu": "Vissza a bejelentkezéshez", "es": "Volver al inicio de sesión"},

    # --- gyerek hozzáadása ---
    "add_child_title": {"hu": "Gyerek hozzáadása", "es": "Añadir niño/a"},
    "add_child_subtitle": {
        "hu": "Add meg gyermeked adatait.",
        "es": "Introduce los datos de tu hijo/a.",
    },
    # ADATTAKARÉKOSSÁG (GDPR 5. cikk): csak becenév kell (2026-12-27) –
    # az adatvédelmi tájékoztató is ezt írja. Vezetéknév nem kell.
    "label_child_name": {"hu": "Becenév", "es": "Apodo"},
    "help_child_name": {
        "hu": "Ne a gyerek teljes nevét írd be, elég egy becenév. A tanár így szólítja majd.",
        "es": "No escribas el nombre completo; basta con un apodo. Así le llamará el profesor.",
    },
    "label_child_birth_date": {
        "hu": "Születési dátum",
        "es": "Fecha de nacimiento",
    },
    "edit_child_title": {"hu": "Gyerek szerkesztése", "es": "Editar niño/a"},
    "edit_child_subtitle": {
        "hu": "Frissítsd gyermeked adatait.",
        "es": "Actualiza los datos de tu hijo/a.",
    },
    "btn_edit_child": {"hu": "Profil szerkesztése", "es": "Editar perfil"},
    "banner_birth_date_missing": {
        "hu": "Kérjük, add meg a születési dátumot minden gyerek profiljánál (szerkesztés).",
        "es": "Indica la fecha de nacimiento en el perfil de cada niño/a (editar).",
    },
    "flash_child_updated": {
        "hu": "A gyerek profil frissítve.",
        "es": "Perfil actualizado.",
    },
    "label_child_grade": {"hu": "Osztály", "es": "Curso"},
    "label_child_grade_hu": {"hu": "Osztály (magyar tanterv)", "es": "Curso (currículo húngaro)"},
    "label_child_grade_es": {"hu": "Osztály (spanyol tanterv)", "es": "Curso (currículo español)"},
    "label_country": {"hu": "Ország", "es": "País"},
    "label_region": {"hu": "Autonóm közösség", "es": "Comunidad autónoma"},
    "country_es": {"hu": "Spanyolország", "es": "España"},
    "country_hu": {"hu": "Magyarország", "es": "Hungría"},
    "select_placeholder": {"hu": "Válassz...", "es": "Selecciona..."},
    "btn_save_child": {"hu": "Profil mentése", "es": "Guardar perfil"},
    "btn_cancel": {"hu": "Mégse", "es": "Cancelar"},

    # --- dashboard ---
    "dashboard_title": {"hu": "Gyermekeid", "es": "Tus hijos"},
    "dashboard_welcome": {"hu": "Üdv újra", "es": "Bienvenido/a de nuevo"},
    "btn_add_child": {"hu": "+ Gyerek hozzáadása", "es": "+ Añadir niño/a"},
    "empty_children": {
        "hu": "Még nincs hozzáadott gyerek. Kezdd az első profil létrehozásával!",
        "es": "Aún no hay niños. ¡Empieza creando el primer perfil!",
    },
    "card_age": {"hu": "Kor", "es": "Edad"},
    "card_grade": {"hu": "Osztály", "es": "Curso"},
    "card_location": {"hu": "Helyszín", "es": "Ubicación"},
    "years_old": {"hu": "éves", "es": "años"},

    # --- feladatgenerálás ---
    "btn_generate_tasks": {"hu": "Tanulás indítása", "es": "Empezar a aprender"},
    "select_tasks_title": {"hu": "Tanulás indítása", "es": "Empezar a aprender"},
    "select_tasks_subtitle": {
        "hu": "Válassz tantárgyat {name} számára, majd indítsd el a tanulást.",
        "es": "Elige una asignatura para {name} y empieza a aprender.",
    },
    "label_subject": {"hu": "Tantárgy", "es": "Asignatura"},
    "btn_generate_now": {"hu": "Generálás ✨", "es": "Generar ✨"},
    "generating_tasks": {
        "hu": "Feladatok készülnek… egy pillanat!",
        "es": "Creando ejercicios… ¡un momento!",
    },
    "tasks_page_title": {"hu": "Gyakorló feladatok", "es": "Ejercicios de práctica"},
    "tasks_for": {"hu": "Feladatok neki:", "es": "Ejercicios para:"},
    "tasks_subject": {"hu": "Tantárgy", "es": "Asignatura"},
    "task_number": {"hu": "Feladat", "es": "Ejercicio"},
    "btn_show_hint": {"hu": "Segítség kell? 💡", "es": "¿Necesitas ayuda? 💡"},
    "btn_show_answer": {"hu": "Mutasd a választ! ✅", "es": "¡Muéstrame la respuesta! ✅"},
    "btn_check_answer": {"hu": "Ellenőrzés ✓", "es": "Comprobar ✓"},
    "btn_read_aloud": {"hu": "🔊 Felolvas", "es": "🔊 Leer en voz alta"},
    "btn_speak_answer": {"hu": "🎙️ Bemondja a választ", "es": "🎙️ Decir la respuesta"},
    "btn_mic_answer": {"hu": "🎙️", "es": "🎙️"},
    "task_voice_listening": {"hu": "Figyelek… 👂", "es": "Te escucho… 👂"},
    "task_voice_processing": {"hu": "Egy pillanat…", "es": "Un momento…"},
    "task_answer_placeholder": {
        "hu": "Írd ide a válaszod…",
        "es": "Escribe tu respuesta…",
    },
    "label_feedback": {"hu": "Visszajelzés", "es": "Comentario"},
    "label_hint": {"hu": "Tipp", "es": "Pista"},
    "label_answer": {"hu": "Válasz", "es": "Respuesta"},
    "btn_new_tasks": {"hu": "Új feladatok", "es": "Nuevos ejercicios"},
    "btn_regenerate_tasks": {"hu": "🔄 Új feladatok", "es": "🔄 Nuevos ejercicios"},
    "btn_other_subject": {"hu": "📚 Másik tantárgy", "es": "📚 Otra asignatura"},
    "btn_tasks_home": {"hu": "👈 Főoldal", "es": "👈 Inicio"},
    "btn_back_dashboard": {"hu": "Vissza", "es": "Volver"},
    "tasks_encouragement": {
        "hu": "Szuper vagy! Próbáld meg egyedül, aztán kérj segítséget! 🌟",
        "es": "¡Genial! Inténtalo tú solo/a, y pide ayuda si la necesitas! 🌟",
    },
    "flash_tasks_pending": {
        "hu": "A feladatgenerálás hamarosan elérhető.",
        "es": "La generación de ejercicios estará disponible pronto.",
    },
    "flash_tasks_failed": {
        "hu": "Feladatgenerálás sikertelen. Próbáld újra később.",
        "es": "No se pudieron generar los ejercicios. Inténtalo más tarde.",
    },
    "flash_subject_required": {
        "hu": "Kérlek, válassz tantárgyat.",
        "es": "Por favor, elige una asignatura.",
    },
    # fix366 (12-16): eddig csak magyarul jelent meg a spanyol oldalon is.
    "flash_curriculum_missing": {
        "hu": "Ehhez a tantárgyhoz nem található kerettanterv JSON. Válassz másik tantárgyat.",
        "es": "No hay currículo para esta asignatura. Elige otra.",
    },
    "flash_language_required": {
        "hu": "Kérlek, válassz nyelvet (angol, német vagy spanyol).",
        "es": "Por favor, elige un idioma (inglés o alemán).",
    },
    "es_primary_only_notice": {
        "hu": "A spanyol tanterv (Educación Primaria) csak 1–6. osztályig érhető el. "
              "{name} {grade}. osztályos, ezért itt nincs elérhető spanyol tananyag.",
        "es": "El currículo español (Educación Primaria) solo llega hasta 6.º. "
              "{name} está en {grade}.º, así que no hay contenido disponible.",
    },
    "label_language": {"hu": "Nyelv", "es": "Idioma"},
    "language_angol": {"hu": "Angol", "es": "Inglés"},
    "language_nemet": {"hu": "Német", "es": "Alemán"},

    # --- flash üzenetek ---
    "flash_registered": {
        "hu": "Sikeres regisztráció! Üdv a TutorIA-ban.",
        "es": "¡Registro completado! Bienvenido/a a TutorIA.",
    },
    # --- e-mail-megerősítés (2026-11-10) ---
    "megerosites_cim": {"hu": "Nézd meg a postafiókod!", "es": "¡Mira tu correo!"},
    "megerosites_alcim": {
        "hu": "Már csak egy kattintás, és indulhat az első óra.",
        "es": "Solo falta un clic y empieza la primera clase.",
    },
    "megerosites_ide_kuldtuk": {"hu": "Levelet küldtünk ide:", "es": "Te hemos enviado un correo a:"},
    "megerosites_lepes1": {
        "hu": "Nyisd meg a TutorIAcademia levelét (ha nem látod, nézd meg a Spam / Promóciók mappát is).",
        "es": "Abre el correo de TutorIAcademia (si no lo ves, mira también en Spam / Promociones).",
    },
    "megerosites_lepes2": {"hu": "Nyomd meg benne a „Megerősítem” gombot.",
                           "es": "Pulsa el botón «Confirmar»."},
    "megerosites_lepes3": {"hu": "Kész – automatikusan belépsz.", "es": "Listo: entrarás automáticamente."},
    "megerosites_ujra_gomb": {"hu": "Új levelet kérek", "es": "Enviar otro correo"},
    "megerosites_elgepelt": {"hu": "Elgépelted a címet?", "es": "¿Te equivocaste al escribir el correo?"},
    "megerosites_ujra_reg": {"hu": "Regisztrálj újra a jó címmel.", "es": "Regístrate de nuevo con el correo correcto."},
    "megerosites_elkuldve": {
        "hu": "Ha ezzel a címmel van megerősítésre váró fiók, elküldtük az új levelet.",
        "es": "Si hay una cuenta pendiente con ese correo, te hemos enviado otro mensaje.",
    },
    "megerosites_kesz": {
        "hu": "Köszönjük, az e-mail-címed megerősítve! Üdv a TutorIAcademián.",
        "es": "¡Gracias, tu correo está confirmado! Bienvenido/a a TutorIAcademia.",
    },
    "megerosites_lejart": {
        "hu": "Ez a link már lejárt vagy hibás. Kérj új levelet lent.",
        "es": "Este enlace ha caducado o no es válido. Pide otro correo abajo.",
    },
    "megerosites_belepes_elott": {
        "hu": "Előbb erősítsd meg az e-mail-címed: a levélben lévő gombra kell kattintani.",
        "es": "Primero confirma tu correo: pulsa el botón del mensaje que te enviamos.",
    },
    "flash_email_taken": {
        "hu": "Ez az e-mail cím már foglalt.",
        "es": "Este correo electrónico ya está registrado.",
    },
    "flash_password_mismatch": {
        "hu": "A két jelszó nem egyezik.",
        "es": "Las contraseñas no coinciden.",
    },
    "flash_password_short": {
        "hu": "A jelszó legyen legalább 8 karakter, és legyen benne betű és szám is.",
        "es": "La contraseña debe tener al menos 8 caracteres e incluir letras y números.",
    },
    "flash_invalid_login": {
        "hu": "Hibás e-mail cím vagy jelszó.",
        "es": "Correo o contraseña incorrectos.",
    },
    "flash_logged_out": {
        "hu": "Sikeresen kijelentkeztél.",
        "es": "Has cerrado sesión correctamente.",
    },
    "flash_child_added": {
        "hu": "Gyerek profil sikeresen létrehozva.",
        "es": "Perfil del niño/a creado correctamente.",
    },
    "flash_region_required": {
        "hu": "Spanyolország esetén válassz autonóm közösséget.",
        "es": "Para España, selecciona una comunidad autónoma.",
    },
    "flash_login_required": {
        "hu": "Kérlek, jelentkezz be a folytatáshoz.",
        "es": "Por favor, inicia sesión para continuar.",
    },
    "flash_reset_email_sent": {
        "hu": "Ha ez az e-mail cím regisztrálva van, hamarosan kapsz egy visszaállító linket.",
        "es": "Si este correo está registrado, recibirás un enlace para restablecer la contraseña.",
    },
    "flash_reset_email_failed": {
        "hu": "Az e-mail küldése sikertelen. Próbáld újra később.",
        "es": "No se pudo enviar el correo. Inténtalo más tarde.",
    },
    "flash_invalid_reset_token": {
        "hu": "Érvénytelen vagy lejárt visszaállító link. Kérj újat.",
        "es": "Enlace inválido o caducado. Solicita uno nuevo.",
    },
    "flash_password_reset_success": {
        "hu": "A jelszavad sikeresen megváltozott. Most már bejelentkezhetsz.",
        "es": "Contraseña cambiada correctamente. Ya puedes iniciar sesión.",
    },

    # --- chat oldal + teszt ablak ---
    "chat_topics_title": {"hu": "Témakörök", "es": "Temas"},
    "chat_topics_done_suffix": {"hu": "témakör kész", "es": "temas completados"},
    "chat_average_label": {"hu": "Átlagod", "es": "Tu media"},
    "chat_now_learning": {"hu": "🎯 Most ezt tanulod", "es": "🎯 Ahora estás aprendiendo"},
    "chat_minutes_suffix": {"hu": "perc", "es": "min"},

    # ── Munkatér: rövid utasítás feladattípusonként ──────────────────────
    # Ezt a felolvasó is kimondja hangos módban, ezért legyen kimondható.
    # ── Felhasznált művek (CC BY névfeltüntetés) ─────────────────────────
    "terms_credits_title": {"hu": "Felhasznált művek",
                            "es": "Obras utilizadas"},
    "terms_credits_mascot": {
        "hu": ("A mozgó kabala figura: \u201eO11Y\u201d, k\u00e9sz\u00edtette "
               "Patgrivet, a rive.app piacter\u00e9r\u0151l. Licenc:"),
        "es": ("La mascota animada: \u00abO11Y\u00bb, creada por Patgrivet, "
               "del marketplace de rive.app. Licencia:"),
    },

    "utasitas_szamolo": {"hu": "Töltsd ki jobbról balra.",
                         "es": "Complétalo de derecha a izquierda."},
    "utasitas_osztas": {"hu": "Osztásnál balról kezdünk! Írd be a hányados jegyeit balról jobbra.",
                        "es": "¡La división empieza por la izquierda! Escribe las cifras del cociente de izquierda a derecha."},
    "osztas_tipp": {"hu": "Most ezt számold: {r} : {b} = ? A maradékot írd alá, és hozd le mellé a következő számjegyet.",
                    "es": "Ahora calcula: {r} : {b} = ? Escribe el resto debajo y baja la cifra siguiente."},
    "utasitas_parosit": {"hu": "Húzd egymáshoz, ami összetartozik.",
                         "es": "Une lo que va junto."},
    "utasitas_sorrend": {"hu": "Rakd őket helyes sorrendbe.",
                         "es": "Ponlos en el orden correcto."},
    "utasitas_hianyzo": {"hu": "Írd be a hiányzó szót.",
                         "es": "Escribe la palabra que falta."},
    "utasitas_valaszt": {"hu": "Válaszd ki a helyes megoldást.",
                         "es": "Elige la respuesta correcta."},
    "utasitas_szoveg": {"hu": "Kattints rá a szövegben.",
                       "es": "Pulsa la palabra en el texto."},
    "utasitas_epito": {"hu": "Koppints a szavakra a helyes sorrendben.",
                      "es": "Pulsa las palabras en el orden correcto."},
    "utasitas_abra": {"hu": "Tedd a neveket a számok mellé.",
                     "es": "Coloca los nombres junto a los números."},
    "utasitas_modell": {"hu": "Húzd a csúszkát, és nézd, mi történik.",
                       "es": "Mueve el deslizador y mira qué pasa."},
    "modell_cel": {"hu": "Cél:", "es": "Objetivo:"},
    # Interaktív elemek (2026-10-18): pizza, béka, óra
    "utasitas_pizza": {"hu": "Koppints a szeletekre, aztán nyomd meg: Kész.",
                       "es": "Toca los trozos y pulsa «Listo»."},
    "utasitas_beka": {"hu": "Koppints arra a számra, ahová a béka érkezik!",
                      "es": "¡Pulsa el número donde caerá la rana!"},
    "utasitas_ora": {"hu": "Húzd a mutatókat: a kicsi az órát, a nagy a percet mutatja.",
                     "es": "Mueve las agujas: la corta marca la hora y la larga, los minutos."},
    "pizza_allas": {"hu": "Kiszínezve:", "es": "Coloreados:"},
    "pizza_valasz": {"hu": "{n} szeletből {k} szeletet színeztem ki.",
                     "es": "He coloreado {k} de {n} trozos."},
    "pizza_tipp": {"hu": "Még nem jó. A lenti szám azt mutatja, hány részre vágtuk, a fenti azt, hányat kell kiszínezni.",
                   "es": "Todavía no. El número de abajo dice en cuántos trozos está cortada; el de arriba, cuántos hay que colorear."},
    "ora_valasz": {"hu": "Beállítottam: {ido}", "es": "He puesto: {ido}"},
    "ie_szuper": {"hu": "Szuper! 🎉", "es": "¡Genial! 🎉"},
    "utasitas_racs": {"hu": "Húzd a narancs sarkot, hogy kijöjjön a téglalap!",
                      "es": "Arrastra la esquina naranja para formar el rectángulo."},
    "utasitas_szogmero": {"hu": "Húzd a narancs szár végét! A szöget a skáláról olvasd le.",
                          "es": "Arrastra el extremo del lado naranja y lee el ángulo en la escala."},
    "utasitas_koordinata": {"hu": "Koppints arra a pontra, ahová a pötty kerül!",
                            "es": "Pulsa el punto donde va el punto."},
    "utasitas_terulet": {"hu": "Húzd a narancs sarkot! Egy kis négyzet oldala 1 egység.",
                         "es": "Arrastra la esquina naranja. Cada cuadradito mide 1 de lado."},
    "racs_allas": {"hu": "Most: {s} sor, {o} oszlop", "es": "Ahora: {s} filas, {o} columnas"},
    "racs_tipp": {"hu": "Még nem jó. A sorok vízszintesek, az oszlopok függőlegesek.",
                  "es": "Todavía no. Las filas son horizontales; las columnas, verticales."},
    "racs_valasz": {"hu": "Kiraktam: {s} sor, {o} oszlop, összesen {db} kocka.",
                    "es": "He construido {s} filas y {o} columnas: {db} cuadrados."},
    "szog_tipp": {"hu": "Még nem jó. A zöld szár a 0-nál van – onnan számold a skálán!",
                  "es": "Todavía no. El lado verde está en el 0: cuenta en la escala desde ahí."},
    "szog_valasz": {"hu": "Beállítottam: {f}°", "es": "He puesto: {f}°"},
    "koord_tipp": {"hu": "Még nem jó. Az első szám a vízszintes (x), a második a függőleges (y).",
                   "es": "Todavía no. El primer número es el horizontal (x); el segundo, el vertical (y)."},
    "koord_valasz": {"hu": "Ide tettem a pöttyöt: {p}", "es": "He puesto el punto en: {p}"},
    "ter_tipp": {"hu": "Még nem jó. Terület = hosszúság · szélesség; kerület = a négy oldal összege.",
                 "es": "Todavía no. Área = largo · ancho; perímetro = la suma de los cuatro lados."},
    "ter_valasz": {"hu": "Ezt rajzoltam: egy {w} × {h} méretű téglalapot (terület {t}, kerület {k}).",
                   "es": "He dibujado un rectángulo de {w} × {h} (área {t}, perímetro {k})."},
    "utasitas_merleg": {"hu": "Koppints a súlyokra, és vedd le őket! A mérleg mutatja, egyensúlyban van-e.",
        "es": "Toca las pesas para quitarlas. La balanza muestra si está equilibrada."},
    "utasitas_szazalek": {"hu": "Húzd a narancs fogót! Egy kis rész 5%.",
        "es": "Arrastra el círculo naranja. Cada parte pequeña es un 5 %."},
    "utasitas_tort": {"hu": "Koppints arra a vonalkára, ahol a tört van!",
        "es": "Toca la marca donde está la fracción."},
    "utasitas_irany": {"hu": "Húzd a nyíl hegyét! Az észak mindig felül van.",
        "es": "Arrastra la punta de la flecha. El norte siempre está arriba."},
    "utasitas_idovonal": {"hu": "Húzd a kártyákat a jó évszám fölé!",
        "es": "Arrastra cada tarjeta encima de su año."},
    "utasitas_kotta": {"hu": "Nyomd meg a billentyűket sorban, ahogy a kottán látod!",
        "es": "Pulsa las teclas en orden, como en el pentagrama."},
    "utasitas_cimke": {"hu": "Húzd a neveket a rajz megfelelő részéhez!",
        "es": "Arrastra los nombres a su parte del dibujo."},
    "utasitas_memoria": {"hu": "Fordíts fel két kártyát! Ha összeillenek, ott maradnak.",
        "es": "Gira dos cartas. Si son pareja, se quedan."},
    "ie_kr": {"hu": "Kr. e. {e}",
        "es": "{e} a. C."},
    "ie_ujra": {"hu": "Újrakezdem",
        "es": "Empezar de nuevo"},
    "ie_ellenorzes": {"hu": "Ellenőrzés",
        "es": "Comprobar"},
    "merleg_tipp_suly": {"hu": "Az x mellett még vannak súlyok. Vedd le őket – de a másik oldalról is ugyanannyit!",
        "es": "Junto a la x todavía hay pesas. Quítalas, pero quita las mismas del otro lado."},
    "merleg_tipp_ferde": {"hu": "A mérleg ferde: nem ugyanannyit vettél le a két oldalról. Kezdd újra!",
        "es": "La balanza está inclinada: no has quitado lo mismo de los dos lados. Empieza de nuevo."},
    "merleg_valasz": {"hu": "Megoldottam a mérlegen: x = {x}.",
        "es": "Lo he resuelto con la balanza: x = {x}."},
    "merleg_rossz": {"hu": "Nem sikerült: a mérlegen bal oldalt x + {b}, jobb oldalt {j} maradt.",
        "es": "No me ha salido: en la balanza queda x + {b} a la izquierda y {j} a la derecha."},
    "szazalek_allas": {"hu": "Kiszínezve: {e}%",
        "es": "Coloreado: {e} %"},
    "szazalek_tipp": {"hu": "Még nem jó. Most {e}% van kiszínezve. A fele 50%, a negyede 25%.",
        "es": "Todavía no. Ahora hay un {e} % coloreado. La mitad es el 50 %, la cuarta parte el 25 %."},
    "szazalek_valasz": {"hu": "A sáv {e}%-át színeztem ki.",
        "es": "He coloreado el {e} % de la barra."},
    "tort_ures": {"hu": "Előbb koppints egy vonalkára!",
        "es": "Primero toca una marca."},
    "tort_tipp": {"hu": "Még nem jó. Számold a lépéseket a 0-tól: a szakaszt {n} egyenlő részre osztottuk.",
        "es": "Todavía no. Cuenta los pasos desde el 0: el segmento está dividido en {n} partes iguales."},
    "tort_valasz": {"hu": "Ide koppintottam: {k}/{n}.",
        "es": "He tocado aquí: {k}/{n}."},
    "irany_rov": {"hu": "É,ÉK,K,DK,D,DNY,NY,ÉNY",
        "es": "N,NE,E,SE,S,SO,O,NO"},
    "irany_nevek": {"hu": "észak,északkelet,kelet,délkelet,dél,délnyugat,nyugat,északnyugat",
        "es": "norte,noreste,este,sureste,sur,suroeste,oeste,noroeste"},
    "irany_tipp": {"hu": "Ez {v}. Az óramutató járása szerint: észak, kelet, dél, nyugat.",
        "es": "Eso es el {v}. En el sentido de las agujas del reloj: norte, este, sur, oeste."},
    "irany_valasz": {"hu": "A nyilat erre fordítottam: {v}.",
        "es": "He girado la flecha hacia el {v}."},
    "ido_ures": {"hu": "Még {n} hely üres!",
        "es": "¡Todavía hay {n} huecos vacíos!"},
    "ido_tipp": {"hu": "{n} közül {j} jó. Ami korábban történt, az kerül balra.",
        "es": "{j} de {n} bien. Lo que pasó antes va a la izquierda."},
    "ido_valasz": {"hu": "Így raktam időrendbe: {s}.",
        "es": "Así lo he ordenado: {s}."},
    "kotta_nevek": {"hu": "dó,ré,mi,fá,szó,lá",
        "es": "do,re,mi,fa,sol,la"},
    "kotta_tipp": {"hu": "Ez a {h} volt. Nézd meg, hol van a hangjegy: minél feljebb, annál magasabb.",
        "es": "Esa era {h}. Mira dónde está la nota: cuanto más arriba, más aguda."},
    "kotta_valasz": {"hu": "Eljátszottam: {s} ({h} hibával).",
        "es": "He tocado: {s} ({h} errores)."},
    "kotta_hallgat": {"hu": "▶ Meghallgatom",
        "es": "▶ Escuchar"},
    "cimke_reszek": {"hu": "virág,levél,szár,gyökér",
        "es": "flor,hoja,tallo,raíz"},
    "cimke_ures": {"hu": "Még {n} név nincs a helyén!",
        "es": "¡Todavía faltan {n} nombres!"},
    "cimke_tipp": {"hu": "{n} közül {j} jó. Gondold végig: melyik rész van a föld alatt?",
        "es": "{j} de {n} bien. Piensa: ¿qué parte está bajo tierra?"},
    "cimke_jo": {"hu": "Felcímkéztem a növényt: minden név a helyén van.",
        "es": "He etiquetado la planta: todos los nombres están en su sitio."},
    "cimke_valasz": {"hu": "Így címkéztem a növényt: {s}.",
        "es": "Así he etiquetado la planta: {s}."},
    "mem_allas": {"hu": "Párok: {p} / {n} · lépések: {l}",
        "es": "Parejas: {p} / {n} · intentos: {l}"},
    "mem_valasz": {"hu": "Megtaláltam mind a {n} párt, {l} lépésből.",
        "es": "He encontrado las {n} parejas en {l} intentos."},
    "ora_tipp": {"hu": "Még nem jó. A nagy (narancs) mutató a percet, a kicsi (zöld) az órát mutatja.",
                 "es": "Todavía no. La aguja larga (naranja) marca los minutos y la corta (verde), la hora."},
    "utasitas_altalanos": {"hu": "Oldd meg a feladatot.",
                           "es": "Resuelve el ejercicio."},

    # ── Lecke-sín: hol tart a gyerek a leckében ──────────────────────────
    "lecke_tanulas": {"hu": "Tanulás", "es": "Aprender"},
    "lecke_gyakorlas": {"hu": "Gyakorlás", "es": "Practicar"},
    "lecke_teszt": {"hu": "Teszt", "es": "Prueba"},
    "lecke_kesz": {"hu": "Kész", "es": "Hecho"},
    "lecke_itt_tartasz": {"hu": "itt tartasz", "es": "vas por aquí"},

    # ── Választógombok a tanár üzenete alatt ─────────────────────────────
    "gomb_nehezebb": {"hu": "Nehezebbet kérek",
                      "es": "Quiero algo más difícil"},
    "gomb_pelda": {"hu": "Mutass egy példát", "es": "Muéstrame un ejemplo"},
    "gomb_tovabb": {"hu": "Mehetünk tovább", "es": "Podemos seguir"},

    # ── Érme-csík (a kártya NEM jár, azt érméért veszi meg) ──────────────
    "erme_tasakig": {"hu": "érme egy tasakig", "es": "monedas para un sobre"},
    "erme_eleg": {"hu": "Van elég érméd egy tasakra!",
                  "es": "¡Ya tienes monedas para un sobre!"},
    "chat_level_fmt": {"hu": "{n}. szint", "es": "Nivel {n}"},
    "chat_streak_fmt": {"hu": "🔥 {n} napos sorozat!", "es": "🔥 ¡{n} días seguidos!"},
    "chat_test_start": {"hu": "⭐ Szintfelmérő teszt", "es": "⭐ Test de nivel"},
    "chat_test_start_short": {"hu": "Teszt indítása ✏️", "es": "Empezar test ✏️"},
    "chat_test_generating": {"hu": "Generálás... ⏳", "es": "Generando... ⏳"},
    "chat_voice_switch_chat": {"hu": "← Inkább írok", "es": "← Prefiero escribir"},
    "chat_mode_voice": {"hu": "🎙️ Hangos mód", "es": "🎙️ Modo voz"},
    "chat_mode_chat": {"hu": "💬 Chat mód", "es": "💬 Modo chat"},
    # fix203 (Sándor): a gomb azt írta ki, AMIRE vált – ő azt hitte, abban a módban van.
    # Ezért a felirat cselekvés: „Váltás …”.
    "chat_valt_hangra": {"hu": "🎙️ Váltás hangosra", "es": "🎙️ Pasar a voz"},
    "chat_valt_irasra": {"hu": "💬 Váltás írásra", "es": "💬 Pasar a escribir"},
    "chat_hang_elfogyott_gomb": {"hu": "🔇 A hangos idő elfogyott", "es": "🔇 Sin tiempo de voz"},
    "chat_vocab_title": {"hu": "Szójegyzék", "es": "Vocabulario"},
    "chat_vocab_empty": {
        "hu": "Még nincs szó – tanulás közben töltődik fel.",
        "es": "Aún no hay palabras: se irán añadiendo mientras aprendes.",
    },
    "chat_input_label": {"hu": "Üzenet", "es": "Mensaje"},
    "chat_input_placeholder": {"hu": "Írd ide az üzeneted…", "es": "Escribe tu mensaje…"},
    "chat_send": {"hu": "Küldés", "es": "Enviar"},
    "chat_voice_status_idle": {"hu": "Nyomd meg és beszélj! 🎙️", "es": "¡Pulsa y habla! 🎙️"},
    "chat_voice_listening": {
        "hu": "Figyelek... 👂 Ha befejezted, nyomd meg újra!",
        "es": "Te escucho... 👂 Cuando termines, ¡pulsa otra vez!",
    },
    "chat_voice_processing": {"hu": "Mindjárt mondom... 💭", "es": "Un momento... 💭"},
    "chat_voice_unsupported": {
        "hu": "A böngésződ nem támogatja a hangfelvételt.",
        "es": "Tu navegador no admite la grabación de voz.",
    },
    "chat_voice_try_text": {"hu": "Próbáld a szöveges chatet", "es": "Prueba el chat de texto"},
    "chat_voice_mic_permission": {
        "hu": "Kérjük engedélyezd a mikrofon használatát!",
        "es": "¡Permite el uso del micrófono, por favor!",
    },
    "chat_voice_beepitett": {
        "hu": "Itt nem érhető el a mikrofon, mert az oldal egy másik alkalmazáson belül nyílt meg. "
              "Nyisd meg a Chrome-ban vagy a Safariban: a sarokban lévő három pontnál (⋮ vagy …) "
              "válaszd a „Megnyitás böngészőben” lehetőséget.",
        "es": "Aquí el micrófono no está disponible porque la página se ha abierto dentro de otra aplicación. "
              "Ábrela en Chrome o Safari: en los tres puntos de la esquina (⋮ o …) elige «Abrir en el navegador».",
    },
    "chat_err_no_reply": {
        "hu": "Sajnos most nem tudok válaszolni. 😊",
        "es": "Lo siento, ahora no puedo responder. 😊",
    },
    "chat_err_network": {
        "hu": "Hálózati hiba – próbáld újra!",
        "es": "Error de red: ¡inténtalo de nuevo!",
    },
    # Nem "hiba" a gyerek felé: a lassú válasz nem az ő hibája, és nem is
    # zsákutca. Megmondjuk, mit tegyen.
    "chat_err_timeout": {
        "hu": "Ez most sokáig tartott, és félbeszakadt. Írd le még egyszer, kérlek! 🙂",
        "es": "Esto ha tardado demasiado y se ha cortado. ¿Puedes escribirlo otra vez? 🙂",
    },
    # Nem hiba, hanem használati tipp: a gomb KAPCSOLÓ – egy nyomás indít,
    # a következő leállít, nem kell nyomva tartani.
    # ── Kiejtés-gyakorlás ────────────────────────────────────────────────
    # A gyerek SOHA nem lát pontszámot, csak ezeket a mondatokat. Egy hatéves
    # számára a szám ítélet; a mondat feladat.
    "kiejtes_tokeletes": {
        "hu": "Nagyon szép volt! Minden szót jól mondtál. 🌟",
        "es": "¡Muy bien! Has dicho todas las palabras correctamente. 🌟",
    },
    "kiejtes_gyakorold": {
        "hu": "Szép volt! Ezt gyakoroljuk még egy kicsit: {szavak}",
        "es": "¡Bien hecho! Vamos a practicar un poco más: {szavak}",
    },
    "kiejtes_nem_hallottam": {
        "hu": "Ezt nem hallottam jól. Mondd el még egyszer, kérlek! 🎤",
        "es": "No te he oído bien. ¿Puedes decirlo otra vez? 🎤",
    },
    "kiejtes_nem_ment": {
        "hu": "Most nem tudtam meghallgatni – de menjünk tovább! 🙂",
        "es": "Ahora no he podido escucharte, ¡pero sigamos! 🙂",
    },
    "kiejtes_cim": {"hu": "Mondd utánam", "es": "Repite conmigo"},
    "kiejtes_sugo": {
        "hu": "Nyomd meg, mondd ki, aztán nyomd meg újra.",
        "es": "Pulsa, dilo y vuelve a pulsar.",
    },
    "kiejtes_hallgasd": {"hu": "🔊 Hallgasd meg", "es": "🔊 Escúchalo"},
    "kiejtes_ujra": {"hu": "Még egyszer", "es": "Otra vez"},
    "kiejtes_figyelek": {"hu": "Figyelek…", "es": "Te escucho…"},
    "kiejtes_nezem": {"hu": "Megnézem…", "es": "Un momento…"},

    "chat_voice_too_short": {
        "hu": "Ez túl rövid volt. Nyomd meg, beszélj, majd nyomd meg újra! 🎤",
        "es": "Ha sido muy corto. Pulsa, habla y vuelve a pulsar. 🎤",
    },
    "chat_err_not_understood": {
        "hu": "Nem értettem – próbáld újra! 🙂",
        "es": "No te he entendido: ¡inténtalo de nuevo! 🙂",
    },
    "chat_think_1": {"hu": "Gondolkodom... 🤔", "es": "Estoy pensando... 🤔"},
    "chat_think_2": {"hu": "Mindjárt kész... ✍️", "es": "Casi listo... ✍️"},
    "chat_think_3": {"hu": "Összeszedem a választ... 📚", "es": "Preparo la respuesta... 📚"},
    "chat_think_4": {"hu": "Még egy pillanat... ⭐", "es": "Un momento más... ⭐"},
    "chat_replay_title": {"hu": "Hallgasd meg újra", "es": "Escuchar de nuevo"},
    "chat_mic_label": {"hu": "Mikrofon", "es": "Micrófono"},
    # --- teszt ablak ---
    "test_title": {"hu": "Teszt", "es": "Test"},
    "test_title_fmt": {"hu": "Teszt: {topic}", "es": "Test: {topic}"},
    "test_close": {"hu": "Bezárás", "es": "Cerrar"},
    "quiz_submit": {"hu": "Beküldés", "es": "Enviar"},
    "quiz_answer_placeholder": {"hu": "Írd ide a válaszod...", "es": "Escribe tu respuesta..."},
    "quiz_create_failed": {
        "hu": "Nem sikerült a tesztet létrehozni.",
        "es": "No se pudo crear el test.",
    },
    "quiz_advance": {"hu": "Továbblépek", "es": "Continuar"},
    "quiz_practice_more": {"hu": "Még gyakorlok", "es": "Practicar más"},
    "quiz_retry": {"hu": "Újra", "es": "Reintentar"},
    "quiz_next_fmt": {"hu": "➡️ Tovább: {topic}", "es": "➡️ Siguiente: {topic}"},
    "quiz_next_hint": {
        "hu": "Kattints a gombra a következő témakörre lépéshez.",
        "es": "Pulsa el botón para pasar al siguiente tema.",
    },
    "quiz_all_done": {
        "hu": "Minden témakört teljesítettél ebben a tantárgyban! 🎉",
        "es": "¡Has completado todos los temas de esta asignatura! 🎉",
    },
    "quiz_review_current_hint": {
        "hu": "Kattints a gombra, ha újra át szeretnéd nézni a témát.",
        "es": "Pulsa el botón si quieres repasar el tema.",
    },
    "quiz_try_again_fmt": {"hu": "Próbáld újra! {score}%", "es": "¡Inténtalo de nuevo! {score}%"},
    "quiz_attempts_left_fmt": {
        "hu": "Még {n} próbálkozásod van. Tanulj még {time} és próbálhatsz újra!",
        "es": "Te quedan {n} intentos. ¡Estudia {time} más y vuelve a intentarlo!",
    },
    # A fejléc két buborékja: az érme a kinézet-boltba, a pont a tasakboltba visz.
    "voice_budget_spent": {
        "hu": "Mára elfogyott a felolvasás – de a tanulás megy tovább írásban!",
        "es": "Hoy se ha acabado la voz, ¡pero seguimos aprendiendo por escrito!",
    },
    "coin_hint": {
        "hu": "Az érméid – a boltban tasakra vagy kinézetre költheted",
        "es": "Tus monedas: gástalas en sobres o en el aspecto",
    },
    "album_title": {
        "hu": "Gyűjtőalbum – ragaszd be a lapjaidat",
        "es": "Álbum: pega tus cromos",
    },
    "looks_shop_title": {
        "hu": "Kinézet – az érméidből háttért választhatsz",
        "es": "Aspecto: elige un fondo con tus monedas",
    },
    "pack_shop_title": {
        "hu": "Tasakbolt – a pontjaidból lapot húzhatsz",
        "es": "Tienda de sobres: consigue cromos con tus puntos",
    },
    # Amíg van a három esélyből, NEM kell várni – ilyenkor ez a szöveg megy.
    "quiz_attempts_left_now_fmt": {
        "hu": "Még {n} próbálkozásod van. Nézd át a hibákat, és próbáld újra!",
        "es": "Te quedan {n} intentos. ¡Repasa los fallos y vuelve a intentarlo!",
    },
    "quiz_study_more_fmt": {
        "hu": "Tanulj még {time} és utána próbálhatsz újra!",
        "es": "¡Estudia {time} más y luego vuelve a intentarlo!",
    },
    "quiz_study_60_retry": {
        "hu": "Tanulj még 60 percet és újra próbálhatod!",
        "es": "¡Estudia 60 minutos más y vuelve a intentarlo!",
    },
    "time_about_hours_fmt": {"hu": "kb. {h} órát", "es": "unas {h} horas"},
    "time_hours_minutes_fmt": {"hu": "{h} órát {m} percet", "es": "{h} horas {m} minutos"},
    "time_minutes_fmt": {"hu": "{m} percet", "es": "{m} minutos"},
    # --- teszt generálás kapu (szerver-oldali kikényszerítés) ---
    "test_gate_attempts_exhausted": {
        "hu": "Már háromszor próbálkoztál ezzel a szintfelmérővel. "
             "Tanuld végig a leckét, és a végén jön a leckezáró — ott újra "
             "megmutathatod, mit tudsz!",
        "es": "Ya lo has intentado tres veces con esta evaluación inicial. "
             "Estudia la lección completa y al final tendrás la prueba de "
             "cierre, ¡donde podrás demostrar lo que sabes!",
    },
    # ── Gyerek törlése (az előfizetés érintetlen marad) ─────────────────
    # ── „Hogy megy?” – a szülői haladás-oldal ───────────────────────────
    # ── ÚJ MUNKAFELÜLET ────────────────────────────────────────────────
    # A keskeny beszélgetés-sáv feliratai. Csak akkor látszanak, ha az
    # új felület be van kapcsolva.
    # A lecke-sín alatt: mennyi van még hátra ebből a leckéből.
    "lecke_hatra": {"hu": "Még {perc} perc ebből a leckéből",
                    "es": "Quedan {perc} minutos de esta lección"},
    # fix252: rövid változat a fejléc címkéjébe (a teljes mondat a súgóban marad)
    "lecke_ma": {"hu": "Ma {perc} perc", "es": "Hoy {perc} min"},   # fix256
    "lecke_hatra_rovid": {"hu": "Még {perc} perc a leckéből", "es": "Quedan {perc} min de lección"},
    "chat_test_elo": {"hu": "Már tudod?", "es": "¿Ya lo sabes?"},   # fix253 óta nem használt
    "chat_test_rovid": {"hu": "⭐ Teszt", "es": "⭐ Test"},
    "lecke_ideje_letelt": {"hu": "A lecke ideje letelt — jöhet a záró teszt!",
                           "es": "El tiempo de la lección ha terminado — ¡ya puedes hacer la prueba!"},
    "uj_beszelgetes": {"hu": "Beszélgetés", "es": "Conversación"},
    "uj_tablan_van": {"hu": "A kérdés a táblán van.",
                      "es": "La pregunta está en la pizarra."},
    "uj_ide_valasz": {"hu": "Ide írd a választ.",
                      "es": "Escribe aquí tu respuesta."},
    # A telefonos indítósáv felirata: „Kiválasztva: Földrajz”.
    "tasks_selected_prefix": {"hu": "Kiválasztva:", "es": "Seleccionado:"},
    # Telefonon a hosszú gombfelirat három sorba törne. Ott ez a rövid megy.
    "btn_ai_chat_rovid": {"hu": "💬 Chat", "es": "💬 Chat"},
    "btn_ai_voice_rovid": {"hu": "🎙️ Hangos", "es": "🎙️ Voz"},
    # Amit a gomb kattintás UTÁN mutat, amíg az óra betölt. E nélkül a
    # gomb néma maradt, az ember újra rányomott, és az új kattintás
    # megszakította az elsőt.
    "btn_inditom": {"hu": "Indítom…", "es": "Empezando…"},
    "uj_csuk": {"hu": "Összecsukom", "es": "Plegar"},
    "uj_nyit": {"hu": "Kinyitom", "es": "Desplegar"},

    "hogymegy_cim": {"hu": "Hogy megy?", "es": "¿Cómo va?"},
    "hogymegy_bevezeto": {
        "hu": ("Itt látod, mit tanult a gyereked, mi ment jól, és mivel "
               "küzd még. A városi sétát és a játékot nem számoljuk bele: "
               "ez a tiszta tanulási idő."),
        "es": ("Aquí ves qué ha estudiado tu hijo o hija, qué le ha salido "
               "bien y qué le cuesta todavía. El paseo por la ciudad y los "
               "juegos no cuentan: este es solo el tiempo de estudio."),
    },
    "hogymegy_nap": {"hu": "Ma", "es": "Hoy"},
    "hogymegy_het": {"hu": "Ez a hét", "es": "Esta semana"},
    "hogymegy_honap": {"hu": "Ez a hónap", "es": "Este mes"},
    "hogymegy_nincs": {
        "hu": "Ebben az időszakban nem volt tanulás.",
        "es": "En este período no ha habido estudio.",
    },
    "hogymegy_nincs_gyerek": {
        "hu": "Még nincs felvett gyerek.",
        "es": "Todavía no has añadido ningún niño.",
    },
    "hogymegy_perc": {"hu": "perc", "es": "minutos"},
    "hogymegy_tanulas": {"hu": "tanulás", "es": "de estudio"},
    "hogymegy_mit": {"hu": "Mit tanult?", "es": "¿Qué ha aprendido?"},
    "hogymegy_tudja": {"hu": "Már biztosan tudja", "es": "Ya lo domina"},
    "hogymegy_most": {"hu": "Most tanulja", "es": "Lo está aprendiendo"},
    "hogymegy_gyakorolja": {"hu": "Ezt még gyakoroljuk", "es": "Esto lo seguimos practicando"},
    "hogymegy_ujszavak": {"hu": "Új szavak", "es": "Palabras nuevas"},
    "hogymegy_kerdezd": {"hu": "Kérdezd meg tőle ma este", "es": "Pregúntale esta noche"},
    "hogymegy_kerdezd_alcim": {
        "hu": "Nem kell értened hozzá. Hagyd, hogy ő tanítson téged: ettől még jobban megjegyzi.",
        "es": "No hace falta que lo sepas tú. Deja que te lo enseñe: así lo recordará mucho mejor.",
    },
    "hogymegy_valasz": {"hu": "Megnézem a választ", "es": "Ver la respuesta"},
    "gy_heti": {"hu": "Tanulás ezen a héten", "es": "Estudio de esta semana"},
    "gy_heti_nincs": {"hu": "Ezen a héten még nem tanult.", "es": "Esta semana todavía no ha estudiado."},
    "gy_heti_mit": {"hu": "Mit tanult?", "es": "¿Qué ha aprendido?"},
    "gy_heti_legutobb": {"hu": "Legtöbbet ezzel", "es": "Sobre todo"},
    "hogymegy_napon": {"hu": "{napok} napon", "es": "en {napok} días"},
    "hogymegy_mivel": {"hu": "Mivel foglalkozott", "es": "Qué ha trabajado"},
    "hogymegy_sikerult": {"hu": "Ami sikerült", "es": "Lo que ha conseguido"},
    "hogymegy_kuzd": {"hu": "Amivel még küzd", "es": "Lo que aún le cuesta"},
    "hogymegy_kuzd_alcim": {
        "hu": "Ezeket érdemes vele átnézni.",
        "es": "Merece la pena repasarlo con él o ella.",
    },
    "hogymegy_gyujtemeny": {
        "hu": "{szavak} szó a szójegyzékben · {kartyak} kártya a gyűjteményben",
        "es": "{szavak} palabras en el vocabulario · {kartyak} cartas",
    },
    "hogymegy_levelrol": {
        "hu": "A levél gyakoriságát a Fiókom oldalon állíthatod.",
        "es": "Puedes cambiar la frecuencia del correo en Mi cuenta.",
    },

    # ── Értesítés-beállítás (NEM fióktörlés!) ───────────────────────────
    # Ez az űrlap korábban a fióktörlés hibaüzenetét mutatta, és rossz
    # jelszónál azzal ijesztgetett, hogy "a fiók nem lett törölve".
    "notify_password": {
        "hu": "A belépési jelszavad (amivel a TutorIA-ba lépsz be)",
        "es": "Tu contraseña de acceso (con la que entras en TutorIA)",
    },
    "notify_password_show": {"hu": "Jelszó megmutatása",
                             "es": "Mostrar la contraseña"},
    "notify_bad_password": {
        "hu": "A jelszó nem stimmel – a beállítás nem változott.",
        "es": "La contraseña no coincide: el ajuste no ha cambiado.",
    },
    "child_delete_title": {"hu": "Gyerek törlése",
                           "es": "Eliminar al niño"},
    "child_delete_info": {
        "hu": ("Ez CSAK ezt a gyereket törli, a hozzá tartozó "
               "beszélgetésekkel és haladással együtt. Az előfizetésed "
               "megmarad, és bármikor felvehetsz új gyereket."),
        "es": ("Esto elimina SOLO a este niño, junto con sus "
               "conversaciones y su progreso. Tu suscripción se mantiene "
               "y puedes añadir otro niño cuando quieras."),
    },
    "child_delete_confirm": {
        "hu": "A megerősítéshez írd be a gyerek nevét: {nev}",
        "es": "Para confirmar, escribe el nombre del niño: {nev}",
    },
    "child_delete_btn": {"hu": "Végleges törlés",
                         "es": "Eliminar definitivamente"},
    "child_delete_done": {
        "hu": "{nev} törölve. Az előfizetésed érintetlen maradt.",
        "es": "{nev} ha sido eliminado. Tu suscripción no ha cambiado.",
    },
    "child_delete_bad_name": {
        "hu": "A beírt név nem egyezik, ezért nem töröltünk semmit.",
        "es": "El nombre no coincide, así que no se ha eliminado nada.",
    },
    "test_gate_elso_ora": {
        "hu": "A szintfelmérőhöz előbb tanulj ebből a leckéből legalább "
             "fél órát — még kb. {minutes} perc hiányzik!",
        "es": "Para la evaluación inicial estudia al menos media hora de esta "
             "lección: ¡te faltan unos {minutes} minutos!",
    },
    "test_gate_study_more": {
        "hu": "Mielőtt újra próbálod, tanulj még kb. {minutes} percet ebben "
             "a témakörben!",
        "es": "Antes de volver a intentarlo, estudia unos {minutes} minutos "
             "más en este tema.",
    },
    "flash_tul_sok_proba": {
        "hu": "Túl sok próbálkozás. Várj egy kicsit, és próbáld újra!",
        "es": "Demasiados intentos. Espera un poco y vuelve a intentarlo.",
    },
    "gate_retry_hint": {
        "hu": "Zárd be ezt az ablakot, tanulj, és térj vissza később!",
        "es": "Cierra esta ventana, estudia y ¡vuelve más tarde!",
    },
    # --- teszt eredmény: hibalista ---
    "review_title": {"hu": "Eredmények áttekintése", "es": "Resumen de resultados"},
    "review_your_answer": {"hu": "A te válaszod", "es": "Tu respuesta"},
    "review_correct_answer": {"hu": "Helyes válasz", "es": "Respuesta correcta"},
    "review_no_answer": {"hu": "(nincs válasz)", "es": "(sin respuesta)"},
    "review_explanation": {"hu": "Magyarázat", "es": "Explicación"},

    # --- tanár hangja / neve (profil szerkesztése) ---
    "label_teacher_voice": {"hu": "A tanár hangja", "es": "La voz del profe"},
    "help_teacher_voice": {
        "hu": "Válaszd ki, milyen hangon szólaljon meg a tanár. "
              "A tanár neve a hanghoz tartozik, és bármikor módosítható.",
        "es": "Elige con qué voz habla el profe. El nombre del profe va con la voz "
              "y puede cambiarse en cualquier momento.",
    },
    "label_teacher_voice_hu": {
        "hu": "Magyar tanterv", "es": "Currículo húngaro",
    },
    "label_teacher_voice_es": {
        "hu": "Spanyol tanterv", "es": "Currículo español",
    },
    "label_teacher_voice_current": {
        "hu": "Hang és tanár", "es": "Voz y profe",
    },
    "dashboard_teacher_fmt": {
        "hu": "Tanár: {teacher}", "es": "Profe: {teacher}",
    },
    "voice_female": {"hu": "Női hang", "es": "Voz femenina"},
    "voice_male": {"hu": "Férfi hang", "es": "Voz masculina"},

    # --- chat üdvözlő üzenetek ---
    "chat_welcome_placement": {
        "hu": "Szia {name}! 🌟 {teacher} vagyok, {article} {subject} tanárod. "
              "Kezdjük is el a tanulást!",
        "es": "¡Hola {name}! 🌟 Soy {teacher}, tu profe de {subject}. "
              "¡Empecemos a aprender!",
    },
    "chat_welcome_continue": {
        "hu": "Szia {name}! 👋 Folytatjuk {article} {subject} tanulást — "
              "most itt tartunk: {topic}.",
        "es": "¡Hola {name}! 👋 Seguimos con {subject} — "
              "ahora estamos aquí: {topic}.",
    },

    # --- select_tasks oldal ---
    "grade_label": {"hu": "osztály", "es": "curso"},
    "grade_display_fmt": {"hu": "{grade}. osztály", "es": "{grade}.º curso"},
    "learning_time_toggle": {"hu": "⏱️ Tanulási idő", "es": "⏱️ Tiempo de estudio"},
    "time_today": {"hu": "ma", "es": "hoy"},
    "time_this_week": {"hu": "e héten", "es": "esta semana"},
    "time_total": {"hu": "összesen", "es": "total"},
    "btn_practice_tasks": {"hu": "📝 Gyakorló feladatok", "es": "📝 Ejercicios de práctica"},
    "btn_ai_chat": {"hu": "💬 AI tanulás és beszélgetés (chat)", "es": "💬 Estudio y conversación con IA (chat)"},
    "btn_ai_voice": {"hu": "🎙️ AI tanulás és beszélgetés (hangos)", "es": "🎙️ Estudio y conversación con IA (voz)"},
    "link_writing_alt": {"hu": "vagy inkább írok ✍️", "es": "o mejor escribo ✍️"},
    "link_chat_alt": {"hu": "💬 Inkább chatelünk", "es": "💬 Mejor chateamos"},
    "language_spanyol": {"hu": "Spanyol", "es": "Español"},
    "language_francia": {"hu": "Francia", "es": "Francés"},

    # --- automatikus osztálylépés ---
    "grade_promotion": {
        "hu": "Gratulálok! Mostantól a {grade}. osztály anyagát tanulod! 🎉",
        "es": "¡Enhorabuena! ¡Ahora estudias el contenido de {grade}.º curso! 🎉",
    },
    "grade_all_done": {
        "hu": "Gratulálok! Minden tananyagot teljesítettél ebben a tantervben! 🏆",
        "es": "¡Enhorabuena! ¡Has completado todo el contenido de este currículo! 🏆",
    },

    # --- lábléc ---
    # ── Jogi oldalak, fiókkezelés ──────────────────────────────────────────
    "privacy_title": {
        "hu": "Adatkezelési tájékoztató",
        "es": "Política de privacidad",
    },
    "terms_title": {
        "hu": "Felhasználási feltételek",
        "es": "Condiciones de uso",
    },
    "nav_account": {"hu": "Fiókom", "es": "Mi cuenta"},
    "privacy_delete_box_title": {
        "hu": "Bármikor meggondolhatod magad",
        "es": "Puede cambiar de opinión cuando quiera",
    },
    "privacy_delete_box_text": {
        "hu": "Az adataidat egy kattintással letöltheted, a fiókodat pedig "
              "azonnal és véglegesen törölheted itt:",
        "es": "Puede descargar sus datos con un clic y borrar la cuenta de "
              "forma inmediata y definitiva aquí:",
    },
    "terms_privacy_box_title": {
        "hu": "Mit kezdünk az adataiddal",
        "es": "Qué hacemos con sus datos",
    },
    "terms_privacy_box_text": {
        "hu": "Külön leírtuk, milyen adatot tárolunk és kihez kerül:",
        "es": "Lo explicamos por separado: qué guardamos y a quién llega:",
    },
    "account_data_title": {"hu": "A fiókod", "es": "Su cuenta"},
    "account_registered": {"hu": "Regisztrált", "es": "Registrado"},
    "account_children_count": {"hu": "Gyerekek", "es": "Menores"},
    "account_export_title": {
        "hu": "Az adataid letöltése",
        "es": "Descargar sus datos",
    },
    "account_export_text": {
        "hu": "Egy fájlba gyűjtve megkapod mindazt, amit rólad és a "
              "gyerekeidről tárolunk – a beszélgetéseket is beleértve.",
        "es": "Recibirá en un solo archivo todo lo que guardamos sobre usted "
              "y sus hijos, incluidas las conversaciones.",
    },
    "account_export_btn": {"hu": "Letöltés (JSON)", "es": "Descargar (JSON)"},
    "account_export_pdf_btn": {"hu": "Letöltés PDF-ben", "es": "Descargar en PDF"},
    "account_export_formatum": {
        "hu": "A PDF-et bármelyik gépen meg tudod nyitni. A JSON gépi "
              "formátum: akkor kell, ha az adatokat egy másik szolgáltatásba "
              "szeretnéd átvinni.",
        "es": "El PDF se puede abrir en cualquier ordenador. El JSON es un "
              "formato técnico: sirve para trasladar los datos a otro "
              "servicio.",
    },
    "account_export_pdf_hiba": {
        "hu": "A PDF most nem készült el. Az adataidat a JSON gombbal "
              "ugyanúgy le tudod tölteni.",
        "es": "Ahora no se ha podido crear el PDF. Puede descargar sus datos "
              "igualmente con el botón JSON.",
    },
    # fix233: jelszó-erősség jelző a regisztrációnál és az új jelszónál
    "jelszo_sugo": {"hu": "Legalább 8 karakter, betű és szám is.", "es": "Al menos 8 caracteres, con letras y números."},
    "jelszo_gyenge": {"hu": "Gyenge", "es": "Débil"},
    "jelszo_egyezik": {"hu": "✓ A két jelszó egyezik", "es": "✓ Las dos contraseñas coinciden"},
    "jelszo_nem_egyezik": {"hu": "✗ A két jelszó nem egyezik", "es": "✗ Las dos contraseñas no coinciden"},
    "jelszo_kozepes": {"hu": "Közepes", "es": "Media"},
    "jelszo_eros": {"hu": "Erős", "es": "Fuerte"},
    "account_delete_title": {"hu": "A fiók törlése", "es": "Borrar la cuenta"},
    "account_delete_warning": {
        "hu": "Ez végleges. A gyerekeid haladása, eredményei, érméi és "
              "kártyái is elvesznek, és nem állíthatók vissza.",
        "es": "Esto es definitivo. También se perderán el progreso, los "
              "resultados, las monedas y las cartas de sus hijos, sin "
              "posibilidad de recuperarlos.",
    },
    # fix224 (Sándor: „nem kellene leírni, mi történik, ha törli? mi van az előfizetéssel?”)
    "account_delete_mi_cim": {"hu": "Mi történik a törléskor?", "es": "¿Qué pasa al borrarla?"},
    "account_delete_mi_1": {
        "hu": "Azonnal törlődik: a fiókod, minden gyerekprofil, a haladás, a teszteredmények, "
              "az érmék, a kártyák és a beszélgetések.",
        "es": "Se borra al instante: su cuenta, todos los perfiles de sus hijos, el progreso, los "
              "resultados de los tests, las monedas, los cromos y las conversaciones.",
    },
    "account_delete_mi_2": {
        "hu": "A biztonsági mentésekből legfeljebb 30 napon belül tűnik el.",
        "es": "De las copias de seguridad desaparece en un máximo de 30 días.",
    },
    # fix225 (Sándor: „úgy kell megírni, mintha már lenne fizetés”) – a korábbi döntés szerint (fix85/fix158):
    # a törlés az előfizetést is megszünteti, a maradék órák elvesznek, a számlák megmaradnak.
    "account_delete_mi_3": {
        "hu": "Előfizetés: a törlés azt is azonnal megszünteti, utána nem vonunk le többet. A bérletben maradt "
              "percek elvesznek, és a már kifizetett időszakot a törlés nem téríti vissza.",
        "es": "Suscripción: el borrado también la cancela al instante y después no se cobra nada más. Los minutos "
              "que queden se pierden y el borrado no devuelve el periodo ya pagado.",
    },
    "account_delete_mi_4": {
        "hu": "Ha a vásárlástól még nem telt el 14 nap, törlés előtt élhetsz az elállási jogoddal – akkor "
              "arányos visszatérítés jár.",
        "es": "Si aún no han pasado 14 días desde la compra, antes de borrar puede desistir del contrato y "
              "recibir la devolución proporcional.",
    },
    "account_delete_mi_5": {
        "hu": "A számláidat a törvény miatt a törlés után is megőrizzük.",
        "es": "Sus facturas se conservan después del borrado porque lo exige la ley.",
    },
    "account_delete_reszletek": {"hu": "Részletek:", "es": "Más detalles:"},
    "account_delete_adat_link": {"hu": "Adatkezelési tájékoztató, 6. pont", "es": "Política de privacidad, punto 6"},
    "account_delete_aszf_link": {"hu": "Felhasználási feltételek, 9. pont", "es": "Condiciones de uso, punto 9"},
    "account_delete_text": {
        "hu": "Ha biztos vagy benne, add meg a jelszavadat.",
        "es": "Si está seguro, introduzca su contraseña.",
    },
    "account_delete_password": {"hu": "Jelszó", "es": "Contraseña"},
    "account_delete_btn": {"hu": "A fiókom végleges törlése",
                           "es": "Borrar mi cuenta definitivamente"},
    "account_delete_confirm": {
        "hu": "Biztosan törlöd a fiókot? Ez nem vonható vissza.",
        "es": "¿Seguro que desea borrar la cuenta? No se puede deshacer.",
    },
    "account_delete_done": {
        "hu": "A fiókod és minden hozzá tartozó adat törölve.",
        "es": "Su cuenta y todos sus datos han sido eliminados.",
    },
    "account_delete_bad_password": {
        "hu": "A jelszó nem stimmel – a fiók nem lett törölve.",
        "es": "La contraseña no es correcta: la cuenta no se ha borrado.",
    },
    "notify_title": {
        "hu": "Haladás-jelentés e-mailben",
        "es": "Informe de progreso por correo",
    },
    "notify_text": {
        "hu": "Rendszeres levél arról, mit tanult a gyereked, mi ment jól és "
              "mivel küzd még. A jelszavad kell hozzá, hogy csak te tudd "
              "átállítani – így a gyerek nem kapcsolhatja ki.",
        "es": "Un correo periódico con lo que ha estudiado su hijo, lo que le "
              "ha salido bien y lo que aún le cuesta. Pedimos su contraseña "
              "para que solo usted pueda cambiarlo.",
    },
    "notify_daily": {"hu": "Naponta", "es": "A diario"},
    "notify_weekly": {"hu": "Hetente", "es": "Cada semana"},
    "notify_monthly": {"hu": "Havonta", "es": "Cada mes"},
    "notify_off": {"hu": "Ne küldjetek", "es": "No enviar"},
    "notify_daily_note": {
        "hu": "Naponta csak akkor megy levél, ha aznap volt tanulás.",
        "es": "El correo diario solo se envía si ese día hubo estudio.",
    },
    "notify_save": {"hu": "Mentés", "es": "Guardar"},
    "notify_saved": {
        "hu": "Beállítva.",
        "es": "Guardado.",
    },
    "notify_saved_error": {
        "hu": "Ismeretlen beállítás – nem változott semmi.",
        "es": "Opción desconocida: no se ha cambiado nada.",
    },
    "notify_unsub_title": {
        "hu": "Kikapcsoltuk a leveleket",
        "es": "Hemos desactivado los correos",
    },
    "notify_unsub_text": {
        "hu": "Több haladás-jelentést nem küldünk. Ha meggondolod magad, a "
              "Fiókom oldalon bármikor visszakapcsolhatod.",
        "es": "No enviaremos más informes. Si cambia de opinión, puede "
              "volver a activarlo en Mi cuenta.",
    },
    "account_delete_failed": {
        "hu": "A törlés nem sikerült. Írj nekünk, és kézzel elintézzük.",
        "es": "No se ha podido borrar. Escríbanos y lo haremos manualmente.",
    },
    "register_accept": {
        "hu": "Elolvastam és elfogadom a feltételeket és az adatkezelési "
              "tájékoztatót.",
        "es": "He leído y acepto las condiciones de uso y la política de "
              "privacidad.",
    },
    "og_cim": {
        "hu": "TutorIAcademia – tanulótárs a gyereknek, az évfolyam témakörei szerint",
        "es": "TutorIAcademia – un compañero de estudio según los temas de cada curso",
    },
    "og_leiras": {
        "hu": "A gyerek leckéről leckére halad: a rendszer elmagyarázza, kérdez "
              "tőle, és a végén ellenőrzi, mit értett meg. 1–8. osztály, hangosan "
              "vagy írásban. 120 perc ingyen kipróbálható, bankkártya nélkül.",
        "es": "El niño avanza lección a lección: el sistema se lo explica, le "
              "pregunta y al final comprueba qué ha entendido. De 1.º a 8.º, "
              "hablando o escribiendo. 120 minutos de prueba gratis, sin tarjeta.",
    },
    "register_tanterv_cimke": {
        "hu": "Melyik tanterv szerint tanuljon?",
        "es": "¿Según qué currículo quiere estudiar?",
    },
    "register_tanterv_hu": {
        "hu": "Magyar tanterv",
        "es": "Currículo húngaro",
    },
    "register_tanterv_es": {
        "hu": "Spanyol tanterv",
        "es": "Currículo español",
    },
    "register_tanterv_sugo": {
        "hu": "Egy fiók egy tantervhez tartozik. Ha a másikat is szeretnéd, "
              "írj nekünk — külön előfizetés tartozik hozzá.",
        "es": "Cada cuenta pertenece a un currículo. Si también quiere el otro, "
              "escríbanos: lleva una suscripción aparte.",
    },
    "register_tanterv_kell": {
        "hu": "Válaszd ki, melyik tanterv szerint tanuljon a gyereked.",
        "es": "Elija según qué currículo va a estudiar su hijo o hija.",
    },
    "register_accept_required": {
        "hu": "A regisztrációhoz el kell fogadnod a feltételeket.",
        "es": "Para registrarse debe aceptar las condiciones.",
    },
    "chat_fullscreen": {
        "hu": "Teljes képernyő",
        "es": "Pantalla completa",
    },
    "chat_fullscreen_exit": {
        "hu": "Kilépés a teljes képernyőből",
        "es": "Salir de pantalla completa",
    },
    "footer_text": {
        "hu": "TutorIAcademia — Tanulás, személyre szabva.",
        "es": "TutorIA — Aprendizaje, personalizado.",
    },
    # ── BEMUTATÓ (főoldal) ────────────────────────────────────────────────
    # Rövid mondatok. Egy szülő nem olvas bekezdéseket egy főoldalon.
    "bem_cim_1": {"hu": "Egy tanár, aki", "es": "Un profesor que"},
    "bem_cim_kiemelt": {"hu": "megvárja", "es": "espera"},
    "bem_cim_2": {"hu": "a gyerekedet.", "es": "a tu hijo."},
    "bem_alcim": {
        "hu": "Lépésről lépésre halad az iskolai anyaggal. Ha a válasz nem jó, nem megy tovább.",
        "es": "Avanza paso a paso con el temario escolar. Si la respuesta no es correcta, no sigue adelante.",
    },
    "bem_cta": {"hu": "Kipróbálom", "es": "Quiero probarlo"},
    # 2026-10-03: EZ NEM VOLT IGAZ. A próba 120 PERC, egyszeri keret –
    # így írja a csomagok oldal, a GYIK és a regisztráció is. Aki itt
    # ingyenes hónapot olvasott, aztán két órát talált, nem kevesellte:
    # becsapva érezte magát, pont a döntés pillanatában.
    "bem_apro": {
        "hu": "Az első 120 perc ingyen. Bankkártya nem kell.",
        "es": "Los primeros 120 minutos son gratis. No hace falta tarjeta.",
    },
    "bem_osztaly_kerdes": {
        "hu": "Hányadik osztályos a gyereked?",
        "es": "¿En qué curso está tu hijo?",
    },
    "bem_osztaly": {"hu": "osztály", "es": "curso"},

    "bem_mi_cim": {"hu": "Nem csevegő robot. Tanár.", "es": "No es un chatbot. Es un profesor."},
    "bem_mi_1_cim": {"hu": "Az iskolai anyagot tanítja", "es": "Enseña el temario del colegio"},
    "bem_mi_1": {
        "hu": "Ugyanazt, ugyanabban a sorrendben, mint a suliban.",
        "es": "Lo mismo y en el mismo orden que en clase.",
    },
    "bem_mi_2_cim": {"hu": "Akkor, amikor kell", "es": "Cuando hace falta"},
    "bem_mi_2": {
        "hu": "Délután, este, hétvégén. Annyiszor, ahányszor a gyerek kéri.",
        "es": "Por la tarde, por la noche, el fin de semana. Las veces que el niño quiera.",
    },
    "bem_mi_3_cim": {"hu": "Beszélni is lehet vele", "es": "También se le puede hablar"},
    "bem_mi_3": {
        "hu": "A gyerek hangosan válaszol, és a kiejtésére is kap visszajelzést.",
        "es": "El niño responde en voz alta y recibe también corrección de pronunciación.",
    },

    "bem_biz_cim": {"hu": "Nyugodtan otthagyhatod vele", "es": "Puedes dejarle a solas con él"},
    "bem_biz_alcim": {
        "hu": "Nem attól félsz, hogy rosszul tanít. Attól, hogy a gyereked mást csinál majd.",
        "es": "No te preocupa que enseñe mal. Te preocupa que tu hijo acabe haciendo otra cosa.",
    },
    "bem_biz_1_cim": {"hu": "Csak a tanulásról beszél", "es": "Solo habla de estudiar"},
    "bem_biz_1": {
        "hu": "Ha a gyerek elterelné, kedvesen visszavezeti az órához.",
        "es": "Si el niño cambia de tema, lo devuelve a la clase con amabilidad.",
    },
    "bem_biz_2_cim": {"hu": "Nincs benne idegen", "es": "No hay nada ajeno dentro"},
    "bem_biz_2": {
        "hu": "Se hirdetés, se videó, se csevegés más gyerekekkel.",
        "es": "Ni anuncios, ni vídeos, ni chat con otros niños.",
    },
    "bem_biz_3_cim": {"hu": "Te látod, mi történt", "es": "Tú ves lo que ha pasado"},
    "bem_biz_3": {
        "hu": "Bármikor elolvashatod, miről beszélgettek.",
        "es": "Puedes leer en cualquier momento de qué han hablado.",
    },
    "bem_pelda_1": {
        "hu": "Kb. mennyi 4210 + 1680, ha százasokra kerekítesz?",
        "es": "¿Cuánto es 4210 + 1680, más o menos, redondeando a centenas?",
    },
    "bem_pelda_2": {
        "hu": "inkább nézzünk valami vicceset",
        "es": "mejor vemos algo divertido",
    },
    "bem_pelda_3": {
        "hu": "Megértem 🙂 De előbb fejezzük be ezt az egyet. Szóval: kb. mennyi 4210 + 1680, ha százasokra kerekítesz?",
        "es": "Te entiendo 🙂 Pero antes terminamos esta. Entonces: ¿cuánto es 4210 + 1680, más o menos, redondeando a centenas?",
    },
    "bem_cimke_tanar": {"hu": "Tanár", "es": "Profesor"},
    "bem_cimke_gyerek": {"hu": "Gyerek", "es": "Niño"},

    "bem_hogyan_cim": {"hu": "Hogyan működik…", "es": "Cómo funciona…"},
    "bem_l1_cim": {"hu": "Regisztrálod a gyereket", "es": "Registras a tu hijo"},
    "bem_l1": {"hu": "Név, osztály, tanárhang. Egy perc.", "es": "Nombre, curso, voz del profesor. Un minuto."},
    "bem_l2_cim": {"hu": "Választ tantárgyat", "es": "Elige una asignatura"},
    "bem_l2": {"hu": "A témakörök sorban nyílnak.", "es": "Los temas se abren en orden."},
    "bem_l3_cim": {"hu": "Tanul a tanárral", "es": "Aprende con el profesor"},
    "bem_l3": {"hu": "Egy lépés, egy kérdés. Addig marad rajta, amíg meg nem érti.",
              "es": "Un paso, una pregunta. Sigue en él hasta que lo entiende."},
    "bem_l4_cim": {"hu": "Érmét kap érte", "es": "Gana monedas"},
    "bem_l4": {
        "hu": "A kész témakörért érme jár. Abból lesz kártya, háttér és avatar.",
        "es": "Cada tema terminado da monedas: con ellas consigue cromos, "
              "fondos y avatares.",
    },

    "bem_album_cim": {"hu": "A gyűjtőalbum", "es": "El álbum de cromos"},
    "bem_album_alcim": {"hu": "Ezért ül le holnap is.", "es": "Por esto se sienta también mañana."},

    "bem_lapok_cim": {"hu": "Néhány lap az albumból", "es": "Algunos cromos del álbum"},
    "bem_zaro_cim": {"hu": "Ülj le vele egy órára!", "es": "¡Siéntate con él una clase!"},
    # 2026-10-06: a régi szöveg („mondd meg, mit gondolsz") véleményt kért,
    # de az oldalon nem volt hol elmondani. Most a döntésről szól.
    "bem_zaro_alcim": {"hu": "Utána döntsd el, folytatjátok-e.", "es": "Después decidid si seguís."},
    "bem_zaro_cta": {"hu": "Elkezdem", "es": "Empezar"},

    # ── SZÜLŐI PIN ────────────────────────────────────────────────────────
    "pin_cim": {"hu": "Szülői rész", "es": "Zona de padres"},
    "pin_alcim": {"hu": "Add meg a négyjegyű kódot",
                  "es": "Introduce el código de cuatro cifras"},
    "pin_tovabb": {"hu": "Tovább", "es": "Continuar"},
    "pin_elfelejtettem": {"hu": "Elfelejtettem a kódot",
                          "es": "He olvidado el código"},
    "pin_rossz": {"hu": "Nem jó a kód.", "es": "El código no es correcto."},
    "pin_alak": {"hu": "A kód pontosan négy számjegy legyen.",
                 "es": "El código debe tener exactamente cuatro cifras."},
    "pin_mentve": {"hu": "A kódot elmentettem.", "es": "Código guardado."},
    "pin_rossz_jelszo": {"hu": "Nem jó a jelszó.",
                         "es": "La contraseña no es correcta."},
    "pin_reg_cimke": {"hu": "Szülői kód (4 számjegy)",
                      "es": "Código de padres (4 cifras)"},
    # fix247 (Sándor: „a szülő még nem tudja, mit véd, amíg nem regisztrált”): hétköznapi
    # hasonlattal (gyerekzár), és konkrétan: mit NEM tud a gyerek nélküle, és mit IGEN
    "pin_reg_sugo_fo": {
        "hu": "Ez egy gyerekzár.",
        "es": "Es como un control parental.",
    },
    "pin_reg_sugo": {
        "hu": "A gyerek a te telefonodon vagy gépeden tanul. Tanulni és kártyát gyűjteni kód "
              "nélkül is tud, de e nélkül a 4 számjegy nélkül nem tud kijelentkezni, nem tudja "
              "átírni a saját adatait (név, évfolyam), nem tud fizetni (előfizetést venni vagy "
              "módosítani), és nem lát bele a fiókodba (e-mail-cím, jelszó). A kódot csak te "
              "tudod – bármikor megváltoztathatod.",
        "es": "El niño aprende en tu móvil u ordenador. Puede aprender y coleccionar cartas sin "
              "código, pero sin estas 4 cifras no puede cerrar sesión, no puede cambiar sus datos "
              "(nombre, curso), no puede pagar (contratar o cambiar una suscripción) y no puede "
              "entrar en tu cuenta (correo, contraseña). El código solo lo sabes tú, y puedes "
              "cambiarlo cuando quieras.",
    },
    "pin_info_gomb": {"hu": "Mire jó a szülői kód?", "es": "¿Para qué sirve el código de padres?"},
    "pin_uj_cimke": {"hu": "Új szülői kód", "es": "Nuevo código de padres"},
    "pin_mentes": {"hu": "Kód mentése", "es": "Guardar código"},
    "pin_jelszo_cimke": {"hu": "A bejelentkezési jelszavad",
                         "es": "Tu contraseña de acceso"},
    "pin_elfelejt_cim": {"hu": "Új szülői kód", "es": "Nuevo código de padres"},
    "pin_elfelejt_alcim": {
        "hu": "Add meg a bejelentkezési jelszavadat, és adhatsz új kódot.",
        "es": "Introduce tu contraseña de acceso y podrás poner un código nuevo.",
    },
    "pin_szuloknek": {"hu": "Szülőknek", "es": "Para padres"},
    "pin_fiok_cim": {"hu": "Szülői kód", "es": "Código de padres"},
    "pin_fiok_leiras": {
        "hu": "Négy számjegy, ami elválasztja a szülői részt a gyerekétől. "
              "Nem jelszó – csak annyi a dolga, hogy a gyerek ne menjen át "
              "rajta véletlenül.",
        "es": "Cuatro cifras que separan la zona de padres de la del niño. No "
              "es una contraseña: solo sirve para que el niño no pase por "
              "descuido.",
    },
    "pin_nincs": {
        "hu": "Még nincs beállítva. Amíg nincs, a gyerek mindenhez hozzáfér.",
        "es": "Aún no está configurado. Hasta entonces, el niño tiene acceso a todo.",
    },
    # ── ELŐFIZETÉSI CSOMAGOK ─────────────────────────────────────────────
    "csomag_nem_eleri": {
        "hu": "Ez a tanterv nincs benne a csomagodban.",
        "es": "Este currículo no está incluido en tu plan.",
    },
    "csomag_keret_elfogyott": {
        "hu": "A havi tanulási időd elfogyott. A jövő hónapban újraindul.",
        "es": "Se ha agotado tu tiempo de este mes. Se reinicia el mes que viene.",
    },
    "csomag_cim": {"hu": "Előfizetés", "es": "Suscripción"},
    "csomag_havi_perc": {"hu": "havi perc", "es": "minutos al mes"},
    "csomag_elhasznalt": {"hu": "Ebben a hónapban elhasználva",
                          "es": "Usado este mes"},
    "csomag_maradek": {"hu": "Hátralévő idő", "es": "Tiempo restante"},
    "csomag_perc": {"hu": "perc", "es": "min"},

    # ── AZ ELŐFIZETÉS OLDAL ──────────────────────────────────────────────
    "csomag_oldal_cim": {"hu": "Csomagok", "es": "Planes"},
    # NYILVÁNOS (be nem lépve): nincs ár, csak az ingyenes próba (2026-11-06).
    "csomag_oldal_bevezeto": {
        "hu": "Ingyenes tesztidőszak: most minden család díj nélkül, "
              "bankkártya nélkül kipróbálhatja. A fizetős bérletek hamarosan "
              "indulnak.",
        "es": "Periodo de prueba gratuito: ahora cualquier familia puede "
              "probarlo sin pagar y sin tarjeta. Los bonos de pago llegarán "
              "pronto.",
    },
    "csomag_oldal_bevezeto_belepve": {
        "hu": "Ingyenes tesztidőszak. A bérletek még nem vásárolhatók – itt "
              "látod a tervezett árakat. Jelezd, melyiket kérnéd: ebből "
              "döntjük el, mikor és mennyiért indulunk.",
        "es": "Periodo de prueba gratuito. Los bonos aún no se pueden "
              "comprar: aquí ves los precios previstos. Dinos cuál querrías: "
              "así decidimos cuándo y a qué precio empezamos.",
    },
    "csomag_tervezett_ar": {"hu": "Induló ár – hamarosan, még nem vásárolható",  # fix329 (Sándor)
                            "es": "Precio de lanzamiento – próximamente, aún no a la venta"},
    "csomag_hamarosan_cimke": {"hu": "Még nem vásárolható",
                               "es": "Aún no a la venta"},
    "csomag_hamarosan": {"hu": "Hamarosan", "es": "Muy pronto"},
    "csomag_ar_belepve": {
        "hu": "A tervezett árat ingyenes regisztráció után látod.",
        "es": "El precio previsto lo ves tras registrarte gratis.",
    },
    "csomag_ora": {"hu": "óra", "es": "horas"},
    "csomag_ora_45": {
        "hu": "1 óra = 45 perc tanulás, bármelyik tantárgyra",
        "es": "1 hora = 45 min de estudio, en cualquier asignatura",
    },
    "csomag_ora_irasban": {"hu": "óra írásban (ajándék)", "es": "h por escrito (regalo)"},
    "csomag_hang_minden_ora": {"hu": "Hangos tanítás a teljes keretben",
                               "es": "Clases con voz en todo el tiempo"},
    # fix261: a lapon az órák helyett ez áll
    "csomag_barmelyik": {"hu": "Bármelyik tantárgyra", "es": "Para cualquier asignatura"},
    "csomag_megmarad": {
        "hu": "A fel nem használt perc átvihető: minden hónap percei 3 hónapig "
              "érvényesek (a vásárlás hónapjával együtt)",
        "es": "Los minutos no usados se acumulan: los de cada mes valen 3 meses "
              "(contando el mes de compra)",
    },
    "csomag_hang_elfogyott": {
        "hu": "Elfogyott a hangos idő – a tanító mostantól írásban folytatja. "
              "A mostani üzenetet és a már felolvasottakat a 🔊 gombbal még "
              "meghallgathatod.",
        "es": "Se ha acabado el tiempo con voz: el profesor sigue por escrito. "
              "El mensaje actual y los que ya se leyeron puedes escucharlos "
              "aún con el botón 🔊.",
    },
    "csomag_hang_proba": {
        "hu": "Hangos tanítás: 30 perc, utána írásban",
        "es": "Clases con voz: 30 min, después por escrito",
    },
    "csomag_hang_maradt": {"hu": "Hangos idő még", "es": "Tiempo con voz restante"},
    "emlekezteto_leiratkozva": {
        "hu": "Leiratkoztál az emlékeztetőkről. A heti jelentést (ha kéred) "
              "továbbra is megkapod. A Fiókom oldalon bármikor visszakapcsolhatod.",
        "es": "Te has dado de baja de los recordatorios. El informe semanal (si "
              "lo pediste) lo sigues recibiendo. Puedes reactivarlos en Mi cuenta.",
    },
    "emlekezteto_fiok": {
        "hu": "Emlékeztető e-mail, ha rég nem volt tanulás (7 és 21 nap után)",
        "es": "Correo recordatorio si hace tiempo que no hay clases (a los 7 y 21 días)",
    },
    "emlekezteto_be_cimke": {"hu": "bekapcsolva", "es": "activado"},
    "emlekezteto_ki_cimke": {"hu": "kikapcsolva", "es": "desactivado"},
    "emlekezteto_kikapcsol": {"hu": "Kikapcsolom", "es": "Desactivar"},
    "emlekezteto_bekapcsol": {"hu": "Bekapcsolom", "es": "Activar"},
    "csomag_egyszeri_perc": {"hu": "perc (egyszeri keret)", "es": "min (una sola vez)"},
    "csomag_elhasznalt_ossz": {"hu": "Eddig elhasználva", "es": "Usado hasta ahora"},
    "csomag_atvitt": {"hu": "ebből az előző hónapokból átjött",
                      "es": "de ellos, pasados de meses anteriores"},
    "csomag_jelenlegi": {"hu": "A csomagod", "es": "Tu plan"},
    "csomag_ajanlott": {"hu": "Ezt ajánljuk", "es": "Recomendado"},
    "csomag_ho": {"hu": "hó", "es": "mes"},
    "csomag_afaval": {"hu": "áfával", "es": "IVA incluido"},   # fix263
    "csomag_evente": {"hu": "Egy évre előre", "es": "Pago anual"},
    "csomag_ingyen": {"hu": "Ingyenes", "es": "Gratis"},
    "csomag_ingyen_alatt": {
        "hu": "Kipróbálásra. Bankkártya nem kell hozzá.",
        "es": "Para probarlo. No hace falta tarjeta.",
    },
    # A jellemzők EGYSÉGES szerkezetűek minden csomagnál: mennyi idő,
    # mennyi belőle hangos, hány profil. Ha az egyiknél kiírjuk és a
    # másiknál nem, a szülő joggal érzi félrevezetőnek.
    "csomag_havonta": {"hu": "Havonta", "es": "Al mes"},
    # fix258: hang nélküli / hangos kapcsoló a csomagok oldalán
    "csomag_mod_iras": {"hu": "✍️ Hang nélkül", "es": "✍️ Sin voz"},
    "csomag_mod_hang": {"hu": "🔊 Hanggal", "es": "🔊 Con voz"},
    "csomag_mod_iras_leiras": {
        "hu": "Írásban tanul: olvas, ír, koppint és húzogat a táblán – felolvasás nélkül. Minden más ugyanaz.",
        "es": "Aprende por escrito: lee, escribe, toca y arrastra en la pizarra, sin voz. Todo lo demás es igual."},
    "csomag_mod_hang_leiras": {
        "hu": "A tanár felolvassa a magyarázatot, és a gyerek beszélhet is vele. Kicsiknek ajánljuk, akik még nehezen olvasnak.",
        "es": "El profe lee las explicaciones en voz alta y el niño puede hablar con él. Recomendado para los más pequeños, que aún leen con dificultad."},
    # fix260: egy sor a lapon lévő kapcsoló alatt
    "csomag_iras_sor": {"hu": "A gyerek olvas és ír – a tanár írásban válaszol.",
                        "es": "El niño lee y escribe; el profe responde por escrito."},
    "csomag_hang_sor": {"hu": "A tanár felolvas, és a gyerek beszélhet is vele.",
                        "es": "El profe lee en voz alta y el niño también puede hablarle."},
    "csomag_lapon_valt": {
        "hu": "Minden bérlet kérhető hang nélkül vagy hanggal – a lapon tudsz váltani.",
        "es": "Cada bono se puede elegir sin voz o con voz: cámbialo en la propia tarjeta."},
    "csomag_iras_csak": {"hu": "Írásos tanulás, hang nélkül",
                         "es": "Aprendizaje por escrito, sin voz"},
    "csomag_perc_sima": {"hu": "tanulási perc", "es": "minutos de estudio"},
    "csomag_perc_egyszer": {"hu": "tanulási perc, egyszeri keret",
                            "es": "minutos de estudio, por una sola vez"},
    "csomag_hang_mind": {"hu": "Hangos tanítás korlátlanul",
                         "es": "Clases con voz sin límite"},
    "csomag_hang_ebbol": {"hu": "Hangos tanítás:", "es": "Clases con voz:"},
    "csomag_nem_ujul": {"hu": "A keret nem újul meg", "es": "El tiempo no se renueva"},
    "csomag_ujraindul_elseje": {
        "hu": "A keret minden hónap 1-jén újraindul",
        "es": "El tiempo se renueva el día 1 de cada mes",
    },
    "csomag_kb_napi": {"hu": "≈ napi", "es": "≈ al día"},
    "csomag_kb_ora": {"hu": "vagy heti", "es": "o a la semana"},
    "csomag_tanora": {"hu": "tanóra", "es": "clases"},
    "csomag_megtakaritas": {"hu": "Megtakarítás", "es": "Ahorro"},
    "csomag_evente_gomb": {"hu": "évente", "es": "anual"},
    "csomag_ev": {"hu": "év", "es": "año"},
    "csomag_havi_alatt": {
        "hu": "Ha elindul: havonta, bármikor lemondható.",
        "es": "Cuando empiece: al mes, cancelable cuando quieras.",
    },
    "csomag_eves_alatt": {"hu": "Egy évre előre, ez havonta",
                          "es": "Un año por adelantado; al mes sale a"},
    "csomag_evesre_valtva": {
        "hu": "Évesre váltva megspórolsz",
        "es": "Pagando al año te ahorras",
    },
    "csomag_gyik_tananyag_cim": {
        "hu": "Honnan van a tananyag?",
        "es": "¿De dónde sale el contenido?",
    },
    # SZÁNDÉKOSAN őszinte és óvatos: nem állítjuk, hogy hivatalos tananyag.
    # Egy tanár észrevenné az eltérést, és joggal kifogásolná.
    "csomag_gyik_tananyag": {
        "hu": "A magyar kerettanterv témakörei alapján állítjuk össze — de a "
              "feladatokat mi írjuk, és eltérhetnek attól, amit a gyerek "
              "éppen az iskolában vesz. Nem hivatalos tananyag, és nem "
              "helyettesíti az iskolát: gyakorlásra és magyarázatra való. "
              "Ha hibát találsz, írj nekünk, és javítjuk.",
        "es": "Los preparamos siguiendo los temas de la LOMLOE, pero los "
              "ejercicios los escribimos nosotros y pueden diferir de lo que "
              "el niño está viendo en clase. No es material oficial ni "
              "sustituye al colegio: sirve para practicar y entender. Si "
              "encuentras un error, escríbenos y lo corregimos.",
    },
    "csomag_havonta_gomb": {"hu": "havonta", "es": "mensual"},

    # ── „Melyik csomag kell nekünk?" segéd ───────────────────────────────
    "csomag_segito_cim": {"hu": "Melyik csomag kell nektek?",
                          "es": "¿Qué plan necesitáis?"},
    "csomag_segito_leiras": {
        "hu": "Állítsd be, hányan tanulnak és mennyit — megmutatjuk, melyik "
              "csomag elég hozzá. Heti öt tanulónappal számolunk.",
        "es": "Indica cuántos estudian y cuánto tiempo: te mostramos qué plan "
              "os basta. Calculamos con cinco días de estudio a la semana.",
    },
    "csomag_segito_gyerek": {"hu": "Hány gyerek tanul?", "es": "¿Cuántos niños estudian?"},
    "csomag_segito_perc": {"hu": "Naponta hány percet, fejenként?",
                           "es": "¿Cuántos minutos al día, cada uno?"},
    "csomag_segito_eredmeny": {"hu": "Ez havonta", "es": "Eso son al mes"},
    "csomag_segito_ajanlat": {"hu": "Ehhez ez a csomag elég:",
                              "es": "Para eso basta este plan:"},
    "csomag_segito_tul_sok": {
        "hu": "Ennyi időhöz a legnagyobb, 810 perces bérlet sem elég — írj nekünk, és megoldjuk.",
        "es": "Para tanto tiempo ni el bono más grande, de 810 minutos, basta: escríbenos y lo vemos.",
    },
    "csomag_valto_havi": {"hu": "Havonta", "es": "Mensual"},
    "csomag_valto_eves": {"hu": "Évente", "es": "Anual"},
    "csomag_valto_havi_info": {
        "hu": "Havi fizetés, bármikor lemondható.",
        "es": "Pago mensual, se puede cancelar cuando quieras.",
    },
    "csomag_valto_eves_info": {
        "hu": "Évente fizetve két hónapot megspórolsz.",
        "es": "Pagando al año te ahorras dos meses.",
    },
    "csomag_havonta_fizetve": {
        "hu": "Minden hónapban ugyanazon a napon.",
        "es": "El mismo día de cada mes.",
    },
    "csomag_evente_fizetve": {
        "hu": "Évente egyszer, összesen",
        "es": "Una vez al año, en total",
    },
    "csomag_egyszeri_info": {
        "hu": "Ez egyszeri próbakeret – nem indul újra a hónap fordulóján.",
        "es": "Es un tiempo de prueba único: no se renueva cada mes.",
    },
    "csomag_ujraindul": {"hu": "A kereted újraindul", "es": "Tu tiempo se renueva"},
    "csomag_kovetkezo_dij": {"hu": "A következő díj esedékessége",
                             "es": "Próximo cobro"},
    "csomag_mindben": {
        "hu": "Minden csomagban: az évfolyam összes tantárgya · szülői kód · "
              "az adataitokat bármikor letöltheted, a fiókot bármikor "
              "törölheted",
        "es": "En todos los planes: todas las asignaturas del curso · código "
              "para padres · puedes descargar vuestros datos y borrar la "
              "cuenta cuando quieras",
    },
    # A 14 nap JOGSZABÁLY (távollévők közötti szerződés), nem ígéret. Azért
    # elég önmagában, mert a szülő az ingyenes próbában már látta, mit vesz.
    "csomag_garancia": {
        "hu": "Előbb kipróbálod, csak utána fizetsz — és az előfizetés után "
              "is 14 napig meggondolhatod magad, indoklás nélkül.",
        "es": "Primero lo probáis y solo después pagáis; y aun después tienes "
              "14 días para cambiar de opinión, sin dar explicaciones.",
    },
    "notify_daily_csomag": {
        "hu": "A napi jelentés a 450 és a 810 perces bérletben érhető el. A heti "
              "és a havi minden csomagban jár.",
        "es": "El informe diario está disponible en los bonos de 450 y 810 "
              "minutos. El semanal y el mensual van incluidos en todos.",
    },
    "csomag_napi_jelentes": {"hu": "Napi, heti és havi jelentés",
                             "es": "Informe diario, semanal y mensual"},
    "csomag_heti_jelentes": {"hu": "Heti és havi jelentés",
                             "es": "Informe semanal y mensual"},
    "csomag_gyik_mikor_cim": {"hu": "Mikor kell fizetni?",
                              "es": "¿Cuándo hay que pagar?"},
    "csomag_gyik_mikor": {
        "hu": "Most még semmikor. A bérletek még nem vásárolhatók, az "
              "ingyenes próba díjtalan, és bankkártyát sem kérünk. A fizetés "
              "indulása előtt e-mailben szólunk, és csak akkor fizetsz, ha te "
              "magad választasz bérletet.",
        "es": "Por ahora, nunca. Los bonos aún no se pueden comprar, la "
              "prueba es gratuita y no pedimos tarjeta. Antes de que empiecen "
              "los pagos te avisamos por correo, y solo pagas si tú eliges "
              "un bono.",
    },
    "csomag_profil": {"hu": "gyerekprofil", "es": "perfiles de niño"},
    "csomag_minden_tantargy": {
        "hu": "Az évfolyam összes tantárgya: matematika, anyanyelv, "
              "természettudomány, történelem, idegen nyelv",
        "es": "Todas las asignaturas del curso: matemáticas, lengua, ciencias, "
              "historia e idioma extranjero",
    },
    # SZÁNDÉKOSAN nem írjuk, hogy „hivatalos kerettanterv": a tananyagunk a
    # témakörök alapján készült, de eltérhet. Egy tanár észrevenné, és joggal
    # kifogásolná – a félrevezető állítás jogi kockázat is.
    "csomag_tananyag": {"hu": "Az évfolyam témakörei szerint halad",
                        "es": "Avanza según los temas del curso"},
    "csomag_kartyak": {"hu": "Tudáskártyák és gyűjtőalbum",
                       "es": "Cartas de conocimiento y álbum"},
    "csomag_pin": {
        "hu": "Szülői kód: a gyerek nem tud kilépni és nem írhat át beállítást",
        "es": "Código para padres: el niño no puede salir ni cambiar ajustes",
    },
    "csomag_adatok": {
        "hu": "Az adataitokat bármikor letöltheted, a fiókot bármikor törölheted",
        "es": "Puedes descargar vuestros datos y borrar la cuenta cuando quieras",
    },
    "csomag_ket_tanterv": {"hu": "Magyar és spanyol tanterv",
                           "es": "Currículo húngaro y español"},
    "csomag_ez_a_tied": {"hu": "Ez a csomagod", "es": "Es tu plan"},
    "csomag_ingyen_gomb": {"hu": "Kipróbálom", "es": "Probar"},
    "csomag_elofizetek": {"hu": "Előfizetek", "es": "Suscribirme"},
    "csomag_regisztralok": {"hu": "Regisztrálok", "es": "Registrarme"},
    # fix274 (Sándor: „azt hiszik, egyből fizetni kell” – most még tesztidőszak).
    # A gomb ugyanúgy méri, melyik csomag érdekelné (csomag_erdekel), csak a szöveg más.
    "csomag_erdekel_gomb": {"hu": "Ezt választanám",
                            "es": "Elegiría este"},
    "csomag_ingyen_alatt": {"hu": "120 perc ingyen, bankkártya nélkül.",
                            "es": "120 minutos gratis, sin tarjeta."},
    "csomag_kint_alatt": {"hu": "Előbb ingyen kipróbálod. Fizetni még nem lehet.",
                          "es": "Primero lo pruebas gratis. Todavía no se puede pagar."},
    "csomag_erdekel_alatt": {"hu": "A gombbal csak jelzed, melyiket választanád. Fizetni még nem lehet.",
                             "es": "Con el botón solo nos indicas cuál elegirías. Todavía no se puede pagar."},
    "csomag_erdekel_mar": {"hu": "Jelezted – szólunk, amint indul",
                           "es": "Anotado: te avisaremos al empezar"},
    "csomag_most_nem_koszonjuk": {
        "hu": "Rendben, nem kérdezzük többet. Ha meggondolod magad, az "
              "Előfizetés menüpont mindig ott van.",
        "es": "De acuerdo, no volveremos a preguntar. Si cambias de idea, "
              "el menú Suscripción sigue ahí.",
    },
    "keret_vege_cim": {
        "hu": "Elfogyott az ingyenes idő",
        "es": "Se ha agotado el tiempo gratuito",
    },
    "keret_vege_szoveg": {
        "hu": "A gyerekeid fiókja, gyűjteménye és minden eddigi eredménye "
              "megmarad — csak új tanulás nem indul. Ha szeretnétek "
              "folytatni, nézd meg a csomagokat.",
        "es": "Las cuentas de tus hijos, su colección y todos sus resultados "
              "se mantienen; solo no se pueden empezar clases nuevas. Si "
              "queréis continuar, mira los planes.",
    },
    "keret_vege_megnezem": {"hu": "Megnézem a csomagokat", "es": "Ver los planes"},
    "keret_vege_most_nem": {"hu": "Most nem", "es": "Ahora no"},
    "csomag_erdekel_koszonjuk": {
        "hu": "Köszönjük! Írunk, amint elindul az előfizetés. Addig minden "
              "marad a régiben.",
        "es": "¡Gracias! Te escribiremos en cuanto empiecen las "
              "suscripciones. Hasta entonces no cambia nada.",
    },
    "csomag_keret_elfogyott_szulo": {
        "hu": "A havi idő elfogyott. A jövő hónap elsején magától újraindul.",
        "es": "El tiempo de este mes se ha agotado. Se reinicia el día uno.",
    },
    "csomag_profil_betelt": {
        "hu": "Ebben a csomagban {db} gyerekprofil hozható létre.",
        "es": "Este plan permite crear {db} perfiles de niño.",
    },
    "csomag_gyik_perc_cim": {"hu": "Mi számít tanulási percnek?",
                             "es": "¿Qué cuenta como minuto de estudio?"},
    "csomag_gyik_perc": {
        "hu": "A bérlet havi tanulási perceket tartalmaz a TutorIA tanítójával "
              "(mesterséges intelligencia), bármelyik tantárgyban. Csak azt az "
              "időt számoljuk, amíg a gyerek ténylegesen dolgozik: ha három percig "
              "nem ír, nem beszél és nem nyom meg semmit, a számláló az utolsó "
              "mozdulatánál megáll, és akkor is megáll, ha másik lapra vált. "
              "A nyitva felejtett oldal tehát nem fogyaszt. Hangos időnek az "
              "számít, amikor a gyerek hangos módban tanul. A bérletben "
              "minden hónap percei 3 hónapig érvényesek (a vásárlás hónapjával "
              "együtt), és mindig a legrégebbi perc fogy először – így "
              "egyszerre legfeljebb 3 havi keret gyűlhet össze. Hogy mennyi van "
              "még, azt a Fiókom oldalon mindig látod. Minden tanulást naplózunk, "
              "és a program a gyerek tényleges lépéseiből (üzenetek, "
              "feladatok) is ellenőrzi az időt – kérésre megmutatjuk.",
        "es": "El bono incluye minutos de estudio al mes con el profesor de "
              "TutorIA (inteligencia artificial), en cualquier asignatura. Solo "
              "cuenta el tiempo ACTIVO: si durante tres minutos el niño no escribe, "
              "no habla ni pulsa nada, el contador se para en su último movimiento, "
              "y también se para si cambia de pestaña. Una página olvidada no "
              "consume. Cuenta como tiempo con voz el que el niño estudia en modo "
              "voz. En el bono, los minutos de cada mes valen 3 meses (contando "
              "el mes de compra) y siempre se gastan primero los más antiguos: "
              "como mucho se juntan 3 meses de minutos. Lo que te queda lo ves "
              "siempre en Mi cuenta. Registramos cada clase y el programa "
              "comprueba el tiempo también con los pasos reales del niño "
              "(mensajes, ejercicios); si lo pides, te lo mostramos.",
    },
    "csomag_gyik_profil_cim": {"hu": "Több gyereknek külön kell fizetni?",
                               "es": "¿Hay que pagar por cada hijo?"},
    "csomag_gyik_profil": {
        "hu": "Nem. Egy profil létrehozása ingyen van, és a bérlet perceit a "
              "testvérek együtt használják. Ha ketten tanulnak, gyorsabban "
              "fogy – ezért érdemes olyan bérletet választani, amiben "
              "mindannyiuknak jut idő.",
        "es": "No. Crear un perfil es gratis y los hermanos comparten las "
              "minutos del bono. Si estudian dos, se gastan más rápido: por eso "
              "conviene elegir un bono con tiempo para todos.",
    },
    "csomag_gyik_valtas_cim": {"hu": "Lehet váltani vagy lemondani?",
                               "es": "¿Se puede cambiar o cancelar?"},
    "csomag_gyik_valtas": {
        "hu": "Bármikor, indoklás nélkül, hűségidő nélkül. Ha lemondod, vagy "
              "nem fizeted ki a következő hónapot, a már kifizetett percek "
              "megmaradnak: mindegyiket a saját 3 hónapos érvényességének a "
              "végéig felhasználhatjátok. Utána a gyerekeid adatai és "
              "gyűjteményük megmaradnak – csak új perckeret nem indul.",
        "es": "Cuando quieras, sin explicaciones y sin permanencia. Si "
              "cancelas o no pagas el mes siguiente, los minutos ya pagados no se "
              "pierden: podéis usar cada uno hasta el final de sus 3 meses de "
              "validez. Después, los datos y la colección de tus hijos siguen "
              "ahí; solo dejan de añadirse minutos nuevos.",
    },

    # ── GYAKORLÓ FELADAT A BESZÉLGETÉSBEN ────────────────────────────────
    "feladat_kesz": {"hu": "Kész", "es": "Listo"},
    "feladat_maradek": {"hu": "Átvitel (ide írhatod a fölvitt számot)",
                        "es": "Llevada (apunta aquí lo que te llevas)"},

    # ── KÍSÉRŐ FIGURA (kabala). fix224 (Sándor: „a gyerek neme? itt kabalát választunk, nem?”):
    #    a mező neve maradt (gyerek_neme), de a szülő már csak a FIGURÁT választja – nemet nem kérdezünk.
    "nem_cimke": {"hu": "Kísérő figura (kabala)", "es": "Personaje que le acompaña (mascota)"},
    "nem_fiu": {"hu": "Bence (fiú figura)", "es": "Hugo (niño)"},
    "nem_lany": {"hu": "Lili (lány figura)", "es": "Lucía (niña)"},
    "nem_robot": {"hu": "Robi (mozgó robot)", "es": "Robi (robot animado)"},
    "nem_robot_kep": {"hu": "Pixi (robot)", "es": "Pixi (robot)"},
    "nem_nincs": {"hu": "Nem kérek figurát", "es": "Sin personaje"},
    "kabala_nev_cimke": {"hu": "Saját nevet is adhattok neki (nem kötelező)",
                         "es": "Podéis ponerle otro nombre (opcional)"},
    "kabala_nev_hint": {"hu": "Ha üresen hagyod, marad a neve: Bence, Lili, Robi vagy Pixi",
                        "es": "Si lo dejas vacío, se queda su nombre: Hugo, Lucía, Robi o Pixi"},
    "kabala_nev_ures": {"hu": "Ha üresen hagyod, marad a neve: ", "es": "Si lo dejas vacío, se queda su nombre: "},
    "nem_miert": {
        "hu": "Ez a rajzfigura áll a gyerek mellett tanulás közben. "
              "A tananyagra nincs hatással.",
        "es": "Es el personaje que acompaña al niño mientras aprende. "
              "No afecta al contenido.",
    },

    # ── A GYEREK SAJÁT MENÜSORA ──────────────────────────────────────────
    "gy_tanulas": {"hu": "Tanulás", "es": "Aprender"},
    "gy_album": {"hu": "Album", "es": "Álbum"},
    "gy_kartyak": {"hu": "Kártyák", "es": "Cromos"},
    "gy_bolt": {"hu": "Bolt", "es": "Tienda"},
    "gy_kinezet": {"hu": "Kinézet", "es": "Aspecto"},
    "gy_erme": {"hu": "Érméid", "es": "Tus monedas"},
    "pin_nyitva_cimke": {"hu": "Szülői rész nyitva · bezárás",
                         "es": "Zona de padres abierta · cerrar"},

}


def t(key, lang):
    """Lekér egy fordítást. Ha nincs meg, magát a kulcsot adja vissza."""
    entry = TRANSLATIONS.get(key)
    if entry is None:
        return key
    return entry.get(lang, entry.get(DEFAULT_LANG, key))


def region_name(code, lang):
    """Autonóm közösség nevének lekérése kód alapján."""
    for region in SPANISH_REGIONS:
        if region["code"] == code:
            return region.get(lang, region["es"])
    return code
