exec(open('/tmp/szulo.py').read().split("from playwright.sync_api")[0].replace("json.loads(sys.argv[1])","[]"))
from playwright.sync_api import sync_playwright
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome')
    for ny,cid in (('hu',1),('es',2)):
        c=b.new_context(viewport={'width':410,'height':900},device_scale_factor=2.2); pg=c.new_page(); pg.goto(f'http://127.0.0.1:5079/_belep/1/{ny}'); pg.goto('http://127.0.0.1:5079/hogy-megy?idoszak=het'); pg.wait_for_timeout(900)
        pg.evaluate("()=>{document.querySelectorAll('header,nav,.menu').forEach(e=>e.remove());const g=document.querySelector('#gy-'+%d);document.querySelectorAll('.hm-gyerek').forEach(e=>e!==g&&e.remove());g.querySelectorAll('.hm-tema').forEach((e,i)=>{if(i>1)e.remove()});return;document.querySelectorAll('.hm-tema').forEach((e,i)=>{if(i>1)e.remove()});}"%cid); pg.locator(f'#gy-{cid}').screenshot(path=f'/tmp/sz2/film/szulo_{ny}.png'); c.close()
    b.close()
import os; os._exit(0)
