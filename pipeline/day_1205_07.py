import asyncio, os, sys
sys.path.insert(0, '/home/claude/day')
import tpl
from tpl import *
from playwright.async_api import async_playwright

# Creatives for 5–7.12.2026 (Friday batch). 10:00 = light (edit) cover, 20:00 = dark cover.
REPO = '/home/claude/am-media'

CR = {'lucid_': 'Lucid', 'mcl_': 'McLaren', 'sf_': 'Hyundai', 'alpina_': 'BMW', 'alfa_': 'Alfa Romeo', 'subaru_': 'Subaru'}
for f in os.listdir('/home/claude/day/photos'):
    for pre, b in CR.items():
        if f.startswith(pre):
            tpl.PHOTO_CR[f] = {'ua': f'Фото: {b}', 'lv': f'Foto: {b}'}

NB = '\u00a0'
N = {
 'lucid': {'cover': 'edit', 'photo': 'lucid_f1.jpg', 'photo2': 'lucid_a2.jpg', 'photo3': 'lucid_hero.jpg', 'photo4': 'lucid_a3.jpg', 'pos2': '50% 55%', 'pos3': '50% 60%',
  'ua': dict(t1='Lucid Gravity:', t2=f'1{NB}002{NB}км на одному заряді', sub='Новий світовий рекорд для електричних SUV',
             items=['Маршрут — через усю Францію', '27 годин у дорозі', f'Від +3 до +14{NB}°C і дощ', f'839{NB}к.с. і батарея на 123{NB}кВт·год'],
             factsnote='далі цифри →', big=f'1{NB}002', bigunit=f'{NB}км', bigcap='без підзарядки',
             badge=f'935{NB}км', badgesub='попередній рекорд', statsub=f'739{NB}км — запас ходу за WLTP',
             q1='А скільки ваше авто проїжджає', q2='на одному баку чи заряді?'),
  'lv': dict(t1='Lucid Gravity:', t2=f'1002{NB}km ar vienu uzlādi', sub='Jauns pasaules rekords elektriskajiem SUV',
             items=['Maršruts – cauri visai Francijai', '27 stundas ceļā', f'No +3 līdz +14{NB}°C un lietus', f'839{NB}ZS un 123{NB}kWh akumulators'],
             factsnote='tālāk skaitļi →', big='1002', bigunit=f'{NB}km', bigcap='bez uzlādes',
             badge=f'935{NB}km', badgesub='iepriekšējais rekords', statsub=f'739{NB}km – nobraukums pēc WLTP',
             q1='Cik tālu jūsu auto nobrauc ar vienu', q2='degvielas tvertni vai uzlādi?')},
 'mclaren': {'cover': 'dark', 'photo': 'mcl_hero.jpg', 'photo2': 'mcl_kiwi.jpg', 'photo3': 'mcl_750s.jpg', 'photo4': 'mcl_v8.jpg', 'pos2': '50% 50%', 'pos3': '50% 55%',
  'ua': dict(badgeC='', title1='McLaren McL 820:', title2=f'820{NB}к.с. з V6', sub='Найпотужніший серійний суперкар McLaren',
             items=[f'Гібрид з V6 3,0{NB}л і двома турбінами', f'820{NB}к.с. і 800{NB}Нм', f'До сотні — за 2,9{NB}с', 'Прем\'єра — у 2027 році'],
             factsnote='далі цифри →', big='820', bigunit=f'{NB}к.с.', bigcap='разом з електромотором',
             badge=f'750{NB}к.с.', badgesub='у 750S, який він замінить', statsub=f'2,9{NB}с — до 100{NB}км/год',
             q1='А що виберете ви: класичний V8', q2='чи гібридний V6?'),
  'lv': dict(badgeC='', title1='McLaren McL 820:', title2=f'820{NB}ZS ar V6', sub='Jaudīgākais sērijveida McLaren superauto',
             items=[f'Hibrīds ar 3,0{NB}l V6 un divām turbīnām', f'820{NB}ZS un 800{NB}Nm', f'0–100{NB}km/h – 2,9{NB}s', 'Pirmizrāde – 2027. gadā'],
             factsnote='tālāk skaitļi →', big='820', bigunit=f'{NB}ZS', bigcap='kopā ar elektromotoru',
             badge=f'750{NB}ZS', badgesub='750S, ko tas aizstās', statsub=f'2,9{NB}s – līdz 100{NB}km/h',
             q1='Ko izvēlētos jūs: klasisko V8', q2='vai hibrīda V6?')},
 'santafe': {'cover': 'edit', 'photo': 'sf_1.jpg', 'photo2': 'sf_2.jpg', 'photo3': 'sf_1.jpg', 'photo4': 'sf_2.jpg', 'pos2': '50% 45%', 'pos3': '70% 50%',
  'ua': dict(t1='Hyundai Santa Fe:', t2='нове «обличчя»', sub='Перші офіційні фото оновлення',
             items=['Нове світло H-Edge Lighting', 'Гостріша передня частина', '«Квадратний» характер залишили', 'Повністю покажуть у грудні'],
             factsnote='далі цифри →', big='960+', bigunit=f'{NB}км', bigcap='запас ходу Santa Fe з range extender',
             badge='2027', badgesub='перша половина року', statsub='2023 — рік виходу нинішнього покоління',
             q1='А вам подобається', q2='«квадратний» Santa Fe?'),
  'lv': dict(t1='Hyundai Santa Fe:', t2='jauna “seja”', sub='Pirmie oficiālie atjauninājuma attēli',
             items=['Jaunas H-Edge Lighting gaismas', 'Asāka priekšpuse', '“Kantainais” raksturs saglabāts', 'Pilnībā parādīs decembrī'],
             factsnote='tālāk skaitļi →', big='960+', bigunit=f'{NB}km', bigcap='Santa Fe ar range extender nobraukums',
             badge='2027', badgesub='gada pirmā puse', statsub='2023 – pašreizējās paaudzes debija',
             q1='Vai jums patīk', q2='“kantainais” Santa Fe?')},
 'alpina': {'cover': 'dark', 'photo': 'alpina_1.jpg', 'photo2': 'alpina_2.jpg', 'photo3': 'alpina_f3.jpg', 'photo4': 'alpina_f4.jpg', 'pos2': '50% 55%', 'pos3': '50% 60%',
  'ua': dict(badgeC='', title1='BMW Alpina:', title2='перші моделі B7 і XB7', sub='Новий ексклюзивний бренд BMW',
             items=['Седан B7 — дебют у 2027 році', 'Кросовер XB7 — пізніше того ж року', 'Прототип тестують у Нардо', 'Швидкість і комфорт у далеких поїздках'],
             factsnote='далі цифри →', big='1965', bigunit='', bigcap='рік заснування Alpina',
             badge='2022', badgesub='BMW домовилася про купівлю', statsub='2026 — бренд повністю належить BMW',
             q1='А що виберете ви: седан B7', q2='чи кросовер XB7?'),
  'lv': dict(badgeC='', title1='BMW Alpina:', title2='pirmie modeļi B7 un XB7', sub='Jauns ekskluzīvs BMW zīmols',
             items=['Sedans B7 – debija 2027. gadā', 'Apvidnieks XB7 – vēlāk tajā pašā gadā', 'Prototipu testē Nardo trasē', 'Ātrums un komforts garos braucienos'],
             factsnote='tālāk skaitļi →', big='1965', bigunit='', bigcap='Alpina dibināšanas gads',
             badge='2022', badgesub='BMW vienojās par iegādi', statsub='2026 – zīmols pilnībā pieder BMW',
             q1='Ko izvēlētos jūs: sedanu B7', q2='vai apvidnieku XB7?')},
 'alfa': {'cover': 'edit', 'photo': 'alfa_giulia04.jpg', 'photo2': 'alfa_junior10.jpg', 'photo3': 'alfa_stelvio09.jpg', 'photo4': 'alfa_junior04.jpg', 'pos2': '50% 50%', 'pos3': '50% 55%',
  'ua': dict(t1='Alfa Romeo:', t2='оновлення всієї лінійки', sub='Що нового в моделях 2027 року',
             items=['Junior: версія Ti Super з масажем сидіння', 'Giulia і Stelvio: камера стеження за водієм', 'Новий синій колір Blu Anodizzato', 'Tonale: нові 20-дюймові диски'],
             factsnote='далі цифри →', big='520', bigunit=f'{NB}к.с.', bigcap='Giulia і Stelvio Quadrifoglio',
             badge=f'280{NB}к.с.', badgesub='електрична Junior Veloce', statsub='2015 — рік виходу Giulia',
             q1='А яку Alfa Romeo', q2='ви б узяли?'),
  'lv': dict(t1='Alfa Romeo:', t2='viss modeļu klāsts atjaunināts', sub='Kas jauns 2027. gada modeļos',
             items=['Junior: Ti Super versija ar sēdekļa masāžu', 'Giulia un Stelvio: vadītāja uzraudzības kamera', 'Jauna zila krāsa Blu Anodizzato', 'Tonale: jauni 20 collu diski'],
             factsnote='tālāk skaitļi →', big='520', bigunit=f'{NB}ZS', bigcap='Giulia un Stelvio Quadrifoglio',
             badge=f'280{NB}ZS', badgesub='elektriskais Junior Veloce', statsub='2015 – Giulia debija',
             q1='Kuru Alfa Romeo', q2='jūs izvēlētos?')},
 'subaru': {'cover': 'dark', 'photo': 'subaru_mv.jpg', 'photo2': 'subaru_f1.jpg', 'photo3': 'subaru_turbo.jpg', 'photo4': 'subaru_sti.jpg', 'pos2': '50% 40%', 'pos3': '50% 60%',
  'ua': dict(badgeC='', title1='Subaru Crosstrek tb:', title2='тепер з турбо', sub='1,8-літровий турбо-«оппозитник»',
             items=[f'177{NB}к.с. і 300{NB}Нм', 'Постійний повний привід', 'Повітрозабірник на капоті', 'Поки що лише для Японії'],
             factsnote='далі цифри →', big='177', bigunit=f'{NB}к.с.', bigcap=f'з мотора 1,8{NB}л',
             badge=f'300{NB}Нм', badgesub='крутний момент', statsub=f'200{NB}мм — кліренс',
             q1='А ви б хотіли турбо-Crosstrek', q2='у нас?'),
  'lv': dict(badgeC='', title1='Subaru Crosstrek tb:', title2='tagad ar turbo', sub=f'1,8{NB}l turbo bokseru motors',
             items=[f'177{NB}ZS un 300{NB}Nm', 'Pastāvīgā pilnpiedziņa', 'Gaisa ieplūde uz motora pārsega', 'Pagaidām tikai Japānai'],
             factsnote='tālāk skaitļi →', big='177', bigunit=f'{NB}ZS', bigcap=f'no 1,8{NB}l motora',
             badge=f'300{NB}Nm', badgesub='griezes moments', statsub=f'200{NB}mm – klīrenss',
             q1='Vai jūs gribētu turbo Crosstrek', q2='arī pie mums?')},
}

DAYS = {
 '2026-12-05': {'ua': ['lucid', 'mclaren'], 'lv': ['lucid', 'mclaren']},
 '2026-12-06': {'ua': ['santafe', 'alpina'], 'lv': ['santafe', 'alpina']},
 '2026-12-07': {'ua': ['alfa', 'subaru'], 'lv': ['alfa', 'subaru']},
}
ONLY = sys.argv[1:]  # optional: keys or dates to render

async def main():
    jobs = []
    for date, per in DAYS.items():
        for mk, keys in per.items():
            m = MK[mk]; d = f'{REPO}/{date}/{mk}'; os.makedirs(d, exist_ok=True)
            for key in keys:
                if ONLY and key not in ONLY and date not in ONLY: continue
                n = dict(N[key]); t = n[mk]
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
