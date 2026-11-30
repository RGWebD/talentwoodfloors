#!/usr/bin/env python3
"""Talent Wood Floors — demo site generator (RGWebD). Writes the static site to ./docs"""
import json, os, shutil, html, re
from PIL import Image
from data import *
ROOT=os.path.dirname(os.path.abspath(__file__)); OUT=os.path.join(ROOT,'docs')
BASE=os.environ.get('BASE','https://rgwebd.github.io/talentwoodfloors/')
E=lambda s: html.escape(str(s),quote=True)
DESC_SITE='Talent Wood Floors installs hardwood, engineered wood, luxury vinyl plank, laminate and tile floors, plus stairs, backsplashes and shower tile, around Saint Johns and Jacksonville, FL. Rated 5.0 from 99 Google reviews.'
SIZES={}
def isz(n):
    if n not in SIZES: SIZES[n]=Image.open(f'{ROOT}/img/{n}.webp').size
    return SIZES[n]
def img(n,alt,cls='',lazy=True,sizes=None):
    w,h=isz(n); return f'<img src="img/{n}.webp" alt="{E(alt)}" width="{w}" height="{h}"{" loading=\"lazy\" decoding=\"async\"" if lazy else " fetchpriority=\"high\""}{f" class=\"{cls}\"" if cls else ""}>'
ICON={'phone':'<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M22 16.9v3a2 2 0 0 1-2.2 2 19.8 19.8 0 0 1-8.6-3.1 19.5 19.5 0 0 1-6-6A19.8 19.8 0 0 1 2.1 4.2 2 2 0 0 1 4.1 2h3a2 2 0 0 1 2 1.7c.1.9.4 1.8.7 2.7a2 2 0 0 1-.5 2.1L8 9.8a16 16 0 0 0 6 6l1.3-1.3a2 2 0 0 1 2.1-.4c.9.3 1.8.6 2.7.7a2 2 0 0 1 1.7 2z"/></svg>',
 'msg':'<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M21 15a2 2 0 0 1-2 2H7l-4 4V5a2 2 0 0 1 2-2h14a2 2 0 0 1 2 2z"/></svg>',
 'mail':'<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><rect x="2" y="4" width="20" height="16" rx="2"/><path d="m22 6-10 7L2 6"/></svg>',
 'arrow':'<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M5 12h14M13 6l6 6-6 6"/></svg>'}
NAV=[('index.html','Home'),('services.html','Services'),('work.html','Our Work'),('reviews.html','Reviews'),('about.html','About'),('faq.html','FAQ'),('contact.html','Contact')]
STARS='<span class="stars" aria-hidden="true">★★★★★</span>'
def btn_call(cls='',label=None): return f'<a class="btn mag {cls}" href="{TEL}">{ICON["phone"]}<span>{label or "Call "+PHONE}</span></a>'
def btn_est(cls='ghost',label='Free estimate'): return f'<a class="btn mag {cls}" href="contact.html#estimate">{ICON["msg"]}<span>{label}</span></a>'
def schema_biz():
    return {"@context":"https://schema.org","@type":"HomeAndConstructionBusiness","@id":BASE+"#business","name":NAME,"legalName":LEGAL,
     "description":DESC_SITE,"url":BASE,"telephone":"+1-904-521-6652","email":EMAIL,"image":[BASE+"img/hero-vaulted.webp",BASE+"img/living-room-hardwood.webp"],
     "logo":BASE+"brand/emblem-1024.png",
     "address":{"@type":"PostalAddress","addressLocality":"Saint Johns","addressRegion":"FL","addressCountry":"US"},
     "areaServed":[{"@type":"City","name":c+", FL"} for c in ('Saint Johns','Jacksonville','St. Augustine','Ponte Vedra')]+[{"@type":"AdministrativeArea","name":c+", FL"} for c in COUNTIES],
     "openingHoursSpecification":[{"@type":"OpeningHoursSpecification","dayOfWeek":["Monday","Tuesday","Wednesday","Thursday","Friday","Saturday"],"opens":"00:00","closes":"23:59"}],
     "founder":{"@type":"Person","name":"Vitor Bianchi","jobTitle":"Owner"},
     "knowsLanguage":["en","es"],
     "aggregateRating":{"@type":"AggregateRating","ratingValue":"5.0","reviewCount":str(COUNT),"bestRating":"5","worstRating":"1"},
     "review":[{"@type":"Review","author":{"@type":"Person","name":r['n']},"reviewRating":{"@type":"Rating","ratingValue":"5","bestRating":"5"},"reviewBody":r['t'],"publisher":{"@type":"Organization","name":"Google"}} for r in REVIEWS],
     "hasOfferCatalog":{"@type":"OfferCatalog","name":"Flooring and tile services","itemListElement":[{"@type":"Offer","itemOffered":{"@type":"Service","name":s['name'],"url":BASE+"services.html#"+s['id']}} for s in SERVICES]},
     "sameAs":[GMAPS,IG,TT,ANGI,ND]}
def crumbs_ld(title,slug):
    return {"@context":"https://schema.org","@type":"BreadcrumbList","itemListElement":[{"@type":"ListItem","position":1,"name":"Home","item":BASE},{"@type":"ListItem","position":2,"name":title,"item":BASE+slug}]}
