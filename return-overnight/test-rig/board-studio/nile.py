from lib import *; import lib
what=sys.argv[1]
def fishprof(L,H,W): # nose at +x. returns sections
    pr=[(0,.0),(.02,.21),(.07,.38),(.16,.60),(.27,.86),(.40,1.0),(.54,.93),(.68,.70),(.80,.44),(.90,.27),(1,.24)]
    out=[]
    for i in range(41):
        t=i/40
        for (a,va),(b,vb) in zip(pr,pr[1:]):
            if a<=t<=b: u=(t-a)/(b-a); u=u*u*(3-2*u)*.35+u*.65; v=va+(vb-va)*u; break
        w=W*math.sin(math.pi*min(1,(t*.92+.03)))**.75*(1 if t<.5 else 1-(t-.5)*1.1); out.append((L*(.5-t),H*v*1.05+.0,-H*v*.92,max(.004,w)))
    return out
def fin(root,tip,mat,n=14,th=.012,wav=.03):
    'quad-strip fin with rays between two polylines'
    vs=[];fs=[];uv=[]; m=len(root)
    for j in range(n+1):
        for i in range(m):
            a,b=Vector(root[i]),Vector(tip[i]); t=j/n; p=a.lerp(b,t); p.y+=wav*math.sin(i*1.9+t*2)*t*.3; vs.append(p); uv.append((i/(m-1),t))
    for j in range(n):
        for i in range(m-1): k=j*m+i; fs.append((k,k+1,k+m+1,k+m))
    o=mesh('fin',vs,fs,mat,uv=uv); s=o.modifiers.new('s','SOLIDIFY'); s.thickness=th; s.offset=0; return o
