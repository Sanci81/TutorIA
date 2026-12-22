import json,subprocess,sys
G={"fiu":{"taska":"#f2a93a","felso":"#e8505f","also":"#35558f","haj":"#6a4224","cipo":"#3f6fa8","minta":24},"lany":{"taska":"#4aa6a0","felso":"#f2c02e","also":"#3b5270","haj":"#c08a45","cipo":"#d6455d","minta":32},"ferfi":{"minta":3},"no":{"felso":"#7fb069","haj":"#8a3a1e"},"szoknyas":{"felso":"#f2f0ea","also":"#c94f6d","haj":"#1b1410"}}
L=[]
for k,kl,t,ry in [("fiu","jar",0,.9),("fiu","jar",.25,.9),("fiu","huz",.1,1.9),("fiu","huz",.6,.3),("lany","huzall",.2,.5),("lany","fut",.05,1.2),("fiu","fut",.45,.6),("lany","orul",.25,.2),("ferfi","ul",.2,.7),("no","iszik",.5,.7),("ferfi","gitar",.2,.4),("szoknyas","fog",.2,.5),("ferfi","emel",.05,.2),("ferfi","emel",.35,.2),("ferfi","emel",.62,.2),("ferfi","vezet",.2,1.),("no","jar",.1,1.),("szoknyas","jar",.4,.6),("ferfi","jar",.6,.3),("no","tol",.3,1.1)]:
    o=dict(G[k],fajta=k,klip=kl,t=t,ry=ry); 
    if kl not in("jar","huz","huzall","fut","orul"): o.pop("taska",None)
    m=.76 if k in("fiu","lany") else 1; L.append([[o],[20,0.2*m,1.25*m,5.4*m,0,.92*m,0]])
sys.exit(subprocess.run(["python3","/tmp/sz/ember_kep.py",sys.argv[1],"330","430","7",json.dumps(L)]).returncode)
