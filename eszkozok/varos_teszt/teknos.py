import sys; sys.path.insert(0,'/tmp/w/p32'); src=open('/tmp/w/p32/matrica2.py').read().split('with sync_playwright')[0]; exec(src)
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist']); pg=b.new_page(); er=[]; pg.on('pageerror',lambda x:er.append(str(x)[:300]))
    pg.goto(U+'modell_proba.html'); pg.wait_for_function('window.READY===true'); pg.evaluate(KET)
    print(pg.evaluate("""()=>{const m=TS.K.uj('teknos'),ki=[];m.updateMatrixWorld(true);m.traverse(o=>{if(o.isMesh){const g=o.geometry;g.computeBoundingBox();ki.push([o.type,g.attributes.position.count,!!g.index,g.boundingBox.min.toArray(),g.boundingBox.max.toArray(),o.scale.toArray(),Object.keys(g.attributes)]);}});m.rotation.y=Math.PI/2;TS.s.add(m);window.M=m;const B=new TS.THREE.Box3().setFromObject(m);window.L=(B.max.x-B.min.x)*1.22;
      window.TH={x:.42,y:.43,zf:.34,zh:-.33,hip:.19,st:.09,em:.055,fej:.42};const g=(m.isMesh?m:m.children[0]).geometry,P=g.attributes.position,h={};for(let i=0;i<P.count;i++)if(P.getY(i)<.03){const k=P.getX(i).toFixed(1)+','+P.getZ(i).toFixed(1);h[k]=(h[k]||0)+1;}return JSON.stringify([ki,h]);}"""))
    for i in range(8):
        ossze(pg.evaluate("""f=>{const o=M.isMesh?M:M.children[0],g=o.geometry,P=g.attributes.position;if(!window.P0)window.P0=P.array.slice();const S=(a,b,x)=>{x=Math.min(1,Math.max(0,(x-a)/(b-a)));return x*x*(3-2*x);};
          const TH=window.TH;for(let i=0;i<P.count;i++){let x=P0[i*3],y=P0[i*3+1],z=P0[i*3+2];const bb=TH;
            const ax=Math.abs(x)/bb.x,yy=y/bb.y; for(const [q,o1] of [[bb.zf,0],[bb.zh,.5]]){const ph=(f+o1+(x>0?0:.5))%1,w=S(.15,.21,Math.abs(x))*S(.19,.09,y)*S(.17,.11,Math.abs(z-q));if(w<=0)continue;
              /* 60% támasz (hátra), 40% lendítés előre */ const t=ph<.6?1-2*ph/.6:-1+2*(ph-.6)/.4,em=ph<.6?0:Math.sin((ph-.6)/.4*Math.PI);const le=Math.min(1,Math.max(0,(bb.hip-y)/bb.hip));z+=w*le*t*bb.st;y+=w*em*bb.em*le;}
            if(z>bb.fej){const k=S(bb.fej,bb.fej*1.4,z);y+=k*.012*Math.sin(f*4*Math.PI);z+=k*.012*Math.cos(f*4*Math.PI);}
            P.setXYZ(i,x,y,z);}P.needsUpdate=true;return KET([M],L,-.06*L,.72*L,560,437,.10,.18);}""",i/8)) .save(f'/tmp/w/p32/m_teknos_{i}.png') if i or True else 0
    print(er)
