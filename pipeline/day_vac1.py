import asyncio, os, sys
sys.path.insert(0, '/home/claude/day')
from tpl import *
# Holiday creatives: 31.12 greeting + 01.01 meme (UA + LV). Photos: Pexels.
REPO = '/home/claude/am-media'
W = 1080

def bg(photo, H, pos, size='cover'):
    return f'<div style="position:absolute;inset:0;background:url({PH}{photo}) {pos}/{size} no-repeat"></div>'

def logo(m, y, right=''):
    r = f'<div style="background:{m["accent"]};color:{m["ink"]};font-weight:700;font-size:24px;letter-spacing:3px;padding:12px 22px">{right}</div>' if right else ''
    return f'<div style="position:absolute;left:72px;right:72px;top:{y}px;display:flex;justify-content:space-between;align-items:center"><img src="{m["logo"]}" style="height:{m["logoH"]}px">{r}</div>'

def greet(m, t, H):
    st = H == 1920
    y = 380 if st else 170
    # the photo is pushed down so the headline sits on the sky, not on the house lights
    return page(W, H, '#1d2430', '#fff', f'''
<div style="position:absolute;left:0;bottom:0;width:{W if not st else 1200}px;height:{1350 if not st else 1500}px;background:url({PH}px_6126641.jpg) 60% 100%/cover no-repeat"></div>
<div style="position:absolute;inset:0;background:linear-gradient(180deg,#141a24 0%,#141a24 {24 if st else 6}%,rgba(20,26,36,.82) {38 if st else 34}%,rgba(20,26,36,0) {62 if st else 60}%,rgba(0,0,0,.25) 100%)"></div>
{logo(m, 230 if st else 64)}
<div style="position:absolute;left:72px;right:60px;top:{y}px">
<div style="{COND};font-size:{t['s']}px;line-height:.9;letter-spacing:-2px">{t['h']}</div>
{f'<div style="{CAV};font-size:72px;line-height:1.05;margin-top:30px;transform:rotate(-2deg);transform-origin:left">{t["sub"]}</div>' if st else ''}</div>
{'' if st else f'<div style="position:absolute;left:72px;right:72px;bottom:44px;text-align:center;{CAV};font-size:{t["f"]}px;white-space:nowrap">{t["sub"].replace("<br>"," ")}</div>'}''')

def meme1(m, t, H):
    # light theme: list on a light background, the dark gauge photo sits in a rounded card
    st = H == 1920
    y, ct, ch = (370, 1050, 600) if st else (165, 775, 527)
    k = ch/1090                       # source rows 880..1970 fill the card height
    items = ''.join(f'<div style="display:flex;gap:26px;align-items:center;padding:23px 0;border-top:2px solid #DDD9D2"><div style="flex:none;width:44px;height:44px;border:5px solid {m["accent"]};border-radius:10px;box-sizing:border-box"></div><div style="font-size:42px;font-weight:500;line-height:1.2">{s}</div></div>' for s in t['items'])
    return page(W, H, '#F6F5F2', '#111', f'''{logo(m, 230 if st else 64)}
<div style="position:absolute;left:72px;right:72px;top:{y}px">
<div style="{COND};font-size:{t['s']}px;line-height:{t.get('lh',.92)};letter-spacing:-1px;margin-bottom:30px">{t['h']}</div>{items}</div>
<div style="position:absolute;left:48px;top:{ct}px;width:984px;height:{ch}px;border-radius:36px;overflow:hidden;background:#030707">
<img src="{PH}px_6075508.jpg" style="position:absolute;left:{492-620*k:.0f}px;top:{-880*k:.0f}px;width:{2000*k:.0f}px;-webkit-mask-image:linear-gradient(90deg,transparent 3%,#000 12%)"></div>''')

T = {
 'ua': dict(ny=dict(f=62,s=170, h='З Новим<br>роком!', sub='Рівних доріг і чесного пробігу<br>у 2027-му'),
            m1=dict(s=104, h=f'Мої обіцянки<br>на <span style="color:#FF6C00">2027:</span>', items=['мити авто щотижня','заправлятися до того, як загориться лампочка','прибрати нарешті в багажнику'])),
 'lv': dict(ny=dict(f=56,s=150, h='Laimīgu<br>Jauno gadu!', sub='Līdzenus ceļus un patiesu<br>nobraukumu 2027. gadā'),
            m1=dict(lh=1.06,s=100, h=f'Manas apņemšanās<br><span style="color:#296FB9">2027. gadam:</span>', items=['mazgāt auto katru nedēļu','uzpildīt degvielu, pirms iedegas lampiņa','beidzot sakārtot bagāžnieku'])),
}
async def main():
    async with async_playwright() as p:
        b = await p.chromium.launch(executable_path='/usr/bin/google-chrome', args=['--no-sandbox'])
        pg = await b.new_page()
        for mk in ('ua','lv'):
            for date, key, fn, tk in (('2026-12-31','newyear',greet,'ny'),('2027-01-01','promises',meme1,'m1')):
                d = f'{REPO}/{date}/{mk}'; os.makedirs(d, exist_ok=True)
                for H, suf in ((1350,'1'),(1920,'story1')):
                    open('/home/claude/day/d.html','w').write(fn(MK[mk], T[mk][tk], H))
                    await pg.set_viewport_size({'width':W,'height':H})
                    await pg.goto('file:///home/claude/day/d.html'); await pg.evaluate('document.fonts.ready'); await pg.wait_for_timeout(300)
                    await pg.screenshot(path=f'{d}/{key}_{suf}.jpg', type='jpeg', quality=90)
        await b.close()
asyncio.run(main())
