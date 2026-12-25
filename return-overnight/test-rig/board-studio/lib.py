# board studio: pixel-aligned Blender scenes. canvas px (x right,y down) -> world x/100, z=-y/100, depth y (+ = away). plane y=0 maps 1:1 on the canvas
import bpy,bmesh,math,random,sys,os
from mathutils import Vector,Matrix,Euler
OUT='/home/user/bl/out/'; os.makedirs(OUT,exist_ok=True)
FOG=None
def reset(W,H,dist=14,samples=48,scale=1.5,alpha=False,exposure=0,look='AgX - Medium High Contrast',view='AgX'):
    global FOG; FOG=None
    if not os.environ.get('FINAL'): samples=max(10,samples//6); scale=scale*.62
    else: samples=max(28,samples*5//9)
    bpy.ops.wm.read_factory_settings(use_empty=True); s=bpy.context.scene
    s.render.engine='CYCLES'; c=s.cycles; c.samples=samples; c.use_denoising=True; c.denoiser='OPENIMAGEDENOISE'; c.max_bounces=6; c.diffuse_bounces=3; c.glossy_bounces=3; c.transmission_bounces=6; c.caustics_reflective=False; c.caustics_refractive=False; c.sample_clamp_indirect=4
    s.render.resolution_x=int(W*scale); s.render.resolution_y=int(H*scale); s.render.film_transparent=alpha; s.render.image_settings.file_format='PNG'; s.render.image_settings.color_mode='RGBA' if alpha else 'RGB'
    s.view_settings.view_transform=view; s.view_settings.look=look if view=='AgX' else 'None'; s.view_settings.exposure=exposure
    cam=bpy.data.cameras.new('c'); o=bpy.data.objects.new('c',cam); s.collection.objects.link(o); s.camera=o
    o.location=(W/200,-dist,-H/200); o.rotation_euler=(math.pi/2,0,0); cam.sensor_fit='HORIZONTAL'; cam.sensor_width=36; cam.lens=36*dist/(W/100); cam.clip_end=2000
    w=bpy.data.worlds.new('w'); s.world=w; w.use_nodes=True
    return s
def world(col=(.5,.6,.8),st=1.0): b=bpy.context.scene.world.node_tree.nodes['Background']; b.inputs[0].default_value=(*col,1); b.inputs[1].default_value=st
def sky(elev=20,rot=0,st=.25,dust=1.5):
    n=bpy.context.scene.world.node_tree; t=n.nodes.new('ShaderNodeTexSky'); t.sky_type='NISHITA'; t.sun_elevation=math.radians(elev); t.sun_rotation=math.radians(rot); t.dust_density=dust; t.sun_disc=False; n.links.new(t.outputs[0],n.nodes['Background'].inputs[0]); n.nodes['Background'].inputs[1].default_value=st
def link(o): bpy.context.scene.collection.objects.link(o); return o
def sun(d=(-.4,.8,-.9),st=3,col=(1,.93,.8),soft=2):
    l=bpy.data.lights.new('s','SUN'); l.energy=st; l.color=col; l.angle=math.radians(soft); o=link(bpy.data.objects.new('s',l)); o.rotation_euler=Vector(d).to_track_quat('-Z','Y').to_euler(); return o
def area(loc,to,st=200,size=2,col=(1,.9,.75)):
    l=bpy.data.lights.new('a','AREA'); l.energy=st; l.size=size; l.color=col; o=link(bpy.data.objects.new('a',l)); o.location=loc; o.rotation_euler=(Vector(to)-Vector(loc)).to_track_quat('-Z','Y').to_euler(); return o
def point(loc,st=60,col=(1,.6,.25),r=.1): l=bpy.data.lights.new('p','POINT'); l.energy=st; l.color=col; l.shadow_soft_size=r; o=link(bpy.data.objects.new('p',l)); o.location=loc; return o
def P(x,y,d=0): return Vector((x/100,d,-y/100))
def srgb(h):
    if not isinstance(h,int): return h
    f=lambda c:(c/12.92 if c<=.04045 else ((c+.055)/1.055)**2.4); return tuple(f(((h>>s)&255)/255) for s in(16,8,0))
class M:
    'material builder'
    def __init__(s,base=0xffffff,rough=.6,metal=0,spec=.5,name='m',sheen=0,sss=0,trans=0,ior=1.45,coat=0):
        s.m=bpy.data.materials.new(name); s.m.use_nodes=True; s.t=s.m.node_tree; s.b=s.t.nodes['Principled BSDF']; I=s.b.inputs
        I['Base Color'].default_value=(*srgb(base),1); I['Roughness'].default_value=rough; I['Metallic'].default_value=metal; I['Specular IOR Level'].default_value=spec; I['IOR'].default_value=ior; I['Transmission Weight'].default_value=trans; I['Coat Weight'].default_value=coat; I['Sheen Weight'].default_value=sheen
        if sss: I['Subsurface Weight'].default_value=sss; I['Subsurface Radius'].default_value=(.1,.04,.02); I['Subsurface Scale'].default_value=.3
        s.h=None; s.tc=s.n('ShaderNodeTexCoord'); s.src=s.tc.outputs['Object']
        if FOG:
            col,a,z=FOG; out=s.t.nodes['Material Output']; e=s.n('ShaderNodeEmission'); e.inputs[0].default_value=(*srgb(col),1); cd=s.n('ShaderNodeCameraData'); mr=s.n('ShaderNodeMapRange'); mr.inputs[1].default_value=a; mr.inputs[2].default_value=z; s.l(cd.outputs['View Distance'],mr.inputs[0]); mx=s.n('ShaderNodeMixShader'); s.l(mr.outputs[0],mx.inputs[0]); s.l(s.b.outputs[0],mx.inputs[1]); s.l(e.outputs[0],mx.inputs[2]); s.l(mx.outputs[0],out.inputs[0])
    def n(s,k,**kw):
        x=s.t.nodes.new(k)
        for a,v in kw.items(): setattr(x,a,v)
        return x
    def l(s,a,b): s.t.links.new(a,b)
    def uv(s,k='UV'): s.src=s.tc.outputs[k]; return s
    def map(s,sc=(1,1,1),rot=(0,0,0),loc=(0,0,0)): m=s.n('ShaderNodeMapping'); m.inputs['Scale'].default_value=sc if hasattr(sc,'__len__') else (sc,)*3; m.inputs['Rotation'].default_value=rot; m.inputs['Location'].default_value=loc; s.l(s.src,m.inputs[0]); return m.outputs[0]
    def noise(s,sc=5,det=6,ro=.6,v=None,dist=0): x=s.n('ShaderNodeTexNoise'); x.inputs['Scale'].default_value=sc; x.inputs['Detail'].default_value=det; x.inputs['Roughness'].default_value=ro; x.inputs['Distortion'].default_value=dist; s.l(v or s.src,x.inputs['Vector']); return x.outputs[0]
    def vor(s,sc=5,v=None,f='F1',out='Distance',rnd=1): x=s.n('ShaderNodeTexVoronoi'); x.feature=f; x.inputs['Scale'].default_value=sc; x.inputs['Randomness'].default_value=rnd; s.l(v or s.src,x.inputs['Vector']); return x.outputs[out]
    def wave(s,sc=5,dist=3,det=2,v=None,kind='BANDS',dir='X'): x=s.n('ShaderNodeTexWave'); x.wave_type=kind; x.inputs['Scale'].default_value=sc; x.inputs['Distortion'].default_value=dist; x.inputs['Detail'].default_value=det; s.l(v or s.src,x.inputs['Vector']); 
    def ramp(s,f,stops):
        x=s.n('ShaderNodeValToRGB'); e=x.color_ramp.elements
        while len(e)<len(stops): e.new(.5)
        for i,(p,c) in enumerate(stops): e[i].position=p; e[i].color=(*srgb(c),1) if not isinstance(c,float) else (c,c,c,1)
        s.l(f,x.inputs[0]); return x.outputs[0]
    def mix(s,a,b,f=.5,mode='MIX'):
        x=s.n('ShaderNodeMix'); x.data_type='RGBA'; x.blend_type=mode
        for v,i in((a,6),(b,7)):
            if hasattr(v,'node'): s.l(v,x.inputs[i])
            else: x.inputs[i].default_value=(*srgb(v),1)
        if hasattr(f,'node'): s.l(f,x.inputs[0])
        else: x.inputs[0].default_value=f
        return x.outputs[2]
    def math(s,op,a,b=0): x=s.n('ShaderNodeMath',operation=op); [s.l(v,x.inputs[i]) if hasattr(v,'node') else setattr(x.inputs[i],'default_value',v) for i,v in enumerate((a,b))]; return x.outputs[0]
    def col(s,o): s.l(o,s.b.inputs['Base Color']); return s
    def rgh(s,o): s.l(o,s.b.inputs['Roughness']); return s
    def bump(s,o,st=.4,d=.05):
        x=s.n('ShaderNodeBump'); x.inputs['Strength'].default_value=st; x.inputs['Distance'].default_value=d; s.l(o,x.inputs['Height'])
        if s.h: s.l(s.h,x.inputs['Normal'])
        s.h=x.outputs[0]; s.l(s.h,s.b.inputs['Normal']); return s
    def vcol(s,name='Col'): x=s.n('ShaderNodeVertexColor'); x.layer_name=name; return x.outputs[0]
    def emit(s,c,st): s.b.inputs['Emission Color'].default_value=(*srgb(c),1); s.b.inputs['Emission Strength'].default_value=st; return s
def wood(a=0x3d2412,b=0x8a5a30,axis='x',sc=1.0,rough=.62,wear=.0,gap=None):
    m=M(a,rough); st={'x':(.35,5,5),'z':(5,5,.35),'y':(5,.35,5)}[axis]; oi=m.n('ShaderNodeObjectInfo'); ad=m.n('ShaderNodeVectorMath',operation='ADD'); m.l(m.src,ad.inputs[0]); sc2=m.n('ShaderNodeVectorMath',operation='SCALE'); sc2.inputs[0].default_value=(31,17,23); m.l(oi.outputs['Random'],sc2.inputs[3]); m.l(sc2.outputs[0],ad.inputs[1]); m.src=ad.outputs[0]
    v=m.map([q*sc for q in st]); g=m.noise(2.2,8,.62,v,1.2); f=m.noise(14,6,.7,v); big=m.noise(.9,2,.5)
    c=m.ramp(g,[(.30,a),(.50,b),(.62,a),(.74,b)]); c=m.mix(c,m.ramp(f,[(.35,0x2a180a),(.6,0xffffff)]),.55,'MULTIPLY'); c=m.mix(c,m.ramp(big,[(.3,.55),(.7,1.0)]),.6,'MULTIPLY'); hs=m.n('ShaderNodeHueSaturation'); mr=m.n('ShaderNodeMapRange'); mr.inputs[3].default_value=.72; mr.inputs[4].default_value=1.2; m.l(oi.outputs['Random'],mr.inputs[0]); m.l(mr.outputs[0],hs.inputs['Value']); m.l(c,hs.inputs['Color'])
    m.col(hs.outputs[0]); m.bump(g,.35,.03); m.bump(f,.5,.012); return m.m
def clay(c=0xa9713f,d=0x6b3f1d): m=M(c,.72); n=m.noise(3,6); m.col(m.ramp(n,[(.3,d),(.6,c)])); m.bump(m.noise(22,5),.25,.01); return m.m
def gold(c=0xd9a441,r=.28): m=M(c,r,1); n=m.noise(9,5); m.rgh(m.ramp(n,[(.3,r*.7),(.7,r*1.7)])); m.bump(m.noise(14,3),.12,.01); return m.m
def cloth(c=0xd9cdb2,d=None,sc=60,rough=.9): m=M(c,rough,sheen=.25); a=m.n('ShaderNodeTexBrick'); a.inputs['Scale'].default_value=sc; a.inputs['Color1'].default_value=(1,1,1,1); a.inputs['Color2'].default_value=(.75,.75,.75,1); a.inputs['Mortar'].default_value=(.35,.35,.35,1); m.l(m.src,a.inputs[0]); m.col(m.mix(m.mix(c,d or c,m.ramp(m.noise(2.2,5),[(.35,.0),(.7,1.0)])),a.outputs[0],.35,'MULTIPLY')); m.bump(a.outputs[0],.2,.005); return m.m
def mesh(name,vs,fs,mat=None,smooth=True,col=None,uv=None):
    me=bpy.data.meshes.new(name); me.from_pydata([tuple(v) for v in vs],[],fs); me.update(); o=link(bpy.data.objects.new(name,me))
    if col: a=me.color_attributes.new('Col','FLOAT_COLOR','POINT'); [setattr(a.data[i],'color',(*c,1)) for i,c in enumerate(col)]
    if uv:
        u=me.uv_layers.new(name='UVMap')
        for lp in me.loops: u.data[lp.index].uv=uv[lp.vertex_index]
    if smooth: me.shade_smooth()
    if mat: me.materials.append(mat)
    return o
def box(x0,y0,x1,y1,d0,d1,mat,bev=.02,seg=2,name='box'):
    'box in px coords and world depths'
    bm=bmesh.new(); bmesh.ops.create_cube(bm,size=1); me=bpy.data.meshes.new(name); bm.to_mesh(me); bm.free(); o=link(bpy.data.objects.new(name,me)); o.location=((x0+x1)/200,(d0+d1)/2,-(y0+y1)/200); o.scale=(abs(x1-x0)/100,abs(d1-d0),abs(y1-y0)/100); ap(o)
    if bev: b=o.modifiers.new('b','BEVEL'); b.width=bev; b.segments=seg; b.limit_method='ANGLE'; me.shade_smooth()
    me.materials.append(mat); return o
def ap(o):
    'apply scale only (keeps object texture space in world units)'
    o.data.transform(Matrix.Diagonal((*o.scale,1))); o.scale=(1,1,1)
def loft(secs,mat,n=24,name='loft',caps=True,sq=2.0):
    'secs: (x,ztop,zbot,halfwidth[,ycentre]) in world units; body along x, up z'
    vs=[];uv=[];fs=[]
    for i,s in enumerate(secs):
        x,t,b,w=s[:4]; yc=s[4] if len(s)>4 else 0; cz=(t+b)/2; h=(t-b)/2
        for k in range(n):
            a=2*math.pi*k/n; ca,sa=math.cos(a),math.sin(a); vs.append((x,yc+w*math.copysign(abs(sa)**(2/sq),sa),cz+h*math.copysign(abs(ca)**(2/sq),ca))); uv.append((i/(len(secs)-1),k/n))
    for i in range(len(secs)-1):
        for k in range(n): a=i*n+k;b=i*n+(k+1)%n; fs.append((a,b,b+n,a+n))
    if caps: fs+= [tuple(range(n)),tuple(reversed(range((len(secs)-1)*n,len(secs)*n)))]
    return mesh(name,vs,fs,mat,uv=uv)
def lathe(prof,mat,n=48,loc=(0,0,0),name='lathe'):
    'prof: (r,z)'
    vs=[];fs=[]
    for r,z in prof:
        for k in range(n): a=2*math.pi*k/n; vs.append((r*math.cos(a),r*math.sin(a),z))
    for i in range(len(prof)-1):
        for k in range(n): a=i*n+k;b=i*n+(k+1)%n; fs.append((a,b,b+n,a+n))
    o=mesh(name,vs,fs,mat); o.location=loc; return o
def tube(pts,r,mat,res=8,name='tube',cyc=False):
    'pts world; r float or list'
    cu=bpy.data.curves.new(name,'CURVE'); cu.dimensions='3D'; cu.bevel_depth=1; cu.bevel_resolution=res//2; cu.use_fill_caps=True; sp=cu.splines.new('POLY'); sp.points.add(len(pts)-1); sp.use_cyclic_u=cyc
    for i,p in enumerate(pts): sp.points[i].co=(*p,1); sp.points[i].radius=r[i] if hasattr(r,'__len__') else r
    sp.use_smooth=True; cu.materials.append(mat); return link(bpy.data.objects.new(name,cu))
def bez(p0,p1,p2,p3,n=16): return [ (1-t)**3*Vector(p0)+3*(1-t)**2*t*Vector(p1)+3*(1-t)*t*t*Vector(p2)+t**3*Vector(p3) for t in [i/n for i in range(n+1)]]
def ball(loc,r,mat,seg=32,name='ball',sub=0):
    bm=bmesh.new(); bmesh.ops.create_uvsphere(bm,u_segments=seg,v_segments=seg//2,radius=1); me=bpy.data.meshes.new(name); bm.to_mesh(me); bm.free(); me.shade_smooth(); o=link(bpy.data.objects.new(name,me)); o.location=loc; o.scale=r if hasattr(r,'__len__') else (r,)*3; ap(o); me.materials.append(mat); return o
def grid(x0,x1,y0,y1,nx,ny,f,mat,name='grid'):
    vs=[(x0+(x1-x0)*i/nx,y0+(y1-y0)*j/ny,0) for j in range(ny+1) for i in range(nx+1)]; vs=[(x,y,f(x,y)) for x,y,_ in vs]; w=nx+1; fs=[(j*w+i,j*w+i+1,(j+1)*w+i+1,(j+1)*w+i) for j in range(ny) for i in range(nx)]; return mesh(name,vs,fs,mat)
def disp(o,st=.05,sc=1,sub=0,kind='CLOUDS',mid=.5):
    if sub: s=o.modifiers.new('s','SUBSURF'); s.levels=s.render_levels=sub; s.subdivision_type='SIMPLE'
    t=bpy.data.textures.new('t',kind); 
    if hasattr(t,'noise_scale'): t.noise_scale=sc
    d=o.modifiers.new('d','DISPLACE'); d.texture=t; d.strength=st; d.mid_level=mid; d.texture_coords='GLOBAL'; return o
def rot(o,x=0,y=0,z=0): o.rotation_euler=(x,y,z); return o
def go(name):
    s=bpy.context.scene; global OUT; OUT='/home/user/bl/'+('out/' if os.environ.get('FINAL') else 'dr/'); s.render.filepath=OUT+name+'.png'; bpy.ops.render.render(write_still=True); return OUT+name+'.png'
def quiet():
    'silence blender chatter'
    fd=os.open('/dev/null',os.O_WRONLY); sv=os.dup(1); os.dup2(fd,1); return sv
import json,base64
_TX=None;_IM={}
def _tex(u):
    global _TX
    if _TX is None: _TX=json.load(open('/home/user/bl/fig/tex.json')); _IM.clear()
    if u not in _TX: return None
    f='/home/user/bl/fig/'+u+'.png'
    if not os.path.exists(f): open(f,'wb').write(base64.b64decode(_TX[u].split(',')[1]))
    return bpy.data.images.load(f,check_existing=True)
def fig(name,loc=(0,0,0),yaw=0,k=1,sat=1.0,bright=1.0,skip=(),weave=.35,tint=None):
    'a figure of the game. feet at loc, k world units per metre; yaw 0 = facing the camera. returns the parent empty'
    root=link(bpy.data.objects.new(name,None)); 
    for i,d in enumerate(json.load(open(f'/home/user/bl/fig/{name}.json'))):
        if i in skip: continue
        p=d['pos']; vs=[(p[j],-p[j+2],p[j+1]) for j in range(0,len(p),3)]; ix=d['idx']; key={}; mp=[]; uvv=[]
        for v in vs:
            q=(round(v[0],3),round(v[1],3),round(v[2],3)); mp.append(key.setdefault(q,len(key)))
        V=list(key); F=[];U=[];C=[]; seen=set()
        for j in range(0,len(ix),3):
            t=ix[j:j+3]; a=tuple(mp[q] for q in t); s=frozenset(a)
            if len(s)<3 or s in seen: continue
            seen.add(s); F.append(a); U+=t
        me=bpy.data.meshes.new(name); me.from_pydata(V,[],F); me.update(); o=link(bpy.data.objects.new(name,me)); o.parent=root
        if len(me.loops)==len(U):
            if d['uv']:
                L=me.uv_layers.new(name='UVMap'); R=d['rep'] or [1,1,0,0]
                for q,w in enumerate(U): L.data[q].uv=(d['uv'][2*w]*R[0]+R[2],d['uv'][2*w+1]*R[1]+R[3])
            if d['col']:
                a=me.color_attributes.new('Col','FLOAT_COLOR','CORNER')
                for q,w in enumerate(U): a.data[q].color=(d['col'][3*w],d['col'][3*w+1],d['col'][3*w+2],1)
        me.shade_smooth()
        try: me.set_sharp_from_angle(angle=1.0)
        except Exception: pass
        c=tuple(d['c']); m=M(c,max(.35,d['r']),d['m'],sheen=.15); src=None
        if d['col']: src=m.mix(c,m.vcol(),1.0,'MULTIPLY')
        im=d['map'] and _tex(d['map'])
        if im:
            t=m.n('ShaderNodeTexImage'); t.image=im; m.l(m.tc.outputs['UV'],t.inputs[0]); src=m.mix(src if src else c,t.outputs[0],1.0,'MULTIPLY'); m.bump(t.outputs[0],weave,.012/k if k else .01)
        if src or tint or bright!=1:
            if not src: rgb=m.n('ShaderNodeRGB'); rgb.outputs[0].default_value=(*c,1); src=rgb.outputs[0]
            if tint: src=m.mix(src,tint,.35)
            h=m.n('ShaderNodeHueSaturation'); h.inputs['Saturation'].default_value=sat; h.inputs['Value'].default_value=bright; m.l(src,h.inputs['Color']); m.col(h.outputs[0])
        me.materials.append(m.m)
    root.location=loc; root.rotation_euler=(0,0,yaw); root.scale=(k,k,k); return root
