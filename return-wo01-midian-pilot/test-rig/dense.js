// dense silhouette check on the two flagged shots: does anything solid cover more of the frame than before?
const R=require('./rig.js'),fs=require('fs');const {out,only}=R.args;const cams=JSON.parse(fs.readFileSync('sight-b0.json')).cams;
const near=at=>cams.find(c=>at.every((v,i)=>Math.abs(v-c[0][i])<.06));const L=[near([-21,3.5,47.5]),near([26,2.6,-1])];
(async()=>{const {b,p}=await R.open(R.save('s2_horeb'));await R.start(p);await R.step(p,40);
const r=await p.evaluate(([[o,d],W,H])=>{const c=new THREE.PerspectiveCamera(55,16/9,.1,400);c.position.fromArray(o);c.lookAt(o[0]+d[0],o[1]+d[1],o[2]+d[2]);c.updateMatrixWorld();EXB.root.updateMatrixWorld(true);
 const M=[],O=new THREE.Vector3(...o),bb=new THREE.Box3();EXB.root.traverse(m=>{if(!m.isMesh||!m.visible||m.isInstancedMesh)return;bb.setFromObject(m);if(bb.max.y-bb.min.y<1.2)return;if(bb.distanceToPoint(O)<14)M.push(m);});
 const q=new THREE.Raycaster();q.far=14;let s=[];for(let y=0;y<H;y++)for(let x=0;x<W;x++){q.setFromCamera({x:(x+.5)/W*2-1,y:1-(y+.5)/H*2},c);const h=q.intersectObjects(M,false)[0];s.push(h?+h.distance.toFixed(2):0);}return s;},[L[+only],80,45]);
fs.writeFileSync(out,JSON.stringify(r));process.exit(0)})().catch(e=>{console.log(e.message);process.exit(1)})
