import json, subprocess, sys, shutil
# járás filmszerűen: 8 fázis oldalról és elölről
def L(f, k, vr, y=1.0, r=3.4, n=8):
    o = []
    for i in range(n): o.append([[{"fajta": f, "klip": k, "t": i / n, "vr": vr, "ry": 1.5708, "felso": "#4f86c6"}], [24, .3, 1.15, r * 1.25, 0, .92 if f in ('ferfi', 'no', 'szoknyas') else .70, 0]])
    return o
S = [('ferfi', 'jar', 0), ('ferfi', 'jar', .8), ('szoknyas', 'jar', 0), ('fiu', 'jar', 0)]
A = sum((L(*x) for x in S), []); subprocess.run(['python3', 'ember_kep.py', sys.argv[1], '230', '330', '8', json.dumps(A)])
