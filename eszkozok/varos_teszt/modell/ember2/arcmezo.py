# ARCMEZŐ (1232k): fajtánként 12 különböző arcforma (MakeHuman célformák, CC0) elmozdulása egy 3D-s rácson.
# A csúcsárnyaló a pont eredeti helye szerint olvassa: a bőr, a szemöldök, a szem és a haj együtt mozdul. Kimenet: arcmezo_adat.js
import sys,json,base64,zlib; sys.path.insert(0,'/tmp/mh')
import numpy as np
from alak import *
from scipy.spatial import cKDTree
GX,GY,GZ=26,32,24
def rassz(k,q,w):  # a kaukázusi alap w része helyett más alapforma
    g={'fiu':'male','lany':'female','ferfi':'male','no':'female'}[k]
    if k in('fiu','lany'): 
        b=.28 if k=='fiu' else .32
        return {f'macrodetails/caucasian-{g}-child':-(1-b)*w,f'macrodetails/{q}-{g}-child':(1-b)*w,f'macrodetails/caucasian-{g}-baby':-b*w,f'macrodetails/{q}-{g}-baby':b*w}
    return {f'macrodetails/caucasian-{g}-young':-w,f'macrodetails/{q}-{g}-young':w}
def oreg(k,w):
    if k in('fiu','lany'): return {}
    g={'ferfi':'male','no':'female'}[k]; return {f'macrodetails/caucasian-{g}-young':-w,f'macrodetails/caucasian-{g}-old':w}
H_=lambda n,w:{f'head/head-{n}':w}; N_=lambda n,w:{f'nose/nose-{n}':w}; C_=lambda n,w:{f'chin/chin-{n}':w}; M_=lambda n,w:{f'mouth/mouth-{n}':w}; F_=lambda n,w:{f'forehead/forehead-{n}':w}; B_=lambda n,w:{f'eyebrows/eyebrows-{n}':w}
K_=lambda n,w:lr('cheek','cheek-'+n,w); E_=lambda n,w:lr('eyes','eye-'+n,w); U_=lambda n,w:lr('ears','ear-'+n,w)
def ossz(*A):
    o={}
    for a in A:
        for n,w in a.items(): o[n]=o.get(n,0)+w
    return o
def formak(k):
    gy=k in('fiu','lany'); no=k in('no','lany'); j=.22 if gy else (.6 if no else 1.0); s=.48 if gy else .92
    return [
     ossz(H_('oval',.5*s),N_('scale-horiz-decr',.3)),
     ossz(rassz(k,'african',1.0),M_('lowerlip-volume-incr',.3*s),M_('scale-horiz-incr',.25*s)),
     ossz(rassz(k,'asian',1.0),H_('round',.3*s)),
     ossz(H_('square',.9*j),C_('width-incr',.6*j),C_('prominent-incr',.5*j),N_('hump-incr',.7*s),N_('scale-vert-incr',.35*s),B_('trans-down',.5*j)),
     ossz(H_('round',.9*s),H_('fat-incr',.65*s),K_('volume-incr',.9*s),N_('scale-vert-decr',.6*s),N_('point-up',.5*s),C_('height-decr',.5*s),E_('scale-decr',.2)),
     ossz(H_('rectangular',.8*s),H_('scale-vert-incr',.5*s),H_('scale-horiz-decr',.45*s),N_('scale-vert-incr',.75*s),N_('point-down',.55*s),C_('height-incr',.55*s),K_('volume-decr',.5*s),U_('scale-incr',.4)),
     ossz(H_('invertedtriangular',.9*s),K_('bones-incr',.9*s),C_('width-decr',.7*s),M_('scale-horiz-decr',.4*s),E_('corner2-up',.6),E_('scale-incr',.25),F_('scale-vert-incr',.4*s)),
     ossz(oreg(k,.45),N_('hump-incr',.8*s),N_('scale-depth-incr',.45*s),U_('wing-incr',.7),U_('scale-incr',.5),C_('cleft-incr',.6*j),M_('upperlip-volume-decr',.5*s)),
     ossz(H_('diamond',.9*s),K_('bones-incr',.7*s),K_('inner-decr',.4*s),B_('angle-up',.5),E_('push1-in',.4),N_('curve-convex',.5*s),C_('triangle',.5*s)),
     ossz(H_('oval',.4),M_('scale-horiz-incr',.7*s),M_('lowerlip-volume-incr',.6*s),M_('upperlip-volume-incr',.5*s),N_('scale-horiz-incr',.6*s),N_('nostrils-width-incr',.4*s),E_('trans-out',.35),K_('volume-incr',.4*s)),
     ossz(rassz(k,'african',.5),H_('triangular',.55*s),C_('jaw-drop-incr',.3*j),N_('point-width-incr',.4*s),K_('volume-incr',.35*s)),
     ossz(rassz(k,'asian',.5),H_('scale-horiz-incr',.35*s),N_('curve-concave',.6*s),N_('scale-depth-decr',.35*s),E_('corner2-up',.35),C_('prognathism-decr',.3*s),B_('trans-up',.5)),
    ]
