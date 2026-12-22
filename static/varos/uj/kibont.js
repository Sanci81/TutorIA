/* TutorIA Island – tömörített adatok kibontása (deflate), minden böngészőben, azonnal. */
window.KIBONT = function (b64, meret) {
  'use strict';
  const s = atob(b64), be = new Uint8Array(s.length); for (let i = 0; i < s.length; i++) be[i] = s.charCodeAt(i);
  const ki = new Uint8Array(meret), HB = [3, 4, 5, 6, 7, 8, 9, 10, 11, 13, 15, 17, 19, 23, 27, 31, 35, 43, 51, 59, 67, 83, 99, 115, 131, 163, 195, 227, 258], HX = [0, 0, 0, 0, 0, 0, 0, 0, 1, 1, 1, 1, 2, 2, 2, 2, 3, 3, 3, 3, 4, 4, 4, 4, 5, 5, 5, 5, 0], TB = [1, 2, 3, 4, 5, 7, 9, 13, 17, 25, 33, 49, 65, 97, 129, 193, 257, 385, 513, 769, 1025, 1537, 2049, 3073, 4097, 6145, 8193, 12289, 16385, 24577], TX = [0, 0, 0, 0, 1, 1, 2, 2, 3, 3, 4, 4, 5, 5, 6, 6, 7, 7, 8, 8, 9, 9, 10, 10, 11, 11, 12, 12, 13, 13], REND = [16, 17, 18, 0, 8, 7, 9, 6, 10, 5, 11, 4, 12, 3, 13, 2, 14, 1, 15];
  let p = 0, bit = 0, db = 0, o = 0;
  const bitek = n => { while (db < n) { bit |= be[p++] << db; db += 8; } const v = bit & ((1 << n) - 1); bit >>>= n; db -= n; return v; };
  // gyors tábla: 10 bit közvetlenül, a hosszabb kódok kanonikusan
  function tabla(h, n) { const cnt = new Uint16Array(16), kezd = new Uint16Array(16), szimb = new Uint16Array(n), gyors = new Uint16Array(1024); for (let i = 0; i < n; i++) cnt[h[i]]++; cnt[0] = 0; for (let i = 1; i < 16; i++) kezd[i] = kezd[i - 1] + cnt[i - 1]; const c2 = kezd.slice(); for (let i = 0; i < n; i++) if (h[i]) szimb[c2[h[i]]++] = i;
    let kod = 0, k = 0; for (let l = 1; l <= 10; l++) { for (let i = 0; i < cnt[l]; i++, k++, kod++) { let r = 0; for (let j = 0; j < l; j++) if (kod & (1 << j)) r |= 1 << (l - 1 - j); for (let q = r; q < 1024; q += 1 << l) gyors[q] = szimb[k] << 4 | l; } kod <<= 1; } return {cnt, szimb, gyors}; }
  function jel(t) { while (db < 15 && p < be.length) { bit |= be[p++] << db; db += 8; } const g = t.gyors[bit & 1023]; if (g) { const l = g & 15; bit >>>= l; db -= l; return g >> 4; } let kod = 0, elso = 0, ix = 0; for (let l = 1; l < 16; l++) { kod |= bit & 1; bit >>>= 1; db--; const c = t.cnt[l]; if (kod - c < elso) return t.szimb[ix + (kod - elso)]; ix += c; elso += c; elso <<= 1; kod <<= 1; } throw new Error('kibontas'); }
  let vege = 0, fixL = null, fixT = null;
  while (!vege) { vege = bitek(1); const tip = bitek(2);
    if (tip === 0) { p -= db >> 3; bit = db = 0; const n = be[p] | be[p + 1] << 8; p += 4; ki.set(be.subarray(p, p + n), o); p += n; o += n; continue; }
    let L, T; if (tip === 1) { if (!fixL) { const h = new Uint8Array(288); h.fill(8, 0, 144); h.fill(9, 144, 256); h.fill(7, 256, 280); h.fill(8, 280); fixL = tabla(h, 288); fixT = tabla(new Uint8Array(30).fill(5), 30); } L = fixL; T = fixT; }
    else { const nl = bitek(5) + 257, nt = bitek(5) + 1, nc = bitek(4) + 4, h = new Uint8Array(320); for (let i = 0; i < nc; i++) h[REND[i]] = bitek(3); const C = tabla(h.slice(0, 19), 19); h.fill(0); let i = 0; while (i < nl + nt) { const s2 = jel(C); if (s2 < 16) h[i++] = s2; else { let e = 0, n; if (s2 === 16) { e = h[i - 1]; n = 3 + bitek(2); } else n = s2 === 17 ? 3 + bitek(3) : 11 + bitek(7); while (n--) h[i++] = e; } } L = tabla(h.slice(0, nl), nl); T = tabla(h.slice(nl, nl + nt), nt); }
    for (;;) { let s2 = jel(L); if (s2 < 256) ki[o++] = s2; else if (s2 === 256) break; else { s2 -= 257; const n = HB[s2] + bitek(HX[s2]), t = jel(T), d = TB[t] + bitek(TX[t]); for (let i = 0; i < n; i++, o++) ki[o] = ki[o - d]; } } }
  return ki;
};
