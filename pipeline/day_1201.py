import asyncio, os, sys
sys.path.insert(0, '/home/claude/day')
import tpl
from tpl import *
from playwright.async_api import async_playwright

# Creatives for 1.12.2026. Per-market news lists: DAYS[date][mk].
REPO = '/home/claude/am-media'

CR = {'gma_gma_': 'GMA'}
for f in os.listdir('/home/claude/day/photos'):
    for pre, b in CR.items():
        if f.startswith(pre):
            tpl.PHOTO_CR[f] = {'ua': f'Фото: {b}', 'lv': f'Foto: {b}'}

NB = '\u00a0'
N = {
 'phev': {'cover': 'edit', 'photo': 'phev_px_9799995.jpg', 'photo2': 'phev_px_3846205.jpg', 'photo3': 'phev_px_9800006.jpg', 'photo4': 'phev_px_8349487.jpg', 'pos2': '50% 50%', 'pos3': '50% 50%',
  'ua': dict(t1='Плагін-гібриди:', t2=f'відстрочка до 2030{NB}року', sub='Єврокомісія пропонує не посилювати правила',
             items=['Жорсткіші правила мали діяти з 29 листопада', f'Пільга — лише для гібридів з 80+{NB}км на електриці', 'З 2030 року — облік реальної витрати', 'Рішення ще мають розглянути країни ЄС'],
             factsnote='далі цифри →', big='6', bigunit=f'{NB}разів', bigcap='більше CO₂ у реальній їзді, ніж за документами',
             badge=f'80{NB}км', badgesub='на електриці для пільги', statsub='До кінця 2029 року — старі правила',
             q1='А що виберете ви: плагін-гібрид,', q2='звичайний гібрид чи електромобіль?'),
  'lv': dict(t1='Uzlādējamie hibrīdi:', t2=f'atlikums līdz 2030.{NB}gadam', sub='Eiropas Komisija ierosina nepastiprināt noteikumus',
             items=['Stingrākiem noteikumiem bija jāsāk darboties 29. novembrī', f'Atvieglojums – tikai hibrīdiem ar 80+{NB}km ar elektrību', 'No 2030. gada – reālā patēriņa uzskaite', 'Lēmumu vēl izskatīs ES valstis'],
             factsnote='tālāk skaitļi →', big='6', bigunit=f'{NB}reizes', bigcap='vairāk CO₂ reāli nekā pēc dokumentiem',
             badge=f'80{NB}km', badgesub='ar elektrību atvieglojumam', statsub='Līdz 2029. gada beigām – vecie noteikumi',
             q1='Ko izvēlētos jūs: uzlādējamo hibrīdu,', q2='parasto hibrīdu vai elektroauto?')},
 'gma': {'cover': 'dark', 'photo': 'gma_gma_17.jpg', 'photo2': 'gma_gma_rear.jpg', 'photo3': 'gma_gma_22.jpg', 'photo4': 'gma_gma_16.jpg', 'pos2': '50% 50%', 'pos3': '50% 50%',
  'ua': dict(badgeC='', title1='McLaren проти Мюррея:', title2='суд через GMA S1', sub='Компанія вважає, що суперкар скопіював F1',
             items=['Мюррей сам створював McLaren F1', 'Водій по центру і чотири круглі ліхтарі', f'V12 на 690{NB}к.с. і лише механіка', 'GMA захищатиметься в суді'],
             factsnote='далі цифри →', big='64', bigunit='', bigcap='стільки GMA S1 побудують, усі вже розкупили',
             badge=f'690{NB}к.с.', badgesub='потужність', statsub=f'12{NB}100 об/хв — максимальні оберти',
             q1=f'А як вважаєте ви: GMA{NB}S1{NB}—', q2=f'це копія McLaren{NB}F1 чи данина легенді?'),
  'lv': dict(badgeC='', title1='McLaren pret Mariju:', title2='tiesa GMA S1 dēļ', sub='Uzņēmums uzskata, ka superauto nokopēja F1',
             items=['Marijs pats radīja McLaren F1', 'Vadītājs centrā un četri apaļi lukturi', f'V12 ar 690{NB}ZS un tikai manuālā kārba', 'GMA aizstāvēsies tiesā'],
             factsnote='tālāk skaitļi →', big='64', bigunit='', bigcap='tik GMA S1 uzbūvēs, visi jau izpirkti',
             badge=f'690{NB}ZS', badgesub='jauda', statsub=f'12{NB}100 apgr./min – maksimālie apgriezieni',
             q1='Kā jums šķiet: GMA S1 ir McLaren F1', q2='kopija vai cieņas apliecinājums leģendai?')},
}

DAYS = {
 '2026-12-01': {'ua': ['phev', 'gma'], 'lv': ['phev', 'gma']},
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
