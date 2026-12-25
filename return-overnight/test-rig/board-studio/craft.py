from lib import *; import lib
from mathutils import noise as N
what=sys.argv[1]; random.seed(5)
W,H=880,560; TOP,BOT,TW,BW=28,492,660,500; RH=(BOT-TOP)/6
wid=lambda y:TW+(BW-TW)*(y-TOP)/(BOT-TOP); sx=lambda y,k:440-wid(y)/2+(k+.5)*wid(y)/7
reset(W,H,dist=12,samples=72,scale=1.5,exposure=1.0); world((.45,.38,.30),.35)
area((-1.5,-5,2.5),(4.4,0,-2.8),420,1.6,(1,.80,.52)); area((11,-5,-1),(5,0,-3),70,3,(.6,.7,1)); area((4.4,-8,-3),(4.4,0,-3),60,5,(1,.85,.65))
# table of planks, standing as the board
for i,y in enumerate(range(-20,600,70)): box(-60,y,940,y+68.6,.62,.8,wood(0x3b2210,0x8a5c30,'x',.9,.6),.02)
# a basket seen from its long side, bowed toward us: depth profile
dep=lambda x,y: .42*((x-440)/(wid(y)/2))**2-.12
rd=[M(0xa8ae5a,.6,spec=.5,sheen=.2),M(0xc2ae68,.6,spec=.5,sheen=.2)]
for m,(a,b,c) in zip(rd,((0x5f6a28,0xa0a850,0xc4c57a),(0x8a7434,0xc0aa62,0xdccb92))):
    m.uv(); n=m.noise(1,6,.65,m.map((5,42,1))); f=m.noise(1,4,.6,m.map((60,130,1))); m.col(m.mix(m.ramp(n,[(.28,a),(.5,b),(.72,c)]),m.ramp(f,[(.35,.55),(.6,1.0)]),.6,'MULTIPLY')); m.bump(n,.5,.03); m.bump(f,.4,.01)
sm=M(0x9a7038,.6); sm.uv(); n=sm.noise(1,6,.6,sm.map((3,30,1))); sm.col(sm.ramp(n,[(.3,0x5c3b17),(.55,0xa67a3e),(.75,0xc79c5a)])); sm.bump(n,.6,.03)
def strip(cs,h,mat,rnd=.16,n=10): # cs: centre points; band with a flattened-round section, h half height vector scaled
    vs=[];uv=[];fs=[]; 
    for i,(p,hv) in enumerate(cs):
        for j in range(n+1):
            t=-1+2*j/n; q=Vector(p)+Vector(hv)*t; q.y-=rnd*math.sqrt(max(0,1-t*t)); vs.append(q); uv.append((i/len(cs)*4,j/n))
    for i in range(len(cs)-1):
        for j in range(n): k=i*(n+1)+j; fs.append((k,k+1,k+n+2,k+n+1))
    return mesh('st',vs,fs,mat,uv=uv)
bk=M(0x2a1a0a,.95).m
# dark inside
vs=[];fs=[]
for j in range(13):
    y=TOP+(BOT-TOP)*j/12
    for i in range(25): x=440+(i/12-1)*wid(y)/2*.985; vs.append(P(x,y,dep(x,y)+.16))
for j in range(12):
    for i in range(24): k=j*25+i; fs.append((k,k+25,k+26,k+1))
mesh('bk',vs,fs,bk)
wove=what!='bare'
for k in range(7):
    cs=[]
    for j in range(61):
        y=TOP-6+(BOT-TOP+12)*j/60; x=sx(y,k); w=wid(y)/7*.22; r=(y-TOP)/RH; o=0
        if wove: o=.075*math.cos(math.pi*r+0)*(1 if (k)%2==0 else -1)*0
        cs.append((P(x,y,dep(x,y)+.03),(w/100,0,0)))
    strip(cs,0,sm.m,.10)
if wove:
    for r in range(6):
        y=TOP+(r+.5)*RH; hw=wid(y)/2-3; cs=[]
        for i in range(141):
            x=440+(i/70-1)*hw; ph=(x-(440-wid(y)/2))/(wid(y)/7)-.5  # stake index
            # over at (r+k) even
            s=math.cos(math.pi*ph)*(1 if r%2==0 else -1); s=math.copysign(abs(s)**.6,s); d=dep(x,y)+.04-(.17 if s>0 else .20)*s
            cs.append((P(x,y+1.2*math.sin(i*.31+r),d),(0,0,(RH/2-3.2)/100*(1+.03*math.sin(i*.21+r*2)))))
        strip(cs,0,rd[r%2].m,.09)
# rim: a bound reed roll
for q in range(3): 
    pts=[P(440+(i/40-1)*(wid(TOP)/2+8),TOP-7+5*q,dep(440+(i/40-1)*wid(TOP)/2,TOP)-.13+.05*abs(q-1)) for i in range(81)]; tube(pts,.055,rd[1].m,8)
for i in range(46): x=440+(i/22.5-1)*(wid(TOP)/2+4); d=dep(x,TOP)-.12; tube([P(x+4*math.sin(a),TOP-1+11*math.cos(a),d-.09*math.sin(a)-.02) for a in [j*math.pi/6 for j in range(0,7)]],.018,sm.m,5)
for x0,s in((440-wid(BOT)/2,1),):
    pts=[P(440+(i/40-1)*(wid(BOT)/2+4),BOT+4,dep(440+(i/40-1)*wid(BOT)/2,BOT)-.08) for i in range(81)]; tube(pts,.06,sm.m,8)
# loose reeds & twine & a pitch pot on the table's ends
for s,x0 in((-1,46),(1,838)):
    for i in range(9): x=x0+random.uniform(-34,34); a=random.uniform(-14,14); tube(bez(P(x-a,random.uniform(40,80),.56),P(x,200,.52-.02*i),P(x+a*.4,360,.55),P(x+a,random.uniform(455,520),.55),14),random.uniform(.035,.06),rd[i%2].m,8)
if what=='sealed':
    for m in (rd[0],rd[1],sm):
        f=m.ramp(m.noise(1,4,.6,m.map((3,6,1))),[(.2,0x0b0704),(.75,0x2a1a0e)]); m.col(f); m.b.inputs['Roughness'].default_value=.22; m.b.inputs['Coat Weight'].default_value=.6
go('c_'+what)
