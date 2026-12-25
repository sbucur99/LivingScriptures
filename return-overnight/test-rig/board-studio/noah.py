from lib import *; import lib
from mathutils import noise as N
what=sys.argv[1]; random.seed(11)
def key(st=3.4,amb=.5,col=(1,.86,.62),ac=(.55,.6,.7)): world(ac,amb); sun((.55,.75,-.8),st,col,4)
def lamp(cx,cy,st=300,d=-4,sz=1.4,col=(1,.78,.48)): area((cx/100-2.5,d,-cy/100+2.4),(cx/100,0,-cy/100),st,sz,col)
def rough(o,st=.03,sc=.4,lv=4): s=o.modifiers.new('s','SUBSURF'); s.levels=s.render_levels=lv; s.subdivision_type='SIMPLE'; t=bpy.data.textures.new('t','CLOUDS'); t.noise_scale=sc; d=o.modifiers.new('d','DISPLACE'); d.texture=t; d.strength=st; d.texture_coords='GLOBAL'; return o
def back(d=1.2): mesh('bk',[(-9,d,9),(29,d,9),(29,d,-19),(-9,d,-19)],[(0,1,2,3)],M(0x080402,1).m)
iron=lambda: (lambda m:(m.col(m.ramp(m.noise(8,6),[(.35,0x4a2a18),(.55,0x57585c),(.75,0x8c8e92)])),m.bump(m.noise(20,5),.4,.01),m.m)[-1])(M(0x5c5e62,.42,.85))
def nailhead(x,y,d,r,m): o=ball(P(x,y,d),(r,r*.45,r),m,14); return o
if what=='flood':
    W,H=880,440; reset(W,H,dist=11,samples=72,scale=1.4); world((.20,.42,.56),.6); sun((.3,.45,-1),2.4,(.9,.97,1),4)
    lib.FOG=None; bd=M(0,1); z=bd.n('ShaderNodeSeparateXYZ'); bd.l(bd.src,z.inputs[0]); mr=bd.n('ShaderNodeMapRange'); mr.inputs[1].default_value=-6.5; mr.inputs[2].default_value=.6; bd.l(z.outputs[2],mr.inputs[0]); bd.b.inputs['Base Color'].default_value=(0,0,0,1); bd.l(bd.ramp(mr.outputs[0],[(0.,0x06182a),(.45,0x123c58),(.8,0x2b6c8c),(1.,0x6fb0c8)]),bd.b.inputs['Emission Color']); bd.b.inputs['Emission Strength'].default_value=1; mesh('bd',[(-15,14,-12),(25,14,-12),(25,14,3),(-15,14,3)],[(0,1,2,3)],bd.m)
    lib.FOG=(0x3a7f9c,11,22); c=M(0x1c4c66,.1); a=c.vor(.9,c.map((1,.55,1)),f='SMOOTH_F1'); b=c.vor(.9,c.map((1,.55,1),loc=(.2,.12,0)),f='SMOOTH_F1'); r=c.ramp(c.math('ABSOLUTE',c.math('SUBTRACT',a,b)),[(0.,(.8,.96,1.)),(.06,(.24,.5,.62)),(.25,(.05,.22,.32))]); c.l(r,c.b.inputs['Emission Color']); c.b.inputs['Emission Strength'].default_value=.8; c.b.inputs['Base Color'].default_value=(0,0,0,1); grid(-14,24,-.6,14,2,2,lambda x,y:.02,c.m)
    lib.FOG=None; w=[wood(0x2c190b,0x6f4a26,'x',1.0,.55),wood(0x2c190b,0x6f4a26,'z',1.0,.55)]
    for i,y in enumerate(range(-8,440,34)):
        if y<94 and y+33>20: box(806,y,818,y+32.4,-.3,1.5,w[0],.02); box(868,y,900,y+32.4,-.3,1.5,w[0],.02)
        else: box(806,y,900,y+32.4,-.3,1.5,w[0],.02)
    for x0,y0,x1,y1 in((812,18,874,27),(812,89,874,99),(812,20,820,96),(866,20,874,96)): box(x0,y0,x1,y1,-.42,-.2,w[1],.015)
    em=M(0x3a200c,1).emit(0xffa24a,.9); mesh('e',[P(816,24,.6),P(872,24,.6),P(872,94,.6),P(816,94,.6)],[(0,1,2,3)],em.m); point(P(843,60,.2),6,(1,.55,.2)); 
    for y in range(26,440,68): nailhead(812,y+10,-.3,.03,iron())
    mo=M(0x2f5a3a,.9); mo.bump(mo.noise(18,5),.8,.04)
    for i in range(26): y=random.uniform(110,430); o=ball(P(808+random.uniform(0,60),y,-.31),(random.uniform(.05,.2),.02,random.uniform(.04,.14)),mo.m,14); disp(o,.05,.1,2)
    go('o_flood')
