from haj import *
RITKIT=[None]
def alap(F,hv,h,lod=0):   # közepes távolságban vastagabb alapréteg, hogy a ritkább tincsek közt ne legyen sötét rés
    k=sapkaalap(F,hv,h*(1 if lod==0 else 1.35))
    if lod: k.a['q'][:]=.52; k.a['s'][:]=.5
    return RITKIT[0](k,[760,230][lod],nw=.35) if RITKIT[0] else k
def csucs(F,a,fok,e0=72):   # a hajörvény körüli kör egy pontja (a = irány, fok = távolság)
    p=F.ir(np.pi,e0*G); x=np.array([1.,0,0]); z=np.cross(x,p); d=p*np.cos(fok*G)+(x*np.sin(a)+z*np.cos(a))*np.sin(fok*G); return np.arctan2(d[0],d[2]),np.arcsin(np.clip(d[1],-1,1))
sg=lambda a:np.sign(np.sin(a))
HV_FIU=[(0,41),(22,42),(42,37),(56,24),(66,8),(74,-8),(82,-12),(88,2),(98,14),(112,10),(124,-10),(140,-30),(160,-38),(180,-40)]
HV_LANY=[(0,43),(22,43),(42,37),(56,24),(66,9),(75,-6),(83,-9),(89,3),(98,14),(112,10),(124,-12),(140,-33),(160,-41),(180,-43)]
def fiu(F,lod=0):
    JIT[0]=1 if lod==0 else .3; r=RK(4); hv=vonal(HV_FIU); O=[]; S=(8,10) if lod==0 else (5,6); nx=5 if lod==0 else 3; f=1 if lod==0 else .72; fw=1/f*(1 if lod==0 else 1.12)
    le=lambda e0,tul:((lambda a:(a,e0*G)),(lambda a:(a+.05*sg(a),float(hv(a))-tul*G)))
    kw=dict(nx=nx)
    O+=sor(F,round(17*f),78*G,282*G,*le(18,2),(.004,.012,.003),.036*fw,r,iv=.02,seg=S[0],**kw)
    O+=sor(F,round(17*f),70*G,290*G,*le(40,-12),(.007,.019,.007),.044*fw,r,iv=.03,seg=S[0],**kw)
    O+=sor(F,round(14*f),62*G,298*G,lambda a:(a,64*G),lambda a:(a+.10*sg(a),max(float(hv(a)),-12*G)+22*G),(.012,.025,.012),.052*fw,r,iv=.04,seg=S[0],**kw)
    O+=sor(F,round(9*f),-66*G,66*G,lambda a:(a*1.1,64*G),lambda a:(a+.30,float(hv(a))-(7+5*np.cos(a*1.4))*G),(.012,.030,.013),.046*fw,r,iv=-.10,seg=S[1],ta=(.6,1,.06),vegj=.12,**kw)
    O+=sor(F,round(8*f),-58*G,60*G,lambda a:(a*1.5+.1,80*G),lambda a:(a+.42,float(hv(a))+4*G),(.014,.038,.018),.050*fw,r,iv=-.12,seg=S[1],ta=(.6,1,.06),vegj=.10,**kw)
    O+=sor(F,round(11*f),0,2*np.pi,lambda a:(np.pi,72*G),lambda a:csucs(F,a,44),(.024,.036,.017),.056*fw,r,iv=.16,seg=S[0],zart=True,**kw)
    return ossze([alap(F,hv,.007,lod),halo(O,F)])
