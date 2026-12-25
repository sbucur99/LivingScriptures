const R=require('./rig.js');(async()=>{const {b,p,errs}=await R.open(R.save('s2_horeb'));
const K='living-scriptures.saves.v1';const before=await p.evaluate(k=>localStorage.getItem(k),K);
await R.start(p);await R.step(p,60);const out={};
const strip=s=>s.replace(/"updated_at":"[^"]*"/g,'');
const after=await p.evaluate(k=>localStorage.getItem(k),K);out.saveUnchangedOnLoad=strip(before)===strip(after);if(!out.saveUnchangedOnLoad)out.saveNow=strip(after);
const st=()=>p.evaluate(()=>{const Q=ShepherdQuest;return {phase:Q.phase,active:Q.active,held:Q.held&&Q.held.kind,wolves:(Q.wolves||[]).length,wolvesVisible:(Q.wolves||[]).filter(w=>w.g&&w.g.visible).length,nightT:+(Q.nightT||0).toFixed(1),wave:Q.wave,sheep:(Q.sheep||[]).length,pos:[+Exodus.pos.x.toFixed(1),+Exodus.pos.z.toFixed(1)]};});
await p.evaluate(()=>ShepherdQuest._startQuest());await R.step(p,60);out.start=await st();
await p.evaluate(()=>{const q=ShepherdQuest,r=q._itemOf('staff');ExCh3.teleport(r.x+0.5,r.z+0.5,0);Exodus.loop&&0;q._itemAct(r);});await R.step(p,60);out.afterGrab=await st();
await p.evaluate(()=>ShepherdQuest._arriveCamp());await R.step(p,60);out.camp=await st();
await p.evaluate(()=>{ShepherdQuest._hidePanel();ShepherdQuest._beginNight();});await R.step(p,900);out.night=await st();
out.saveKeys=await p.evaluate(k=>Object.keys(localStorage).sort().join(),K);
out.errs=errs.map(e=>e.replace(/127\.0\.0\.1:\d+\/:\d+:\d+/g,'@').slice(0,300));console.log(JSON.stringify(out,null,1));process.exit(0)})().catch(e=>{console.log('ERR',e.message.slice(0,600));process.exit(1)})
