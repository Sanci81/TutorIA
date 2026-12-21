const T=require('./terv.json'); T.FELULET=require('../../static/varos/uj/felulet_adat.js'); const G=require('../../static/varos/uj/utgraf.js').build(T);
console.log('élek',G.edges.length,'sávok',G.lanes.length,'csomópontok',G.J.length,'gyal.pont',G.walk.nodes.length);
console.log('HIBÁK',G.errors.length); G.errors.slice(0,30).forEach(e=>console.log(' -',e));
console.log('FIGY',G.warns.length); G.warns.slice(0,15).forEach(e=>console.log(' -',e));
G.bus.forEach((b,i)=>console.log('busz',b.nev,b.ok,b.path.length,'megálló',b.stops&&b.stops.length));
console.log('kanyar típusok', ['sav','kanyar','behajtas','kihajtas','gyuru'].map(t=>t+':'+G.lanes.filter(l=>l.type===t).length).join(' '));