def lin(a,b,n): return [Vector(a).lerp(Vector(b),i/(n-1)) for i in range(n)]
def fish(col,back,belly,L=4,H=.92,W=.5,stripes=False,dark=0x141a12):
    m=M(col,.27,spec=.8,coat=.4); m.uv(); sc=m.map((L*7,34,1)); 
    bodyc=m.n('ShaderNodeSeparateXYZ'); m.l(m.tc.outputs['Object'],bodyc.inputs[0]); mr=m.n('ShaderNodeMapRange'); mr.inputs[1].default_value=-H; mr.inputs[2].default_value=H; m.l(bodyc.outputs[2],mr.inputs[0])
    c=m.ramp(mr.outputs[0],[(.05,belly),(.36,col),(.62,col),(.95,back)]); v=m.vor(1,sc,rnd=.25); c=m.mix(c,m.ramp(v,[(.25,1.0),(.75,.45)]),.55,'MULTIPLY')
    obj=m.tc.outputs['Object']; m.src=obj; c=m.mix(c,m.ramp(m.noise(2.4,5),[(.35,.55),(.6,1.0)]),.5,'MULTIPLY')
    if stripes: w=m.n('ShaderNodeTexWave'); w.inputs['Scale'].default_value=.52; w.inputs['Distortion'].default_value=1.6; w.inputs['Detail'].default_value=2; m.l(m.map(1,loc=(.35,0,0)),w.inputs[0]); c=m.mix(c,m.ramp(w.outputs[0],[(.45,1.0),(.8,.28)]),.85,'MULTIPLY')
    # plain head: no scales forward of gill
    hd=m.n('ShaderNodeMapRange'); hd.inputs[1].default_value=L*.20; hd.inputs[2].default_value=L*.24; m.l(bodyc.outputs[0],hd.inputs[0]); m.col(m.mix(c,m.ramp(mr.outputs[0],[(.05,belly),(.45,col),(.9,back)]),hd.outputs[0]))
    bh=m.ramp(v,[(.2,1.0),(.8,.0)]); bh=m.mix(bh,(.5,.5,.5),hd.outputs[0]); m.bump(bh,.55,.03)
    b=loft(fishprof(L,H,W),m.m,40)
    f=M(col,.4,spec=.6,trans=.0,sss=.3); f.uv(); wv=f.n('ShaderNodeTexWave'); wv.inputs['Scale'].default_value=9; wv.inputs['Distortion'].default_value=.6; f.l(f.src,wv.inputs[0]); f.col(f.mix(back,f.ramp(wv.outputs[0],[(.2,dark),(.8,col)]),.75)); f.bump(wv.outputs[0],.6,.03); fm=f.m
    # tail: L/3.4 behind, forked
    x0=-L*.485; h=H*.24; k=13; tip=[]
    for i in range(k):
        u=i/(k-1)*2-1; tip.append(Vector((x0-L*(.19+.10*abs(u)**1.4),0,u*H*1.02)))
    fin(lin((x0,0,-h),(x0,0,h),k),tip,fm)
    # dorsal, spiny; anal; pelvic; pectoral
    def top(x): 
        t=.5-x/L; 
        for a,b2 in zip(fishprof(L,H,W),fishprof(L,H,W)[1:]):
            if a[0]>=x>=b2[0]: return a[1],a[2]
        return 0,0
    k=17; rt=[];tp=[]
    for i in range(k): x=L*(.13-.46*i/(k-1)); z=top(x)[0]*.94; rt.append(Vector((x,0,z))); u=i/(k-1); tp.append(Vector((x-L*.05-L*.03*u,0,z+H*(.12+.42*math.sin(math.pi*min(1,u*1.05+.12))**.7)+(.03 if i%2 else 0))))
    fin(rt,tp,fm,wav=.05)
    rt=[];tp=[]
    for i in range(9): x=L*(-.14-.17*i/8); z=top(x)[1]*.94; rt.append(Vector((x,0,z))); tp.append(Vector((x-L*.06,0,z-H*(.34-.2*i/8))))
    fin(rt,tp,fm)
    for sx in(-1,): 
        rt=lin((L*.17,sx*W*.96,-H*.10),(L*.15,sx*W*.9,-H*.38),8); tp=[Vector((L*(-.02-.03*math.sin(math.pi*i/7)),sx*(W+.22),-H*(.02+.62*i/7))) for i in range(8)]; fin(rt,tp,fm)
        rt=lin((L*.10,sx*W*.5,-H*.80),(L*.03,sx*W*.45,-H*.86),6); tp=[Vector((L*(-.03-.05*i/5),sx*W*.7,-H*(1.18+.04*i))) for i in range(6)]; fin(rt,tp,fm)
    # gill plate, eye, mouth
    gm=M(col,.25,spec=.8,coat=.5); gz=gm.n('ShaderNodeSeparateXYZ'); gm.l(gm.src,gz.inputs[0]); gm.col(gm.ramp(gm.noise(3,4),[(.3,back),(.65,col)]))
    ex=L*.335; ey=None
    dg=bpy.context.evaluated_depsgraph_get(); dg.update()
    def hit(x,z): 
        r=b.ray_cast(Vector((x,-5,z)),Vector((0,1,0))); return r[1] if r[0] else Vector((x,-W*.6,z))
    e=hit(ex,H*.18); r=max(.13,L*.036)
    ball(e+Vector((0,.03,0)),(r*1.28,r*.6,r*1.28),gm.m); ball(e+Vector((0,-.015,0)),(r,r*.62,r),M(0xd8b860,.15,.4,coat=1).m); ball(e+Vector((0,-.06,0)),(r*.55,r*.55,r*.55),M(0x050505,.05,coat=1).m)
    pts=[]
    for i in range(15): a=-1.25+2.5*i/14; p=hit(L*(.205-.035*(1-math.cos(a)))-0*a,H*.62*math.sin(a)); pts.append(p+Vector((0,.012,0)))
    tube(pts,.022,M(dark,.6).m)
    tube([hit(L*(.485-.03*i),-H*(.03+.035*i))+Vector((0,.008,0)) for i in range(4)],.014,M(dark,.7).m)
