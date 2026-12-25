from PIL import Image,ImageDraw,ImageFont
import os
O='/home/user/livingscriptures/return-overnight/screenshots/side-by-side/';os.makedirs(O,exist_ok=True)
try:F=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf',26)
except:F=None
def P(a,b,n):
  A=Image.open(a).convert('RGB');B=Image.open(b).convert('RGB');h=675;A=A.resize((int(A.width*h/A.height),h),3);B=B.resize((int(B.width*h/B.height),h),3)
  c=Image.new('RGB',(A.width+B.width+8,h+40),(20,20,20));c.paste(A,(0,40));c.paste(B,(A.width+8,40));d=ImageDraw.Draw(c);d.text((12,5),'BEFORE  (#76)',fill=(255,255,255),font=F);d.text((A.width+20,5),'AFTER  (this branch)',fill=(255,255,255),font=F);c.save(O+n+'.jpg',quality=82)
T={'midian':'m1-well m2-aerial m3-horeb m4-graze m5-lane m6-road m7-bush','egypt':'e1-market e2-goshen e3-goshen-back e4-nile e5-quarter e6-fore e7-throne e12-inside e13-street e14-row e16-ditch e17-field e18-bricks e9-aerial','sinai':'s1-camp s2-gather s3-tents s8-tent s10-fire s11-boulder','wilderness':'w1-marah w4-reph w7-reph','route':'r3-shore r5-succoth r6-rocks','canyon':'c1-start c2-mid c4-exit','quest':'q1-mouth q2-in q5-exit q6-camp','noah':'n1-market n1-aerial n1-farm n1-forest n1-house n1-inside n2-work n3-ark n5-deck n6-dry n6-peaks n7-camp'}
for r in T:
  for v in T[r].split():
    if os.path.exists(f'R0/{v}.jpg') and os.path.exists(f'R4/{v}.jpg'):P(f'R0/{v}.jpg',f'R4/{v}.jpg',f'{r}-{v}')
    else:print('missing',v)
for v in ['q5-exit','q6-camp','q7-gear']:P(f'R0/night/{v}.jpg',f'R4/night/{v}.jpg','night-quest-'+v)
for v in ['court','goshen','market','street']:P(f'cNt/{v}.jpg',f'cNt2/{v}.jpg','night-egypt-'+v)
for v in ['m1-well','m5-lane']:P(f'cNm/{v}.jpg',f'cNm2/{v}.jpg','night-midian-'+v)
for v in ['people0','people1','people2','an0','an1','an2','it0','it1','it2','it3','it4']:P(f'Pp0/{v}.jpg',f'Pp1/{v}.jpg',{'p':'people','a':'animals','i':'props'}[v[0]]+'-'+v[-1])
for v in ['1-street-close','2-corner-close','2-corner-gameplay','2-opening-close','4-jethro-close','5-interior','6-hut','7-back-red']:P(f'hb/{v}.jpg',f'hd/{v}.jpg','midian-house-'+v)