def head(title,desc,slug,lds,og='og.jpg'):
    can=BASE+('' if slug=='index.html' else slug)
    ld=''.join(f'<script type="application/ld+json">{json.dumps(x,ensure_ascii=False)}</script>' for x in lds)
    return f'''<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1,viewport-fit=cover">
<title>{E(title)}</title><meta name="description" content="{E(desc)}"><link rel="canonical" href="{can}">
<meta name="theme-color" content="#1C130D"><meta name="robots" content="index,follow">
<meta property="og:type" content="website"><meta property="og:site_name" content="{NAME}"><meta property="og:title" content="{E(title)}"><meta property="og:description" content="{E(desc)}"><meta property="og:url" content="{can}"><meta property="og:image" content="{BASE}{og}"><meta property="og:image:width" content="1200"><meta property="og:image:height" content="630">
<meta name="twitter:card" content="summary_large_image"><meta name="twitter:title" content="{E(title)}"><meta name="twitter:description" content="{E(desc)}"><meta name="twitter:image" content="{BASE}{og}">
<link rel="icon" href="brand/favicon.svg" type="image/svg+xml"><link rel="icon" href="brand/favicon-32.png" sizes="32x32"><link rel="apple-touch-icon" href="brand/favicon-180.png">
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Barlow+Condensed:wght@500;600;700&family=Fraunces:ital,opsz,wght,SOFT@0,9..144,400..800,0..100;1,9..144,400..700,0..100&family=Manrope:wght@400;500;600;700;800&display=swap" rel="stylesheet">
<link rel="stylesheet" href="site.css">{ld}</head>'''
def nav(cur):
    li=''.join(f'<li><a href="{u}"{" aria-current=\"page\"" if u==cur else ""}>{t}</a></li>' for u,t in NAV)
    ml=''.join(f'<a class="ml" href="{u}"{" aria-current=\"page\"" if u==cur else ""}>{t}</a>' for u,t in NAV)
    return f'''<a class="btn" href="#main" style="position:absolute;left:-9999px;top:8px;z-index:500" onfocus="this.style.left='8px'" onblur="this.style.left='-9999px'">Skip to content</a>
<div class="prog" aria-hidden="true"></div>
<header class="nav"><a class="logo" href="index.html" aria-label="{NAME} home"><img src="brand/logo-horizontal-light.svg" alt="{NAME}" width="300" height="72"></a>
<nav aria-label="Main"><ul>{li}</ul></nav><div class="nbtns">{btn_call('', 'Call')}{btn_est('dk','Free estimate')}</div>
<button class="burger" aria-label="Menu" aria-expanded="false" aria-controls="mmenu"><span></span><span></span><span></span></button></header>
<div class="mmenu" id="mmenu">{ml}<div class="ctas">{btn_call()}{btn_est('ghost')}</div></div>'''
def footer():
    pl=''.join(f'<li><a href="{u}">{t}</a></li>' for u,t in NAV)
    sv=''.join(f'<li><a href="services.html#{s["id"]}">{E(s["name"])}</a></li>' for s in SERVICES)
    return f'''<footer class="foot"><div class="wrap"><div class="fgrid">
<div><a class="flogo" href="index.html"><img src="brand/logo-stacked-light.svg" alt="{NAME}" width="240" height="320" loading="lazy" style="height:150px"></a>
<p>Flooring and tile installation by Vitor Bianchi and crew. Based in Saint Johns, FL, serving the Jacksonville area.</p>
<p>{STARS} <b>5.0</b> · 99 Google reviews</p></div>
<div><h4>Pages</h4><ul>{pl}</ul></div><div><h4>Services</h4><ul>{sv}</ul></div>
<div><h4>Get in touch</h4><ul><li><a href="{TEL}">{PHONE}</a></li><li><a href="mailto:{EMAIL}">{EMAIL}</a></li><li>Service area: Saint Johns, Jacksonville &amp; NE Florida</li><li>Mon–Sat: open 24 hours (as listed on Google)<br>Sunday: closed</li></ul>
<p style="margin-top:14px"><a href="{GMAPS}" rel="noopener" target="_blank">Google</a> · <a href="{IG}" rel="noopener" target="_blank">Instagram</a> · <a href="{TT}" rel="noopener" target="_blank">Thumbtack</a> · <a href="{ND}" rel="noopener" target="_blank">Nextdoor</a></p></div>
</div><div class="fbot"><span>© <span class="yr">2026</span> {LEGAL}. All rights reserved.</span><span>Photos: the business’s Google profile (customer photos) and original website.</span><span>Design preview by RGWebD</span></div></div></footer>
<div class="mbar">{btn_call('', 'Call now')}{btn_est('dk','Estimate')}</div>
<div class="demo" role="note">Design preview by <a href="https://github.com/RGWebD" rel="noopener" target="_blank">RGWebD</a><button aria-label="Dismiss preview note">✕</button></div>
<script src="site.js" defer></script></body></html>'''
def page(slug,title,desc,body,lds,cur=None):
    return head(title,desc,slug,lds)+'<body>'+nav(cur or slug)+'<main id="main">'+body+'</main>'+footer()
def phero(eyebrow,h1,lead,im,alt,title,extra=''):
    return f'''<section class="phero"><div class="wrap"><div><div class="crumbs"><a href="index.html">Home</a> / {E(title)}</div>
<div class="eyebrow">{eyebrow}</div><h1 class="split">{h1}</h1><p class="lead">{lead}</p>{extra}</div>
<div class="pframe"><div class="pin">{img(im,alt,lazy=False)}</div></div></div></section>'''
def ba(n,cap,src=True,first=False):
    return f'''<div><div class="ba"><img src="img/{n}-after.webp" alt="After: {E(cap)}" width="1134" height="1042" loading="lazy"><img class="bab" src="img/{n}-before.webp" alt="Before: {E(cap)}" width="1134" height="1042" loading="lazy">
<div class="bah"></div><span class="bal l">Before</span><span class="bal r">After</span><input type="range" min="0" max="100" value="50" aria-label="Drag to compare before and after: {E(cap)}"></div>
<div class="bacap"><span>{E(cap)}</span>{'<a class="chip" href="'+WAYBACK+'" rel="noopener" target="_blank">From their original site</a>' if src else ''}</div></div>'''
def initials(n): return ''.join(w[0] for w in n.split()[:2]).upper()
def qcard(r,full=True):
    return f'''<article class="qcard"><blockquote>{E(r['t'])}</blockquote><div class="who"><span class="av" aria-hidden="true">{initials(r['n'])}</span><div><b>{E(r['n'])}</b> {STARS}<br><span class="rmeta">{E(r['meta'])} · Google review · {E(r['k'])}</span></div></div></article>'''
