// fixed-camera tour of every region. usage: node tour.js DIR OUT x DSF <group>
const R=require('./rig.js'),fs=require('fs');const {out,only}=R.args;
const V={
 egypt:{ 'e1-river':[[0,2,6],[-30,1,-8]],'e2-aerial':[[60,38,70],[0,0,0]],'e3-start':null },
 midian:{ 'm1-well':[[6,2,34],[-4,1,26]],'m2-aerial':[[70,30,50],[20,0,-10]],'m3-horeb':[[4,2,-8],[-30,8,-70]] },
 route:{ 'r1':null,'r2-aerial':[[-40,26,50],[10,0,0]] },
 wilderness:{ 'w1':null,'w2-aerial':[[-60,30,60],[-90,0,10]] },
 sinai:{ 's1':null,'s2-camp':[[14,3,60],[0,6,-20]],'s3-aerial':[[70,35,70],[0,10,-20]] } };
(async()=>{fs.mkdirSync(out,{recursive:true});const {b,p,errs,srv}=await R.open(R.save('s2_horeb'));const res={};
 const reg=only.split(':')[0], extra=only.split(':')[1];
 await p.evaluate(r=>{showScreen('scr-game');window.__hold=true;Exodus.enter(r==='quest'?'midian':r);},reg);await p.waitForTimeout(1500);
 await p.evaluate(()=>{const c=Exodus.clock;let t=0;c.getDelta=function(){t+=1/30;this.elapsedTime=t;return 1/30;};});await R.step(p,45);if(reg==='quest'){console.log(await p.evaluate(()=>{try{ShepherdQuest.build(EXB.root);ShepherdQuest.nightF=1;ShepherdQuest._applyNight();if(window.OVN)for(let i=0;i<2;i++)Exodus.loop();ShepherdQuest.nightF=1;ShepherdQuest._applyNight();const tt=ShepherdQuest.trees[3];window.__T=tt.g?tt.g.position:[tt.x,tt.z];return 'built'}catch(e){return e.message}}));}
 const views=JSON.parse(fs.readFileSync('views.json'))[reg]||V[reg];
 for(const [n,v] of Object.entries(views)){ if(extra&&!n.match(extra))continue;
  const r=await p.evaluate(v=>{const c=Game.camera,rd=Game.renderer,g=(x,z)=>EXB.ground(x,z);
   if(c.parent!==Exodus.scene)Exodus.scene.add(c);const [f,l]=v;const abs=v[2];
   c.position.set(f[0],(abs?0:g(f[0],f[2]))+f[1],f[2]);c.up.set(0,1,0);c.lookAt(l[0],(abs?0:g(l[0],l[2]))+l[1],l[2]);c.aspect=16/9;c.fov=72;c.updateProjectionMatrix();
   if(Exodus.hands&&Exodus.hands.g)Exodus.hands.g.visible=false;
   // same visibility the game gives near the camera
   EXB.npcs.forEach(n=>{if(n.suppressed)return;const d=Math.hypot(n.g.position.x-f[0],n.g.position.z-f[2]);n.g.visible=d<130;});
   const s=Exodus.sun,o=Exodus.sunOff||[52,34,20];s.position.set(f[0]+o[0],o[1],f[2]+o[2]);s.target.position.set(f[0],0,f[2]);s.target.updateMatrixWorld();
   if(Exodus.sky)Exodus.sky.position.set(c.position.x,0,c.position.z);
   rd.render(Exodus.scene,c);rd.info.autoReset=false;rd.info.reset();rd.render(Exodus.scene,c);
   const all={c:rd.info.render.calls,t:rd.info.render.triangles};return {all,url:rd.domElement.toDataURL('image/jpeg',.88),geo:rd.info.memory.geometries,tex:rd.info.memory.textures};},v);
  fs.writeFileSync(`${out}/${n}.jpg`,Buffer.from(r.url.split(',')[1],'base64'));delete r.url;res[n]=r;}
 fs.writeFileSync(`${out}/tour-${reg}.json`,JSON.stringify(res));console.log(reg,Object.entries(res).map(([k,v])=>k+':'+v.all.c+'/'+v.all.t).join(' '),'errs',errs.length,errs.slice(0,2));process.exit(0);})().catch(e=>{console.log('FAIL',only,e.message.slice(0,300));process.exit(1)});
