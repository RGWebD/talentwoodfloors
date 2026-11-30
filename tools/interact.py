import asyncio,sys
from playwright.async_api import async_playwright
BASE=sys.argv[1]
async def m():
  async with async_playwright() as p:
    b=await p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox'])
    ctx=await b.new_context(viewport={'width':390,'height':844}); pg=await ctx.new_page()
    await pg.goto(BASE+'contact.html',wait_until='domcontentloaded'); await pg.wait_for_timeout(1500)
    await pg.fill('#fname','Test'); await pg.click('.ptype label:nth-child(2) span'); await pg.wait_for_timeout(200)
    print('form:',repr(await pg.evaluate('document.getElementById("estimate")._build()')))
    print('sms href:',(await pg.get_attribute('#f-sms','href'))[:80])
    await pg.goto(BASE+'work.html',wait_until='domcontentloaded'); await pg.wait_for_timeout(1500)
    await pg.click('.filters button[data-f="stairs"]'); vis=await pg.evaluate('[...document.querySelectorAll(".gi")].filter(g=>!g.hidden).length'); print('stairs filter visible:',vis)
    await pg.click('.gi:not([hidden])'); await pg.wait_for_timeout(500)
    print('lightbox open:',await pg.evaluate('document.querySelector(".tlb").classList.contains("open")'),await pg.evaluate('document.querySelector(".tlb img").naturalWidth'))
    await pg.keyboard.press('ArrowRight'); await pg.wait_for_timeout(300); await pg.keyboard.press('Escape'); await pg.wait_for_timeout(300)
    print('lightbox closed:',not await pg.evaluate('document.querySelector(".tlb").classList.contains("open")'))
    ba=pg.locator('.ba input').first; await ba.focus(); 
    for _ in range(10): await pg.keyboard.press('ArrowRight')
    print('ba pos:',await pg.evaluate('getComputedStyle(document.querySelector(".ba")).getPropertyValue("--pos")'))
    await pg.goto(BASE,wait_until='domcontentloaded'); await pg.wait_for_timeout(2500)
    await pg.evaluate('document.querySelector(".board").scrollIntoView()'); await pg.focus('#tab0'); await pg.keyboard.press('ArrowRight'); await pg.wait_for_timeout(300)
    print('board tab1 on:',await pg.evaluate('document.getElementById("fig1").classList.contains("on")'),await pg.evaluate('document.activeElement.id'))
    print('status:',await pg.evaluate('document.querySelector(".status").textContent'))
    await b.close()
asyncio.run(m())
