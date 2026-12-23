try{global.PARKOK=require('vm').runInNewContext(require('fs').readFileSync('/tmp/sz/web/uj/park_adat.js','utf8')+';PARKOK');}catch(e){} // a lakóparkok ösvényei is benne vannak a gyalogúthálózatban
// hányszor ér össze két ember (0,45-nél közelebb a két középpont)
const T=require('/tmp/sz/terv.json'); T.FELULET=require('/tmp/sz/felulet_adat.js'); const G=require('/tmp/sz/utgraf.js').build(T), F=require('/tmp/sz/forgalom.js');
const f=F(G,T,{cars:60,peds:+(process.argv[2]||110),seed:+(process.argv[3]||7)}), pl=f.addPlayer(G.buildings.find(b=>b.nev==='Otthon').node); const cel=G.buildings.map(b=>b.node); let ci=0;
let parok=0, ossz=0, jat=0, regi=0, talalk=new Set(), ut=0, ugr=0; const el=new Map();
for(let i=0;i<18000;i++){ if(!pl.path&&pl.pending==null) f.goTo(pl,cel[(ci+=7)%cel.length]); f.step(.05); if(i<600)continue; const v=f.peds.filter(p=>p.pos);
 v.forEach(p=>{const e=el.get(p.id); if(e){const d=Math.hypot(p.pos[0]-e[0],p.pos[1]-e[1]); if(d>ugr)ugr=d;} el.set(p.id,p.pos.slice());}); f.peds.forEach(p=>{if(!p.pos)el.delete(p.id)});
 for(let a=0;a<v.length;a++)for(let b=a+1;b<v.length;b++){const d=Math.hypot(v[a].pos[0]-v[b].pos[0],v[a].pos[1]-v[b].pos[1]), r=Math.hypot(v[a].p[0]-v[b].p[0],v[a].p[1]-v[b].p[1]); if(r<.45)regi++; if(d<1.6){ossz++; talalk.add(v[a].id+'-'+v[b].id);} if(d<.45){parok++; if(v[a].player||v[b].player)jat++;}}}
console.log('közel haladó (képkocka)',ossz,'| kikerülés NÉLKÜL egymásban lenne',regi,'| most egymásban',parok,'(ebből a gyerek',jat+')','| legnagyobb lépés',ugr.toFixed(2));
