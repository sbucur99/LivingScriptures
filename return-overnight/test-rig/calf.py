# sculpts the golden calf as one smooth-blended solid, meshes it, thins it, writes base64. all original
import numpy as np, base64, sys
from skimage import measure
import fast_simplification as fs
def smin(a,b,k):
    h=np.clip(0.5+0.5*(b-a)/k,0,1); return b*(1-h)+a*h-k*h*(1-h)
def ell(P,c,r,rot=None):
    q=P-np.array(c,dtype=np.float32)
    if rot is not None: q=q@np.array(rot,dtype=np.float32)
    r=np.array(r,dtype=np.float32); k0=np.linalg.norm(q/r,axis=-1); k1=np.linalg.norm(q/(r*r),axis=-1)+1e-6; return k0*(k0-1)/k1
def cap(P,a,b,ra,rb):
    a=np.array(a,dtype=np.float32);b=np.array(b,dtype=np.float32); d=b-a; t=np.clip(((P-a)@d)/(d@d),0,1); return np.linalg.norm(P-a-t[...,None]*d,axis=-1)-(ra+(rb-ra)*t)
def chain(P,pts,k):
    d=None
    for (a,ra),(b,rb) in zip(pts[:-1],pts[1:]):
        e=cap(P,a,b,ra,rb); d=e if d is None else smin(d,e,k)
    return d
def rx(a): c,s=np.cos(a),np.sin(a); return [[1,0,0],[0,c,-s],[0,s,c]]
def rz(a): c,s=np.cos(a),np.sin(a); return [[c,-s,0],[s,c,0],[0,0,1]]
def m(a,b): return (np.array(a)@np.array(b)).tolist()
# faces -z. hooves on y=0
def body(P):
    d=ell(P,(0,0.98,-0.30),(0.285,0.355,0.42))                 # ribcage and shoulder
    d=smin(d,ell(P,(0,0.95,0.12),(0.275,0.30,0.46)),0.12)       # belly
    d=smin(d,ell(P,(0,1.02,0.47),(0.255,0.285,0.30)),0.12)      # hips
    d=smin(d,ell(P,(0,1.26,-0.36),(0.12,0.12,0.26)),0.12)       # withers
    d=smin(d,cap(P,(0,1.18,-0.2),(0,1.20,0.50),0.10,0.10),0.10) # back line
    for s in(-1,1):
        d=smin(d,ell(P,(s*0.19,0.96,-0.47),(0.12,0.27,0.17),rx(0.15)),0.07)  # shoulder blade
        d=smin(d,ell(P,(s*0.175,0.86,0.55),(0.125,0.27,0.205),rx(-0.22)),0.07) # thigh
        d=smin(d,ell(P,(s*0.12,1.20,0.42),(0.07,0.06,0.09)),0.06)            # hip bone
        d=smin(d,ell(P,(s*0.075,1.17,0.66),(0.05,0.05,0.06)),0.06)           # pin bone
    d=smin(d,ell(P,(0,0.80,-0.62),(0.17,0.20,0.14)),0.10)       # brisket
    # neck: thick, crested
    d=smin(d,chain(P,[((0,1.10,-0.52),0.25),((0,1.25,-0.74),0.195),((0,1.38,-0.90),0.155)],0.10),0.10)
    d=smin(d,cap(P,(0,1.33,-0.50),(0,1.50,-0.84),0.085,0.075),0.09)
    # dewlap
    d=smin(d,ell(P,(0,1.00,-0.80),(0.028,0.20,0.15),rx(-0.55)),0.075)
    return d
def legs(P,d):
    for s in(-1,1):
        f=0.05 if s>0 else -0.05
        x=s*0.185
        fr=chain(P,[((x,0.80,-0.47),0.115),((x*1.02,0.47,-0.47+f),0.070),((x*1.02,0.40,-0.48+f),0.066),((x*1.02,0.15,-0.47+f),0.043),((x*1.02,0.115,-0.475+f),0.052),((x*1.02,0.07,-0.50+f),0.050)],0.035)
        d=smin(d,fr,0.055)
        d=smin(d,ell(P,(x*1.02,0.435,-0.505+f),(0.052,0.058,0.040)),0.03) # knee
        h=chain(P,[((x*0.98,0.78,0.52),0.135),((x*1.0,0.56,0.50-f),0.088),((x*1.02,0.42,0.63-f),0.058),((x*1.02,0.36,0.625-f),0.050),((x*1.02,0.15,0.575-f),0.042),((x*1.02,0.115,0.57-f),0.050),((x*1.02,0.07,0.545-f),0.049)],0.04)
        d=smin(d,h,0.055)
        d=smin(d,cap(P,(x*1.02,0.44,0.665-f),(x*1.0,0.60,0.61-f),0.022,0.026),0.04) # hock tendon
        for z,q in((-0.515+f,1),(0.53-f,1)):
            for t in(-1,1): # cloven hoof
                c=(x*1.02+t*0.027,0.0,z); H=ell(P,(c[0],0.012,z-0.012),(0.031,0.085,0.072)); H=np.maximum(H,-(P[...,1]))
                d=smin(d,H,0.010)
            d=smin(d,ell(P,(x*1.02-0.02,0.115,z+0.06),(0.014,0.018,0.014)),0.012); d=smin(d,ell(P,(x*1.02+0.02,0.115,z+0.06),(0.014,0.018,0.014)),0.012)
    return d
