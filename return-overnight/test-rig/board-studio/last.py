import sys
_w=sys.argv[1]; sys.argv[1]="none"
exec(open('/home/user/bl/exo.py').read()); random.seed(8)
what=_w
def cells(n,cw,ch,cols,sc,exp=.5,st=2.6): reset(cw*cols,ch*math.ceil(n/cols),dist=26,samples=64,scale=sc,alpha=True,exposure=exp); key(st,.6)
def shadow(cx,cy,rx,ry=.05,a=.30):
    m=M(0,1); m.b.inputs['Alpha'].default_value=a; o=ball(P(cx,cy,.8),(rx,.01,ry),m.m,32); return o
if what=='char': # 6 frames, 340x180 cells 2x3; wheel ground at y=165, axle x=120
    cells(6,340,180,3,1.35,.35,2.2); K=47
    for i in range(6):
        cx,cy=(i%3)*340,(i//3)*180; bx=P(cx+141,cy+165); fig('char%d'%i,bx,math.pi/2,K/100)
        for n,dz,dx,h in(('driver',-.5,-.34,.68),('spear',-.62,.36,.68)): fig(n,bx+Vector((dz*K/100,-dx*K/100,h*K/100)),math.pi/2,K/100*.92)
    go('z_char')
if what=='mrun': # 8 frames 120x120, 4x2, feet y=112
    cells(8,120,120,4,2,.45); 
    for i in range(8): fig('mrun%d'%i,P((i%4)*120+60,(i//4)*120+112),math.pi/2-.25,.55); X,Y=(i%4)*120,(i//4)*120; tube([P(X+99,Y+8,-.12),P(X+93,Y+55,-.14),P(X+86,Y+104,-.12)],.022,wood(0x3a2412,0x7e5630,'z',2),8)
    go('z_mrun')
def catfig(at,k=1,yaw=0):
    'a tabby cat, side on, facing right. at = ground point, k world units per cat length'
    from mathutils import Vector as V
    had=set(bpy.context.scene.objects); m=M(0xc98a48,.85,sheen=.3); _w=m.n('ShaderNodeTexWave'); _w.inputs['Scale'].default_value=3.2; _w.inputs['Distortion'].default_value=2.4; _w.inputs['Detail'].default_value=2; m.l(m.map((1,.5,.30)),_w.inputs[0]); w_=_w.outputs[0]; m.col(m.mix(m.ramp(w_,[(.55,0xd29a58),(.80,0x7a4a20)]),0xf0dcc0,m.ramp(m.math('MULTIPLY',m.noise(1,1,.5),1),[(.9,.0),(1,.1)]))); m.bump(m.noise(40,3,.6,m.map((.4,1,1))),.4,.006); m=m.m; wh=M(0xf2e6d2,.85).m; dk=M(0x1a120c,.4).m; pk=M(0xc07a6a,.6).m
    o=loft([(-.40,.50,.36,.03),(-.38,.54,.28,.09),(-.28,.57,.24,.125),(-.10,.555,.265,.125),(.08,.56,.26,.12),(.22,.585,.27,.105),(.30,.60,.34,.08),(.36,.62,.44,.05)],m,28); [setattr(x,'levels',2) for x in [o.modifiers.new('s','SUBSURF')]]
    ball(V((.40,0,.66)),(.125,.115,.112),m,32); ball(V((.50,0,.62)),(.055,.062,.045),wh,24); ball(V((.548,0,.635)),(.012,.018,.012),pk,12)
    for s_ in(-1,1):
        for q,(mm,sc) in enumerate(((m,1),(pk,.62))): c=lathe([(.048*sc,0),(.030*sc,.05*sc),(.004,.115*sc)],mm,20,(.385+.008*q,s_*.062,.735)); c.rotation_euler=(-s_*.28,.10,0); c.scale=(.6,1,1)
        ball(V((.495,s_*.058,.680)),(.016,.014,.022),M(0x8fae3c,.15,coat=1).m,16); ball(V((.507,s_*.061,.680)),(.007,.006,.018),dk,12)
        for z in(.612,.628): tube([V((.52,s_*.05,z)),V((.545,s_*.16,z+.012))],.0022,wh,4)
    for x,h,bk in((-.29,.40,1),(.23,.40,0)):
        for s_ in(-1,1): off=s_*.03; tube([V((x+off,s_*.065,h)),V((x+off+(-.045 if bk else .0),s_*.068,.22)),V((x+off+(.0 if bk else .012),s_*.068,.05)),V((x+off+.012,s_*.068,.02))],[.085 if bk else .062,.046,.032,.034],m,14); ball(V((x+off+.035,s_*.068,.022)),(.05,.034,.024),wh,18)
    tube(bez((-.38,0,.48),(-.60,0,.46),(-.56,0,.80),(-.68,0,.92),18),[.038-.0008*i for i in range(19)],m,12)
    root=link(bpy.data.objects.new('catr',None)); 
    for q in bpy.context.scene.objects:
        if q not in had and q is not root: q.parent=root
    root.location=at; root.scale=(k,)*3; root.rotation_euler=(0,0,yaw); return root
A={'ovine':('an_sheep',.30),'bovine':('an_cow',.24),'bird':('an_bird',.9),'canine':('an_wolf',.33),'feline':('an_cat',.7),'equine':('an_horse',.22)}
if what=='beasts': # 6 singles 64x48 ; row of 3 groups 92x64 -- fitted by bounding box
    import json
    reset(384,120,dist=26,samples=80,scale=5,alpha=True,exposure=.5); key(2.6,.65)
    def put(k,x,y,w,yaw=0):
        if k=='feline': return catfig(P(x+3,y),.375,yaw)
        n=A[k][0]; P0=[p for d in json.load(open('/home/user/bl/fig/%s.json'%n)) for p in zip(d['pos'][0::3],d['pos'][1::3],d['pos'][2::3])]
        X=[p[0] for p in P0]; Y=[p[1] for p in P0]; Z=[p[2] for p in P0]; lx,lz=max(X)-min(X),max(Z)-min(Z); L=max(lx,lz); al=0 if lx>lz else math.pi/2; k_=min(w/100/L,w*.80/100/(max(Y)-min(Y)))
        r=fig(n,(0,0,0),al+yaw,k_); mid=Vector(((min(X)+max(X))/2*k_,-(min(Z)+max(Z))/2*k_,min(Y)*k_)); mid=Matrix.Rotation(r.rotation_euler.z,3,'Z')@mid; r.location=P(x,y)-mid; return r
    for i,k in enumerate(A): put(k,i*64+32,43,50,-.35)
    for i,k in enumerate(('bovine','bird','ovine')):
        for j,(x,y) in enumerate(((36,17),(74,17),(17,24),(55,24),(48,42),(26,47),(68,47))): r=put(k,8+i*120+x*1.0,52+y+10,25,-.35+.25*math.sin(j*3)); r.location.y=2-j*.5
    go('z_beasts')
if what=='yard': # 880x620 meadow from above
    W,H=880,620; reset(W,H,dist=16,samples=48,scale=1.2,exposure=.35); key(2.6,.5)
    m=M(0x4c5a26,.95); mk=m.map(1); d=m.n('ShaderNodeVectorMath',operation='DISTANCE'); m.l(m.map((1/3.1,1,1/3.0),loc=(-4.4/3.1,0,3.3/3.0)),d.inputs[0]); w_=m.math('ADD',d.outputs['Value'],m.math('MULTIPLY',m.noise(1.6,6),.5)); m.col(m.mix(m.mix(0xa48650,0xc0a26a,m.noise(5,7)),m.mix(0x3e4c1c,0x64742e,m.noise(3,6)),m.ramp(w_,[(.85,.0),(1.15,1.0)]))); m.bump(m.noise(9,7,.7),.7,.04); grid(-.2,9,-6.5,.2,2,2,lambda x,y:0,m.m).rotation_euler=(math.pi/2,0,0)
    vs=[];fs=[];cs=[]
    for i in range(34000):
        x,y=random.uniform(-5,885),random.uniform(-5,625); q=math.hypot((x-440)/310,(y-330)/300)+.35*N.noise((x*.016,y*.016,3))
        if random.random()>max(.03,min(1,(q-.78)*3)): continue
        a=random.random()*6.28; h=random.uniform(.03,.09); p=P(x,y,0); b=len(vs); t=Vector((math.cos(a),0,math.sin(a))); u=Vector((-t.z,0,t.x))*.007; vs+=[p-u,p+u,p+t*h+Vector((0,-h*.9,0))]; fs.append((b,b+1,b+2)); g_=random.random(); c=(.10+.12*g_,.16+.14*g_,.03+.03*g_); cs+=[tuple(z*.45 for z in c)]*2+[c]
    gm=M(0,.8); gm.col(gm.vcol()); mesh('g',vs,fs,gm.m,False,col=cs)
    st=stonem(); [ball(P(random.uniform(200,680),random.uniform(90,570),0),(random.uniform(.02,.06),.02,.03),st,12) for i in range(60)]
    go('z_yard')
if what=='street': # 1060x500 field
    W,H=1060,500; reset(W,H,dist=12,samples=56,scale=1.25,exposure=.35); lib.FOG=None; _skm=M(0,1); z=_skm.n('ShaderNodeSeparateXYZ'); _skm.l(_skm.src,z.inputs[0]); _skm.l(_skm.ramp(_skm.math('MULTIPLY',_skm.math('ADD',z.outputs[2],1),.16),[(0,0xe2d6ba),(.5,0x9cc0dc),(1,0x5e98cc)]),_skm.b.inputs['Emission Color']); _skm.b.inputs['Emission Strength'].default_value=.9; _skm=_skm.m; lib.FOG=(0xd8c4a0,24,150); cam=bpy.context.scene.camera; cam.data.shift_y=0; cam.location.z=-.4; cam.data.shift_y=-(2.5-.4)/10.6
    world((.5,.68,.95),.8); sun((.5,.55,-.6),3.4,(1,.86,.64),2); mesh('bk',[(-60,90,40),(70,90,40),(70,90,-10),(-60,90,-10)],[(0,1,2,3)],_skm)
    G=-2.07; sd=sandm(0x9a7444,0xc09a62,0xd8b884,.7); o=grid(-30,40,-9,60,240,240,lambda x,y:G+.03*N.fractal((x*.5,y*.5,1),1,2,5),sd); st=stonem(); [ball((random.uniform(-3,14),random.uniform(-7,10),G+.02),(random.uniform(.015,.05),.03,.018),st,10) for i in range(160)]
    wl=[sandm(*c,.6) for c in((0x9a7850,0xc4a274,0xdcc094),(0x8a6844,0xb48e62,0xccaa7e))]; dk=M(0x1c1008,1).m; wd=wood(0x3a2210,0x7e542c,'x',.8)
    x=-11
    for i in range(13):
        w=random.uniform(1.9,3.2); h=random.uniform(1.95,2.75); y=22+random.uniform(0,4); b=box(x*100,-(G+h)*100,(x+w)*100,-G*100,y,y+3,wl[i%2],.06); box((x-.05)*100,-(G+h)*100-12,(x+w+.05)*100,-(G+h)*100+8,y-.08,y+3,wl[1-i%2],.04)
        dx=x+w*random.uniform(.25,.6); box(dx*100,-(G+1.25)*100,dx*100+50,-G*100,y-.02,y+.2,dk,0); box(dx*100-12,-(G+1.33)*100,dx*100+62,-(G+1.23)*100,y-.1,y,wd,.02); box((x+w*.75)*100,-(G+1.75)*100,(x+w*.75)*100+28,-(G+1.4)*100,y-.02,y+.2,dk,0)
        for q in range(4): tube([(x+w*(.15+q*.23),y-.35,G+h-.35),(x+w*(.15+q*.23),y+.1,G+h-.35)],.06,wd,8)
        x+=w+random.uniform(-.05,.35)
    go('z_street')
if what=='crowd': # 880x90 strip, shoulders-up, front row 10; second image back row
    reset(880,170,dist=26,samples=56,scale=1.6,alpha=True,exposure=.4); key(2.6,.6); names=['cr%d'%i for i in range(6)]
    for i in range(10): fig(names[(i*5+1)%6],P(44+i*88,166),(-.25,.2,0,.3,-.1)[i%5],.36)
    for i in range(9): fig(names[(i*7+2)%6],P(88+i*88,78),(.2,-.2,0,.1)[i%4],.34)
    # rows separated by a holdout-free crop: back row occupies y 0-90 (cut below), front 100-190
    go('z_crowd')
if what=='throw': # noah 60x74 | tomato sandal bread pot 40x40
    reset(240,80,dist=20,samples=80,scale=4,alpha=True,exposure=.45); key(2.6,.6); fig('noahD',P(32,76),0,.42)
    t=M(0xc22d14,.22,coat=.6,sss=.2); o=ball(P(86,42),(.13,.13,.115),t.m,40); [tube(bez(P(86,31.5,-.02),P(86+4*math.cos(a),30,-.02-.04*math.sin(a)),P(86+8*math.cos(a),31,-.06*math.sin(a)),P(86+10*math.cos(a),34,-.09*math.sin(a)),6),[.016,.015,.013,.010,.007,.004,.002],M(0x3e6a1e,.6).m,6) for a in [i/6*6.28 for i in range(6)]]
    lt=M(0x8a5426,.7); lt.bump(lt.noise(20,4),.5,.01); pts=[P(126+7.5*math.sin(a)*(1+.18*math.cos(a)),42-13.5*math.cos(a)) for a in [i/40*6.283 for i in range(40)]]; o=mesh('s',pts,[tuple(range(40))],lt.m,False); s=o.modifiers.new('s','SOLIDIFY'); s.thickness=.05; tube(bez(P(119,38,.02),P(121,33,-.13),P(131,33,-.13),P(133,38,.02)),.018,M(0x4a2a12,.7).m,8); tube(bez(P(120,47,.02),P(122,43,-.12),P(130,43,-.12),P(132,47,.02)),.018,M(0x4a2a12,.7).m,8)
    br=M(0xc88a45,.75); br.col(br.ramp(br.noise(5,6),[(.3,0xa0662c),(.7,0xe0ac6a)])); br.bump(br.noise(14,5),.4,.02); o=ball(P(168,42),(.155,.12,.10),br.m,40); [tube([P(162+q*6-3,36,-.09),P(162+q*6+3,43,-.12)],.007,M(0x7a4a1c,.9).m,6) for q in range(3)]
    lathe([(0,-.14),(.07,-.14),(.12,-.07),(.135,.0),(.115,.07),(.06,.11),(.055,.14),(.075,.155),(.06,.155),(.04,.12)],clay(0xb8703a,0x7a4420),40,P(208,42)); go('z_throw')
if what in('gate','leafL','leafR'):
    W,H=460,210; al=what!='gate'; reset(W,H,dist=10,samples=72,scale=2,alpha=al,exposure=.45)
    if not al:
        world((.4,.45,.6),.2); lamp(120,40,130,-3.5,1.0); sw=wood(0x2f1b0c,0x6e4826,'x',.8)
        for y in range(-10,220,24): box(-20,y,92,y+23,.0,.3,sw,.015); box(368,y,480,y+23,.0,.3,sw,.015)
        box(-20,-12,480,30,-.02,.3,sw,.02); wd=wood(0x4a2d14,0x9a6838,'z',1.1); rough(box(70,34,93,214,-.3,.3,wd,.03),.03,.3,3); rough(box(367,34,390,214,-.3,.3,wd,.03),.03,.3,3); rough(box(56,26,404,52,-.36,.3,wood(0x4a2d14,0x9a6838,'x',1),.03),.03,.4,4)
        for x in(81,378): [ball(P(x,y,-.32),.045,iron(),14) for y in(70,120,170)]
        mesh('b2',[(-9,.35,9),(.8,.35,9),(.8,.35,-9),(-9,.35,-9),(3.8,.35,9),(12,.35,9),(12,.35,-9),(3.8,.35,-9)],[(0,1,2,3),(4,5,6,7)],M(0x080402,1).m); lib.FOG=(0xffdca0,9,60); mesh('bk',[(-30,24,14),(35,24,14),(35,24,-8),(-30,24,-8)],[(0,1,2,3)],M(0,1).emit(0xf2c878,1.0).m); G=-2.3; grid(-12,17,.3,24,160,120,lambda x,y:G+.10*N.fractal((x*.4,y*.4,2),1,2,5)+max(0,y-12)*.10*(1+N.noise((x*.3,0,5))),sandm(0x6a7038,0x8a8a4a,0xb0a060,.6)); sun((-.3,-.9,-.35),3,(1,.85,.6),3); area((2.3,5,1.5),(2.3,-1,-2),500,2.5,(1,.86,.6))
    else:
        key(1.6,.4,(1,.84,.6)); lamp(180,30,160,-4,1.2); x0=92 if what=='leafL' else 230; w=wood(0x4a2d14,0x966436,'z',1.0); wx=wood(0x3a2210,0x845630,'x',1.2); ir=iron()
        for i in range(6): box(x0+i*23+.4,52,x0+i*23+22.6,210,.0,.12,w,.018)
        for y in(80,166): rough(box(x0+2,y,x0+136,y+17,-.10,.02,wx,.02),.02,.3,4); [ball(P(x0+11+i*23,y+8.5,-.11),.028,ir,14) for i in range(6)]
        rx=x0+(122 if what=='leafL' else 16); tube([P(rx+7*math.cos(a),132+9*math.sin(a),-.07) for a in [i/20*6.283 for i in range(20)]],.02,bronze(),10,cyc=True); ball(P(rx,122,-.02),.045,bronze(),16)
    go('z_'+what)
if what=='brick': # parts on 480x130: sheaf 0-100 | mud raw 100-200 | mud+straw 200-300 | mould 300-390 | brick 400-470 ; row2 overseer 0-60, lift
    reset(480,130,dist=20,samples=80,scale=3.6,alpha=True,exposure=.5); key(2.6,.55); sw=[M(c,.8).m for c in(0xe0c070,0xc9a452,0xf0d890)]
    for i in range(150): t=random.uniform(-1,1); d=random.uniform(-.12,.12); tube([P(50+t*18,56,d),P(50+t*7,34,d*.6),P(50+t*30+random.uniform(-2,2),6+abs(t)*7+random.uniform(-3,4),d*1.5)],[.010,.011,.006],sw[i%3],4)
    for z in(33,36): tube([P(50+9*math.cos(a),z+1.5*math.sin(a),-.12*math.sin(a)) for a in [i/20*6.283 for i in range(20)]],.018,sw[1],6,cyc=True)
    for q in range(2):
        cx=150+q*100; a_,b_=(0x6a5030,0x9a7c54) if q==0 else (0x35210f,0x5c4024); m=M(a_,.32,coat=.4); m.col(m.ramp(m.noise(3,6),[(.3,a_),(.7,b_)])); m.bump(m.wave(1.1,6,3,kind='RINGS',dir='Y') if 0 else m.noise(3,5,.6),.9,.06)
        o=face(lathe([(.0,-.02),(.20,.0),(.30,.02),(.375,.05)],m.m,56),P(cx,32,.0),1.25); o.matrix_world=o.matrix_world@Matrix.Diagonal((1,.62,1,1)); disp(o,.05,.12,1); e=M(0x8a6a42,.95); e.bump(e.noise(9,6),.8,.03); o=face(lathe([(.36,.0),(.39,.07),(.42,.06),(.45,.0)],e.m,60),P(cx,32,.0),1.06); o.matrix_world=o.matrix_world@Matrix.Diagonal((1,.68,1,1)); disp(o,.05,.2)
        if q: [tube([P(cx+x,32+y*.62,-.10),P(cx+x+7*math.cos(a),32+y*.62+5*math.sin(a),-.11)],.009,sw[i%3],5) for i,(x,y,a) in enumerate([(random.uniform(-30,28),random.uniform(-20,20),random.random()*3) for _ in range(46)])]
    w=wood(0x5a3818,0xb08048,'x',2); wz=wood(0x5a3818,0xb08048,'z',2)
    box(302,8,388,14,-.12,.1,w,.012); box(302,46,388,52,-.12,.1,w,.012); box(302,8,309,52,-.13,.1,wz,.012); box(381,8,388,52,-.13,.1,wz,.012); box(296,2,303,16,-.1,.08,wz,.012)
    mb=M(0x8a6844,.95); mb.col(mb.ramp(mb.noise(5,7),[(.3,0x6e5030),(.6,0xa07c50),(.8,0xb89264)])); mb.bump(mb.noise(14,6),.6,.02); o=rough(box(402,12,472,50,-.2,.1,mb.m,.03,3),.02,.15,4)
    [tube([P(x,y,-.215),P(x+6*math.cos(a),y+6*math.sin(a),-.215)],.006,sw[0],4) for x,y,a in [(random.uniform(408,462),random.uniform(17,45),random.random()*3) for _ in range(22)]]
    fig('driver',P(24,128),.3,.36); tube([P(38,128,-.1),P(40,78,-.1)],.012,wz,8)
    o=rough(box(120,92,184,122,-.2,.1,mb.m,.03,3),.02,.15,4); box(112,82,192,88,-.24,.14,w,.012); box(112,88,118,104,-.24,.14,wz,.012); box(186,88,192,104,-.24,.14,wz,.012)
    go('z_brick')
if what=='parch': # 440x200 family papyrus
    reset(440,200,dist=14,samples=48,scale=2,exposure=.45,alpha=True); key(2.2,.6); m=M(0xdcc897,.95); a=m.noise(1,8,.6,m.map((.6,14,14)),0); b=m.noise(1,8,.6,m.map((14,14,.6))); m.col(m.mix(m.ramp(a,[(.3,0xbfa56a),(.7,0xe8d6a8)]),m.ramp(b,[(.3,.78),(.7,1.0)]),.8,'MULTIPLY')); m.bump(a,.4,.015); m.bump(b,.4,.015)
    o=grid(0,4.4,-2.0,0,200,90,lambda x,y:0,m.m)
    for v in o.data.vertices: x,y=v.co.x,v.co.y; ex=min(x,4.4-x); v.co=Vector((x+.025*N.noise((y*5,x*2,0)),-.02-.10*max(0,1-ex/.25)**2+.012*N.noise((x*2,y*2,0)),y*.985-.015+.02*N.noise((x*5,y*2,7))))
    go('z_parch')

if what=='cat': reset(400,200,dist=20,samples=48,scale=2,alpha=True); key(); catfig(P(130,185),1.5); catfig(P(310,185),1.5,-.35); go('z_cat')
