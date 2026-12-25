# finals -> game files. python conv.py  (skips what is not rendered yet)
import os
from PIL import Image,ImageFilter
O='/home/user/livingscriptures/assets/boards/'; os.makedirs(O,exist_ok=True)
S='out/'
# name: (target width, quality, crop box in fractions or None)
T=dict(n_plate=(1320,80),n_f0=(300,82),n_f1=(300,82),n_f2=(300,82),n_f3=(300,82),n_f4=(300,82),n_perch=(520,84),n_turtle=(180,84),n_pots=(560,84),n_croc0=(735,82),n_croc1=(735,82),n_fisher=(180,86),
c_bare=(1320,78),c_woven=(1320,78),c_sealed=(1320,74),d_plate=(1320,78),d_blood=(1320,76),d_hyssop0=(220,84),d_hyssop1=(220,84),
m_body=(630,82),m_armL=(225,84),m_armR=(225,84),m_rod=(90,84),m_fight=(672,84),m_sup=(320,84),
l_battle=(1320,78),l_arms=(1320,78),l_look=(2640,76),l_rsky=(1320,76),l_rridge=(1800,78),l_rground=(2100,74),
o_flood=(1320,76),o_pack=(1320,76),o_packs=(972,82),o_pitch0=(1320,76),o_pitch1=(1320,72),o_hammer=(1280,82),o_cover=(840,80),o_sky=(640,84),o_beam=(1040,78),o_beam2=(1040,82),o_leaks=(660,78),o_leaks2=(660,82),
x_dirt=(1100,74),x_tunnel=(1000,74),x_digset=(1050,84),x_shelf=(198,80),x_bench=(1320,78),x_bark=(280,82),x_peeled=(280,82),x_logtop=(280,82),x_knife=(180,84),x_palace=(1056,80),
x_t_lamp=(832,80),x_t_table=(832,80),x_t_inc=(832,80),x_t_balt=(832,80),x_t_laver=(832,80),x_t_tables=(832,80),x_t_ark=(832,80),x_t_sanctuary=(832,80),
z_char=(1530,82),z_mrun=(720,84),z_beasts=(1920,82),z_yard=(1320,76),z_street=(1590,76),z_crowd=(1760,80),z_throw=(720,84),z_gate=(920,78),z_leafL=(920,80),z_leafR=(920,80),z_brick=(1440,82),z_parch=(1056,78))
P=dict(h_track=('o_hammer',640,(0,0,440,44),880),h_plank=('o_hammer',640,(0,60,440,32),880),h_nail=('o_hammer',640,(476,62,28,69),84),
b_beam=('o_beam2',520,(12,4,496,44),992),b_lamb=('o_beam2',520,(262,84,92,62),276),
k_hole=('o_leaks2',330,(0,0,110,110),220),k_plug=('o_leaks2',330,(110,0,110,110),220),k_spray=('o_leaks2',330,(220,0,110,110),260),
t_noah=('z_throw',240,(0,0,64,80),256),t_tomato=('z_throw',240,(67,23,38,38),130),t_sandal=('z_throw',240,(107,23,38,38),130),t_bread=('z_throw',240,(149,23,38,38),130),t_pot=('z_throw',240,(189,23,38,38),130),
t_back=('z_crowd',880,(0,0,880,80),1320),t_front=('z_crowd',880,(0,86,880,84),1320),
k_sheaf=('z_brick',480,(12,0,76,58),228),k_mud=('z_brick',480,(100,0,100,63),300),k_mud2=('z_brick',480,(200,0,100,63),300),k_mold=('z_brick',480,(300,5,90,50),270),k_brick=('z_brick',480,(400,9,76,43),228),k_man=('z_brick',480,(6,58,42,72),126),k_lift=('z_brick',480,(108,80,86,44),258))
for i,k in enumerate(['ovine','bovine','bird','canine','feline','equine']): P['s_'+k]=('z_beasts',384,(i*64,0,64,48),256)
for i,k in enumerate(['bovine','bird','ovine']): P['g_'+k]=('z_beasts',384,(8+i*120,52,92,64),400)
SH={v[0] for v in P.values()}
tot=0; miss=[]; dft=[]
for n,(w,q) in T.items():
    if n in SH: continue
    p=S+n+'.png'
    if not os.path.exists(p): p='dr/'+n+'.png'; dft.append(n)
    if not os.path.exists(p): miss.append(n); continue
    o=O+n+'.webp'
    if not(os.path.exists(o) and os.path.getmtime(o)>os.path.getmtime(p)):
        im=Image.open(p); a='A' in im.getbands() and im.getchannel('A').getextrema()[0]<255
        im=im.convert('RGBA' if a else 'RGB')
        if n=='l_rsea':
            g=im.convert('L').resize((im.width,im.height)); from PIL import ImageOps
            im=ImageOps.colorize(ImageOps.autocontrast(g,cutoff=2),black=(16,44,66),mid=(48,98,124),white=(255,206,160)).convert(im.mode)
        if n=='l_rground':
            im=im.resize((2310,int(im.height*2310/im.width)),Image.LANCZOS); W=2310;F=210; base=im.crop((0,0,2100,im.height)); tail=im.crop((2100,0,2310,im.height))
            m=Image.linear_gradient('L').rotate(90,expand=True).resize((F,im.height)); m=m.point(lambda v:255-v) if m.getpixel((0,0))<128 else m
            head=base.crop((0,0,F,im.height)); base.paste(Image.composite(tail,head,m),(0,0)); im=base
        if im.width>w: im=im.resize((w,round(im.height*w/im.width)),Image.LANCZOS)
        im.save(o,quality=q,method=6,**({'alpha_quality':85} if a else {}))
    tot+=os.path.getsize(o)
for n,(f,L,b,w) in P.items():
    p=S+f+'.png'
    if not os.path.exists(p): p='dr/'+f+'.png'; dft.append(n)
    if not os.path.exists(p): miss.append(n); continue
    o=O+n+'.webp'
    if not(os.path.exists(o) and os.path.getmtime(o)>max(os.path.getmtime(p),os.path.getmtime(__file__))):
        im=Image.open(p).convert('RGBA'); k=im.width/L; im=im.crop(tuple(round(v*k) for v in (b[0],b[1],b[0]+b[2],b[1]+b[3])))
        if im.width>w: im=im.resize((w,round(im.height*w/im.width)),Image.LANCZOS)
        im.save(o,quality=84,method=6,alpha_quality=88)
    tot+=os.path.getsize(o)
print('MB %.2f'%(tot/1e6),'missing',miss,'drafts',len(dft))
