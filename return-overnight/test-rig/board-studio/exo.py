from lib import *; import lib
from mathutils import noise as N
what=sys.argv[1]; random.seed(5); I=what
def key(st=2.4,amb=.45,col=(1,.88,.68),ac=(.55,.6,.7)): world(ac,amb); sun((.55,.75,-.8),st,col,4)
def lamp(cx,cy,st=300,d=-4,sz=1.4,col=(1,.78,.48)): area((cx/100-2.5,d,-cy/100+2.4),(cx/100,0,-cy/100),st,sz,col)
def back(d=1.2): mesh('bk',[(-9,d,9),(29,d,9),(29,d,-19),(-9,d,-19)],[(0,1,2,3)],M(0x080402,1).m)
def rough(o,st=.03,sc=.4,lv=4): s=o.modifiers.new('s','SUBSURF'); s.levels=s.render_levels=lv; s.subdivision_type='SIMPLE'; return disp(o,st,sc)
def face(o,loc,sx=1): o.matrix_world=Matrix.Translation(loc)@Matrix.Rotation(math.pi/2,4,'X')@Matrix.Diagonal((sx,1,1,1)); return o
def iron():
    m=M(0x5c5e62,.42,.85); m.col(m.ramp(m.noise(8,6),[(.35,0x4a2a18),(.55,0x57585c),(.75,0x8c8e92)])); m.bump(m.noise(20,5),.4,.01); return m.m
def bronze(c=0xb0793a,r=.36): m=M(c,r,1); m.col(m.ramp(m.noise(4,6),[(.3,0x6a4420),(.6,c)])); m.rgh(m.ramp(m.noise(8,5),[(.3,r*.8),(.7,r*1.6)])); m.bump(m.noise(14,4),.25,.01); return m.m
def sandm(a=0x8a6236,b=0xb58648,c=0xd0a666,sc=1):
    m=M(b,.95,spec=.2); m.col(m.mix(m.ramp(m.noise(1.3*sc,8,.65),[(.3,a),(.5,b),(.7,c)]),m.ramp(m.noise(16*sc,6,.7),[(.3,.7),(.65,1.0)]),.6,'MULTIPLY')); m.bump(m.noise(4*sc,8,.7),.8,.04); m.bump(m.noise(30*sc,4),.5,.01); return m.m
def stonem(a=0x4e473c,b=0x857a68,c=0xb0a48e,sc=1): m=M(b,.9,spec=.3); m.col(m.ramp(m.noise(1.8*sc,8,.65),[(.3,a),(.5,b),(.7,c)])); m.bump(m.noise(4*sc,8,.7),.9,.05); return m.m
# ---------------------------------------------------------------- the dig
if what in('dirt','tunnel'): # 1000x560 surface textures cut to the board's own shapes; uniform on purpose
    W,H=1000,560; reset(W,H,dist=14,samples=64,scale=1.2,exposure=.35); key(2.6,.4)
    dk=what=='tunnel'; o=grid(-.2,10.2,-5.8,.2,300,170,lambda x,y:0,sandm(*((0x2e1c0e,0x4a3018,0x5f4022) if dk else (0x8a6236,0xb58648,0xd0a666)),1.2)); 
    for v in o.data.vertices: x,y=v.co.x,v.co.y; v.co=Vector((x,(.06 if dk else .035)*N.fractal((x*1.6,y*1.6,4),1,2,6)+.02*N.noise((x*.4,y*3,1)),y))
    st=stonem(); 
    for i in range(420 if not dk else 260): x,y=random.uniform(0,1000),random.uniform(0,560); r=random.uniform(.012,.035); o=ball(P(x,y,-.0),(r*1.3,r,r),st if i%2 else sandm(),10)
    go('x_'+what)
