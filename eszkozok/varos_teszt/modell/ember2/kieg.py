# kiegészítők: hátizsák, sapka, szemöldök, szempilla
from hajak import *
from scipy.spatial import cKDTree
CI=CSONT.index
def fuz(n,**k): return {a:np.full(n,float(b)) for a,b in k.items()}
def racs(P,zart=False,flip=False):   # P: (n,m,3) pontrács -> háló
    n,m=P.shape[:2]; T=[]
    for i in range(n-1):
        for j in range(m if zart else m-1): a=i*m+j;b=i*m+(j+1)%m; T+=[[a,b,a+m],[b,b+m,a+m]]
    T=np.array(T); return P.reshape(-1,3),(T[:,::-1] if flip else T)
def kifele_t(v,t,c):   # körüljárás kifelé
    n=normal(v,t); return t if ((v-c)*n).sum(1).mean()>0 else t[:,::-1]
def szuper(c,r,e1=.45,e2=.45,n=14,m=22,torz=None):   # lekerekített doboz (szuperellipszoid)
    f=lambda x,e:np.sign(x)*np.abs(x)**e; u=np.linspace(-np.pi/2,np.pi/2,n); w=np.linspace(-np.pi,np.pi,m,endpoint=False); U,W2=np.meshgrid(u,w,indexing='ij'); P=np.stack([r[0]*f(np.cos(U),e1)*f(np.sin(W2),e2),r[1]*f(np.sin(U),e1),r[2]*f(np.cos(U),e1)*f(np.cos(W2),e2)],-1)
    if torz is not None: P=torz(P)
    v,t=racs(P+np.array(c),zart=True); t=kifele_t(v,t,np.array(c)); return v,t
def cso(L,r,m=6,zart=False,lap=None):   # cső egy vonal mentén; lap=(szélesség,vastagság,N-irányok): szalag
    L=np.asarray(L); n=len(L); T=(np.roll(L,-1,0)-np.roll(L,1,0)) if zart else np.gradient(L,axis=0); T/=np.linalg.norm(T,axis=1,keepdims=True); 
    if lap is None: N=np.cross(T,[0.03,1.,.02]); 
    else: N=lap[2]-T*(lap[2]*T).sum(1,keepdims=True)
    N/=np.maximum(np.linalg.norm(N,axis=1,keepdims=True),1e-9); B=np.cross(T,N); q=np.linspace(0,2*np.pi,m,endpoint=False); R=np.broadcast_to(np.asarray(r,float),(n,)) if lap is None else None
    if lap is None: P=L[:,None]+(np.cos(q)[None,:,None]*N[:,None]+np.sin(q)[None,:,None]*B[:,None])*R[:,None,None]
    else: s=np.broadcast_to(lap[0],(n,)); g=lambda x,e:np.sign(x)*np.abs(x)**e; P=L[:,None]+(g(np.sin(q),.6)[None,:,None]*N[:,None]*lap[1]/2+g(np.cos(q),.6)[None,:,None]*B[:,None]*s[:,None,None]/2)
    if zart: P=np.concatenate([P,P[:1]])
    v,t=racs(P,zart=True); mid=np.repeat(np.concatenate([L,L[:1]]) if zart else L,m,0); nn=normal(v,t); 
    if ((v-mid)*nn).sum(1).mean()<0: t=t[:,::-1]
    return v,t
def merev(v,t,csont,**k): w=np.zeros((len(v),len(CSONT))); w[:,CI(csont)]=1; return H(v,t,w,fuz(len(v),**k))
class Sugar:
    def __init__(s,h): s.m=trimesh.Trimesh(h.v,h.t,process=False); s.h=h
    def ki(s,o,d,hanyadik=0):   # a legkülső találat a sugár mentén
        loc,ri,ti=s.m.ray.intersects_location([o],[d],multiple_hits=True); 
        if not len(loc): return None
        q=((loc-o)@np.asarray(d)); i=np.argmax(q) if hanyadik==0 else np.argsort(q)[0]; return loc[i],s.m.face_normals[ti[i]]