def cta(h,p):
    return f'''<section class="sec cta" data-p><div class="gw" aria-hidden="true">Talent</div><div class="wrap"><div class="eyebrow">Free estimates</div><h2 class="split">{h}</h2><p>{p}</p>
<a class="bigphone" href="{TEL}">{PHONE}</a><div class="ctas">{btn_call('xl','Call now')}{btn_est('ghost xl','Request an estimate')}</div></div></section>'''
def svcmarq():
    items=['Hardwood','Engineered wood','Luxury vinyl plank','Laminate','Tile floors','Tile removal','Stairs','Backsplashes','Shower tile','Baseboards &amp; quarter round']
    s=''.join(f'<span>{i}</span>' for i in items)
    return f'<div class="marq" aria-label="Services"><div class="mt">{s}<span aria-hidden="true" style="display:contents">{s}</span></div></div>'
def trust():
    return f'''<div class="trust">{STARS}<b>5.0</b><small>99 Google reviews</small><span class="sep"></span><span class="status" role="status">Taking calls now · Mon–Sat</span></div>'''
# ---------------- pages ----------------
def home():
    ld=[schema_biz(),{"@context":"https://schema.org","@type":"WebSite","name":NAME,"url":BASE}]
    board=[('sw-hard','Hardwood &amp; engineered','Real wood, aligned and fitted tight','living-room-hardwood','Living room with a warm medium-brown wood plank floor','Wood floors and engineered hardwood, one room or the whole house.',SERVICES[0]['q']),
           ('sw-lvp','Luxury vinyl &amp; laminate','LVP, LVT, laminate, bamboo','bedroom-light-plank','Bedroom with pale wood-look plank flooring','Tough, good-looking plank floors with baseboards and quarter round to finish.',SERVICES[1]['q']),
           ('sw-tile','Tile floors','Porcelain, ceramic, patterned','foyer-polished-tile','Foyer with a large polished tile floor','Tile installation and old-tile removal, two of their most-mentioned review topics.',SERVICES[3]['q']),
           ('sw-stairs','Stairs','Treads &amp; stair coverings','stairs-white-risers','Staircase with wood-look treads and white risers','Stairs that match the new floors, light, dark or two-tone.',('Talent Wood Floors did a fantastic job installing laminate floors and stair coverings!!!','D Alberts, Google')),
           ('sw-back','Backsplash &amp; shower tile','Kitchens and baths','backsplash-white-tile','Espresso cabinets over a white tile backsplash','Backsplashes out and in, often in a couple of days, plus tiled showers.',SERVICES[5]['q'])]
    tabs=''.join(f'<button class="swb" role="tab" id="tab{i}" aria-controls="fig{i}" aria-selected="{str(i==0).lower()}" tabindex="{0 if i==0 else -1}"><span class="swatch {c}" aria-hidden="true"></span><span><b>{t}</b><small>{s}</small></span></button>' for i,(c,t,s,*_) in enumerate(board))
    figs=''.join(f'<figure role="tabpanel" id="fig{i}" aria-labelledby="tab{i}" class="{"on" if i==0 else ""}">{img(im,alt)}<figcaption><p>{p}</p><q>{E(q[0])}</q><span>{E(q[1])}</span></figcaption></figure>' for i,(c,t,s,im,alt,p,q) in enumerate(board))
    short=[REVIEWS[6],REVIEWS[3],REVIEWS[7],REVIEWS[0]]
    slides=''.join(f'<div class="slide">{qcard(r)}</div>' for r in short)
    dots=''.join(f'<button aria-label="Show review {i+1}"></button>' for i in range(len(short)))
    planks=''.join('<i></i>' for _ in range(7))
    body=f'''<div class="intro" aria-hidden="true">{planks}<img class="ie" src="brand/logo-stacked-light.svg" alt=""></div>
<section class="hero"><div class="hph"><picture><source media="(max-width:860px)" srcset="img/hero-m-rustic.webp"><img src="img/hero-vaulted.webp" alt="Bright vaulted living room with a wide-plank floor running to tall windows" width="2000" height="1500" fetchpriority="high"></picture></div>
<div class="hshade"></div><div class="hplanks" aria-hidden="true">{planks}</div><div class="bigword" aria-hidden="true">Floors</div>
<div class="wrap hin"><div class="eyebrow">Flooring &amp; tile · Saint Johns, FL</div>
<h1 class="split">Floors laid with real <em>talent.</em></h1>
<p class="lead">Hardwood, luxury vinyl plank, laminate and tile, plus stairs, backsplashes and showers. Installed by Vitor Bianchi and his crew, with careful prep, a tight fit and a clean house at the end of each day.</p>
<div class="ctas">{btn_call('xl')}{btn_est('ghost xl','Get a free estimate')}</div>{trust()}</div></section>
{svcmarq()}
<section class="sec"><div class="wrap"><div class="eyebrow">Pick your floor</div><h2 class="split">One crew for wood, vinyl, <em>tile</em> and stairs.</h2>
<p class="lead mut">Tap a sample to see real work from their customers’ homes.</p>
<div class="board"><div class="sw" role="tablist" aria-label="Floor types" aria-orientation="vertical">{tabs}</div><div class="stage">{figs}</div></div>
<p style="margin-top:28px"><a class="btn dk" href="services.html">All services {ICON["arrow"]}</a></p></div></section>
<section class="sec linen"><div class="wrap bahome"><div class="rv">{ba(*BA[0])}</div>
<div class="rv" data-d="1"><div class="eyebrow">Before &amp; after</div><h2 class="split">Drag the plank. See the <em>difference.</em></h2>
<p class="lead mut">These before-and-after shots come straight from Talent Wood Floors’ original website. They’re the same room, from the same angle, before and after.</p>
<p class="mut">There are three more on the work page, along with photos their customers posted on Google.</p><a class="btn dk" href="work.html">See our work {ICON["arrow"]}</a></div></div></section>
<section class="sec dark"><div class="wrap"><div class="eyebrow">By the numbers</div><h2 class="split">Five stars, <em>every</em> time.</h2>
<div class="stats"><div class="stat"><span class="n" data-count="5.0" data-dec="1">5.0</span><span class="l">Google rating</span><small>All 99 reviews are 5-star</small></div>
<div class="stat"><span class="n" data-count="99">99</span><span class="l">Google reviews</span><small>And counting</small></div>
<div class="stat"><span class="n" data-count="21">21</span><span class="l">Reviews mention cleanliness</span><small>Google review topic</small></div>
<div class="stat"><span class="n" data-count="4">4</span><span class="l">Nextdoor Neighborhood Favorite</span><small>2021, 2023, 2024 &amp; 2025, as published</small></div></div></div></section>
<section class="sec linen"><div class="wrap"><div class="rvhead"><div><div class="eyebrow">Reviews</div><h2 class="split">In their <em>own</em> words.</h2></div><a class="btn dk" href="reviews.html">Read all reviews {ICON["arrow"]}</a></div>
<div class="car" aria-roledescription="carousel" aria-label="Customer reviews"><div style="overflow:hidden;border-radius:26px"><div class="ctrack">{slides}</div></div>
<div class="cnav"><button class="prev" aria-label="Previous review">←</button><button class="next" aria-label="Next review">→</button><div class="dots">{dots}</div></div></div></div></section>
<section class="sec"><div class="wrap"><div class="eyebrow">Explore</div><h2 class="split">Take a <em>look</em> around.</h2>
<div class="cards"><a class="tcard rv" href="services.html">{img('plank-install-spacers','Wood-look planks mid-install with red spacers')}<span class="arr">↗</span><span class="tct"><b>Services</b><span>Seven ways they redo a home</span></span></a>
<a class="tcard rv" data-d="1" href="work.html">{img('patterned-tile-finished','Black-and-white patterned tile floor')}<span class="arr">↗</span><span class="tct"><b>Our Work</b><span>Before-and-afters and a gallery</span></span></a>
<a class="tcard rv" data-d="2" href="about.html">{img('stair-hall-blue-walls','Staircase and hallway with dark wood-look floors')}<span class="arr">↗</span><span class="tct"><b>About</b><span>Vitor and his crew</span></span></a>
<a class="tcard rv" data-d="3" href="faq.html">{img('wide-plank-door','Wide-plank floor meeting a white door')}<span class="arr">↗</span><span class="tct"><b>FAQ</b><span>Estimates, materials, areas</span></span></a></div></div></section>
{cta('Ready for floors you’ll <em>love?</em>','Call for a free estimate. Tell them the rooms and the look you want, and Vitor will take it from there.')}'''
    return page('index.html',f'{NAME} | Hardwood, LVP & Tile Installation, Saint Johns & Jacksonville FL',DESC_SITE,body,ld)
