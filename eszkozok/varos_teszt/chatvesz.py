# a csetes tanóra felvétele a VALÓDI chat oldalon (a tanár válaszai előre megírt példák): python3 chatvesz.py [hu es]
import sys; NYE=sys.argv[1:] or ['hu','es']; sys.argv=sys.argv[:1]
exec(open('/tmp/chatnez2.py').read())
import subprocess, time
FEL_ES=A._feladat_parse_belso('<FELADAT>{"tipus":"pizza","osztas":8,"cel":5}</FELADAT>',grade=5,es_tanterv=True)
if isinstance(FEL_ES,tuple): FEL_ES=[x for x in FEL_ES if isinstance(x,dict)][0]
print(FEL_ES)
W,H,DS=490,520,2
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome')
    for ny in NYE:
        cid,sub,t=(1,'matematika_5-8.json','t6') if ny=='hu' else (2,'matematicas','t2')
        S=SZ[ny]; k=[valasz(S['a1'],None),valasz(S['a2'],FEL if ny=='hu' else FEL_ES)]
        c=b.new_context(viewport={'width':W,'height':H},device_scale_factor=DS); pg=c.new_page(); er=[]; pg.on('pageerror',lambda e:er.append(str(e)[:300]))
        pend=[]
        def rt(r): pend.append(r)
        def felel():
            r=pend.pop(0); r.fulfill(status=200,content_type='application/json',body=json.dumps(k.pop(0) if k else valasz('👏',None))); pg.wait_for_timeout(1100)
        pg.route('**/chat/send',rt); pg.goto(f'http://127.0.0.1:5081/_belep/1/{ny}'); pg.goto(f'http://127.0.0.1:5081/children/{cid}/chat?subject={sub}&mode=chat&topic_id={t}',timeout=120000); pg.wait_for_timeout(1500)
        pg.add_style_tag(content="*{animation:none!important;transition:none!important;scroll-behavior:auto!important;caret-color:transparent!important} .topic-sidebar,.chat-sidebar-toggle{display:none!important} #ujjf{position:fixed;width:46px;height:46px;border-radius:50%;background:rgba(20,40,60,.28);border:3px solid rgba(255,255,255,.95);box-shadow:0 3px 14px rgba(0,0,0,.35);z-index:99999;margin:-23px 0 0 -23px;display:none;pointer-events:none}")
        pg.evaluate("()=>{const d=document.createElement('div');d.id='ujjf';document.body.appendChild(d);window.ujj=(x,y,s)=>{d.style.display=x===null?'none':'block';d.style.left=x+'px';d.style.top=y+'px';d.style.transform='scale('+(s||1)+')'}}")
        ki=f'/tmp/sz2/film/chat_{ny}_k.mp4'; ff=subprocess.Popen(['ffmpeg','-y','-loglevel','error','-f','image2pipe','-framerate','30','-c:v','mjpeg','-i','-','-c:v','libx264','-crf','16','-preset','veryfast','-pix_fmt','yuv420p','-r','30',ki],stdin=subprocess.PIPE); N=0; JELEK={}
        def kep(): return pg.screenshot(type='jpeg',quality=93)
        def all_(mp):
            global N
            q=kep()
            for _ in range(round(mp*30)): ff.stdin.write(q); N+=1
        def egy():
            global N
            ff.stdin.write(kep()); N+=1
        SC="(()=>{const L=[document.scrollingElement,...document.querySelectorAll('*')].filter(e=>e.scrollHeight>e.clientHeight+4&&/(auto|scroll)/.test(getComputedStyle(e).overflowY)||e===document.scrollingElement);return L})()"
        def gorget(cel,mp):   # sima görgetés, hogy a cel elem alja/teteje jó helyen legyen
            y0,y1=pg.evaluate("([s,hol])=>{const e=[...document.querySelectorAll(s)].filter(x=>x.offsetHeight).pop(),r=e.getBoundingClientRect(),y=scrollY;return [y,Math.max(0,Math.min(document.documentElement.scrollHeight-innerHeight,y+(hol[0]==='t'?r.top-hol[1]:r.bottom-(innerHeight-hol[1]))))]}",cel)
            n=max(1,round(mp*30))
            for i in range(1,n+1): u=i/n; e=u*u*(3-2*u); pg.evaluate("y=>scrollTo(0,y)",y0+(y1-y0)*e); egy()
        INP='#chat-input,textarea[name=message],#message-input'
        def ir(sz,mp):
            n=round(mp*30)
            for i in range(1,n+1): pg.evaluate("([s,v])=>{const e=document.querySelector(s);e.value=v}",[INP,sz[:round(len(sz)*i/n)]]); egy()
        def kuld():
            r=pg.evaluate("()=>{const r=document.querySelector('#chat-send-btn').getBoundingClientRect();return [r.x+r.width/2,r.y+r.height/2]}")
            for s in (1.15,1.05,.95,.85,.85,.95): pg.evaluate("([x,y,s])=>ujj(x,y,s)",[r[0],r[1],s]); egy()
            pg.fill(INP,S['q1' if len(k)==2 else 'q2']); pg.click('#chat-send-btn'); pg.evaluate("()=>ujj(null)"); pg.wait_for_timeout(350); all_(.4); felel()
        def jelol(sz): print(pg.evaluate("sz=>{document.querySelectorAll('.cel-x').forEach(e=>e.classList.remove('cel-x'));const e=[...document.querySelectorAll('body *')].filter(x=>!x.closest('#beszelo')&&x.offsetHeight>60&&x.offsetHeight<700&&x.offsetWidth>380&&parseFloat(getComputedStyle(x).borderTopLeftRadius)>8&&x.textContent.includes(sz)).pop();e&&e.classList.add('cel-x');return !!e}",sz))
        pg.evaluate("()=>scrollTo(0,document.documentElement.scrollHeight)"); pg.wait_for_timeout(300)
        all_(.5); ir(S['q1'],1.1); all_(.12); kuld(); 
        # a kérdés buboréka és a gondolkodás rövid ideig látszik
        JELEK['a1']=N/30
        h=pg.evaluate("()=>{const B=[...document.querySelectorAll('.chat-bubble')].filter(e=>e.offsetHeight);return B.map(e=>[e.className,e.getBoundingClientRect().top|0,e.offsetHeight])}"); print(h[-3:])
        jelol(S['a1'][:9]); gorget(['.cel-x',['t',46]],.01); all_(3.0)
        ir(S['q2'],.45); all_(.1); kuld(); JELEK['a2']=N/30
        jelol(S['a2'][:7]); gorget(['.cel-x',['t',46]],.01); all_(1.7)
        pz=pg.evaluate("()=>{const e=[...document.querySelectorAll('svg path')].filter(x=>x.getBoundingClientRect().width>20);return e.length}")
        pg.evaluate("()=>{[...document.querySelectorAll('button')].filter(e=>/^(Kész|Listo)$/.test(e.textContent.trim())&&e.offsetHeight).pop().classList.add('kesz-gomb-x')}"); gorget(['button.kesz-gomb-x',['b',86]],.6); JELEK['pizza']=N/30
        L=pg.evaluate("()=>{const sv=[...document.querySelectorAll('svg')].filter(x=>x.getBoundingClientRect().width>120).pop(),r=sv.getBoundingClientRect(),cx=r.x+r.width/2,cy=r.y+r.height/2,R=r.width*.28;return [0,1,2,3,4].map(i=>{const a=(i+.5)/8*2*Math.PI-Math.PI/2;return [cx+Math.cos(a)*R,cy+Math.sin(a)*R]})}")
        el=[L[0][0]+60,L[0][1]+90]
        for q in L:
            for i in range(1,6): u=i/5; pg.evaluate("([x,y])=>ujj(x,y,1)",[el[0]+(q[0]-el[0])*u,el[1]+(q[1]-el[1])*u]); egy()
            pg.evaluate("()=>{document.getElementById('ujjf').style.pointerEvents='none'}"); pg.mouse.click(*q)
            for s in (.82,.9,1): pg.evaluate("([x,y,s])=>ujj(x,y,s)",[q[0],q[1],s]); egy()
            el=q
        r=pg.evaluate("()=>{const B=[...document.querySelectorAll('button')].filter(e=>/Kész|Listo/.test(e.textContent)&&e.offsetHeight).pop().getBoundingClientRect();return [B.x+B.width/2,B.y+B.height/2]}")
        for i in range(1,8): u=i/7; pg.evaluate("([x,y])=>ujj(x,y,1)",[el[0]+(r[0]-el[0])*u,el[1]+(r[1]-el[1])*u]); egy()
        pg.mouse.click(*r); pg.evaluate("()=>ujj(null)"); pg.wait_for_timeout(250); JELEK['kesz']=N/30
        for _ in range(4): egy()
        pg.screenshot(path=f'/tmp/sz2/film/chat_veg_{ny}.png'); all_(1.5)
        ff.stdin.close(); ff.wait(); os.replace(ki,f'/tmp/sz2/film/chat_{ny}.mp4'); print(ny,N/30,'mp',JELEK,er); c.close(); json.dump(JELEK,open(f'/tmp/sz2/film/chat_{ny}.json','w'))
    b.close()
os._exit(0)
