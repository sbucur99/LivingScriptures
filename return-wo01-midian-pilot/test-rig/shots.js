const R=require('./rig.js'),fs=require('fs');const {out,only}=R.args;
// name:[camera xyz(relative y above ground), look xyz]
const V={
 '1-street-gameplay':[[20,1.9,24],[33,1.6,-6]],
 '1-street-close':[[31,1.7,7],[27,1.7,-6]],
 '2-corner-gameplay':[[44.5,1.7,-1.2],[39,1.5,-7]],
 '2-corner-close':[[42.9,1.7,-3.2],[41.4,1.7,-4.9]],
 '2-opening-close':[[39.7,1.66,-2.2],[39,1.5,-4.75]],
 '3-sheepfold-gameplay':[[-52,2.2,22],[33,1.5,-2]],
 '3-sheepfold-close':[[8,1.9,16],[27,1.5,2]],
 '4-jethro-gameplay':[[28,1.9,-1.5],[31.2,1.5,-14]],
 '4-jethro-close':[[28.7,1.7,-9.9],[31.4,1.5,-13.3]],
 '5-interior':[[31.9,1.66,-14.6],[29,1.3,-18.4]],
 '6-side-stone':[[18.5,1.8,-3],[24,1.4,-6]],
 '6-back':[[45,2.2,-14],[33,1.4,-12]],
 '6-thatch':[[36.5,1.8,7.6],[42,1.6,3]],
 '6-thatch2':[[20,1.8,5.5],[23,1.5,11]],
 '6-above':[[36,9,8],[33,1,-9]],
 '6-hut':[[-56,1.8,78.5],[-62.5,1.4,82.2]],
 '6-inside-brick':[[40.8,1.66,-8.2],[37,1.3,-5.2]],
 '7-back-red':[[44.5,1.8,-13.5],[38.5,1.3,-8.5]],
 '7-back-jethro':[[26.5,1.8,-24.5],[31,1.3,-17]],
 '7-south-row':[[29,2.4,19.5],[31,1.3,8]],
 '7-east-thatch':[[48.5,1.8,6],[43,1.4,3]],
 '6-below':[[41.9,0.5,-4.2],[41.2,3,-5]],
};
(async()=>{fs.mkdirSync(out,{recursive:true});const {b,p,errs,srv}=await R.open(R.save('s2_horeb'));
 await R.start(p);await R.step(p,40);const res={};if(only==='x'){}
 const HUT=()=>p.evaluate(()=>{Exodus.scene.traverse(o=>{if(o.userData&&o.userData.noMergeRoot&&!o.visible){let n=0;o.traverse(c=>{if(c.isMesh){c.updateWorldMatrix(true,false);if(Math.hypot(c.matrixWorld.elements[12]+63,c.matrixWorld.elements[14]-82)<4||c.userData.exKit)n++;}});if(n>3)o.visible=true;}});});
 for(const [n,v] of Object.entries(V)){ if(only&&!n.match(only))continue;
  if(n==='6-hut')await HUT();
  const r=await p.evaluate(([f,l])=>{const G=Game,c=G.camera,rd=G.renderer;const g=(x,z)=>EXB.ground(x,z);
   if(c.parent!==Exodus.scene)Exodus.scene.add(c);
   c.position.set(f[0],g(f[0],f[2])+f[1],f[2]);c.up.set(0,1,0);c.lookAt(l[0],g(l[0],l[2])+l[1],l[2]);c.aspect=16/9;c.fov=72;c.updateProjectionMatrix();
   if(Exodus.hands&&Exodus.hands.g)Exodus.hands.g.visible=false;
   const s=Exodus.sun,o=Exodus.sunOff||[52,34,20];s.position.set(f[0]+o[0],o[1],f[2]+o[2]);s.target.position.set(f[0],0,f[2]);s.target.updateMatrixWorld();
   if(Exodus.sky)Exodus.sky.position.set(c.position.x,0,c.position.z);
   rd.info.autoReset=false;rd.info.reset();rd.shadowMap.autoUpdate=true;rd.render(Exodus.scene,c);
   const all={c:rd.info.render.calls,t:rd.info.render.triangles};const url=rd.domElement.toDataURL('image/jpeg',0.86);
   rd.info.reset();rd.shadowMap.autoUpdate=false;rd.render(Exodus.scene,c);const main={c:rd.info.render.calls,t:rd.info.render.triangles};rd.shadowMap.autoUpdate=true;
   return {all,main,url,geo:rd.info.memory.geometries,tex:rd.info.memory.textures};},v);
  fs.writeFileSync(`${out}/${n}.jpg`,Buffer.from(r.url.split(',')[1],'base64'));delete r.url;res[n]=r;console.log(n,JSON.stringify(r)); }
 const snap=async n=>{const u=await p.evaluate(()=>{Game.renderer.render(Exodus.scene,Game.camera);return Game.renderer.domElement.toDataURL('image/jpeg',0.86)});fs.writeFileSync(`${out}/${n}.jpg`,Buffer.from(u.split(',')[1],'base64'));};
 if(!only||'7-extra'.match(only)){ await p.evaluate(()=>{ExCh3.teleport(17,16,-0.75);});await R.step(p,150);
  res['1-flock-lead']=await p.evaluate(()=>{const rd=Game.renderer;rd.info.autoReset=false;rd.info.reset();rd.render(Exodus.scene,Game.camera);const all={c:rd.info.render.calls,t:rd.info.render.triangles};rd.info.reset();rd.shadowMap.autoUpdate=false;rd.render(Exodus.scene,Game.camera);rd.shadowMap.autoUpdate=true;return {all,main:{c:rd.info.render.calls,t:rd.info.render.triangles}};});await snap('1-flock-lead');
  await p.evaluate(()=>{EXB.doors.forEach(d=>{d.open=true;d.target=d.ry+d.swing;});});await R.step(p,60);
  await p.evaluate(()=>{const c=Game.camera;Exodus.scene.add(c);c.position.set(37,EXB.ground(37,-2)+1.7,-2);c.lookAt(39.2,EXB.ground(39,-5)+1.3,-5);});await snap('6-door-open'); }
 fs.writeFileSync(`${out}/numbers-${only.length}.json`,JSON.stringify(res,null,1));
 console.log('errs',errs);await b.close();srv.close();process.exit(0);})().catch(e=>{console.error(e);process.exit(1)});
