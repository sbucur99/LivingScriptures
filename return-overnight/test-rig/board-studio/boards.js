/* ════ OVN BOARDS — BEGIN ════
   The minigame and reading boards, rendered. Pictures only: every
   board keeps its own rules, hit areas, timing, words and layout —
   the painters below read the same state the drawn boards read.
   The pictures (assets/boards/*.webp) are original renders of this
   game's own things, made for this project in Blender; nothing in
   them is third-party. A set loads when its chapter does; until a
   set has arrived, or if it never does, the board draws itself the
   way it always has. */
var BDX={ on:true, HD:1.5, I:{}, G:{},
  SETS:{
    nile:"n_plate n_f0 n_f1 n_f2 n_f3 n_f4 n_perch n_turtle n_pots n_croc0 n_croc1 n_fisher",
    craft:"c_bare c_woven c_sealed", door:"d_plate d_blood d_hyssop0 d_hyssop1",
    battle:"l_battle l_arms m_body m_armL m_armR m_rod m_fight m_sup",
    run:"l_rsky l_rridge l_rground z_char z_mrun",
    flood:"o_flood n_f0 n_f1 n_f2 n_f3 n_f4", look:"l_look", pack:"o_pack o_packs", pitch:"o_pitch0 o_pitch1",
    dig:"x_dirt x_tunnel x_digset x_shelf", whittle:"x_bench x_bark x_peeled x_logtop x_knife",
    palace:"x_palace", parch:"z_parch",
    hammer:"h_track h_plank h_nail", cover:"o_cover o_sky", beam:"o_beam b_beam b_lamb", leaks:"o_leaks k_hole k_plug k_spray",
    sort:"z_yard s_ovine s_bovine s_bird s_canine s_feline s_equine g_ovine g_bovine g_bird",
    dodge:"z_street t_back t_front t_noah t_tomato t_sandal t_bread t_pot", gate:"z_gate z_leafL z_leafR",
    brick:"k_sheaf k_mud k_mud2 k_mold k_brick k_man k_lift",
    x10:"x_t_lamp x_t_table x_t_inc x_t_balt x_t_laver x_t_tables x_t_ark x_t_sanctuary" },
  url:function(n){ return "assets/boards/"+n+".webp"; },
  load:function(set){ var s=this.G[set]; if(s)return s;
    var names=this.SETS[set].split(" "), self=this; s=this.G[set]={ready:false,left:names.length,cbs:[]};
    names.forEach(function(n){ var im=self.I[n]; if(!im){ im=self.I[n]=new Image(); im.decoding="async"; im.src=self.url(n); }
      var ok=function(){ if(--s.left===0){ s.ready=true; self.dress(set); s.cbs.splice(0).forEach(function(f){ try{ f(); }catch(e){} }); } };
      if(im.complete&&im.naturalWidth)ok(); else im.addEventListener("load",ok,{once:true}); });
    return s; },
  /* is the set here? if not, start it on its way; cb runs once it lands */
  ok:function(set,cb){ if(!this.on)return false; var s=this.load(set); if(!s.ready&&cb)s.cbs.push(cb); return s.ready; },
  /* the chapter being played fetches its own boards ahead of time */
  CH:{ark:["pitch","hammer","cover","beam","leaks","flood","look","pack","sort","dodge","gate"],
    ex:{1:["craft"],2:["palace","nile","dig"],3:["whittle"],4:["brick","parch"],5:["brick"],6:["door"],7:["run"],8:["battle"],10:["x10"]}},
  tick:function(){ if(!this.on)return; var L=null;
    try{ if(window.Exodus&&Exodus.active)L=this.CH.ex[parseInt(String(Exodus.chapter&&Exodus.chapter.id||"").replace(/\D/g,""),10)||0]||null;
      else if(window.Game&&Game.running)L=this.CH.ark; }catch(e){}
    if(!L)return;
    for(var i=0;i<L.length;i++)if(this.G[L[i]]&&!this.G[L[i]].ready&&!this.G[L[i]].late){ this.G[L[i]].late=1; return; } else if(!this.G[L[i]]){ this.load(L[i]); return; } /* one set a tick: never a burst */ },
  /* the boards built of page elements: once their set is here, a
     class puts the pictures on the same elements at the same sizes */
  CSS:{
    hammer:"#hammer-track{background:#7d5a33 url(h_track) 0 0/100% 100%}#hammer-plankend{background:#8a683c url(h_plank) 0 0/100% 100%}#hammer-nail-head,#hammer-nail-shaft{visibility:hidden}.bdx-nail{position:absolute;left:50%;bottom:-6px;width:17px;height:42px;margin-left:-8.5px}",
    cover:"#cover-stage{background:#5d6770 url(o_sky) 0 0/100% 100%}#cover-panel{background:url(o_cover) 0 0/100% 100%;box-shadow:none;border-color:rgba(0,0,0,0)}#cover-panel::after{display:none}#cover-grip{visibility:hidden}",
    beam:"#beam-stage{position:relative;background:#1c1108 url(o_beam) 0 0/100% 100%;border-radius:10px}#beam-pic{background:none}#beam-pic-scene{display:none}#beam-pic-beam{top:12px;height:35px;border:0;border-radius:0;background:url(b_beam) 0 0/100% 100%;box-shadow:none}#beam-meter{z-index:1}.bdx-lamb{position:absolute;right:7%;bottom:9%;width:auto;height:28%}",
    leaks:"#leak-grid{background:#3a2612 url(o_leaks) 0 0/cover;border-radius:10px}.leak-cell{background:rgba(255,226,160,.03);border-color:rgba(255,226,160,.20)}.leak-cell .hole{width:92%;height:92%;background:url(k_hole) 0 0/100% 100%;border-radius:0}.leak-cell .plug{width:96%;height:96%;background:url(k_plug) 0 0/100% 100%;border-radius:0;box-shadow:none}.leak-cell .spray{background:url(k_spray) 0 0/100% 100%;border-radius:0}",
    sort:"#sort-board{background:#5c6f35 url(z_yard) 0 0/cover}#sort-board::before{display:none}.sort-chip img{width:100%;height:100%;object-fit:contain;display:block;pointer-events:none;transform-origin:50% 50%}",
    dodge:"#dodge-field{background:#c99f62 url(z_street) 0 0/cover}#dodge-crowd img,#dodge-crowd-back img,#dodge-player img,.proj img{width:100%;height:auto;display:block}#dodge-player img,.proj img{height:100%;object-fit:contain}",
    gate:".bdx-gate{position:absolute;inset:0;width:100%;height:100%;object-fit:fill}#door-scene>path,#door-scene>ellipse,#door-leaf-l,#door-leaf-r{display:none}#door-scene{z-index:1}",
    brick:".ex4-art-stubble{background:url(k_sheaf) 50% 0/contain no-repeat;width:min(86px,16cqh)}.ex4-art-stubble i{display:none}.ex4-art-mud{border-radius:0;box-shadow:none;width:min(98px,22cqw);height:min(60px,12cqh)}.ex4-art-mud .ex4-fleck{visibility:hidden}.bdx-mud{position:absolute;inset:0;width:100%;height:100%;object-fit:contain}.ex4-mold{border-color:rgba(0,0,0,0);background:none;box-shadow:none}.ex4-moldfill,.ex4-mold.leveled .ex4-moldfill{left:4%;right:4%;background:url(k_brick) 0 0/cover;box-shadow:none}.ex4-moldfill{filter:brightness(.62)}.ex4-mold.leveled .ex4-moldfill{filter:none}.bdx-frame{position:absolute;left:-6%;top:-10%;width:112%;height:122%}.ex4-art-lift svg,#ex4-board-overseer svg{display:none}.ex4-art-lift img{height:100%;width:auto}#ex4-board-overseer img{height:46px;width:auto;flex:0 0 auto}.ex4-slot.filled{background:url(k_brick) 0 0/cover;box-shadow:none}",
    x10:".x10-art img{display:block;width:100%;height:auto}" },
  img:function(n,c){ return "<img src='"+this.url(n)+"' alt='' draggable='false'"+(c?" class='"+c+"'":"")+">"; },
  dress:function(set){ var self=this, css=this.CSS[set]; if(!css)return;
    var st=document.createElement("style"); st.textContent=css.replace(/([^{}]+)\{/g,function(m,q){ return q.split(",").map(function(x){ return "html body "+x.trim(); }).join(",")+"{"; }).replace(/url\(([a-z]_\w+)\)/g,function(m,n){ return 'url("'+self.url(n)+'")'; }); document.head.appendChild(st);
    var add=function(id,h,where){ var e=typeof id==="string"?document.getElementById(id):id; if(e)e.insertAdjacentHTML(where||"beforeend",h); return e; }, I=function(n,c){ return self.img(n,c); };
    if(set==="hammer")add("hammer-nail",I("h_nail","bdx-nail"));
    else if(set==="beam"){ add("beam-stage",I("b_lamb","bdx-lamb"),"afterbegin"); this.lamb=document.querySelector(".bdx-lamb"); }
    else if(set==="gate"){ add("door-stage",I("z_gate","bdx-gate")+I("z_leafL","bdx-gate bdx-l")+I("z_leafR","bdx-gate bdx-r"),"afterbegin"); this.gL=document.querySelector(".bdx-l"); this.gR=document.querySelector(".bdx-r");
      /* the headset copies the drawing without the page's styles: hide by attribute too */
      Array.prototype.forEach.call(document.querySelectorAll("#door-scene>path,#door-scene>ellipse,#door-leaf-l,#door-leaf-r"),function(e){ e.setAttribute("display","none"); });
      this.gL.style.transformOrigin="20% 100%"; this.gR.style.transformOrigin="80% 100%"; }
    else if(set==="dodge"){ add("dodge-player",I("t_noah")); var o=document.querySelector("#dodge-player svg"); if(o)o.style.display="none"; this.crowd(); }
    else if(set==="brick"){ add("ex4-mud-pit",I("k_mud","bdx-mud")+I("k_mud2","bdx-mud")); this.mud=document.querySelectorAll(".bdx-mud"); if(this.mud[1])this.mud[1].style.opacity="0";
      add("ex4-mold-0",I("k_mold","bdx-frame")); add("ex4-mold-1",I("k_mold","bdx-frame")); add(document.querySelector(".ex4-art-lift"),I("k_lift")); add("ex4-board-overseer",I("k_man"),"afterbegin"); } },
  crowd:function(){ if(!this.G.dodge||!this.G.dodge.ready)return; var f=document.getElementById("dodge-crowd"), b=document.getElementById("dodge-crowd-back");
    if(f&&!f._bdx){ f._bdx=1; f.innerHTML=this.img("t_front"); } if(b&&!b._bdx){ b._bdx=1; b.innerHTML=this.img("t_back"); } },
  door7:function(a){ if(this.gL){ this.gL.style.transform="rotate("+(-a).toFixed(2)+"deg)"; this.gR.style.transform="rotate("+a.toFixed(2)+"deg)"; } },
  /* sharper boards: the same 880-wide drawing on a finer canvas */
  hd:function(g,W,H){ var c=g.canvas, k=this.HD, w=Math.round(W*k); if(c.width!==w){ c.width=w; c.height=Math.round(H*k); }
    g.setTransform(k,0,0,k,0,0); g.imageSmoothingQuality="high"; },
  /* a board's canvas is stretched to its panel; people drawn on it
     are narrowed by the same amount, so they stand true */
  kx:function(g,W,H){ var c=g.canvas, n=performance.now(); if(c._kx&&n-c._kt<600)return c._kx; c._kt=n;
    var w=c.offsetWidth, h=c.offsetHeight, k=w&&h?(h/H)/(w/W):1; return c._kx=Math.max(0.34,Math.min(1.1,k)); },
  d:function(g,n,x,y,w,h){ g.drawImage(this.I[n],x,y,w,h); },
  /* a piece of a sheet: L is the sheet's width in its own units */
  c:function(g,n,L,sx,sy,sw,sh,dx,dy,dw,dh){ var im=this.I[n], k=im.naturalWidth/L; g.drawImage(im,sx*k,sy*k,sw*k,sh*k,dx,dy,dw,dh); },
  motes:function(g,t,x0,x1,y0,y1,rgb){ for(var i=0;i<7;i++){ var a=0.08+0.12*(0.5+0.5*Math.sin(t*0.6+i*1.37));
      g.fillStyle="rgba("+rgb+","+a.toFixed(3)+")"; g.beginPath();
      g.arc(x0+((i*0.371)%1)*(x1-x0)+Math.sin(t*0.26+i*1.93)*18,y0+((i*0.617)%1)*(y1-y0)+Math.cos(t*0.19+i*2.41)*12,1.4+((i*7)%3)*0.5,0,7); g.fill(); } },

  /* ── fish: one render, its tail beating in slices ── */
  FISH:{"#b7a24f":0,"#8fa653":1,"#c2b280":2,"#7d9b76":3,"#a8b8b0":4,"#f0d488":0,
    "#c7d3da":4,"#8fb0c4":3,"#d9b36a":0,"#93b06e":1,"#bd8560":2},
  fish:function(g,len,col,perch,ph){ var im=this.I[perch?"n_perch":"n_f"+(this.FISH[col]||0)]; if(!im)return;
    var s=len/400, k=im.naturalWidth/600, N=len>60?16:10, w=600/N;
    if(ph==null)ph=performance.now()*0.007;
    for(var i=0;i<N;i++){ var x=i*w, u=1-Math.min(1,(x+w/2)/470), a=u*u*30*Math.sin(ph+u*2.6);
      g.drawImage(im,x*k,0,Math.min(w+3,600-x)*k,340*k,(x-344)*s,(a-170)*s,Math.min(w+3,600-x)*s,340*s); } },
  shade:function(n,rgb){ var key=n+rgb, c=this.I[key]; if(c)return c; var im=this.I[n]; c=this.I[key]=document.createElement("canvas");
    c.width=im.naturalWidth; c.height=im.naturalHeight; var q=c.getContext("2d"); q.drawImage(im,0,0); q.globalCompositeOperation="source-in";
    q.fillStyle=rgb; q.fillRect(0,0,c.width,c.height); return c; },
  POT:{amphora:0,potshard:1,baitpot:2,basket:3,dock:4},
  pot:function(g,k,s){ this.c(g,"n_pots",800,this.POT[k]*160,0,160,180,-80*s,-95*s,160*s,180*s); },
  nileEnt:function(g,e){ g.save(); g.translate(e.x,e.y);
    if(e.kind==="fish"){ if(e.vx<0)g.scale(-1,1); g.rotate(Math.sin(e.ph)*0.06); this.fish(g,e.len,e.col,false,e.ph*2.2); }
    else if(e.kind==="turtle"){ if(e.vx<0)g.scale(-1,1); g.rotate(Math.sin(e.ph*1.1)*0.06); var s=27/102; this.d(g,"n_turtle",-140*s,-84*s,300*s,180*s); }
    else { g.rotate((e.rot||0)+Math.sin((e.ph||0)*0.7)*0.1); this.pot(g,e.kind,0.25); }
    g.restore(); },
  nile:function(N,g,S,t){ var W=N.W,H=N.H,SURF=N.SURF,hx=N.HOOKX,self=this,i;
    this.d(g,"n_plate",0,0,W,H);
    /* the river moves: shafts, caustics, bubbles, all on the board's clock */
    [470,600,720].forEach(function(r0){ g.fillStyle="rgba(216,238,250,"+(0.045+0.03*Math.sin(t*0.7+r0*0.013)).toFixed(3)+")";
      g.beginPath(); g.moveTo(r0,SURF); g.lineTo(r0+46,SURF); g.lineTo(r0+140,H); g.lineTo(r0+70,H); g.closePath(); g.fill(); });
    for(i=0;i<9;i++){ g.fillStyle="rgba(214,240,246,"+(0.04+0.05*(0.5+0.5*Math.sin(t*1.3+i*1.71))).toFixed(3)+")";
      g.beginPath(); g.ellipse(40+((i*211)%800),498+((i*31)%16),16+((i*7)%12),3,0,0,7); g.fill(); }
    var bx=[52,96,706,792,838];
    for(i=0;i<10;i++){ var cy=((t*0.11+i*0.173)%1+1)%1, by=484-cy*320, b2=bx[i%5]+Math.sin(t*1.6+i*2.2)*4+cy*7, r=1.6+cy*2.6;
      g.strokeStyle="rgba(226,246,252,"+(0.5*(1-cy)).toFixed(3)+")"; g.lineWidth=1; g.beginPath(); g.arc(b2,by,r,0,7); g.stroke();
      g.fillStyle="rgba(255,255,255,"+(0.5*(1-cy)).toFixed(3)+")"; g.beginPath(); g.arc(b2-r*0.35,by-r*0.35,r*0.28,0,7); g.fill(); }
    var P=S.perch;
    if(P&&S.phase==="shadow"){ var s0=P.len/400; g.save(); g.translate(P.x,P.y); g.globalAlpha=0.34;
      g.drawImage(this.shade("n_perch","#0a1a22"),-344*s0,-170*s0,600*s0,340*s0); g.restore(); }
    S.ents.forEach(function(e){ self.nileEnt(g,e); });
    if(P&&S.phase==="swim"){ g.save(); g.translate(P.x,P.y); if(P.vx<0)g.scale(-1,1); this.fish(g,P.len,"",true,t*5); g.restore(); }
    if(S.croc.st!=="idle"){ var C=S.croc, x=C.x, warn=C.st==="warn"; g.save(); g.globalAlpha=C.st==="retreat"?Math.max(0,C.t/1.6):1;
      g.lineWidth=2.4;
      for(var r2=0;r2<3;r2++){ var rr=16+((t*34+r2*34)%102); g.strokeStyle="rgba(232,248,252,"+(0.6*(1-(rr-16)/102)).toFixed(3)+")";
        g.beginPath(); g.ellipse(x+88,SURF+7,rr,rr*0.24,0,0,6.29); g.stroke(); }
      this.d(g,warn?"n_croc1":"n_croc0",x-62,SURF-60+(warn?-3:0)+Math.sin(t*1.9)*1.2,490,140);
      g.strokeStyle="rgba(238,250,252,0.75)"; g.lineWidth=2; g.beginPath(); g.moveTo(x+44,SURF+9);
      g.quadraticCurveTo(x+100,SURF+5+Math.sin(t*2)*1.5,x+170,SURF+8); g.quadraticCurveTo(x+220,SURF+10,x+262,SURF+8); g.stroke(); g.restore(); }
    g.strokeStyle="rgba(226,246,252,0.42)"; g.lineWidth=1.8; g.beginPath();
    for(var wx=0;wx<=W;wx+=22){ var wy=SURF+Math.sin(wx*0.045+t*2.6)*1.8; if(!wx)g.moveTo(wx,wy); else g.lineTo(wx,wy); } g.stroke();
    /* on the dock: the catch, the bait, the fisher */
    var pool=function(px,rx){ g.fillStyle="rgba(12,6,1,0.34)"; g.beginPath(); g.ellipse(px,90,rx,3,0,0,7); g.fill(); };
    pool(196,30); for(i=0;i<Math.min(S.caught,6);i++){ g.save(); g.translate(180+i*6.5,70); g.rotate(-1.57+(i%3-1)*0.24); g.scale(-1,1); this.fish(g,24,["#c2b280","#b7a24f","#8fa653"][i%3],false,0); g.restore(); }
    g.save(); g.translate(196,78); this.pot(g,"basket",0.37); g.restore();
    pool(362,15); g.save(); g.translate(362,81); this.pot(g,"dock",0.31); g.restore();
    g.fillStyle="#ead9b0"; for(i=0;i<Math.min(S.bait,5);i++){ g.beginPath(); g.arc(354+i*4,69.5-(i%2)*1.6,2.4,0,7); g.fill(); }
    pool(282,14); this.d(g,"n_fisher",242,-10,90,110);
    /* rod, line, what hangs on it, the hook: foremost of all */
    g.lineCap="round"; g.strokeStyle="#3f2a12"; g.lineWidth=3.4; g.beginPath(); g.moveTo(292,49); g.lineTo(hx,20); g.stroke();
    g.strokeStyle="rgba(214,166,98,0.8)"; g.lineWidth=1.2; g.beginPath(); g.moveTo(292,48); g.lineTo(hx,19.2); g.stroke();
    g.strokeStyle="rgba(240,238,225,0.85)"; g.lineWidth=1.5; g.beginPath(); g.moveTo(hx,20); g.lineTo(hx,S.hookY); g.stroke();
    if(S.held){ g.save(); g.translate(hx,S.hookY+(S.held==="perch"?12:S.held==="pot"?12:8));
      if(S.held==="fish"){ g.rotate(-1.15+Math.sin(t*9)*0.14); this.fish(g,42,"#b7a24f",false,t*16); }
      else if(S.held==="pot")this.pot(g,"baitpot",0.25);
      else { g.rotate(-1.05+Math.sin(t*5)*0.07); this.fish(g,190,"",true,t*9); } g.restore(); }
    g.strokeStyle="#5b5d63"; g.lineWidth=3; g.beginPath(); g.arc(hx,S.hookY+4,4.4,Math.PI*0.6,Math.PI*1.9); g.stroke();
    g.strokeStyle="#eef0f5"; g.lineWidth=1.4; g.beginPath(); g.arc(hx-0.4,S.hookY+3.6,4.4,Math.PI*0.6,Math.PI*1.9); g.stroke();
    if(S.baited){ g.fillStyle="#ead9b0"; g.beginPath(); g.arc(hx,S.hookY+3,3.6,0,7); g.fill(); g.fillStyle="rgba(255,255,255,0.6)"; g.beginPath(); g.arc(hx-1,S.hookY+2,1.2,0,7); g.fill(); } },

  /* ── the flood, over the side of the ark ── */
  flood:function(g,F){ var t=F.last*0.001, i, self=this; this.d(g,"o_flood",0,0,880,440);
    var dx=Math.sin(t*0.21)*12; g.fillStyle="rgba(214,236,252,"+(0.05+0.025*Math.sin(t*0.6)).toFixed(3)+")";
    [120,330,560].forEach(function(r){ g.beginPath(); g.moveTo(r+dx,0); g.lineTo(r+54+dx,0); g.lineTo(r+150+dx,440); g.lineTo(r+84+dx,440); g.closePath(); g.fill(); });
    g.fillStyle="rgba(226,242,252,0.6)";
    for(i=0;i<22;i++){ g.globalAlpha=0.10+0.18*(0.5+0.5*Math.sin(t*1.3+i*2.1)); g.beginPath();
      g.arc((i*173+((i*37)%60))%800+Math.sin(t*0.4+i*1.7)*7,440-(((i*89)+(t*(7+(i%4)*3)))%452),1.1+(i%3)*0.5,0,7); g.fill(); }
    g.globalAlpha=1;
    F.fish.forEach(function(f,n){ g.save(); g.translate(f.x,f.y); if(f.vx<0)g.scale(-1,1); self.fish(g,f.len,f.col,false,t*7+n*1.7); g.restore(); });
    /* the hull stands nearest: fish pass behind it into its shade */
    this.c(g,"o_flood",880,806,0,74,440,806,0,74,440);
    g.fillStyle="rgba(255,176,84,"+(0.10+0.06*Math.sin(t*4)+0.03*Math.sin(t*13.7)).toFixed(3)+")"; g.fillRect(821,29,44,58); },

  /* ── the bulrush basket ── */
  craft:function(g,C,E){ var TOP=E.CRAFT_TOP, BOT=E.CRAFT_BOT, RH=E.CRAFT_ROWH; this.d(g,"c_bare",0,0,880,560);
    for(var r=0;r<6;r++){ var y0=E.craftRowY(r), w=880;
      if(!(C.phase==="seal"||r<C.threadRow)){ if(r!==C.threadRow||C.phase!=="weave")continue; w=Math.max(0,Math.min(880,C.tipX)); }
      if(w>0)this.c(g,"c_woven",880,0,y0,w,RH,0,y0,w,RH); }
    if(C.phase==="seal"||C.threadRow>=6)this.d(g,"c_woven",0,0,880,560); },
  craftSeal:function(g,sm){ if(sm.done){ this.d(g,"c_sealed",0,0,880,560); return; }
    g.save(); g.beginPath(); var any=false;
    sm.cells.forEach(function(c){ if(c.on){ any=true; g.moveTo(c.x+19,c.y); g.arc(c.x,c.y,19,0,7); } });
    if(any){ g.clip(); this.d(g,"c_sealed",0,0,880,560); } g.restore(); },

  /* ── the Passover doorway ── */
  door:function(D,g,S){ var t=performance.now()/1000, T=D.doorTargets(), i; this.d(g,"d_plate",0,0,880,600);
    var fl=0.05+0.03*Math.sin(t*5.1)+0.02*Math.sin(t*12.7), lg=g.createRadialGradient(440,340,30,440,340,330);
    lg.addColorStop(0,"rgba(255,170,80,"+Math.max(0,fl).toFixed(3)+")"); lg.addColorStop(1,"rgba(255,170,80,0)"); g.fillStyle=lg; g.fillRect(0,0,880,600);
    this.motes(g,t,180,700,90,470,"255,238,196");
    for(i=0;i<3;i++){ var p=S.prog[i]; if(p<=0)continue; var q=T[i], k; g.save(); g.beginPath();
      if(i<2){ var x0=q.x+4, w=q.w-8, yb=166+p*300; g.moveTo(x0,150); g.lineTo(x0+w,150);
        for(k=8;k>=0;k--){ var fx=x0+w*k/8; g.lineTo(fx,yb+[4,16,30,12,2,13,6,20,5][(k+i*2)%9]*p); } }
      else { var xe=350+176*p; g.moveTo(340,100); g.lineTo(xe,100); g.lineTo(xe+4,112); g.lineTo(xe-3,122); g.lineTo(xe+5,134); g.lineTo(xe-2,150); g.lineTo(xe-6,170); g.lineTo(340,170); }
      g.closePath(); g.clip(); this.c(g,"d_blood",880,320,90,240,500,320,90,240,500); g.restore(); } },
  basin:function(g,S){ var n=performance.now(), s=Math.sin(n/620)*3;
    g.fillStyle="rgba(255,190,150,"+(0.14+0.06*Math.sin(n/430)).toFixed(3)+")"; g.beginPath(); g.ellipse(138+s,461,15,3,-0.2,0,7); g.fill();
    if(!S.loaded&&!S.done){ g.strokeStyle="rgba(255,214,120,"+(0.5+0.4*Math.sin(n*0.006)).toFixed(2)+")"; g.lineWidth=3; g.beginPath(); g.ellipse(150,464,74,24,0,0,7); g.stroke(); }
    var x=S.px, y=S.py-(S.off||0), im=S.loaded?"d_hyssop1":"d_hyssop0";
    g.save(); g.globalAlpha=0.28; g.drawImage(this.shade(im,"#0c0602"),x-50,y-41,110,130); g.restore();
    this.d(g,im,x-60,y-52,110,130); },

  /* ── the hill over Rephidim ── */
  arm:function(g,side,x,y,s,a){ g.save(); g.translate(x,y); g.rotate(side*(a+0.272)); this.d(g,side<0?"m_armL":"m_armR",-75*s,-230*s,150*s,280*s); g.restore();
    return [x+Math.sin(a)*187*s*side,y-Math.cos(a)*187*s]; },
  moses:function(g,mx,sy,s,a){ var R=[mx+34*s+Math.sin(a)*187*s,sy-Math.cos(a)*187*s];
    g.save(); g.translate(R[0],R[1]+6*s); g.rotate(0.12+a*0.35); this.d(g,"m_rod",-30*s,-190*s,60*s,330*s); g.restore();
    this.arm(g,-1,mx-34*s,sy,s,a); this.arm(g,1,mx+34*s,sy,s,a); this.d(g,"m_body",mx-210*s,sy-170*s,420*s,620*s);
    return R; },
  SQ:{i:[0,1,2,3,4,1],a:[5,4,3,2,1,4]},
  man:function(g,px,py,s,row,ph,t,lean,down){ var isr=row<2, q=(isr?this.SQ.i:this.SQ.a)[Math.floor((((t*0.9+ph*0.371)%1+1)%1)*6)%6];
    g.fillStyle="rgba(30,16,4,0.30)"; g.beginPath(); g.ellipse(px,py+1,13*s,2.6*s,0,0,7); g.fill();
    g.save(); g.translate(px,py); g.scale(this._k||1,1); if(down)g.rotate(isr?-1.45:1.45); else { g.rotate(lean*0.10); g.translate(0,-Math.abs(Math.sin(t*7+ph))*1.6*s); }
    var x0=isr?-3:-25; this.c(g,"m_fight",420,q*70+x0,row*70,97,70,(x0-35)*s,-62*s,97*s,70*s); g.restore(); },
  battle:function(E,x){ var B=E.battle, t=B.t, fm=(B.meter-50)/50, i, K=this._k=this.kx(x,880,560); this.d(x,"l_battle",0,0,880,560);
    /* the day goes over to evening as the meter climbs: "until the going down of the sun" */
    var dusk=Math.min(1,Math.max(0,(B.meter-55)/45))*0.65+(B.stabilized?0.15:0);
    if(dusk>0.01){ x.save(); x.globalCompositeOperation="multiply"; x.globalAlpha=dusk; var dg=x.createLinearGradient(0,0,0,560);
      dg.addColorStop(0,"#7a6a9c"); dg.addColorStop(0.6,"#f0a468"); dg.addColorStop(1,"#c98a5c"); x.fillStyle=dg; x.fillRect(0,0,880,560); x.restore(); }
    var sx=700-B.meter*2.4, sy=88+B.meter*1.5, sg=x.createRadialGradient(sx,sy,3,sx,sy,120); x.save(); x.globalCompositeOperation="screen";
    sg.addColorStop(0,"rgba(255,244,208,1)"); sg.addColorStop(0.16,"rgba(255,232,170,0.85)"); sg.addColorStop(0.3,"rgba(255,206,130,0.30)"); sg.addColorStop(1,"rgba(255,190,110,0)");
    x.translate(sx*(1-K),0); x.scale(K,1); x.fillStyle=sg; x.fillRect(sx-120,sy-120,240,240); x.restore();
    if(E._bpT==null||B.t<E._bpT){ E._bpT=B.t; E._bpM=B.meter; E._bVel=0; E._bFx=fm; }
    var dt=B.t-E._bpT; if(dt>0.0001){ var v=(B.meter-E._bpM)/dt; E._bVel+=(v-E._bVel)*Math.min(1,dt*4.5); E._bpM=B.meter; E._bpT=B.t; E._bFx+=(fm-E._bFx)*Math.min(1,dt*2.4); }
    var fe=E._bFx, vel=E._bVel, fx=500+fe*190, lean=Math.max(-1,Math.min(1,vel*0.5));
    var fI=fe<0?Math.round(-fe*5):0, fA=fe>0?Math.round(fe*5):0, r, c;
    for(r=0;r<4;r++)for(c=0;c<12;c++){ var o=(c*7)%12, s=0.80+r*0.07, y=462+r*22+((c*5)%4)*1.6, off=20+c*(19+r*1.5)+r*5;
      this.man(x,fx-off,y,s,r%2,c*1.31+r,t,lean,r===0?o<fI:(r===1&&o<Math.max(0,fI-3)));
      this.man(x,fx+off,y,s,2+r%2,c*1.73+r*2,t,lean,r===0?o<fA:(r===1&&o<Math.max(0,fA-3))); }
    var cl=0.45+Math.min(0.5,Math.abs(vel)*0.28)+Math.abs(fe)*0.25, N=5+Math.round(cl*6);
    for(i=0;i<N;i++){ var dx=fx+Math.sin(t*1.3+i*2.1)*46, dy=468+((i*29)%76), dr=26+((t*14+i*9)%22), g2=x.createRadialGradient(dx,dy,2,dx,dy,dr);
      g2.addColorStop(0,"rgba(226,196,150,"+(0.16+0.18*cl).toFixed(3)+")"); g2.addColorStop(1,"rgba(226,196,150,0)"); x.fillStyle=g2; x.beginPath(); x.arc(dx,dy,dr,0,7); x.fill(); }
    this.motes(x,t,240,800,380,520,"255,240,200");
    var mx=118, my=358, s2=0.19; x.fillStyle="rgba(26,12,2,0.32)"; x.beginPath(); x.ellipse(mx,my,26,4,0,0,7); x.fill();
    x.save(); x.translate(mx*(1-K),0); x.scale(K,1);
    if(B.stabilized){ this.c(x,"m_sup",320,0,0,160,220,mx-30-80*0.46,my-208*0.46,160*0.46,220*0.46); this.c(x,"m_sup",320,160,0,160,220,mx+30-75*0.46,my-208*0.46,160*0.46,220*0.46); }
    this.moses(x,mx,my-428*s2,s2,B.tilt*1.19); x.restore(); },
  arms:function(x,A,mx,sy){ var K=this._k=this.kx(x,880,560); this.d(x,"l_arms",0,0,880,560); var t=performance.now()/1000;
    var h=x.createRadialGradient(mx,sy+20,20,mx,sy+20,250); h.addColorStop(0,"rgba(255,232,180,0.34)"); h.addColorStop(1,"rgba(255,232,180,0)"); x.fillStyle=h; x.fillRect(mx-250,sy-230,500,500);
    this.motes(x,t,150,730,90,400,"255,240,200");
    /* a deeper sky up top, so the gold guides and the hand's glow read */
    var dk=x.createLinearGradient(0,0,0,330); dk.addColorStop(0,"rgba(38,44,70,0.72)"); dk.addColorStop(0.5,"rgba(52,50,70,0.5)"); dk.addColorStop(1,"rgba(60,50,60,0)"); x.fillStyle=dk; x.fillRect(0,0,880,330);
    /* the arm lies where the finger is: the board's angle, seen true */
    var a=A.ang*Math.PI/180, b=Math.atan(Math.tan(a)/K); x.save(); x.translate(mx*(1-K),0); x.scale(K,1); var R=this.moses(x,mx,sy,1,b); x.restore();
    return [mx+(R[0]-mx)*K,R[1]]; },
  strip:function(x,B,sx,sy,sw,sh,t){ var fm=(B.meter-50)/50, r, c; x.save(); x.beginPath(); x.rect(sx,sy,sw,sh); x.clip();
    this.c(x,"l_battle",880,0,300,880,240,sx,sy-14,sw,sw*240/880*0.42);
    x.fillStyle="#a98455"; x.fillRect(sx,sy+sh-26,sw,26); this.c(x,"l_battle",880,250,430,600,120,sx,sy+30,sw,sh-28);
    this.c(x,"l_battle",880,0,345,245,215,sx,sy+sh-34,86,60);
    this._k=this.kx(x,880,560); this.moses(x,sx+40,sy+sh-33-428*0.062,0.062,B.tilt*1.19);
    var fx=sx+sw/2+fm*(sw/2-60), lean=B.stabilized?0.55:(B.tilt<0.42?0.55:(B.tilt<0.60?-0.25:-0.9)), fI=fm<0?Math.round(-fm*4):0, fA=fm>0?Math.round(fm*4):0;
    for(r=0;r<2;r++)for(c=0;c<7;c++){ var y=sy+sh-20+r*14, off=14+c*21+r*7;
      this.man(x,fx-off,y,0.66,r,c*1.31+r,t,lean,r===1&&(c*5)%7<fI); this.man(x,fx+off,y,0.66,2+r,c*1.73+r,t,lean,r===1&&(c*5)%7<fA); }
    /* the caption band, word for word */
    x.fillStyle="rgba(20,12,6,0.48)"; x.fillRect(sx,sy,sw,19);
    x.fillStyle="rgba(255,233,176,0.95)"; x.font="700 11.5px Georgia,serif"; x.textAlign="left";
    x.fillText("THE BATTLE BELOW",sx+9,sy+13.5);
    x.textAlign="right";
    x.fillText(B.stabilized?"ISRAEL PREVAILS — HIS HANDS ARE HELD STEADY":(B.tilt>=0.60?"AMALEK PRESSES — RAISE HIS HANDS":(B.tilt>=0.42?"THE LINE WAVERS":"ISRAEL PRESSES FORWARD")),sx+sw-9,sy+13.5);
    x.restore(); x.textAlign="center"; x.strokeStyle="rgba(255,224,160,0.45)"; x.lineWidth=1.5; x.strokeRect(sx,sy,sw,sh); },

  /* ── the run to the sea ── */
  wrap:function(g,n,L,H,off,y,W){ off=((off%L)+L)%L; for(var x=-off;x<W;x+=L){ var a=Math.max(0,-x), w=Math.min(L-a,W-Math.max(0,x)); if(w>0)this.c(g,n,L,a,0,w,H,x+a,y,w+0.6,H); } },
  runBack:function(g,R,prog,W,H,hor){ var t=R.t,i; this.d(g,"l_rsky",0,0,880,330);
    for(i=0;i<22;i++){ var sy=8+((i*47)%110), a=0.2+0.5*(0.5+0.5*Math.sin(t*1.7+i*1.93))*(1-sy/150); g.fillStyle="rgba(240,244,255,"+Math.max(0,a).toFixed(3)+")"; g.fillRect((i*173)%860+8,sy,i%4?1.3:2,i%4?1.3:2); }
    this.wrap(g,"l_rridge",1800,90,R.d*6,hor-76,W);
    /* the sea ahead, wider as he nears it, and the pillar over it */
    var sw=70+prog*430, x0=W-sw; var sea=g.createLinearGradient(0,hor-34,0,hor);
    sea.addColorStop(0,"#6f7f9a"); sea.addColorStop(0.25,"#3c6382"); sea.addColorStop(1,"#173a52"); g.fillStyle=sea;
    g.beginPath(); g.moveTo(W,hor-34); g.lineTo(x0+60,hor-34); g.quadraticCurveTo(x0+26,hor-26,x0+34,hor-17); g.quadraticCurveTo(x0+6,hor-12,x0-14,hor); g.lineTo(W,hor); g.closePath(); g.fill();
    var sr=g.createLinearGradient(640,0,740,0); sr.addColorStop(0,"rgba(255,190,120,0)"); sr.addColorStop(0.5,"rgba(255,206,140,0.45)"); sr.addColorStop(1,"rgba(255,190,120,0)");
    if(x0<700){ g.fillStyle=sr; g.fillRect(Math.max(640,x0+40),hor-34,740-Math.max(640,x0+40),34); } g.lineCap="round";
    for(i=0;i<13;i++){ var gx=x0+36+((i*67)%Math.max(30,sw-50)), gy=hor-31+((i*29)%30), ga=0.5+0.5*Math.sin(t*3.1+i*1.71); if(ga<0.35)continue;
      g.strokeStyle="rgba(255,226,180,"+(ga*0.7).toFixed(2)+")"; g.lineWidth=1.5; g.beginPath(); g.moveTo(gx,gy); g.lineTo(gx+6+ga*7,gy); g.stroke(); }
    var px=W-sw*0.4, f=1+(Math.sin(t*9.3)*0.5+Math.sin(t*21.7+1.3)*0.5)*0.08, pw=(10+prog*22)*f; g.save(); g.globalCompositeOperation="screen";
    var pg=g.createRadialGradient(px,hor-110,6,px,hor-110,150+prog*90); pg.addColorStop(0,"rgba(255,176,90,0.50)"); pg.addColorStop(1,"rgba(255,150,60,0)"); g.fillStyle=pg; g.fillRect(px-240,hor-318,480,318);
    [[1.5,0.30,"255,120,40"],[1,0.65,"255,164,70"],[0.5,0.95,"255,232,170"]].forEach(function(L,j){ var k=pw*L[0], gr=g.createLinearGradient(0,30,0,hor);
      gr.addColorStop(0,"rgba("+L[2]+",0)"); gr.addColorStop(0.55,"rgba("+L[2]+","+(L[1]*0.7)+")"); gr.addColorStop(1,"rgba("+L[2]+","+L[1]+")"); g.fillStyle=gr; g.beginPath(); g.moveTo(px-k,hor-6);
      for(var s=1;s<=8;s++){ var u=s/8, wv=Math.sin(t*5+u*7+j)*k*0.22*u; g.lineTo(px-k*(1-u*0.72)+wv,hor-6-u*(hor-44)); }
      for(s=8;s>=1;s--){ u=s/8; wv=Math.sin(t*5+u*7+j+0.6)*k*0.22*u; g.lineTo(px+k*(1-u*0.72)+wv,hor-6-u*(hor-44)); } g.lineTo(px+k,hor-6); g.closePath(); g.fill(); }); g.restore();
    this.wrap(g,"l_rground",2100,290,R.d*22,hor-8,W);
    pg=g.createRadialGradient(px,hor+10,10,px,hor+10,260); pg.addColorStop(0,"rgba(255,160,70,0.22)"); pg.addColorStop(1,"rgba(255,160,70,0)"); g.fillStyle=pg; g.fillRect(px-260,hor-4,520,270); },
  runCar:function(g,cx,gy,ph){ var q=Math.floor((((ph/6.283)%1+1)%1)*6)%6; g.fillStyle="rgba(10,4,0,0.35)"; g.beginPath(); g.ellipse(cx+52,gy+66,118,10,0,0,7); g.fill();
    var K=this.kx(g,880,600); this.c(g,"z_char",1020,(q%3)*340,((q/3)|0)*180,340,180,cx-141*K,gy+68-165,340*K,180); },
  runMan:function(g,mx,gy,ph){ var q=Math.floor((((ph/6.283)%1+1)%1)*8)%8; g.fillStyle="rgba(10,4,0,0.35)"; g.beginPath(); g.ellipse(mx,gy+66,34,7,0,0,7); g.fill();
    this.c(g,"z_mrun",480,(q%4)*120,((q/4)|0)*120,120,120,mx-60*1.08*this.kx(g,880,600),gy+67-112*1.08,130*this.kx(g,880,600),130); },

  /* ── pack the cart ── */
  PK:{grain:[0,0,216,144],food:[220,0,144,144],water:[0,150,144,144],cloth:[150,150,144,144],seeds:[300,150,144,72],tools:[300,230,216,72]},
  pack:function(g,P,OX,OY,CELL){ var tA=P.tAmb||0, i; this.d(g,"o_pack",0,0,880,600); this.motes(g,tA,80,800,70,500,"255,240,200");
    g.strokeStyle="rgba(24,12,2,0.42)"; g.lineWidth=1.6;
    for(i=1;i<6;i++){ g.beginPath(); g.moveTo(OX+i*CELL,OY); g.lineTo(OX+i*CELL,OY+4*CELL); g.stroke(); }
    for(i=1;i<4;i++){ g.beginPath(); g.moveTo(OX,OY+i*CELL); g.lineTo(OX+6*CELL,OY+i*CELL); g.stroke(); }
    g.strokeStyle="rgba(24,12,2,0.8)"; g.lineWidth=3; g.strokeRect(OX,OY,6*CELL,4*CELL); },
  piece:function(g,P,p,w,h,CELL){ var a=this.PK[p.def.id], up=P.drag&&P.sel===p, cx=p.px+w/2, cy=p.py+h/2, dw=p.def.w*CELL, dh=p.def.h*CELL; g.save();
    g.shadowColor="rgba(0,0,0,0.55)"; g.shadowBlur=(up?20:9)*this.HD; g.shadowOffsetY=(up?12:4)*this.HD; g.shadowOffsetX=(up?7:2)*this.HD;
    g.translate(cx,cy); if(p.rot)g.rotate(Math.PI/2); this.c(g,"o_packs",648,a[0],a[1],a[2],a[3],-dw/2,-dh/2,dw,dh); g.restore();
    /* the cells it takes, plain to see; brighter in hand */
    g.save(); g.strokeStyle=P.sel===p?"#ffd98a":"rgba(255,232,180,0.30)"; g.lineWidth=P.sel===p?3.5:1.5; g.beginPath(); if(g.roundRect)g.roundRect(p.px+3,p.py+3,w-6,h-6,9); else g.rect(p.px+3,p.py+3,w-6,h-6); g.stroke();
    var L=p.def.name.length>16?p.def.name.split(" "):[p.def.name], ln=L.length>2?[L.slice(0,2).join(" "),L.slice(2).join(" ")]:L, fs=14; g.font="700 14px Georgia, serif"; g.textAlign="center";
    while(fs>10&&ln.some(function(q){ return g.measureText(q).width>w-22; })){ fs--; g.font="700 "+fs+"px Georgia, serif"; }
    var tw=0; ln.forEach(function(q){ tw=Math.max(tw,g.measureText(q).width); }); var th=ln.length*16+6, ty=p.py+h-9-th;
    g.fillStyle="rgba(24,13,4,0.80)"; g.beginPath(); if(g.roundRect)g.roundRect(cx-tw/2-7,ty,tw+14,th,6); else g.rect(cx-tw/2-7,ty,tw+14,th); g.fill();
    g.fillStyle="#ffe9b8"; ln.forEach(function(q,i){ g.fillText(q,cx,ty+15+i*16); }); g.restore(); },

  /* ── pitch, daubed on ── */
  pitchOpen:function(g){ this.hd(g,880,472); this.d(g,"o_pitch0",0,0,880,472); },
  daub:function(gr,gx,gy,gl){ var g=gr.ctx, cw=880/gr.cols, ch=472/gr.rows, x=(gx+0.5)*cw, y=(gy+0.5)*ch, r=cw*0.86, k, n=9, h=gx*37+gy*91;
    g.save(); g.beginPath(); for(k=0;k<n;k++){ var a=k/n*6.283, q=r*(0.90+0.16*(((h+k*53)%7)/6)); if(!k)g.moveTo(x+Math.cos(a)*q,y+Math.sin(a)*q); else g.lineTo(x+Math.cos(a)*q,y+Math.sin(a)*q); } g.closePath(); g.clip();
    this.c(g,"o_pitch1",880,Math.max(0,x-26),Math.max(0,y-26),52,52,Math.max(0,x-26),Math.max(0,y-26),52,52);
    if(gl>=0){ var ga=0.13*Math.sin(gl*Math.PI); if(ga>0.012){ g.fillStyle="rgba(255,226,170,"+ga.toFixed(3)+")"; g.fillRect(x-r+gl*2*r-3,y-r,6,r*2); } }
    g.restore(); },

  /* ── the dig: earth, tunnel, stones, tools ── */
  digGround:function(D,g,S){ var W=D.W,H=D.H,OX=D.OX,OY=D.OY,C=D.CELL,i; var sky=g.createLinearGradient(0,0,0,OY); sky.addColorStop(0,"#9fc0d6"); sky.addColorStop(0.7,"#f0d6a6"); sky.addColorStop(1,"#e6bd7c"); g.fillStyle=sky; g.fillRect(0,0,W,OY);
    this.c(g,"x_dirt",1000,0,0,W-OX+8,H-OY,OX-8,OY,W-OX+8,H-OY); g.fillStyle="rgba(70,42,14,0.55)"; g.fillRect(OX-8,OY-2,W,3); g.fillStyle="rgba(255,236,190,0.5)"; g.fillRect(OX-8,OY-3.4,W,1.4);
    /* the dug earth is the hole itself: dark, rough, lit from above */
    g.save(); g.beginPath(); var mx=OX+(S.mouth-2)*C; g.ellipse(mx+2.5*C,OY+1,2.5*C,6,0,0,7);
    for(i=0;i<S.grid.length;i++)if(S.dug[i]){ var x=OX+(i%D.COLS)*C, y=OY+((i/D.COLS)|0)*C; g.rect(x,y,C+0.4,C+0.4); g.moveTo(x+C*1.06,y+C/2); g.arc(x+C/2,y+C/2,C*0.56,0,7); }
    g.clip(); this.c(g,"x_tunnel",1000,0,0,W-OX+8,H-OY+8,OX-8,OY-8,W-OX+8,H-OY+8); g.restore(); },
  stone:function(g,cx,cy,C,seed){ var s=C*1.12; this.c(g,"x_digset",700,(seed%6)*70,0,70,70,cx-s/2,cy-s/2,s,s); },
  boulder:function(g,cx,cy,C,scrub){ var s=C*1.24, a=Math.min(1,scrub/150); this.c(g,"x_digset",700,70,70,70,70,cx-s/2,cy-s/2,s,s);
    if(a<1){ g.save(); g.globalAlpha=1-a*0.88; this.c(g,"x_digset",700,0,70,70,70,cx-s/2,cy-s/2,s,s); g.restore(); } },
  shard:function(g,cx,cy,C,a){ var s=C*1.2; g.save(); g.globalAlpha=a; this.c(g,"x_digset",700,140,70,70,70,cx-s/2,cy-s/2,s,s); g.restore(); },
  tool:function(g,tool,x,y,s,tilt){ g.save(); g.translate(x,y); g.rotate(tilt||0); g.scale(s,s); var k=0.34;
    if(tool==="shovel")this.c(g,"x_digset",700,350,140,100,240,-50*k,-42,100*k,240*k); else this.c(g,"x_digset",700,480,140,100,206,-50*k,-38,100*k,206*k); g.restore(); },

  /* ── the shepherd's stick ── */
  mask:function(){ var c=this._mk; if(!c){ c=this._mk=document.createElement("canvas"); c.width=420; c.height=405; } return c; },
  whittle:function(g,Q,w,pt,thick,cx,top,bot,path){ var i, k=thick/50; this.d(g,"x_bench",0,0,880,360);
    g.fillStyle="rgba(10,4,0,0.34)"; g.beginPath(); g.moveTo(cx-thick+10,top+8); g.lineTo(cx+thick+16,top+8); g.lineTo(cx+thick+12,bot-60); g.lineTo(cx+12,bot+16); g.lineTo(cx-thick+12,bot-60); g.closePath(); g.fill();
    var log=function(n){ BDX.c(g,n,140,16,14,108,244,cx-54*k,top-2,108*k,bot-top+6); };
    g.save(); path(); g.clip(); log("x_bark");
    /* the bark comes away where the knife has been, and all over as the stick slims */
    if(w>0.01){ g.globalAlpha=Math.min(1,w*w*0.95); log("x_peeled"); g.globalAlpha=1; }
    var cuts=Q._cuts||[]; if(cuts.length){ var m=this.mask(), q=m.getContext("2d"), z=1.5; q.setTransform(1,0,0,1,0,0); q.globalCompositeOperation="source-over"; q.clearRect(0,0,420,405); q.setTransform(z,0,0,z,-(cx-140)*z,-(top-10)*z);
      q.strokeStyle="#000"; q.lineWidth=11; q.lineCap="round"; q.beginPath(); for(i=0;i<cuts.length;i++){ q.moveTo(cuts[i].x1,cuts[i].y1); q.lineTo(cuts[i].x2,cuts[i].y2); } q.stroke();
      q.globalCompositeOperation="source-in"; this.c(q,"x_peeled",140,16,14,108,244,cx-54*k,top-2,108*k,bot-top+6); g.drawImage(m,cx-140,top-10,280,270); }
    if(pt>0.05){ var sy=bot-70*pt-6, hw=thick*0.92; g.save(); g.beginPath(); g.moveTo(cx-hw,sy); g.lineTo(cx+hw,sy); g.lineTo(cx,bot+4); g.closePath(); g.clip(); log("x_peeled");
      g.fillStyle="rgba(255,240,200,0.30)"; g.beginPath(); g.moveTo(cx-hw,sy); g.lineTo(cx-hw*0.2,sy); g.lineTo(cx,bot+4); g.fill(); g.fillStyle="rgba(50,26,6,0.34)"; g.beginPath(); g.moveTo(cx+hw*0.35,sy); g.lineTo(cx+hw,sy); g.lineTo(cx,bot+4); g.fill(); g.restore(); }
    g.restore();
    this.c(g,"x_logtop",140,0,0,140,60,cx-70*k,top-30*Math.min(1,k),140*k,60*Math.min(1,k)); },
  knife:function(g,b){ g.save(); g.translate(b.x,b.y); g.rotate(b.a); g.shadowColor="rgba(0,0,0,0.5)"; g.shadowBlur=9; g.shadowOffsetY=6; this.d(g,"x_knife",-45*1.15,-16*1.15,90*1.15,34*1.15); g.restore(); }
};
window.BDX=BDX; window.setInterval(function(){ BDX.tick(); },2500);
/* ════ OVN BOARDS — END ════ */
