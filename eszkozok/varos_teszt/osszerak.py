from PIL import Image, ImageDraw, ImageFilter
import cv2, numpy as np, os
O='/mnt/user-data/outputs/TutorIA/static/feladat/kep/'
def hat(f,n,lampa=()):
    a=cv2.imread(f); 
    if lampa:
        m=np.zeros(a.shape[:2],np.uint8)
        for x,y,r in lampa: cv2.circle(m,(x,y),r,255,-1)
        a=cv2.inpaint(a,m,7,cv2.INPAINT_TELEA)
    a=cv2.resize(a,(1024,314),interpolation=cv2.INTER_AREA); Image.fromarray(a[:,:,::-1]).save(O+n,quality=80,method=6)
hat('h_ut_25.png','s_ut.webp',[(1013,102,26)]); hat('h_ut_4.png','s_ut2.webp',[(163,101,24),(1160,101,24)]); hat('h_stad_0.png','s_stad.webp'); hat('h_usz_0.png','s_usz.webp'); hat('h_fu_3.png','s_fu.webp'); hat('h_eg_0.png','s_eg.webp')
def vag(im,pad=4):
    b=im.getchannel('A').point(lambda v:255 if v>12 else 0).getbbox(); return (max(0,b[0]-pad),max(0,b[1]-pad),min(im.width,b[2]+pad),min(im.height,b[3]+pad))
def egy(f,n,w,elo=None):
    im=Image.open(f); im=im.crop(vag(im)); 
    if elo: im=elo(im)
    im=im.resize((w,round(w*im.height/im.width)),Image.LANCZOS); im.save(O+n,quality=86,method=6); print(n,im.size)
def lap(fs,n,h,elo=None,kiv=None):
    K=[Image.open(f) for f in fs]; bs=[vag(k) for k in K]; b=(min(q[0] for q in bs),min(q[1] for q in bs),max(q[2] for q in bs),max(q[3] for q in bs)); K=[(elo(k) if elo else k).crop(b) for k in K]; w=round(h*K[0].width/K[0].height); L=Image.new('RGBA',(w*len(K),h))
    for i,k in enumerate(K): L.paste(k.resize((w,h),Image.LANCZOS),(i*w,0))
    L.save(O+n,quality=84,method=6); print(n,w,h,b)
def rep(im):
    S=4; al=im.getchannel('A'); d=Image.new('RGBA',(im.width*S,im.height*S)); g=ImageDraw.Draw(d); W,H=im.width,im.height; f=lambda x,y:(x*W*S,y*H*S)
    y=.545
    for i in range(44):
        x=.20+i*.0148
        if .385<x<.40 or .60<x<.612: continue
        g.rounded_rectangle([x*W*S,y*H*S,(x+.0062)*W*S,(y+.038)*H*S],radius=2.4*S,fill=(38,58,82,255))
    for x in (.176,.606,.868): g.rounded_rectangle([x*W*S,(y-.03)*H*S,(x+.017)*W*S,(y+.115)*H*S],radius=3*S,outline=(120,132,146,255),width=S)
    g.polygon([f(.928,.565),f(.945,.535),f(.962,.560),f(.966,.590),f(.938,.590)],fill=(30,46,66,255))
    d=d.resize(im.size,Image.LANCZOS); o=Image.alpha_composite(im,d); o.putalpha(al); return o
def viz(im):
    a=np.asarray(im).astype(np.float32).copy(); y=np.arange(im.height)[:,None]+3*np.sin(np.arange(im.width)[None]*.045); k=np.clip((y-118)/8,0,1)[...,None]; a[...,:3]=a[...,:3]*(1-.6*k)+np.array([72,176,206])*.6*k; a[...,3:]*=1-.72*k*np.clip(.6+(y[...,None]-118)/90,0,1.35); return Image.fromarray(np.clip(a,0,255).astype(np.uint8),'RGBA')
egy('m_auto_3.png','sm_auto.webp',420); egy('m_busz_0.png','sm_busz.webp',640); lap([f'm_teknos_{i}.png' for i in range(8)],'sm_teknos.webp',160); egy('m_repulo.png','sm_repulo.webp',620,rep)
lap([f'm_bic_{i}.png' for i in range(7)],'sm_bic.webp',230); lap([f'm_futo_{i}.png' for i in range(8)],'sm_futo.webp',230); lap([f'm_uszo_{i}.png' for i in range(8)],'sm_uszo.webp',200,viz)
B='/tmp/w/bl/'
L=Image.new('RGBA',(9*180,180))
for i,n in enumerate('fa jeg parafa alu vas rez olom viasz ko'.split()): L.paste(Image.open(B+f'k_{n}.png').resize((180,180),Image.LANCZOS),(i*180,0))
L.save(O+'d_kocka.webp',quality=86,method=6); print(vag(Image.open(B+'k_fa.png'),0))
for n in('merleg','pohar'):
    im=Image.open(B+n+'.png'); b=vag(im,2); im=im.crop(b); im=im.resize((im.width*2//3,im.height*2//3),Image.LANCZOS); im.save(O+f'd_{n}.webp',quality=86,method=6); print(n,im.size,b)
os.system(f'ls -la {O}s_* {O}sm_* {O}d_* | awk "{{print \\$5,\\$9}}" | sed "s#{O}##" | tr "\\n" " "')
o=Image.open(O+'sm_repulo.webp'); w=Image.new('RGB',(1300,520),(120,180,230)); w.paste(o,(0,0),o); o=Image.open(O+'sm_uszo.webp').convert('RGBA'); w.paste(Image.new('RGB',(1300,200),(79,180,208)),(0,240)); w.paste(o,(0,240),o); w.save('z.jpg')
# 1232b: a teknős lép (tek.py képei)
