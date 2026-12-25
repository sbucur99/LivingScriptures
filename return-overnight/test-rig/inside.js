const R=require('./rig.js');(async()=>{const {b,p,errs}=await R.open(R.save('s2_horeb'));
 await p.evaluate(()=>{showScreen('scr-game');window.__hold=true;Exodus.enter('midian');ShepherdQuest.build(EXB.root);EXB.root.updateMatrixWorld(true);});
 console.log(await p.evaluate(()=>{const W=[];EXB.root.traverse(o=>{if(o.name==='ovn-cliff')W.push(o)});const cc=(EXB.colliders||EXB.cols||[]);const key=Object.keys(EXB).filter(k=>Array.isArray(EXB[k])).map(k=>k+':'+EXB[k].length).join(' ');
  const C=cc.filter(c=>c.r!==undefined);const bad=[];const rc=new THREE.Raycaster();rc.camera=Game.camera;let n=0;
  // near-face distance: minimal distance from walkable point to wall surface, 8 dirs
  for(let x=-170;x<=-90;x+=.5)for(let z=-20;z<=50;z+=.5){let nr=1e9;for(const c of C){const d=Math.hypot(x-c.x,z-c.z)-c.r;if(d<nr)nr=d;}if(nr<0.35||nr>2)continue;n++;
   const o=new THREE.Vector3(x,EXB.ground(x,z)+1.6,z);let q=0;for(let a=0;a<3;a++){rc.set(o,new THREE.Vector3(Math.cos(a*2.1+.3),0.02,Math.sin(a*2.1+.3)));let h=0;W.forEach(w=>{h+=rc.intersectObject(w).length});if(h%2)q++;}if(q>=2)bad.push([x,z,+nr.toFixed(2)]);}
  return JSON.stringify({key,walls:W.length,n,bad:bad.length,ex:bad.slice(0,30),pt:C.map(c=>Math.hypot(-150-c.x,28-c.z)-c.r).sort((a,b)=>a-b)[0]});}),errs);process.exit(0)})().catch(e=>{console.log(e.message.slice(0,400));process.exit(1)})
