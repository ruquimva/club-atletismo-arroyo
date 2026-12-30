from PIL import Image, ImageDraw, ImageFont, ImageEnhance, ImageOps
import os, sys
base=os.path.expanduser('~/workspace/club-atletismo-arroyo')
logo=Image.open(f'{base}/sistema-diseno/logo-club-transparente-975.png').convert('RGBA')
fontB=f'{base}/sistema-diseno/fuentes/BarlowCondensed-ExtraBold.ttf'
fontR=f'{base}/sistema-diseno/fuentes/BarlowCondensed-Bold.ttf'
def make(src,out,l1,l2,cy=0.45,bright=1.05):
    im=ImageOps.exif_transpose(Image.open(src)).convert('RGB')
    W,H,Z=1080,1350,200; ph=H-Z; r=W/ph; w,h=im.size
    if w/h>r:
        tw=int(h*r); x=(w-tw)//2; im=im.crop((x,0,x+tw,h))
    else:
        th=int(w/r); y=int((h-th)*cy); y=max(0,min(y,h-th)); im=im.crop((0,y,w,y+th))
    im=im.resize((W,ph),Image.LANCZOS)
    im=ImageEnhance.Contrast(im).enhance(1.06); im=ImageEnhance.Color(im).enhance(1.10); im=ImageEnhance.Brightness(im).enhance(bright)
    canvas=Image.new('RGB',(W,H),(0,0,0)); canvas.paste(im,(0,0))
    d=ImageDraw.Draw(canvas); d.rectangle([0,ph,W,ph+6],fill=(216,26,43))
    ls=160; disc=Image.new('RGBA',(ls,ls),(0,0,0,0)); dd=ImageDraw.Draw(disc); dd.ellipse([0,0,ls-1,ls-1],fill=(255,255,255,255))
    lg=logo.resize((ls-16,ls-16),Image.LANCZOS); disc.paste(lg,(8,8),lg)
    canvas.paste(disc,(28,ph+20),disc); x=215
    d.text((x,ph+28),l1,font=ImageFont.truetype(fontB,58),fill=(255,255,255))
    d.text((x,ph+92),l2,font=ImageFont.truetype(fontB,50),fill=(216,26,43))
    d.text((x,ph+150),'CLUB ATLETISMO ARROYO • #FUERZAARROYO',font=ImageFont.truetype(fontR,34),fill=(255,255,255))
    canvas.save(out,quality=93); print(out)
if __name__=='__main__':
    make(sys.argv[1],sys.argv[2],sys.argv[3],sys.argv[4],cy=float(sys.argv[5]) if len(sys.argv)>5 else 0.45)
