const R=require('./rig.js'),fs=require('fs');const {out}=R.args;
(async()=>{const {b,p,errs}=await R.open(R.save('s2_horeb'));await R.start(p);await R.step(p,30);
 const r=await p.evaluate(()=>{const E=Exodus,c=Game.camera,rd=Game.renderer,O=[];E.loop();const X=-60,Z=60,gy=EXB.ground(X,Z);if(c.parent!==E.scene)E.scene.add(c);E.hands&&E.hands.g&&(E.hands.g.visible=false);
 const n0=EXB.npcs.length;['jar','tray','mallet','broom','hoe'].forEach((k,i)=>exNPC(E.scene,{x:X+(i-2)*1.1,z:Z,ry:[-.9,.9,0,1.2,-.3][i],prop:k,robe:0x8a5a3a}));
 const sh=(f,fv)=>{c.up.set(0,1,0);c.position.set(X,gy+1.6,Z+f);c.lookAt(X,gy+1.2,Z);c.fov=fv||50;c.aspect=16/9;c.updateProjectionMatrix();rd.render(E.scene,c);O.push(rd.domElement.toDataURL('image/jpeg',.9))};
 const d=t=>O.push(t+JSON.stringify(EXB.npcs.slice(n0).map(n=>[n.g&&+n.g.rotation.y.toFixed(2),n.parts&&n.parts.head&&['x','y','z'].map(a=>+n.parts.head.rotation[a].toFixed(2)),Object.keys(n).length])));
 d('new');sh(3.4);E.loop();E.loop();d('after2');sh(3.4);sh(26,8);sh(40,5.2);return O});
 let n=0;for(const u of r)if(u.startsWith('data'))fs.writeFileSync(out+'-'+(n++)+'.jpg',Buffer.from(u.split(',')[1],'base64'));else console.log(u.slice(0,500));console.log(errs.length);process.exit(0)})().catch(e=>{console.log(e.message.slice(0,500));process.exit(1)});