def lights(): 
    world((.55,.75,.85),.55); sun((-.35,.75,-.9),3.2,(1,.97,.85),6); area((3,-6,-5),(1.5,0,-1.5),60,4,(.4,.7,.8))
FC={'f0':(0xb7973f,0x5b4a1a,0xe9dcae),'f1':(0x7f9a45,0x34481c,0xdfe3b0),'f2':(0xcdb67e,0x7a6236,0xf4ead0),'f3':(0x6f9470,0x2c4a3a,0xd5e2c4),'f4':(0x9fb4b4,0x48606a,0xeef2ee)}
sv=quiet()
if what in FC or what=='perch':
    W,H=600,340; reset(W,H,dist=18,samples=64,scale=.8,alpha=True); lights()
    if what=='perch': fish(0x8d8a66,0x35382a,0xd9d2b0,H=1.0,W=.55,stripes=True)
    else: fish(*FC[what],H=.88)
    for o in list(bpy.context.scene.objects):
        if o.type in('MESH','CURVE'): o.location+=Vector((3.44,0,-1.7))
    go('n_'+what)
if what=='plate':
    W,H=880,520; s=reset(W,H,dist=11,samples=96,scale=1.5); S=-.92
    world((.30,.55,.62),.5); sun((.35,.55,-1),3.0,(1,.95,.8),3); area((4.4,-2,3),(4.4,1,-3),260,9,(.75,.95,1))
    lib.FOG=(0x1c5a6b,11,23)
    # riverbed
    m=M(0x8a7048,.9); n=m.noise(1.6,6); m.col(m.ramp(n,[(.3,0x4f3f26),(.5,0x8f7548),(.7,0xb79a64)])); m.bump(m.noise(9,6),.6,.06)
    cs=m.vor(1.7,m.map(1),f='SMOOTH_F1'); cs2=m.vor(1.7,m.map(1,loc=(.13,.09,0))); ca=m.ramp(m.math('ABSOLUTE',m.math('SUBTRACT',cs,cs2)),[(.0,(1,.98,.85)),(.10,(.10,.12,.10)),(.3,(0.,0.,0.))]); m.l(ca,m.b.inputs['Emission Color']); m.b.inputs['Emission Strength'].default_value=.10
    random.seed(4)
    from mathutils import noise as N
    grid(-6,15,-1.2,14,150,110,lambda x,y:-4.96+.16*y*.55+.16*N.noise((x*.7,y*.7,0))+.05*N.noise((x*2.5,y*2.5,3)),m.m)
    # stones
    st=M(0x6f6450,.85); st.col(st.ramp(st.noise(3,6),[(.3,0x3a3428),(.6,0x85785c)])); st.bump(st.noise(7,6),.6,.05)
    for i in range(120):
        x,y=random.uniform(-3,12),random.uniform(-.8,9); r=random.uniform(.05,.2)*(1.5 if i%9==0 else 1); o=ball((x,y,-4.93+.088*y),(r*random.uniform(1,1.7),r,r*.55),st.m,14); disp(o,.12*r/.1*.3,.3); rot(o,0,0,random.random()*3)
    # dock: beams, planks end-on, posts in the bed
    wd=[wood(0x3a2513,0x8b6238,'x',1.2),wood(0x342012,0x7b5530,'y',1.2),wood(0x2a1c10,0x5f4a30,'z',1.3,rough=.8)]
    x=-1.0
    while x<4.05: w=random.uniform(.26,.34); w=min(w,4.12-x); box(x*100,57+random.uniform(-1,1),(x+w-.012)*100,67,-.55,1.3,wd[1],.012); x+=w
    box(-60,67,411,79,-.42,-.28,wd[0],.012); box(-60,67,409,80,.8,.95,wd[0],.012); 
    for px in(60,160,244.5,330,394.5): box(px-7,66,px+7,86,-.34,1.0,wd[1],.01)
    def post(px,y=0,r=.068,zt=-.80): 
        o=tube([(px/100+.012*math.sin(i*1.3),y+.01*math.cos(i),zt-(4.96+zt+.0)*i/14) for i in range(15)],[r*(1+.08*math.sin(i*2.1)) for i in range(15)],wd[2],16); return o
    post(244.5);post(394.5);post(244.5,1.0);post(394.5,1.0);post(90,1.0);post(30,.1)
    al=M(0x3d5a2c,.95); al.bump(al.noise(30,4),.8,.03)
    for px,y in((244.5,0),(394.5,0),(244.5,1),(394.5,1)): 
        o=lathe([(.075,-.0),(.085,-.07),(.08,-.2),(.07,-.36)],al.m,24,(px/100,y,-.93)); disp(o,.03,.05)
    for px in(244.5,394.5): # rope wraps
        rp=M(0xb39a68,.9); rp.bump(rp.wave(1) or rp.noise(40,2),.5,.01)
        for k in range(4): tube([(px/100+.085*math.cos(a*math.pi/12),.085*math.sin(a*math.pi/12),-.83-.022*k) for a in range(24)],.013,rp.m,6,cyc=True)
    # reeds, papyrus: stems at both edges, matching the old reed beds
    rm=M(0x5d7f36,.6,sss=.2); rm.col(rm.ramp(rm.noise(2,3),[(.3,0x34501e),(.7,0x7da048)])); um=M(0x8a9a4a,.7); br=M(0x7a5a30,.9); br.bump(br.noise(60,3),.8,.02)
    for bx,dr in((14,1),(866,-1)):
        for i in range(15):
            x0=(bx+dr*(i*5.2+random.uniform(-3,3)))/100; y=random.uniform(-.1,1.6); top=-1.15-((i*29)%50)/100-random.uniform(0,.5)*(i>9); ln=dr*random.uniform(.02,.16)
            pts=[(x0+ln*(k/12)**2,y,-4.95+.08*y+(top+4.95)*k/12) for k in range(13)]; tube(pts,[.026-.012*k/12 for k in range(13)],rm.m,8)
            if i%2==0: tube([(pts[-1][0]+ln*.04*k,y,top-.02+.05*k) for k in range(6)],[.02,.043,.046,.046,.04,.012],br.m,10)
            for s2 in range(2): # leaves
                a=dr*random.uniform(-1,1); z0=random.uniform(-4.8,-3.2); L=random.uniform(.8,1.7); q=[(x0+a*.28*(k/8)**1.6,y-.02,z0+L*k/8-.5*(k/8)**3) for k in range(9)]
                vs=[];fs=[]
                for k,p in enumerate(q): w=.022*math.sin(math.pi*(k+.6)/9.2); vs+= [(p[0]-w,p[1],p[2]),(p[0]+w,p[1]-.01,p[2])]
                fs=[(2*k,2*k+1,2*k+3,2*k+2) for k in range(8)]; mesh('lf',vs,fs,rm.m)
    # water weeds on the bed
    for i in range(34):
        x0,y=random.choice([random.uniform(6.6,7.7),random.uniform(.2,8.6)]),random.uniform(.3,5); hgt=random.uniform(.25,.9); ph=random.random()*6; tube([(x0+.09*math.sin(k*.8+ph)*k/8,y,-4.95+.08*y+hgt*k/8) for k in range(9)],[.018*(1-k/9.5) for k in range(9)],rm.m,6)
    # sunken jars, half buried, far back
    for x0,y,rz in((5.4,3.2,.9),(1.7,4.4,-1.0)):
        o=lathe([(.02,-.42),(.10,-.38),(.24,-.14),(.27,.06),(.2,.24),(.09,.34),(.085,.44),(.12,.48),(.09,.48),(.07,.42)],clay(),40,(x0,y,-4.62+.08*y)); rot(o,.3,rz,0)
    bd=M(0,1); bz=bd.n('ShaderNodeSeparateXYZ'); bd.l(bd.src,bz.inputs[0]); mr=bd.n('ShaderNodeMapRange'); mr.inputs[1].default_value=-3.2; mr.inputs[2].default_value=.2; bd.l(bz.outputs[2],mr.inputs[0]); bd.b.inputs['Base Color'].default_value=(0,0,0,1); bd.l(bd.ramp(mr.outputs[0],[(0.,0x1c5a6b),(.75,0x2f7f92),(1.,0x58b0bd)]),bd.b.inputs['Emission Color']); bd.b.inputs['Emission Strength'].default_value=1; lib.FOG=None; bb=mesh('bd',[(-15,13.8,-9),(25,13.8,-9),(25,13.8,3),(-15,13.8,3)],[(0,1,2,3)],bd.m)
    # the surface from below: a bright, rippling ceiling; then the open river above it
    lib.FOG=(0x2f7f92,10.8,20)
    c=M(0x2a7284,.1); a=c.vor(1.1,c.map((1,.55,1)),f='SMOOTH_F1'); b=c.vor(1.1,c.map((1,.55,1),loc=(.2,.12,0)),f='SMOOTH_F1'); r=c.ramp(c.math('ABSOLUTE',c.math('SUBTRACT',a,b)),[(0.,(.75,.98,.95)),(.06,(.22,.55,.6)),(.25,(.05,.27,.34))]); c.l(r,c.b.inputs['Emission Color']); c.b.inputs['Emission Strength'].default_value=.75; c.b.inputs['Base Color'].default_value=(0,0,0,1)
    grid(-4,13,.02,16,2,2,lambda x,y:S,c.m)
    lib.FOG=None
    w=M(0x2f7885,.12,spec=.8); w.bump(w.noise(2.2,3,.5,w.map((1,2.6,1))),.8,.12); w.bump(w.noise(7,3,.5,w.map((1,3,1))),.5,.03); 
    sp=w.n('ShaderNodeSeparateXYZ'); w.l(w.src,sp.inputs[0]); w.col(w.ramp(w.math('DIVIDE',sp.outputs[1],3.),[(0.,0x2a7180),(1.,0x5fa9b5)]))
    grid(-3,12,0,3.0,2,2,lambda x,y:S+y*.75,w.m)
    area((4.4,9,5),(4.4,1,-.4),900,7,(1,.86,.6))
    go('n_plate')

