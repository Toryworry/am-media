import asyncio, os, sys
sys.path.insert(0, '/home/claude/day')
import tpl
from tpl import *
from playwright.async_api import async_playwright

# Creatives for 8.12.2026. 10:00 Leapmotor B03 (light), 20:00 BMW Motorway Assistant (dark).
REPO = '/home/claude/am-media'

CR = {'leap_': 'Leapmotor', 'bmw_': 'BMW'}
for f in os.listdir('/home/claude/day/photos'):
    for pre, b in CR.items():
        if f.startswith(pre):
            tpl.PHOTO_CR[f] = {'ua': f'Фото: {b}', 'lv': f'Foto: {b}'}

NB = '\u00a0'
N = {
 'leap': {'cover': 'edit', 'photo': 'leap_b03_1.jpg', 'photo2': 'leap_b03_2.jpg', 'photo3': 'leap_b03_3.jpg', 'photo4': 'leap_b03_2.jpg', 'pos2': '50% 68%', 'pos3': '50% 62%',
  'ua': dict(t1='Leapmotor B03', t2=f'<br>від 23{NB}400{NB}€', sub='Новий електрохетчбек уже можна замовити в Європі',
             items=[f'До 197{NB}к.с., передній привід', 'З 10 до 80% — за 21 хвилину', f'Багажник до 1{NB}130{NB}л', 'Збирають в Іспанії'],
             factsnote='далі цифри →', big='390', bigunit=f'{NB}км', bigcap='на одному заряді',
             badge=f'4,18{NB}м', badgesub='довжина', statsub='14,6″ — екран у салоні',
             q1='А ви б узяли Leapmotor B03', q2=f'за{NB}23{NB}400{NB}€?'),
  'lv': dict(t1='Leapmotor B03', t2=f'<br>no 23{NB}400{NB}€', sub='Jauno elektrisko hečbeku jau var pasūtīt Eiropā',
             items=[f'Līdz 197{NB}ZS, priekšpiedziņa', 'No 10 līdz 80% – 21 minūtē', f'Bagāžnieks līdz 1{NB}130{NB}l', 'Ražo Spānijā'],
             factsnote='tālāk skaitļi →', big='390', bigunit=f'{NB}km', bigcap='ar vienu uzlādi',
             badge=f'4,18{NB}m', badgesub='garums', statsub='14,6″ – ekrāns salonā',
             q1='Vai jūs izvēlētos Leapmotor B03', q2=f'par{NB}23{NB}400{NB}eiro?')},
 'bmw': {'cover': 'dark', 'photo': 'bmw_ma_P90652802.jpg', 'photo2': 'bmw_ma_P90652818.jpg', 'photo3': 'bmw_ma_P90626840.jpg', 'photo4': 'bmw_ma_P90652801.jpg', 'pos2': '50% 60%', 'pos3': '50% 45%',
  'ua': dict(badgeC='', title1='BMW без рук', title2='у 21 країні', sub='Новий iX3 може їхати трасою без рук на кермі',
             items=[f'Без рук — до 130{NB}км/год', 'За дорогою все одно треба стежити', 'Лише новий iX3 і Neue Klasse', 'Оновлення «по повітрю» до кінця року'],
             factsnote='далі цифри →', big='130', bigunit=f'{NB}км/год', bigcap='без рук на кермі',
             badge='21', badgesub='країна', statsub=f'360{NB}000{NB}км доріг у Європі, Північній Америці та Японії',
             q1='А ви б довірили BMW', q2='кермо на трасі?'),
  'lv': dict(badgeC='', title1='BMW bez rokām', title2='21 valstī', sub='Jaunais iX3 var braukt pa šoseju bez rokām uz stūres',
             items=[f'Bez rokām – līdz 130{NB}km/h', 'Ceļam joprojām jāseko', 'Tikai jaunais iX3 un Neue Klasse', 'Bezvadu atjauninājums līdz gada beigām'],
             factsnote='tālāk skaitļi →', big='130', bigunit=f'{NB}km/h', bigcap='bez rokām uz stūres',
             badge='21', badgesub='valsts', statsub=f'360{NB}000{NB}km ceļu Eiropā, Ziemeļamerikā un Japānā',
             q1='Vai jūs uzticētu BMW', q2='stūri uz šosejas?')},
}

DAYS = {
 '2026-12-08': {'ua': ['leap', 'bmw'], 'lv': ['leap', 'bmw']},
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
