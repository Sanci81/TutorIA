# hajak: python3 haj_kep.py [szög] – minden típus, közeli és közepes részletességben, adott irányból
import json,subprocess,sys,math
A=[float(x) for x in (sys.argv[1] if len(sys.argv)>1 else '170').split(',')]; F=[("fiu","#c08a45",1.26),("lany","#5d3a20",1.26),("ferfi","#c08a45",1.62),("no","#8a5a34",1.60),("szoknyas","#6a4224",1.60)]; L=[]
for a in A:
    for lod in ((0,1) if len(A)==1 else (0,)):
        for f,h,y in F: r=2.05; L.append([[{"fajta":f,"klip":"all","haj":h,"felso":"#4f86c6"}],[13,r*math.sin(math.radians(a)),y+.45,r*math.cos(math.radians(a)),0,y,0],lod])
subprocess.run(['python3','ember_kep.py','/tmp/sz/kk.jpg','400','400','5',json.dumps(L)])
