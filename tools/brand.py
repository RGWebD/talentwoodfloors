"""Talent Wood Floors — vector brand kit (RGWebD). Modernized from the three-gable mark on their original site.
Text converted to paths with fontTools; PNG/ICO rendered with cairosvg."""
import os, io
from fontTools.ttLib import TTFont
from fontTools.varLib import instancer
from fontTools.pens.svgPathPen import SVGPathPen
from fontTools.pens.transformPen import TransformPen
import cairosvg
from PIL import Image, ImageDraw, ImageFont
G='/usr/share/fonts/truetype/sand-box/google/'
O=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','brand'); os.makedirs(O,exist_ok=True)
FR=instancer.instantiateVariableFont(TTFont(G+'Fraunces/Fraunces-VariableFont_SOFT,WONK,opsz,wght.ttf'),{'wght':680,'opsz':144,'SOFT':40,'WONK':0})
BC=TTFont(G+'Barlow Condensed/BarlowCondensed-SemiBold.ttf')
WAL='#3A2418'; INK='#1C130D'; OAK='#B9793D'; HON='#DDA65E'; CRM='#F6EEE2'; LIN='#EADBC4'; OAK2='#A9692F'
def text_path(font,s,size,x,y,track=0):
    gs=font.getGlyphSet(); cmap=font.getBestCmap(); upm=font['head'].unitsPerEm; sc=size/upm
    pen=SVGPathPen(gs); cx=0
    for ch in s:
        g=cmap.get(ord(ch))
        if g is None: continue
        gs[g].draw(TransformPen(pen,(sc,0,0,-sc,x+cx,y))); cx+=gs[g].width*sc+track
    return pen.getCommands(), cx-track
def width(font,s,size,track=0): return text_path(font,s,size,0,0,track)[1]
def house(x0,x1,wall,peak,base=172):
    xm=(x0+x1)/2; return f'M{x0} {base}L{x0} {wall}L{xm} {peak}L{x1} {wall}L{x1} {base}Z'
def planks(uid,x0,x1,y0,y1,h=9,cols=(OAK,HON,OAK2),seam=CRM,off=0):
    out=[];r=0;y=y0
    while y<y1:
        out.append(f'<rect x="{x0}" y="{y}" width="{x1-x0}" height="{h}" fill="{cols[r%len(cols)]}"/>')
        out.append(f'<rect x="{x0}" y="{y+h-1.6}" width="{x1-x0}" height="1.6" fill="{seam}"/>')
        step=88; sx=x0+((r*37+off)%step)
        while sx<x1:
            out.append(f'<rect x="{sx}" y="{y}" width="1.6" height="{h}" fill="{seam}"/>'); sx+=step
        y+=h; r+=1
    return ''.join(out)
def emblem(mode='color',fav=False):
    """200x200: three gables (from their original logo) — side houses filled with floor planks, centre house with an arched doorway."""
    sw=14 if fav else 9
    line={'color':WAL,'light':CRM,'white':'#fff','ink':INK}[mode]
    fillc={'color':CRM,'light':INK,'white':'none','ink':'none'}[mode]
    mono=mode in('white','ink')
    P=[]
    L=house(18,82,104,64); R=house(118,182,104,64); C=house(66,134,90,30)
    P.append(f'<defs><clipPath id="cl{mode}{fav}"><path d="{L}"/><path d="{R}"/></clipPath><clipPath id="cc{mode}{fav}"><path d="M86 172L86 116A14 14 0 0 1 114 116L114 172Z"/></clipPath></defs>')
    if not fav:
        for cx in (30,130):  # chimneys, as on the original mark
            P.append(f'<rect x="{cx}" y="{60}" width="10" height="{24}" fill="{line}"/>')
    if mono:
        P.append(f'<g clip-path="url(#cl{mode}{fav})">'+''.join(f'<rect x="10" y="{y}" width="180" height="7" fill="{line}"/>' for y in range(64,172,11))+'</g>')
    else:
        P.append(f'<g clip-path="url(#cl{mode}{fav})">'+planks('p',10,190,58,172,off=0)+'</g>')
    for d in (L,R):
        P.append(f'<path d="{d}" fill="none" stroke="{line}" stroke-width="{sw}" stroke-linejoin="miter"/>')
    P.append(f'<path d="{C}" fill="{fillc}" stroke="{line}" stroke-width="{sw}" stroke-linejoin="miter"/>')
    # arched doorway filled with vertical planks
    if mono:
        P.append(f'<path d="M86 172L86 116A14 14 0 0 1 114 116L114 172Z" fill="{line}"/>')
    else:
        P.append(f'<g clip-path="url(#cc{mode}{fav})">'+''.join(f'<rect x="{86+i*7}" y="96" width="7" height="80" fill="{(OAK,HON,OAK2,OAK)[i]}"/><rect x="{86+i*7+5.6}" y="96" width="1.4" height="80" fill="{CRM}"/>' for i in range(4))+'</g>')
        P.append(f'<path d="M86 172L86 116A14 14 0 0 1 114 116L114 172" fill="none" stroke="{line}" stroke-width="{4 if not fav else 6}"/>')
    P.append(f'<rect x="{10 if not fav else 8}" y="{170}" width="{180 if not fav else 184}" height="{sw+2}" rx="1" fill="{line}"/>')
    return ''.join(P)
