import cairocffi as cairo, math, random, io, base64
import numpy as np
from PIL import Image, ImageFilter
random.seed(11); T=768; rn=random.random; pi=math.pi
def surf(): s=cairo.ImageSurface(cairo.FORMAT_ARGB32,T,T); c=cairo.Context(s); c.translate(T/2,T/2); return s,c
def kepbe(s):
    a=np.frombuffer(s.get_data(),np.uint8).reshape(T,T,4)[...,[2,1,0,3]].astype(np.float32); al=a[...,3:]/255; rgb=np.where(al>0,a[...,:3]/np.maximum(al,1e-3),0); return Image.fromarray(np.dstack([np.clip(rgb,0,255),a[...,3]]).astype('uint8'),'RGBA')
def hx(h): h=h.lstrip('#'); return [int(h[i:i+2],16)/255 for i in(0,2,4)]
def lev(c,x,y,a,h,w,col,er=1,fog=0):
    def alak(d=0):
        c.new_path(); c.move_to(-h-d,0); c.curve_to(-h*.55,-w*1.15-d,h*.35,-w*.95-d,h+d,0); c.curve_to(h*.35,w*.95+d,-h*.55,w*1.15+d,-h-d,0); c.close_path()
    c.save(); c.translate(x+h*.06,y+h*.13); c.rotate(a); alak(h*.05); c.set_source_rgba(.05,.10,.03,.30); c.fill(); c.restore()   # vetett árnyék
    c.save(); c.translate(x,y); c.rotate(a); kf=.80+.40*rn(); mf=(rn()-.5)*.14; r,g,b=[col[0]*kf*(1+mf),col[1]*kf,col[2]*kf*(1-mf)]; alak(); G=cairo.LinearGradient(-h,0,h,0); G.add_color_stop_rgb(0,r*.56,g*.60,b*.52); G.add_color_stop_rgb(.45,r*.95,g*.97,b*.92); G.add_color_stop_rgb(1,min(1,r*1.18),min(1,g*1.14),b*1.02); c.set_source(G); c.fill_preserve(); c.clip()
    c.rectangle(-h,-w*1.3,2*h,w*1.3); c.set_source_rgba(1,1,.88,.15); c.fill()  # a főér egyik oldala világosabb
    if er:
        c.set_line_cap(cairo.LINE_CAP_ROUND)
        for k in range(1,6):
            t=-h*.8+k*h*.27
            for s in(-1,1): c.move_to(t,0); c.curve_to(t+h*.10,s*w*.35,t+h*.20,s*w*.65,t+h*.34,s*w*.95); c.set_source_rgba(r*.45,g*.52,b*.38,.42); c.set_line_width(max(.7,h*.022)); c.stroke(); c.move_to(t+1,s*1); c.curve_to(t+h*.12,s*w*.33,t+h*.22,s*w*.62,t+h*.36,s*w*.9); c.set_source_rgba(1,1,.85,.14); c.set_line_width(max(.6,h*.016)); c.stroke()
    c.move_to(-h*.98,0); c.line_to(h*.86,0); c.set_source_rgba(.93,.98,.74,.72); c.set_line_width(max(1,h*.050)); c.stroke(); c.restore()
    c.save(); c.translate(x,y); c.rotate(a); alak(); c.set_source_rgba(.10,.18,.06,.35); c.set_line_width(max(.6,h*.02)); c.stroke(); c.restore()
