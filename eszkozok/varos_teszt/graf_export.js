// az úthálózat kiírása a felület-készítőnek
const path=require('path'), fs=require('fs'), T=JSON.parse(fs.readFileSync(process.argv[2])), G=require(path.resolve(process.argv[3])).build(T,null);
if(G.errors.length){console.error(G.errors);process.exit(1);}
const pl=p=>p.map(q=>[+q[0].toFixed(3),+q[1].toFixed(3)]);
fs.writeFileSync(process.argv[4],JSON.stringify({edges:G.edges.map(e=>({id:e.id,road:e.road,kind:e.kind,bike:e.bike,oneway:e.oneway,busz:e.busz,allomas:e.allomas,ovaros:e.ovaros,pl:pl(e.pl),full:pl(e.full),A:e.A,B:e.B})),lanes:G.lanes.map(l=>({type:l.type,pl:pl(l.pl)})),RB:G.RB.map(r=>({x:r.x,y:r.y,rx:r.rx,ry:r.ry,rot:r.rot})),J:G.J.map(j=>j.p)}));