if what=='digset': # 700x420 parts: rocks 6 @70, boulder dusty/clean, shard, shovel, brush
    W,H=700,430; reset(W,H,dist=16,samples=72,scale=1.9,alpha=True,exposure=.5); key(2.6,.5)
    for i in range(6):
        o=ball((0,0,0),1,stonem(sc=1.6),48)
        for v in o.data.vertices: p=v.co.copy(); q=1+.28*N.noise(p*1.1+Vector((i*9,0,0)))+.09*N.noise(p*3+Vector((i*9,0,0))); v.co=Vector((p.x*.31*q,p.y*.25*q,p.z*.28*q))
        o.location=P(35+i*70,35)
    for i,c in enumerate(((0x7a5a30,0xb8915a,0xdcbc84),(0x544638,0x8a7862,0xb8a68c))):
        o=ball(P(35+i*70,105),(.325,.28,.325),(sandm if i==0 else stonem)(*c),48); disp(o,.045,.22,1)
    cl=clay(0xb8683c,0x8a4826)
    for q,(x,y,a) in enumerate(((168,98,.3),(186,112,-.6))): o=lathe([(.34,-.1),(.36,.0),(.34,.12)],cl,60); me=o.data; bm=bmesh.new(); bm.from_mesh(me); bmesh.ops.delete(bm,geom=[v for v in bm.verts if v.co.y>-.26],context='VERTS'); bm.to_mesh(me); bm.free(); s=o.modifiers.new('s','SOLIDIFY'); s.thickness=.04; o.location=P(x,y,.2); rot(o,.1,a,0)
    # shovel, 100x250 at 350,140 ; brush at 480,140
    w=wood(0x5a3818,0xb5854a,'z',1.6); ir=iron()
    tube([P(400,150+q*9,0) for q in range(14)],.075,w,14); tube([P(376,150,0),P(424,150,0)],.08,wood(0x5a3818,0xb5854a,'x',1.6),14)
    vs=[];fs=[]
    for j in range(17):
        t=j/16; hw=.36*(1-.02*j) if t<.55 else .36*.82*math.sqrt(max(0,1-((t-.55)/.45)**2)); hw=max(hw,.004)
        for i in range(17): u=i/8-1; vs.append((4.0+u*hw,-.10+.14*u*u-.10*math.sin(t*2.6),-2.62-t*1.02))
    fs=[(j*17+i,j*17+i+1,(j+1)*17+i+1,(j+1)*17+i) for j in range(16) for i in range(16)]; o=mesh('bl',vs,fs,ir); s=o.modifiers.new('s','SOLIDIFY'); s.thickness=.05
    tube([P(400,248,-.05),P(400,292,-.16)],[.10,.05],ir,14)
    tube([P(530,150+q*10,0) for q in range(12)],[.07+.035*math.sin(q/11*math.pi) for q in range(12)],w,14); box(494,258,566,286,-.16,.16,wood(0x4a2d14,0x9a6838,'x',1.4),.04)
    br=[M(c,.8).m for c in(0xcaa765,0xb58f4e,0xdcc083)]
    for i in range(900): x=random.uniform(498,562); d=random.uniform(-.13,.13); b=(x-530)*.12; tube([P(x,284,d),P(x+b*.5,306,d),P(x+b+random.uniform(-2,2),334+random.uniform(-4,6),d)],.010,br[i%3],3)
    go('x_digset')
if what=='shelf': # 132x560
    W,H=132,560; reset(W,H,dist=14,samples=64,scale=1.8,exposure=.5); key(1.6,.35); lamp(60,200,240,-4,1.2); back()
    for i in range(4): box(i*33-.5,-10,i*33+31.6,570,0,.3,wood(0x2c190a,0x5e3c1c,'z',.8),.02)
    for y in(150,382):
        box(12,y,120,y+13,-.45,.1,wood(0x4a2d14,0x96683a,'x',1),.025)
        for x in(28,104): o=mesh('br',[P(x-3,y+13,-.3),P(x-3,y+13,.0),P(x-3,y+40,.0)],[(0,1,2)],iron(),False); s=o.modifiers.new('s','SOLIDIFY'); s.thickness=.06
    go('x_shelf')
# ---------------------------------------------------------------- whittling
if what=='bench':
    W,H=880,360; reset(W,H,dist=14,samples=64,scale=1.4,exposure=.6); world((.4,.45,.6),.18); lamp(440,150,420,-5,1.2,(1,.66,.34)); back()
    for y in range(-20,360,74): rough(box(-20,y+1,900,y+73.4,0,.4,wood(0x3a2210,0x7e542c,'x',.7),.025),.02,.6,4)
    sh=M(0xd0a868,.8).m
    for i in range(26): x=random.choice((random.uniform(20,300),random.uniform(580,860))); y=random.uniform(20,340); a=random.random()*6; tube([P(x+7*math.cos(a+q*.5)*(1-q*.03),y+7*math.sin(a+q*.5)*(1-q*.03),-.04-q*.012) for q in range(10)],.016,sh,4)
    go('x_bench')