S=[]
# 0: apró levelek
s,c=surf(); c.arc(0,0,T*.29,0,7); c.set_source_rgb(.26,.36,.20); c.fill(); L=[]
for i in range(430): r=T*.45*math.sqrt((i+.5)/430)**1.0; L.append((r,i*2.39996))
random.shuffle(L); L.sort(key=lambda q:-q[0]+rn()*T*.22)
for r,a in L: lev(c,math.cos(a)*r,math.sin(a)*r,a+(rn()-.5)*2.0,19+rn()*13,8.5+rn()*4.5,hx(random.choice(['#8fb673','#7da463','#a5c987','#6b9354','#b9d79a','#97b85e'])))
S.append(kepbe(s))
# 1: nagy, fényes levelek
s,c=surf(); c.arc(0,0,T*.25,0,7); c.set_source_rgb(.22,.33,.18); c.fill(); L=[]
for i in range(92): L.append((T*.375*math.sqrt((i+.5)/92),i*2.39996))
L.sort(key=lambda q:-q[0]+rn()*T*.16)
for r,a in L: lev(c,math.cos(a)*r,math.sin(a)*r,a+(rn()-.5)*1.3,58+rn()*34,25+rn()*11,hx(random.choice(['#86b26c','#739f5b','#9cc582','#628f4e','#8db45a'])))
S.append(kepbe(s))
# 2: virágok (fehér alapon, a színét a helyén kapja); az első a közepén, külön is használható
def virag(c,x,y,R,n,faj):
    a0=rn()*6; ho=1.0
    for kor in range(2 if faj=='telt' else 1):
        RR=R*(1 if kor==0 else .66)
        for k in range(n):
            a=a0+kor*pi/n+k*2*pi/n+(rn()-.5)*.10; c.save(); c.translate(x,y); c.rotate(a); w=RR*math.tan(pi/n)*.93; m=.94+rn()*.06
            def szir(d=0):
                c.new_path(); c.move_to(R*.03,0); c.curve_to(RR*.30,-w*.55-d,RR*.55,-w*1.12-d,RR*.86,-w*.80-d)
                c.curve_to(RR*1.02+d,-w*.52,RR*.99+d,-w*.16,RR*(.95 if faj!='kerek' else 1.02)+d,0); c.curve_to(RR*1.01+d,w*.18,RR*1.03+d,w*.50,RR*.86,w*.80+d); c.curve_to(RR*.55,w*1.12+d,RR*.30,w*.55+d,R*.03,0); c.close_path()
            c.save(); c.translate(R*.03,R*.05); szir(R*.02); c.set_source_rgba(.12,.10,.12,.22); c.fill(); c.restore()
            szir(); G=cairo.RadialGradient(0,0,R*.02,0,0,RR); g0=.52 if faj=='torok' else .74; G.add_color_stop_rgb(0,g0,g0,g0*.98); G.add_color_stop_rgb(.38,.88*m,.88*m,.88*m); G.add_color_stop_rgb(.80,1*m,1*m,1*m); G.add_color_stop_rgb(1,.90*m,.90*m,.91*m); c.set_source(G); c.fill_preserve(); c.clip()
            for q in range(-4,5):
                c.move_to(R*.08,q*R*.006); c.curve_to(RR*.4,q*w*.13,RR*.65,q*w*.22,RR*.97,q*w*.25); c.set_source_rgba(.42,.40,.44,.20 if q%2 else .30); c.set_line_width(max(.8,R*.012)); c.stroke()
            c.rectangle(0,-w*1.3,RR*1.1,w*1.05); c.set_source_rgba(1,1,1,.12); c.fill(); c.restore()
            c.save(); c.translate(x,y); c.rotate(a); szir(); c.set_source_rgba(.40,.38,.42,.34); c.set_line_width(max(.8,R*.014)); c.stroke(); c.restore()
    # bibe, porzók
    c.save(); c.translate(x,y)
    for k in range(9): a=k*.7+a0; rr=R*.20; c.move_to(0,0); c.line_to(math.cos(a)*rr,math.sin(a)*rr); c.set_source_rgba(.92,.86,.55,.9); c.set_line_width(max(1,R*.022)); c.stroke(); c.arc(math.cos(a)*rr,math.sin(a)*rr,R*.040,0,7); c.set_source_rgb(.93,.66,.16); c.fill()
    c.arc(0,0,R*.115,0,7); G=cairo.RadialGradient(-R*.03,-R*.03,0,0,0,R*.12); G.add_color_stop_rgb(0,1,.92,.55); G.add_color_stop_rgb(1,.84,.60,.16); c.set_source(G); c.fill(); c.restore()
