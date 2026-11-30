/* Talent Wood Floors — RGWebD design preview */
(()=>{
const RM=matchMedia('(prefers-reduced-motion: reduce)').matches;
const $=(s,c=document)=>c.querySelector(s), $$=(s,c=document)=>[...c.querySelectorAll(s)];
const root=document.documentElement;
/* intro (home, once per session) */
const intro=$('.intro');
function go(){document.body.classList.add('go')}
if(intro){
  let seen=false;try{seen=sessionStorage.getItem('twf-intro')}catch(e){}
  if(RM||seen){intro.remove();go()}
  else{
    try{sessionStorage.setItem('twf-intro','1')}catch(e){}
    const done=()=>{if(!intro.isConnected)return;intro.classList.add('out');setTimeout(go,250);setTimeout(()=>intro.remove(),1100);removeEventListener('keydown',k)};
    const k=e=>{if(e.key==='Escape'||e.key==='Enter'||e.key===' ')done()};
    intro.addEventListener('click',done);addEventListener('keydown',k);setTimeout(done,1500);
  }
}else{requestAnimationFrame(()=>setTimeout(go,60))}
/* nav */
const nav=$('.nav'),bur=$('.burger'),mm=$('.mmenu'),mbar=$('.mbar'),prog=$('.prog');
bur&&bur.addEventListener('click',()=>{const o=bur.getAttribute('aria-expanded')!=='true';bur.setAttribute('aria-expanded',o);mm.classList.toggle('open',o);document.body.style.overflow=o?'hidden':'';if(o)$('a',mm).focus()});
mm&&mm.addEventListener('keydown',e=>{if(e.key==='Escape'){bur.click();bur.focus()}});
/* scroll-linked */
const pEls=$$('[data-p]');let tick=false;
function onScroll(){
  const y=scrollY,h=root.scrollHeight-innerHeight;
  prog&&(prog.style.transform=`scaleX(${h>0?y/h:0})`);
  nav&&nav.classList.toggle('scrolled',y>40);
  mbar&&mbar.classList.toggle('show',y>innerHeight*.6);
  if(!RM){
    pEls.forEach(el=>{const r=el.getBoundingClientRect();const p=Math.max(-1,Math.min(1,(r.top+r.height/2-innerHeight/2)/innerHeight));el.style.setProperty('--p',p.toFixed(3))});
    const hp=$('.hero .hph img');hp&&y<innerHeight*1.2&&hp.style.setProperty('--py',(y*.18).toFixed(1)+'px');
  }
  $$('.tl').forEach(tl=>{const r=tl.getBoundingClientRect();const p=Math.max(0,Math.min(1,(innerHeight*.75-r.top)/(r.height+innerHeight*.15)));
    tl.style.setProperty('--tp',p.toFixed(3));const st=$$('.step',tl);st.forEach((s,i)=>{if(p>=(i+.3)/st.length||RM)s.classList.add('lit')})});
  tick=false;
}
addEventListener('scroll',()=>{if(!tick){tick=true;requestAnimationFrame(onScroll)}},{passive:true});addEventListener('resize',onScroll);onScroll();
/* split text */
$$('.split').forEach(el=>{
  const walk=n=>{[...n.childNodes].forEach(c=>{if(c.nodeType===3){const f=document.createDocumentFragment();c.textContent.split(/(\s+)/).forEach(t=>{if(!t)return;if(/^\s+$/.test(t)){f.appendChild(document.createTextNode(t));return}const w=document.createElement('span');w.className='w';const i=document.createElement('span');i.textContent=t;w.appendChild(i);f.appendChild(w)});c.replaceWith(f)}else if(c.nodeType===1&&!c.classList.contains('w'))walk(c)})};
  walk(el);$$('.w>span',el).forEach((s,i)=>s.style.transitionDelay=(.08+i*.06)+'s');
});
/* reveal */
const io=new IntersectionObserver(es=>es.forEach(e=>{if(e.isIntersecting){e.target.classList.add('in');io.unobserve(e.target)}}),{rootMargin:'0px 0px -8% 0px'});
$$('.rv,.split,.stat').forEach(el=>RM?el.classList.add('in'):io.observe(el));
/* counters */
const cio=new IntersectionObserver(es=>es.forEach(e=>{if(!e.isIntersecting)return;cio.unobserve(e.target);const el=e.target,to=+el.dataset.count,dec=+(el.dataset.dec||0),fmt=v=>dec?v.toFixed(dec):Math.round(v).toString();
  if(RM){el.textContent=fmt(to);return}const from=+(el.dataset.from||0),t0=performance.now(),D=1600;
  const f=t=>{const k=Math.min(1,(t-t0)/D),e2=1-Math.pow(1-k,3);el.textContent=fmt(from+(to-from)*e2);if(k<1)requestAnimationFrame(f);else el.textContent=fmt(to)};requestAnimationFrame(f)}),{threshold:.4});
$$('[data-count]').forEach(el=>cio.observe(el));
/* live badge: listing reads Mon–Sat open 24 hours, Sun closed (America/New_York) */
function nyDay(){const p=new Intl.DateTimeFormat('en-US',{timeZone:'America/New_York',weekday:'short'}).format(new Date());return['Sun','Mon','Tue','Wed','Thu','Fri','Sat'].indexOf(p)}
const d=nyDay();
$$('.status').forEach(el=>{if(d===0){el.classList.add('closed');el.textContent='Closed Sundays · calls back Monday'}else{el.textContent='Taking calls now · Mon–Sat'}});
$$('.hours tr[data-d]').forEach(tr=>{if(+tr.dataset.d===d)tr.classList.add('today')});
/* sample board tabs */
$$('.board').forEach(b=>{const tabs=$$('[role=tab]',b),figs=$$('figure',b);
  const sel=(i,focus)=>{tabs.forEach((t,j)=>{t.setAttribute('aria-selected',j===i);t.tabIndex=j===i?0:-1});figs.forEach((f,j)=>f.classList.toggle('on',j===i));if(focus)tabs[i].focus()};
  tabs.forEach((t,i)=>{t.addEventListener('click',()=>sel(i));t.addEventListener('keydown',e=>{const k={ArrowDown:1,ArrowRight:1,ArrowUp:-1,ArrowLeft:-1}[e.key];if(k){e.preventDefault();sel((i+k+tabs.length)%tabs.length,true)}else if(e.key==='Home'){e.preventDefault();sel(0,true)}else if(e.key==='End'){e.preventDefault();sel(tabs.length-1,true)}})});
});
/* before/after */
$$('.ba').forEach(ba=>{const r=$('input',ba);const set=v=>{ba.style.setProperty('--pos',v+'%');r.value=v};r.addEventListener('input',()=>set(r.value));
  if(!RM){const w=new IntersectionObserver(es=>{if(es[0].isIntersecting){w.disconnect();if(ba.dataset.touched)return;let t0=performance.now();const f=t=>{if(ba.dataset.touched)return;const k=(t-t0)/1600;if(k>=1){set(50);return}set(50+Math.sin(k*Math.PI*2)*22*(1-k));requestAnimationFrame(f)};requestAnimationFrame(f)}},{threshold:.6});w.observe(ba);
    ['pointerdown','keydown'].forEach(ev=>r.addEventListener(ev,()=>ba.dataset.touched=1))}
});
/* carousel */
$$('.car').forEach(c=>{const tr=$('.ctrack',c),sl=$$('.slide',c),dots=$$('.dots button',c);let i=0,timer;
  const show=n=>{i=(n+sl.length)%sl.length;tr.style.transform=`translateX(${-i*100}%)`;sl.forEach((s,j)=>{s.setAttribute('aria-hidden',j!==i);$$('a,button',s).forEach(a=>a.tabIndex=j===i?0:-1)});dots.forEach((d,j)=>d.setAttribute('aria-current',j===i))};
  $('.prev',c).addEventListener('click',()=>show(i-1));$('.next',c).addEventListener('click',()=>show(i+1));dots.forEach((d,j)=>d.addEventListener('click',()=>show(j)));
  const play=()=>{if(RM)return;clearInterval(timer);timer=setInterval(()=>show(i+1),7000)},stop=()=>clearInterval(timer);
  c.addEventListener('mouseenter',stop);c.addEventListener('mouseleave',play);c.addEventListener('focusin',stop);c.addEventListener('focusout',play);
  let sx=null;tr.addEventListener('touchstart',e=>{sx=e.touches[0].clientX;stop()},{passive:true});tr.addEventListener('touchend',e=>{if(sx==null)return;const dx=e.changedTouches[0].clientX-sx;if(Math.abs(dx)>40)show(i+(dx<0?1:-1));sx=null;play()});
  show(0);play();
});
/* gallery filters + lightbox */
$$('.filters').forEach(fl=>{const gal=document.getElementById(fl.dataset.for);$$('button',fl).forEach(b=>b.addEventListener('click',()=>{$$('button',fl).forEach(x=>x.setAttribute('aria-pressed',x===b));const f=b.dataset.f;$$('.gi',gal).forEach(g=>g.hidden=!(f==='all'||g.dataset.tags.split(' ').includes(f)))}))});
const lb=$('.tlb');
if(lb){const im=$('img',lb),cap=$('p',lb);let list=[],idx=0,last=null;
  const show=n=>{idx=(n+list.length)%list.length;const g=list[idx];im.src=g.dataset.full;im.alt=$('img',g).alt;cap.textContent=$('img',g).alt};
  const open=g=>{const cont=g.closest('.gal');list=$$('.gi',cont).filter(x=>!x.hidden);last=g;show(list.indexOf(g));lb.classList.add('open');lb.setAttribute('aria-hidden','false');document.body.style.overflow='hidden';requestAnimationFrame(()=>requestAnimationFrame(()=>$('.tx',lb).focus()))};
  const close=()=>{lb.classList.remove('open');lb.setAttribute('aria-hidden','true');document.body.style.overflow='';im.removeAttribute('src');last&&last.focus()};
  $$('.gal .gi').forEach(g=>g.addEventListener('click',()=>open(g)));
  $('.tx',lb).addEventListener('click',close);$('.tp',lb).addEventListener('click',()=>show(idx-1));$('.tn',lb).addEventListener('click',()=>show(idx+1));
  lb.addEventListener('click',e=>{if(e.target===lb)close()});
  document.addEventListener('keydown',e=>{if(!lb.classList.contains('open'))return;if(e.key==='Escape')close();if(e.key==='ArrowLeft')show(idx-1);if(e.key==='ArrowRight')show(idx+1);
    if(e.key==='Tab'){const f=$$('button',lb);const a=f.indexOf(document.activeElement);if(e.shiftKey&&a<=0){e.preventDefault();f[f.length-1].focus()}else if(!e.shiftKey&&a===f.length-1){e.preventDefault();f[0].focus()}}});
  let sx=null;lb.addEventListener('touchstart',e=>sx=e.touches[0].clientX,{passive:true});lb.addEventListener('touchend',e=>{if(sx==null)return;const dx=e.changedTouches[0].clientX-sx;if(Math.abs(dx)>50)show(idx+(dx<0?1:-1));sx=null});
}
/* tilt + magnetic (fine pointers only) */
if(!RM&&matchMedia('(pointer:fine)').matches){
  $$('.tcard').forEach(c=>{c.addEventListener('pointermove',e=>{const r=c.getBoundingClientRect(),x=(e.clientX-r.left)/r.width-.5,y=(e.clientY-r.top)/r.height-.5;c.style.transform=`rotateY(${x*10}deg) rotateX(${-y*10}deg) translateY(-6px)`});c.addEventListener('pointerleave',()=>c.style.transform='')});
  $$('.mag').forEach(b=>{b.addEventListener('pointermove',e=>{const r=b.getBoundingClientRect();b.style.transform=`translate(${(e.clientX-r.left-r.width/2)*.18}px,${(e.clientY-r.top-r.height/2)*.28}px)`});b.addEventListener('pointerleave',()=>b.style.transform='')});
}
/* estimate form → pre-filled text / email / WhatsApp */
const form=$('#estimate');
if(form){const pv=$('.preview',form);
  const build=()=>{const v=n=>(form.elements[n]&&form.elements[n].value||'').trim();const types=$$('input[name=ptype]:checked',form).map(x=>x.value);
    const lines=['Hi Talent Wood Floors, I would like a free estimate.'];
    if(v('fname'))lines.push('Name: '+v('fname'));if(v('fphone'))lines.push('Phone: '+v('fphone'));if(v('farea'))lines.push('Area: '+v('farea'));
    if(types.length)lines.push('Project: '+types.join(', '));if(v('fsize'))lines.push('Size: '+v('fsize'));if(v('fwhen'))lines.push('Timing: '+v('fwhen'));if(v('fmsg'))lines.push('Details: '+v('fmsg'));
    return lines.join('\n')};
  form._build=build;
  const upd=()=>{const t=build();pv.textContent=t;pv.classList.add('show');const enc=encodeURIComponent(t);const ios=/iP(hone|ad|od)/.test(navigator.userAgent);
    $('#f-sms').href=`sms:+19045216652${ios?'&':'?'}body=${enc}`;$('#f-mail').href=`mailto:talentwoodfloors@gmail.com?subject=${encodeURIComponent('Free estimate request')}&body=${enc}`;$('#f-wa').href=`https://api.whatsapp.com/send?phone=19045216652&text=${enc}`};
  form.addEventListener('input',upd);form.addEventListener('change',upd);form.addEventListener('submit',e=>{e.preventDefault();upd();location.href=$('#f-sms').href});upd();
}
/* demo pill */
const demo=$('.demo');demo&&$('button',demo).addEventListener('click',()=>demo.remove());
$$('.yr').forEach(e=>e.textContent=new Date().getFullYear());
})();
