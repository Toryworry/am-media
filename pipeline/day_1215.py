import asyncio, os, sys
sys.path.insert(0, '/home/claude/day')
import tpl
from tpl import *
from playwright.async_api import async_playwright

# Creatives for 15.12.2026. 10:00 = light (edit) cover, 20:00 = dark cover.
REPO = '/home/claude/am-media'
CR = {'sky_': 'Nissan', 'fl_': 'Ford', 'aus_': 'Renault'}
for f in os.listdir('/home/claude/day/photos'):
    for pre, b in CR.items():
        if f.startswith(pre):
            tpl.PHOTO_CR[f] = {'ua': f'Фото: {b}', 'lv': f'Foto: {b}'}

NB = '\u00a0'
N = {
 'sky': {'cover': 'edit', 'photo': 'sky_tunnel-front-hero.jpg', 'photo2': 'sky_profile-front-dynamic.jpg', 'photo3': 'sky_interior-manual-shifter.jpg', 'photo4': 'sky_rear-image.jpg', 'pos2': '50% 55%', 'pos3': '40% 60%',
  'ua': dict(t1='Новий Nissan', t2='<br>Skyline', sub='14-те покоління, і є механіка',
             items=[f'V6{NB}3.0 з двома турбінами', 'Задній привід', 'Механіка на 6 передач або автомат на 9', 'Продажі в Японії — навесні 2027 року'],
             factsnote='далі цифри →', big='26', bigunit=f'{NB}місяців', bigcap='стільки розробляли новий Skyline',
             badge='14', badgesub='покоління Skyline', statsub='6 — передач у механічній коробці',
             q1='А ви б узяли новий Skyline', q2='на механіці?'),
  'lv': dict(t1='Jaunais Nissan', t2='<br>Skyline', sub='14. paaudze, un ir manuālā kārba',
             items=[f'V6{NB}3.0 ar diviem turbokompresoriem', 'Aizmugurējā piedziņa', '6 pakāpju manuālā vai 9 pakāpju automātiskā', 'Pārdošana Japānā – 2027. gada pavasarī'],
             factsnote='tālāk skaitļi →', big='26', bigunit=f'{NB}mēneši', bigcap='tik ilgi izstrādāja jauno Skyline',
             badge='14', badgesub='Skyline paaudze', statsub='6 – pārnesumi manuālajā kārbā',
             q1='Vai jūs izvēlētos jauno Skyline', q2='ar manuālo kārbu?')},
 'fl': {'cover': 'dark', 'photo': 'fl_teaser.jpg', 'photo2': 'px_14279588.jpg', 'photo3': 'px_14087328.jpg', 'photo4': 'px_16521273.jpg', 'pos2': '50% 48%', 'pos3': '50% 60%',
  'ua': dict(badgeC='', title1='Ford Frontline', title2='дешевший за Ranger', sub='Простий робочий пікап без наворотів',
             items=['Робочий пікап без зайвих наворотів', 'Для фермерів, майстрів і малого бізнесу', 'Прем\'єра — у 2027 році', 'Ціну й мотори поки не назвали'],
             factsnote='далі цифри →', big='−20', bigunit='%', bigcap='на стільки дешевше обійдуться матеріали, ніж для Ranger',
             badge='2027', badgesub='прем\'єра', statsub='Продаватимуть не в США, а на інших ринках',
             q1='А ви б узяли простий пікап', q2='без наворотів, якщо він дешевший за Ranger?')},
 'aus': {'cover': 'dark', 'photo': 'aus_00004.jpg', 'photo2': 'aus_00002.jpg', 'photo3': 'aus_00005.jpg', 'photo4': 'aus_00006.jpg', 'pos2': '50% 55%', 'pos3': '50% 55%',
  'lv': dict(badgeC='', title1='Renault Austral', title2='būs lētāks hibrīds', sub='Mazāk jaudīgs, bet ekonomiskāks',
             items=['Jaunais hibrīds parādīsies 2027. gadā', f'Mazāk jaudīgs nekā pašreizējais ar 200{NB}ZS', 'Ekonomiskāks un ar mazākiem CO₂ izmešiem', 'Austral ar to maksās lētāk'],
             factsnote='tālāk skaitļi →', big=f'28{NB}990', bigunit=f'{NB}€', bigcap='Austral hibrīda cena Latvijā tagad',
             badge=f'200{NB}ZS', badgesub='pašreizējā hibrīda jauda', statsub='2027 – jaunais hibrīds',
             q1='Vai jūs izvēlētos mazāk jaudīgu,', q2='bet lētāku Austral?')},
}

DAYS = {
 '2026-12-15': {'ua': ['sky', 'fl'], 'lv': ['sky', 'aus']},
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
