import asyncio, os, sys
sys.path.insert(0, '/home/claude/day')
import tpl
from tpl import *
from playwright.async_api import async_playwright

# Creatives for 10.12.2026. 10:00 Hyundai Santa Fe facelift (light), 20:00 Mercedes-AMG C53 electric (dark).
REPO = '/home/claude/am-media'

for f in os.listdir('/home/claude/day/photos'):
    if f.startswith('sf_'):
        tpl.PHOTO_CR[f] = {'ua': 'Фото: Hyundai', 'lv': 'Foto: Hyundai'}
    if f.startswith('amg_'):
        tpl.PHOTO_CR[f] = {'ua': 'Фото: Mercedes-AMG', 'lv': 'Foto: Mercedes-AMG'}

NB = '\u00a0'
N = {
 'santafe': {'cover': 'edit', 'ptop': 500, 'photo': 'sf_front-agave-green.jpg', 'photo2': 'sf_rear-three-quarter.jpg', 'photo3': 'sf_dashboard-pleos-connect.jpg', 'photo4': 'sf_xrt-front-dust.jpg', 'pos2': '50% 60%', 'pos3': '50% 50%',
  'ua': dict(t1=f'Santa{NB}Fe', t2='<br>нове обличчя', sub='Hyundai повністю показав оновлену модель',
             items=['Повністю новий передок', 'Вертикальні фари замість низьких ліхтарів', 'Більший екран і нова мультимедіа', 'Позашляхова версія XRT'],
             factsnote='далі цифри →', big='$34', bigunit=f'{NB}тис.', bigcap=f'вживаний Santa{NB}Fe 2024 за даними AUTOMOTO.UA',
             badge='2027', badgesub='старт продажів', statsub='2023 — дебют нинішнього покоління',
             q1=f'А вам більше подобається новий Santa{NB}Fe', q2='чи попередній?'),
  'lv': dict(t1=f'Santa{NB}Fe', t2='<br>jauna seja', sub='Hyundai pilnībā parādīja atjaunināto modeli',
             items=['Pilnībā jauna priekšpuse', 'Vertikāli lukturi zemo vietā', 'Lielāks ekrāns un jauna multivide', 'Bezceļu versija XRT'],
             factsnote='tālāk skaitļi →', big='2027', bigunit='', bigcap='pārdošanas sākums',
             badge='2023', badgesub='paaudzes debija', statsub='XRT – jauna bezceļu versija',
             q1=f'Kurš jums patīk labāk – jaunais Santa{NB}Fe', q2='vai iepriekšējais?')},
 'amg': {'cover': 'dark', 'photo': 'amg_03.jpg', 'photo2': 'amg_06.jpg', 'photo3': 'amg_04.jpg', 'photo4': 'amg_10.jpg', 'pos2': '50% 60%', 'pos3': '50% 60%',
  'ua': dict(badgeC='', title1=f'AMG{NB}C53', title2='тепер електро', sub=f'680{NB}к.с. і звук шестициліндрового мотора',
             items=['Два мотори і повний привід', f'До 666{NB}км на одному заряді', 'Штучний звук і «перемикання передач»', f'10–80% заряду за 22{NB}хвилини'],
             factsnote='далі цифри →', big='680', bigunit=f'{NB}к.с.', bigcap='потужність',
             badge=f'3,2{NB}с', badgesub=f'до 100{NB}км/год', statsub=f'666{NB}км — запас ходу (WLTP)',
             q1='А ви б узяли електричний AMG', q2='зі штучним звуком мотора?'),
  'lv': dict(badgeC='', title1=f'AMG{NB}C53', title2='tagad elektro', sub=f'680{NB}ZS un sešcilindru motora skaņa',
             items=['Divi motori un pilnpiedziņa', f'Līdz 666{NB}km ar vienu uzlādi', 'Mākslīga skaņa un "pārnesumi"', f'10–80% uzlādes 22{NB}minūtēs'],
             factsnote='tālāk skaitļi →', big='680', bigunit=f'{NB}ZS', bigcap='jauda',
             badge=f'3,2{NB}s', badgesub=f'līdz 100{NB}km/h', statsub=f'666{NB}km – nobraukums (WLTP)',
             q1='Vai jūs ņemtu elektrisko AMG', q2='ar mākslīgu motora skaņu?')},
}

DAYS = {
 '2026-12-10': {'ua': ['santafe', 'amg'], 'lv': ['santafe', 'amg']},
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
