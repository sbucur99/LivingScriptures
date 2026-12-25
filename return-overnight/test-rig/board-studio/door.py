from lib import *; import lib
from mathutils import noise as N
what=sys.argv[1]; random.seed(7)
if what in('plate','blood'):
    W,H=880,600; reset(W,H,dist=13,samples=96,scale=1.35,exposure=.75); world((.10,.14,.30),.55)
    sun((.5,.55,-.8),.55,(.55,.68,1.0),6)
    # mudbrick wall
    bm=M(0x8a6538,.97,spec=.12); oi=bm.n('ShaderNodeObjectInfo'); vc=bm.vcol(); c=bm.mix(bm.ramp(bm.noise(3.2,7,.65),[(.28,0x5a3d1f),(.5,0x90693c),(.72,0xb08a55)]),vc,.75,'MULTIPLY'); 
    st=bm.ramp(bm.noise(1,3,.5,bm.map((7,30,46),(0,.5,.4))),[(.63,0x000000),(.68,0xffffff)]); c=bm.mix(c,0xd8b878,bm.math('MULTIPLY',st,.55)); bm.col(c); bm.bump(bm.noise(9,8,.7),.9,.05); bm.bump(st,.5,.02)
    vs=[];fs=[];cs=[]
    def brick(x0,y0,x1,y1,d):
        n=7;m=4;b=len(vs); t=random.uniform(.62,1.0); tint=(t,t*random.uniform(.93,1.0),t*random.uniform(.85,1.0)); s=random.random()*50
        for j in range(m+1):
            for i in range(n+1):
                u,v=i/n,j/m; e=min(u*(x1-x0),(1-u)*(x1-x0),v*(y1-y0),(1-v)*(y1-y0)); x=x0+u*(x1-x0);y=y0+v*(y1-y0); r=min(1,e/6); 
                vs.append((x/100+.012*N.noise((x*.1,y*.1,s)),d-.085*r**.5-.03*N.noise((x*.05,y*.08,s)),-y/100+.012*N.noise((x*.1,y*.1,s+9)))); cs.append(tint)
        for j in range(m):
            for i in range(n): k=b+j*(n+1)+i; fs.append((k,k+n+1,k+n+2,k+1))
    for r in range(-1,18):
        y=r*34
        for i in range(-1,12):
            x=i*80+(40 if r%2 else 0); a,b=x+2.5,x+77.5
            if y+34>96 and y<570:
                if a<330 and b>330: b=331
                elif a<550 and b>550: a=549
                elif a>=330 and b<=550: continue
            brick(a,y+2.5,b,y+31.5,0)
    mesh('w',vs,fs,bm.m,col=cs); mo=M(0x4a3218,1); mo.bump(mo.noise(12,6),.7,.03); mesh('mo',[P(-60,-40,.02),P(330,-40,.02),P(330,640,.02),P(-60,640,.02),P(550,-40,.02),P(940,-40,.02),P(940,640,.02),P(550,640,.02),P(330,96,.02),P(550,96,.02)],[(0,1,2,3),(4,5,6,7),(1,4,9,8)],mo.m)
    # reveals of the thick wall, room behind
    rv=M(0x6e4f2c,.95); rv.bump(rv.noise(8,6),.8,.04); box(326,96,336,570,.0,1.0,rv.m,0); box(544,96,554,570,0,1.0,rv.m,0); box(326,90,554,100,0,1.0,rv.m,0)
    rm=M(0x9a6c3a,.95); rm.bump(rm.noise(4,6),.8,.05); box(250,60,640,600,3.2,3.3,rm.m,0); box(250,60,262,600,1,3.2,rm.m,0); box(620,60,632,600,1,3.2,rm.m,0); box(250,566,640,590,.9,3.3,rm.m,0); box(250,50,640,62,1,3.3,rm.m,0)
    # timber frame, hewn
    wd=lambda ax:wood(0x4a2d14,0xa06c3a,ax,1.5,.7)
    def timber(x0,y0,x1,y1,ax):
        o=box(x0,y0,x1,y1,-.20,.12,WM[ax],.035,3); bpy.context.view_layer.objects.active=o; s=o.modifiers.new('s','SUBSURF'); s.levels=s.render_levels=5; s.subdivision_type='SIMPLE'; t=bpy.data.textures.new('t','CLOUDS'); t.noise_scale=.45; d=o.modifiers.new('d','DISPLACE'); d.texture=t; d.strength=.035; d.texture_coords='GLOBAL'; return o
    WM={'z':wd('z'),'x':wd('x')}
    if what=='blood':
        for ax,mt in WM.items():
            t=mt.node_tree; b=t.nodes['Principled BSDF']; m=M.__new__(M); m.m=mt; m.t=t; m.b=b; m.h=None; m.tc=t.nodes.new('ShaderNodeTexCoord'); m.src=m.tc.outputs['Object']
            f=m.ramp(m.noise(1,5,.6,m.map((14,14,1.3) if ax=='z' else (1.3,14,9))),[(.05,.80),(.30,1.0)]); old=b.inputs['Base Color'].links[0].from_socket; m.col(m.mix(old,m.ramp(m.noise(5,4),[(.3,0x3c0503),(.7,0x7a0f0a)]),f)); m.rgh(m.ramp(f,[(.3,.65),(.8,.16)])); b.inputs['Coat Weight'].default_value=.5
    timber(340,152,396,567,'z'); timber(484,152,540,567,'z'); timber(330,99,550,156,'x')
    for x,y in((352,128),(528,128)): # pegs
        o=lathe([(0,.03),(.05,.03),(.06,0)],WM['x'],16,(x/100,-.21,-y/100)); rot(o,math.pi/2)
    # leaf, ajar into the room
    lf=wood(0x3a2411,0x7c5229,'z',1.4,.7); piv=link(bpy.data.objects.new('p',None)); piv.location=(3.98,.14,0)
    for i in range(5): o=box(i*17,160,i*17+16.2,564,0,.07,lf,.012); o.parent=piv
    for y in(200,360,520): o=box(0,y,84,y+16,-.05,.0,lf,.012); o.parent=piv
    piv.rotation_euler=(0,0,.95)
    # lamplight from inside + lamp outside right
    point((4.6,1.9,-2.2),120,(1,.56,.22),.18); point((4.75,1.0,-3.6),32,(1,.5,.18),.15); area((4.4,-4.2,-1.0),(4.4,0,-3.4),75,1.6,(1,.62,.30)); area((1.2,-2.8,-2.6),(1.5,0,-4.6),26,1.0,(1,.6,.3))
    # floor
    fm=M(0x7a5a38,.95); fm.col(fm.ramp(fm.noise(2.2,7),[(.3,0x4e371f),(.7,0x96744a)])); fm.bump(fm.noise(7,8),.7,.05); grid(-1,10,-5,.4,90,50,lambda x,y:-5.69+.03*N.noise((x*2,y*2,0)),fm.m)
    sm=M(0x7a6850,.9); sm.bump(sm.noise(6,6),.7,.04); box(326,564,554,580,-.5,.4,sm.m,.03)
    for i in range(16): 
        x=random.choice([random.uniform(-.2,3),random.uniform(5.8,9)]); o=ball((x,random.uniform(-1.2,-.1),-5.68),(random.uniform(.04,.1),.06,.04),sm.m,12)
    # stand and basin
    sw=wood(0x3a2411,0x74502c,'z',1.6)
    for a in(.6,2.7,4.2,5.4): tube([(1.5+.38*math.cos(a),-.62+.30*math.sin(a),-5.68),(1.5+.20*math.cos(a),-.62+.18*math.sin(a),-4.86)],.05,sw)
    tube([(1.5+.30*math.cos(a/16*math.pi),-.62+.26*math.sin(a/16*math.pi),-5.35) for a in range(32)],.025,sw,cyc=True)
    cl=clay(0x9a6a44,0x5a3418); o=lathe([(.05,-4.95),(.28,-4.93),(.50,-4.80),(.64,-4.64),(.67,-4.60),(.64,-4.58),(.60,-4.62),(.45,-4.76),(.2,-4.84),(0.001,-4.85)],cl,64,(1.5,-.62,0)); 
    bl=M(0x5a0a06,.06,spec=.7,coat=1); bl.bump(bl.noise(6,2),.15,.02); bo=lathe([(0.001,-4.66),(.57,-4.66)],bl.m,64,(1.5,-.62,0))
    piv2=link(bpy.data.objects.new('pb',None)); piv2.location=(1.5,-.62,-4.64); bpy.context.view_layer.update()
    for q in (o,bo): q.parent=piv2; q.matrix_parent_inverse=piv2.matrix_world.inverted()
    piv2.rotation_euler=(.26,0,0)
    # tilt basin view: camera is level, so lean it forward a touch
    # a hanging oil lamp by the door
    lm=clay(0xa87040,0x5c3518); lathe([(.02,-.10),(.13,-.08),(.19,.0),(.15,.06),(.05,.075)],lm,32,(6.35,-.35,-2.2)); fl=M(0xffa040).emit(0xffb050,18); o=ball((6.2,-.42,-2.03),(.028,.028,.075),fl.m,16)
    for a in(0,2.1,4.2): tube([(6.35+.17*math.cos(a),-.35+.17*math.sin(a),-2.17),(6.35,-.30,-1.45)],.007,M(0x5a4428,.8).m,4)
    tube([(6.35,.02,-1.40),(6.35,-.32,-1.43)],.02,WM['x']); point((6.2,-.5,-1.98),9,(1,.58,.22),.05)
    go('d_'+what)
