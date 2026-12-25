from lib import *; import lib
from mathutils import noise as N
random.seed(3)
what=sys.argv[1]
def hor(py,H,W):
    c=bpy.context.scene.camera; c.location.z=-py/100; c.data.shift_y=(py-H/2)/W
def clouds(stops,cl=(1,.9,.75),amt=.8,sc=1.4,lo=.50,hi=.72,st=1.0,sunp=None,sunc=(1,.8,.45),sunst=3,squash=2.6,sk=(260,14,.55)):
    t=bpy.context.scene.world.node_tree; m=M.__new__(M); m.t=t; tc=t.nodes.new('ShaderNodeTexCoord'); m.src=tc.outputs['Generated']; sp=m.n('ShaderNodeSeparateXYZ'); m.l(m.src,sp.inputs[0]); z=sp.outputs[2]
    c=m.ramp(m.math('MULTIPLY',z,1.6),stops); v=m.map((1,1,squash)); n=m.noise(sc,9,.62,v,.35); f=m.ramp(n,[(lo,0.0),(hi,1.0)]); n2=m.noise(sc*1.02,9,.62,m.map((1,1,squash),loc=(.0,.0,.10)),.35); lite=m.ramp(m.math('SUBTRACT',n,n2),[(.0,.35),(.10,1.0)])
    cc=m.mix(cl,lite,.75,'MULTIPLY'); hz=m.ramp(z,[(.0,.25),(.10,1.0)]); c=m.mix(c,cc,m.math('MULTIPLY',m.math('MULTIPLY',f,amt),hz))
    if sunp:
        d=Vector(sunp).normalized(); dp=m.n('ShaderNodeVectorMath',operation='DOT_PRODUCT'); m.l(m.src,dp.inputs[0]); dp.inputs[1].default_value=d; g=m.math('POWER',m.math('MAXIMUM',dp.outputs['Value'],0),sk[0]); g2=m.math('POWER',m.math('MAXIMUM',dp.outputs['Value'],0),sk[1]); c=m.mix(c,sunc,m.math('MULTIPLY',g2,sk[2]),'SCREEN'); c=m.mix(c,(3,2.4,1.5),g,'ADD')
    b=t.nodes['Background']; t.links.new(c,b.inputs[0]); b.inputs[1].default_value=st
def fbm(x,y,o=6,s=0): return N.fractal((x,y,s),1.0,2.05,o)
def ridge(x,y,s=0): return N.ridged_multi_fractal((x,y,s),1.0,2.1,7,1.0,2.0)
def earth(a,b,c,rough=.95,sc=1.0,dots=True):
    m=M(b,rough,spec=.2); n=m.noise(.45*sc,8,.65); f=m.noise(5*sc,8,.7); m.col(m.mix(m.ramp(n,[(.3,a),(.5,b),(.7,c)]),m.ramp(f,[(.3,.6),(.65,1.0)]),.6,'MULTIPLY')); m.bump(m.noise(2.2*sc,8,.7),.8,.12); m.bump(f,.6,.04); return m.m
def rock(a,b,c,sc=1.0):
    m=M(b,.9,spec=.3); st=m.noise(1.2*sc,8,.65,m.map((.35,.35,3.2)),.6); m.col(m.mix(m.ramp(st,[(.3,a),(.5,b),(.68,c)]),m.ramp(m.noise(5*sc,8,.7),[(.3,.5),(.6,1.0)]),.7,'MULTIPLY')); m.bump(st,.9,.18/sc); m.bump(m.noise(6*sc,8,.7),.7,.06/sc); return m.m
def stones(n,xr,yr,z,mat,r=(.03,.12),seed=1):
    random.seed(seed); base=[]
    for i in range(6):
        o=ball((0,-900,0),1,mat,16); 
        for v in o.data.vertices: v.co*=1+.35*N.noise(v.co*1.3+Vector((i*7,0,0)))
        base.append(o.data); 
    for i in range(n):
        x=random.uniform(*xr); y=yr[0]+(yr[1]-yr[0])*random.random()**1.6; q=random.uniform(*r)*(2.2 if random.random()<.06 else 1); o=link(bpy.data.objects.new('s',random.choice(base))); o.location=(x,y,z(x,y)+q*.12); o.scale=(q*random.uniform(1,1.5),q,q*.62); o.rotation_euler=(0,0,random.random()*6)
