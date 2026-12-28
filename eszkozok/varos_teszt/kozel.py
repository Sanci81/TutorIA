import sys,os,base64; sys.path.insert(0,'/tmp/sz')
from playwright.sync_api import sync_playwright
import stub
PORT=9700+os.getpid()%90; stub.indit(PORT)
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist']); pg=b.new_page(viewport={'width':900,'height':560}); e=[]; pg.on('console',lambda m:e.append(m.text[:200])); pg.add_init_script('window.FIX=1;'); pg.goto(f'http://127.0.0.1:{PORT}/varos-uj?c=HU&g=4'); pg.wait_for_function('window.READY===true',timeout=300000)
    J="""([k,x,z,d])=>{const V=VAROS,R=V.renderer;V.jatek.zar();setIdo(11);if(k)setView(k);else V.ideNez(x,z,d);const rr=R.render;R.render=()=>{};for(let i=0;i<120;i++)LEPKOCKA(.05,performance.now());R.render=rr;R.shadowMap.needsUpdate=true;R.render(V.scene,V.camera);return [R.domElement.toDataURL('image/jpeg',.9).split(',')[1],R.getContext().isContextLost(),V.camera.position.toArray().map(Math.round)]}"""
    for i,a in enumerate([['varos',0,0,0],[0,600,420,900],['sziget',0,0,0],[0,12880,-2480,900],[0,600,420,900]]):
        r=pg.evaluate(J,a); open(f'/tmp/w/kz_{i}.jpg','wb').write(base64.b64decode(r[0])); print(r[1:],flush=True)
    print([x for x in e if 'lost' in x.lower()][:3]); b.close()
from PIL import Image
c=Image.new('RGB',(1500,1000))
for i in range(5): c.paste(Image.open(f'/tmp/w/kz_{i}.jpg').resize((500,311)),(i%3*500,i//3*320))
c.save('/tmp/w/kz.jpg')