def services():
    sec=''
    for i,s in enumerate(SERVICES):
        pts=''.join(f'<li>{E(p)}</li>' for p in s['pts'])
        sec+=f'''<article class="svc" id="{s['id']}"><div class="sph rv">{img(s['img'],s['alt'])}<span class="num">{i+1:02d} / {len(SERVICES):02d}</span></div>
<div class="rv" data-d="1"><div class="eyebrow">Service</div><h2>{E(s['name'])}</h2><p class="lead">{E(s['lead'])}</p><ul>{pts}</ul>
<blockquote>“{E(s['q'][0])}”<cite>{E(s['q'][1])}</cite></blockquote><p class="src">Source: {E(s['src'])}</p></div></article>'''
    steps=''.join(f'<div class="step"><span class="dot">{i+1}</span><h3>{E(t)}</h3><p>{E(d)}</p></div>' for i,(t,d) in enumerate(PROCESS))
    ld=[schema_biz(),crumbs_ld('Services','services.html')]+[{"@context":"https://schema.org","@type":"Service","name":s['name'],"serviceType":s['name'],"provider":{"@id":BASE+"#business"},"areaServed":"Saint Johns, Jacksonville and Northeast Florida","url":BASE+"services.html#"+s['id']} for s in SERVICES]
    body=phero('Services','Wood, vinyl, tile and <em>stairs.</em>','Here’s what Vitor and his crew install, described in their own words and their customers’.','plank-install-spacers','Wood-look planks mid-install with red spacers along the wall','Services')
    body+=svcmarq()+f'<section class="sec" style="padding-top:30px"><div class="wrap">{sec}</div></section>'
    body+=f'''<section class="sec dark"><div class="wrap"><div class="eyebrow">How it works</div><h2 class="split">Four stages, <em>their</em> way.</h2>
<p class="lead mut">These are the stage names from Talent Wood Floors’ original website. The details come from customer reviews.</p><div class="tl"><div class="rail" aria-hidden="true"><i></i></div>{steps}</div></div></section>'''
    body+=cta('Tell them about your <em>project.</em>','Wood, LVP, laminate, tile, stairs or a backsplash. One call covers it all.')
    return page('services.html',f'Flooring Services: Hardwood, LVP, Laminate, Tile & Stairs | {NAME}','Hardwood and engineered wood, luxury vinyl plank and tile, laminate, tile floors and removal, stairs, backsplashes and shower tile from Talent Wood Floors in Saint Johns, FL.',body,ld)