s,c=surf(); H=[(0,0,112,'torok',5),(-232,-190,86,'kerek',5),(214,-214,94,'telt',7),(-240,118,96,'torok',5),(236,112,88,'kerek',6),(20,264,90,'telt',6),(-24,-268,82,'torok',5),(-122,-66,50,'kerek',5),(128,60,48,'kerek',5),(-128,284,72,'kerek',5),(276,-52,60,'torok',5),(122,-126,46,'kerek',5),(-300,-40,54,'telt',6),(-110,160,44,'kerek',5)]
for x,y,R,f,n in sorted(H,key=lambda q:q[2]): virag(c,x,y,R,n,f)
S.append(kepbe(s))
# 3: levendula
s,c=surf(); sz=[]
for i in range(58): x=(i/57-.5)*T*.62+(rn()-.5)*18; sz.append(x)
random.shuffle(sz)
for x in sz:
    d=(x/T)*150+(rn()-.5)*60; y0=T*.495; y1=-T*(.06+rn()*.30); g=random.choice(['#7f9f70','#93b083','#6c8c5f','#86a86a']); c.move_to(x*.52,y0); c.curve_to(x*.6,y0-130,x*.9,90,x+d,y1); c.set_source_rgb(*hx(g)); c.set_line_width(5.5); c.stroke_preserve(); c.set_source_rgba(1,1,.85,.25); c.set_line_width(1.6); c.stroke()
    for k in range(3): 
        yy=y0-60-rn()*230; t=(y0-yy)/(y0-y1); lev(c,x*(.52+.4*t)+d*t*t*.6,yy,-pi/2+(rn()-.5)*1.3,30+rn()*16,4.2,hx(g),0)
    for k in range(11):
        f=k/10; w=15*(1-.55*(1-f)) if k<9 else 11; yy=y1+k*13-62
        for q in range(4):
            px=x+d+(q-1.5)*w*.62+(rn()-.5)*4; py=yy+(rn()-.5)*6; v=hx(random.choice(['#8f78cf','#a792e0','#7a62bd','#c3b3ee','#6a52ae'])); c.save(); c.translate(px,py); c.rotate((q-1.5)*.45); c.scale(5.2,8.4); c.arc(0,0,1,0,7); c.restore(); G=cairo.LinearGradient(px,py-8,px,py+8); G.add_color_stop_rgb(0,min(1,v[0]*1.2),min(1,v[1]*1.2),min(1,v[2]*1.12)); G.add_color_stop_rgb(1,v[0]*.62,v[1]*.60,v[2]*.72); c.set_source(G); c.fill()
S.append(kepbe(s))
A=Image.new('RGBA',(T*2,T*2),(0,0,0,0))
for i,k in enumerate(S):
    # a peremek színe kifut az átlátszó részbe, így nincs sötét szegély
    a=np.asarray(k).astype(np.float32); m=(a[...,3:]>8).astype(np.float32); rgb=a[...,:3]*m
    for r in (3,8,20):
        b=np.dstack([np.asarray(Image.fromarray((rgb[...,j]).astype('uint8')).filter(ImageFilter.GaussianBlur(r))) for j in range(3)]).astype(np.float32); w=np.asarray(Image.fromarray((m[...,0]*255).astype('uint8')).filter(ImageFilter.GaussianBlur(r))).astype(np.float32)[...,None]/255; f=np.where(w>.02,b/np.maximum(w,.02),0); rgb=np.where(m>0,rgb,np.clip(f,0,255)); m=np.maximum(m,(w>.02).astype(np.float32))
    k=Image.fromarray(np.dstack([rgb,a[...,3]]).astype('uint8'),'RGBA'); A.paste(k,((i%2)*T,(i//2)*T))
A=A.resize((1280,1280),Image.LANCZOS); b=io.BytesIO(); A.save(b,'WEBP',quality=62,alpha_quality=60,exact=True); print(len(b.getvalue())//1024,'KB'); open('/tmp/w/p32/noveny.webp','wb').write(b.getvalue())
bg=Image.new('RGBA',A.size,(120,150,200,255)); bg.alpha_composite(A); bg.convert('RGB').resize((1300,1300)).save('/tmp/w/novenyatlasz.jpg',quality=88)
PA='/tmp/sz/web/uj/palma_adat.js'; q=open(PA).read(); q=q[:q.index('var NOVENY_KEP')] if 'var NOVENY_KEP' in q else q; open(PA,'w').write(q+"var NOVENY_KEP = 'data:image/webp;base64,"+base64.b64encode(b.getvalue()).decode()+"';\n")
