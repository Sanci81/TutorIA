import sys, re, os, json
sys.path.insert(0, '/mnt/user-data/outputs/TutorIA')
import translations as TR
from flask import Flask, render_template, session
from jinja2 import Undefined
V = sys.argv[1]; ES = sys.argv[2] == 'ES'; lang = 'es' if ES else 'hu'
src = open('/mnt/user-data/uploads/TutorIA/templates/index.html', encoding='utf-8').read()
i = 1 if ES else 0
T = lambda h, e: (h, e)[i]
css = """<style>
@media(min-width:1181px) and (max-width:1499px){.fo .fo-hero h1{font-size:""" + ("42" if ES else "45") + """px}}
.vv{padding:22px 22px 64px;background:#22806A;color:#fff;position:relative}
.vv-b{max-width:1160px;margin:0 auto}
.fo .vv h2{color:#fff!important;font-size:40px;line-height:1.12;margin:0 0 10px;text-align:left!important;font-weight:900}
.vv .al{font-size:19px;line-height:1.5;margin:0 0 22px;opacity:.95;text-align:left}
.vk{position:relative;border-radius:24px;overflow:hidden;box-shadow:0 20px 50px rgba(0,0,0,.35);background:#0b1d33}
.vk img{display:block;width:100%;height:100%;object-fit:cover}
.vk i{position:absolute;left:50%;top:54%;width:86px;height:86px;margin:-43px;border-radius:50%;background:#F5A01E;display:grid;place-items:center;box-shadow:0 10px 30px rgba(0,0,0,.4);font-style:normal;font-size:32px;color:#fff;padding-left:7px;box-sizing:border-box}
.vk small{position:absolute;right:14px;bottom:14px;background:rgba(0,0,0,.65);padding:5px 11px;border-radius:10px;font-weight:800;font-size:15px}
.a-r{display:grid;grid-template-columns:472px 1fr;gap:40px;align-items:stretch}.a-r .vk{height:590px}
.a-j{display:flex;flex-direction:column}
.a-m{flex:1;display:grid;grid-template-columns:1fr 1fr;gap:16px;min-height:0}
.a-m div{position:relative;border-radius:18px;overflow:hidden;min-height:150px;background:#134}
.a-m img{position:absolute;inset:0;width:100%;height:100%;object-fit:cover}
.a-m p{position:absolute;left:0;right:0;bottom:0;margin:0;padding:34px 14px 11px;background:linear-gradient(transparent,rgba(0,0,0,.78));font-size:16px;line-height:1.3;text-align:left;color:#fff}.a-m b{display:block;font-size:18px}
.b-c{display:grid;grid-template-columns:1fr 1fr;gap:34px}
.b-k{background:#fff;border-radius:28px;padding:18px 18px 24px;color:#17342C}.b-k small{color:#fff}.b-k .vk{height:500px;box-shadow:none;border-radius:18px}
.b-k h3{font-size:27px;margin:18px 6px 6px;color:#17342C;text-align:left}.b-k p{font-size:18px;line-height:1.5;margin:0 6px;color:#3E5A50;text-align:left}.b-f{text-align:center;margin:0 0 26px}.fo .vv .b-f h2{text-align:center!important}
@media(max-width:760px){.vv{padding:8px 16px 40px}.fo .vv h2{font-size:29px}.vv .al{font-size:17px}.a-r,.b-c{grid-template-columns:1fr;gap:22px}.a-r .vk{height:auto;aspect-ratio:4/5}.a-j{order:0}.a-m{gap:10px}.a-m p{font-size:14px;padding:26px 10px 8px}.a-m b{font-size:16px}.b-k .vk{height:400px}}
</style>"""
def vid(kep, ido, poz='50% 30%'): return f'<div class="vk"><img src="/static/video/{kep}" style="object-position:{poz}"><i>▶</i><small>{ido}</small></div>'
cs = [('zoo', T('Természetismeret','Ciencias naturales'), T('az állatkertben','en el zoo')), ('foter', T('Történelem','Historia'), T('a főtéren és a várban','en la plaza y el castillo')), ('pek', T('Matematika','Matemáticas'), T('a pékségben','en la panadería')), ('sziget', T('Földrajz','Geografía'), T('a sziget térképén','en el mapa de la isla'))]
if V == 'A':
    sav = f'<section class="vv"><div class="vv-b a-r">{vid("vp_"+lang+".jpg", "1:11")}<div class="a-j"><h2>{T("Az iskolai anyagot tanulja. Csak éppen egy szigeten.","Estudia lo del cole. Solo que en una isla.")}</h2><p class="al">{T("A tanár az évfolyama témakörei szerint tanítja: magyaráz, kérdez, és megvárja a választ. A sziget azért van, hogy kedve legyen hozzá.","El profesor le enseña según los temas de su curso: explica, pregunta y espera la respuesta. La isla está para que tenga ganas.")}</p><div class="a-m">' + ''.join(f'<div><img src="/static/vk/vk_{a}.jpg"><p><b>{b}</b>{c}</p></div>' for a, b, c in cs) + '</div></div></div></section>'
