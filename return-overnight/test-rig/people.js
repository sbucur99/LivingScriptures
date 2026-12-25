// lineup of figures in a region. node people.js DIR OUT set  (set: line|face|noah)
const R=require('./rig.js'),fs=require('fs');const {out}=R.args;const which=process.argv[4]||'line';
(async()=>{fs.mkdirSync(out,{recursive:true});const {b,p,errs}=await R.open(null);
 await p.evaluate(()=>{window.__hold=true;startSandboxChapter(STORIES.find(s=>s.id==='exodus-part-1'),3);});await p.waitForTimeout(2300);
 const us=await p.evaluate((which)=>{const E=Exodus,c=Game.camera,rd=Game.renderer,O=[];E.loop();
  const X=-60,Z=60,grp=new THREE.Group();E.scene.add(grp);if(c.parent!==E.scene)E.scene.add(c);E.scene.traverse(o=>{if(o.userData&&o.userData.w0)o.visible=false});
  const S=[{robe:0x3f5d78,trim:0x35586e,beard:1,hair:0x4a4038},{robe:0xe6dcc2,trim:0x8a2f23,sash:0x8a2f23,beard:1,hair:0x8a8478},{robe:0xcfc0a0,sash:0x8c6a3f,beard:true,hair:0x5a4632},{robe:0x74586e,sash:0xd9cdb2,wrap:0xe8dcc0,female:1},{robe:0xf3ecd9,sash:0xc9a227,crown:1,trim:0xc9a227},{robe:0x7a6248,vary:1,seed:3,beard:1},{robe:0x44543c,vary:1,seed:14},{robe:0x9a4a35,vary:1,seed:25,beard:1},{robe:0x4d6d8c,vary:1,seed:36,female:1},{robe:0xb59a6e,vary:1,seed:47,beard:1},{robe:0x5d4a68,vary:1,seed:58},{robe:0x8c6a4a,vary:1,seed:69,scale:0.62}];
  const gy=EXB.ground(X,Z);let tr=0;S.forEach((o,i)=>{const h=Game.makeHuman(o);h.group.position.set(X+(i%6-2.5)*1.05,gy,Z-(i>5?1.7:0));h.group.rotation.y=[0.25,-0.2,0.5,-0.4,0.1,0.7][i%6];if(i%3==1){h.legL.rotation.x=.45;h.legR.rotation.x=-.45;h.armL.rotation.x=-.4;h.armR.rotation.x=.4;}if(i===4)h.armR.rotation.x=-1.2;grp.add(h.group);let t=0,n=0;h.group.traverse(m=>{if(m.isMesh){n++;t+=(m.geometry.index?m.geometry.index.count:m.geometry.attributes.position.count)/3}});tr+=t;if(i==0)O.info=n;});O.info+=' meshes, avg tris '+Math.round(tr/S.length);
  const shot=(a,l,f)=>{c.up.set(0,1,0);c.position.set(X+a[0],gy+a[1],Z+a[2]);c.lookAt(X+l[0],gy+l[1],Z+l[2]);c.fov=f;c.aspect=16/9;c.updateProjectionMatrix();if(E.sun){E.sun.target.position.set(X,gy,Z);}rd.render(E.scene,c);O.push(rd.domElement.toDataURL('image/jpeg',.9));};
  E.hands&&E.hands.g&&(E.hands.g.visible=false);
  shot([0,1.75,7.2],[0,0.85,0],38);shot([-1.6,1.75,1.9],[-1.6,1.55,0],48);shot([1.7,1.75,1.9],[1.7,1.55,0],48);shot([2.5,2.0,-6.5],[0,0.9,0],40);
  return {O:[...O],i:O.info,tex:Game.texWeave.image.width};},which);
 us.O.forEach((u,i)=>fs.writeFileSync(`${out}/people${i}.jpg`,Buffer.from(u.split(',')[1],'base64')));console.log(us.i,us.tex,'errs',errs.length,errs.slice(0,3));process.exit(0)})().catch(e=>{console.log('FAIL',e.message.slice(0,600));process.exit(1)});