def put(px,py,k=1):
    for o in list(bpy.context.scene.objects):
        if o.type in('MESH','CURVE') and not o.parent: o.location=Vector(o.location)*k+P(px,py); o.scale=[q*k for q in o.scale]
if what=='turtle':
    W,H=300,180; reset(W,H,dist=18,samples=64,scale=1.3,alpha=True); lights()
    sh=M(0x5f7040,.35,coat=.4); v=sh.vor(2.6,rnd=.55); e=sh.vor(2.6,rnd=.55,f='DISTANCE_TO_EDGE'); sh.col(sh.mix(sh.ramp(sh.noise(5,5),[(.3,0x3d4a24),(.65,0x8a9258)]),sh.ramp(e,[(.02,.12),(.10,1.0)]),.9,'MULTIPLY')); sh.bump(sh.ramp(e,[(.0,.0),(.09,1.0)]),.8,.04)
    sk=M(0x6d7f57,.6,sss=.15); vv=sk.vor(9); sk.col(sk.ramp(vv,[(.1,0x8a9a68),(.6,0x40502e)])); sk.bump(vv,.6,.03)
    o=ball((0,0,.02),(1.02,.80,.52),sh.m,64); 
    ball((0,0,-.12),(1.0,.76,.26),M(0xcabf86,.5).m,48)
    r=lathe([(1.0,-.10),(1.10,-.09),(1.11,-.03),(1.0,.04)],sh.m,64); r.scale=(1,.79,1)
    loft([(.9,.10,-.12,.12),(1.1,.13,-.10,.12),(1.28,.17,-.09,.15),(1.45,.15,-.07,.14),(1.6,.08,-.04,.08),(1.66,.04,-.01,.02)],sk.m,20)
    ball((1.44,-.115,.09),.035,M(0x080a06,.05,coat=1).m,16)
    for sx,x,L,w,a in((-1,.62,.95,.22,-.75),(1,.62,.9,.2,-.5),(-1,-.62,.6,.2,-2.3),(1,-.62,.6,.2,-2.5)):
        f=loft([(0,.05,-.05,.10),(L*.25,.045,-.045,w*.8),(L*.6,.03,-.03,w),(L*.85,.02,-.02,w*.6),(L,.006,-.006,.03)],sk.m,16); f.location=(x,sx*.52,-.16); f.rotation_euler=(0,.35,a if sx<0 else -a*.8)
    tube([(-1.0,0,-.05),(-1.25,0,-.10)],[.06,.01],sk.m)
    bpy.context.view_layer.update()
    for o in list(bpy.context.scene.objects):
        if o.type in('MESH','CURVE'): o.matrix_world=Matrix.Rotation(.45,4,'X')@o.matrix_world
    bpy.context.view_layer.update(); put(140,84); go('n_turtle')
