/* TutorIA Island – HOL VAGYOK? Mindig látszik, hol a gyerek figurája.
 * 1) Ha messziről nézzük a várost, a figura fölött lebeg egy színes jel. Ha a figura kicsúszik a képből, a jel a kép szélén áll, és arra mutat.
 * 2) Ilyenkor megjelenik a „Hol vagyok?” gomb: egy koppintás, és a kamera visszatér a figurához. */
(window.VAROS_MODULOK = window.VAROS_MODULOK || []).push(function (V) {
  'use strict';
  const t = (h, s) => JATEK.i ? s : h, THREE = V.THREE;
  const st = document.createElement('style'); st.textContent = `
  .hv-jel{position:fixed;left:0;top:0;z-index:18;display:none;pointer-events:auto;cursor:pointer;will-change:transform}
  .hv-jel b{display:grid;place-items:center;width:46px;height:46px;margin:-58px 0 0 -23px;border-radius:50% 50% 50% 8px;transform:rotate(-45deg);background:#e4483a;border:3px solid #fff;box-shadow:0 4px 12px rgba(0,0,0,.35)}
  .hv-jel b i{transform:rotate(45deg);font-style:normal;font-size:23px;line-height:1}
  .hv-jel.szel b{margin:-23px 0 0 -23px}
  .hv-jel span{position:absolute;left:0;top:-84px;transform:translateX(-50%);white-space:nowrap;font:800 14px/1.2 Nunito,Arial;color:#fff;background:rgba(20,28,36,.82);border-radius:10px;padding:4px 9px}
  .hv-jel.szel span{display:none}
  .hv-g{position:fixed;right:12px;bottom:96px;z-index:21;display:none;border:0;border-radius:999px;padding:12px 18px;font:900 16px/1 Nunito,Arial;color:#fff;background:#e4483a;box-shadow:0 4px 14px rgba(0,0,0,.3);cursor:pointer}
  .hv-g:active{transform:scale(.96)} .vj-nyitva .hv-g,.vj-nyitva .hv-jel{visibility:hidden}
  @media(max-width:640px){.hv-g{bottom:150px;right:8px;font-size:15px;padding:11px 15px}}`; document.head.appendChild(st);
  const jel = document.createElement('div'), be = document.createElement('b'), ik = document.createElement('i'), sz = document.createElement('span'), g = document.createElement('button');
  jel.className = 'hv-jel'; ik.textContent = '🧒'; sz.textContent = t('Itt vagyok!', '¡Estoy aquí!'); be.appendChild(ik); jel.append(be, sz);
  g.className = 'hv-g'; g.type = 'button'; g.textContent = '🧒 ' + t('Hol vagyok?', '¿Dónde estoy?'); document.body.append(jel, g);
  // vissza a figurához: a szokásos követő nézet, közelről
  V.holVagyok = () => { V.wc.want = 10; V.wc.base = .42; V.wc.hold = 0; window.setEye(false); };
  g.onclick = jel.onclick = V.holVagyok; jel.title = t('Ide nagyítok', 'Acercar aquí');
  // kis arckép a gyerek saját hajával, bőrével és pólójával
  const arc = () => { const k = (window.JATEK && JATEK.kin && JATEK.kin()) || (V.gyerek && V.gyerek.o) || {}, h = k.haj || '#3a2418', b = k.bor || '#eebd95', p = k.felso || '#2f8fd6', lany = /no|lany|szoknyas/.test(k.fajta || ''); return `<svg viewBox="0 0 48 48" width="36" height="36" style="display:block;border-radius:50%;background:#cfeafa">${lany ? `<path d="M10 40V21C10 9 38 9 38 21V40Z" fill="${h}"/>` : ''}<path d="M8 50C8 39 16 36 24 36S40 39 40 50Z" fill="${p}"/><rect x="20.5" y="30" width="7" height="8" rx="3" fill="${b}"/><ellipse cx="24" cy="23" rx="10.5" ry="11.5" fill="${b}"/><path d="M12.6 22C11 9 20 7 25 7.500S37.500 11 35.400 22C34 16 31 14.500 27 15 21 15.600 15 15 12.600 22Z" fill="${h}"/><circle cx="19.800" cy="24" r="1.500" fill="#2b2320"/><circle cx="28.200" cy="24" r="1.500" fill="#2b2320"/><path d="M20 28.800Q24 32 28 28.800" stroke="#a4503f" stroke-width="1.500" fill="none" stroke-linecap="round"/></svg>`; }; const p = new THREE.Vector3(); let volt = '';
  V.holJel = () => {
    const Q = V.jatek, utas = V.utazik && V.ules, szab = !V.helyette && !V.bevezetoMegy && !(Q && Q.bent), messze = szab && (V.utazik ? !V.kovet && V.camera.position.distanceTo(p.set(V.figP[0], 1, V.figP[1])) > 45 : (!V.kovet || (V.wc.view !== 'szem' && V.wc.dist > (volt ? 14 : 15.5))));
    const kell = messze ? 'igen' : ''; if (kell !== volt) { volt = kell; jel.style.display = kell ? 'block' : 'none'; g.style.display = kell ? 'block' : 'none'; } if (!kell) return null;
    { const uj = utas ? '🚕' : 'arc'; if (ik.dataset.k !== uj) { ik.dataset.k = uj; if (utas) ik.textContent = '🚕'; else ik.innerHTML = arc(); } }
    const W = innerWidth, M = innerHeight, cam = V.camera; p.set(V.figP[0], (V.figY || 0) + 2.1, V.figP[1]).project(cam); let x = (p.x + 1) / 2 * W, y = (1 - p.y) / 2 * M; const hatul = p.z > 1; if (hatul) { x = W - x; y = M - y; }
    const bal = 34, jobb = W - 34, fel = 118, le = M - 118, bent = !hatul && x > bal && x < jobb && y > fel - 20 && y < le + 40;
    if (bent) { jel.classList.remove('szel'); be.style.transform = 'rotate(-45deg)'; ik.style.transform = 'rotate(45deg)'; jel.style.transform = `translate(${x.toFixed(1)}px,${(y + Math.sin(performance.now() / 260) * 4).toFixed(1)}px)`; return {x, y, bent}; }
    // a kép szélén: a csúcs a figura irányába mutat
    const kx = W / 2, ky = M / 2, dx = x - kx, dy = (hatul && Math.abs(y - ky) < 1) ? 1 : y - ky, k = Math.min(Math.abs((dx > 0 ? jobb - kx : kx - bal) / (dx || 1e-6)), Math.abs((dy > 0 ? le - ky : ky - fel) / (dy || 1e-6))), a = Math.atan2(dy, dx) * 180 / Math.PI - 135;
    x = kx + dx * k; y = ky + dy * k; jel.classList.add('szel'); be.style.transform = `rotate(${a.toFixed(0)}deg)`; ik.style.transform = `rotate(${(-a).toFixed(0)}deg)`; jel.style.transform = `translate(${x.toFixed(1)}px,${y.toFixed(1)}px)`; return {x, y, bent}; };
  // 1232f: fatörzsek, pálmák, lámpaoszlopok helye rácsban – a járókelők és a gyerek kikerülik, a kamera nem áll mögéjük
  { const H = new Map(), kulcs = (x, z) => Math.floor(x / 4) * 8192 + Math.floor(z / 4), be = (x, z, r) => { const k = kulcs(x, z); let l = H.get(k); if (!l) H.set(k, l = []); l.push([x, z, r]); };
    (V.PALMAK || []).forEach(p => be(p[0], p[1], .30)); (V.trees || []).forEach(p => be(p[0], p[1], .26)); ((V.lampaAdat || {}).L || []).forEach(p => be(p[0], p[1], .12));
    const korul = (x, z, f) => { const I = Math.floor(x / 4), J = Math.floor(z / 4); for (let i = I - 1; i <= I + 1; i++) for (let j = J - 1; j <= J + 1; j++) { const l = H.get(i * 8192 + j); if (l) for (const q of l) f(q); } };
    const kozel = (x, z, r) => { let b = false; korul(x, z, q => { if (Math.hypot(q[0] - x, q[1] - z) < q[2] + r) b = true; }); return b; };
    const kozte = (x, z, a, D) => { const sx = Math.sin(a), sz = Math.cos(a); let n = 0; for (let r = 1.2; r < D + 1; r += 3) korul(x + sx * r, z + sz * r, q => { if (q[2] < .2) return; const dx = q[0] - x, dz = q[1] - z, u = dx * sx + dz * sz; if (u < r - 1.5 || u >= r + 1.5 || u < .7) return; if (Math.abs(dx * sz - dz * sx) < .55 + q[2]) n++; }); return Math.min(2, n); };
    V.torzsek = V.F.torzsek = {korul, kozel, kozte}; }
  // 1232f: a sziget-nézetben (messziről) név szerint látszik, mi hol van: repülőtér, városok
  const cim = []; { const N = V.VAROSNEV || [], R = V.repter || {x: 12880, z: -2480}, T = V.tavoli || [], ad = (e, n, x, z, y, sz) => { const d = document.createElement('div'); d.className = 'hv-cim'; d.innerHTML = `<i>${e}</i><span></span>`; d.lastChild.textContent = n; d.style.setProperty('--c', sz); document.body.appendChild(d); cim.push([d, x, y, z]); };
    ad('✈️', t('Repülőtér', 'Aeropuerto'), R.x, R.z, 60, '#1f6fb5'); ad('🏫', (N[0] || 'TutorIA') + ' – ' + t('a mi városunk', 'nuestra ciudad'), 600, 420, 30, '#d9532c'); if (T[0]) ad('🗼', (N[1] || '') + ' – ' + t('középiskola', 'instituto'), T[0].x, T[0].z, 40, '#6a4aa8'); if (T[1]) ad('🎓', (N[2] || '') + ' – ' + t('egyetem', 'universidad'), T[1].x, T[1].z, 40, '#2d7f56'); }
  { const s = document.createElement('style'); s.textContent = `.hv-cim{position:fixed;left:0;top:0;z-index:17;display:none;pointer-events:none;font:900 16px/1.15 Nunito,Arial;color:#fff;white-space:nowrap}.hv-cim i{position:absolute;left:-17px;top:-46px;width:34px;height:34px;border-radius:50% 50% 50% 6px;transform:rotate(-45deg);background:var(--c);border:2px solid #fff;display:grid;place-items:center;font-style:normal;font-size:0;box-shadow:0 3px 9px rgba(0,0,0,.4)}.hv-cim i::first-letter{font-size:17px}.hv-cim span{position:absolute;left:24px;top:-44px;background:rgba(16,26,36,.80);border-radius:10px;padding:6px 10px}@media(max-width:640px){.hv-cim span{font-size:13px;padding:4px 7px}}`; document.head.appendChild(s); }
  const cimek = () => { const be = !V.kovet && !V.helyette && !V.bevezetoMegy && V.camera.position.y > 2500; cim.forEach(([d, x, y, z]) => { if (!be) { if (d.style.display !== 'none') d.style.display = 'none'; return; } p.set(x, y, z).project(V.camera); const jo = p.z < 1 && Math.abs(p.x) < 1.05 && Math.abs(p.y) < 1.05; d.style.display = jo ? 'block' : 'none'; if (jo) d.style.transform = `translate(${((p.x + 1) / 2 * innerWidth).toFixed(1)}px,${((1 - p.y) / 2 * innerHeight).toFixed(1)}px)`; }); };
  V.kesz = V.kesz || []; V.kesz.push(() => { V.lepes.push(V.holJel); V.lepes.push(cimek); });
});
