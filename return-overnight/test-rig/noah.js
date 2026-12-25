const R=require('./rig.js'),fs=require('fs');const {out,only}=R.args;const V=JSON.parse(fs.readFileSync('views_noah.json'));
(async()=>{fs.mkdirSync(out,{recursive:true});const {b,p,errs}=await R.open(null);const res={};
 for(const n of only.split(',')){ await p.evaluate(n=>{showScreen('scr-game');window.__hold=true;startNoahChapter(+n);},n);await p.waitForTimeout(1200);
 await p.evaluate(()=>{const c=Game.clock;let t=0;c.getDelta=function(){t+=1/30;this.elapsedTime=t;return 1/30;};const RR=Game.renderer.render;Game.renderer.render=()=>{};for(let i=0;i<40;i++)Game.loop();Game.renderer.render=RR;});
 for(const [k,v] of Object.entries(V[n])){ const r=await p.evaluate(v=>{const c=Game.camera,rd=Game.renderer,g=groundHeight;const [f,l]=v;
   if(c.parent!==Game.scene)Game.scene.add(c);const fy=g(f[0],f[2]);c.position.set(f[0],fy+f[1],f[2]);c.up.set(0,1,0);c.lookAt(l[0],g(l[0],l[2])+l[1],l[2]);c.aspect=16/9;c.fov=72;c.updateProjectionMatrix();
   if(Game.hands&&Game.hands.visible!==undefined)Game.hands.visible=false; if(Game.armsG)Game.armsG.visible=false;
   rd.info.autoReset=false;rd.info.reset();rd.render(Game.scene,c);return {all:{c:rd.info.render.calls,t:rd.info.render.triangles},url:rd.domElement.toDataURL('image/jpeg',.88),tex:rd.info.memory.textures};},v);
  fs.writeFileSync(`${out}/${k}.jpg`,Buffer.from(r.url.split(',')[1],'base64'));delete r.url;res[k]=r; } }
 fs.writeFileSync(`${out}/tour-noah${only[0]}.json`,JSON.stringify(res));console.log('noah',only,Object.entries(res).map(([k,v])=>k+':'+v.all.c+'/'+v.all.t).join(' '),'errs',errs.length,errs.slice(0,2));process.exit(0);})().catch(e=>{console.log('FAIL noah',only,e.message.slice(0,300));process.exit(1)});