def tufts(n,xr,yr,z,mat,h=.18,seed=2):
    random.seed(seed); T=[]
    for q in range(5):
        vs=[];fs=[]
        for b in range(34):
            a=random.random()*6.28; l=random.uniform(.5,1); lean=random.uniform(.15,.7); w=.035; d=Vector((math.cos(a),math.sin(a),0)); s=Vector((-math.sin(a),math.cos(a),0)); o=d*random.uniform(0,.18); k=len(vs)
            for t in(0,.5,1): p=o+d*lean*t*t*l+Vector((0,0,l*t*(1-.15*t))); vs+=[p-s*w*(1-t*.95),p+s*w*(1-t*.95)]
            fs+=[(k,k+1,k+3,k+2),(k+2,k+3,k+5,k+4)]
        o=mesh('t',vs,fs,mat); o.location=(0,-900,0); T.append(o.data)
    for i in range(n):
        x=random.uniform(*xr); y=yr[0]+(yr[1]-yr[0])*random.random()**1.5; o=link(bpy.data.objects.new('t',random.choice(T))); o.location=(x,y,z(x,y)-.01); k=h*random.uniform(.6,1.3); o.scale=(k,k,k*random.uniform(.7,1.1)); o.rotation_euler=(0,0,random.random()*6)
if what=='battle':
    W,H=880,560; reset(W,H,dist=13,samples=72,scale=1.3,exposure=.1); hor(352,H,W)
    clouds([(.0,0xe9c594),(.12,0xc9b8a4),(.4,0x7f9cc0),(1.,0x4a74a8)],st=1.0,amt=.75); sun((-.55,.75,-.62),4.2,(1,.86,.62),1.5); lib.FOG=(0xd9c4a4,30,260)
    G=-5.72; g=lambda x,y:G+.10*fbm(x*.25,y*.25,5)*min(1,(y+3)/6+.4)+max(0,y-30)*.018
    e=earth(0x7a5632,0xa98254,0xc8a673); grid(-9,18,-3.2,24,220,220,g,e); grid(-70,80,23,120,120,80,g,e)
    rk=rock(0x5a4028,0x94704a,0xbd9a6c,.35); grid(-120,130,60,150,340,120,lambda x,y:G-1+ (max(0,ridge(x*.03,y*.035,3)-.75)*7+max(0,fbm(x*.03,y*.03,6,5))*4)*min(1,(y-60)/60),rk)
    # Moses' hill, near left: crest under x 58..170 at y=352
    hr=rock(0x4e3822,0x8a6a48,0xb8946a,.9)
    def hill(x,y):
        px=x*100; top=(px-58)/(170-58); e=max(0,1-((px-114)/175)**4); f=e*math.exp(-((y-.4)/1.35)**4); w=.85+.30*fbm(x*1.1,y*1.1,6,2); return G+(5.72-3.50)*min(1.0,f*w*1.25)**.8+.05*fbm(x*4,y*4,5,8)
    grid(-1.6,3.6,-1.6,3.0,170,150,hill,hr); 
    stones(260,(-4,13),(-2.2,12),g,rk,(.02,.075)); tm=M(0x8f8a4c,.9,sss=.1); tufts(150,(-4,14),(-1.6,14),g,tm.m,.17)
    go('l_battle')
