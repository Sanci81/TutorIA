# REMEGÉS-MÉRŐ: minden látszó ember kezének útja 30 kép/mp-cel; a hirtelen irányváltásokat keresi.  python3 remeg.py jelenet… 
import sys, json, os, collections
import film_vesz as FV, stub
from playwright.sync_api import sync_playwright
REC = """()=>{const EM=window.EMBER||VAROS.EM||VAROS.EMBER;const R=window.RM={k:[],EM};const m=(F,a,b,k,c)=>{const A=F.mats[a],B=F.mats[b],i=F.iz[c],p=q=>{const e=q.elements;return [e[0]*i.x+e[4]*i.y+e[8]*i.z+e[12],e[1]*i.x+e[5]*i.y+e[9]*i.z+e[13],e[2]*i.x+e[6]*i.y+e[10]*i.z+e[14]]};if(!A||!B)return null;const ix=window.EMBER_ADAT.fej.csont.indexOf(c),P=p(A[ix]),Q=p(B[ix]);return P.map((v,j)=>v+(Q[j]-v)*k)};
 const TT=VAROS.TOMBOK;for(const f in TT)for(const r of ['h','k','t']){const T=TT[f][r];if(!T||T._rm)continue;T._rm=1;const old=T.szinek,F=T.F;const an=T.mesh.geometry.attributes.an.array;const tk=T.kesz;T.kesz=function(n){if(R.be)for(let i=0;i<n;i++){const a=an[i*4],b=an[i*4+1],k=an[i*4+2],A=T.mesh.geometry.attributes.szA.array,M=T.mesh.instanceMatrix.array;R.kep.push([f,[A[i*4],A[i*4+1],A[i*4+2],A[i*4+3]].join('_')+'_'+T.mesh.geometry.attributes.szB.array[i*4],Math.floor(a/24*24),Math.floor(a/window.FRN),b,k,m(F,a,b,k,'kezB'),m(F,a,b,k,'kezJ'),M[i*16+12],M[i*16+14],r]);}return tk.call(this,n);};}}"""
if __name__ == '__main__':
    with sync_playwright() as p:
        port = int(os.environ.get('PORT', 8971)); stub.indit(port)
        for n in sys.argv[1:]:
            b, pg, e = FV.lap(p, port); FV.elo(pg, n)
            pg.evaluate("()=>{const V=VAROS,F0=Object.values(V.TOMBOK)[0].h.F;window.FRN=V.EMBERTAR.FR;window.KN=V.EMBERTAR.KLIP;window.RIX={};}")
            pg.evaluate("("+REC+")()"); pg.evaluate("()=>{RM.kep=[];RM.be=1}")
            H=collections.defaultdict(list)
            for f in range(120):
                pg.evaluate("([u,t])=>{window.U=u;RM.kep=[];if(window.KAM&&!V.belso.nyitva){KAM(u)};HANG(1/30,t)}",[f/120,9000+f*33.3])
                for r in pg.evaluate("()=>RM.kep.filter(r=>r[6])"): H[(r[0],r[1])].append((f,)+tuple(r[3:]))
            KN=pg.evaluate("KN"); ki=[]
            for k,L in H.items():
                D={}
                for x in L: D[x[0]]=x
                fs=sorted(D)
                for kz in (4,5):
                    jv=[]; sp=[]
                    for a in fs:
                        if a+1 in D and a+2 in D and D[a][1]==D[a+1][1]==D[a+2][1]:
                            P=[D[a+i][kz] for i in range(3)]; v1=[P[1][i]-P[0][i] for i in range(3)]; v2=[P[2][i]-P[1][i] for i in range(3)]
                            jv.append(sum((v2[i]-v1[i])**2 for i in range(3))**.5*900); sp.append(sum(q*q for q in v1)**.5*30)
                    if len(jv)>40: ki.append((round(sum(jv)/len(jv),1),round(max(jv),1),round(max(sp),2),KN[D[fs[5]][1]],k[0],'BJ'[kz-4],D[fs[5]][8]))
            ki.sort(reverse=True); print(n,len(ki)); [print('  gyorsulás átl/max m/s2, max seb m/s',x) for x in ki[:14]]; R=collections.defaultdict(list); [R[x[3]].append(x[0]) for x in ki]; print({k:round(sum(v)/len(v),1) for k,v in R.items()}); print(e[:2]); b.close()