def hatizsak(v,P,pol,lod=0):
    # a törzs felülete ujjak nélkül
    k=pol.w[:,[CI(x+o) for x in('felkar','felkarx') for o in 'BJ']].sum(1); jo=(k[pol.t].max(1)<.75); S=Sugar(H(pol.v,pol.t[jo],pol.w)); ym=P['mellkas'][1]; y1=P['nyak'][1]-.085; y0=P['medence'][1]+.085; ys=np.linspace(y0,y1,9); zz=[]
    for y in ys: r=S.ki([0.045,y,0.02],[0,0,-1.]); zz.append(r[0][2] if r else -.1)
    zh=np.array(zz); yc=(y0+y1)/2; hy=(y1-y0)/2; O=[]; n,m=(12,20) if lod==0 else (7,10)
    hat=lambda y:np.interp(y,ys,zh)-.004
    def torz(Q):   # a háti oldal a test ívét követi, alul teltebb
        y=Q[...,1]+yc; b=hat(np.clip(y,ys[0],ys[-1])); d=.150*(1-.22*sima(0,hy,Q[...,1])); t=(Q[...,2]/.5+1)/2; Q=Q.copy(); Q[...,2]=b-d*(1-t)+0*t; Q[...,0]*=1-.10*sima(0,hy,Q[...,1]); return Q
    a,t=szuper([0,yc,0],[.132,hy,.5],.38,.5,n,m,torz); O.append(merev(a,t,'mellkas',reg=16,u=0,q=.5,s=.5))
    zk=hat(yc)-.150
    def torz2(Q): Q=Q.copy(); Q[...,2]=zk+.030-.075*(1-(Q[...,2]/.5+1)/2)-.018*sima(.0,.09,-Q[...,1]); return Q
    a,t=szuper([0,y0+.105,0],[.104,.092,.5],.42,.5,n-3 if lod==0 else 6,m-2 if lod==0 else 9,torz2); O.append(merev(a,t,'mellkas',reg=17,u=0,q=.5,s=.5))
    if lod==0:
        # cipzár-ívek: a főrekeszen és a zseben
        q=np.linspace(-.12*np.pi,1.12*np.pi,26); L=np.stack([.128*np.cos(q)*(1-.06*np.clip(np.sin(q),0,1)),yc+.02+(hy-.018)*np.sin(q),np.zeros(26)],1); L[:,2]=hat(L[:,1])-.076; a,t=cso(L*[1.02,1,1],.0042,5); O.append(merev(a,t,'mellkas',reg=17,u=0,q=.2,s=.5))
        L=np.stack([np.linspace(-.080,.080,9),np.full(9,y0+.158),np.zeros(9)],1); L[:,1]+=.012*np.cos(L[:,0]/.080*1.4); L[:,2]=zk-.036+.02*np.abs(L[:,0]/.08)**3; a,t=cso(L,.0040,5); O.append(merev(a,t,'mellkas',reg=9,u=0,q=.4,s=.5))
        # fogantyú felül
        q=np.linspace(0,np.pi,9); L=np.stack([.030*np.cos(q),y1-.004+.034*np.sin(q),np.full(9,hat(y1)-.045)],1); a,t=cso(L,0,6,lap=(.014,.006,np.tile([0,0,1.],(9,1)))); O.append(merev(a,t,'mellkas',reg=17,u=0,q=.3,s=.5))
        # kulacs az oldalzsebben
        for sx in(1,):
            c=np.array([sx*.146,y0+.10,hat(y0+.1)-.070]); pr=[(0,.0),(.024,.002),(.027,.012),(.027,.095),(.022,.110),(.013,.116),(.013,.134),(.0,.136)]; q=np.linspace(0,2*np.pi,12,endpoint=False); Q=np.array([[[r*np.cos(x),y-.045,r*np.sin(x)] for x in q] for r,y in pr])+c; a,t=racs(Q,zart=True); t=kifele_t(a,t,c); g=merev(a,t,'mellkas',reg=9,u=0,q=.5,s=.5); g.a['reg'][60:]=17.; O.append(g)
            Q=np.array([[[.033*np.cos(x),y-.045,.033*np.sin(x)] for x in q] for y in(-.004,.045)])+c; a,t=racs(Q,zart=True); O.append(merev(a,kifele_t(a,t,c),'mellkas',reg=16,u=0,q=.3,s=.5))
    # vállpántok: a póló felszínén futó, puha szalag
    T=cKDTree(pol.v); ax=np.array([0,0,.012])
    for s in(1,-1):
        K=[];N=[]
        c=np.array([s*.090,P['vallB'][1]-.075,P['vallB'][2]-.005])
        for q in np.linspace(205,-22,17 if lod==0 else 9):
            d=np.array([-s*.10*max(0,-np.cos(q*G)),np.sin(q*G),np.cos(q*G)]); d/=np.linalg.norm(d); r=S.ki(c,d); 
            if r: K.append(r[0]);N.append(r[1])
        ys2=np.linspace(K[-1][1]-.018,y0+.030,10 if lod==0 else 6); b0=np.arctan2(K[-1][0],K[-1][2]-ax[2])/G*s; be=np.interp(np.linspace(0,1,len(ys2)),[0,.35,.7,1],[b0+1,62,98,140])
        for y,b in zip(ys2,be):
            d=np.array([s*np.sin(b*G),0,np.cos(b*G)]); r=S.ki([0,y,ax[2]],d)
            if r: K.append(r[0]);N.append(r[1])
        K=np.array(K);N=np.array(N)
        for _ in range(3): K[1:-1]=(K[1:-1]*2+K[:-2]+K[2:])/4; N[1:-1]=(N[1:-1]*2+N[:-2]+N[2:])/4
        N/=np.linalg.norm(N,axis=1,keepdims=True)
        for i in range(17 if lod==0 else 9):   # a simítás után vissza a felszín fölé
            d=K[i]-c; l=np.linalg.norm(d); r=S.ki(c,d/l)
            if r and np.linalg.norm(r[0]-c)+.0015>l: K[i]=r[0]+d/l*.0015
        K[0]+=[0,-.012,-.012]; m1=17 if lod==0 else 9; w=np.interp(np.arange(len(K)),[0,m1-3,m1+1,len(K)-1],[.042,.040,.022,.020]); a,t=cso(K+N*.0062,0,8 if lod==0 else 4,lap=(w,.0105,N)); dd,ii=T.query(a,k=3); W3=pol.w[ii].mean(1); g=H(a,t,W3,fuz(len(a),reg=17,u=0,q=.45,s=.5)); O.append(g)
    return ossze(O)