def ferfi(F,lod=0):
    JIT[0]=1 if lod==0 else .3; r=RK(9); hv=vonal([(0,46),(18,45),(38,42),(52,30),(62,12),(70,-6),(80,-12),(87,2),(98,16),(112,12),(124,-8),(140,-28),(160,-36),(180,-38)]); O=[]; S=(6,9) if lod==0 else (4,5); nx=5 if lod==0 else 3; f=1 if lod==0 else .7; fw=1/f*(1 if lod==0 else 1.12); kw=dict(nx=nx)
    le=lambda e0,tul:((lambda a:(a,e0*G)),(lambda a:(a+.04*sg(a),float(hv(a))-tul*G)))
    O+=sor(F,round(16*f),74*G,286*G,*le(24,0),(.006,.0125,.0035),.038*fw,r,iv=.02,seg=S[0]+1,bulge=.24,vegj=.14,ta=(.6,1.,.12),**kw)
    O+=sor(F,round(15*f),66*G,294*G,*le(48,-10),(.010,.0185,.008),.046*fw,r,iv=.03,seg=S[0]+1,bulge=.24,vegj=.16,ta=(.6,1.,.10),**kw)
    # felül hosszabb, oldalra fésült, választékkal a jobb oldalon
    O+=sor(F,round(8*f),-34*G,62*G,lambda a:(a*.55-.55,(70-8*np.cos(a))*G),lambda a:(a+.62,float(hv(a))+(3+7*max(0,np.cos(a)))*G),(.016,.032,.012),.046*fw,r,iv=-.30,seg=S[1],ta=(.6,1,.10),bulge=.24,**kw)
    O+=sor(F,round(9*f),20*G,160*G,lambda a:(-.55-.3*a,78*G),lambda a:(a+.10,(34-10*np.sin(a))*G),(.018,.026,.012),.050*fw,r,iv=-.06,seg=S[1],bulge=.22,**kw)
    O+=sor(F,round(5*f),-62*G,-26*G,lambda a:(a,64*G),lambda a:(a-.08,float(hv(a))+4*G),(.008,.012,.006),.040*fw,r,seg=S[0],bulge=.2,**kw)
    O+=sor(F,round(10*f),96*G,280*G,lambda a:(a,66*G),lambda a:(a+.06*sg(a),20*G),(.012,.0235,.009),.050*fw,r,iv=.04,seg=S[0]+1,bulge=.24,vegj=.18,ta=(.6,1.,.08),**kw)
    O+=sor(F,round(9*f),62*G,298*G,lambda a:(np.pi,74*G),lambda a:csucs(F,a,46,74),(.019,.0275,.012),.052*fw,r,iv=.12,seg=S[0]+1,bulge=.24,vegj=.12,ta=(.5,1.,.08),**kw)
    return ossze([alap(F,hv,.005,lod),halo(O,F)])
def hatra(F,hv,T,r,S,nx,f,n=(26,14),h=(.0025,.012,.016),kizar=None,k0=(0,360)):   # hátrafésült haj egy kötéspont felé
    ta,te=T; fw=1/f*(1 if f==1 else 1.12); O=[]
    for m,(db,emel,w) in enumerate(((n[0],0.,.034),(n[1],.007,.046))):
        for i in range(round(db*f)):
            a=(k0[0]+(k0[1]-k0[0])*(i+.5+m*.5)/round(db*f))*G; a=(a+np.pi)%(2*np.pi)-np.pi; e0=float(hv(a))+(1.0 if m==0 else 12)*G
            if kizar and kizar(a,m): continue
            O+=sor(F,1,a,a,lambda x:(x,e0),lambda x:(ta+.05*(r.random()-.5),te+.05*(r.random()-.5)),(h[0]+emel*.6,h[1]+emel,h[2]),w*fw,r,iv=(.10*sg(a) if abs(a)>1.6 else -.06*sg(a)),seg=S,ta=(.55,1.,.42),vegj=0,nx=nx,bulge=.24)
    return O
def gumi(p,ir,R,r2,n=14,m=6,reg=10,csont='fej'):   # hajgumi: gyűrű
    ir=ir/np.linalg.norm(ir); a=np.cross(ir,[0,1.,.1]); a/=np.linalg.norm(a); b=np.cross(ir,a); V=[];T=[];N=[]
    for i in range(n):
        t=2*np.pi*i/n; c=a*np.cos(t)+b*np.sin(t); rr=r2*(1+.14*np.cos(t*5))
        for j in range(m): q=2*np.pi*j/m; nn=c*np.cos(q)+ir*np.sin(q); V.append(p+c*R+nn*rr*np.array([1,1,1])); N.append(nn)
    for i in range(n):
        for j in range(m): A,B,C,D=i*m+j,i*m+(j+1)%m,((i+1)%n)*m+j,((i+1)%n)*m+(j+1)%m; T+=[[A,C,B],[B,C,D]]
    V=np.array(V);T=np.array(T);N=np.array(N)
    if ((normal(V,T)*N).sum(1)).mean()<0: T=T[:,::-1]
    w=np.zeros((len(V),len(CSONT))); w[:,CSONT.index(csont)]=1; k=len(V); return H(V,T,w,{'reg':np.full(k,float(reg)),'u':np.zeros(k),'q':np.full(k,.6),'s':np.full(k,.5),'nn':N})
