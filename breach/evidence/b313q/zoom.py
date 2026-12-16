import json,sys,base64,io
from PIL import Image,ImageDraw
src,out,box,scale,tmax,n=sys.argv[1],sys.argv[2],[int(v) for v in sys.argv[3].split(',')],int(sys.argv[4]),int(sys.argv[5]),int(sys.argv[6]); cases=sys.argv[7:]
rows=[]
for c in cases:
    fr=[f for f in json.load(open(f"{src}/{c}.json"))['frames'] if f[0]<=tmax]
    idx=sorted(set(round(i*(len(fr)-1)/(n-1)) for i in range(n)))
    ims=[]
    for i in idx:
        im=Image.open(io.BytesIO(base64.b64decode(fr[i][1]))).convert('RGB').crop(box)
        im=im.resize((im.width*scale,im.height*scale),Image.NEAREST)
        ImageDraw.Draw(im).text((4,4),f"{c} t{fr[i][0]}",fill=(255,255,0)); ims.append(im)
    rows.append(ims)
w,h=rows[0][0].size; m=max(len(r) for r in rows)
s=Image.new('RGB',(w*m,h*len(rows)))
for r,ims in enumerate(rows):
    for c,im in enumerate(ims): s.paste(im,(c*w,r*h))
s.save(out,quality=90); print(s.size)