def hajsugar(F,hj):   # a haj külső sugara irányonként
    a,e,l=F.ae(hj.v); return a,e,l
def sapka(F,hj,lod=0,hatul=12):   # baseballsapka; a haj alatta lelapul (d2 = ehhez tartozó elmozdulás)
    pr=vonal([(0,40),(30,38),(55,30),(80,20),(110,(20+hatul)/2),(150,hatul),(180,hatul)]); h=.013; n,m=(9,30) if lod==0 else (5,14); A=np.linspace(-np.pi,np.pi,m,endpoint=False); Q=[]
    rs=lambda a,e:np.mean([F.r(a+x*G,np.clip(e+y*G,-1.3,1.5)) for x in(-26,-13,0,13,26) for y in(-20,-10,0,10,20)],axis=0)
    for i in range(n):
        q=i/(n-1); E0=pr(A)*(1-q)+np.pi/2*q; r=np.maximum(rs(A,E0)+.003,F.r(A,E0)-.002)+h+.010*np.sin(q*np.pi)*.9+.004*(1-q); Q.append(F.c+np.stack([np.sin(A)*np.cos(E0),np.sin(E0),np.cos(A)*np.cos(E0)],-1)*r[:,None])
    Q=np.array(Q); a,t=racs(Q,zart=True); t=kifele_t(a,t,F.c); u=np.tile((A+np.pi)/(2*np.pi),n); O=[merev(a,t,'fej',reg=16,q=.5,s=.5,u=0)]; O[0].a['u']=u
    # belső szegély
    b=Q[0]; c2=b+(F.c-b)*.03+[0,.010,0]; a,t=racs(np.array([c2,b]),zart=True); O.append(merev(a,t,'fej',reg=17,q=.2,s=.5,u=0)); O.append(merev(a,t[:,::-1],'fej',reg=17,q=.2,s=.5,u=0))
    # simléder
    k=11 if lod==0 else 6; B=np.linspace(-62,62,k)*G; e0=pr(B); r=F.r(B,e0)+h+.004; p0=F.c+np.stack([np.sin(B)*np.cos(e0),np.sin(e0),np.cos(B)*np.cos(e0)],-1)*r[:,None]; L=[]
    for q in(np.linspace(0,1,5) if lod==0 else np.linspace(0,1,3)):
        ki=.078*np.cos(B/ (62*G)*np.pi/2)**.55; x=p0.copy(); x[:,2]+=q*ki; x[:,1]-=q*ki*.20+ .010*q*(np.sin(B)/np.sin(62*G))**2; x[:,0]*=1-.03*q; L.append(x)
    L=np.array(L); a,t=racs(L); nn=normal(a,t); t=t if nn[:,1].mean()>0 else t[:,::-1]; O.append(merev(a,t,'fej',reg=16,q=.5,s=.5,u=.02)); O.append(merev(a-[0,.0035,0],t[:,::-1],'fej',reg=17,q=.4,s=.5,u=.02))
    a,t=szuper(Q[-1].mean(0)+[0,.001,0],[.0085,.005,.0085],1,1,5,8); O.append(merev(a,t,'fej',reg=17,q=.6,s=.5,u=0))
    return ossze(O),pr