import os
def van(t): 
    o={}
    for n,w in t.items():
        if os.path.exists(D+'targets/'+n+'.target'): o[n]=w
        else: print('NINCS',n)
    return o
KI={'q':80,'g':[GX,GY,GZ],'n':12,'f':{}}; puf=b''; 
for k in ['fiu','lany','ferfi','no']:
    A0=dict(ALAK[k]['t']); v0,P0=alak(k); 
    b=np.unique(harom(csoport('body'))); y1=v0[b,1].max()
    szem=np.unique(np.concatenate([harom(csoport('helper-l-eye')),harom(csoport('helper-r-eye'))])); pts=np.concatenate([b[fejsuly[b]>.02],szem])
    fp=v0[b[fejsuly[b]>.55]]; lo=np.array([fp[:,0].min()-.030,P0['nyak'][1]-.02,fp[:,2].min()-.045]); hi=np.array([fp[:,0].max()+.030,y1+.035,fp[:,2].max()+.020])
    gx=[np.linspace(lo[i],hi[i],n) for i,n in enumerate((GX,GY,GZ))]; Z,Y,X=np.meshgrid(gx[2],gx[1],gx[0],indexing='ij'); Q=np.stack([X,Y,Z],-1).reshape(-1,3)
    T=cKDTree(v0[pts]); dd,ii=T.query(Q,k=10); s=np.maximum(dd[:,:1]*.6,.0045); w=np.exp(-(dd**2-dd[:,:1]**2)/(2*s*s)); w/=w.sum(1,keepdims=True)
    fs=np.clip(fejsuly,0,1); fs[szem]=1; M=[]
    for t in formak(k):
        ALAK[k]['t']=ossz(A0,van(t)); v,P=alak(k); d=v-v0; d=d-(P['nyak']-P0['nyak']); d=d*(fs[:,None]**1.0); g=(d[pts][ii]*w[...,None]).sum(1); M.append(g)
    ALAK[k]['t']=A0; M=np.array(M); mx=np.abs(M).max()*1.001; M=M.reshape(12,GZ,GY,GX,3); M=(M+M[:,:,:,::-1]*np.array([-1,1,1]))/2; M=M[:,:,:,GX//2:]; q=np.round(M/mx*80).astype(np.int8); print(k,'max mm',round(mx*1000,1),[round(float(np.abs(m).max()*1000),1) for m in M],lo.round(3),hi.round(3))
    a=q; e=a.astype(np.int16); e[:,1:]-=a[:,:-1].astype(np.int16); dl=(e&255).astype(np.uint8); KI['f'][k]={'lo':lo.round(5).tolist(),'hi':hi.round(5).tolist(),'mx':round(float(mx),6),'o':len(puf)}; puf+=np.moveaxis(dl,-1,0).tobytes()
c=zlib.compress(puf,9)[2:-4]; KI['hossz']=len(puf)
open('/tmp/mh/arcmezo_adat.js','w').write('/* TutorIA Island – az arcok sokfélesége: 12 arcforma fajtánként, elmozdulási rács (alap: MakeHuman, CC0). Készítő: eszkozok/varos_teszt/modell/ember2/arcmezo.py */\nwindow.ARCMEZO = {fej: '+json.dumps(KI,separators=(',',':'))+', z: "'+base64.b64encode(c).decode()+'"};\n'); print(len(puf),len(c))