def lany(F,lod=0):
    JIT[0]=1 if lod==0 else .3; r=RK(12); hv=vonal(HV_LANY); S=9 if lod==0 else 5; nx=5 if lod==0 else 3; f=1 if lod==0 else .7; fw=1/f*(1 if lod==0 else 1.12); O=[]; T=(np.pi,34*G)
    O+=hatra(F,hv,T,r,S,nx,f)
    # frufru: két oldalra nyíló, lágy
    O+=sor(F,round(8*f),-44*G,50*G,lambda a:(a*.55+.12,66*G),lambda a:(a*1.25+.10*np.sign(a),float(hv(a))-(13-4*abs(a))*G),(.010,.026,.010),.042*fw,r,iv=.05,seg=S+1 if lod==0 else S,ta=(.6,1,.05),vegj=.10,nx=nx)
    O+=sor(F,round(7*f),-60*G,66*G,lambda a:(a*.9+.1,80*G),lambda a:(a*1.2+.16*np.sign(a),float(hv(a))+3*G),(.014,.030,.016),.050*fw,r,iv=.06,seg=S,ta=(.6,1,.05),vegj=.10,nx=nx)
    # két kiszabadult tincs a fül előtt
    for q in(1,-1):
        A=F.p(q*62*G,30*G,.012); B=F.p(q*70*G,10*G,.016); C=F.p(q*74*G,-8*G,.014); D=F.p(q*72*G,-24*G,.013)+[0,-.006,0]; L=szabad(F,[A,B,C,D],S,None,r); O.append(tincs(F,L,.026*np.interp(np.linspace(0,1,S),[0,.3,.7,1],[.6,1,.8,.08]),None,r,nx=nx)+(r.random(),))
    fej=halo(O,F); al=alap(F,hv,.007,lod)
    # lófarok
    t0=F.p(*T,.020); ki=F.ir(np.pi,26*G); g=gumi(t0+ki*.006,ki,.017,.0095,n=14 if lod==0 else 8,m=6 if lod==0 else 4); O2=[]; N=round(13*f)
    for m,(db,R,w,hossz) in enumerate(((N,.030,.040,.235),(round(8*f),.014,.040,.250))):
        for i in range(db):
            t=2*np.pi*(i+.3*r.random())/db; c=np.array([np.cos(t),np.sin(t),0]); l=hossz*(1+.10*(r.random()-.5)); s=t0+ki*.012; b0=s+c*[1,.9,0]*.010; b1=s+np.array([c[0]*R*1.15,c[1]*R*.9+.014,-.040]); b2=s+np.array([c[0]*R*1.25,-.36*l+c[1]*R*.5,-.060-c[1]*R*.7]); b3=s+np.array([c[0]*R*1.0,-.72*l,-.056-c[1]*R*.55]); b4=s+np.array([c[0]*R*.25+.004,-l,-.040-c[1]*R*.15]); Sg=(11 if lod==0 else 6); L=szabad(F,[b0,b1,b2,b3,b4],Sg,None,r,.0015); kozep=lambda L,s=s:np.stack([L[:,0]-s[0],np.zeros(len(L))+.0001+np.maximum(0,L[:,1]-s[1]+.02),L[:,2]-(s[2]-.045)],1)
            O2.append(tincs(F,L,w*fw*np.interp(np.linspace(0,1,Sg),[0,.12,.5,.85,1],[.35,.8,1,.6,.06]),None,r,nx=nx,gome=kozep)+(r.random(),))
    fk=H(*[np.zeros((0,3)),np.zeros((0,3),int),np.zeros((0,len(CSONT)))]) ; V=[];C=[]
    cf=halo(O2,F,sima_n=0.)
    cf.w[:]=0; q=np.clip(cf.a['q']*2.2,0,1); cf.w[:,CSONT.index('copf')]=q; cf.w[:,CSONT.index('fej')]=1-q; lany.t0=t0
    return ossze([al,fej,g,cf])
