import asyncio, os, sys
sys.path.insert(0, '/home/claude/day')
import tpl
from tpl import *
from playwright.async_api import async_playwright

# Creatives for 2.12.2026. Per-market news lists: DAYS[date][mk].
REPO = '/home/claude/am-media'

CR = {'kgm_kgm_': 'KGM', 'byd_byd_': 'BYD'}
for f in os.listdir('/home/claude/day/photos'):
    for pre, b in CR.items():
        if f.startswith(pre):
            tpl.PHOTO_CR[f] = {'ua': f'Фото: {b}', 'lv': f'Foto: {b}'}

NB = '\u00a0'
N = {
 'kgm': {'cover': 'edit', 'photo': 'kgm_kgm_2.jpg', 'photo2': 'kgm_kgm_1.jpg', 'photo3': 'kgm_kgm_3.jpg', 'photo4': 'kgm_kgm_5.jpg', 'pos2': '50% 50%', 'pos3': '50% 45%',
  'ua': dict(t1='Новий Rexton:', t2='тепер плагін-гібрид', sub='KGM (колишній SsangYong) розкрив характеристики',
             items=['Несучий кузов замість рами', 'Платформа й батареї — від Chery', f'Зарядка 30→80% менш ніж за 15{NB}хв', 'Продажі в Кореї — з січня 2027 року'],
             factsnote='далі цифри →', big='141', bigunit=f'{NB}км', bigcap='на електриці',
             badge=f'1191{NB}км', badgesub='з повною батареєю і баком', statsub=f'32,4{NB}кВт·год — більша батарея',
             q1='А що виберете ви: рамний позашляховик', q2='чи гібридний кросовер?'),
  'lv': dict(t1='Jaunais Rexton:', t2='tagad uzlādējamais hibrīds', sub='KGM (agrāk SsangYong) atklāja tehniskos datus',
             items=['Nesošā virsbūve rāmja vietā', 'Platforma un akumulatori – no Chery', f'Uzlāde 30→80 % mazāk nekā 15{NB}min', 'Pārdošana Korejā – no 2027. gada janvāra'],
             factsnote='tālāk skaitļi →', big='141', bigunit=f'{NB}km', bigcap='ar elektrību',
             badge=f'1191{NB}km', badgesub='ar pilnu akumulatoru un bāku', statsub=f'32,4{NB}kWh – lielākais akumulators',
             q1='Ko izvēlētos jūs: rāmja apvidus auto', q2='vai hibrīda krosoveru?')},
 'byd': {'cover': 'dark', 'photo': 'byd_byd_steering-2.jpg', 'photo2': 'byd_byd_steering-4.jpg', 'photo3': 'byd_byd_ti9-3.jpg', 'photo4': 'byd_byd_steering-5.jpg', 'pos2': '50% 55%', 'pos3': '50% 60%',
  'ua': dict(badgeC='', title1='Кермо ховається', title2=f'в панель за 10{NB}секунд', sub=f'BYD Fang Cheng Bao Tai{NB}9 — перше таке серійне авто',
             items=['Кермо без механічного зв\'язку з колесами', 'Ховається лише на стоянці', f'Плагін-гібрид на 536{NB}к.с.', f'До 310{NB}км лише на електриці'],
             factsnote='далі цифри →', big='10', bigunit=f'{NB}с', bigcap='і кермо зникає в панелі',
             badge=f'536{NB}к.с.', badgesub='потужність', statsub=f'5,27{NB}м — довжина',
             q1=f'А ви б хотіли авто, в{NB}якого', q2='кермо ховається в панель?'),
  'lv': dict(badgeC='', title1='Stūre paslēpjas', title2=f'panelī 10{NB}sekundēs', sub=f'BYD Fang Cheng Bao Tai{NB}9 – pirmais šāds sērijveida auto',
             items=['Stūre bez mehāniska savienojuma ar riteņiem', 'Paslēpjas tikai stāvvietā', f'Uzlādējamais hibrīds ar 536{NB}ZS', f'Līdz 310{NB}km tikai ar elektrību'],
             factsnote='tālāk skaitļi →', big='10', bigunit=f'{NB}s', bigcap='un stūre pazūd panelī',
             badge=f'536{NB}ZS', badgesub='jauda', statsub=f'5,27{NB}m – garums',
             q1='Vai jūs gribētu auto, kuram', q2='stūre paslēpjas panelī?')},
}

DAYS = {
 '2026-12-02': {'ua': ['kgm', 'byd'], 'lv': ['kgm', 'byd']},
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
