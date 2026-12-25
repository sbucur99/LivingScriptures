// logs, trunks, stump, calf: node lg.js DIR OUT x 1 quest|noah|calf
const R=require('./rig.js'),fs=require('fs');const {out,only}=R.args;
(async()=>{fs.mkdirSync(out,{recursive:true});const {b,p,errs}=await R.open(only==='quest'?R.save('s2_horeb'):null);
 const lib=()=>{window.S=(E,n,pos,look,fov)=>{const c=Game.camera,rd=Game.renderer;if(c.parent!==E.scene)E.scene.add(c);if(Exodus.hands&&Exodus.hands.g)Exodus.hands.g.visible=false;if(Game.armGroup)Game.armGroup.visible=false;c.up.set(0,1,0);c.position.set(...pos);c.lookAt(...look);c.fov=fov||55;c.aspect=16/9;c.updateProjectionMatrix();c.updateMatrixWorld();rd.shadowMap.needsUpdate=true;rd.render(E.scene,c);rd.shadowMap.needsUpdate=true;rd.info.autoReset=true;rd.render(E.scene,c);O.push([n+" perf",rd.info.render.calls+" / "+rd.info.render.triangles]);O.push([n,rd.domElement.toDataURL('image/jpeg',.9)])};window.O=[];};
 await p.evaluate(lib);
 if(only==='quest'){await p.evaluate(()=>{showScreen('scr-game');window.__hold=true;Exodus.enter('midian');});await p.waitForTimeout(1500);
  await p.evaluate(()=>{const E=Exodus,Q=ShepherdQuest,g=EXB.ground;if(!Q.built||!Q.trees.length)Q.build(EXB.root);E.loop();
   const t=Q.trees.map(t=>t).sort((a,b)=>Math.hypot(a.x-Q.CAMP.x,a.z-Q.CAMP.z)-Math.hypot(b.x-Q.CAMP.x,b.z-Q.CAMP.z))[2];const y=g(t.x,t.z);
   const dx=Q.CAMP.x-t.x,dz=Q.CAMP.z-t.z,d=Math.hypot(dx,dz),ux=dx/d,uz=dz/d;
   S(E,'q-tree',[t.x+ux*4.2,y+1.6,t.z+uz*4.2],[t.x,y+1.7,t.z],62);S(E,'q-trunk',[t.x+ux*1.7,y+1.5,t.z+uz*1.7],[t.x,y+1.1,t.z],60);
   while(t.state==='stand')Q._chopTree(t);const l=t.logItem.g;if(t.g)t.g.visible=false;const lp=l.position;S(E,'q-log',[lp.x+ux*1.6+.3,lp.y+1.1,lp.z+uz*1.6],[lp.x,lp.y+.1,lp.z],50);
   const A=Q.Q.axeHome,ay=g(A.x,A.z);S(E,'q-stump',[A.x+1.2,ay+1.4,A.z+1.6],[A.x,ay+.35,A.z],55);});}
 if(only==='noah'){await p.evaluate(()=>{window.__hold=true;startSandboxChapter(STORIES.find(s=>s.id==='noahs-ark'),2);});await p.waitForTimeout(2500);
  await p.evaluate(()=>{if(ChapterGate.open){const b=[...document.querySelectorAll('button')].find(b=>/BEGIN THE CHAPTER/i.test(b.textContent));if(b)b.click();}});await p.waitForTimeout(300);
  await p.evaluate(()=>{const E=Game;E.loop();CH2_TREES.forEach(q=>{const t=Game.treeState[q.id];if(t&&t.band)t.band.visible=!t.felled});const id=CH2_TREES[0].id,st=Game.treeState[id],d=st.def,g=groundHeight,y=g(d.x,d.z);
   S(E,'n-tree',[d.x+3.6,y+1.7,d.z+3],[d.x,y+1.9,d.z],62);S(E,'n-trunk',[d.x+1.3,y+1.5,d.z+1.3],[d.x,y+1.1,d.z],60);
   O.push(['bands',CH2_TREES.map(q=>Game.treeState[q.id].band.visible).join()]);st.group.children.forEach(c=>{if(c.name==='felled-log')c.visible=true});st.group.rotation.x=0;const lx=d.x+1.8*d.size;S(E,'n-log',[lx+1.6,y+1.7,d.z+3],[lx+.5,y+.3,d.z+.4],60);
   Game.deliveredLogMeshes.forEach(m=>m.visible=true);const q=DROPOFF_POS,qy=g(q.x,q.z);O.push(['info',JSON.stringify(Game.deliveredLogMeshes.map(m=>[m.position.x,m.position.y,m.position.z]))+qy]);{const T=CH2_TREES[1];E.state.treesFelled=[T.id];const t2=Game.treeState[T.id];t2.felled=true;t2.group.rotation.x=1.52;t2.canopy.visible=false;t2.band.visible=false;E.renderLogPile();const y2=g(T.x,T.z);S(E,'n-felled',[T.x+4,y2+2,T.z-2.5],[T.x+.8,y2+.3,T.z+.8],60);S(E,'n-felled2',[T.x+4,y2+2,T.z+5],[T.x+.8,y2+.3,T.z+.8],60);}Game.deliveredLogMeshes.forEach(m=>m.visible=true);S(E,'n-deliv',[q.x+2.6,qy+1.8,q.z+5.8],[q.x-1,qy+.4,q.z+3],58);});}
 if(only==='calf'){await p.evaluate(()=>{window.__hold=true;startSandboxChapter(STORIES.find(s=>s.id==='exodus-part-1'),10);});await p.waitForTimeout(2500);
  await p.evaluate(()=>{if(ChapterGate.open){const b=[...document.querySelectorAll('button')].find(b=>/BEGIN THE CHAPTER/i.test(b.textContent));if(b)b.click();}});await p.waitForTimeout(300);
  await p.evaluate(()=>{const E=Exodus,X=ExCh10;E.loop();const c=X.P.calf;c.g.visible=true;c.ash.visible=false;const q=c.g.position;c.g.updateWorldMatrix(true,true);const L=(x,y,z)=>{const v=new THREE.Vector3(x,y,z).applyMatrix4(c.g.matrixWorld);return [v.x,v.y,v.z]};const clear=[];
   if(X.crowd&&X.crowd.heroes){}
   S(E,'c-side',L(3.4,1.5,-.2),L(0,.85,-.1),48);S(E,'c-front',L(1.5,1.6,-3.2),L(0,.95,-.3),48);S(E,'c-back',L(-2.4,1.7,2.6),L(0,.8,0),48);S(E,'c-face',L(.7,1.6,-2.3),L(0,1.3,-.9),42);S(E,'c-far',L(1.0,1.75,-1.9),L(.02,1.42,-1.0),34);S(E,'c-neck',L(1.9,1.4,-1.1),L(0,1.15,-.6),36);});}
 const r=await p.evaluate(()=>O);for(const [n,u] of r)if(u.startsWith('data'))fs.writeFileSync(`${out}/${n}.jpg`,Buffer.from(u.split(',')[1],'base64'));else console.log(n,u);console.log(only,r.length,'errs',errs.length,errs.slice(0,3));process.exit(0)})().catch(e=>{console.log('FAIL',e.message.slice(0,500));process.exit(1)});
