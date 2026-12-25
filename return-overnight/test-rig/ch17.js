// starts real chapters through the Sandbox door, presses BEGIN, steps ~25 s of game time, records state+errors+a picture
const R=require('./rig.js'),fs=require('fs');const {out,only}=R.args;
(async()=>{fs.mkdirSync(out,{recursive:true});const {b,p,errs}=await R.open(null);
 for(const id of only.split(',')){ const ex=id[0]==='e',n=+id.slice(1);const e0=errs.length;
 const pre=await p.evaluate(([ex,n])=>{window.__hold=true;try{if(ex)Exodus.exit();else Game.exitToMenu();}catch(e){}try{if(Exodus.active)Exodus.exit();if(Game.running)Game.exitToMenu();}catch(e){}
   const st=STORIES.find(s=>s.id===(ex?'exodus-part-1':'noahs-ark'));document.getElementById('scr-game').style.display='none';startSandboxChapter(st,n);return 1;},[ex,n]);
 await p.waitForTimeout(2200);
 const gate=await p.evaluate(()=>{const o=ChapterGate.open;if(o){const bs=[...document.querySelectorAll('button')].find(b=>/BEGIN THE CHAPTER/i.test(b.textContent));if(bs)bs.click();}return o;});
 await p.waitForTimeout(400);
 await p.evaluate(()=>{[Exodus.clock,Game.clock].forEach(c=>{if(!c||c.__f)return;c.__f=1;let t=c.elapsedTime||0;c.getDelta=function(){t+=1/20;this.elapsedTime=t;return 1/20;};});});
 let shot=0;for(let k=0;k<3;k++){ const r=await p.evaluate(ex=>{const E=ex?Exodus:Game,RR=Game.renderer.render;Game.renderer.render=()=>{};for(let i=0;i<170;i++)E.loop();Game.renderer.render=RR;E.loop();return Game.renderer.domElement.toDataURL('image/jpeg',.8);},ex);
  fs.writeFileSync(`${out}/${id}-${k}.jpg`,Buffer.from(r.split(',')[1],'base64'));await p.waitForTimeout(80);}
 const s=await p.evaluate(ex=>{const f=n=>+(+n).toFixed(2);if(ex){const c=window.ExCh1&&Exodus._chapterObj?Exodus._chapterObj():null;return {act:Exodus.active,reg:Exodus.regionId,stage:c&&c.stage,mode:Exodus.mode,cine:!!Exodus.cine,obj:(document.getElementById('ex-hud-obj')||{}).textContent,npcs:EXB.npcs.length,acts:EXB.acts.length,col:EXB.colliders.length};}
   return {act:Game.running,stage:Game.state.stage,mode:Game.mode,obj:(document.getElementById('hud-objective')||{}).textContent,col:Game.colliders.length};},ex);
 console.log(id,'gate',gate,JSON.stringify(s),'errs',errs.length-e0,errs.slice(e0,e0+2).join('|').slice(0,200)); }
 process.exit(0);})().catch(e=>{console.log('FAIL',only,e.message.slice(0,300));process.exit(1)});
