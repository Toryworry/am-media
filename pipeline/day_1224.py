import asyncio, os, sys
sys.path.insert(0, '/home/claude/day')
import tpl
from tpl import *
from playwright.async_api import async_playwright

# Creatives for 24.12.2026. 10:00 = light (edit) cover, 20:00 = dark cover.
REPO = '/home/claude/am-media'
CR = {'oct_': 'Škoda', 'vw_': 'Volkswagen'}
for f in os.listdir('/home/claude/day/photos'):
    for pre, b in CR.items():
        if f.startswith(pre):
            tpl.PHOTO_CR[f] = {'ua': f'Фото: {b}', 'lv': f'Foto: {b}'}

NB = '\u00a0'
N = {
 'octavia': {'cover': 'edit', 'photo': 'oct_031.jpg', 'photo2': 'oct_024.jpg', 'photo3': 'oct_062.jpg', 'photo4': 'oct_042.jpg', 'pos2': '50% 78%', 'pos3': '50% 60%',
  'ua': dict(t1='Octavia стала', t2='<br>повним гібридом', sub='Без розетки й від 4,6 л на 100 км',
             items=['Бензиновий 1.5 TSI і два електромотори', f'Потужність — 136 або 170{NB}к.с.', 'Заряджати від розетки не треба', 'У Європі вже приймають замовлення'],
             factsnote='далі цифри →', big='860+', bigunit=f'{NB}км', bigcap='на одному баку',
             badge=f'від 4,6{NB}л', badgesub='витрата на 100 км', statsub=f'Об\'єм бака — 40{NB}л',
             qsize=96, q1='А ви б узяли', q2='<br>гібридну Octavia?'),
  'lv': dict(t1='Octavia kļuvusi', t2='<br>par pilno hibrīdu', sub='Bez kontaktligzdas un no 4,6 l uz 100 km',
             items=['Benzīna 1.5 TSI un divi elektromotori', f'Jauda – 136 vai 170{NB}ZS', 'Nav jāuzlādē no kontaktligzdas', 'Eiropā jau pieņem pasūtījumus'],
             factsnote='tālāk skaitļi →', big='860+', bigunit=f'{NB}km', bigcap='ar vienu bāku',
             badge=f'no 4,6{NB}l', badgesub='patēriņš uz 100 km', statsub=f'Bākas tilpums – 40{NB}l',
             qsize=88, q1='Vai jūs izvēlētos', q2='<br>hibrīda Octavia?')},
 'golf': {'cover': 'dark', 'photo': 'vw_golfnew.jpg', 'photo2': 'vw_wob.jpg', 'photo3': 'vw_id3.jpg', 'photo4': 'vw_id3full.jpg', 'pos2': '50% 50%', 'pos3': '50% 60%',
  'ua': dict(badgeC='', title1='Golf залишає', title2='рідний завод', sub='На його місце у Вольфсбурзі прийде електричний ID.3 Neo',
             items=['Golf збирають у Вольфсбурзі з 1974 року', 'Його виробництво переїжджає до Мексики', 'З 2027 року тут збиратимуть ID.3 Neo', 'Це перший електромобіль ID на цьому заводі'],
             factsnote='далі цифри →', big='4→2', bigunit='', bigcap='складальних ліній залишать у Вольфсбурзі',
             badge='після літа', badgesub='до літа працюють усі 4 лінії', statsub='На місце Golf прийде електричний ID.3 Neo',
             qsize=96, q1='А що виберете ви:', q2=f'<br>Golf чи ID.3?'),
  'lv': dict(badgeC='', title1='Golf pamet', title2='dzimto rūpnīcu', sub='Tā vietā Volfsburgā nāks elektriskais ID.3 Neo',
             items=['Golf Volfsburgā ražo kopš 1974. gada', 'Tā ražošana pārcelsies uz Meksiku', 'No 2027. gada šeit ražos ID.3 Neo', 'Tas būs pirmais ID elektroauto šajā rūpnīcā'],
             factsnote='tālāk skaitļi →', big='4→2', bigunit='', bigcap='tik montāžas līniju paliks Volfsburgā',
             badge='pēc vasaras', badgesub='līdz vasarai strādā visas 4 līnijas', statsub='Golf vietā nāks elektriskais ID.3 Neo',
             qsize=96, q1='Ko izvēlētos jūs:', q2=f'<br>Golf vai ID.3?')},
}

DAYS = {
 '2026-12-24': {'ua': ['octavia', 'golf'], 'lv': ['octavia', 'golf']},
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