if what=='arms':
    W,H=880,560; reset(W,H,dist=13,samples=72,scale=1.3,exposure=.1); hor(330,H,W)
    clouds([(.0,0xf0b870),(.10,0xe0a878),(.35,0x8a8cb0),(1.,0x3d5a88)],st=1.0,amt=.8,sunp=(-.42,1,.13)); sun((.45,.9,-.55),1.6,(1,.80,.58),3); sun((-.6,.6,-.7),1.7,(1,.85,.65),4); lib.FOG=(0xdcb08a,36,330)
    G=-9.5; g=lambda x,y:G+.35*fbm(x*.12,y*.12,5)+max(0,y-60)*.02; e=earth(0x7a5632,0xa98254,0xc8a673,sc=.5); grid(-60,70,6,170,200,200,g,e)
    rk=rock(0x4e3a30,0x8a6850,0xb89476,.3); grid(-150,160,80,190,340,120,lambda x,y:G-1+(max(0,ridge(x*.024,y*.03,7)-.75)*10+max(0,fbm(x*.025,y*.025,6,5))*5)*min(1,(y-80)/80),rk)
    hr=rock(0x4e3822,0x90704c,0xc09a6e,.8); top=lambda x,y:-4.72-.35*abs((x-4.4)/5)**3+.16*fbm(x*.7,y*.7,6,3)-max(0,y-1.2)**2*.35; grid(-3,12,-2.6,5,260,130,top,hr); stones(90,(-1,10),(-1.6,1.6),top,hr,(.03,.12)); tm=M(0x8f8a4c,.9); tufts(46,(-1,10),(-1.2,1.4),top,tm.m,.2)
    # the hosts below: two dark throngs
    random.seed(4); a=M(0x4a5f70,.9).m;b=M(0x6a3a2a,.9).m
    for s,mt in((-1,a),(1,b)):
        me=ball((0,-900,0),(.10,.10,.26),mt,8).data
        for i in range(800): o=link(bpy.data.objects.new('h',me)); x=4.4+s*(1.2+abs(random.gauss(0,6))); y=random.uniform(30,66); o.location=(x,y,g(x,y)+.2)
    go('l_arms')
