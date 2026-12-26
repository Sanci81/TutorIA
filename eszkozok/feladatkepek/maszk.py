# azonosító-képből koppintható SVG-körvonalak: python3 maszk.py id.png skala '{"nev": azonosito}' [min_terulet]
import sys, json, cv2, numpy as np
def utak(png, sk, nevek, eps=.55, mint=12., zar=3):
    im = cv2.imread(png); r = im[..., 2].astype(int); a = im[..., 1] > 120; ki = {}
    for k, i in nevek.items():
        m = (a & (np.abs(r - i * 20) <= 6)).astype(np.uint8)
        if zar: m = cv2.morphologyEx(m, cv2.MORPH_CLOSE, np.ones((zar, zar), np.uint8))
        cs, _ = cv2.findContours(m, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_NONE); d = ''; ter = 0; leg = None
        for c in sorted(cs, key=cv2.contourArea, reverse=True):
            t = cv2.contourArea(c) / sk ** 2
            if t < mint: continue
            p = cv2.approxPolyDP(c, eps * sk, True)[:, 0] / sk; d += 'M' + 'L'.join('%g %g' % (round(x, 1), round(y, 1)) for x, y in p) + 'Z'; ter += t
            if leg is None: leg = c
        if leg is None: print('ÜRES', k); continue
        M = cv2.moments(leg); ki[k] = {'d': d, 'c': [round(M['m10'] / M['m00'] / sk, 1), round(M['m01'] / M['m00'] / sk, 1)], 't': round(ter)}
    return ki
if __name__ == '__main__':
    q = utak(sys.argv[1], float(sys.argv[2]), json.loads(sys.argv[3])); print(json.dumps(q)[:3000])
