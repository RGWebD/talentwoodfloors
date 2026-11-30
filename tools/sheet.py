"""Brand presentation sheet PNG for Talent Wood Floors."""
import io, os, cairosvg
from PIL import Image, ImageDraw, ImageFont
R=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..'); B=R+'/brand'
G='/usr/share/fonts/truetype/sand-box/google/'
def F(p,s): return ImageFont.truetype(G+p,s)
FR=lambda s:F('Fraunces/Fraunces-VariableFont_SOFT,WONK,opsz,wght.ttf',s)
BC=lambda s:F('Barlow Condensed/BarlowCondensed-SemiBold.ttf',s)
MR=lambda s:F('Manrope/Manrope-VariableFont_wght.ttf',s)
def sv(name,w): return Image.open(io.BytesIO(cairosvg.svg2png(url=f'{B}/{name}',output_width=w))).convert('RGBA')
W,H=2400,1700; im=Image.new('RGB',(W,H),'#F6EEE2'); d=ImageDraw.Draw(im)
d.text((100,80),'TALENT WOOD FLOORS — BRAND IDENTITY',font=BC(34),fill='#B9793D')
d.text((100,124),'A cleaner take on their original three-gable mark: planked houses, an arched door, warm oak and walnut.',font=MR(30),fill='#6E5A48')
# panel 1: horizontal dark on cream
d.rounded_rectangle((100,200,1300,640),28,fill='#FFFAF2',outline='#E3D3BD',width=2)
h=sv('logo-horizontal-dark.svg',1000); im.paste(h,(150,200+(440-h.height)//2),h)
# panel 2: horizontal light on ink
d.rounded_rectangle((1340,200,2300,640),28,fill='#1C130D')
h=sv('logo-horizontal-light.svg',860); im.paste(h,(1390,200+(440-h.height)//2),h)
# panel 3: stacked dark, stacked light, emblem mono, favicons
d.rounded_rectangle((100,680,560,1240),28,fill='#FFFAF2',outline='#E3D3BD',width=2)
s=sv('logo-stacked-dark.svg',330); im.paste(s,(100+(460-s.width)//2,680+(560-s.height)//2),s)
d.rounded_rectangle((600,680,1060,1240),28,fill='#2A1A11')
s=sv('logo-stacked-light.svg',330); im.paste(s,(600+(460-s.width)//2,680+(560-s.height)//2),s)
d.rounded_rectangle((1100,680,1560,960),28,fill='#FFFFFF',outline='#E3D3BD',width=2)
e=sv('emblem-ink.svg',220); im.paste(e,(1100+(460-220)//2,700),e)
d.rounded_rectangle((1100,980,1560,1240),28,fill='#B9793D')
e=sv('emblem-white.svg',200); im.paste(e,(1100+(460-200)//2,1010),e)
d.rounded_rectangle((1600,680,2300,960),28,fill='#FFFAF2',outline='#E3D3BD',width=2)
d.text((1640,705),'FAVICON / APP ICON',font=BC(26),fill='#B9793D')
x=1640
for sz in (180,96,48,32,16):
    f=Image.open(f'{B}/favicon-{"512" if sz>48 else sz}.png').convert('RGBA').resize((sz,sz),Image.LANCZOS)
    im.paste(f,(x,920-sz),f); x+=sz+40
# palette
d.rounded_rectangle((1600,980,2300,1240),28,fill='#FFFAF2',outline='#E3D3BD',width=2)
pal=[('Espresso','#1C130D'),('Walnut','#3A2418'),('Oak','#B9793D'),('Honey','#DDA65E'),('Linen','#EADBC4'),('Cream','#F6EEE2')]
for i,(n,c) in enumerate(pal):
    x=1630+i*112; d.rounded_rectangle((x,1010,x+96,1120),14,fill=c,outline='#D9C3A1',width=2)
    d.text((x,1132),n,font=BC(24),fill='#3A2418'); d.text((x,1164),c,font=MR(20),fill='#6E5A48')
# type
d.rounded_rectangle((100,1280,2300,1620),28,fill='#2A1A11')
d.text((150,1310),'TYPE',font=BC(26),fill='#DDA65E')
d.text((150,1350),'Fraunces',font=FR(96),fill='#F6EEE2'); d.text((150,1470),'Display: headlines and the wordmark',font=MR(26),fill='#CDB9A0')
d.text((900,1360),'BARLOW CONDENSED',font=BC(72),fill='#DDA65E'); d.text((900,1470),'Labels, eyebrows and the “WOOD FLOORS” line',font=MR(26),fill='#CDB9A0')
d.text((1700,1365),'Manrope',font=MR(72),fill='#F6EEE2'); d.text((1700,1470),'Body copy and buttons',font=MR(26),fill='#CDB9A0')
d.text((150,1560),'Text converted to vector paths · SVG + PNG + ICO kit in /brand · Design preview by RGWebD',font=MR(22),fill='#A8927A')
im.save(f'{B}/brand-sheet.png'); im.save('/workspace/lead5/brand-sheet.png'); print('ok')