if what=='look':
    W,H=1760,520; reset(W,H,dist=22,samples=72,scale=1.0,exposure=.15); hor(372,H,W)
    clouds([(.0,0xf3dcb4),(.10,0xd8d6cc),(.35,0x93b7d4),(1.,0x4f86b8)],(1,.97,.9),st=1.0,amt=.9,sc=2.0,sunp=(.30,1,.26),sunst=2); sun((-.5,.75,-.6),4.0,(1,.9,.72),1.5); lib.FOG=(0xc9d6da,60,460)
    S=-5.05  # water level: shore line lands near y~395
    w=M(0x3f6f86,.08,spec=.6); w.bump(w.noise(.8,5,.6,w.map((1,.35,1))),.35,.25); w.bump(w.noise(4,3,.5,w.map((1,.4,1))),.3,.05); mesh('wt',[(-400,-12,S),(420,-12,S),(420,400,S),(-400,400,S)],[(0,1,2,3)],w.m)
    D=60 # landmarks' depth; px->world factor
    f=(22+D)/22; X=lambda px:8.8+(px-880)/100*f; Z=lambda py:-3.72-(py-372)/100*f
    gr=M(0x7d7a48,.95); gz=gr.n('ShaderNodeNewGeometry'); nz=gr.n('ShaderNodeSeparateXYZ'); gr.l(gz.outputs['Normal'],nz.inputs[0]); gr.col(gr.mix(gr.ramp(gr.noise(.25,8,.7),[(.35,0x6e5a3a),(.6,0x9c8258)]),gr.ramp(gr.noise(.6,8,.7),[(.3,0x4d5e2a),(.7,0x86904a)]),gr.ramp(nz.outputs[2],[(.72,.0),(.88,1.0)]))); gr.bump(gr.noise(.9,8,.7),.9,.5)
    bare=rock(0x55493c,0x8c7c68,0xbcab90,.16); val=earth(0x9a7e50,0xc0a470,0xdcc392,sc=.3)
    # low shore all along, far ranges
    def shore(x,y): px=880+(x-8.8)/f*100; b=fbm(x*.05,y*.05,6,1); gate=min(1,abs(px-500)/150)*min(1,abs(px-880)/110)*min(1,abs(px-1262)/190); return S-.5+max(0,1.4+b*1.8)*min(1,(y-52)/6)*(.35+.65*gate)
    grid(-55,72,50,110,320,90,shore,gr.m)
    grid(-170,190,170,300,420,120,lambda x,y:S-2+(max(0,ridge(x*.012,y*.016,11)-.45)*26+max(0,fbm(x*.012,y*.014,6,2))*14)*min(1,(y-170)/45),rock(0x55606a,0x7f8a92,0xa9b0b2,.08))
    # 1 the bare ridge: peak (500,206), base 408..598
    def peak(cx,top,hw,seed,sharp=1.25,dd=9):
        xc=X(cx); hh=Z(top)-S; R=hw/100*f
        def h(x,y): r=math.hypot((x-xc)/R,(y-D)/dd); n=1.0*fbm(x*.22,y*.22,7,seed)+.75*(ridge(x*.2,y*.2,seed)-.95); return S-.8+(hh+.8)*max(0,(1-min(1,r)**1.0))**(1/sharp if r<.12 else 1.0)*(1+.30*n)+ (0 if r<.9 else -4*(r-.9)/.1)
        return h,xc,R
    h,xc,R=peak(503,196,125,3); grid(xc-R,xc+R,D-9,D+9,190,150,h,bare); h,xc,R=peak(455,300,80,9); grid(xc-R,xc+R,D-10,D+8,120,120,h,bare); h,xc,R=peak(556,318,75,19); grid(xc-R,xc+R,D-10,D+8,120,120,h,bare)
    # 3 two green hills with the dry valley between (1223..1311 base, notch 1253..1275)
    for cx,top,hw,sd in((1178,262,118,5),(1356,256,118,6)):
        h,xc,R=peak(cx,top,hw,sd,1.0,11); grid(xc-R,xc+R,D-11,D+11,170,150,h,gr.m)
    xv=X(1266); grid(xv-3.4,xv+3.4,D-11,D+10,90,90,lambda x,y:S+.10+max(0,(y-D+10)*.27)+.14*fbm(x*.6,y*.6,5)+.16*abs(x-xv-.5*math.sin(y*.5))**1.3-max(0,abs(x-xv)-2.2)*3-max(0,D-9.6-y)*1.2,val); 
    wm=M(0xbfe0ee,.05,spec=1); 
    pts=[(xv+.5*math.sin(y*.5),y,S+.17+max(0,(y-D+10)*.27)) for y in [D-10+i*.9 for i in range(20)]]; tube(pts,[.16*(1-i/24) for i in range(20)],wm.m,6)
    # 2 the living growth: an islet of trees at 880, canopy 320..370
    xi=X(880); grid(xi-3.6,xi+3.6,D-6,D+2,80,70,lambda x,y:S-.5+1.35*max(0,1-((x-xi)/3.4)**2-((y-D+2)/3.6)**2)**.6*(1+.2*fbm(x,y,5)),gr.m)
    bk=wood(0x3a2a18,0x6e5232,'z',1.5,.9); lf=M(0x5f7d33,.7,sss=.15); lf.col(lf.ramp(lf.noise(.9,6),[(.3,0x32501c),(.55,0x5f8030),(.75,0x9ab84e)])); random.seed(8); lv=mesh('lv',[(-.5,0,-.25),(.5,0,-.25),(.5,0,.25),(-.5,0,.25)],[(0,1,2,3)],lf.m,False); lv.location=(0,-900,0)
    for tx,ty,tz,r in((848,346,-1,.95),(880,330,0,1.2),(914,348,-1.4,.9),(866,356,-2.2,.75),(898,360,-2.6,.75)):
        c=Vector((X(tx),D-1+tz,Z(ty))); tube(bez((c.x+random.uniform(-.2,.2),c.y,S+.2),(c.x+.2,c.y,S+1),(c.x-.2,c.y,c.z-1),c,10),[.17-.012*i for i in range(11)],bk,8)
        for i in range(1100):
            d=Vector((random.gauss(0,1),random.gauss(0,1),random.gauss(0,1))).normalized()*r*random.uniform(.55,1.02); d.z*=.72; d*=1+.28*N.noise(d*1.4+c); o=link(bpy.data.objects.new('l',lv.data)); o.location=c+d; o.scale=(.20,.20,.20); o.rotation_euler=(random.random()*6,random.random()*6,random.random()*6)
    rd=M(0x6f8a3c,.8); tufts(60,(-40,60),(49,51),lambda x,y:S,rd.m,1.0); stones(110,(-45,65),(48,55),lambda x,y:S-.02,bare,(.15,.6))
    go('l_look')

