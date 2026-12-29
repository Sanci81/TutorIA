# 1232n: MakeHuman (CC0) hajmodellek a saját fejekre illesztve → web/uj/haj_adat.js + haj.webp (atlasz: RGB = fényesség, A = átlátszóság)
import sys,json,base64,io; sys.path.insert(0,'/tmp/mh')
from alak import *
from PIL import Image
import trimesh
H='/tmp/mha/n_makehuman-data/package/public/data/proxies/hair/'
KELL={'ferfi':['short02','short03','short04','short01'],'fiu':['short02','short03','short01'],'no':['bob02','long01','ponytail01','Braid01'],'lany':['ponytail01','bob02','Braid01','long01']}
import glob
NEV=['short01','short02','short03','short04','bob02','long01','ponytail01','Braid01']
AT={n:(i%4,i//4) for i,n in enumerate(NEV)}; T=512; at=Image.new('RGBA',(4*T,2*T))
def tex(n):
    x=Image.open(glob.glob(H+n+'/textures/*diffuse.png')[0]).convert('RGBA').resize((T,T),Image.LANCZOS); a=np.asarray(x).astype(np.float32)/255
    al=a[...,3]; l=(a[...,:3]**2.2)@np.array([.3,.55,.15]); m=al>.6; 
    if n=='Braid01' : al=np.clip((a[...,:3].max(-1)-.035)*14,0,1) if al.min()>.99 else al
    m=al>.6; med=np.median(l[m]); hi=np.percentile(l[m],97); q=np.clip(l/med*.36,0,3); q=np.where(q>.36,.36+(q-.36)*min(1,.5/max(hi/med*.36-.36,1e-3)),q)
    # az átlátszó részek színét kitöltjük a széle színével (nincs sötét szegély)
    import cv2
    g=np.where(m,q,0).astype(np.float32); w=m.astype(np.float32); G=g.copy();W2=w.copy()
    for s in(3,9,27,81): b=cv2.GaussianBlur(g,(0,0),s); c=cv2.GaussianBlur(w,(0,0),s); G=np.where(W2>.02,G/np.maximum(W2,1e-4)*1,b/np.maximum(c,1e-5)) if False else np.where(W2>0,G,np.where(c>.004,b/np.maximum(c,1e-5),0)); W2=np.where((W2>0)|(c>.004),1,0)
    o=np.zeros((T,T,4),np.uint8); o[...,:3]=(np.clip(np.sqrt(np.clip(G,0,1)),0,1)*255)[...,None]; o[...,3]=np.clip(al*255,0,255); print(n,'med',med,'hi',hi,'alfa',al.mean()); return Image.fromarray(o)
def betolt(n):
    f=glob.glob(H+n+'/*.json'); f=[x for x in f][0]; d=json.load(open(f)); F=d['faces']; i=0; TR=[];TU=[]
    while i<len(F):
        t=F[i]; i+=1; q=4 if t&1 else 3; v=F[i:i+q]; i+=q
        if t&2: i+=1
        u=None
        if t&4: i+=1
        if t&8: u=F[i:i+q]; i+=q
        if t&16: i+=1
        if t&32: i+=q
        if t&64: i+=1
        if t&128: i+=q
        TR.append([v[0],v[1],v[2]]); TU.append([u[0],u[1],u[2]])
        if q==4: TR.append([v[0],v[2],v[3]]) if 0 else TR.append([v[0],v[2],v[3]]); TU.append([u[0],u[2],u[3]])
    if len(TU)!=len(TR): TU=TU[:len(TR)]
    return d,np.array(TR),np.array(TU),np.array(d['uvs'][0]).reshape(-1,2)
if __name__=='__main__':
    KI={'haj':{}}; B=bytearray()
    def tesz(a):
        while len(B)%4: B.append(0)
        o=len(B); B.extend(a.tobytes()); return [o,a.size]
    GEO={}
    for n in NEV:
        at.paste(tex(n),(AT[n][0]*T,AT[n][1]*T)); d,tr,tu,uv=betolt(n); key={}; idx=[]; vv=[]; uu=[]
        for a,b in zip(tr.ravel(),tu.ravel()):
            k=(int(a),int(b)); 
            if k not in key: key[k]=len(vv); vv.append(a); uu.append(uv[b])
            idx.append(key[k])
        uu=np.array(uu); uu=np.stack([(AT[n][0]+np.clip(uu[:,0],.002,.998))/4,1-(AT[n][1]+1-np.clip(uu[:,1],.002,.998))/2],1); GEO[n]=(d,np.array(vv),np.array(idx),uu); KI['haj'][n]={'uv':tesz((uu*65535).astype(np.uint16)),'ix':tesz(np.array(idx,np.uint16))}; print(n,len(vv),len(idx)//3)
    for k,L in KELL.items():
        v,P=alak(k); s=np.linalg.norm(v[np.unique(harom(csoport('helper-l-eye')))].mean(0)-v[np.unique(harom(csoport('helper-r-eye')))].mean(0))/np.linalg.norm(V0[np.unique(harom(csoport('helper-l-eye')))].mean(0)-V0[np.unique(harom(csoport('helper-r-eye')))].mean(0)); print(k,'arány',s)
        bt=harom(csoport('body')); fej=trimesh.Trimesh(v,bt[v[bt].min(1)[:,1]>P['nyak'][1]-.02],process=False); 
        for n in L:
            d,vv,ix,uu=GEO[n]; r=np.array(d['ref_vIdxs']); w=np.array(d['weights']); o=np.array(d['offsets']); q=(v[r]*w[...,None]).sum(1)+o*s
            if n in('short03','bob02','Braid01'):   # a frufru ne lógjon a szembe: a szemöldök fölé emelve, oldalt simán fut le
                e=v[np.unique(harom(csoport('helper-l-eye')))]; ec=e.mean(0); R=abs(ec[0]); yb=ec[1]+R*.62; gy=k in('fiu','lany'); sm=lambda a,b,x:(lambda t:t*t*(3-2*t))(np.clip((x-a)/(b-a),0,1)); m=sm(ec[2]-R*1.1,ec[2]-R*.35,q[:,2])*sm(R*2.55,R*1.75,np.abs(q[:,0])); al=np.minimum(q[:,1]-yb,0); q[:,1]-=al*m*.86; q[:,2]-=(q[:,1]>yb-.01)*m*0
            q=q[vv]; tt=ix.reshape(-1,3); N=normal(q,tt) ; N=N/np.maximum(np.linalg.norm(N,axis=1,keepdims=True),1e-9); c=np.array([0,P['fej'][1]+.09,v[:,2][np.abs(v[:,1]-P['fej'][1]-.1)<.03].mean()]); kf=q-c; kf/=np.linalg.norm(kf,axis=1,keepdims=True); N=np.where((N*kf).sum(1,keepdims=True)<0,-N,N); N=N*.45+kf*.55; N/=np.linalg.norm(N,axis=1,keepdims=True)
            lo,hi=q.min(0),q.max(0); KI['haj'][n].setdefault('f',{})[k]={'lo':lo.round(5).tolist(),'hi':hi.round(5).tolist(),'p':tesz(((q-lo)/(hi-lo)*65535).round().astype(np.uint16)),'n':tesz((N*127).round().astype(np.int8))}; print(' ',n,lo.round(3),hi.round(3))
    b=io.BytesIO(); at.save(b,'WEBP',quality=82,alpha_quality=80,method=6); print('webp KB',len(b.getvalue())//1024,'geo KB',len(B)//1024); at.save('/tmp/w/hajatlasz.png')
    KI['stil']={k:L for k,L in KELL.items()}
    open('/tmp/sz/web/uj/haj_adat.js','w').write('/* TutorIA Island – hajmodellek: MakeHuman alapcsomag (CC0), a saját fejekre illesztve (modell/ember2/hajuj.py). */\nwindow.HAJ_ADAT = '+json.dumps(KI,separators=(',',':'))+';\nwindow.HAJ_ADAT.b = "'+base64.b64encode(bytes(B)).decode()+'";\nwindow.HAJ_ADAT.kep = "data:image/webp;base64,'+base64.b64encode(b.getvalue()).decode()+'";\n')
