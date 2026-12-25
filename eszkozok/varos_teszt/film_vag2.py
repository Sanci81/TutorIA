# az új reklámfilm (2026-12-25): csetes óra → tanterv osztályonként → sziget → szülői oldal → zárókép.  python3 film_vag2.py → varos_reklam2_{hu,es}.mp4 (1080×1350, 30 kép/mp)
import subprocess, os, json, sys
D = '/tmp/sz2/film/'; ENC = ['-c:v', 'libx264', '-crf', '18', '-preset', 'veryfast', '-pix_fmt', 'yuv420p', '-r', '30', '-video_track_timescale', '15360', '-an']
def ff(*a): subprocess.run(['ffmpeg', '-y', '-loglevel', 'error', *a], check=True)
def hossz(f): return float(subprocess.check_output(['ffprobe', '-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0', f]))
JEL = [('legi', 'legi_HU', .3, 2.9), ('seta', 'seta_HU', .4, 2.9), ('konyvtar', 'konyvtar_HU', .4, 2.7), ('trex', 'trex_*', .5, 2.3), ('bolt', 'bolt_*', 1.35, 2.3), ('oroszlan', 'oroszlan_HU', .3, 2.3), ('foci', 'foci_*', .5, 2.6), ('szulo', 'szulo_*', .3, 4.2), ('veg', None, 0, 3.6)]
for l, L in [x for x in (('hu', 'HU'), ('es', 'ES')) if len(sys.argv) < 2 or x[0] in sys.argv[1:]]:
    ki = []; J = json.load(open(D + f'chat_{l}.json')); H = hossz(D + f'chat_{l}.mp4')
    # 1. a csetes óra: zöld háttéren keretben a valódi oldal, fölötte négy egymást váltó felirat
    V = [0, J['a1'], J['a2'], J['pizza'], H]; be = ['-framerate', '30', '-loop', '1', '-t', f'{H:.3f}']; o = D + f'u_chat_{l}.mp4'
    a = [*be, '-i', D + f'chatbg_{l}.png', '-i', D + f'chat_{l}.mp4', *be, '-i', D + f'keret_{l}.png']; [a.extend([*be, '-i', D + f'g_c{i}_{l}.png']) for i in (1, 2, 3, 4)]
    f = "color=white:s=980x1040:r=30,format=gray,geq=lum='255*lt(pow(max(0,abs(X-489.5)-446),2)+pow(max(0,abs(Y-519.5)-476),2),44*44)',trim=end_frame=1,loop=-1:1,trim=duration=%.3f[mk];[1]setsar=1[c0];[c0][mk]alphamerge[c];[0][2]overlay[b0];[b0][c]overlay=50:262:shortest=1[k0]" % H
    f = f.replace('[0][2]overlay[b0];[b0][c]overlay=50:262:shortest=1[k0]', '[0]setsar=1[b0];[b0][c]overlay=50:262[k1];[k1][2]overlay[k0]')
    for i in range(4): f += f";[{i+3}]format=rgba,fade=in:st={V[i]+(.05 if i else 0):.3f}:d=0.22:alpha=1,fade=out:st={V[i+1]-.12:.3f}:d=0.14:alpha=1[t{i}];[k{'0' if i == 0 else 'x%d' % i}][t{i}]overlay=enable='between(t,{V[i]:.3f},{V[i+1]:.3f})'[kx{i+1}]"
    ff(*a, '-filter_complex', f + ';[kx4]format=yuv420p[ki]', '-map', '[ki]', '-t', f'{H:.3f}', *ENC, o); ki.append(o)
    o = D + f'u_tanterv_{l}.mp4'; ff('-i', D + f'tanterv_{l}.mp4', '-vf', 'fade=in:st=0:d=0.2', *ENC, o); ki.append(o)
    for n, kep, ss, dd in JEL:
        o = D + f'u_{n}_{l}.mp4'; T = str(dd)
        if kep: ff('-ss', str(ss), '-t', T, '-i', D + kep.replace('*', L) + '.mp4', '-loop', '1', '-framerate', '30', '-t', T, '-i', D + f'g_{n}_{l}.png', '-filter_complex', '[1]format=rgba,fade=in:st=0.08:d=0.25:alpha=1[t];[0][t]overlay=shortest=1:format=auto,format=yuv420p', *ENC, o)
        else: ff('-framerate', '30', '-i', D + f'veg_{l}.png', '-vf', f'format=yuv420p,loop=-1:1,trim=duration={dd},fade=in:st=0:d=0.35', *ENC, o)
        ki.append(o)
    open(D + 'l.txt', 'w').write(''.join(f"file '{x}'\n" for x in ki)); ff('-f', 'concat', '-safe', '0', '-i', D + 'l.txt', '-c', 'copy', D + f'nema2_{l}.mp4'); h = hossz(D + f'nema2_{l}.mp4')
    ff('-i', D + f'nema2_{l}.mp4', '-stream_loop', '-1', '-i', '/tmp/sz/web/hang/rumba.mp3', '-t', f'{h:.3f}', '-map', '0:v', '-map', '1:a', '-c:v', 'copy', '-af', f'loudnorm=I=-16:TP=-1.5,afade=in:d=0.3,afade=out:st={h - 1.8:.2f}:d=1.8', '-c:a', 'aac', '-b:a', '160k', '-ar', '44100', '-movflags', '+faststart', D + f'varos_reklam2_{l}.mp4')
    ff('-i', D + f'varos_reklam2_{l}.mp4', '-c:v', 'libx264', '-crf', '21', '-maxrate', '4.2M', '-bufsize', '8M', '-preset', 'medium', '-pix_fmt', 'yuv420p', '-c:a', 'copy', '-movflags', '+faststart', D + f'kesz2_{l}.mp4'); print(l, round(h, 1), 'mp', os.path.getsize(D + f'kesz2_{l}.mp4') // 1024, 'KB')