if what in('packbg',):
    W,H=880,600; reset(W,H,dist=16,samples=72,scale=1.35,exposure=.55); key(1.4,.35); lamp(300,150,520,-6,1.6); back()
    for y in range(-30,600,86): box(-60,y,940,y+84.5,.55,.8,wood(0x3a2110,0x7e542c,'x',.8,.6),.02)
    OX,OY,C=224,34,72; f=[wood(0x3a2110,0x7a5028,a,1.3) for a in 'xz']
    for r in range(4): box(OX,OY+r*C+.7,OX+432,OY+(r+1)*C-.7,.30,.45,wood(0x5a3818,0xa87a44,'x',1.0),.012)
    for x0,y0,x1,y1,k in((OX-16,OY-16,OX+448,OY,0),(OX-16,OY+288,OX+448,OY+304,0),(OX-16,OY,OX,OY+288,1),(OX+432,OY,OX+448,OY+288,1)): rough(box(x0,y0,x1,y1,-.12,.5,f[k],.025),.015,.3,3)
    ir=iron()
    for x in(OX-9,OX+441):
        for y in(OY-9,OY+297): box(x-9,y-9,x+9,y+9,-.15,-.1,ir,.02); nailhead(x,y,-.155,.035,ir)
    for x,s in((OX-24,-1),(OX+456,1)): # wheels from above
        for y in(OY+60,OY+244): box(x-5,y-34,x+5,y+34,-.02,.5,f[1],.03); box(x-9,y-7,x+9,y+7,-.05,.45,ir,.03)
    for q in range(6): # cell lines, scored
        if q: box(OX+q*C-.7,OY,OX+q*C+.7,OY+288,.294,.31,M(0x2a1808,.9).m,0)
    # woven rush mat on the table
    mt=M(0xb99a5c,.85); mt.bump(mt.noise(40,3),.4,.01); mt.col(mt.ramp(mt.noise(3,6),[(.3,0x8a6e3a),(.65,0xc8ab6c)])); n=0
    for i,x in enumerate(range(20,866,14)): tube([P(x,362+j*7,.50+.028*(1 if (i+j)%2 else -1)) for j in range(34)],.045,mt.m,6)
    for j,y in enumerate(range(366,592,14)): tube([P(16+i*7,y,.50-.028*(1 if (i//1+j)%2 else -1)) for i in range(122)],.045,mt.m,6)
    go('o_pack')
if what=='packs': # the six supplies from above, laid out on 600x320: grain 3x2, food 2x2 | water 2x2, cloth 2x2, seeds 2x1 | tools 3x1
    W,H=648,360; reset(W,H,dist=16,samples=72,scale=1.5,alpha=True,exposure=.45); key(1.6,.5); lamp(300,120,520,-6,1.6)
    def cl(m0,seed): return m0
    # grain sacks: 216x144 at 0,0
    sk=cloth(0xc2a878,0x9a7c4a,22)
    def sack(cx,cy,rx,ry,a): 
        o=ball((0,0,0),1,sk,48); 
        for v in o.data.vertices: p=v.co.copy(); q=1+.10*N.noise(p*1.6+Vector((cx,0,0)))+.05*N.noise(p*5+Vector((cx,0,0))); v.co=Vector((math.copysign(abs(p.x)**.7,p.x)*rx*q,p.y*.30*q,math.copysign(abs(p.z)**.75,p.z)*ry*q))
        o.location=P(cx,cy,-.05); o.rotation_euler=(0,a,0); return o
    sack(58,76,.46,.62,.05); sack(158,74,.47,.62,-.06); sack(108,72,.40,.58,.0).location.y=-.38
    rp=M(0x8a6a34,.9).m
    for x,a in((58,.05),(158,-.06)): tube([P(x-34+q*6.8,28+3*math.sin(q),-.30+.02*abs(q-5)) for q in range(11)],.03,rp,6)
    gr=M(0xd8b45c,.6); 
    for i in range(150): a=random.random()*6.28; r=random.random()**.5; o=ball(P(108+26*r*math.cos(a),66+34*r*math.sin(a),-.70+.10*r),(.022,.014,.036),gr.m,8); rot(o,0,random.random()*3,0)
    lathe([(.30,0),(.34,.05),(.30,.08)],sk,40,(0,0,0)).matrix_world=Matrix.Translation(P(108,66,-.60))@Matrix.Rotation(math.pi/2,4,'X')@Matrix.Diagonal((1,1.3,1,1))
    # food basket 144x144 at 220,0
    def topdown(prof,m,x,y,d=0,sx=1): o=lathe(prof,m,56); o.matrix_world=Matrix.Translation(P(x,y,d))@Matrix.Rotation(math.pi/2,4,'X')@Matrix.Diagonal((sx,1,1,1)); return o
    wk=M(0xa87a42,.8); wk.col(wk.ramp(wk.noise(6,5),[(.3,0x6e4a20),(.65,0xc69a5a)])); wk.bump(wk.noise(30,3),.4,.01); X,Y=292,72
    for r in range(8): R=.62-.012*abs(r-4); tube([P(X+100*(R+.02*(1 if (k+r)%2 else -1))*math.cos(k/20*math.pi),Y+100*(R+.02*(1 if (k+r)%2 else -1))*math.sin(k/20*math.pi),.3-.085*r) for k in range(40)],.045,wk.m,6,cyc=True)
    topdown([(0,-.1),(.58,-.1)],M(0x3a220e,.9).m,X,Y); br=M(0xc88a48,.75); br.col(br.ramp(br.noise(3,6),[(.3,0x9a5a26),(.6,0xd9a05c)])); br.bump(br.noise(12,5),.4,.02); fg=M(0x5a3048,.5); fg.bump(fg.noise(20,3),.4,.01)
    for i,(x,y) in enumerate(((-26,-24),(24,-22),(0,18),(-34,16),(34,18))): o=ball(P(X+x,Y+y,-.18-.05*(i==2)),(.24,.13,.17),br.m,28); disp(o,.05,.25)
    for i in range(34): a=random.random()*6.28; r=random.uniform(6,48); ball(P(X+r*math.cos(a),Y+r*math.sin(a),-.24-.004*(48-r)),random.uniform(.045,.065),fg.m if i%3 else M(0xb8762e,.5).m,14)
    # water jar 144x144 at 0,150 lying
    cj=clay(0x7d8c98,0x4a5a68); cx,cy=72,222; o=lathe([(.02,-.66),(.2,-.64),(.40,-.44),(.50,-.12),(.46,.18),(.28,.40),(.17,.48),(.17,.58),(.22,.62),(.20,.66),(.13,.66),(.12,.5)],cj,64,P(cx,cy,-.05)); rot(o,0,.12,0)
    for s in(-1,1): t=tube([P(cx+s*16,cy-46,-.05),P(cx+s*38,cy-46,-.1),P(cx+s*46,cy-30,-.08),P(cx+s*42,cy-14,-.05)],.045,cj,8)
    rp2=M(0xb99a5c,.9).m
    for z in(-.18,-.12,.16): o=lathe([(.52 if z<0 else .485,z-.02),(.545 if z<0 else .51,z),(.52 if z<0 else .485,z+.02)],rp2,48,P(cx,cy,-.05)); rot(o,0,.12,0)
    # clothing bundle 144x144 at 150,150
    cx,cy=222,222
    for i,(c,h) in enumerate(((0x7a4a6a,58),(0xc9b48a,30),(0x3f5f7a,2),(0x8f4a3a,-26))):
        m=cloth(c,None,26); o=box(cx-58+i%2*4,cy+h-30,cx+58-i%2*3,cy+h-2,-.28,.2,m,.12,6); rough(o,.05,.22,3)
    for x in(-24,24): tube([P(cx+x+1.5*math.sin(q*2),cy-62+q*13,-.36-.03*math.sin(q/9*math.pi)) for q in range(10)],.032,rp2,8)
    # seeds 144x72 at 300,150
    cx,cy=372,186; topdown([(.30,.25),(.36,-.05),(.33,-.20),(.29,-.22),(.27,-.12)],clay(0x9a8a4a,0x5a4a22),cx,cy,0,1.85); sd=[M(c,.6).m for c in(0x8a6a2a,0xc9a85c,0x5a7a34)]
    for i in range(320): a=random.random()*6.28; r=random.random()**.5; o=ball(P(cx+50*r*math.cos(a),cy+27*r*math.sin(a),-.10-.06*(1-r)),(.032,.02,.022),random.choice(sd),8); rot(o,0,random.random()*3,0)
    # tools 216x72 at 300,230
    cx,cy=408,266; w=wood(0x5a3818,0xb08046,'x',1.6); ir=iron(); br2=M(0xb0803a,.35,.9).m
    for i,y in enumerate((-20,-7,7,20)): tube([P(cx-94+q*9.6,cy+y+1.2*math.sin(q*.6+i),-.02-.05*(i%2)) for q in range(20)],.042,w,8)
    box(cx+70,cy-34,cx+90,cy-6,-.2,.1,ir,.03); o=mesh('ax',[P(cx-98,cy-32,-.12),P(cx-64,cy-26,-.16),P(cx-64,cy-12,-.16),P(cx-98,cy+4,-.12),P(cx-98,cy-14,-.13)],[(0,1,2,3,4)],br2,False); s=o.modifiers.new('s','SOLIDIFY'); s.thickness=.1
    mesh('sw',[P(cx-60,cy+24,-.14),P(cx+60,cy+20,-.14),P(cx+60,cy+32,-.14),P(cx-60,cy+34,-.14)],[(0,1,2,3)],ir,False).modifiers.new('s','SOLIDIFY').thickness=.05
    for x in(-30,32): tube([P(cx+x+6*math.cos(q/8*math.pi)*.4,cy+36*math.sin(q/8*math.pi),-.14*(1 if q<8 else 1)) for q in range(16)],.03,rp2,6,cyc=True)
    go('o_packs')
if what in('pitch0','pitch1'):
    W,H=880,472; reset(W,H,dist=14,samples=72,scale=1.35,exposure=.6); key(1.6,.35); lamp(190,90,520 if what[-1]=='0' else 260,-5,1.4 if what[-1]=='0' else 5); back(); random.seed(6); ir=iron(); wet=what[-1]=='1'
    mt=[wood(0x4a2d14,0x9c6c38,'x',.9) for _ in range(3)]
    if wet:
        for i in range(3):
            m=M(0x120c07,.3,coat=.35,spec=.5); g=m.noise(1.4,7,.62,m.map((.5,1,1.2)),1.2); m.col(m.ramp(g,[(.3,0x0a0604),(.6,0x1c120a),(.8,0x3a2816)])); m.rgh(m.ramp(m.noise(2.4,5),[(.35,.12),(.7,.42)])); m.bump(g,1,.12); m.bump(m.noise(6,5,.6,m.map((.4,1,1.6))),.6,.05); mt[i]=m.m
    for r,y in enumerate(range(-12,472,42)):
        x=-40
        while x<900: 
            L=random.choice((230,300,360,420)); o=box(x,y+.9,min(x+L,940)-1.4,y+41.2,0,.3,mt[r%3],.022); o.location.y+=random.uniform(-.025,.025)
            if not wet or 1:
                for xx in(x+12,x+L-14):
                    for yy in(12,30): nailhead(xx,y+yy,-.012,.03,mt[0] if wet else ir)
            x+=L
    go('o_'+what)
if what=='hammer': # 440x150: plank end-grain row at y 100-150, plus nail 40x90 cell at right, hammer
    W,H=640,200; reset(W,H,dist=16,samples=72,scale=1.8,alpha=True,exposure=.5); key(2,.45); lamp(220,60,320,-5,1.2); ir=iron()
    rough(box(0,0,440,44,0,.3,wood(0x4a2d14,0x9a6a38,'x',1.1),.05,3),.02,.3,4); # track
    rough(box(0,60,440,92,-.4,.4,wood(0x5a3818,0xb07c44,'x',1.0),.04,3),.02,.3,4) # plank
    o=lathe([(.001,.0),(.03,.10),(.036,.52),(.036,.56),(.11,.57),(.125,.60),(.11,.645),(.05,.665),(.001,.668)],ir,28,P(490,130)) # nail: head at top 63px..130
    # wooden mallet with bronze bands, 110x170 at 520..
    w=wood(0x4a2d14,0xa87440,'z',1.6); wx=wood(0x4a2d14,0x9a6838,'x',1.6); tube([P(585,60+q*11,0) for q in range(12)],[.055+.01*math.sin(q) for q in range(12)],w,12); o=lathe([(0,-.44),(.19,-.44),(.215,-.40),(.225,0),(.215,.40),(.19,.44),(0,.44)],wx,40); o.matrix_world=Matrix.Translation(P(585,44))@Matrix.Rotation(math.pi/2,4,'Y')
    for x in(-.30,.30): o=lathe([(.224,-.035),(.236,-.03),(.236,.03),(.224,.035)],M(0xb0803a,.35,.9).m,40); o.matrix_world=Matrix.Translation(P(585,44)+Vector((x,0,0)))@Matrix.Rotation(math.pi/2,4,'Y')
    go('o_hammer')
if what=='cover': # covering panel 400x200 : hide lashed over boards
    W,H=420,190; reset(W,H,dist=14,samples=72,scale=1.8,alpha=True,exposure=.4); key(2.8,.6)
    for i in range(5): box(10,12+i*34,410,12+i*34+32.6,.02,.2,wood(0x3a2412,0x7e5630,'x',1.0),.03)
    for x in(70,350): rough(box(x-14,4,x+14,186,-.14,.03,wood(0x2f1c0c,0x6a4422,'z',1.2),.03),.02,.3,4)
    ir=iron(); [nailhead(x+dx,y,-.15,.04,ir) for x in(70,350) for dx in(-5,5) for y in(28,62,96,130,164)]
    hd=M(0x7c5838,.85); hd.col(hd.ramp(hd.noise(1.4,7),[(.3,0x503320),(.6,0x8c6644),(.8,0xa88460)])); hd.bump(hd.noise(8,7),.7,.03); rp=M(0xc2a468,.9).m
    o=grid(1.0,3.2,-1.62,-.28,60,40,lambda x,y:0,hd.m); [setattr(v,'co',Vector((v.co.x+.03*math.sin(v.co.y*9),-.10-.05*N.noise((v.co.x*2,v.co.y*2,0))-.03,v.co.y+.03*math.sin(v.co.x*7)))) for v in o.data.vertices]
    for x in(112,150,190,230,270,308): tube([P(x,20,-.2),P(x+1,30,-.24),P(x,40,-.16)],.018,rp,6); tube([P(x,150,-.2),P(x+1,160,-.24),P(x,170,-.16)],.018,rp,6)
    tube([P(210+26*math.cos(a/10*math.pi),95+18*math.sin(a/10*math.pi),-.26-.03*math.sin(a)) for a in range(20)],.045,rp,10,cyc=True)
    go('o_cover')
if what=='beam': # stage 520x210; beam sprite 480x60; lamb by an_lamb
    W,H=520,220; reset(W,H,dist=14,samples=72,scale=1.8,exposure=.6); world((.35,.4,.5),.25); back(2.4); area((1.2,-3,1.6),(2.6,.5,-1.6),200,1.0,(1,.72,.40)); point((4.7,.8,-.5),18,(1,.6,.28),.1); sun((.5,.7,-.9),.8,(.7,.8,1),5)
    for x in range(-20,540,38): box(x,-10,x+37,178,1.6,1.8,wood(0x2f1c0c,0x6a4624,'z',.9),.02)
    for y in range(0,9): pass
    for i in range(14): box(-40+i*44,177,3+i*44,230,-1.6,1.7,wood(0x3a2412,0x7e5630,'y',.9),.015)
    st=M(0x857a6a,.9); st.col(st.ramp(st.noise(2,7),[(.3,0x50483c),(.7,0xa59a88)])); st.bump(st.noise(5,7),.9,.06)
    for x,y,r in((70,160,.42),(38,168,.28),(112,170,.22)): o=ball(P(x,y,.1),(r*1.2,r*.9,r*.8),st.m,40); disp(o,.22,.5)
    sw=M(0xc9a95c,.8).m
    for i in range(260): x=random.uniform(150,500); a=random.random()*3; tube([P(x,178,random.uniform(-1,1)),P(x+16*math.cos(a),176-random.uniform(0,3),random.uniform(-1,1))],.008,sw,4)
    go('o_beam')
if what=='beam2':
    W,H=520,150; reset(W,H,dist=14,samples=72,scale=1.8,alpha=True,exposure=.6); key(2.2,.5)
    rough(box(20,8,500,46,-.3,.3,wood(0x4a2d14,0x9c6c38,'x',1.0),.05,3),.05,.4,5); ir=iron(); [box(x-6,6,x+6,48,-.33,.3,ir,.02) for x in(90,430)]
    fig('an_lamb',P(300,142),-.0,1.05); go('o_beam2')
if what=='leaks': # 330x330 hull wall; second row sprites: hole 110, plug 110, jet
    W,H=330,330; reset(W,H,dist=13,samples=72,scale=1.8,exposure=.6); world((.35,.42,.5),.3); lamp(100,40,240,-4,1.1); back(); m=[wood(0x34200f,0x7c5630,'x',.95,.5) for _ in range(3)]; ir=iron()
    for r in range(-1,10): 
        o=rough(box(-20,r*37-6,350,r*37+30,0,.3,m[r%3],.03,3),.03,.5,4); [nailhead(x,r*37+12,-.02,.035,ir) for x in(20+r%2*30,150+r%2*20,300-r%2*30)]
    tr=M(0x140d08,.2,coat=.6); [tube([P(-20+i*20,r*37-6.5+1.2*math.sin(i*1.7+r),-.0) for i in range(20)],.035,tr.m,8) for r in range(0,10)]
    go('o_leaks')
if what=='leaks2':
    W,H=330,110; reset(W,H,dist=13,samples=72,scale=2.2,alpha=True,exposure=.5); key(2.4,.5); 
    # hole with splintered rim
    dk=M(0x050403,1).m; o=ball(P(55,55,0),(.17,.02,.17),dk,40); w=wood(0x6a4422,0xc09458,'y',2)
    for i in range(26): 
        a=i/26*6.283; r0=.15+random.uniform(-.02,.02); r1=r0+random.uniform(.05,.13); c=P(55,55); d=Vector((math.cos(a),0,math.sin(a))); t=Vector((-math.sin(a),0,math.cos(a)))*.026
        mesh('sp',[c+d*r1-t+Vector((0,-.01,0)),c+d*r1+t+Vector((0,-.01,0)),c+d*(r0-.02)+Vector((0,-random.uniform(.05,.14),0)),c+d*r1*.95+Vector((0,-.05,0))],[(0,1,3),(1,2,3),(2,0,3)],w,False)
    # plug, end grain
    pg=M(0xb48650,.7); rr=pg.n('ShaderNodeTexWave'); rr.wave_type='RINGS'; rr.rings_direction='Z'; rr.inputs['Scale'].default_value=5; rr.inputs['Distortion'].default_value=1.5; pg.l(pg.src,rr.inputs[0]); pg.col(pg.ramp(rr.outputs[0],[(.2,0x8a5c2c),(.8,0xd0a468)])); pg.bump(rr.outputs[0],.3,.01)
    o=lathe([(0,.16),(.17,.15),(.21,.11),(.22,.0),(.22,-.1)],pg.m,40); o.matrix_world=Matrix.Translation(P(165,55,0))@Matrix.Rotation(math.pi/2,4,'X')
    # jet of water: droplets bursting
    wt=M(0xcfe6f2,.05,trans=.9,ior=1.33,coat=1); wm=M(0xffffff,.3).m
    for i in range(900): 
        a=random.random()*6.283; r=random.random()**.8*.46; s=random.uniform(.005,.019)*(1.15-r); p=P(275,55,-.25)+Vector((math.cos(a)*r,-.4*(1-r),math.sin(a)*r-.12*r*r)); o=ball(p,(s,s,s),wt.m if i%3 else wm,8); o.rotation_euler=(0,-a,0); o.scale=(random.uniform(1.2,4.5),1,1)
    go('o_leaks2')
