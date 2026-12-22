# python3 csarnok.py '[[px,pz,cy,pitch,dist], ...]' [w h] : képek a reptér csarnokáról
import sys,json,subprocess
L=json.loads(sys.argv[1]); st=[["n","const b={nev:'Repülőtér',p:[0,0],rot:0,node:VAROS.homeB.node};VAROS.jatek.zar();const t0=performance.now();await VAROS.belso.nyit('repter',b);const K=VAROS.belso.K;K.p=[-1.4,-1.3];for(let i=0;i<40;i++)VAROS.belso.kep(.1,1000+i*100);return [VAROS.renderer.info.render.triangles,VAROS.renderer.info.render.calls,Math.round(performance.now()-t0)]",None]]
for i,q in enumerate(L):
    a=','.join(map(str,q)); st.append([f"c{i}",f"const [px,pz,cy,pi,di,tt]=[{a}];const B=VAROS.belso,K=B.K;K.p=[px,pz];K.ut=null;K.cy=cy;K.yaw=cy+Math.PI;K.pitch=pi;K.dist=di;for(let i=0;i<14;i++)B.kep(.2,(tt||9)*1000+i*20);","vaszon"])
subprocess.run(['python3','/tmp/sz/kep.py',json.dumps(st),'uj/varos3d.html']+(sys.argv[2:4] if len(sys.argv)>3 else ['1280','720']))
