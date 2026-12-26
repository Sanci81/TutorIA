import numpy as np, io, base64, json
from PIL import Image
rg=np.random.default_rng(7)
def zaj(W,H,fx,fy,seed):
    r=np.random.default_rng(seed); g=r.random((fy,fx)); y=np.arange(H)/H*fy; x=np.arange(W)/W*fx
    yi=np.floor(y).astype(int); xi=np.floor(x).astype(int); fy_=y-yi; fx_=x-xi; s=lambda t:t*t*(3-2*t); a=s(fy_)[:,None]; b=s(fx_)[None,:]
    G=lambda j,i:g[np.ix_(j%fy,i%fx)]
    return (G(yi,xi)*(1-a)*(1-b)+G(yi,xi+1)*(1-a)*b+G(yi+1,xi)*a*(1-b)+G(yi+1,xi+1)*a*b)
def fz(W,H,fx,fy,seed,o=4): return sum(zaj(W,H,fx*2**k,fy*2**k,seed+k)*.5**k for k in range(o))/sum(.5**k for k in range(o))
ss=lambda a,b,x:(lambda t:t*t*(3-2*t))(np.clip((x-a)/(b-a),0,1))
def ment(C,Hh,n,q=84):
    a=io.BytesIO(); Image.fromarray((np.clip(C,0,1)*255).astype('uint8')).save(a,'WEBP',quality=68); b=io.BytesIO(); Image.fromarray((np.clip(Hh,0,1)*255).astype('uint8')).resize((512,Hh.shape[0]*512//Hh.shape[1])).save(b,'WEBP',quality=58); print(n,len(a.getvalue())//1024,len(b.getvalue())//1024); Image.fromarray((np.clip(C,0,1)*255).astype('uint8')).save(f'/tmp/w/kereg_{n}.png'); return ['data:image/webp;base64,'+base64.b64encode(v.getvalue()).decode() for v in (a,b)]
KI={}
# --- datolyapálma: levágott levéltövek pikkelyei
W=H=1024; NX,NY=7,18; pts=[]
for j in range(NY):
    for i in range(NX): pts.append(((i+(j%2)*.5+rg.uniform(-.10,.10))/NX,(j+rg.uniform(-.14,.14))/NY,rg.random(),rg.random()))
X,Y=np.meshgrid(np.arange(W)/W,np.arange(H)/H); wx=(fz(W,H,10,10,31)-.5)*.030; wy=(fz(W,H,10,10,41)-.5)*.022; Xw=X+wx; Yw=Y+wy
F1=np.full((H,W),9.);F2=F1.copy();DX=F1*0;DY=F1*0;V1=F1*0;V2=F1*0
for px,py,a,b in pts:
    dx=(Xw-px+.5)%1-.5; dy=(Yw-py+.5)%1-.5; u=np.abs(dx)*NX/.62; v=np.abs(dy)*NY/1.10; d=(u**1.25+v**1.25)**(1/1.25)
    m=d<F1; F2=np.where(m,F1,np.minimum(F2,d)); DX=np.where(m,dx*NX,DX); DY=np.where(m,dy*NY,DY); V1=np.where(m,a,V1); V2=np.where(m,b,V2); F1=np.where(m,d,F1)
el=F2-F1; rost=fz(W,H,14,120,51,3); rost2=fz(W,H,120,16,61,3); fin=fz(W,H,60,60,71,3)
test=ss(.02,.30,el); lej=np.clip(.5+DY*.55,0,1)  # lefelé kiáll
hh=test*(.40+.50*lej)+.10*(fin-.5)-.10*(1-test); vag=ss(.10,.42,el)*ss(.62,.20,np.abs(DY-.12)/.75)*(V2>.22)
base=np.stack([.47+.20*(V1-.5),.375+.16*(V1-.5),.275+.12*(V1-.5)],-1); C=base*(.72+.56*rost)[...,None]
vc=np.stack([np.full_like(F1,.70),np.full_like(F1,.575),np.full_like(F1,.42)],-1)*(.70+.60*fin)[...,None]*(.86+.28*V1)[...,None]; C=C*(1-.62*vag[...,None])+vc*.62*vag[...,None]
arny=1-ss(.0,.16,el); alul=ss(.25,-.55,DY)*(1-ss(.10,.34,el)); C*=(1-.78*arny)[...,None]; C*=(1-.42*alul)[...,None]; rs=arny*ss(.5,.72,rost2); C+=rs[...,None]*np.array([.22,.15,.09])
zu=ss(.56,.72,fz(W,H,4,4,81)); C=C*(1-.22*zu[...,None])+np.array([.50,.50,.42])*.22*zu[...,None]*(.6+.8*fin)[...,None]; KI['datolya']=ment(C,hh,'datolya')
# --- washingtonia / királynőpálma: szürke, repedezett, szabálytalan levélhegek
def szurke(seed,n,hegy,rep,szin,nev):
    W,H=1024,1536; r=np.random.default_rng(seed); X,Y=np.meshgrid(np.arange(W)/W,np.arange(H)/H); hull=(fz(W,H,5,4,seed+1)-.5)*.034+(fz(W,H,22,10,seed+5)-.5)*.010; Yw=(Y+hull)%1; gy=np.cumsum(r.uniform(.5,1.5,n)); gy=gy/gy[-1]; d=np.full((H,W),9.); fel=np.zeros((H,W)); idx=np.zeros((H,W))
    for k,g in enumerate(gy):
        q=(Yw-g+.5)%1-.5; m=np.abs(q)<np.abs(d); d=np.where(m,q,d); idx=np.where(m,k,idx)
    er=r.random(n)[idx.astype(int)]; tor=ss(.36,.58,fz(W,H,9,26,seed+11)+(er-.5)*.35); w=.0016+.0022*er
    ar=np.exp(-(d/w)**2)*tor; per=np.exp(-((d-.0062)/.0038)**2)*tor
    f=fz(W,H,46,7,seed+21,4); rp=1-ss(.0,.045+.03*fz(W,H,4,4,seed+31),np.abs(f-.5)); rp*=ss(.42,.62,fz(W,H,12,8,seed+37)); f2=fz(W,H,110,14,seed+43,3); rp2=(1-ss(0,.035,np.abs(f2-.5)))*.55
    fin=fz(W,H,90,120,seed+51,3); fo=fz(W,H,5,6,seed+61); szal=fz(W,H,150,10,seed+71,2)
    hh=.55+.16*(fo-.5)-.42*ar*hegy+.20*per*hegy-.50*rp*rep-.20*rp2*rep+.12*(fin-.5); C=np.array(szin)[None,None]*(.66+.44*fo+.26*(szal-.5)+.34*(fin-.5))[...,None]
    C=C*(1-.60*(ar*hegy)[...,None])+0; C+=(per*hegy*.085)[...,None]*np.array([1,.96,.88]); C*=(1-.62*rp*rep)[...,None]; C*=(1-.30*rp2*rep)[...,None]
    me=ss(.55,.75,fz(W,H,3,5,seed+81)); C=C*(1-.35*me[...,None])+np.array([.44,.33,.23])*.35*me[...,None]*(.6+.8*fin)[...,None]; zu=ss(.62,.76,fz(W,H,6,7,seed+91)); C=C*(1-.20*zu[...,None])+np.array([.55,.57,.48])*.20*zu[...,None]; KI[nev]=ment(C,hh,nev)
szurke(101,30,1.0,1.0,[.60,.535,.455],'washing'); szurke(303,17,.85,.45,[.615,.585,.53],'kiralyno')
open('/tmp/w/p32/kereg.json','w').write(json.dumps(KI))
