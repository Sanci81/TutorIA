# python3 utcanez.py ki.jpg "x,z,irányfok,mag;…" [óra]: a gyerek szemmagasságából (vagy magasabbról) az utca
import sys,json,subprocess
P=[list(map(float,a.split(','))) for a in sys.argv[2].split(';')]
J=[{"n":"u","ora":float(sys.argv[3]) if len(sys.argv)>3 else 11,"js":"","elo":2,"kam":"u=>{const V=VAROS,P=%s[Math.round(u)];const N=V.G.walk.nodes;let bi=0,bd=1e9;N.forEach((n,i)=>{const d=Math.hypot(n[0]-P[0],n[1]-P[1]);if(d<bd){bd=d;bi=i}});V.jatek.tedd(bi);V.updatePlayer(.1);V.fig.visible=false;const a=P[2]*Math.PI/180,y=V.alapY(P[0],P[1])+P[3];const K=[P[0],y,P[1]],C=[P[0]+Math.sin(a)*10,y-(P[4]||0),P[1]+Math.cos(a)*10];V.camera.position.set(...K);V.camera.lookAt(...C);V.camera.updateMatrixWorld(true);return [...K,...C]}"%json.dumps(P),"u":list(range(len(P)))}]
json.dump(J,open('/tmp/w/un.json','w')); print(subprocess.run(['python3','/tmp/w/fot.py',sys.argv[1],'/tmp/w/un.json'],capture_output=True,text=True).stdout[-500:])
