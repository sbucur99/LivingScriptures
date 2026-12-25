// animal lineup. node animals.js DIR OUT
const R=require('./rig.js'),fs=require('fs');const {out}=R.args;
(async()=>{fs.mkdirSync(out,{recursive:true});const {b,p,errs}=await R.open(null);
 await p.evaluate(()=>{window.__hold=true;startSandboxChapter(STORIES.find(s=>s.id==='exodus-part-1'),3);});await p.waitForTimeout(5000);
 const r=await p.evaluate(()=>{const E=Exodus,c=Game.camera,rd=Game.renderer,O=[];E.loop();const X=-60,Z=60,gy=EXB.ground(X,Z),g=new THREE.Group();E.scene.add(g);if(c.parent!==E.scene)E.scene.add(c);E.hands&&E.hands.g&&(E.hands.g.visible=false);
  ['sheep','goat','donkey','cow','horse','wolf','dog','camel','ox','cat','lamb'].forEach((k,i)=>{try{const a=Game.Wave1Animals.build(k,{});a.group.position.set(X+(i%6-2.5)*1.9,gy,Z-(i>5?3.2:0));a.group.rotation.y=1.2;g.add(a.group);let t=0,n=0;a.group.traverse(m=>{if(m.isMesh){n++;t+=(m.geometry.index?m.geometry.index.count:m.geometry.attributes.position.count)/3}});O.push(k+':'+n+'/'+Math.round(t));}catch(e){O.push(k+' '+e.message.slice(0,60))}});
  for(let i=0;i<40;i++)E.loop();
  const shot=(a,l,f)=>{c.up.set(0,1,0);c.position.set(X+a[0],gy+a[1],Z+a[2]);c.lookAt(X+l[0],gy+l[1],Z+l[2]);c.fov=f;c.aspect=16/9;c.updateProjectionMatrix();rd.render(E.scene,c);O.push(rd.domElement.toDataURL('image/jpeg',.9));};
  shot([0,2.2,8.5],[0,.6,-1],50);shot([-2.6,1.1,2.9],[-2.8,.5,-.4],55);shot([3.6,1.1,2.9],[2.6,.6,-.4],55);return O;});
 let n=0;console.log(r.filter(u=>u.length<90).join(' '),'errs',errs.length,errs.slice(0,3));r.filter(u=>u.length>90).forEach(u=>fs.writeFileSync(`${out}/an${n++}.jpg`,Buffer.from(u.split(',')[1],'base64')));process.exit(0)})().catch(e=>{console.log('FAIL',e.message.slice(0,900));process.exit(1)});
