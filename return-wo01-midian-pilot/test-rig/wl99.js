const R=require('./rig.js');(async()=>{const {b,p,errs}=await R.open(R.save('s2_horeb'));
const K='living-scriptures.saves.v1';const before=await p.evaluate(k=>localStorage.getItem(k),K);
await R.start(p);await R.step(p,60);const out={};
const strip=s=>s.replace(/"updated_at":"[^"]*"/g,'');
const after=await p.evaluate(k=>localStorage.getItem(k),K);out.saveUnchangedOnLoad=strip(before)===strip(after);if(!out.saveUnchangedOnLoad)out.saveNow=strip(after);
const st=()=>p.evaluate(()=>{const Q=ShepherdQuest;return {phase:Q.phase,active:Q.active,held:Q.held&&Q.held.kind,wolves:(Q.wolves||[]).length,wolvesVisible:(Q.wolves||[]).filter(w=>w.g&&w.g.visible).length,nightT:+(Q.nightT||0).toFixed(1),wave:Q.wave,sheep:(Q.sheep||[]).length,pos:[+Exodus.pos.x.toFixed(1),+Exodus.pos.z.toFixed(1)]};});
await p.evaluate(()=>ShepherdQuest._startQuest());await R.step(p,60);out.start=await st();
await p.evaluate(()=>{const q=ShepherdQuest,r=q._itemOf('staff');ExCh3.teleport(r.x+0.5,r.z+0.5,0);Exodus.loop&&0;q._itemAct(r);});await R.step(p,60);out.afterGrab=await st();
await p.evaluate(()=>ShepherdQuest._arriveCamp());await R.step(p,60);out.camp=await st();
const tr=await p.evaluate(()=>{const R0=Game.renderer.render;Game.renderer.render=()=>{};if(+'1'){let v=performance.now();window.__v=v;let x=99;Math.random=()=>{x=(x*1103515245+12345)&0x7fffffff;return x/0x7fffffff;};performance.now=()=>window.__v;}
ShepherdQuest._hidePanel();ShepherdQuest._beginNight();const o=[];for(let i=0;i<900;i++){if(window.__v)window.__v+=33.333;Exodus.loop();if(i%30===0||i===899)o.push(ShepherdQuest.wolves.map(w=>(w.g.visible?1:0)+':'+(w.state||'')+':'+w.x?.toFixed(1)+','+w.z?.toFixed(1)).join(' '));}Game.renderer.render=R0;return o;});
console.log(JSON.stringify(tr));process.exit(0)})().catch(e=>{console.log('ERR',e.message);process.exit(1)})