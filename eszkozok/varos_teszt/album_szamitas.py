# mennyi érme kell egy albumhoz – a valódi tasak.py szabályaival: python3 album_szamitas.py
import sys, random, statistics as st; sys.path.insert(0,'/mnt/user-data/uploads/TutorIA'); sys.path.insert(0,'/tmp/claude-0/run'); sys.path.insert(0,'/tmp/sz2/hang')
import kartyak, tasak
ES={'artistica_albeniz','artistica_falla','artistica_goya','artistica_sorolla','artistica_velazquez','efisica_coubertin','lengua_cervantes','lengua_nebrija','lengua_sorjuana','medio_cabrera','medio_cajal','medio_elhuyar','medio_mutis','medio_peral'}
def kesz(k): u=kartyak.kartya_utvonal(k); return '/es/' not in u or any(x in u for x in ES)
tasak.kep_letezik=lambda k,s=None: kesz(k); tasak.arany_letezik=lambda k,s=None: kesz(k)
def egy(o,t='harom',seed=0):
    r=random.Random(seed); van=set(); T=tasak.tasak_by_id(t); K=[k['id'] for k in tasak.kesz_kartyak(o)]; N=len(K); kolt=tas=ing=0; sima=None
    while tas<4000:
        if ing: ing-=1; l=tasak.huzas(o,van,tasak.INGYEN_TASAK,rnd=r)
        else: kolt+=T['ar']; l=tasak.huzas(o,van,t,rnd=r)
        tas+=1; dup={}
        for k in l:
            a=tasak.kartya_azonosito(k,k.get('arany',False))
            if a in van: kolt-=tasak.DUPLA_ERME; dup[k['ritkasag']]=dup.get(k['ritkasag'],0)+1
            van.add(a)
        ing+=sum(n//tasak.DUPLA_HATAR for n in dup.values())
        if sima is None and len({a.split('#')[0] for a in van})==N: sima=(kolt,tas)
        if len(van)==2*N: return sima,(kolt,tas),N
    return sima,(kolt,tas,len(van)),N
if __name__=='__main__':
    for o in ('hu','es'):
        for t in ('egy','ketto','harom'):
            R=[egy(o,t,s) for s in range(200)]; N=R[0][2]; jo=[x for x in R if x[0] and len(x[1])==2]
            print(o,t,'ember',N,'kész futás',len(jo),'| minden arc megvan: érme',round(st.mean(x[0][0] for x in jo)) if jo else R[0],'tasak',round(st.mean(x[0][1] for x in jo)) if jo else '','| teljes album (sima+arany):',round(st.mean(x[1][0] for x in jo)) if jo else '','90%:',sorted(x[1][0] for x in jo)[int(len(jo)*.9)] if jo else '','tasak',round(st.mean(x[1][1] for x in jo)) if jo else '')