def svg(w,h,body,bg=None,vb=None):
    b=f'<rect width="100%" height="100%" fill="{bg}"/>' if bg else ''
    return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="{vb or f"0 0 {w} {h}"}" width="{w}" height="{h}">{b}{body}</svg>'
def wordmark(x,y,main,sub,acc,size=64):
    """TALENT (Fraunces) over a plank rule and WOOD FLOORS (Barlow Condensed, tracked)."""
    tp,tw=text_path(FR,'TALENT',size,x,y,track=size*0.03)
    ssz=size*0.36; track=(tw-width(BC,'WOOD FLOORS',ssz))/10
    sp,sw_=text_path(BC,'WOOD FLOORS',ssz,x,y+size*0.62,track=track)
    rule=f'<rect x="{x}" y="{y+size*0.13}" width="{tw*0.46}" height="{size*0.045}" fill="{acc}"/><rect x="{x+tw*0.49}" y="{y+size*0.13}" width="{tw*0.51}" height="{size*0.045}" fill="{acc}" opacity=".55"/>'
    return f'<path d="{tp}" fill="{main}"/>{rule}<path d="{sp}" fill="{sub}"/>', tw, size*0.62+ssz*0.05
def horizontal(mode):
    main,sub,acc,em={'dark':(INK,WAL,OAK,'color'),'light':(CRM,HON,OAK,'light'),'white':('#fff','#fff','#fff','white'),'ink':(INK,INK,INK,'ink')}[mode]
    wm,tw,_=wordmark(222,118,main,sub,acc,72)
    W=int(222+tw+14)
    return svg(W,200,f'<g>{emblem(em)}</g>{wm}')
def stacked(mode):
    main,sub,acc,em={'dark':(INK,WAL,OAK,'color'),'light':(CRM,HON,OAK,'light'),'white':('#fff','#fff','#fff','white'),'ink':(INK,INK,INK,'ink')}[mode]
    size=64; tw=width(FR,'TALENT',size,size*0.03); W=max(240,int(tw+40))
    wm,_,_=wordmark((W-tw)/2,262,main,sub,acc,size)
    return svg(W,320,f'<g transform="translate({(W-200)/2} 10)">{emblem(em)}</g>{wm}')
def fav_svg(bg=True):
    b=f'<rect x="0" y="0" width="200" height="200" rx="40" fill="{CRM}"/>' if bg else ''
    return svg(200,200,b+f'<g transform="translate(-30 -32) scale(1.3)">'+ (f'<path d="{house(66,134,90,30)}" fill="none" stroke="{WAL}" stroke-width="12"/>')+'</g>')
def fav2():
    # bold single-gable favicon: walnut roof + plank-filled house
    hp=house(30,170,92,22,176)
    pl=planks('f',20,180,80,176,h=24,seam=CRM,off=40)
    return svg(200,200,f'<rect width="200" height="200" rx="44" fill="{INK}"/><defs><clipPath id="fh"><path d="{hp}"/></clipPath></defs><g clip-path="url(#fh)">{pl}</g><path d="{hp}" fill="none" stroke="{CRM}" stroke-width="14" stroke-linejoin="miter"/><path d="M84 176L84 136A16 16 0 0 1 116 136L116 176Z" fill="{INK}"/>'.replace('<rect width="200"','<rect width="200"'))
def write(name,s):
    open(f'{O}/{name}.svg','w').write(s)
def png(s,name,w):
    cairosvg.svg2png(bytestring=s.encode(),write_to=f'{O}/{name}.png',output_width=w)
if __name__=='__main__':
    for m,e in (('color','emblem'),('light','emblem-light'),('white','emblem-white'),('ink','emblem-ink')):
        write(e,svg(200,200,emblem(m)))
    for m in ('dark','light','white','ink'):
        write(f'logo-horizontal-{m}',horizontal(m)); write(f'logo-stacked-{m}',stacked(m))
    png(open(f'{O}/emblem.svg').read(),'emblem-1024',1024)
    png(open(f'{O}/logo-horizontal-dark.svg').read(),'logo-horizontal-dark-1200',1200)
    png(open(f'{O}/logo-horizontal-light.svg').read(),'logo-horizontal-light-1200',1200)
    f=fav2(); write('favicon',f)
    for s in (16,32,48,180,192,512): png(f,f'favicon-{s}',s)
    Image.open(f'{O}/favicon-48.png').save(f'{O}/favicon.ico',sizes=[(16,16),(32,32),(48,48)])
    print('ok')
