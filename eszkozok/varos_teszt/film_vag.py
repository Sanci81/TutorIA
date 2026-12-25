# a reklámfilm összeállítása: python3 film_vag.py  → /tmp/sz2/film/varos_reklam_{hu,es}.mp4 (1080×1350, 30 kép/mp)
import subprocess, os
D = '/tmp/sz2/film/'; ENC = ['-c:v', 'libx264', '-crf', '18', '-preset', 'veryfast', '-pix_fmt', 'yuv420p', '-r', '30', '-video_track_timescale', '15360', '-an']
def ff(*a): subprocess.run(['ffmpeg', '-y', '-loglevel', 'error', *a], check=True)
JEL = [('legi', 'legi_HU', .3, 3.7), ('ter', 'ter_*', .4, 3.2), ('seta', 'seta_HU', .2, 3.8), ('piac', 'piac_*', .5, 3.0), ('bolt', 'bolt_*', 1.35, 2.8), ('etterem', 'etterem_*', 0, 2.2), ('zene', 'zene_HU', .4, 2.7), ('konyvtar', 'konyvtar_HU', .3, 3.2), ('trex', 'trex_*', .5, 2.7), ('ora', None, 0, 5.2), ('rejt', None, 0, 4.4), ('zsiraf', 'zsiraf_HU', .6, 3.0), ('kart', 'kart_*', 0, 4.7), ('szulo', 'szulo_*', 0, 4.9), ('este', 'este_*', .4, 3.4), ('veg', None, 0, 4.4)]
def hossz(f): return float(subprocess.check_output(['ffprobe', '-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0', f]))
if not os.path.exists(D + 'hatter.png'): ff('-ss', '3.9', '-i', D + 'legi_HU.mp4', '-frames:v', '1', '-vf', 'boxblur=14:2,eq=brightness=-.12', D + 'hatter.png')
for l, L in (('hu', 'HU'), ('es', 'ES')):
    ki = []
    for n, kep, ss, dd in JEL:
        o = D + f'j_{n}_{l}.mp4'; T = str(dd)
        if kep: ff('-ss', str(ss), '-t', T, '-i', D + kep.replace('*', L) + '.mp4', '-loop', '1', '-framerate', '30', '-t', T, '-i', D + f'f_{n}_{l}.png', '-filter_complex', '[1]format=rgba,fade=in:st=0.10:d=0.30:alpha=1[t];[0][t]overlay=shortest=1:format=auto,format=yuv420p', *ENC, o)
        elif n == 'veg': ff('-framerate', '30', '-i', D + f'veg_{l}.png', '-vf', f'format=yuv420p,loop=-1:1,trim=duration={dd},fade=in:st=0:d=0.4', *ENC, o)
        else: ff('-loop', '1', '-framerate', '30', '-t', T, '-i', D + 'hatter.png', '-loop', '1', '-framerate', '30', '-t', T, '-i', D + f'k_{n}_{l}.png', '-loop', '1', '-framerate', '30', '-t', T, '-i', D + f'f_{n}_{l}.png', '-filter_complex', "[2]format=rgba,fade=in:st=0.1:d=0.3:alpha=1[f];[0][f]overlay[a];[a][1]overlay=y='1350*pow(max(0,1-t/0.55),3)':shortest=1,format=yuv420p", *ENC, o)
        ki.append(o)
    open(D + 'l.txt', 'w').write(''.join(f"file '{x}'\n" for x in ki)); ff('-f', 'concat', '-safe', '0', '-i', D + 'l.txt', '-c', 'copy', D + f'nema_{l}.mp4')
    h = float(subprocess.check_output(['ffprobe', '-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0', D + f'nema_{l}.mp4']))
    ff('-i', D + f'nema_{l}.mp4', '-stream_loop', '-1', '-i', '/tmp/sz/web/hang/rumba.mp3', '-t', f'{h:.3f}', '-map', '0:v', '-map', '1:a', '-c:v', 'copy', '-af', f'loudnorm=I=-16:TP=-1.5,afade=in:d=0.3,afade=out:st={h - 2:.2f}:d=2', '-c:a', 'aac', '-b:a', '160k', '-ar', '44100', '-movflags', '+faststart', D + f'varos_reklam_{l}.mp4'); print(l, round(h, 1), 'mp', os.path.getsize(D + f'varos_reklam_{l}.mp4') // 1024, 'KB')
    # letölthető méret: 25 MB alatt
    ff('-i', D + f'varos_reklam_{l}.mp4', '-c:v', 'libx264', '-crf', '22', '-maxrate', '3.3M', '-bufsize', '7M', '-preset', 'medium', '-pix_fmt', 'yuv420p', '-c:a', 'copy', '-movflags', '+faststart', D + f'kesz_{l}.mp4'); print(os.path.getsize(D + f'kesz_{l}.mp4') // 1024, 'KB')