def work():
    bas=''.join(f'<div class="rv">{ba(n,c)}</div>' for n,c in BA)
    pairs=''.join(f'<div class="pair rv"><figure>{img(a,"During: "+c)}<figcaption>During</figcaption></figure><figure>{img(b,"After: "+c)}<figcaption>After</figcaption></figure><p>{E(c)}</p></div>' for a,b,c in PAIRS)
    gi=''.join(f'<button class="gi" data-tags="{t}" data-full="img/{n}.webp">{img(n,a)}<span>{E(a)}</span></button>' for n,t,a in GALLERY)
    fl=''.join(f'<button data-f="{f}" aria-pressed="{str(f=="all").lower()}">{l}</button>' for f,l in [('all','All'),('wood','Wood &amp; plank'),('tile','Tile'),('stairs','Stairs'),('backsplash','Backsplash'),('progress','In progress')])
    ld=[schema_biz(),crumbs_ld('Our Work','work.html'),{"@context":"https://schema.org","@type":"ImageGallery","name":f"{NAME} project photos","image":[BASE+f"img/{n}.webp" for n,_,_ in GALLERY]}]
    body=phero('Our work','The proof is in the <em>planks.</em>','Real before-and-afters from their original website, plus photos their customers posted on Google. There’s no stock photography anywhere on this site.','rustic-wide-plank','Rustic wide-plank brown wood floor running down a hallway','Our Work')
    body+=f'''<section class="sec linen"><div class="wrap"><div class="eyebrow">Before &amp; after</div><h2 class="split">Drag to <em>compare.</em></h2><p class="lead mut">Each pair is the same room from the same angle, published by Talent Wood Floors on their original site. Drag the handle, or use the arrow keys.</p>
<div class="bagrid" style="margin-top:40px">{bas}</div></div></section>
<section class="sec"><div class="wrap"><div class="eyebrow">During &amp; after</div><h2 class="split">Same job, <em>two</em> moments.</h2><p class="lead mut">Customers photographed these while the work was going on and again once it was finished.</p><div class="pairs">{pairs}</div></div></section>
<section class="sec linen"><div class="wrap"><div class="eyebrow">Gallery</div><h2 class="split">From customers’ <em>homes.</em></h2><p class="lead mut">These photos were posted to the Talent Wood Floors Google profile, mostly by reviewers. Tap any photo to see it larger.</p>
<div class="filters" data-for="gal" role="group" aria-label="Filter photos">{fl}</div><div class="gal" id="gal">{gi}</div></div></section>
<div class="tlb" role="dialog" aria-modal="true" aria-label="Photo viewer" aria-hidden="true"><button class="tx" aria-label="Close">✕</button><button class="tp" aria-label="Previous photo">←</button><figure style="margin:0"><img alt=""><p></p></figure><button class="tn" aria-label="Next photo">→</button></div>
{cta('Want a floor like <em>these?</em>','Call for a free estimate. Bring photos of what you like and they’ll talk you through the options.')}'''
    return page('work.html',f'Our Work: Before & After Flooring Photos | {NAME}','Before-and-after flooring and tile photos and a gallery of customer projects from Talent Wood Floors in Saint Johns and Jacksonville, FL.',body,ld)
def reviews():
    cards=''.join(qcard(r) for r in REVIEWS)
    oth=''.join(f'<article class="qcard"><blockquote>{E(o["t"])}</blockquote><div class="who"><span class="av" aria-hidden="true">{initials(o["n"])}</span><div><b>{E(o["n"])}</b><br><span class="rmeta">Excerpt from <a href="{o["url"]}" rel="noopener" target="_blank">{o["src"]}</a></span></div></div></article>' for o in OTHER)
    ld=[schema_biz(),crumbs_ld('Reviews','reviews.html')]
    body=phero('Reviews',f'5.0 stars from <em>99</em> reviews.','Every one of their Google reviews is five stars. Here are eight of them, quoted word for word.','wide-plank-door','Close-up of a wide-plank wood floor meeting a white door','Reviews',
      extra=f'<div class="trust" style="margin-top:6px">{STARS}<b>5.0</b><small>99 Google reviews</small></div>')
    body+=f'''<section class="sec"><div class="wrap"><div class="rvhead"><div><div class="eyebrow">Google reviews</div><h2 class="split">What customers <em>say.</em></h2></div><a class="btn dk" href="{GMAPS}" rel="noopener" target="_blank">See all on Google {ICON["arrow"]}</a></div>
<div class="rgrid" style="margin-top:40px">{cards}</div></div></section>
<section class="sec linen"><div class="wrap"><div class="eyebrow">Elsewhere</div><h2 class="split">Five stars on <em>other</em> sites too.</h2>
<div class="stats" style="margin-top:30px;grid-template-columns:repeat(3,1fr)"><div class="stat" style="background:var(--wal2)"><span class="n" data-count="35">35</span><span class="l">Thumbtack reviews · 5.0</span><small>Top Pro 2019, as published</small></div>
<div class="stat" style="background:var(--wal2)"><span class="n" data-count="7">7</span><span class="l">Angi reviews · 5.0</span><small>As published on Angi</small></div>
<div class="stat" style="background:var(--wal2)"><span class="n" data-count="4">4</span><span class="l">Nextdoor Neighborhood Favorite</span><small>2021, 2023, 2024 &amp; 2025</small></div></div>
<div class="rgrid" style="margin-top:40px">{oth}</div><p class="note">Counts and awards are as published on each site (November 2026). Please confirm before relying on them.</p></div></section>
{cta('Join the <em>99.</em>','Call for a free estimate and see why every Google review is five stars.')}'''
    return page('reviews.html',f'Reviews: 5.0 Stars from 99 Google Reviews | {NAME}','Talent Wood Floors is rated 5.0 from 99 Google reviews. Read customer reviews about their hardwood, LVP, laminate, tile and backsplash work.',body,ld)