def lapul(F,hj,pr,h=.010):   # a haj csúcsainak elmozdulása, ha sapka van rajta
    a,e,l=F.ae(hj.v); k=sima(-34*G,-3*G,e-pr(a))*(hj.w[:,CI('copf')]<.05); cel=np.minimum(l,F.r(a,e)+h*np.clip((l-F.r(a,e))/.03,.25,1)); d=(hj.v-F.c)/l[:,None]*(cel-l)[:,None]*k[:,None]; return d
def szemoldok(v,P,k,lod=0):   # szemöldök: a homlok felszínén ülő, elvékonyodó sáv
    O=[]; t=harom(csoport('body')); jo=(fejsuly[t].min(1)>.9); S=Sugar(H(v,t[jo],SULY)); gy=k in('fiu','lany'); no=k in('lany','no','szoknyas')
    for g,s in(('helper-l-eye',1),('helper-r-eye',-1)):
        e=v[np.unique(harom(csoport(g)))]; c=e.mean(0); R=(e[:,0].max()-e[:,0].min())/2; n=9 if lod==0 else 5; q=np.linspace(0,1,n); x=c[0]+s*R*np.interp(q,[0,1],[-.98,1.42]); y=c[1]+R*(1.42 if gy else 1.28)+R*(.42 if not no else .50)*(np.sin(np.pi*(.12+.70*q))-.36)-R*.10*q; w=R*({'fiu':.36,'ferfi':.46}.get(k,.23))*np.interp(q,[0,.12,.6,1],[.72,1.,.82,.12]); a=[]
        for x0,y0,w0 in zip(x,y,w):
            for o in(-.5,0,.5):
                r=S.ki([x0,y0+o*w0,c[2]-.02],[0,0,1.]); p=r[0]+r[1]*(.0011 if o==0 else .0003); a.append(p)
        a=np.array(a).reshape(n,3,3); vv,t=racs(a); nn=normal(vv,t); t=t if nn[:,2].mean()>0 else t[:,::-1]; O.append(merev(vv,t,'fej',reg=15,u=0,q=.5,s=.5)); O[-1].a['u']=np.repeat(q,3)
    return ossze(O)
