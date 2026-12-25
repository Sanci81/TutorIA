# Ellenőrző környezet (Claude-nak, a felhő-munkaterülethez) – 2026-12-03

Az `eszkozok/kepes_ellenor.py` és az `eszkozok/viselkedes_ellenor.py` egy HELYI tesztszervert használ
(a felhőben, nem a Railway-en). Új beszélgetésben ezt így kell újraépíteni:

1. A projekt másolata: `/tmp/claude-0/run/` (app.py, database.py, templates/, static/, a kerettanterv-mappák stb.).
   A `static/bemutato/*.png` képek is kellenek (különben a belépés/regisztráció képe eltér).
2. `t2.db` → `/tmp/claude-0/run/t2.db` (csak kitalált tesztcsaládok, @pelda.hu / @pelda.es címek).
3. `ck.txt`, `ck4.txt` → `/tmp/claude-0/f292/` (helyi munkamenet-sütik, SECRET_KEY="x"; HU szülő 12 / gyerek 5, ES szülő 1 / gyerek 4).
4. `run_srv2.py` (HU, 5055, admin), `run_srv3.py` (ES, 5056, admin), `run_srv5.py` (HU, 5057, NEM admin),
   `run_srv6.py` (ES, 5058, NEM admin) → `/tmp/claude-0/`. Indítás: `python3 /tmp/claude-0/run_srv2.py &` stb.
   Hívásonként újraindulhatnak: `(curl -s -o /dev/null localhost:5055/ || (python3 /tmp/claude-0/run_srv2.py >srv2.log 2>&1 &))`.
   Sablonváltozás után: `pkill -f run_srv` és újraindítás (a Flask gyorsítótáraz).
5. Az ellenőrzők → `/tmp/claude-0/reg/reg.py` és `reg2.py` néven.
6. Az ALAPKÉPEK nincsenek mentve: az első futás `python3 reg.py alap` legyen a Sándor által JÓNAK látott állapotból,
   utána minden feltöltés előtt: `python3 reg.py nez` ÉS `python3 reg2.py`.

Szabály (TEENDOK): minden feltöltés előtt mindkét ellenőrző; „ami működik, ahhoz ne nyúljunk”;
új funkció lehetőleg kapcsolóval, előbb csak a próbán; a hanghoz csak Sándor OK-jával.
