# LV carousel "Kā pārdot auto ātrāk" (7 slides 1080x1350), style of the auto-news carousels (tpl.py, light theme).
import asyncio, os, sys
sys.path.insert(0, '/home/claude/day')
from tpl import *
from playwright.async_api import async_playwright

OUT = '/home/claude/am-media/2026-12-sell/lv'
m = dict(MK['lv']); m['tag'] = 'PĀRDEVĒJIEM'
NB = ' '; BG, FG, LINE, SUB = '#F6F5F2', '#111', '#DDD9D2', '#444'
TOTAL = 7

cover = cover_edit(m, {'photo': 'cover.jpg', 'ptop': 560}, dict(t1='Kā pārdot auto', t2='<br>ātrāk', sub='6 padomi, kas strādā'))

TIPS = [
 ('foto.jpg', '50% 45%', 'Foto izšķir visu', ['Fotografējiet dienasgaismā — auto jābūt tīram',
   f'15–20 foto: priekša, aizmugure, sāni, salons, panelis ar nobraukumu, motors, riepas', 'Parādiet arī defektus: godīgums rada uzticību']),
 ('cena.jpg', '50% 50%', 'Pareiza cena', [f'Salīdziniet līdzīgus auto vietnē AUTOMOTO.COM.LV: sludinājumi no Latvijas, Lietuvas un Igaunijas vienuviet',
   f'Cena nedaudz zem tirgus cenas{NB}={NB}vairāk zvanu', 'Atstājiet nelielu rezervi kaulēšanai']),
 ('apraksts.jpg', '50% 50%', 'Apraksts bez „viss pa tālruni”', ['Komplektācija, īpašnieku skaits, apkopes vēsture', 'Kas nesen mainīts', 'Godīgi par trūkumiem']),
 ('dok.jpg', '50% 45%', 'Sagatavojiet dokumentus', ['Derīga tehniskā apskate', 'Servisa grāmatiņa un čeki', 'Otra atslēga, ja ir']),
 ('zvans2.jpg', '50% 40%', 'Esiet sasniedzami', ['Ātri atbildiet uz zvaniem un ziņām', 'Pirmās dienas pēc publicēšanas ir visaktīvākās']),
]

def tip(i, photo, pos, title, items, note):
    rows = ''.join(f'<div style="display:flex;gap:28px;align-items:baseline;padding:20px 0;border-top:2px solid {LINE}"><div style="{COND};font-size:46px;color:{m["accentText"]};min-width:66px">0{k+1}</div><div style="font-size:{36 if len(s) < 70 else 33}px;font-weight:500;line-height:1.25">{s}</div></div>' for k, s in enumerate(items))
    fs = 58 if len(title) <= 22 else 46
    return page(1080, 1350, BG, FG, f'''{top(m, 56, f'0{i} / 0{TOTAL}', 'pill', pfg=FG)}
<img src="{PH}{photo}" style="position:absolute;left:48px;top:160px;width:984px;height:580px;object-fit:cover;object-position:{pos};border-radius:32px">
<div style="position:absolute;left:84px;top:690px;transform:rotate(-3deg);background:{m['accent']};color:{m['ink']};{COND};font-size:{fs}px;padding:6px 24px 10px;max-width:880px">{title}</div>
<div style="position:absolute;left:72px;right:72px;top:810px">{rows}</div>
<div style="position:absolute;left:72px;bottom:56px;{CAV};font-size:52px;transform:rotate(-2deg)">{note}</div>''')

PK = [('Basic', '0,99', ['TOP uz 3 dienām'], False),
      ('Advanced', '3,60', ['TOP uz 7 dienām', 'Sākumlapā 3 dienas'], False),
      ('Premium', '9,79', ['TOP uz 14 dienām', 'Sākumlapā 7 dienas', 'Publikācija mūsu sociālajos tīklos'], True)]

def packages():
    cards = ''
    for name, price, feats, hi in PK:
        bg, fg, sub = (m['accent'], '#fff', '#e8f0fa') if hi else ('#fff', FG, '#555')
        fl = ''.join(f'<div style="font-size:30px;font-weight:500;color:{sub};line-height:1.35">✓ {f}</div>' for f in feats)
        badge = f'<div style="position:absolute;right:28px;top:-22px;background:#111;color:#fff;font-weight:700;font-size:22px;letter-spacing:2px;padding:8px 16px">IZDEVĪGĀKAIS</div>' if hi else ''
        cards += f'''<div style="position:relative;background:{bg};color:{fg};border-radius:28px;padding:30px 40px;display:flex;justify-content:space-between;align-items:center;gap:24px;{'' if hi else 'border:2px solid ' + LINE}">{badge}
<div><div style="{COND};font-size:52px;line-height:1">{name}</div><div style="margin-top:12px">{fl}</div></div>
<div style="{COND};font-size:84px;line-height:1;white-space:nowrap;color:{'#fff' if hi else m['accent']}">{price}{NB}€</div></div>'''
    return page(1080, 1350, BG, FG, f'''{top(m, 56, f'0{TOTAL} / 0{TOTAL}', 'pill', pfg=FG)}
<div style="position:absolute;left:72px;right:72px;top:170px;{COND};font-size:96px;line-height:.92;letter-spacing:-1px">Izceliet savu <span style="color:{m['accentText']}">sludinājumu</span></div>
<div style="position:absolute;left:72px;right:72px;top:390px;font-size:32px;font-weight:500;color:{SUB}">TOP meklēšanā pēc markas un modeļa</div>
<div style="position:absolute;left:72px;right:72px;top:480px;display:flex;flex-direction:column;gap:30px">{cards}</div>
<div style="position:absolute;left:72px;right:72px;bottom:64px;display:flex;justify-content:space-between;align-items:center">
<div style="{CAV};font-size:56px;transform:rotate(-2deg)">publicējiet no 0,99 € →</div>
<div style="font-weight:700;font-size:30px;letter-spacing:2px">AUTOMOTO.COM.LV</div></div>''')

NOTES = ['tālāk – cena →', 'tālāk – apraksts →', 'tālāk – dokumenti →', 'vēl viens padoms →', 'un kā izcelties →']
jobs = [('sell_1.jpg', cover)] + [(f'sell_{i+2}.jpg', tip(i + 2, *t, NOTES[i])) for i, t in enumerate(TIPS)] + [('sell_7.jpg', packages())]

async def main():
    os.makedirs(OUT, exist_ok=True)
    async with async_playwright() as p:
        b = await p.chromium.launch(executable_path='/usr/bin/google-chrome')
        pg = await b.new_page()
        for name, html in jobs:
            if len(sys.argv) > 1 and name not in sys.argv[1:]: continue
            await pg.set_viewport_size({'width': 1080, 'height': 1350})
            open('/home/claude/day/d.html', 'w').write(html)
            await pg.goto('file:///home/claude/day/d.html'); await pg.evaluate('document.fonts.ready'); await pg.wait_for_timeout(300)
            await pg.screenshot(path=f'{OUT}/{name}', type='jpeg', quality=90)
        await b.close()
    print('done')
asyncio.run(main())
