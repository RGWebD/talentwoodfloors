"""Talent Wood Floors — curate & export photos to WebP (RGWebD). Sources: Google profile (t/N.jpg), old site via Wayback (wb/)."""
import os
from PIL import Image, ImageFilter, ImageOps
L='/workspace/lead5'; O=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','img')
os.makedirs(O,exist_ok=True)
def save(im,name,maxw=1600,q=80):
    im=ImageOps.exif_transpose(im) if hasattr(im,'getexif') else im
    im=im.convert('RGB')
    if im.width>maxw: im=im.resize((maxw,round(im.height*maxw/im.width)),Image.LANCZOS)
    im.save(f'{O}/{name}.webp','WEBP',quality=q,method=6); print(name,im.size)
G={ # google photo index -> (name, crop box fraction (l,t,r,b) or None)
 1:('stairs-white-risers',None), 2:('stairs-treads-in-progress',None), 3:('stairs-two-tone',None),
 4:('porch-wood-look-tile',(0,0,1,.86)), 6:('bedroom-light-plank',None), 7:('backsplash-white-tile',None),
 8:('living-room-hardwood',None), 10:('hallway-polished-tile',None), 11:('kitchen-blue-mosaic',None),
 12:('patterned-tile-finished',None), 13:('cooktop-mosaic-backsplash',None), 14:('stair-hall-blue-walls',None),
 15:('stairs-from-above',None), 16:('plank-install-spacers',None), 17:('kitchen-range-wall',None),
 18:('foyer-polished-tile',None), 19:('patterned-tile-in-progress',None), 20:('subway-backsplash',None),
 21:('wide-plank-door',None), 22:('stairs-dark-stain',None), 24:('rustic-wide-plank',None),
 26:('open-plan-tan-plank',None), 27:('porch-tile-installing',None), 28:('vaulted-living-room',None),
}
for i,(n,c) in G.items():
    im=ImageOps.exif_transpose(Image.open(f'{L}/t/{i}.jpg'))
    if c: w,h=im.size; im=im.crop((int(c[0]*w),int(c[1]*h),int(c[2]*w),int(c[3]*h)))
    save(im,n)
# hero crops
im=ImageOps.exif_transpose(Image.open(f'{L}/t/28.jpg')); save(im,'hero-vaulted',2000,78)
im=ImageOps.exif_transpose(Image.open(f'{L}/t/24.jpg')); save(im,'hero-m-rustic',1100,78)
# before/after pairs from their original site (each 1142x571 composite, labels baked top corners)
PAIRS={'work1':'ba-hardwood-room','work2':'ba-kitchen-island','work3':'ba-fireplace-room','work4':'ba-shower'}
for src,n in PAIRS.items():
    im=Image.open(f'{L}/wb/{src}.jpg').convert('RGB')
    for half,box in (('before',(2,48,569,569)),('after',(573,48,1140,569))):
        h=im.crop(box).resize((567*2,521*2),Image.LANCZOS).filter(ImageFilter.UnsharpMask(1.6,70,2))
        save(h,f'{n}-{half}',1134,82)
