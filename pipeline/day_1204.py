import asyncio, os, sys
sys.path.insert(0, '/home/claude/day')
import tpl
from tpl import *
from playwright.async_api import async_playwright

# Creatives for 4.12.2026. 10:00 Honda Alpha (light), 20:00 Hyundai Neira (dark).
REPO = '/home/claude/am-media'

CR = {'honda_honda_': 'Honda', 'hyundai_hyundai_': 'Hyundai'}
for f in os.listdir('/home/claude/day/photos'):
    for pre, b in CR.items():
        if f.startswith(pre):
            tpl.PHOTO_CR[f] = {'ua': f'Фото: {b}', 'lv': f'Foto: {b}'}

NB = ' '
P = {}  # photo choices, filled in below after reviewing downloads
N = {
 'honda': {'cover': 'edit', 'photo': 'honda_honda_ext1.jpg', 'photo2': 'honda_honda_bannercrop.jpg', 'photo3': 'honda_honda_int1.jpg', 'photo4': 'honda_honda_cs3.jpg', 'pos2': '50% 50%', 'pos3': '50% 55%',
  'ua': dict(t1='Нова Honda Alpha', t2='їде в Європу', sub='Електрокросовер серії Honda 0',
             items=[f'165{NB}к.с., передній привід', f'З 15 до 80% — за 32 хвилини', f'Кліренс 220{NB}мм', 'У Європі — з 2027 року'],
             factsnote='далі цифри →', big='502', bigunit=f'{NB}км', bigcap='на одному заряді',
             badge=f'4,36{NB}м', badgesub='довжина', statsub=f'548{NB}л — багажник',
             q1='А ви б узяли електричну', q2='Honda Alpha?'),
  'lv': dict(t1='Jaunā Honda Alpha', t2='nāk uz Eiropu', sub='Honda 0 sērijas elektriskais krosovers',
             items=[f'165{NB}ZS, priekšpiedziņa', f'No 15 līdz 80% – 32 minūtēs', f'Klīrenss 220{NB}mm', 'Eiropā – no 2027. gada'],
             factsnote='tālāk skaitļi →', big='502', bigunit=f'{NB}km', bigcap='ar vienu uzlādi',
             badge=f'4,36{NB}m', badgesub='garums', statsub=f'548{NB}l – bagāžnieks',
             q1='Vai jūs izvēlētos elektrisko', q2='Honda Alpha?')},
 'neira': {'cover': 'dark', 'photo': 'hyundai_hyundai_meta.jpg', 'photo2': 'hyundai_hyundai_pr.jpg', 'photo3': 'hyundai_hyundai_gaw.jpg', 'photo4': 'hyundai_hyundai_cluster.jpg', 'pos2': '50% 50%', 'pos3': '50% 55%',
  'ua': dict(badgeC='', title1='7-місний Hyundai', title2='за 17 тисяч євро', sub='Новий електромобіль Neira',
             items=['7 місць у три ряди', 'Дві 12,3-дюймові панелі', '«Близнюк» Kia Carens Clavis EV', 'Поки — лише в Індонезії'],
             factsnote='далі цифри →', big=f'17{NB}000{NB}€', bigunit='', bigcap='стартова ціна',
             badge='7', badgesub='місць', statsub='2027 — перші авто покупцям',
             q1='А ви б узяли 7-місний', q2='електромобіль від Hyundai?'),
  'lv': dict(badgeC='', title1='7 vietīgs Hyundai', title2='par 17 000 eiro', sub='Jaunais elektroauto Neira',
             items=['7 vietas trīs rindās', 'Divi 12,3 collu displeji', 'Kia Carens Clavis EV “dvīnis”', 'Pagaidām – tikai Indonēzijā'],
             factsnote='tālāk skaitļi →', big=f'17{NB}000{NB}€', bigunit='', bigcap='sākuma cena',
             badge='7', badgesub='vietas', statsub='2027 – pirmie auto pircējiem',
             q1=f'Vai jūs izvēlētos 7{NB}vietīgu', q2='Hyundai elektroauto?')},
}
for k, v in P.items():
    N[k].update(v)

DAYS = {
 '2026-12-04': {'ua': ['honda', 'neira'], 'lv': ['honda', 'neira']},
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
