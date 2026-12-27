const fs=require('fs'),vm=require('vm'); const src=['rejtely_adat.js','rejtely.js'].map(f=>fs.readFileSync('/tmp/sz/web/uj/'+f,'utf8'));
for(const ny of ['HU','ES'])for(let g=1;g<=(ny==='HU'?8:6);g++){
 const el=()=>({style:{},setAttribute(){},appendChild(){},classList:{}}); const w={}; w.window=w; w.Math=Math; w.Date=Date; w.document={createElement:el,head:el(),body:el(),querySelector:()=>null}; w.JATEK={i:ny==='ES'?1:0,g}; w.console=console;
 vm.createContext(w); src.forEach(s=>vm.runInContext(s,w)); const ids='konyvtar muzeum mozi zeneiskola muterem pekseg var kikoto'.split(' ');
 const V={kesz:[],lepes:[],figP:[0,0],G:{walk:{nodes:ids.map((_,k)=>[k*20,30])}},jatek:{A:{},EPID:Object.fromEntries(ids.map((x,k)=>[x,{node:k}])),add:el,ment(){},NEV:b=>'x',EMO:b=>'y'}}; w.VAROS_MODULOK.forEach(f=>f(V)); V.kesz.forEach(f=>f()); const P=V.rejtely.proba;

 const n=t=>+String(t).replace(',','.'); let db=0,rossz=[],nem=new Map();
 for(let i=0;i<4000;i++){const f=(i%5===0&&g>=3)?P.ido():P.szamos(),t=f.szov.replace(/<[^>]*>/g,'').replace(/−/g,'-'),J=(t.match(/-?\d+(?:,\d+)?/g)||[]).map(n);let v=null;
  if(/egy sorba|forman una serie/.test(t)){const q=J.slice(0,4);v=(q[1]-q[0]===q[2]-q[1])?q[3]+q[1]-q[0]:(q[1]/q[0]===q[2]/q[1]?q[3]*q[1]/q[0]:NaN)}
  else if(/Hozzáadott|Le sumó/.test(t))v=J[1]-J[0]; else if(/Elvett|Le quitó/.test(t))v=J[1]+J[0];
  else if(/láda áll|En el almacén/.test(t)&&!/liter/.test(t))v=J[0]*J[1]; else if(/lábnyomot|huellas/.test(t))v=J[0]/J[1];
  else if(/legnagyobb|mayor/.test(t))v=Math.max(...[f.jo,...f.rossz].map(n)); else if(/terület|área/.test(t))v=J[0]*J[1]+' m²'; else if(/kerület|perímetro/.test(t))v=2*(J[0]+J[1])+' m';
  else if(/átlag|media/.test(t))v=(J[0]+J[1]+J[2])/3; else if(/jegy|entradas/.test(t))v=J[1]/J[0]*J[2]; else if(/dobókock|dado/.test(t))v=/hatost|un seis/.test(t)&&!/vagy|cinco/.test(t)?'1/6':/páros|par/.test(t)?'1/2':'1/3';
  else if(/liter|litros/.test(t))v=J[0]*J[1]*J[2]; else if(/perc|minutos/.test(t)){const m=t.match(/(\d+):(\d+).*?(\d+) (?:perc|minutos)/),q=+m[1]*60+ +m[2]+ +m[3];v=Math.floor(q/60)+':'+String(q%60).padStart(2,'0')}
  else {let m=(f.szov.match(/white-space:nowrap">(.*?)<\/b>/)||[])[1]; if(!m){nem.set(t.slice(0,40),1);continue} m=m.replace(/ = \?| → \?/g,'').replace(/−/g,'-').replace(/[·×]/g,'*').replace('²','**2').replace('³','**3');let q;
   if(q=m.match(/^(\d+)\/(\d+) (?:része ennek:|de) (\d+)/))v=q[3]*q[1]/q[2];else if((q=m.match(/(\d+)% ebből: (\d+)/))||(q=m.match(/el (\d+) % de (\d+)/)))v=q[1]*q[2]/100;else if(q=m.match(/^(\d)x \+ (\d+) = (\d+)/))v=(q[3]-q[2])/q[1];else if(q=m.match(/(\d+) (?:és|y) (\d+)\. /))v=Math.sqrt(q[1]**2+q[2]**2);else try{v=eval(m.replace(/^-(\d+)/,'(-$1)'))}catch(e){nem.set(m,1);continue}}
  db++; const jo=typeof v==='number'?Math.abs(n(f.jo)-v)<1e-9:String(f.jo)===String(v); if(!jo||f.rossz.some(x=>String(x)===String(f.jo)))rossz.push([t,f.jo,v]);}
 console.log(ny,g,'újraszámolt',db,'hibás',rossz.length,rossz.slice(0,3),[...nem.keys()].slice(0,3));}
