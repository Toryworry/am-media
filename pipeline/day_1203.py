import asyncio, os, sys
sys.path.insert(0, '/home/claude/day')
import tpl
from tpl import *
from playwright.async_api import async_playwright

# Creatives for 3.12.2026. Per-market news lists: DAYS[date][mk].
REPO = '/home/claude/am-media'

CR = {'bmw_bmw_': 'BMW Group', 'ford_ford_': 'Ford'}
for f in os.listdir('/home/claude/day/photos'):
    for pre, b in CR.items():
        if f.startswith(pre):
            tpl.PHOTO_CR[f] = {'ua': f'Фото: {b}', 'lv': f'Foto: {b}'}

NB = '\u00a0'
N = {
 'bmw': {'cover': 'edit', 'photo': 'bmw_bmw_p95.jpg', 'photo2': 'bmw_bmw_h1.jpg', 'photo3': 'bmw_bmw_p91.jpg', 'photo4': 'bmw_bmw_p94.jpg', 'pos2': '50% 45%', 'pos3': '50% 62%',
  'ua': dict(t1='Перші нові BMW <span style="text-transform:none">i</span>3:', t2='вже в клієнтів', sub='Електрична «трійка» нового покоління',
             items=['Ключі вручили на конвеєрі в Мюнхені', f'До 469{NB}к.с., повний привід', f'+423{NB}км за 10 хвилин зарядки', 'Інформація — по всій ширині лобового скла'],
             factsnote='далі цифри →', big='912', bigunit=f'{NB}км', bigcap='на одному заряді (WLTP)',
             badge=f'400{NB}кВт', badgesub='максимальна потужність зарядки', statsub=f'469{NB}к.с. — версія 50 xDrive',
             q1='А ви б узяли електричну', q2='«трійку» BMW?'),
  'lv': dict(t1='Pirmie jaunie BMW <span style="text-transform:none">i</span>3:', t2='jau pie klientiem', sub='Jaunās paaudzes elektriskā 3. sērija',
             items=['Atslēgas pasniedza uz konveijera Minhenē', f'Līdz 469{NB}ZS, pilnpiedziņa', f'+423{NB}km 10 minūšu uzlādē', 'Informācija – visā vējstikla platumā'],
             factsnote='tālāk skaitļi →', big='912', bigunit=f'{NB}km', bigcap='ar vienu uzlādi (WLTP)',
             badge=f'400{NB}kW', badgesub='maksimālā uzlādes jauda', statsub=f'469{NB}ZS – versija 50 xDrive',
             q1='Vai jūs izvēlētos elektrisko', q2='BMW 3. sēriju?')},
 'ford': {'cover': 'dark', 'photo': 'ford_ford_capri_y2.jpg', 'photo2': 'ford_ford_build02.jpg', 'photo3': 'ford_ford_expl_c1.jpg', 'photo4': 'ford_ford_capri_ed2.jpg', 'pos2': '50% 50%', 'pos3': '50% 60%',
  'ua': dict(badgeC='', title1='Ford припиняє збирати', title2='авто в Німеччині', sub='Завод у Кельні працює з 1931 року',
             items=['Авто перестануть збирати в червні 2028 року', 'Доля Capri та Explorer поки невідома', '47 років тут збирали Fiesta', 'Деталі для авто робитимуть і далі'],
             factsnote='далі цифри →', big='2300', bigunit='', bigcap='людей втратять роботу',
             badge='1931', badgesub='рік відкриття заводу', statsub='5 нових моделей Ford в Європі до 2029 року',
             q1='А який Ford вам подобається', q2='найбільше?'),
  'lv': dict(badgeC='', title1='Ford beidz ražot', title2='auto Vācijā', sub='Rūpnīca Ķelnē darbojas kopš 1931. gada',
             items=['Auto montāža beigsies 2028. gada jūnijā', 'Capri un Explorer nākotne pagaidām nav zināma', '47 gadus te montēja Fiesta', 'Auto detaļas ražos arī turpmāk'],
             factsnote='tālāk skaitļi →', big='2300', bigunit='', bigcap='cilvēku zaudēs darbu',
             badge='1931', badgesub='rūpnīcas atklāšanas gads', statsub='5 jauni Ford modeļi Eiropā līdz 2029. gadam',
             q1='Kurš Ford jums patīk', q2='visvairāk?')},
}

DAYS = {
 '2026-12-03': {'ua': ['bmw', 'ford'], 'lv': ['bmw', 'ford']},
}
ONLY = sys.argv[1:]  # optional: keys to render

async def main():
    jobs = []
    for date, per in DAYS.items():
        for mk, keys in per.items():
            m = MK[mk]; d = f'{REPO}/{date}/{mk}'; os.makedirs(d, exist_ok=True)
            covers = []
            for key in keys:
                n = dict(N[key]); t = n[mk]
                cov = {'light': cover_light, 'dark': cover_card, 'edit': cover_edit}[n['cover']](m, n, t)
                covers.append(f'file://{d}/{key}_1.jpg')
                if ONLY and key not in ONLY: continue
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
            if isinstance(html, tuple): html = story_final(html[1], html[2])
            await pg.set_viewport_size({'width': w, 'height': h})
            open('/home/claude/day/d.html', 'w').write(html)
            await pg.goto('file:///home/claude/day/d.html'); await pg.evaluate('document.fonts.ready'); await pg.wait_for_timeout(300)
            await pg.screenshot(path=path, type='jpeg', quality=90)
        await b.close()
    print(len(jobs), 'images')

asyncio.run(main())