def head(P):
    # skull long and square, set down from the poll
    A=rx(0.62)
    d=ell(P,(0,1.445,-0.985),(0.132,0.135,0.165),A)
    d=smin(d,chain(P,[((0,1.42,-1.02),0.115),((0,1.30,-1.17),0.088),((0,1.215,-1.275),0.082)],0.05),0.05)
    d=smin(d,ell(P,(0,1.205,-1.29),(0.098,0.072,0.075),A),0.035)     # muzzle pad
    d=smin(d,cap(P,(0,1.30,-0.98),(0,1.17,-1.20),0.085,0.055),0.05)   # jaw
    d=smin(d,ell(P,(0,1.545,-0.955),(0.105,0.05,0.07)),0.04)          # poll
    for s in(-1,1):
        d=smin(d,ell(P,(s*0.085,1.33,-1.03),(0.05,0.085,0.09),A),0.04) # cheek
        d=smin(d,cap(P,(s*0.055,1.515,-1.055),(s*0.118,1.475,-1.045),0.024,0.022),0.025) # brow
        d=smin(d,ell(P,(s*0.05,1.225,-1.335),(0.030,0.026,0.026)),0.016) # nostril wing
        d=-smin(-d,ell(P,(s*0.056,1.224,-1.366),(0.017,0.013,0.024),rz(s*0.5)),0.012) # nostril, soft-edged
    d=np.maximum(d,-cap(P,(-0.075,1.168,-1.30),(0.075,1.168,-1.30),0.0085,0.0085)) # mouth line
    d=np.maximum(d,-ell(P,(0,1.166,-1.27),(0.14,0.0075,0.085)))
    return d
def horns(P,d):
    for s in(-1,1):
        h=chain(P,[((s*0.075,1.555,-0.955),0.043),((s*0.165,1.60,-0.955),0.037),((s*0.235,1.675,-0.97),0.029),((s*0.248,1.755,-0.985),0.021),((s*0.222,1.815,-0.99),0.014),((s*0.196,1.850,-0.99),0.007)],0.03)
        d=smin(d,h,0.016); d=smin(d,cap(P,(s*0.085,1.552,-0.955),(s*0.108,1.565,-0.955),0.050,0.048),0.012)
        # ear: a leaf, cupped forward
        R=m(rz(s*-0.30),rx(0.25)); e=ell(P,(s*0.235,1.455,-0.925),(0.115,0.052,0.026),R); e=np.maximum(e,-ell(P,(s*0.245,1.455,-0.957),(0.088,0.034,0.022),R))
        d=smin(d,e,0.014); d=smin(d,cap(P,(s*0.10,1.475,-0.93),(s*0.17,1.468,-0.925),0.030,0.026),0.02)
    return d
def tail(P,d):
    t=chain(P,[((0,1.21,0.70),0.040),((0.01,1.16,0.800),0.030),((0.03,0.98,0.835),0.023),((0.055,0.74,0.825),0.019),((0.06,0.60,0.815),0.022)],0.03); d=smin(d,t,0.03)
    return smin(d,ell(P,(0.062,0.50,0.812),(0.036,0.115,0.036)),0.02)
def full(P):
    d=body(P); d=smin(d,head(P),0.045); d=legs(P,d); d=horns(P,d); d=tail(P,d); return np.maximum(d,-P[...,1]-0.0)
def grid(lo,hi,h):
    ax=[np.arange(lo[i],hi[i]+h,h,dtype=np.float32) for i in range(3)]; X=np.stack(np.meshgrid(*ax,indexing='ij'),-1); return X
h=float(sys.argv[1]) if len(sys.argv)>1 else 0.0125; N=int(sys.argv[2]) if len(sys.argv)>2 else 9000
lo,hi=(-0.42,-0.05,-1.46),(0.42,1.92,0.95); X=grid(lo,hi,h); D=np.empty(X.shape[:3],np.float32)
for i in range(X.shape[0]): D[i]=full(X[i])
V,F,_,_=measure.marching_cubes(D,0,spacing=(h,h,h)); V=V+np.array(lo); V=V.astype(np.float32); F=F.astype(np.int32)
# weight detail: head verts enlarged before thinning so it keeps more triangles there
w=1+2.6*np.clip((-V[:,2]-0.80)/0.25,0,1); c=np.array([0,1.4,-0.80]); W=c+(V-c)*w[:,None]
import trimesh
V2,F2=fs.simplify(W.astype(np.float32),F,target_count=N,agg=5)
# invert the warp
from scipy.spatial import cKDTree
t=cKDTree(W); _,ix=t.query(V2,k=4); 
ww=w[ix].mean(1); V3=c+(V2-c)/ww[:,None]
# project to the true surface and take true normals
def nrm(P):
    e=0.003; g=np.stack([full(P+np.eye(3,dtype=np.float32)[k]*e)-full(P-np.eye(3,dtype=np.float32)[k]*e) for k in range(3)],-1); return g/(np.linalg.norm(g,axis=1,keepdims=True)+1e-9)
