const fs=require('fs'),vm=require('vm'); const src=['rejtely_adat.js','rejtely.js'].map(f=>fs.readFileSync('/tmp/sz/web/uj/'+f,'utf8'));
for(const ny of ['HU','ES'])for(let g=1;g<=(ny==='HU'?8:6);g++){
 const el=()=>({style:{},setAttribute(){},appendChild(){},classList:{}}); const w={}; w.window=w; w.Math=Math; w.Date=Date; w.document={createElement:el,head:el(),body:el(),querySelector:()=>null}; w.JATEK={i:ny==='ES'?1:0,g}; w.console=console;
 vm.createContext(w); src.forEach(s=>vm.runInContext(s,w)); const ids='konyvtar muzeum mozi zeneiskola muterem pekseg var kikoto'.split(' ');
 const V={kesz:[],lepes:[],figP:[0,0],G:{walk:{nodes:ids.map((_,k)=>[k*20,30])}},jatek:{A:{},EPID:Object.fromEntries(ids.map((x,k)=>[x,{node:k}])),add:el,ment(){},NEV:b=>'x',EMO:b=>'y'}}; w.VAROS_MODULOK.forEach(f=>f(V)); V.kesz.forEach(f=>f()); const P=V.rejtely.proba;
 const O={}; const ossz=new Set(); let hiba=[]; for(const ta of P.TARGY){const S=new Set(); let hossz=0; for(let i=0;i<6000;i++){V.jatek.A.rejtV=[]; const f=P.targyas(ta); if(ta!=='ma'||f.kulcs)S.add(f.kulcs||f.szov); else S.add(f.szov); const o=[f.jo].concat(f.rossz); if(o.length!==3||new Set(o.map(String)).size!==3||o.some(x=>x===undefined||x===''||String(x).includes('undefined')||String(x).includes('NaN')))hiba.push(ta+': '+f.szov.replace(/<[^>]*>/g,'')+' '+JSON.stringify(o)); if(/undefined|NaN|\{[kab]\}/.test(f.szov+(f.s||'')+(f.sk||'')))hiba.push('SZÖVEG '+f.szov+(f.s||'')+f.sk); hossz=Math.max(hossz,...o.map(x=>String(x).length));} O[ta]=S.size+'/'+hossz; S.forEach(x=>ossz.add(x));}
 console.log(ny,g,ossz.size,JSON.stringify(O),'HIBA',hiba.length,hiba.slice(0,3)); (global.OO=global.OO||{})[ny]=(OO[ny]||new Set()); ossz.forEach(x=>OO[ny].add(x));
 if(process.argv[2]==ny+g)for(const ta of P.TARGY)for(let i=0;i<4;i++){const f=P.targyas(ta);console.log(ta,'|',f.szov.replace(/<[^>]*>/g,' '),'|',f.jo,'|',f.rossz.join(' / '),'|',f.s||f.sk);}
}
for(const n in OO)console.log(n,'összes különböző feladat:',OO[n].size);