if what in('bark','peeled'): # 140x260 upright log, axis x=70
    W,H=140,270; reset(W,H,dist=14,samples=72,scale=2,alpha=True,exposure=.55); world((.4,.45,.6),.4); lamp(40,90,190,-4,1.0,(1,.74,.45)); bk=what=='bark'
    m=M(0x4a341e,.92)
    if bk: g=m.vor(5,m.map((1,1,.22)),f='DISTANCE_TO_EDGE'); m.col(m.mix(m.ramp(m.noise(5,8,.7,m.map((1,1,.25))),[(.3,0x3a2614),(.55,0x7a5832),(.75,0xa07c4e)]),m.ramp(g,[(0,.25),(.10,1.0)]),.8,'MULTIPLY')); m.bump(m.ramp(g,[(0,.0),(.12,1.0)]),.9,.05); m.bump(m.noise(9,6,.7),.6,.02)
    else: g=m.noise(3,8,.6,m.map((3,3,.25))); m.col(m.ramp(g,[(.3,0xa87a42),(.6,0xdcb67c),(.8,0xefd2a0)])); f=m.vor(4.5,m.map((1,1,.35)),f='F1'); m.bump(f,.7,.05); m.bump(g,.4,.02); m.b.inputs['Roughness'].default_value=.6
    prof=[(.54*(1-.08*t)*(1+.02*math.sin(t*9)),-t*2.44) for t in [i/70 for i in range(71)]]; o=lathe(prof,m.m,120,(0.70,.0,-.14)); 
    if bk: disp(o,.05,.16,1)
    go('x_'+what)
if what=='logtop':
    W,H=140,60; reset(W,H,dist=14,samples=64,scale=2.2,alpha=True,exposure=.5); world((.4,.45,.6),.5); lamp(40,20,190,-4,1.0,(1,.74,.45)); m=M(0xd8b684,.7); rr=m.n('ShaderNodeTexWave'); rr.wave_type='RINGS'; rr.rings_direction='Z'; rr.inputs['Scale'].default_value=4.5; rr.inputs['Distortion'].default_value=1.6; rr.inputs['Detail'].default_value=3; m.l(m.src,rr.inputs[0]); m.col(m.ramp(rr.outputs[0],[(.1,0xa87c48),(.7,0xe6c896)])); m.bump(rr.outputs[0],.3,.01)
    o=lathe([(0,.0),(.50,.0),(.54,-.03),(.545,-.10)],m.m,90); o.location=P(70,30); rot(o,.22,0,0); go('x_logtop')
if what=='knife': # 90x30, pivot 45,15, blade right
    W,H=90,34; reset(W,H,dist=14,samples=64,scale=4,alpha=True,exposure=.4); key(2.6,.6); o=mesh('b',[P(38,10,-.02),P(70,10.5,-.02),P(82,17,-.02),P(68,22,-.02),P(38,23,-.02)],[(0,1,2,3,4)],bronze(0xd09a4c,.25),False); s=o.modifiers.new('s','SOLIDIFY'); s.thickness=.05; b=o.modifiers.new('b','BEVEL'); b.width=.02
    tube([P(6+q*3.4,16.5,0) for q in range(11)],[.045+.022*math.sin(q/10*math.pi) for q in range(11)],wood(0x3a2210,0x7e542c,'x',3),14); tube([P(37,16.5,0),P(43,16.5,0)],.075,bronze(),14); go('x_knife')