def night(sun_=True):
    clouds([(.0,0xd98a4c),(.07,0xb0664e),(.20,0x6a4a68),(.45,0x2c3560),(1.,0x141a38)],(1,.62,.45),st=1.0,amt=.75,sunp=(.19,1,.075) if sun_ else None,sunc=(1,.6,.3),sunst=2,sk=(3200,90,.5))
if what=='rsky':
    W,H=880,330; reset(W,H,dist=13,samples=64,scale=1.35,exposure=.1); hor(318,H,W); night(); lib.FOG=(0xb06a50,60,420)
    G=-4.2; g=lambda x,y:G+max(0,y-60)*.02; grid(-200,220,12,120,80,60,g,earth(0x5a3a28,0x7a5236,0x9a6c48)); sun((-.3,-1,-.25),2.0,(1,.6,.35),3)
    grid(-190,200,90,260,340,120,lambda x,y:G-1+(max(0,ridge(x*.022,y*.03,9)-.7)*13+max(0,fbm(x*.022,y*.022,6,5))*8)*min(1,(y-90)/60),rock(0x3a2a38,0x5e4450,0x86626a,.3)); go('l_rsky')
if what=='rridge': # nearer ridge strip 1800x90, wraps
    W,H=1800,90; reset(W,H,dist=40,samples=48,scale=1.0,alpha=True,exposure=.1); world((.45,.3,.4),.7); sun((-.3,.9,-.35),2.6,(1,.74,.56),3)
    th=lambda x:(math.cos(x/18*2*math.pi),math.sin(x/18*2*math.pi))
    def h(x,y): c,s2=th(x); return -.95+max(0,.36+.42*N.fractal((c*1.9,s2*1.9,y*.35),1,2.1,7)+.25*(N.ridged_multi_fractal((c*2.4,s2*2.4,y*.4),1,2.1,6,1,2)-.9))*max(0,1-((y-3)/3)**2)*1.25
    grid(-1,19,0,6,900,60,h,rock(0x32262c,0x554048,0x7c5c58,1.2)); go('l_rridge')
if what=='rground': # 1800x290 ground, wraps by cross-fade
    W,H=2100,290; reset(W,H,dist=30,samples=48,scale=1.0,exposure=.15); hor(-150,H,W); world((.5,.36,.42),.7); sun((-.4,.55,-.42),3.4,(1,.68,.42),3)
    g=lambda x,y:-3.0+.09*fbm(x*.3,y*.3,6); e=earth(0x6a4a2e,0x94704a,0xb48c5e); grid(-45,66,-4.5,70,420,330,g,e); rk=rock(0x4e3826,0x7e6046,0xa8866a,1.2); stones(900,(-8,30),(-1.6,50),g,rk,(.02,.10)); tufts(260,(-8,30),(-1.4,50),g,M(0x8a7c44,.9).m,.22); go('l_rground')
if what=='rsea': # distant water 520x64, horizon at the top, shore at the left edge
    W,H=520,64; reset(W,H,dist=20,samples=48,scale=2,alpha=True,exposure=.35); hor(1,H,W); night(False)
    lib.FOG=None; w=M(0x1f5a72,.5,spec=.22); w.bump(w.noise(1.6,5,.6,w.map((1,.45,1))),.8,.25); w.col(w.mix(0x1c5670,0x4f9ab0,w.noise(.5,4))); sun((-.5,.9,-.35),3,(1,.72,.45),3)
    grid(-60,70,-4,160,2,2,lambda x,y:-.75,w.m); go('l_rsea')
