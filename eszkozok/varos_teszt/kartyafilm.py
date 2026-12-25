# kártya-legyező és szülői lap jelenet, képkockánként: → /tmp/sz2/film/kart_{HU,ES}.mp4, szulo_{HU,ES}.mp4
import base64,subprocess,sys,io,os
from playwright.sync_api import sync_playwright
from PIL import Image
D='/tmp/sz2/film/'; K='/mnt/user-data/uploads/TutorIA/static/kartyak/'
L={'hu':['hu/matematika_7_bolyai_kartya','hu/enekzene_7_bartok_kartya','hu/tortenelem_7_semmelweis_kartya_arany','hu/digitalis_7_neumann_kartya','hu/magyar_7_petofi_kartya'],'es':['es/medio_peral_kartya','es/artistica_goya_kartya','es/medio_cajal_kartya_arany','es/artistica_velazquez_kartya','es/lengua_cervantes_kartya']}
def b(im,f='PNG',**k): o=io.BytesIO(); im.save(o,f,**k); return f"data:image/{f.lower()};base64,"+base64.b64encode(o.getvalue()).decode()
hat=b(Image.open(D+'hatter.png').convert('RGB'),'JPEG',quality=90)
JS="""window.T=t=>{const N=5,e=x=>{x=Math.max(0,Math.min(1,x));const c=1.35;return 1+(c+1)*Math.pow(x-1,3)+c*Math.pow(x-1,2)},s=x=>{x=Math.max(0,Math.min(1,x));return x*x*(3-2*x)};
for(let i=0;i<N;i++){const be=e((t-.15-i*.26)/.62),ny=s((t-1.75)/.7),k=i-2;const x=540+ny*k*158,y=775+(1-be)*1100+ny*Math.abs(k)*Math.abs(k)*22,r=(1-ny)*(k*2.2+(1-be)*18)+ny*k*9.5;const c=document.getElementById('k'+i);const el=i===2?s((t-2.75)/.6):0;c.style.transform=`translate(${x-260}px,${y-419-el*70}px) rotate(${r}deg) scale(${.80+el*.22})`;c.style.zIndex=t>2.75&&i===2?9:i;}
document.getElementById('f').style.opacity=s((t-3.0)/.4)*(1-s((t-4.0)/.5));document.getElementById('f').style.transform=`rotate(${t*14}deg)`;}"""
def film(pg,ki,N,lep):
    p=subprocess.Popen(['ffmpeg','-y','-loglevel','error','-f','image2pipe','-framerate','30','-c:v','mjpeg','-i','-','-c:v','libx264','-crf','17','-preset','veryfast','-pix_fmt','yuv420p','-r','30',ki],stdin=subprocess.PIPE)
    for f in range(N): pg.evaluate(lep,f/30); p.stdin.write(pg.screenshot(type='jpeg',quality=92))
    p.stdin.close(); p.wait(); print(ki,p.returncode,flush=True)
with sync_playwright() as p:
    br=p.chromium.launch(executable_path='/usr/bin/google-chrome'); pg=br.new_page(viewport={'width':1080,'height':1350})
    for l,Lk in L.items():
        im=''.join(f"<img id=k{i} src='{b(Image.open(K+n+'.png').convert('RGBA').resize((520,838),Image.LANCZOS))}'>" for i,n in enumerate(Lk))
        pg.set_content(f"<style>*{{margin:0}}body{{width:1080px;height:1350px;overflow:hidden;background:url({hat}) center/cover}}img{{position:absolute;left:0;top:0;width:520px;transform-origin:50% 90%;filter:drop-shadow(0 18px 26px rgba(0,0,0,.45))}}#f{{position:absolute;left:-160px;top:80px;width:1400px;height:1400px;background:repeating-conic-gradient(rgba(255,220,120,.42) 0 7deg,transparent 7deg 20deg);-webkit-mask:radial-gradient(circle,#000 22%,transparent 62%);z-index:0}}</style><div id=f></div>{im}<script>{JS}</script>"); pg.wait_for_timeout(500)
        if len(sys.argv)>1: pg.evaluate('t=>T(t)',float(sys.argv[1])); pg.screenshot(path=D+f'kp_{l}.jpg',type='jpeg'); 
        elif not os.environ.get("CSAKSZULO"): film(pg,D+f"kart_{l.upper()}.mp4",144,"t=>T(t)")
        s=Image.open(D+f'szulo_{l}.png').convert('RGB'); w=760; h=round(s.height*w/s.width)
        pg.set_content(f"<style>*{{margin:0}}body{{width:1080px;height:1350px;overflow:hidden;background:url({hat}) center/cover}}#t{{position:absolute;left:140px;top:330px;width:800px;height:1100px;border-radius:60px 60px 0 0;border:20px solid #10231d;border-bottom:0;box-sizing:border-box;overflow:hidden;background:#fff;box-shadow:0 30px 80px rgba(0,0,0,.5)}}#t img{{width:760px;display:block}}</style><div id=t><img id=k src='{b(s)}'></div><script>window.T=t=>{{const s=x=>{{x=Math.max(0,Math.min(1,x));return x*x*(3-2*x)}};document.getElementById('t').style.transform=`translateY(${{(1-s(t/.55))*1100}}px)`;document.getElementById('k').style.transform=`translateY(${{-Math.min({h}-1060,{h})*s((t-1.5)/2.9)}}px)`}}</script>"); pg.wait_for_timeout(400)
        if len(sys.argv)>1: pg.evaluate('t=>T(t)',float(sys.argv[1])); pg.screenshot(path=D+f'sp_{l}.jpg',type='jpeg')
        else: film(pg,D+f'szulo_{l.upper()}.mp4',150,'t=>T(t)')
    br.close()
