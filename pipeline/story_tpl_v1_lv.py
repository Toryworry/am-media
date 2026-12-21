# Mockup v1 (brand style), Latvian: story a seller shares after publishing on AUTOMOTO.COM.LV (1080x1920). Example data.
import asyncio, sys
sys.path.insert(0, '/home/claude/day')
from tpl import *
from playwright.async_api import async_playwright
m = dict(MK['lv']); BG, FG = '#F6F5F2', '#111'
html = page(1080, 1920, BG, FG, f'''
<div style="position:absolute;left:72px;top:150px;transform:scale(1.4);transform-origin:left top"><img src="{m['logo']}" style="height:{m['logoH']}px;width:auto"></div>
<img src="{PH}rav_c.jpg" style="position:absolute;left:48px;top:300px;width:984px;height:760px;object-fit:cover;border-radius:36px">
<div style="position:absolute;left:84px;top:1010px;transform:rotate(-3deg);background:{m['accent']};color:#fff;{COND};font-size:84px;padding:6px 30px 12px">PĀRDODU</div>
<div style="position:absolute;left:72px;right:72px;top:1150px;{COND};font-size:92px;line-height:1">Toyota RAV4, 2026</div>
<div style="position:absolute;left:72px;right:72px;top:1260px;font-size:40px;font-weight:500;color:#444">10 km · Hibrīds 2,5 l · Rīga</div>
<div style="position:absolute;left:72px;top:1330px;{COND};font-size:130px;color:{m['accent']};line-height:1">45 000 €</div>
<div style="position:absolute;left:72px;right:72px;bottom:150px;display:flex;justify-content:space-between;align-items:center;font-size:34px;font-weight:700;letter-spacing:1px">
<span>@automoto.com.lv</span></div>''')
async def main():
    async with async_playwright() as p:
        b = await p.chromium.launch(executable_path='/usr/bin/google-chrome'); pg = await b.new_page(viewport={'width':1080,'height':1920})
        open('/home/claude/day/s.html','w').write(html); await pg.goto('file:///home/claude/day/s.html'); await pg.evaluate('document.fonts.ready'); await pg.wait_for_timeout(300)
        await pg.screenshot(path='/home/claude/out/story_template_v1_lv.jpg', type='jpeg', quality=90); await b.close()
asyncio.run(main())