# ---------------------------------------------------------------- the palace wall: carved and painted plaster
if what=='palace':
    W,H=440,150; reset(W,H,dist=14,samples=80,scale=2.4,exposure=.45); world((.6,.62,.7),.35); sun((.8,.55,-.75),3.2,(1,.88,.68),3)
    st=M(0xd8c090,.9); st.col(st.mix(st.ramp(st.noise(1.2,8,.65),[(.3,0xb4945e),(.55,0xd6bc88),(.75,0xe8d4a8)]),st.ramp(st.noise(18,5),[(.3,.8),(.6,1.0)]),.5,'MULTIPLY')); cr=st.vor(1.1,st.map(1),f='DISTANCE_TO_EDGE'); st.bump(st.ramp(cr,[(0,.0),(.012,1.0)]),.35,.02); st.bump(st.noise(7,7,.7),.5,.02)
    box(-20,-20,460,170,.0,.4,st.m,0)
    pt=lambda c:(lambda m:(m.col(m.mix(c,m.ramp(m.noise(6,7,.7),[(.32,.55),(.55,1.0)]),.8,'MULTIPLY')),m.bump(m.noise(12,6),.5,.015),m.m)[-1])(M(c,.75))
    for y,c in((3,0xa4262c),(136,0xc9a227)): box(-20,y,460,y+11,-.07,.05,pt(c),.02)
    for y,c in((15.5,0x28486e),(131,0x28486e)): box(-20,y,460,y+3,-.045,.05,pt(c),.01)
    bl,rd,gd,gn,dk=pt(0x24507e),pt(0xa4362c),gold(0xd0a03a,.4),pt(0x2f6e58),pt(0x33220f)
    def T(p,r,m): return tube([P(x,y,-.03) for x,y in p],r,m,10)
    def disc(x,y,r,h,m): return face(lathe([(0,h),(r*.8,h*.95),(r*.97,h*.5),(r,0)],m,56),P(x,y,0))
    disc(55,75,.27,.07,gd); disc(55,75,.21,.11,rd); disc(55,75,.09,.16,gd)
    T([(150+30*math.cos(a),72-22*math.sin(a)*(1 if a<math.pi else .72)) for a in [i/40*6.283 for i in range(41)]],.032,dk); disc(150,72,.115,.10,bl); disc(150,72,.05,.13,dk); T([(118,58),(135,46),(158,43),(184,54)],.034,dk); T([(163,88),(165,104),(173,111),(181,108),(179,101)],.03,bl); T([(140,88),(136,108)],.03,bl)
    an=[(238+10*math.sin(a)*(1 if math.cos(a)>0 else 1+.0),51-13.5*math.cos(a)) for a in [i/30*6.283 for i in range(31)]]; T(an,.042,gd); T([(238,64),(238,103)],.048,gd); T([(221,74),(255,74)],.045,gd)
    for k in range(3): T([(296+i*6.5,63+k*13+(-5 if i%2 else 5)) for i in range(9)],.030,bl)
    # the bird: body, wing, legs, tail
    b=ball(P(394,75,-.01),(.19,.075,.115),pt(0xd8c8a0),32); rot(b,0,-.25,0); ball(P(412,60,-.02),(.085,.07,.075),pt(0xd8c8a0),24); T([(418,60),(427,64)],.022,gd); disc(413,59,.016,.10,dk); T([(405,66),(410,62)],.055,pt(0xd8c8a0))
    for q in range(5): T([(404-q*1.0,71+q*3.0),(384-q*2,76+q*3.0),(368+q*1.5,86+q*1.6)],.021,(bl,rd,gn,bl,rd)[q])
    T([(392,86),(391,101),(398,102)],.02,rd); T([(399,85),(399,101),(406,102)],.02,rd); go('x_palace')