def pilla(v,D0,k):   # a felső szemhéj széle: vékony, elvékonyodó vonal (lányoknál kis ívvel a külső saroknál)
    t=harom(csoport('body')); jo=(fejsuly[t].min(1)>.9); B=trimesh.Trimesh(v,t[jo],process=False); kd=cKDTree(v[:13380]); no=k in('lany','no','szoknyas'); gy=k in('fiu','lany'); O=[]
    for g,s in(('helper-l-eye',1),('helper-r-eye',-1)):
        te=harom(csoport(g)); E=trimesh.Trimesh(v,te,process=False); e=v[np.unique(te)]; c=e.mean(0); R=np.linalg.norm(e-c,axis=1).mean(); xs=np.linspace(-.92,.94,31); ys=np.linspace(-.15,.95,56); zf=c[2]+.2; X,Y=np.meshgrid(xs,ys,indexing='ij'); O0=np.stack([c[0]+s*X.ravel()*R,c[1]+Y.ravel()*R,np.full(X.size,zf)],1); Dz=np.tile([0,0,-1.],(X.size,1))
        def elso(m): 
            z=np.full(X.size,-9.); loc,ri,_=m.ray.intersects_location(O0,Dz,multiple_hits=True); np.maximum.at(z,ri,loc[:,2]); return z.reshape(X.shape)
        zb,ze=elso(B),elso(E); nyit=ze>zb+.0001; L=[]
        for i,x in enumerate(xs):
            y=np.where(nyit[i])[0]
            if len(y)<2: continue
            j=y.max(); 
            if j+1<len(ys) and zb[i,j+1]>-5: L.append([c[0]+s*x*R,c[1]+(ys[j]+ys[j+1])/2*R,zb[i,j+1]])
        L=np.array(L)
        for _ in range(3): L[1:-1]=(L[1:-1]*2+L[:-2]+L[2:])/4
        n=13; q=np.linspace(0,len(L)-1,n); L=np.stack([np.interp(q,np.arange(len(L)),L[:,a]) for a in range(3)],1); u=np.linspace(0,1,n); w=R*(np.interp(u,[0,.25,.75,1],[.03,.085,.13,.06]) if no else np.interp(u,[0,.3,.8,1],[.02,.05,.06,.02])*(1.15 if gy else .9)); 
        if no: veg=L[-1]+np.array([s*R*.16,R*.10,-R*.05]); L=np.concatenate([L,[veg]]); w=np.append(w,R*.01); n+=1; u=np.linspace(0,1,n)
        T=np.gradient(L,axis=0); T/=np.linalg.norm(T,axis=1,keepdims=True); ki=(L-c)/np.linalg.norm(L-c,axis=1,keepdims=True); F2=np.array([0,1.,.25])-T*(T@np.array([0,1.,.25]))[:,None]; F2/=np.linalg.norm(F2,axis=1,keepdims=True); a0=L-F2*w[:,None]*.35+ki*.0002; a1=L+F2*w[:,None]*.35+ki*.0016; a2=L+F2*w[:,None]*1.0+ki*.0006; Vv=np.stack([a0,a1,a2],1); vv,tt=racs(Vv); nn=normal(vv,tt); tt=tt if nn[:,2].mean()>0 else tt[:,::-1]; h=merev(vv,tt,'fej',reg=11,u=0,q=.5,s=.5); _,ii=kd.query(np.repeat(L-[0,0,0],3,0),k=3); h.a['d0']=D0[ii].mean(1); O.append(h)
    return O
