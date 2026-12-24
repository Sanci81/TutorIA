# IDŐS ARC: a MakeHuman (CC0) idős fejformája, elmozdulásként az alap arcunkhoz képest (csak arc és nyak, a szemgolyóhoz igazítva)
from alak import *
from ruha import *
from oltozet import sima
from scipy.spatial import cKDTree
def idos(k):
    A=ALAK[k]; g='male' if k=='ferfi' else 'female'; v,P=alak(k); t=dict(A['t']); 
    for n in list(t):
        if 'macrodetails' in n: del t[n]
    t.update({f'macrodetails/caucasian-{g}-old':1.,f'macrodetails/universal-{g}-old-averagemuscle-averageweight':1.}); t.update(lr('eyes','eye-bag-decr',.0)); t.update(lr('eyes','eye-scale-incr',.25))
    ALAK['_i']={**A,'t':t}; v2,P2=alak('_i'); del ALAK['_i']
    sz=[np.unique(harom(csoport(x))) for x in('helper-l-eye','helper-r-eye')]; c1=[(v[u].max(0)+v[u].min(0))/2 for u in sz]; c2=[(v2[u].max(0)+v2[u].min(0))/2 for u in sz]
    # eltolás és nyújtás: a két szem középpontja ugyanoda kerül; a fej közti dőlés elhanyagolható
    m1=(c1[0]+c1[1])/2; m2=(c2[0]+c2[1])/2; sk=(c1[0]-c1[1])[0]/(c2[0]-c2[1])[0]; w2=(v2-m2)*np.array([sk,sk,sk])+m1; d=w2-v; R=abs(c1[0][0])
    y=(v[:,1]-m1[1])/R; ax=np.abs(v[:,0])/R; z=(v[:,2]-m1[2])/R
    mask=sima(-3.6,-2.3,y)*(1-sima(1.6,2.5,y))*sima(-1.9,-.7,z)*np.clip(fejsuly*1.4,0,1)
    # a szemhéj maradjon a szemgolyón
    for c in c1: r=np.linalg.norm((v-c)*[1,1.2,1],axis=1)/R; mask*=.25+.75*sima(.42,.95,r)
    d=d*mask[:,None]; l=np.linalg.norm(d,axis=1); d*=np.minimum(1,.030/np.maximum(l,1e-9))[:,None]; return v,d
if __name__=='__main__':
    for k in('ferfi','no'): v,d=idos(k); print(k,'max mm',np.round(np.abs(d).max(0)*1000,1),'átlag',np.linalg.norm(d,axis=1)[np.linalg.norm(d,axis=1)>.0005].mean()*1000)
