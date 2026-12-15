import asyncio, os, sys
sys.path.insert(0, '/home/claude/day')
import tpl
from tpl import *
from playwright.async_api import async_playwright

# Creatives for 16.12.2026. 10:00 = light (edit) cover, 20:00 = dark cover.
REPO = '/home/claude/am-media'
CR = {'m3_': 'BMW', 'dz_': 'DENZA'}   # px_ = Pexels, not signed
for f in os.listdir('/home/claude/day/photos'):
    for pre, b in CR.items():
        if f.startswith(pre):
            tpl.PHOTO_CR[f] = {'ua': f'Фото: {b}', 'lv': f'Foto: {b}'}

NB = '\u00a0'
N = {
 'fuel': {'cover': 'edit', 'photo': 'px_34636185.jpg', 'photo2': 'px_12377481.jpg', 'photo3': 'px_6369306.jpg', 'photo4': 'px_29370541.jpg', 'pos2': '50% 50%', 'pos3': '50% 50%',
  'ua': dict(t1='Пальне', t2='<br>дешевшає', sub='Скільки зараз коштують бензин і дизель',
             items=[f'А-95 — 78,41{NB}грн у середньому', f'Дизель — 91,15{NB}грн', f'Автогаз — 58,38{NB}грн', f'За останні дні OKKO і UKRNAFTA — ще мінус 2{NB}грн'],
             factsnote='далі цифри →', big='8–11', bigunit=f'{NB}грн', bigcap='на стільки за місяць подешевшав А-95',
             badge=f'−1,30{NB}грн', badgesub='А-95 лише з 11 грудня', statsub=f'Дизель — 91,15{NB}грн у середньому',
             q1='А ви вже відчули,', q2='що пальне дешевшає?')},
 'dz': {'cover': 'edit', 'photo': 'dz_01.jpg', 'photo2': 'dz_05.jpg', 'photo3': 'dz_09.jpg', 'photo4': 'dz_08.jpg', 'pos2': '50% 55%', 'pos3': '50% 50%',
  'lv': dict(t1='DENZA', t2='<br>Latvijā', sub='BYD premium zīmols – no 2027. gada',
             items=['Salons Rīgā – 2027. gada sākumā', 'Četri modeļi: Z9 GT, D9, B5 un Z', 'Elektriski un uzlādējami hibrīdi', 'Cenas vēl nav paziņotas'],
             factsnote='tālāk skaitļi →', big='5', bigunit=f'{NB}min', bigcap='uzlāde no 10 līdz 70%',
             badge=f'2,7{NB}s', badgesub='0–100 km/h elektriskajam Z9 GT', statsub='4 – modeļi Latvijā',
             q1='Vai jūs apsvērtu', q2='premium auto no Ķīnas?')},
 'm3': {'cover': 'dark', 'photo': 'm3_DI26_000503007.jpg', 'photo2': 'm3_DI26_000503012.jpg', 'photo3': 'm3_DI26_000503019.jpg', 'photo4': 'm3_DI26_000503084.jpg', 'pos2': '50% 55%', 'pos3': '50% 55%',
  'ua': dict(badgeC='', title1='Електричний BMW M3', title2='прем\'єра — 6 січня', sub='Найпотужніший серійний BMW M',
             items=[f'Близько 850{NB}к.с. і 1{NB}200{NB}Н·м', 'Чотири електромотори', f'Запас ходу — близько 650{NB}км', 'Ціну назвуть пізніше'],
             factsnote='далі цифри →', big='850', bigunit=f'{NB}к.с.', bigcap='найпотужніший серійний BMW M',
             badge=f'1{NB}200{NB}Н·м', badgesub='крутний момент', statsub=f'~650{NB}км — запас ходу за WLTP',
             q1='А ви б узяли', q2='електричний M3?'),
  'lv': dict(badgeC='', title1='Elektriskais BMW M3', title2='pirmizrāde – 6. janvārī', sub='Jaudīgākais sērijveida BMW M',
             items=[f'Aptuveni 850{NB}ZS un 1{NB}200{NB}Nm', 'Četri elektromotori', f'Nobraukums – aptuveni 650{NB}km', 'Cenu paziņos vēlāk'],
             factsnote='tālāk skaitļi →', big='850', bigunit=f'{NB}ZS', bigcap='jaudīgākais sērijveida BMW M',
             badge=f'1{NB}200{NB}Nm', badgesub='griezes moments', statsub=f'~650{NB}km – nobraukums pēc WLTP',
             q1='Vai jūs gribētu', q2='elektrisko M3?')},
}

DAYS = {
 '2026-12-16': {'ua': ['fuel', 'm3'], 'lv': ['dz', 'm3']},
}
ONLY = sys.argv[1:]

async def main():
    jobs = []
    for date, per in DAYS.items():
        for mk, keys in per.items():
            d = f'{REPO}/{date}/{mk}'; os.makedirs(d, exist_ok=True)
            for key in keys:
                if ONLY and key not in ONLY and date not in ONLY: continue
                n = dict(N[key]); t = n[mk]
                m = dict(MK[mk]);
                if 'facts' in t: m['facts'] = t['facts']
                cov = {'light': cover_light, 'dark': cover_card, 'edit': cover_edit}[n['cover']](m, n, t)
                jobs.append((f'{d}/{key}_1.jpg', cov, 1080, 1350))
                jobs.append((f'{d}/{key}_2.jpg', slide_facts(m, n, t, 2, 4), 1080, 1350))
                jobs.append((f'{d}/{key}_3.jpg', slide_stat(m, n, t, 3, 4), 1080, 1350))
                jobs.append((f'{d}/{key}_4.jpg', slide_cta(m, n, t, 4, 4), 1080, 1350))
                jobs.append((f'{d}/{key}_story1.jpg', story_cover(m, n, t), 1080, 1920))
                jobs.append((f'{d}/{key}_story2.jpg', story_facts(m, n, t, 'light' if n['cover'] == 'dark' else 'dark'), 1080, 1920))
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