if what=='pots':  # amphora, shard, baitpot, basket, dockpot : 5 cells of 160x180
    W,H=800,180; reset(W,H,dist=30,samples=64,scale=1.0,alpha=True); lights(); c=clay(0xb57a45,0x6e401c)
    def cell(i): return (i*1.6+.8,0,-.95)
    A=lathe([(.02,-.62),(.09,-.60),(.16,-.46),(.34,-.18),(.42,.06),(.38,.28),(.22,.44),(.13,.52),(.12,.68),(.17,.72),(.17,.76),(.11,.76),(.09,.60)],c,48,cell(0)); rot(A,.18,0,0)
    for s in(-1,1): tube([Vector(cell(0))+Vector(q) for q in bez((s*.13,-.08,.66),(s*.46,-.08,.74),(s*.44,-.08,.40),(s*.33,-.04,.28))],.035,c)
    B=lathe([(.06,-.42),(.30,-.36),(.46,-.12),(.50,.12),(.46,.12),(.42,-.10),(.27,-.31),(.05,-.36)],c,96,cell(1)); _s=B.modifiers.new('s','SUBSURF'); _s.levels=2; _s.subdivision_type='SIMPLE'; bpy.context.view_layer.objects.active=B; bpy.ops.object.modifier_apply(modifier='s')
    bm=bmesh.new(); bm.from_mesh(B.data); random.seed(3); [bm.verts.remove(v) for v in [v for v in bm.verts if v.co.z>-.04+.12*math.sin(math.atan2(v.co.y,v.co.x)*3+1)+.09*math.sin(math.atan2(v.co.y,v.co.x)*7)]]; bm.to_mesh(B.data); bm.free(); rot(B,.35,.25,0)
    def pot(i):
        lathe([(.02,-.36),(.22,-.35),(.36,-.18),(.41,.02),(.34,.20),(.24,.27),(.27,.33),(.23,.33),(.20,.26),(.18,.2)],c,48,cell(i)); random.seed(i)
        dm=M(0xe8d3a0,.75); dm.bump(dm.noise(9,4),.5,.03); dm.col(dm.ramp(dm.noise(4,4),[(.3,0xb8955a),(.65,0xf0dcae)]))
        for k in range(9): ball(Vector(cell(i))+Vector((random.uniform(-.16,.16),random.uniform(-.14,.14),random.uniform(.28,.40))),random.uniform(.07,.10),dm.m,16)
    pot(2); pot(4)
    # basket: real over-under weave
    x,y,z=cell(3); st=M(0x9a7c4e,.8); st.col(st.ramp(st.noise(6,4,.6,st.map((1,1,6))),[(.3,0x5f4420),(.65,0xc09a5c)])); st.bump(st.noise(30,3),.4,.01); n=22; hh=.62; ro=9
    for r in range(ro):
        t=r/(ro-1); R0=.42+.20*t; pts=[(x+(R0+.022*(-1 if (k+r)%2 else 1))*math.cos(2*math.pi*k/n),y+(R0+.022*(-1 if (k+r)%2 else 1))*math.sin(2*math.pi*k/n),z-.36+hh*t) for k in range(n)]; tube(pts,.036,st.m,6,cyc=True)
    for k in range(n): a=2*math.pi*(k+.0)/n; tube([(x+.42*math.cos(a),y+.42*math.sin(a),z-.38),(x+.62*math.cos(a),y+.62*math.sin(a),z+.28)],.018,st.m,6)
    for q in range(2): tube([(x+.635*math.cos(a/24*math.pi),y+.635*math.sin(a/24*math.pi),z+.27+.05*q+.012*math.sin(a*2+q*3)) for a in range(48)],.040,st.m,6,cyc=True)
    lathe([(.0,-.36),(.41,-.36),(.60,.26)],M(0x2a1a0a,.95).m,32,(x,y,z))
    go('n_pots')
