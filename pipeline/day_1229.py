import asyncio, os, sys
sys.path.insert(0, '/home/claude/day')
import tpl
from tpl import *
from playwright.async_api import async_playwright

# Creatives for 29.12.2026. 10:00 = light (edit) cover, 20:00 = dark cover.
REPO = '/home/claude/am-media'
CR = {'zk_': 'Zeekr', 'jag_': 'Jaguar'}
for f in os.listdir('/home/claude/day/photos'):
    for pre, b in CR.items():
        if f.startswith(pre):
            tpl.PHOTO_CR[f] = {'ua': f'Фото: {b}', 'lv': f'Foto: {b}'}

NB = '\u00a0'
N = {
 'zeekr': {'cover': 'edit', 'photo': 'zk_d.jpg', 'photo2': 'zk_e.jpg', 'photo3': 'zk_c.jpg', 'photo4': 'zk_a.jpg', 'pos2': '50% 60%', 'pos3': '50% 60%',
  'ua': dict(t1='Zeekr 001 заряджається', t2='<br>за 5,5 хвилини', sub='Приблизно як заправка звичайного авто',
             items=[f'Потужність зарядки — до 1,32{NB}МВт', f'До 760{NB}км на одному заряді', f'До 912{NB}к.с. і 2,83{NB}с до 100{NB}км/год', 'Продажі в Китаї — з 8 січня'],
             factsnote='далі цифри →', big='5,5', bigunit=f'{NB}хв', bigcap='заряд від 10 до 80%',
             badge=f'1,32{NB}МВт', badgesub='потужність зарядки', statsub=f'Батарея 95{NB}кВт·год',
             qsize=66, q1='А ви б перейшли на електромобіль,', q2=f'<br>якби він заряджався за{NB}5{NB}хвилин?'),
  'lv': dict(t1='Zeekr 001 uzlādējas', t2='<br>5,5 minūtēs', sub='Aptuveni kā parastas automašīnas uzpilde',
             items=[f'Uzlādes jauda – līdz 1,32{NB}MW', f'Līdz 760{NB}km ar vienu uzlādi', f'Līdz 912{NB}ZS un 2,83{NB}s līdz 100{NB}km/h', 'Pārdošana Ķīnā – no 8. janvāra'],
             factsnote='tālāk skaitļi →', big='5,5', bigunit=f'{NB}min', bigcap='uzlāde no 10 līdz 80%',
             badge=f'1,32{NB}MW', badgesub='uzlādes jauda', statsub=f'Akumulators 95{NB}kWh',
             qsize=66, q1='Vai jūs pārsēstos uz elektroauto,', q2=f'<br>ja to varētu uzlādēt 5{NB}minūtēs?')},
 'ipace': {'cover': 'dark', 'photo': 'jag_el.jpg', 'photo2': 'jag_e1.jpg', 'photo3': 'jag_cs1.jpg', 'photo4': 'jag_e3.jpg', 'pos2': '50% 55%', 'pos3': '50% 50%',
  'ua': dict(badgeC='', title1='Jaguar I-Pace обмежать', title2='до 90% заряду', sub='Назавжди — через ризик перегріву батареї',
             items=['Стосується авто до кінця 2021 модельного року', 'З великим пробігом — до 80% заряду', 'Оновлення безкоштовне, в офіційному сервісі', 'Компенсації Jaguar не пропонує'],
             factsnote='далі цифри →', big='423', bigunit=f'{NB}км', bigcap=f'запас ходу замість 470{NB}км',
             badge='90%', badgesub='максимальний заряд', statsub='З великим пробігом — до 80%',
             qsize=80, q1='А ви б купили вживаний <span style="white-space:nowrap">I-Pace</span>', q2='<br>після такої новини?'),
  'lv': dict(badgeC='', title1='Jaguar I-Pace uzlādi', title2='ierobežos līdz 90%', sub='Uz visiem laikiem – akumulatora pārkaršanas riska dēļ',
             items=['Attiecas uz auto līdz 2021. modeļa gadam', 'Ar lielu nobraukumu – līdz 80%', 'Bezmaksas atjauninājums oficiālajā servisā', 'Kompensāciju Jaguar nepiedāvā'],
             factsnote='tālāk skaitļi →', big='423', bigunit=f'{NB}km', bigcap=f'nobraukums 470{NB}km vietā',
             badge='90%', badgesub='maksimālā uzlāde', statsub='Ar lielu nobraukumu – līdz 80%',
             qsize=80, q1='Vai jūs pirktu lietotu <span style="white-space:nowrap">I-Pace</span>', q2='<br>pēc šādām ziņām?')},
}

DAYS = {
 '2026-12-29': {'ua': ['zeekr', 'ipace'], 'lv': ['zeekr', 'ipace']},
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
