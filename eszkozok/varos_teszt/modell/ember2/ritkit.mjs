// node ritkit.mjs be.bin ki.bin : [nv,ni,na,cel(index),sloppy] f32 poz, f32 attr(na), f32 attrsúly(na), u8 zár, u32 index
import fs from 'fs'; import {MeshoptSimplifier as S} from '/tmp/mo/node_modules/meshoptimizer/meshopt_simplifier.js';
await S.ready; const b=fs.readFileSync(process.argv[2]); const ab=b.buffer.slice(b.byteOffset,b.byteOffset+b.length); const h=new Uint32Array(ab,0,5); const [nv,ni,na,cel,sl]=h; let o=20; const P=new Float32Array(ab.slice(o,o+nv*12));o+=nv*12; const A=new Float32Array(ab.slice(o,o+nv*na*4));o+=nv*na*4; const W=[...new Float32Array(ab.slice(o,o+na*4))];o+=na*4; const L=new Uint8Array(ab.slice(o,o+nv));o+=nv; const I=new Uint32Array(ab.slice(o,o+ni*4));
let r; if(sl) r=S.simplifySloppy(I,P,3,null,cel,1.0); else r=S.simplifyWithAttributes(I,P,3,A,na,W,L,cel,1.0,[]);
const q=r[0]; fs.writeFileSync(process.argv[3],Buffer.from(q.buffer,q.byteOffset,q.byteLength)); console.log(ni/3,'->',q.length/3,'hiba',r[1].toFixed(4));
