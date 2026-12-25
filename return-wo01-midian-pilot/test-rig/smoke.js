const R=require('./rig.js'),fs=require('fs');const {out,only}=R.args;
(async()=>{const {b,p,errs,srv}=await R.open(R.save(only==='ch2'?'s1_gather':'s1_gather',0));const res={};
 // geometry fingerprint of a region
 const fp=()=>p.evaluate(()=>{const f=(n)=>typeof n==='number'?+n.toFixed(4):n;const C=EXB.colliders.map(c=>[c.kind,f(c.minX),f(c.maxX),f(c.minZ),f(c.maxZ),f(c.x),f(c.z),f(c.r)].join());
  let kit=0,mesh=0,h=0,v=0;EXB.root.traverse(o=>{if(!o.isMesh)return;if(o.userData.exKit)kit++;mesh++;const a=o.geometry.attributes.position;if(a){v+=a.count;for(let i=0;i<a.array.length;i+=1)h=(h*31+Math.round(a.array[i]*1000))|0;}});
  return {colliders:C,doors:EXB.doors.length,doorPos:EXB.doors.map(d=>[f(d.pivot.position.x),f(d.pivot.position.y),f(d.pivot.position.z),f(d.ry),f(d.swing)].join()),acts:EXB.acts.map(a=>[f(a.x),f(a.z),f(a.r)].join()),npcs:EXB.npcs.length,plats:(EXB.platforms||[]).length,lights:EXB.lights.length,ceil:JSON.stringify(EXB.ceilings),house:JSON.stringify(EXB.houseVar),mesh,verts:v,hash:h,kit};});
 if(only==='flock'){
  await R.start(p);await R.step(p,30);res.midian=await fp();
  const saveKeys=()=>p.evaluate(()=>{const s=JSON.parse(localStorage.getItem('living-scriptures.saves.v1'));return s.map(r=>Object.keys(r).sort().join()+'|'+(r.flags||[]).map(f=>f.split(':')[0]).join());});
  // gather all 7 through the real gather function + arrival count
  res.flock=await p.evaluate(()=>{const RR=Game.renderer.render;Game.renderer.render=()=>{};const L=[];
   for(let i=0;i<7;i++){const s=ExCh3.sheep[i];ExCh3.teleport(s.x+1.2,s.z,0);ExCh3.gatherSheep(i);for(let k=0;k<40;k++)Exodus.loop();}
   const n=ExCh3.gatheredCount(),st=ExCh3.stage,tot=ExCh3.sheep.length;
   // lead: walk a loop among the houses, then on toward Horeb
   const path=[[10,20],[17,14],[17,2],[29,2],[30,-3],[33.5,-9],[36,-2],[37.5,7],[29,8],[28,14],[18,18],[18,0],[18,-14],[4,-20],[-6,-24]];
   ExCh3.teleport(-4,26,0);const pos=Exodus.pos;let maxStuck=0,inWall=0;const stuck=ExCh3.sheep.map(()=>0);
   const inside=(x,z)=>EXB.colliders.some(c=>c.kind==='box'&&(!c.enabled||c.enabled())&&x>c.minX&&x<c.maxX&&z>c.minZ&&z<c.maxZ);
   for(const [tx,tz] of path){for(let k=0;k<900;k++){const dx=tx-pos.x,dz=tz-pos.z,d=Math.hypot(dx,dz);if(d<0.3)break;pos.x+=dx/d*0.1;pos.z+=dz/d*0.1;ExCh3.heading=Math.atan2(dx,dz);Exodus.loop();ExCh3.sheep.forEach((s,i)=>{if(inside(s.x,s.z))inWall++;});}}
   for(let k=0;k<300;k++)Exodus.loop();const far=ExCh3.sheep.map(s=>+Math.hypot(s.x-pos.x,s.z-pos.z).toFixed(1));
   Game.renderer.render=RR;return {gathered:n,total:tot,stage:st,stageAfter:ExCh3.stage,inWallFrames:inWall,sheepDistFromMoses:far};});
  res.save=await saveKeys();
  res.sim=await p.evaluate(()=>{try{return JSON.stringify(ExCh3.debugSimFollowers(20));}catch(e){return 'ERR '+e.message}});
  // player collision walk: push into every wall of every house from outside, report where blocked
  res.block=await p.evaluate(()=>{const o=[];for(const [x,z,w,d] of [[31,-16,7,5.5],[24,-6,5,4.5],[39,-7,5.5,4.5],[42,3,5,4.5],[23,11,5,4],[35,12,5,4.5]])for(const [sx,sz] of [[0,1],[0,-1],[1,0],[-1,0],[1,1],[-1,-1]]){const q={x:x+sx*(w/2+.3)+(sx&&sz?0:0.9*sz*sz),z:z+sz*(d/2+.3)+(sx&&sz?0:0.9*sx*sx)};ch1ResolvePos(q);o.push([+q.x.toFixed(3),+q.z.toFixed(3)].join());}return o;});
  // doors swing
  res.door=await p.evaluate(()=>{const R0=Game.renderer.render;Game.renderer.render=()=>{};const d=EXB.doors[0],a=EXB.acts.find(a=>Math.hypot(a.x-31,a.z+13.25)<.2);const fn=a&&(a.fn||a.act||a.run||a.cb);d.open=!d.open;d.target=d.ry+d.swing;for(let i=0;i<60;i++)Exodus.loop();const r=+d.pivot.rotation.y.toFixed(3);Game.renderer.render=R0;return r;});
 }
 if(only==='films'){ // film framing audit, midian ch3 + bush/shepherd stages
  await R.start(p);await R.step(p,5);res.cine=await p.evaluate(()=>JSON.stringify(Exodus.debugCineAudit()));
 }
 if(only==='stages'){
  await R.start(p);res.st={};
  for(const s of ['s2_horeb','s3_arrive','s3_shoes','s3_tail','s4_jethro','s5_depart']){
   await p.evaluate(()=>{Exodus.exit();});await p.waitForTimeout(250);
   await p.evaluate(s=>{const k='living-scriptures.saves.v1',a=JSON.parse(localStorage.getItem(k));a[0].flags=['ex3stage:'+s,'ex3gmask:127','ex3stray:-1','ex3strays:0'];a[0].completed_chapters=['ex1','ex2'];localStorage.setItem(k,JSON.stringify(a));window._savesCache=null;showScreen('scr-game');ExCh3.start(true);},s);
   await p.waitForTimeout(850);await R.step(p,60);
   res.st[s]=await p.evaluate(()=>({stage:ExCh3.stage,cine:!!Exodus.cine,active:Exodus.active,mosesVisible:!!(ExCh3.F.moses&&ExCh3.F.moses.g.visible),obj:document.getElementById('ex-hud-obj').textContent}));}
  // Good Shepherd entry
  res.gs=await p.evaluate(()=>{const Q=window.ShepherdQuest||{};const k=Object.keys(Q).filter(x=>typeof Q[x]==='function');const R0=Game.renderer.render;Game.renderer.render=()=>{};let o={};try{Q._startQuest();for(let i=0;i<120;i++)Exodus.loop();o={active:!!Q.active,stage:Q.stage||Q.st||Q.phase||null};}catch(e){o={err:e.message}};Game.renderer.render=R0;return {o,k:k.join()};});
 }
 if(only==='regions'){
  for(const r of ['midian','egypt','route','wilderness','sinai']){ await p.evaluate(r=>{showScreen('scr-game');window.__hold=true;try{Exodus.exit();}catch(e){};try{Exodus.enter(r);}catch(e){window.__e=e.message}},r);await p.waitForTimeout(250);
   res[r]=await p.evaluate(()=>!!window.EXB&&!!EXB.root)?await fp():'n/a '+await p.evaluate(()=>window.__e||Object.keys(Exodus.REGIONS).join()); }
 }
 res.errs=errs;fs.mkdirSync(out,{recursive:true});fs.writeFileSync(`${out}/smoke-${only}.json`,JSON.stringify(res,null,1));console.log(only,'errs',errs.length,errs.slice(0,3));await b.close();srv.close();process.exit(0);})().catch(e=>{console.error(only,e.message);process.exit(1)});
