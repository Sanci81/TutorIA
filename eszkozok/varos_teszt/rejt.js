global.window={}; const D=require('/tmp/sz/web/uj/rejtely_adat.js');
for(const ny of ['HU','ES']){let hibak=[],db=0; const O={};
 D[ny].tabla.forEach((t,i)=>{const n0=t.q.slice(0,50); if(!D[ny].targy[t.t])hibak.push('nincs tárgy '+t.t);
  let k=0; if(t.f==='K'){const m=new Map(); t.c.forEach(([c,w])=>{if(!w.length||!c)hibak.push('üres '+n0);w.forEach(x=>{if(!x)hibak.push('üres szó '+n0);if(m.has(x))hibak.push('kétszer '+x+' '+n0);m.set(x,c);});k+=w.length;}); if(t.c.length<3){t.c.forEach(([c,w])=>{const m2=t.c.reduce((a,b)=>a+(b[0]!==c?b[1].length:0),0);if(m2<2)hibak.push('kevés rossz '+n0);});}
    if(/Hány szótagos/.test(t.q))t.c.forEach(([c,w])=>w.forEach(x=>{const v=(x.match(/[aáeéiíoóöőuúüű]/gi)||[]).length;if(v!==+c)hibak.push('szótag '+x+' '+v);}));}
  if(t.f==='P'){const A=new Set(),B=new Set();t.p.forEach(p=>{if(p.length!==2||!p[0]||!p[1])hibak.push('pár '+p);if(A.has(p[0]))hibak.push('a kétszer '+p[0]);if(B.has(p[1]))hibak.push('b kétszer '+p[1]);A.add(p[0]);B.add(p[1]);});k=t.p.length*(t.r?2:1);if(t.p.length<4)hibak.push('rövid '+n0);}
  if(t.f==='S'){if([t.q,t.jo,t.rossz[0],t.rossz[1],t.s].some(x=>!x))hibak.push('hiányos '+t.q);if(new Set([t.jo,...t.rossz]).size<3)hibak.push('azonos '+t.q);k=1;}
  db+=k; for(let g=t.a;g<=t.b;g++){(O[g]=O[g]||{});O[g][t.t]=(O[g][t.t]||0)+k;}});
 console.log(ny,'feladat (külön kérdés):',db,'hibák:',hibak); for(const g in O)console.log(' ',g,JSON.stringify(O[g]),Object.values(O[g]).reduce((a,b)=>a+b));}
