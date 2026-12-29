# csomagolás: pakol3 + az arcképek → modell_adat2.js
import subprocess,json,base64
print(subprocess.run('cd /tmp/sz/modell3 && python3 pakol3.py',shell=True,capture_output=True,text=True).stdout.strip())
K={}
for n,f in (('oroszlan','him'),('noszteny','nosteny')):
    for a,b in (('f','elol'),('o','oldal')): K[n+'_'+a]='data:image/webp;base64,'+base64.b64encode(open(f'/tmp/w/oro3/{f}_{b}.webp','rb').read()).decode()
p='/tmp/sz/web/uj/modell_adat2.js'; t=open(p).read(); t=t.replace("window.MOD_FRISS && window.MOD_FRISS();","window.MODELL_KEP = "+json.dumps(K)+";\nwindow.MOD_FRISS && window.MOD_FRISS();"); open(p,'w').write(t); print('adat2 KB',len(t)//1024)
