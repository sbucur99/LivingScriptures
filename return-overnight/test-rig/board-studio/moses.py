from lib import *; import lib
what=sys.argv[1]; K=3.06
def lit(): world((.55,.62,.75),.55); sun((-.6,.75,-.75),3.6,(1,.86,.62),4); sun((.8,.3,-.2),1.2,(.6,.7,1),10)
def hand(root,i):
    o=[c for c in root.children][i]; vs=sorted((v.co for v in o.data.vertices),key=lambda v:v.length); return o
def smooth(r):
    for o in r.children: s=o.modifiers.new('s','SUBSURF'); s.levels=s.render_levels=1
def tip(root,i):
    'hand centre in world space: arm verts farthest from the shoulder'
    bpy.context.view_layer.update(); o=root.children[i]; W=[o.matrix_world@v.co for v in o.data.vertices]; sh=root.matrix_world@Vector((0,0,1.42)); W.sort(key=lambda v:-(v-sh).length); return sum(W[:25],Vector())/25
if what=='body': # 420x620: shoulders' line at (210,170)
    reset(420,620,dist=26,samples=96,scale=1.0,alpha=True,exposure=.1); lit(); r=fig('moses_noarm',P(210,170+1.40*K*100),0,K,weave=.6); smooth(r); go('m_body')
if what in('armL','armR'): # 150x280 pivot (75,230), arm straight up, 196 long
    reset(150,280,dist=26,samples=96,scale=1.0,alpha=True,exposure=.1); lit(); i=4 if what=='armL' else 5
    r=fig('moses0',P(0,0),0,K,weave=.6,skip=[q for q in range(6) if q!=i]); smooth(r); o=r.children[0]; r.rotation_euler=(0,math.pi,0); sx=.235*(-1 if i==4 else 1); r.location=P(75,230)+Vector((sx*K,0,1.40*K))
    go('m_'+what)
if what=='rod':
    reset(60,330,dist=20,samples=48,scale=1.0,alpha=True,exposure=.1); lit(); w=wood(0x4a3018,0xa87c48,'z',1.6,.6); tube([(.30+.03*math.sin(i*.7),0,-.12-3.1*i/20) for i in range(21)],[.045+.012*(1-i/20)+.004*math.sin(i*2.3) for i in range(21)],w,12); ball((.30,0,-.12),(.075,.07,.08),w,16); go('m_rod')
if what=='fight': # 24 cells of 70x70; feet at (cx, 62); 26px per metre*1.0
    reset(420,280,dist=30,samples=64,scale=2.5,alpha=True,exposure=.15); world((.6,.65,.75),.6); sun((-.5,.8,-.8),3.8,(1,.88,.66),4)
    w=wood(0x4a3018,0x9a6c3c,'x',2); br=M(0xb98a3e,.3,1).m; k=.255
    for row,n in enumerate(('isrA','isrB','amaA','amaB')):
        d=1 if row<2 else -1; sc=M(0x35586e if d>0 else 0x7a2a1c,.6); sc.bump(sc.noise(30,3),.3,.01)
        for i in range(6):
            r=fig(f'{n}{i}',P(i*70+35,row*70+62),d*1.15,k); h=tip(r,5 if d>0 else 5); l=tip(r,4)
            a=i/6*2*math.pi; dr=Vector((d*1.0,-.12,.10+.10*math.cos(a))).normalized(); tube([h-dr*.24,h+dr*.36],.0072,w,6); q=lathe([(.018,0),(.016,.012),(.0,.075)],br,10,h+dr*.36); q.rotation_euler=dr.to_track_quat('Z','Y').to_euler()
            s=ball(l+Vector((d*.03,-.03,.02)),(.022,.10,.115),sc.m,24); s.rotation_euler=(0,0,d*-.55); b=ball(l+Vector((d*.047,-.045,.02)),.022,br,12)
            if d<0: 
                hd=r.matrix_world@Vector((0,0,1.70)); c=lathe([(.044,0),(.043,.018),(.03,.04),(.0,.055)],br,20,hd)
    go('m_fight')
if what=='sup': # aaron | hur, 160x220 each, feet at 205, 48*2 px/m
    reset(320,220,dist=24,samples=64,scale=1.2,alpha=True,exposure=.1); lit(); fig('aaronUp',P(80,208),.9,.96); fig('hurUp',P(240,208),-.9,.96); go('m_sup')
