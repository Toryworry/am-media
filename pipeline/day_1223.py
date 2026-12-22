import asyncio, os, sys
sys.path.insert(0, '/home/claude/day')
import tpl
from tpl import *
from playwright.async_api import async_playwright

# Creatives for 23.12.2026. 10:00 = light (edit) cover, 20:00 = dark cover.
REPO = '/home/claude/am-media'
CR = {'hrc_': 'Honda', 'bx_': 'Porsche'}
for f in os.listdir('/home/claude/day/photos'):
    for pre, b in CR.items():
        if f.startswith(pre):
            tpl.PHOTO_CR[f] = {'ua': f'Фото: {b}', 'lv': f'Foto: {b}'}

NB = '\u00a0'
N = {
 'civic': {'cover': 'edit', 'photo': 'hrc_front.jpg', 'photo2': 'hrc_rear.jpg', 'photo3': 'hrc_front_det.jpg', 'photo4': 'hrc_rear_det.jpg', 'pos2': '50% 55%', 'pos3': '50% 50%',
  'ua': dict(t1='Civic Type R HRC', t2='<br>іде в серію', sub='Honda підтвердила серійну версію спортивного концепту',
             items=['Це серійна версія концепту 2026 року', f'Прем\'єра — 15–17{NB}січня в{NB}Токіо', 'Поруч покажуть оновлену Type R', 'Характеристик і ціни ще немає'],
             factsnote='далі цифри →', big='330', bigunit=f'{NB}к.с.', bigcap='має звичайна Type R',
             badge=f'2,0{NB}л', badgesub='турбомотор', statsub='Потужність версії HRC ще не назвали',
             qsize=96, q1='А ви б узяли', q2=f'<br>такий Civic Type{NB}R?'),
  'lv': dict(t1='Civic Type R HRC', t2='<br>dodas ražošanā', sub='Honda apstiprinājusi sportiskā koncepta sērijveida versiju',
             items=['Tā ir 2026. gada koncepta sērijveida versija', f'Pirmizrāde – 15.–17.{NB}janvārī Tokijā', 'Blakus parādīs atjaunoto Type R', 'Tehnisko datu un cenas vēl nav'],
             factsnote='tālāk skaitļi →', big='330', bigunit=f'{NB}ZS', bigcap='ir parastajam Type R',
             badge=f'2,0{NB}l', badgesub='turbodzinējs', statsub='HRC versijas jaudu vēl nav nosaukuši',
             qsize=88, q1='Vai jūs gribētu', q2=f'<br>šādu Civic Type{NB}R?')},
 'boxster': {'cover': 'dark', 'photo': 'bx_studio.jpg', 'photo2': 'bx_fi.jpg', 'photo3': 'bx_t.jpg', 'photo4': 'bx_lv.jpg', 'pos2': '50% 55%', 'pos3': '50% 62%',
  'ua': dict(badgeC='', title1='Porsche Boxster', title2='стає електричним', sub='Світова прем\'єра — 23 лютого', 
             items=['Батарея стоїть там, де був мотор', 'Усі версії — задньопривідні', 'Найпотужніший 718 в історії', 'Уперше — підрулювальні задні колеса'],
             factsnote='далі цифри →', big=f'400{NB}000', bigunit='', bigcap='бензинових 718 Boxster випустили',
             badge='40:60', badgesub='розподіл ваги між осями', statsub='Їх виробляли з 2016 до 2025 року',
             qsize=96, q1='А ви б узяли', q2='<br>електричний Boxster?'),
  'lv': dict(badgeC='', title1='Porsche Boxster', title2='kļūst elektrisks', sub='Pasaules pirmizrāde – 23. februārī',
             items=['Akumulators atrodas dzinēja vietā', 'Visas versijas – ar aizmugures piedziņu', 'Jaudīgākais 718 vēsturē', 'Pirmo reizi – stūrējami aizmugures riteņi'],
             factsnote='tālāk skaitļi →', big=f'400{NB}000', bigunit='', bigcap='benzīna 718 Boxster saražoti',
             badge='40:60', badgesub='svara sadalījums starp asīm', statsub='Tos ražoja no 2016. līdz 2025. gadam',
             qsize=88, q1='Vai jūs gribētu', q2='<br>elektrisku Boxster?')},
}

DAYS = {
 '2026-12-23': {'ua': ['civic', 'boxster'], 'lv': ['civic', 'boxster']},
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
