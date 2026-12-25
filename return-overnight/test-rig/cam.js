// render given cameras in a chapter: node cam.js DIR OUT cams.json 1 e3   cams: {name:[[x,y,z],[lx,ly,lz],fov]}
const R=require('./rig.js'),fs=require('fs');const {out,only}=R.args;const V=JSON.parse(fs.readFileSync(process.argv[4]));
(async()=>{fs.mkdirSync(out,{recursive:true});const {b,p,errs}=await R.open(null);const ex=only[0]==='e',n=+only.slice(1);
 await p.evaluate(([ex,n])=>{window.__hold=true;startSandboxChapter(STORIES.find(s=>s.id===(ex?'exodus-part-1':'noahs-ark')),n);},[ex,n]);await p.waitForTimeout(2300);
 await p.evaluate(()=>{if(ChapterGate.open){const b=[...document.querySelectorAll('button')].find(b=>/BEGIN THE CHAPTER/i.test(b.textContent));if(b)b.click();}});await p.waitForTimeout(300);
 for(const [k,v] of Object.entries(V)){const u=await p.evaluate(([v,ex])=>{const E=ex?Exodus:Game,c=Game.camera,rd=Game.renderer;E.loop();const g=ex?EXB.ground:groundHeight;if(c.parent!==E.scene)E.scene.add(c);
  c.position.set(v[0][0],v[0][1]+(v[3]?0:g(v[0][0],v[0][2])),v[0][2]);c.up.set(0,1,0);c.lookAt(v[1][0],v[1][1]+(v[3]?0:g(v[1][0],v[1][2])),v[1][2]);c.aspect=16/9;c.fov=v[2]||55;c.updateProjectionMatrix();if(Exodus.hands&&Exodus.hands.g)Exodus.hands.g.visible=false;if(Game.armGroup)Game.armGroup.visible=false;(window.EXB&&EXB._lampFl&&EXB._lampFl.forEach(v=>v.visible=true)),rd.render(E.scene,c);return rd.domElement.toDataURL('image/jpeg',.88)},[v,ex]);fs.writeFileSync(`${out}/${k}.jpg`,Buffer.from(u.split(',')[1],'base64'));}
 console.log(only,'ok',errs.length);process.exit(0)})().catch(e=>{console.log('FAIL',e.message.slice(0,300));process.exit(1)});