else:
    sav = f'<section class="vv"><div class="vv-b"><div class="b-f"><h2>Nézd meg, hogyan működik.</h2></div><div class="b-c"><div class="b-k">{vid("vp_hu.jpg","1:11","50% 0%")}<h3>A gyereknek: egy sziget, ahol tanul</h3><p>Állatkert, vár, pékség: minden hely egy tantárgy. Kérdez, és a tanár rávezeti a válaszra.</p></div><div class="b-k">{vid("tutoria_este_poster.jpg","0:18","50% 50%;object-fit:contain;background:#FBF5EA")}<h3>Neked: te pihensz, ő tanul</h3><p>Nem kell végig mellette ülnöd. E-mailben megkapod, mit tanult és mi ment nehezen.</p></div></div></div></section>'
    a = src.index('{% if not es %}\n<section class="fo-este">'); b = src.index('{% endif %}', src.index('</script>', a)) + 11; src = src[:a] + src[b:]
if V == 'A' and not ES:
    a = src.index('{% if not es %}\n<section class="fo-este">'); b = src.index('{% endif %}', src.index('</script>', a)) + 11; este = src[a:b]; src = src[:a] + src[b:]; sav = sav + este
src = src.replace('<section class="fo-sav">', css + sav + '<section class="fo-sav">', 1)
open('t/index.html', 'w', encoding='utf-8').write(src)
class U(Undefined):
    def __call__(s, *a, **k): return ''
app = Flask(__name__, template_folder='t', static_folder='t/static'); app.secret_key = 'x'; app.jinja_env.undefined = U
app.jinja_env.globals['url_for'] = lambda e, **k: '/static/' + k.get('filename', '') if e == 'static' else '#'
@app.route('/')
def ix(): return render_template('index.html', t=lambda k: TR.t(k, lang), lang=lang, mintalecke_be=True, belepve=False, hreflang=[], languages={'hu':'HU','es':'ES'}, gyerek_menu_nelkul=True)
import threading; threading.Thread(target=lambda: app.run(port=8765), daemon=True).start()
import time; time.sleep(1)
from playwright.sync_api import sync_playwright
with sync_playwright() as p:
    b = p.chromium.launch(executable_path='/usr/bin/google-chrome')
    for n, w, h in (('gep', 1360, 2300), ('mobil', 390, 3300)):
        pg = b.new_page(viewport={'width': w, 'height': h}, device_scale_factor=1 if n == 'gep' else 1.5); pg.goto('http://127.0.0.1:8765/'); pg.wait_for_timeout(900); pg.screenshot(path=f'{V}_{lang}_{n}.png'); print(n, pg.evaluate('document.documentElement.scrollWidth'), pg.evaluate("[...document.querySelectorAll('section')].map(s=>s.className+' '+Math.round(s.getBoundingClientRect().top))"))
