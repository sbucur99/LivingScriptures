const R=require('./rig.js');(async()=>{const sv=R.save('x');sv[0].current_chapter='ex2';sv[0].completed_chapters=['ex1'];sv[0].flags=['ex2stage:s6_findwell'];
const {b,p,errs}=await R.open(sv);await p.evaluate(()=>{showScreen('scr-game');window.__hold=true;ExCh2.start(true);});await p.waitForTimeout(500);
await R.step(p,60);console.log('ch2',JSON.stringify(await p.evaluate(()=>({r:Exodus.regionId,st:ExCh2.stage,col:EXB.colliders.length,obj:document.getElementById('ex-hud-obj').textContent}))),errs);process.exit(0)})().catch(e=>{console.log(e.message);process.exit(1)})
