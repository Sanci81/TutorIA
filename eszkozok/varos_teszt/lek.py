import sys, os
from playwright.sync_api import sync_playwright
import stub
PORT=int(os.environ.get('PORT',8971)); stub.indit(PORT)
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist']); pg=b.new_page(viewport={'width':640,'height':400}); pg.add_init_script('window.FIX=1;'); pg.goto(f'http://127.0.0.1:{PORT}/varos-uj?c=HU&g=4'); pg.wait_for_function('window.READY===true',timeout=200000)
    print(pg.evaluate(sys.argv[1])); b.close()
