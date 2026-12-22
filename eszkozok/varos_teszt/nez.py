import json,sys,subprocess
V={'ov':[[336,2.2,246],[345,2.5,200]],'utca':[[560,3,404],[620,3,372]],'lako':[[872,4,602],[905,2,572]],'fel':[[300,14,300],[345,2,222]],'part':[[268,4,470],[215,1,440]],'sik':[[322,1.9,262],[300,2.4,240]],'fout':[[470,3,420],[520,4,470]],'tenger':[[236,5,440],[150,0,430]]}
nm=sys.argv[1].split(','); ido=sys.argv[2] if len(sys.argv)>2 else '13'; pre=sys.argv[3] if len(sys.argv)>3 else ''
js="window.EPNEZ=(id,t,y,sz)=>{const b=VAROS.jatek.EPID[id],s=VAROS.STYLE[b.nev],r=b.rot+(sz||.45),D=(t||1.25)*Math.max(s.w,s.h*1.3)+7;return NEZ([b.p[0]+Math.sin(r)*(s.d/2+D*.8),y||4.5,b.p[1]+Math.cos(r)*(s.d/2+D*.8)],[b.p[0],s.h*.42,b.p[1]])};setIdo(%s);window.NEZ=(p,t)=>{const V=VAROS;V.kovet=true;V.figP[0]=(p[0]+t[0])/2;V.figP[1]=(p[2]+t[2])/2;V.lodFriss&&V.lodFriss();V.nagyFriss&&V.nagyFriss();V.lepes.forEach(f=>f(.016,performance.now()));V.camera.position.set(...p);V.camera.lookAt(...t);V.updateDyn();V.egMozog();V.camera.near=.3;V.camera.updateProjectionMatrix();V.renderer.render(V.scene,V.camera);return V.renderer.info.render.triangles};%s"%(ido,pre)
l=[]
for i,n in enumerate(nm):
    if n.startswith('@'): l.append([n[1:],(js if not i else '')+"return EPNEZ('%s')"%n[1:],'vaszon']); continue
    a=V.get(n) or json.loads(n.replace(';',','))
    l.append([n if n in V else 'n%d'%i,(js if not i else '')+'return NEZ(%s,%s)'%(json.dumps(a[0]),json.dumps(a[1])),'vaszon'])
r=subprocess.run(['timeout','290','python3','kep.py',json.dumps(l),'varos-uj?c=HU&g=4'],capture_output=True,text=True).stdout
print('\n'.join(x for x in r.split('\n') if x and not any(q in x for q in ('agent-proxy','accounts.','Allowed','If a host','Use the Read')))[:2500])