if what in('croc0','croc1'):
    op=what=='croc1'; W,H=490,140; reset(W,H,dist=20,samples=64,scale=1.5,alpha=True); lights(); random.seed(2)
    sk=M(0x4d5a34,.45,coat=.25); sk.uv(); v=sk.vor(1,sk.map((58,20,1)),rnd=.35); e=sk.vor(1,sk.map((58,20,1)),rnd=.35,f='DISTANCE_TO_EDGE'); o3=sk.n('ShaderNodeSeparateXYZ'); sk.l(sk.tc.outputs['Object'],o3.inputs[0]); mr=sk.n('ShaderNodeMapRange'); mr.inputs[1].default_value=-.20; mr.inputs[2].default_value=.10; sk.l(o3.outputs[2],mr.inputs[0])
    base=sk.ramp(mr.outputs[0],[(0.,0xb9ae7c),(.35,0x7c8350),(1.,0x3c4a28)]); sk.src=sk.tc.outputs['Object']; base=sk.mix(base,sk.ramp(sk.noise(3.2,5),[(.4,.45),(.6,1.0)]),.7,'MULTIPLY'); sk.col(sk.mix(base,sk.ramp(e,[(.0,.35),(.12,1.0)]),.8,'MULTIPLY')); sk.bump(sk.ramp(e,[(0.,.0),(.3,1.0)]),.8,.02); S=sk.m
    # body: head end at x=.62 going right to tail. world x = px/100; hx at .62+...; origin px 60 = hx
    B=[(.86,.13,-.14,.17),(1.05,.15,-.20,.21),(1.35,.16,-.26,.27),(1.75,.17,-.30,.31),(2.15,.15,-.26,.28),(2.5,.13,-.18,.20),(2.8,.11,-.11,.13),(3.15,.12,-.06,.08),(3.5,.14,-.03,.05),(3.8,.13,.02,.03),(4.0,.10,.06,.01)]
    loft(B,S,36)
    uh=.05 if op else 0
    U=[(1.0,.14,-.05,.17),(.86,.17,-.03,.18),(.74,.18,-.02,.18),(.62,.12,-.02,.15),(.48,.08,-.02,.115),(.30,.065,-.02,.095),(.14,.07,-.018,.095),(.08,.055,-.01,.07),(.055,.03,.0,.03)]
    Lw=[(1.0,-.03,-.15,.16),(.80,-.03,-.13,.165),(.60,-.03,-.11,.13),(.40,-.03,-.09,.095),(.20,-.03,-.08,.085),(.09,-.03,-.065,.05),(.065,-.035,-.05,.02)]
    sel=[]
    def grp(objs,a):
        bpy.context.view_layer.update()
        p=Vector((.92,0,0)); 
        for o in objs: o.matrix_world=Matrix.Translation(p)@Matrix.Rotation(a,4,'Y')@Matrix.Translation(-p)@o.matrix_world
    th=M(0xf4ecd2,.3,coat=.5).m; up=[loft(U,S,28,sq=2.3)]; lo=[loft(Lw,S,28,sq=2.3)]
    for i in range(13):
        x=.11+i*.052; w=.09+.05*(i/13)**2
        for s in(-1,1):
            t=lathe([(.013,0),(.009,-.03),(.001,-.062*(1.25 if i in(3,8) else 1))],th,10,(x,s*w*.92,-.012)); up.append(t); t=lathe([(.012,0),(.008,.03),(.001,.055)],th,10,(x+.026,s*w*.86,-.035)); lo.append(t)
    eb=M(0xc9a83a,.12,coat=1); 
    for s in(-1,1): up+=[ball((.73,s*.10,.17),(.075,.055,.055),S,24),ball((.715,s*.13,.185),.036,eb.m,20),ball((.712,s*.163,.186),(.009,.008,.028),M(0x050503,.1,coat=1).m,12),ball((.10,s*.035,.068),(.028,.022,.022),S,14),ball((.092,s*.045,.082),(.010,.008,.006),M(0x0a0a05,.8).m,10)]
    mo=M(0x9c4a3c,.45,coat=.5); lo.append(loft([(.9,-.02,-.05,.13),(.5,-.025,-.05,.09),(.14,-.03,-.05,.06)],mo.m,16))
    grp(up,.17 if op else .0); grp(lo,-.22 if op else -.02)
    # scutes: two rows, merging into the tail crest
    for i in range(20):
        x=1.0+i*.15; zt=0
        for a,b in zip(B,B[1:]):
            if a[0]<=x<=b[0]: u=(x-a[0])/(b[0]-a[0]); zt=a[1]+(b[1]-a[1])*u; ww=a[3]+(b[3]-a[3])*u
        h=.028+.012*math.sin(i*.4) if x<2.6 else .06-.02*(x-2.6)
        for s in((-.5,-.17,.17,.5) if x<2.4 else (0,)):
            c=mesh('sc',[(x-.06,s*ww-.03,zt-.05-.08*abs(s)),(x+.07,s*ww-.03,zt-.05-.08*abs(s)),(x+.07,s*ww+.03,zt-.05-.08*abs(s)),(x-.06,s*ww+.03,zt-.05-.08*abs(s)),(x+.06,s*ww,zt+h*(1 if abs(s)<.3 else .6)-.05*abs(s))],[(0,1,4),(1,2,4),(2,3,4),(3,0,4)],S,False)
    for s,x,d in((-1,1.32,.1),(1,1.38,-.1),(-1,2.22,.25),(1,2.3,0)): # legs, trailing
        tube([(x,s*.22,-.12),(x+.10+d*.3,s*.33,-.27),(x+.26+d*.4,s*.35,-.33),(x+.36+d*.4,s*.35,-.30)],[.085,.06,.045,.05],S,12)
        for k in range(4): tube([(x+.36+d*.4,s*.35,-.30),(x+.47+d*.4,s*(.31+.035*k),-.31+.012*k)],[.02,.005],S,6)
    bpy.context.view_layer.update()
    for o in list(bpy.context.scene.objects):
        if o.type in('MESH','CURVE'): o.matrix_world=Matrix.Translation(P(62,60))@Matrix.Rotation(.14,4,'X')@o.matrix_world
    go('n_'+what)

if what=='fisher': # 60x110 px cell; feet at y=96, figure ~56px tall as shipped
    W,H=90,110; reset(W,H,dist=8,samples=96,scale=3,alpha=True); world((.6,.75,.85),.6); sun((-.5,.7,-.8),3.6,(1,.9,.72),4)
    fig('fisher',P(40,98),1.25,.305*1.05)
    go('n_fisher')