if what in('hyssop0','hyssop1'):
    W,H=110,130; reset(W,H,dist=8,samples=64,scale=2,alpha=True,exposure=.3); world((.5,.45,.4),.6); sun((.4,.8,-.8),2.6,(1,.8,.55),8)
    wet=what[-1]=='1'; c=P(60,52); st=M(0x7a6a35,.8).m; lf=M(0x5d7d33,.6,sss=.2); lf.col(lf.ramp(lf.noise(6,3),[(.3,0x41602a),(.7,0x8aa84e)])); rl=M(0x6d0d08,.12,coat=1).m
    for i in range(15):
        a=random.uniform(-.55,.55); L=random.uniform(.26,.42); e=c+Vector((math.sin(a)*L,random.uniform(-.1,.1),math.cos(a)*L)); q=bez(c+Vector((-.30,0,-.42)),c+Vector((-.02,0,-.04)),c.lerp(e,.5)+Vector((0,0,.03)),e,10); tube(q,.0095,st,6)
        for k in range(4,11):
            p=q[k]
            for s in(-1,1):
                l=.055*random.uniform(.8,1.25); an=a+s*1.0; t=p+Vector((math.sin(an)*l,random.uniform(-.03,.0),math.cos(an)*l)); o=ball((p+t)/2,(.014,.006,l*.62),rl if wet and k>6 else lf.m,10); rot(o,0,an,0)
        if i%3==0: ball(e,.022,M(0x8d7fc0,.7).m if not wet else rl,8)
    tw=M(0xc9a86a,.9).m
    for k in range(5): 
        b=c+Vector((-.035-.016*k,0,-.055-.022*k)); d=Vector((.8,0,-.58)); tube([b+d*(.05*math.cos(t/6*math.pi))+Vector((0,.05*math.sin(t/6*math.pi),0)) for t in range(12)],.011,tw,5,cyc=True)
    if wet:
        for x,z,r in((0,.13,.032),(.06,.05,.02),(-.05,.22,.022)): ball(c+Vector((x,-.09,z)),(r,r,r*1.25),rl,16)
    go('d_'+what)