def radar(dark=True):
    rings=''.join(f'<span class="ring" style="--i:{i}%"></span>' for i in (6,18,30,42))
    pls=''.join(f'<span class="pl{" home" if h else ""}" style="left:{x}%;top:{y}%">{E(n)}</span>' for n,x,y,h in AREAS)
    return f'<div><div class="radar" aria-hidden="true">{rings}<span class="sweep"></span><span class="ctr"></span>{pls}</div><p class="rnote">Stylized graphic, not to scale</p></div>'
WHY='''<section class="sec linen"><div class="wrap"><div class="eyebrow">Why homeowners pick them</div><h2 class="split">Local craft that beats the <em>big box.</em></h2>
<div class="why"><div class="wcard rv"><span class="wn">01 · PREP</span><h3>Done the correct way</h3><p>“Floor prep is key and they really work hard to make sure the floor is perfect.” Reviewers keep coming back to the prep and the details.</p></div>
<div class="wcard rv" data-d="1"><span class="wn">02 · TALK</span><h3>Kept in the loop</h3><p>Quick replies, honest advice and no pressure. One reviewer had “no unexpected costs” and was kept informed every step of the way.</p></div>
<div class="wcard rv" data-d="2"><span class="wn">03 · CLEAN</span><h3>Live in your home</h3><p>Crews clean up after each day, so whole-house jobs don’t mean living in chaos. Cleanliness comes up in 21 of their Google reviews.</p></div></div></div></section>
'''
def about():
    ld=[schema_biz(),crumbs_ld('About','about.html'),{"@context":"https://schema.org","@type":"AboutPage","name":f"About {NAME}","url":BASE+"about.html"}]
    body=phero('About','Vitor, his crew and a love of the <em>craft.</em>','Talent Wood Floors is a small, hands-on flooring company. The owner is on the job, and the crew treats your home like their own.','stair-hall-blue-walls','Staircase and hallway with dark wood-look floors and blue walls','About')
    body+=f'''<section class="sec"><div class="wrap story"><div class="collage" data-p><figure class="c1">{img('plank-install-spacers','Wood-look planks mid-install with red spacers along the wall')}</figure><figure class="c2">{img('stairs-treads-in-progress','Staircase mid-install with bare wood treads')}</figure></div>
<div class="rv"><div class="eyebrow">Our story</div><h2 class="split">“We just love <em>what we do.</em>”</h2>
<p class="lead">That line comes from their Thumbtack profile: <q>Every job is different. We like to meet new people and transform their house and see a very happy face when we are done.</q></p>
<p>Owner Vitor Bianchi started Talent Wood Floors after years of installing floors. His original website described “more than 12 years of experience in floor installation,” and one customer mentions the flooring installs he has done on military bases across the East Coast. The company was incorporated in Florida in 2018 as {LEGAL}.</p>
<p>Today customers know him as Vitor, Vic or Victor. He works alongside his crew, and one reviewer mentions his father working with him. Homeowners keep mentioning the same things: honest advice, careful prep and a house that’s clean at the end of each day.</p>
<div class="facts"><div class="fact"><div><b>Owner: Vitor Bianchi</b>Owner and company president, working alongside his crew<br><a class="chip" href="{WAYBACK}" rel="noopener" target="_blank">From their original site</a> <a class="chip" href="{SUNBIZ_PAGE}" rel="noopener" target="_blank">Florida Sunbiz record</a></div></div>
<div class="fact"><div><b>12+ years installing floors</b>As stated on their original website (©2019)<br><span class="chip">From their site</span></div></div>
<div class="fact"><div><b>Se habla español</b>Spanish spoken, as listed on Angi<br><span class="chip warn">As published, please confirm</span></div></div></div></div></div></section>
'''+WHY+f'''<section class="sec dark"><div class="wrap"><div class="eyebrow">How they work</div><h2 class="split">Planning to <em>“Customer Happy.”</em></h2><div class="tl"><div class="rail" aria-hidden="true"><i></i></div>{''.join(f'<div class="step"><span class="dot">{i+1}</span><h3>{E(t)}</h3><p>{E(d)}</p></div>' for i,(t,d) in enumerate(PROCESS))}</div></div></section>
<section class="sec dark" style="background:var(--ink)"><div class="wrap radar-wrap"><div><div class="eyebrow">Where they work</div><h2 class="split">Based in Saint Johns, working across <em>NE Florida.</em></h2>
<p class="lead mut">Talent Wood Floors comes to you. The business is registered in Saint Johns, and their published reviews come from homeowners in Jacksonville, St. Augustine and Ponte Vedra.</p>
<div class="cchips">{''.join(f'<span class="chip">{c}</span>' for c in COUNTIES)}</div><p class="mut" style="font-size:15px">Not sure if you’re in range? Call <a href="{TEL}">{PHONE}</a>.</p></div>{radar()}</div></section>
{cta('Meet Vitor at your <em>estimate.</em>','Call to book a free on-site estimate.')}'''
    return page('about.html',f'About Talent Wood Floors | Vitor Bianchi, Saint Johns FL Flooring','Meet Talent Wood Floors: owner Vitor Bianchi and crew, flooring and tile installers based in Saint Johns, FL, serving Jacksonville, St. Augustine and Ponte Vedra.',body,ld)