# ---------------------------------------------------------------- Exodus 10 pictures, 320x190
if what.startswith('t_'):
    k=what[2:]; W,H=320,190; reset(W,H,dist=9,samples=90,scale=2.6,exposure=.55); g=gold(0xdca544,.24); g2=gold(0xb8862e,.34); bz=bronze(); 
    def room(c1=0x3a1a2a,c2=0x24305a):
        world((.4,.4,.55),.10); sd=sandm(0x5a3e22,0x7a5a34,0x947048,2); grid(-3,6.2,-3,5,2,2,lambda x,y:-1.80,sd)
        for i in range(26): # hanging linen folds behind
            x=-1.2+i*.22; m=cloth((c1,c2,0x5a2a5e,0x7a2028)[i//3%4],None,50); tube([(x,3.0+.05*(i%2),.6),(x,3.0+.05*(i%2),-1.8)],.14,m,16)
        area((-.8,-3.4,1.6),(1.6,.2,-1),150,1.0,(1,.76,.46)); area((4.4,-1,.8),(1.6,.3,-1),45,.8,(.6,.7,1)); area((1.6,2.4,1.6),(1.6,.2,-1),40,.8,(1,.7,.4))
    def fire(x,y,d,h=.16,p=7):
        sd=x*.7+d*9
        for q,(c,k_,e,al) in enumerate(((0xff6a00,1,.8,.6),(0xffa010,.70,1.4,.8),(0xffd860,.40,2.6,1))):
            m=M(0,1).emit(c,e); m.b.inputs['Alpha'].default_value=al; pr=[(h*k_*.34*math.sin(math.pi*t**.62)**1.0*(1-t)**.35+.0005,h*1.35*k_*t) for t in [u/24 for u in range(25)]]; o=lathe(pr,m.m,24,P(x,y,d-.02*q))
            for v in o.data.vertices: t=v.co.z/(h*1.35); v.co.x+=h*.20*math.sin(sd+t*4.2)*t; v.co.y*=.6
        point(P(x,y-10,d-.1),p,(1,.62,.28),.05)
    def carried(x0,x1,y,d0,d1,m=g2):
        for d in(d0,d1): tube([P(x0,y,d),P(x1,y,d)],.032,m,12)
    if k=='lamp':
        room(); lathe([(0,.0),(.30,.0),(.30,.05),(.22,.09),(.10,.16),(.055,.24),(.055,.4)],g,48,P(160,180)); XS=[100,118,140,160,180,202,220]
        lathe([(.05,.3)]+[(.05+.03*max(0,math.sin(z*18))**4,z) for z in [.3+i*.01 for i in range(76)]]+[(.05,1.08)],g,32,P(160,180))
        for a,b,y in((100,220,118),(118,202,106),(140,180,94)): tube([P((a+b)/2-(b-a)/2*math.cos(t),y+38*0+ (b-a)*.42*math.sin(t)-(y-72),0) if 0 else P((a+b)/2-(b-a)/2*math.cos(t),76+(b-a)*.44*math.sin(t),0) for t in [i/40*math.pi for i in range(41)]],.038,g,14)
        for x in XS:
            lathe([(.03,-.02),(.075,.04),(.11,.10),(.105,.12),(.0,.09)],g,28,P(x,78)); 
            fire(x,66,0,.13,3)
            if x!=160: [ball(P(x,86,0),(.055,.055,.035),g,20)]
        for t in(.35,.7): 
            for a,b in((100,220),(118,202),(140,180)): [ball(P((a+b)/2-s*(b-a)/2*math.cos(t),76+(b-a)*.44*math.sin(t),0),.055,g,18) for s in(-1,1)]
    if k=='table':
        room(); M_=Matrix; box(70,72,250,84,-.55,.55,g,.03); box(66,62,254,73,-.60,.60,g,.03); [ball(P(68+i*7.65,66,-.62),.035,g2,14) for i in range(25)]
        for x in(82,238):
            for d in(-.48,.48): lathe([(.045,-.98),(.07,-.95),(.05,-.85),(.05,-.4),(.075,-.3),(.05,-.2),(.05,.0)],g,24,P(x,82,d))
        carried(44,276,132,-.62,.62); [tube([P(x+5*math.cos(a),132+5*math.sin(a),-.60) for a in [i/12*6.283 for i in range(12)]],.014,g,8,cyc=True) for x in(82,238)]
        br=M(0xc88f4c,.75); br.col(br.ramp(br.noise(5,6),[(.3,0x9a6028),(.6,0xdca862),(.8,0xecc78c)])); br.bump(br.noise(20,5),.5,.01)
        for s,x in enumerate((116,204)):
            for i in range(6): o=ball(P(x+random.uniform(-2,2),58-i*7.6,-.1),(.30,.24,.050),br.m,36); disp(o,.02,.2)
    def court():
        world((.55,.66,.85),.7); sun((.6,.7,-.8),2.8,(1,.88,.7),3); grid(-6,9,-3,9,2,2,lambda x,y:-1.80,sandm(0x8a6a44,0xb08c5e,0xccaa7c,2)); mesh('bk',[(-8,9,6),(12,9,6),(12,9,-4),(-8,9,-4)],[(0,1,2,3)],M(0,1).emit(0x6f9cc0,.9).m); ln=cloth(0xe9e2cd,None,40)
        v=[(-4+i*.05,4+.05*math.sin(i*.9),z) for z in(-1.78,-.42) for i in range(240)]; mesh('f',v,[(i,i+1,241+i,240+i) for i in range(239)],ln)
        for i in range(12): tube([(-3.6+i*.95,3.9,-1.8),(-3.6+i*.95,3.9,-.36)],.05,bz,12); ball((-3.6+i*.95,3.9,-.33),.075,gold(0xd8dce0),14)
    if k in('inc','balt'):
        (court if k=='balt' else room)(); B=k=='balt'; mm=bz if B else g; x0,x1,y0,y1=(84,236,66,174) if B else (120,200,86,174); D=.62 if B else .38
        box(x0,y0,x1,y1,-D,D,mm,.02); box(x0-6,y0-9,x1+6,y0+1,-D-.06,D+.06,mm,.03); box(x0-4,y1-6,x1+4,y1+4,-D-.04,D+.04,mm,.02)
        for x in(x0-2,x1+2):
            for d in(-D,D): s=-1 if x<160 else 1; tube([P(x-s*5,y0-6,d),P(x-s*1,y0-16,d),P(x+s*4,y0-24,d),P(x+s*10,y0-31,d)],[.09,.075,.05,.012],mm,14)
        if B:
            for x in range(98,232,11): tube([P(x,92,-D-.03),P(x,134,-D-.03)],.014,bz,8)
            for y in range(92,136,8): tube([P(94,y,-D-.045),P(226,y,-D-.045)],.014,bz,8)
            [tube([P(x+6*math.cos(a),104+6*math.sin(a),-D-.08) for a in [i/14*6.283 for i in range(14)]],.017,bz,8,cyc=True) for x in(100,220)]; w=wood(0x2c180a,0x6a4220,'x',2)
            for i in range(9): tube([P(110+random.uniform(0,20),56-random.uniform(-2,5),random.uniform(-.4,.3)),P(190+random.uniform(0,20),56-random.uniform(-2,6),random.uniform(-.4,.3))],.045,w,8)
            [fire(x,52,d,h,14) for x,d,h in((160,-.1,.42),(138,0,.30),(182,.05,.32),(124,-.1,.2),(198,-.1,.2),(149,-.25,.22),(172,-.22,.24))]
        else:
            tube([P(x,112,-D-.02) for x in(118,202)],.02,g2,8); carried(92,228,122,-D-.07,D+.07); em=M(0x241208,1).emit(0xff5a18,3).m
            for i in range(40): ball(P(160+random.uniform(-24,24),76+random.uniform(-2,2),random.uniform(-.2,.2)),random.uniform(.02,.04),em if i%3==0 else M(0x2a1c14,.9).m,10)
            for i in range(3): # smoke
                for q in range(16): o=ball(P(146+i*14+7*math.sin(q*.55+i*2),70-q*4.2,-.1),(.035+.007*q,.03,.05),M(0xe8dcc0,1,trans=0).m,14); mm2=o.data.materials[0].node_tree.nodes['Principled BSDF']; mm2.inputs['Alpha'].default_value=.10*(1-q/18)
            point(P(160,66,-.4),8,(1,.5,.2))
    if k=='laver':
        court(); lathe([(0,.0),(.44,.0),(.46,.05),(.38,.10),(.20,.18),(.12,.32),(.10,.46),(.16,.58),(.40,.68),(.62,.86),(.70,1.08),(.735,1.10),(.72,1.13),(.68,1.10),(.60,.98)],bz,72,P(160,176)); w=M(0x1c4a66,.04,coat=1,spec=.9); w.bump(w.noise(5,3),.3,.02); lathe([(0,1.055),(.665,1.055)],w.m,64,P(160,176))
        for s in(-1,1): tube([P(160+s*64,82,-.1),P(160+s*80,78,-.12),P(160+s*82,94,-.1),P(160+s*56,100,-.1)],.03,bz,12)
        [ball(P(160+34*math.cos(a)*1.0,166,-.34*abs(math.sin(a))-.05),.03,bz,14) for a in [i/12*math.pi for i in range(13)]]
    if k=='tables':
        world((.7,.68,.7),.45); sun((.7,.7,-.8),3,(1,.86,.66),3); grid(-6,9,-3,9,2,2,lambda x,y:-1.9,sandm(0x8a6a44,0xb08c5e,0xccaa7c,2)); mesh('bk',[(-8,9,6),(12,9,6),(12,9,-4),(-8,9,-4)],[(0,1,2,3)],M(0,1).emit(0x8a6a56,.8).m)
        rk=stonem(0x6a4a38,0x9a7254,0xb89070,.5)
        for x,z,r in((-1.4,-1.4,1.6),(4.8,-1.5,1.8),(1.6,-1.8,1.0)): o=ball((x,6.5,z),(r,1,r*.9),rk,48); disp(o,.9,1.2)
        w=wood(0x4a2d14,0x8e6236,'x',1.2); rough(box(36,142,284,154,-.6,.6,w,.03),.03,.3,3); [box(x,154,x+13,186,d-.08,d+.08,wood(0x3a2210,0x7e542c,'z',1.2),.02) for x in(56,252) for d in(-.45,.45)]
        for x,c in((106,(0x6a6258,0x9a9184,0xc0b8a8)),(214,(0x70685c,0xa29a8c,0xc8c0b0))): # blank, round-topped
            pts=[P(x-24,141),P(x+24,141)]+[P(x+24*math.cos(a),82-24*math.sin(a)) for a in [i/24*math.pi for i in range(25)]]; o=mesh('t',pts,[tuple(range(len(pts)))],stonem(*c,3),False); o.location.y=.0; s=o.modifiers.new('s','SOLIDIFY'); s.thickness=.18; b=o.modifiers.new('b','BEVEL'); b.width=.025; b.segments=3; rot(o,-.0,0,0)
        tube([P(60,138,-.45),P(86,135,-.5)],.05,w,12); box(82,128,96,142,-.62,-.38,iron(),.03); tube([P(236,139,-.5),P(262,137,-.5)],[.03,.045],iron(),10)
        for i in range(60): ball(P(random.uniform(60,270),141,random.uniform(-.55,.2)),random.uniform(.008,.025),stonem(),8)
    if k=='ark':
        room(0x3a1a3a,0x24305a); rough_=0; box(104,114,216,160,-.42,.42,g,.02); box(98,103,222,113,-.48,.48,g,.03); [ball(P(100+i*6,102,-.49),.026,g2,12) for i in range(21)]
        for y in(119,153): box(102,y,218,y+4,-.45,.45,g2,.015)
        for i in range(5): box(112+i*20,126,126+i*20,149,-.435,-.40,g2,.02)
        carried(62,258,132,-.52,.52); [tube([P(x+5*math.cos(a),131+5*math.sin(a),-.47) for a in [i/12*6.283 for i in range(12)]],.018,g,8,cyc=True) for x in(108,212)]
        [box(x-6,157,x+6,179,d-.06,d+.06,g2,.02) for x in(112,208) for d in(-.34,.34)]
        for s in(-1,1): # cherubim: wings only over a bowed robed form, faces turned to the seat, no features
            X=160+s*46; b=lathe([(0,.36),(.05,.34),(.075,.27),(.065,.21),(.09,.17),(.12,.05),(.15,.0)],g,28,P(X,103)); rot(b,0,-s*.42,0)
            for w_ in range(9):
                t=w_/8; p0=P(X+s*3,103-22+t*8,.05); tube(bez(p0,p0+Vector((s*(.22-.05*t),0,.42-.2*t)),P(X-s*(8+0*t),103-62+t*18,.02),P(X-s*(42-20*t),103-52+t*20,-.02),14),[.02+.018*math.sin(q/14*3.0) for q in range(15)],g,8)
        point(P(160,78,-.3),16,(1,.85,.55),.1)
    if k=='sanctuary':
        lib.FOG=(0x23233f,14,44); world((.18,.18,.34),.55); sun((.4,.6,-.7),1.1,(.75,.8,1),4); mesh('bk',[(-30,30,20),(33,30,20),(33,30,-6),(-30,30,-6)],[(0,1,2,3)],M(0,1).emit(0x10132c,.8).m); G=-1.78; grid(-20,24,-4,30,2,2,lambda x,y:G,sandm(0x5a4632,0x7a6244,0x947a56,1)); rk=stonem(0x2a2838,0x443f56,0x5e586e,.3)
        for i in range(14): o=ball((-9+i*1.7,20+random.random()*3,G+.2),(1.8,1,random.uniform(.6,1.6)),rk,32); disp(o,.8,1.3)
        ln=cloth(0xe9e2cd,None,40); po=bronze()
        def fence(x0,y0,x1,y1,n):
            for i in range(n+1): t=i/n; p=(x0+(x1-x0)*t,y0+(y1-y0)*t); tube([(p[0],p[1],G),(p[0],p[1],G+.44)],.018,po,8); ball((p[0],p[1],G+.45),.026,gold(0xd8dce0),12)
            v=[(x0+(x1-x0)*i/80,y0+(y1-y0)*i/80+.02*math.sin(i*1.5),z) for z in(G+.03,G+.42) for i in range(81)]; mesh('f',v,[(i,i+1,82+i,81+i) for i in range(80)],ln)
        fence(.30,0,2.45,0,11); fence(2.85,0,3.0,0,1); fence(.30,0,.62,6,14); fence(3.0,0,2.75,6,14); fence(.62,6,2.75,6,10)
        for i in range(10): tube([(2.45+i*.042,-.02,G+.02),(2.45+i*.042,-.02,G+.43)],.026,cloth((0x2f52a8,0x6e4496,0xa8322a)[i%3],None,40),10)
        tn=[cloth(c,None,40) for c in(0x6e6258,0x8a3a30)]; X0,X1,Y0,Y1=1.12,2.08,2.6,5.4; T_=G+.95
        v=[];
        for j in range(29):
            y=Y0+(Y1-Y0)*j/28
            for x,z in((X0-.16,G),(X0,T_-.12),((X0+X1)/2,T_+.06-.03*math.sin(j*.9)),(X1,T_-.12),(X1+.16,G)): v.append((x,y,z+.0))
        mesh('t',v,[(j*5+i,j*5+i+1,j*5+i+6,j*5+i+5) for j in range(28) for i in range(4)],tn[0],False); 
        for i in range(5): x=X0+.05+i*(X1-X0-.1)/4; tube([(x,Y0-.02,G),(x,Y0-.02,T_-.1)],.034,gold(),12)
        for i in range(24): x=X0+.02+i*(X1-X0-.04)/23; tube([(x,Y0+.05,G+.02),(x,Y0+.05,T_-.12)],.03,cloth((0x2f52a8,0x6e4496,0xa8322a,0xd8cfb8)[i%4],None,40),10)
        tube([(X0-.02,Y0-.03,T_-.09),(X1+.02,Y0-.03,T_-.09)],.03,gold(),10); point((1.6,2.0,G+.6),14,(1,.7,.4),.2); point((1.6,1.0,G+.3),6,(1,.6,.3),.2)
        # the cloud: soft lit vapour above the dwelling
        cl=M(0xffffff,1); v=cl.t.nodes.new('ShaderNodeVolumePrincipled'); n=cl.noise(1.5,7,.65); sp=cl.n('ShaderNodeVectorMath',operation='LENGTH'); mp=cl.map((.50,.55,1.25)); cl.l(mp,sp.inputs[0]); d=cl.math('SUBTRACT',cl.math('MULTIPLY',n,1.7),sp.outputs['Value']); d=cl.math('MULTIPLY',cl.math('MAXIMUM',cl.math('SUBTRACT',d,-.02),0),26); cl.l(d,v.inputs['Density']); v.inputs['Emission Color'].default_value=(1,.93,.78,1); v.inputs['Emission Strength'].default_value=0; v.inputs['Color'].default_value=(1,.97,.9,1); cl.t.links.new(v.outputs[0],cl.t.nodes['Material Output'].inputs['Volume']); cl.t.links.remove(cl.t.nodes['Material Output'].inputs['Surface'].links[0]); 
        bm=bmesh.new(); bmesh.ops.create_cube(bm,size=2); me=bpy.data.meshes.new('c'); bm.to_mesh(me); bm.free(); o=link(bpy.data.objects.new('c',me)); me.materials.append(cl.m); o.location=(1.6,4,-.32); o.scale=(1.8,1.6,.85); ap(o); point((1.6,1.6,-.6),110,(1,.92,.78),.6); point((1.6,4,-.45),70,(1,.86,.6),.3)
    go('x_'+what)
