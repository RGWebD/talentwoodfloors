import asyncio,sys
from playwright.async_api import async_playwright
BASE=sys.argv[1]; TAG=sys.argv[2]; specs=sys.argv[3:]  # page:width:selector-or-y
async def m():
  async with async_playwright() as p:
    b=await p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox'])
    for s in specs:
      pg_,w,tgt=s.split(':'); w=int(w)
      ctx=await b.new_context(viewport={'width':w,'height':900 if w>800 else 844})
      pg=await ctx.new_page(); await pg.goto(BASE+pg_,wait_until='domcontentloaded',timeout=60000); await pg.wait_for_timeout(1500)
      H=await pg.evaluate('document.documentElement.scrollHeight'); yy=0
      while yy<H: await pg.evaluate(f'scrollTo(0,{yy})'); await pg.wait_for_timeout(60); yy+=500
      if tgt.isdigit(): y=int(tgt)
      else: y=await pg.evaluate(f'(()=>{{const e=document.querySelector("{tgt}");return e.getBoundingClientRect().top+scrollY-90}})()')
      await pg.evaluate(f'scrollTo(0,{y})'); await pg.wait_for_timeout(2600)
      f=f'/workspace/lead5/qa/shots/{TAG}_{pg_[:-5]}_{w}_{tgt.replace(".","").replace("#","")[:14]}.png'; await pg.screenshot(path=f); print(f)
      await ctx.close()
    await b.close()
asyncio.run(m())