def faq():
    items=''.join(f'<details class="rv"><summary>{E(q)}</summary><div class="fa">{E(a)}</div></details>' for q,a in FAQ)
    ld=[schema_biz(),crumbs_ld('FAQ','faq.html'),{"@context":"https://schema.org","@type":"FAQPage","mainEntity":[{"@type":"Question","name":q,"acceptedAnswer":{"@type":"Answer","text":a}} for q,a in FAQ]}]
    body=phero('FAQ','Good questions, <em>straight</em> answers.','Estimates, materials, clean-up and service area. Every answer comes from their listings and reviews.','hallway-polished-tile','Long hallway with a polished light tile floor','FAQ')
    body+=f'<section class="sec"><div class="wrap"><div class="faq">{items}</div></div></section>'
    body+=cta('Still have a <em>question?</em>','Call and ask. That’s the quickest way to get an answer.')
    return page('faq.html',f'Flooring FAQ: Estimates, Materials & Service Area | {NAME}','Answers about free estimates, flooring types, tile removal, buying your own materials, clean-up and service area for Talent Wood Floors in Saint Johns, FL.',body,ld)
def contact():
    days=['Monday','Tuesday','Wednesday','Thursday','Friday','Saturday','Sunday']
    rows=''.join(f'<tr data-d="{(i+1)%7}"><td>{d}</td><td>{"Open 24 hours" if i<6 else "Closed"}</td></tr>' for i,d in enumerate(days))
    types=['Hardwood / engineered','Luxury vinyl (LVP)','Laminate','Tile floor','Tile removal','Stairs','Backsplash','Shower / bath tile']
    pt=''.join(f'<label><input type="checkbox" name="ptype" value="{E(t)}"><span>{E(t)}</span></label>' for t in types)
    ld=[schema_biz(),crumbs_ld('Contact','contact.html'),{"@context":"https://schema.org","@type":"ContactPage","name":f"Contact {NAME}","url":BASE+"contact.html"}]
    body=phero('Contact','Let’s talk <em>floors.</em>',f'Calling is the fastest way to reach them. You can also fill in the form below, and it writes a text or email for you to send.','open-plan-tan-plank','Open kitchen and living area with new tan plank flooring','Contact',
      extra=f'<div class="ctas">{btn_call("xl")}</div>')
    body+=f'''<section class="sec"><div class="wrap cgrid"><div class="ccard rv"><div class="eyebrow">Call</div><a class="bigphone" href="{TEL}">{PHONE}</a><span class="status" role="status">Taking calls now · Mon–Sat</span>
<table class="hours" aria-label="Hours"><tbody>{rows}</tbody></table><p class="mut" style="font-size:14px">Hours as listed on their Google profile. Call to schedule your estimate.</p>
<p style="margin:18px 0 6px"><b>Email</b><br><a href="mailto:{EMAIL}">{EMAIL}</a></p><p class="mut" style="font-size:14px">This email is listed on their original website and Nextdoor page.</p>
<p style="margin-top:18px"><b>Service area</b><br>Saint Johns, Jacksonville, St. Augustine, Ponte Vedra and nearby. They come to you, so there’s no showroom.</p></div>
<form class="form rv" id="estimate" data-d="1" novalidate><div class="eyebrow">Free estimate</div><h2 style="font-size:clamp(30px,3.4vw,44px)">Tell them about the <em>job.</em></h2>
<div class="row"><div><label for="fname">Name</label><input id="fname" name="fname" autocomplete="name"></div><div><label for="fphone">Phone</label><input id="fphone" name="fphone" type="tel" autocomplete="tel"></div></div>
<label for="farea">Neighborhood or city</label><input id="farea" name="farea" placeholder="e.g. Saint Johns, Mandarin, Ponte Vedra">
<label id="ptl">Project (pick any)</label><div class="ptype" role="group" aria-labelledby="ptl">{pt}</div>
<div class="row"><div><label for="fsize">Rooms or approx. sq ft</label><input id="fsize" name="fsize" placeholder="e.g. 3 bedrooms, ~900 sq ft"></div><div><label for="fwhen">Timing</label><select id="fwhen" name="fwhen"><option value="">Choose…</option><option>As soon as possible</option><option>Within a month</option><option>1–3 months</option><option>Just pricing for now</option></select></div></div>
<label for="fmsg">Details</label><textarea id="fmsg" name="fmsg" placeholder="Current floor, the look you want, whether you have materials…"></textarea>
<div class="ctas"><a class="btn" id="f-sms" href="{SMS}">{ICON["msg"]}<span>Send as text</span></a><a class="btn dk" id="f-mail" href="mailto:{EMAIL}">{ICON["mail"]}<span>Send as email</span></a><a class="btn ghost" id="f-wa" href="{WA}" rel="noopener" target="_blank"><span>WhatsApp</span></a></div>
<div class="preview" aria-live="polite"></div>
<p class="note">Nothing gets sent from this page. The buttons open your own texting, email or WhatsApp app with the message already written. We haven’t confirmed this number takes texts, so if you don’t hear back, give them a call.</p></form></div></section>
<section class="sec dark"><div class="wrap radar-wrap"><div><div class="eyebrow">Service area</div><h2 class="split">They come to <em>you.</em></h2><p class="lead mut">The business is based in Saint Johns, FL. Their published reviews come from Jacksonville, St. Augustine and Ponte Vedra.</p><div class="cchips">{''.join(f'<span class="chip">{c}</span>' for c in COUNTIES)}</div></div>{radar()}</div></section>'''
    return page('contact.html',f'Contact & Free Estimate | {NAME}, Saint Johns FL','Call Talent Wood Floors at (904) 521-6652 for a free flooring estimate in Saint Johns, Jacksonville, St. Augustine and Ponte Vedra, FL.',body,ld)
