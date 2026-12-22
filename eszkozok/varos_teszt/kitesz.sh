O=/mnt/user-data/outputs/TutorIA; mkdir -p $O/static/varos/uj $O/templates $O/eszkozok/varos_teszt
cd /tmp/sz && python3 statikus.py >/dev/null && cp varos_uj.html $O/templates/varos_uj.html
for f in varos3d ember ember_adat modell modell_adat auto_adat repulo_adat jatek jatek_adat akciok belso belso_butor belso_termek epulet epulet2 szepseg autok elet bevezeto forgalom utgraf terv_adat felulet_adat; do cp web/uj/$f.js $O/static/varos/uj/$f.js; done; cp web/uj/varos3d.html $O/static/varos/uj/
cp modell/ember_modell.py modell/allat_modell.py modell/auto_modell.py modell/repulo_modell.py felulet.py terv.json meret.json sofor_test.js sim_test.js ped_test.js atmegy.js test.js graf_export.js $O/eszkozok/varos_teszt/ 2>/dev/null
for f in $O/static/varos/uj/*.js; do node --check $f || echo "HIBÁS $f"; done; ls -la $O/static/varos/uj | awk '{s+=$5} END {print "összesen KB", s/1024}'