V3=V3.astype(np.float32)
for _ in range(3): n=nrm(V3); V3=(V3-n*np.clip(full(V3),-0.02,0.02)[:,None]*0.9).astype(np.float32)
n=nrm(V3); f0=V3[:,1]<0.004; n[f0]=[0,-1,0]
a,b,cc=V3[F2[:,0]],V3[F2[:,1]],V3[F2[:,2]]; fn=np.cross(b-a,cc-a); 
if (fn*n[F2[:,0]]).sum()<0: F2=F2[:,::-1]
# hollows: how buried each point is, for tarnish in the creases
ao=np.zeros(len(V3),np.float32)
for r in(0.02,0.045,0.09): ao+=np.clip((r-full((V3+n*r).astype(np.float32)))/r,0,1)/3
# eyes: a smooth almond ball in a raised lid, set flush on the skull, finer than the body mesh
def add(PP,NN,FF,A):
    global V3,n,F2,ao
    k=len(V3); V3=np.vstack([V3,PP]).astype(np.float32); n=np.vstack([n,NN]); F2=np.vstack([F2,np.array(FF)+k]); ao=np.concatenate([ao,A]).astype(np.float32)
for s in(-1,1):
    x=0.02
    while full(np.array([[s*x,1.440,-1.072]],np.float32))[0]<0: x+=0.0005
    C=np.array([s*x,1.440,-1.072],np.float32); nn=nrm(C[None])[0]; u=np.array([0,0.42,-0.91]); u=u-nn*(u@nn); u/=np.linalg.norm(u); v=np.cross(nn,u)*s; v/=np.linalg.norm(v)
    if v[1]<0: v=-v
    fr=np.stack([u,v,nn]); wind=np.linalg.det(fr)
    def put(L,M,F,A):
        F=[t if wind>0 else t[::-1] for t in F]; add(C+np.array(L)@fr,np.array(M)@fr,F,np.array(A))
    a_,b_,c_=0.029,0.017,0.014; NU,NV=18,7; L=[];M=[];F=[];A=[]
    for r in range(NV+1):
        ph=r/NV*1.62
        for q in range(NU):
            th=q/NU*2*np.pi; e=np.array([np.sin(ph)*np.cos(th),np.sin(ph)*np.sin(th),np.cos(ph)]); L.append([a_*e[0],b_*e[1],c_*e[2]-0.002]); m_=np.array([e[0]/a_,e[1]/b_,e[2]/c_]); M.append(m_/np.linalg.norm(m_)); A.append(0.55*max(0,(r/NV-0.6)/0.4))
            if r<NV: k0=r*NU+q;k1=r*NU+(q+1)%NU; F+=[[k0,k0+NU,k1],[k1,k0+NU,k1+NU]]
    put(L,M,F,A)
    L=[];M=[];F=[];A=[]; NR=22; NT=6
    for q in range(NR):
        th=q/NR*2*np.pi; ct,st=np.cos(th),np.sin(th); sh=abs(st)**1.25*np.sign(st); c0=np.array([0.0345*ct,0.0205*sh,0.0015-0.004*abs(ct)]); rad=np.array([ct*0.0205,st*0.0345,0]); rad/=np.linalg.norm(rad); tr=0.0062+(0.0030 if st>0.2 else 0)*st
        for w_ in range(NT):
            g=w_/NT*2*np.pi; d_=rad*np.cos(g)+np.array([0,0,1])*np.sin(g); L.append(c0+d_*tr); M.append(d_); A.append(0.45 if np.cos(g)<-0.4 else 0.05)
            k0=q*NT+w_;k1=q*NT+(w_+1)%NT;h0=((q+1)%NR)*NT+w_;h1=((q+1)%NR)*NT+(w_+1)%NT; F+=[[k0,h0,k1],[k1,h0,h1]]
    put(L,M,F,A)
print('verts',len(V3),'tris',len(F2),'box',V3.min(0),V3.max(0),'ao',ao.mean(),ao.max())
lo=V3.min(0);sz=(V3.max(0)-lo); q=np.round((V3-lo)/sz*65535).astype('<u2'); nq=np.round(n*127).astype('i1'); aq=np.round(np.clip(ao,0,1)*127).astype('i1')
b64=lambda x: base64.b64encode(x.tobytes()).decode()
js='''/* ════ OVN CALF — BEGIN (2026-12-25, asked for by Isaac) ════
   The golden calf (Ex 32:4): a young bull cast in one piece and finished
   with a graving tool. Original sculpture, shaped and meshed for this game;
   same platform, facing, height and place in the story as before. */
OVN.calfData={n:%d,lo:%s,sz:%s,p:"%s",m:"%s",a:"%s",i:"%s"};
'''%(len(V3),[round(float(x),5) for x in lo],[round(float(x),5) for x in sz],b64(q),b64(nq),b64(aq),b64(F2.astype('<u2')))
open('calf.js','w').write(js+open('calf_tail.js').read()); print('bytes',len(js))
