import json, subprocess, sys
F = [("ferfi", "#5d3a20", 1.60, "#f0c6a0", '#4f86c6'), ("no", "#5d3a20", 1.545, "#f0c6a0", '#e2725b'), ("szoknyas", "#d4d0c8", 1.545, "#f0c6a0", '#9b72b0'), ("fiu", "#5d3a20", 1.19, "#f0c6a0", '#e85048'), ("lany", "#c99a4a", 1.19, "#f3cfb0", '#5aa7d8')]
A = []
for x, z in ((.0, 1.02), (.62, .80)):
    for f, h, y, b, fe in F: gy = f in ('fiu', 'lany'); k = .82 if gy else 1; A.append([[{"fajta": f, "klip": "all", "haj": h, "bor": b, "felso": fe, "nez": [0, 0]}], [22, x * k, y + .02, z * k, 0, y - .01, 0]])
w = int(sys.argv[2]) if len(sys.argv) > 2 else 400
subprocess.run(['python3', 'ember_kep.py', sys.argv[1], str(w), str(int(w * 1.15)), '5', json.dumps(A)])
