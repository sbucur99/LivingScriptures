// every ray the game's film audit casts, plus a 9x7 grid through each film camera view
const R=require('./rig.js'),fs=require('fs');const {out}=R.args;(async()=>{const {b,p,errs}=await R.open(R.save('s1_gather',0));await R.start(p);await R.step(p,5);
const r=await p.evaluate(sh=>{const T=THREE,proto=T.Raycaster.prototype,orig=proto.intersectObjects,rays=[],grid=[],cams=[];let n=0;
 proto.intersectObjects=function(L,rec){const h=orig.call(this,L,rec);rays.push(h.length?1:0);
  if(this.far!==0.55){ if(n%6===0){const o=this.ray.origin.clone(),d=this.ray.direction.clone(),far=this.far;cams.push([o.toArray(),d.toArray(),far]);
    const side=new T.Vector3().crossVectors(d,Math.abs(d.y)>0.9?new T.Vector3(1,0,0):new T.Vector3(0,1,0)).normalize(),up=new T.Vector3().crossVectors(side,d).normalize(),q=new T.Raycaster();q.camera=this.camera;let s='';
    if(cams.length%2===sh)for(let y=-3;y<=3;y++)for(let x=-4;x<=4;x++){q.set(o,d.clone().addScaledVector(side,x/4*1.2).addScaledVector(up,y/3*0.7).normalize());q.far=far;s+=orig.call(q,L,false).length?'1':'0';}grid.push(s);} n++; }
  return h;};
 const a=Exodus.debugCineAudit();proto.intersectObjects=orig;return {a,rays:rays.join(''),grid,cams};},+(R.args.only||0));
fs.writeFileSync(out,JSON.stringify(r));console.log(out,JSON.stringify(r.a),r.rays.length,r.grid.length,errs.length);process.exit(0)})().catch(e=>{console.log(e.message);process.exit(1)})
