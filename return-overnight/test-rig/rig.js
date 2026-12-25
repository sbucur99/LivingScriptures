// usage: node rig.js <gameDir> <outDir> [shots|smoke] [dsf]
const {chromium}=require('playwright'),http=require('http'),fs=require('fs'),path=require('path');
const [,,dir,out,mode='shots',dsf='1',only='']=process.argv;
const T={html:'text/html',js:'text/javascript',webp:'image/webp',png:'image/png',glb:'model/gltf-binary',mp3:'audio/mpeg',json:'application/json'};
const srv=http.createServer((q,r)=>{let p=decodeURIComponent(q.url.split('?')[0]);if(p==='/')p='/index.html';
 const f=path.join(dir,path.normalize(p));if(!f.startsWith(path.resolve(dir))||!fs.existsSync(f)){r.writeHead(404);return r.end();}
 r.writeHead(200,{'content-type':T[f.split('.').pop()]||'application/octet-stream'});fs.createReadStream(f).pipe(r);});
exports.open=async function(save,opts={}){
 await new Promise(k=>srv.listen(0,k));const url='http://127.0.0.1:'+srv.address().port+'/';
 const b=await chromium.launch({args:['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist']});
 const c=await b.newContext({viewport:process.env.PH?{width:+(process.env.PH.split('x')[0]>1?process.env.PH.split('x')[0]:780),height:+(process.env.PH.split('x')[1]||360)}:{width:1280,height:720},deviceScaleFactor:+dsf,serviceWorkers:'block'});
 await c.route(u=>!u.href.startsWith(url)&&u.protocol.startsWith('http'),r=>r.abort());
 const p=await c.newPage();const errs=[];
 p.on('pageerror',e=>errs.push('PAGEERROR '+e.message));p.on('console',m=>{if(m.type()==='error'&&!/ERR_FAILED/.test(m.text()))errs.push('CONSOLE '+m.text());});
 await p.addInitScript(s=>{ let x=12345;Math.random=()=>{x=(x+0x6D2B79F5)|0;let t=Math.imul(x^(x>>>15),1|x);t=(t+Math.imul(t^(t>>>7),61|t))^t;return((t^(t>>>14))>>>0)/4294967296;};
  if(s&&!localStorage.getItem('living-scriptures.saves.v1'))localStorage.setItem('living-scriptures.saves.v1',JSON.stringify(s));
  window.__raf=window.requestAnimationFrame.bind(window);window.__hold=false;
  window.requestAnimationFrame=f=>window.__hold?(window.__q=f,0):window.__raf(f);},save);
 await p.goto(url,{waitUntil:'load'});await p.waitForFunction(()=>window.ExCh3&&window.THREE&&window.Exodus);
 await p.waitForTimeout(1500);
 return {b,p,errs,srv};};
exports.args={dir,out,mode,only};
exports.save=(stage,mask=127)=>[{story_id:'exodus-part-1',completed:false,current_chapter:'ex3',completed_chapters:['ex1','ex2'],progress:25,flags:['ex3stage:'+stage,'ex3gmask:'+mask,'ex3stray:-1','ex3strays:0'],current_location:'midian',updated_at:'2026-12-25T00:00:00Z'}];
// deterministic stepping: fixed dt clock, manual frames
exports.start=async(p)=>{await p.evaluate(()=>{showScreen('scr-game');window.__hold=true;ExCh3.start(true);});await p.waitForTimeout(400);
 await p.evaluate(()=>{const c=Exodus.clock;let t=0;c.getDelta=function(){t+=1/30;this.elapsedTime=t;return 1/30;};});};
exports.step=(p,n)=>p.evaluate(n=>{const R=Game.renderer.render;Game.renderer.render=()=>{};try{for(let i=0;i<n;i++)Exodus.loop();}finally{Game.renderer.render=R;}},n);