def no(F,lod=0):   # vállig érő, hullámos haj oldalválasztékkal
    JIT[0]=1 if lod==0 else .3; r=RK(21); hv=vonal([(0,51),(14,49),(30,42),(44,34),(56,23),(66,9),(75,-6),(83,-9),(89,3),(98,14),(112,10),(124,-12),(140,-33),(160,-41),(180,-43)]); S=13 if lod==0 else 7; nx=5 if lod==0 else 3; f=1 if lod==0 else .68; fw=1/f*(1 if lod==0 else 1.12); O=[]; ny=F.P['nyak'][1]; va=-14*G
    def szal(a,ho,ki,e0,w,hh):   # a választéktól az oldalon le, majd szabadon a vállig
        q=1 if a>0 else -1; aa=abs(a); st=F.p(va*(1-min(1,aa/2.4))+a*.12,e0*G,.010); P1=F.p(a*.62,52*G,hh); P2=F.p(a*.92,20*G,hh+.004); P3=F.p(a,-6*G,hh+.008); y3=P3[1]; r0=np.array([np.sin(a),0,np.cos(a)]); y1=ho; k=P3-[0,0,0]
        P4=k+r0*ki+[0,(y1-y3)*.42,0]; P5=k+r0*(ki*.9)+[0,(y1-y3)*.78,0]; P6=k-r0*.012+[0,(y1-y3),0]; hul=.006*np.array([[0,0,0],[0,0,0],[0,0,0],[0,0,0],[1,0,0],[-1,0,0],[1,0,0]])*q; return szabad(F,np.array([st,P1,P2,P3,P4,P5,P6])+hul,S,None,r,.002)
    kozep=lambda L:np.stack([L[:,0]-F.c[0],np.maximum(0,L[:,1]-F.c[1]),L[:,2]-F.c[2]],1)
    for m,(db,hh,w,ho) in enumerate(((21,.010,.044,ny-.045),(17,.020,.048,ny-.030))):
        n=round(db*f)
        for i in range(n):
            a=(62+(298-62)*(i+.5*r.random()+.25)/n)*G; a=(a+np.pi)%(2*np.pi)-np.pi; L=szal(a,ho+.012*(r.random()-.5)+.02*np.cos(a),.010,66-6*m,w,hh); O.append(tincs(F,L,w*fw*np.interp(np.linspace(0,1,S),[0,.15,.6,.9,1],[.4,1,1,.6,.12]),None,r,nx=nx,gome=kozep)+(r.random(),))
    # az arcot keretező elülső tincsek
    for a,h1 in((52,.014),(40,.017),(-42,.016),(-56,.013)):
        q=np.sign(a); L=szabad(F,[F.p(va,70*G,.014),F.p(a*.45*G+va*.5,60*G,.022),F.p(a*1.02*G,38*G,h1+.006),F.p(q*68*G,12*G,h1),F.p(q*76*G,-14*G,h1+.004),F.p(q*78*G,-34*G,.030)+[0,-.030,0],F.p(q*76*G,-44*G,.028)+[0,-.075,0]],S,None,r,.001); O.append(tincs(F,L,.044*fw*np.interp(np.linspace(0,1,S),[0,.15,.6,.9,1],[.5,1,1,.6,.10]),None,r,nx=nx,gome=kozep)+(r.random(),))
    # fejtető a választék két oldalán
    O+=sor(F,round(8*f),30*G,180*G,lambda a:(va*(1-a/np.pi)+np.pi*(a/np.pi)*.0,(80-6*np.cos(a))*G),lambda a:(a,2*G),(.016,.0325,.006),.058*fw,r,seg=11 if lod==0 else 6,ta=(.6,1,.35),nx=nx,bulge=.24,vegj=.10)
    O+=sor(F,round(8*f),-40*G,-180*G,lambda a:(va*(1-abs(a)/np.pi),(80-6*np.cos(a))*G),lambda a:(a,2*G),(.016,.0325,.006),.058*fw,r,seg=11 if lod==0 else 6,ta=(.6,1,.35),nx=nx,bulge=.24,vegj=.10)
    h=halo(O,F,ketold=False,sima_n=.35); y=h.v[:,1]; k=sima(F.c[1]-.10,ny-.03,y)*.45; h.w[:]=0; h.w[:,CSONT.index('fej')]=1-k; h.w[:,CSONT.index('mellkas')]=k
    return ossze([alap(F,hv,.007,lod),h])
def szoknyas(F,lod=0):   # konty
    JIT[0]=1 if lod==0 else .3; r=RK(33); hv=vonal(HV_LANY); S=9 if lod==0 else 5; nx=5 if lod==0 else 3; f=1 if lod==0 else .7; fw=1/f*(1 if lod==0 else 1.12); T=(np.pi,30*G); O=hatra(F,hv,T,r,S,nx,f,n=(28,16),h=(.0025,.013,.018))
    O+=sor(F,round(6*f),-30*G,64*G,lambda a:(a*.5-.35,70*G),lambda a:(a*1.1+.42,float(hv(a))-(2-6*np.sin(a))*G),(.012,.026,.010),.044*fw,r,iv=-.12,seg=S,ta=(.6,1,.06),nx=nx)
    t0=F.p(*T,.014); ki=F.ir(np.pi,24*G); c=t0+ki*.030; x=np.array([1.,0,0]); z=np.cross(x,ki); O2=[]; n=round(12*f); Sg=9 if lod==0 else 5
    for i in range(n):
        t0a=2*np.pi*i/n; q=np.linspace(0,1,Sg); th=t0a+q*1.9; ph=np.pi*(.10+.80*q); R=.043; L=c+R*(np.sin(ph)[:,None]*(np.cos(th)[:,None]*x+np.sin(th)[:,None]*z)+np.cos(ph)[:,None]*ki*.85); O2.append(tincs(F,L,.034*fw*np.interp(q,[0,.3,.7,1],[.5,1,1,.6]),None,r,nx=nx,gome=lambda L:L-c,bulge=.22)+(r.random(),))
    kt=halo(O2,F,sima_n=0.); return ossze([alap(F,hv,.007,lod),halo(O,F),kt])