def e404():
    base=BASE.replace('https://rgwebd.github.io','')
    return f'''<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>Page not found | {NAME}</title><meta name="robots" content="noindex">
<link rel="icon" href="{base}brand/favicon.svg" type="image/svg+xml"><link href="https://fonts.googleapis.com/css2?family=Barlow+Condensed:wght@600&family=Fraunces:opsz,wght,SOFT@9..144,600..800,0..100&family=Manrope:wght@400;700&display=swap" rel="stylesheet"><link rel="stylesheet" href="{base}site.css"></head>
<body><main class="e404"><div><img src="{base}brand/emblem-light.svg" alt="{NAME}" width="120" height="120" style="margin:0 auto 10px"><div class="big">404</div><h1 style="font-size:clamp(32px,5vw,56px)">This plank’s <em>missing.</em></h1><p>We couldn’t find that page. Try the homepage, or give them a call.</p>
<div class="ctas" style="justify-content:center"><a class="btn" href="{base}">Back to home</a><a class="btn ghost" href="{TEL}">Call {PHONE}</a></div></div></main></body></html>'''
def llms():
    sv='\n'.join(f"- {s['name']}: {s['lead']}" for s in SERVICES)
    rv='\n'.join(f"- {r['n']} (5 stars): \"{r['t'][:220]}{'…' if len(r['t'])>220 else ''}\"" for r in REVIEWS[:5])
    return f"""# {NAME}

> {DESC_SITE}

## Key facts
- Business: {NAME} (Florida corporation {LEGAL}, incorporated 2018, per Sunbiz)
- Category: Wood floor installation service. Service-area business with no showroom; based in Saint Johns, FL 32259
- Owner: Vitor Bianchi (named on their original website; President on the Florida Sunbiz record)
- Phone: {PHONE}
- Email: {EMAIL} (listed on their original website and Nextdoor)
- Hours (as listed on Google): Monday to Saturday open 24 hours; Sunday closed
- Rating: 5.0 from 99 Google reviews (all 5-star). Thumbtack 5.0 (35 reviews, Top Pro 2019) and Angi 5.0 (7), as published
- Nextdoor: Neighborhood Favorite 2021, 2023, 2024 and 2025 (as published)
- Free estimates (original website and Angi). Se habla español (Angi, please confirm)
- Service area: Saint Johns, Jacksonville, St. Augustine, Ponte Vedra (St. Johns and Duval counties)

## Services
{sv}

## Selected reviews (Google)
{rv}

## Pages
- Home: {BASE}
- Services: {BASE}services.html
- Our Work (before/after + gallery): {BASE}work.html
- Reviews: {BASE}reviews.html
- About: {BASE}about.html
- FAQ: {BASE}faq.html
- Contact / free estimate: {BASE}contact.html

## Profiles
- Google: {GMAPS}
- Instagram: {IG}
- Thumbtack: {TT}
- Angi: {ANGI}
- Nextdoor: {ND}

Note: This is a design preview by RGWebD. The listed website talentwoodfloors.com was not loading in November 2026.
"""
def og():
    im=Image.open(f'{ROOT}/img/hero-vaulted.webp').convert('RGB')
    w,h=im.size; tw=1200; th=630; sc=max(tw/w,th/h); im=im.resize((int(w*sc),int(h*sc)),Image.LANCZOS)
    x=(im.width-tw)//2; y=int((im.height-th)*0.6); im=im.crop((x,y,x+tw,y+th))
    from PIL import ImageDraw
    ov=Image.new('RGBA',(tw,th)); d=ImageDraw.Draw(ov)
    for i in range(tw):
        a=int(235*max(0,1-i/760)); d.line([(i,0),(i,th)],fill=(28,19,13,a))
    im=Image.alpha_composite(im.convert('RGBA'),ov)
    import cairosvg, io
    lg=Image.open(io.BytesIO(cairosvg.svg2png(url=f'{ROOT}/brand/logo-stacked-light.svg',output_width=330))).convert('RGBA')
    im.alpha_composite(lg,(70,(th-lg.height)//2))
    im.convert('RGB').save(f'{OUT}/og.jpg',quality=86)
def main():
    if os.path.exists(OUT):
        for f in os.listdir(OUT):
            p=os.path.join(OUT,f); shutil.rmtree(p) if os.path.isdir(p) else os.remove(p)
    os.makedirs(OUT,exist_ok=True)
    shutil.copytree(f'{ROOT}/img',f'{OUT}/img'); os.makedirs(f'{OUT}/brand')
    for f in os.listdir(f'{ROOT}/brand'):
        if f.endswith(('.svg','.png','.ico')): shutil.copy(f'{ROOT}/brand/{f}',f'{OUT}/brand/{f}')
    shutil.copy(f'{ROOT}/brand/favicon.ico',f'{OUT}/favicon.ico')
    shutil.copy(f'{ROOT}/src/site.css',f'{OUT}/site.css'); shutil.copy(f'{ROOT}/src/site.js',f'{OUT}/site.js')
    pages={'index.html':home(),'services.html':services(),'work.html':work(),'reviews.html':reviews(),'about.html':about(),'faq.html':faq(),'contact.html':contact(),'404.html':e404()}
    for k,v in pages.items():
        if re.search(r'\{[A-Z_]+\}',re.sub(r'<script.*?</script>','',v,flags=re.S)): raise SystemExit(f'placeholder leak in {k}')
        open(f'{OUT}/{k}','w').write(v)
    open(f'{OUT}/llms.txt','w').write(llms())
    open(f'{OUT}/robots.txt','w').write(f'User-agent: *\nAllow: /\nSitemap: {BASE}sitemap.xml\n')
    urls=''.join(f'<url><loc>{BASE}{"" if k=="index.html" else k}</loc><changefreq>monthly</changefreq><priority>{"1.0" if k=="index.html" else "0.8"}</priority></url>' for k in pages if k!='404.html')
    open(f'{OUT}/sitemap.xml','w').write(f'<?xml version="1.0" encoding="UTF-8"?><urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">{urls}</urlset>')
    open(f'{OUT}/.nojekyll','w').write('')
    og(); print('built',len(pages),'pages ->',OUT)
if __name__=='__main__': main()
