import sys
from PIL import Image,ImageDraw
out,w,cols=sys.argv[1],int(sys.argv[2]),int(sys.argv[3]);fs=sys.argv[4:]
h=w*9//16;rows=-(-len(fs)//cols);S=Image.new('RGB',(w*cols,h*rows))
for i,f in enumerate(fs):
    im=Image.open(f).convert('RGB').resize((w,h));ImageDraw.Draw(im).text((8,8),f.split('/')[-2]+'/'+f.split('/')[-1],fill=(255,0,0));S.paste(im,((i%cols)*w,(i//cols)*h))
S.save(out,quality=88)
