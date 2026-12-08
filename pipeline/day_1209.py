import asyncio, os, sys
sys.path.insert(0, '/home/claude/day')
import tpl
from tpl import *
from playwright.async_api import async_playwright

# Creatives for 9.12.2026. 10:00 BMW iX end of production (light), 20:00 Golf 9 petrol (dark).
REPO = '/home/claude/am-media'

for f in os.listdir('/home/claude/day/photos'):
    if f.startswith('bmw_ix_'):
        tpl.PHOTO_CR[f] = {'ua': 'Фото: BMW', 'lv': 'Foto: BMW'}
    if f.startswith('golf_'):
        tpl.PHOTO_CR[f] = {'ua': 'Фото: Volkswagen · на фото нинішній Golf GTI', 'lv': 'Foto: Volkswagen · attēlā pašreizējais Golf GTI'}

NB = '\u00a0'
N = {
 'bmw': {'cover': 'edit', 'ptop': 500, 'photo': 'bmw_ix_P90585145.jpg', 'photo2': 'bmw_ix_P90585149.jpg', 'photo3': 'bmw_ix_P90585144.jpg', 'photo4': 'bmw_ix_P90585033.jpg', 'pos2': '50% 62%', 'pos3': '50% 55%',
  'ua': dict(t1='BMW <span style="text-transform:none">iX</span>', t2='<br>прощавай', sub='Виробництво завершать 31 грудня',
             items=['Нові замовлення вже не приймають', 'Випускали з 2021 року в Німеччині', f'До 701{NB}км на одному заряді', 'На зміну прийде новий iX5'],
             factsnote='далі цифри →', big='$44', bigunit=f'{NB}тис.', bigcap='вживаний <span style="text-transform:none">iX</span> 2021 за даними AUTOMOTO.UA',
             badge='2021', badgesub='рік старту', statsub=f'701{NB}км — запас ходу xDrive60 (WLTP)',
             q1='А ви б узяли BMW <span style="text-transform:none">iX</span>,', q2='поки його ще можна знайти?'),
  'lv': dict(t1='BMW <span style="text-transform:none">iX</span>', t2='<br>ardievas', sub='Ražošana beigsies 31. decembrī',
             items=['Jaunus pasūtījumus vairs nepieņem', 'Ražoja kopš 2021. gada Vācijā', f'Līdz 701{NB}km ar vienu uzlādi', 'Tā vietā nāks jaunais iX5'],
             factsnote='tālāk skaitļi →', big='31.12', bigunit='', bigcap='pēdējā ražošanas diena',
             badge='2021', badgesub='starta gads', statsub=f'701{NB}km – xDrive60 nobraukums (WLTP)',
             q1='Vai jūs ņemtu BMW <span style="text-transform:none">iX</span>,', q2='kamēr to vēl var atrast?')},
 'golf': {'cover': 'dark', 'photo': 'golf_gti_01707.jpg', 'photo2': 'golf_gti_01712.jpg', 'photo3': 'golf_gti_01713.jpg', 'photo4': 'golf_gti_01709.jpg', 'pos2': '50% 60%', 'pos3': '50% 60%',
  'ua': dict(badgeC='', title1='Golf 9', title2='з бензином', sub='Volkswagen не відмовиться від бензинових моторів',
             items=['GTI — з м\'яким гібридом', 'Дизеля TDI вже не буде', 'Дизайн у дусі Golf IV', 'Офіційно VW ще не підтверджував'],
             factsnote='далі цифри →', big='340', bigunit=f'{NB}к.с.', bigcap='новий Golf GTI',
             badge=f'265{NB}к.с.', badgesub='нинішній GTI', statsub='1997 — рік Golf IV, на який рівнятиметься дизайн',
             q1='А що виберете ви: бензиновий Golf', q2='чи електричний ID.\u00a0Golf?'),
  'lv': dict(badgeC='', title1='Golf 9', title2='ar benzīnu', sub='Volkswagen neatteiksies no benzīna motoriem',
             items=['GTI – ar vieglo hibrīdu', 'Dīzeļa TDI vairs nebūs', 'Dizains Golf IV garā', 'VW to vēl nav apstiprinājis'],
             factsnote='tālāk skaitļi →', big='340', bigunit=f'{NB}ZS', bigcap='jaunais Golf GTI',
             badge=f'265{NB}ZS', badgesub='pašreizējais GTI', statsub='1997 – Golf IV gads, no kura iedvesmosies dizains',
             q1='Ko izvēlēsieties jūs: benzīna Golf', q2='vai elektrisko ID.\u00a0Golf?')},
}

DAYS = {
 '2026-12-09': {'ua': ['bmw', 'golf'], 'lv': ['bmw', 'golf']},
}
ONLY = sys.argv[1:]  # optional: keys to render

async def main():
    jobs = []
    for date, per in DAYS.items():
        for mk, keys in per.items():
            m = MK[mk]; d = f'{REPO}/{date}/{mk}'; os.makedirs(d, exist_ok=True)
            for key in keys:
                n = dict(N[key]); t = n[mk]
                if ONLY and key not in ONLY: continue
                cov = {'light': cover_light, 'dark': cover_card, 'edit': cover_edit}[n['cover']](m, n, t)
                jobs.append((f'{d}/{key}_1.jpg', cov, 1080, 1350))
                jobs.append((f'{d}/{key}_2.jpg', slide_facts(m, n, t, 2, 4), 1080, 1350))
                jobs.append((f'{d}/{key}_3.jpg', slide_stat(m, n, t, 3, 4), 1080, 1350))
                jobs.append((f'{d}/{key}_4.jpg', slide_cta(m, n, t, 4, 4), 1080, 1350))
                jobs.append((f'{d}/{key}_story1.jpg', story_cover(m, n, t), 1080, 1920))
                jobs.append((f'{d}/{key}_story2.jpg', story_facts(m, n, t, 'light' if n['cover'] == 'dark' else 'dark'), 1080, 1920))
            # final story of the day is no longer made (Viktoriia 27.11)
    async with async_playwright() as p:
        b = await p.chromium.launch()
        pg = await b.new_page()
        for path, html, w, h in jobs:
            await pg.set_viewport_size({'width': w, 'height': h})
            open('/home/claude/day/d.html', 'w').write(html)
            await pg.goto('file:///home/claude/day/d.html'); await pg.evaluate('document.fonts.ready'); await pg.wait_for_timeout(300)
            await pg.screenshot(path=path, type='jpeg', quality=90)
        await b.close()
    print(len(jobs), 'images')

asyncio.run(main())