HAJAK={'fiu':fiu,'lany':lany,'ferfi':ferfi,'no':no,'szoknyas':szoknyas}

def tavoli(F,k):   # messziről: sima hajtömeg, kevés háromszöggel
    r=RK(3); hv=vonal({'fiu':HV_FIU,'ferfi':[(0,46),(18,45),(38,42),(52,30),(62,12),(70,-6),(80,-12),(87,2),(98,16),(112,12),(124,-8),(140,-28),(160,-36),(180,-38)]}.get(k,HV_LANY)); hv2=(lambda a:hv(a)-8*G*np.clip(np.cos(a),0,1)) if k in('fiu','lany') else hv; al=RITKIT[0](sapkaalap(F,hv2,.024 if k!='ferfi' else .015),130,nw=.3); al.a['s'][:]=.5; al.a['q'][:]=.6; O=[]
    if k=='lany':
        t0=F.p(np.pi,34*G,.020); 
        for i in range(4): t=np.pi/2*i+.4; c=np.array([np.cos(t),np.sin(t),0]); L=szabad(F,[t0+c*[.01,.01,0],t0+c*.03+[0,.0,-.045],t0+c*.03+[0,-.12,-.055],t0+c*.006+[0,-.24,-.04]],5,None,r); O.append(tincs(F,L,.055*np.array([.5,1,1,.7,.1]),None,r,nx=3,gome=lambda L:np.tile(c+[0,.2,-.3],(len(L),1)))+(.5,))
    if k=='no':
        ny=F.P['nyak'][1]
        for a in np.linspace(66,294,9): p=F.p(a*G,16*G,.022); p2=F.p(a*G,-8*G,.026); q=np.array([np.sin(a*G),0,np.cos(a*G)]); L=np.array([F.p(a*G,40*G,.020),p,p2,[p2[0]+q[0]*.004,ny+.05,p2[2]+q[2]*.004],[p2[0]-q[0]*.012,ny-.035,p2[2]-q[2]*.012]]); O.append(tincs(F,L,.088*np.array([.9,1,1,1,.7]),None,r,nx=3,bulge=.12,gome=lambda L:L-F.c*[1,0,1]-np.array([0,1.,0])*L[:,[1]])+(.5,))
    if k=='szoknyas': v,t=(lambda P:(P[0],P[1]))(gomb(F.p(np.pi,30*G,.014)+F.ir(np.pi,24*G)*.03,.045)); w=np.zeros((len(v),len(CSONT))); w[:,CSONT.index('fej')]=1; n=len(v); return ossze([al,H(v,t,w,{'reg':np.full(n,3.),'u':np.zeros(n),'q':np.full(n,.6),'s':np.full(n,.5),'nn':normal(v,t)})])
    return ossze([al]+([halo(O,F,sima_n=.4)] if O else []))
def gomb(c,r,n=5,m=8):
    V=[c+[0,r,0]]; T=[]
    for i in range(1,n):
        f=np.pi*i/n
        for j in range(m): q=2*np.pi*j/m; V.append(c+r*np.array([np.sin(f)*np.cos(q),np.cos(f),np.sin(f)*np.sin(q)]))
    V.append(c-[0,r,0]); V=np.array(V); z=len(V)-1
    for j in range(m): T.append([0,1+(j+1)%m,1+j]); T.append([z,z-m+j,z-m+(j+1)%m])
    for i in range(n-2):
        for j in range(m): a,b=1+i*m+j,1+i*m+(j+1)%m; T+=[[a,b,a+m],[b,b+m,a+m]]
    T=np.array(T); nn=normal(V,T); T=T if ((V-c)*nn).sum(1).mean()>0 else T[:,::-1]; return V,T
