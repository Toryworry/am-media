import asyncio, os, sys
sys.path.insert(0, '/home/claude/day')
import tpl
from tpl import *
from playwright.async_api import async_playwright

# Creatives for 12–14.12.2026 (Friday batch). 10:00 = light (edit) cover, 20:00 = dark cover.
REPO = '/home/claude/am-media'
CR = {'mas_': 'Maserati', 'amg_': 'Mercedes-AMG', 'm5_': 'BMW', 'g90_': 'Genesis'}   # ev_ and q7_ are Pexels: not signed
for f in os.listdir('/home/claude/day/photos'):
    for pre, b in CR.items():
        if f.startswith(pre):
            tpl.PHOTO_CR[f] = {'ua': f'Фото: {b}', 'lv': f'Foto: {b}'}

NB = ' '
N = {
 'ev': {'cover': 'edit', 'photo': 'ev_33508517.jpg', 'photo2': 'ev_9800006.jpg', 'photo3': 'ev_35736773.jpg', 'photo4': 'ev_4678065.jpg', 'pos2': '50% 55%', 'pos3': '50% 50%',
  'ua': dict(t1=f'36,5%{NB}— електро', t2='', sub='Рекорд електромобілів у Європі',
             items=['На 53% більше, ніж торік', 'У Франції — 47% нових авто', 'Деякі моделі розпродані до кінця року', 'Виробники не встигають за попитом'],
             factsnote='далі цифри →', big='36,5', bigunit='%', bigcap='частка електромобілів у листопаді',
             badge='47%', badgesub='Франція', statsub='38% — Німеччина, 34% — Велика Британія',
             q1='А ви б зараз купили', q2='електромобіль?'),
  'lv': dict(t1=f'36,5%{NB}– elektro', t2='', sub='Elektroauto rekords Eiropā',
             items=['Par 53% vairāk nekā pirms gada', 'Francijā – 47% jauno auto', 'Daži modeļi izpārdoti līdz gada beigām', 'Ražotāji netiek līdzi pieprasījumam'],
             factsnote='tālāk skaitļi →', big='36,5', bigunit='%', bigcap='elektroauto daļa novembrī',
             badge='47%', badgesub='Francija', statsub='38% – Vācija, 34% – Lielbritānija',
             q1='Vai jūs tagad pirktu', q2='elektroauto?')},
 'mas': {'cover': 'dark', 'photo': 'mas_3218937.jpg', 'photo2': 'mas_3218949.jpg', 'photo3': 'mas_3218940.jpg', 'photo4': 'mas_3218928.jpg', 'pos2': '50% 45%', 'pos3': '50% 55%',
  'ua': dict(badgeC='', title1='Maserati Tridente', title2='100 років тризубу', sub='Концепт, за яким малюватимуть нові Maserati',
             items=['Двері «крила чайки»', 'Тризуб з металу замість решітки', 'Екран висувається, лише коли потрібен', 'Заводиться механічним ключем'],
             factsnote='далі цифри →', big='100', bigunit=f'{NB}років', bigcap='тризубу Maserati',
             badge='1926', badgesub='перша перемога — Targa Florio', statsub='V8 — новий мотор для майбутніх моделей',
             q1='А вам подобається', q2='новий стиль Maserati?'),
  'lv': dict(badgeC='', title1='Maserati Tridente', title2='trijzobim 100 gadi', sub='Koncepcija nākamajiem Maserati',
             items=['«Kaijas spārnu» durvis', 'Metāla trijzobis restes vietā', 'Ekrāns izbīdās tikai, kad vajadzīgs', 'Iedarbina ar mehānisku atslēgu'],
             factsnote='tālāk skaitļi →', big='100', bigunit=f'{NB}gadi', bigcap='Maserati trijzobim',
             badge='1926', badgesub='pirmā uzvara – Targa Florio', statsub='V8 – jauns motors nākamajiem modeļiem',
             q1='Vai jums patīk', q2='jaunais Maserati stils?')},
 'amg': {'cover': 'edit', 'photo': 'amg_400f3a.jpg', 'photo2': 'amg_2863e9.jpg', 'photo3': 'amg_6c4984.jpg', 'photo4': 'amg_99079e.jpg', 'pos2': '50% 55%', 'pos3': '50% 55%',
  'ua': dict(t1=f'AMG C{NB}53', t2='<br>тепер електро', sub=f'До 680{NB}к.с. і два мотори',
             items=[f'До 680{NB}к.с. і 1{NB}080{NB}Н·м', f'До сотні — за 3,2{NB}с', f'Запас ходу — до 666{NB}км', 'Імітує звук рядної «шістки»'],
             factsnote='далі цифри →', big='3,2', bigunit=f'{NB}с', bigcap=f'до 100{NB}км/год',
             badge=f'94{NB}кВт·год', badgesub='батарея', statsub=f'22{NB}хв — зарядка від 10 до 80%',
             q1='А ви б узяли', q2='електричний AMG?'),
  'lv': dict(t1=f'AMG C{NB}53', t2='<br>tagad elektro', sub=f'Līdz 680{NB}ZS un divi motori',
             items=[f'Līdz 680{NB}ZS un 1{NB}080{NB}Nm', f'0–100{NB}km/h – 3,2{NB}s', f'Nobraukums – līdz 666{NB}km', 'Imitē sešcilindru dzinēja skaņu'],
             factsnote='tālāk skaitļi →', big='3,2', bigunit=f'{NB}s', bigcap=f'0–100{NB}km/h',
             badge=f'94{NB}kWh', badgesub='akumulators', statsub=f'22{NB}min – uzlāde no 10 līdz 80%',
             q1='Vai jūs ņemtu', q2='elektrisko AMG?')},
 'm5': {'cover': 'dark', 'photo': 'm5_01-16x9-st.jpg', 'photo2': 'm5_04-16x9-gy.jpg', 'photo3': 'm5_07-4x3-gy.jpg', 'photo4': 'm5_12-16x9-gy.jpg', 'pos2': '50% 60%', 'pos3': '50% 50%',
  'ua': dict(badgeC='', title1=f'M5{NB}E39 Touring', title2='єдиний у світі', sub='BMW показав універсал, який не пішов у серію',
             items=['Кузов від 540i Touring', f'Атмосферний V8 на 400{NB}к.с.', 'Механіка й задній привід', 'У серію так і не пішов'],
             factsnote='далі цифри →', big=f'20{NB}000+', bigunit=f'{NB}км', bigcap='пробіг прототипу',
             badge=f'400{NB}к.с.', badgesub='потужність', statsub='1 — стільки таких M5 у світі',
             q1='А ви б хотіли такий M5', q2='у гаражі?'),
  'lv': dict(badgeC='', title1=f'M5{NB}E39 Touring', title2='vienīgais pasaulē', sub='BMW parādīja universāli, kas netika ražots',
             items=['Virsbūve no 540i Touring', f'Atmosfērisks V8 ar 400{NB}ZS', 'Manuālā kārba un aizmugurējā piedziņa', 'Sērijā tā arī netika ražots'],
             factsnote='tālāk skaitļi →', big=f'20{NB}000+', bigunit=f'{NB}km', bigcap='prototipa nobraukums',
             badge=f'400{NB}ZS', badgesub='jauda', statsub='1 – tik daudz šādu M5 ir pasaulē',
             q1='Vai jūs gribētu tādu M5', q2='savā garāžā?')},
 'g90': {'cover': 'edit', 'photo': 'g90_1.jpg', 'photo2': 'g90_4.jpg', 'photo3': 'g90_3.jpg', 'photo4': 'g90_6.jpg', 'pos2': '60% 50%', 'pos3': '50% 60%',
  'ua': dict(t1=f'Genesis G90', t2='<br>без решітки', sub='Флагман отримав фари на всю ширину',
             items=['Фари на всю ширину замість решітки', 'Екран висувається з панелі', 'Диски — 22 дюйми', 'Перемикачі зі скла й алюмінію'],
             factsnote='далі цифри →', big='+70', bigunit=f'{NB}мм', bigcap='довжина седана',
             badge=f'+190{NB}мм', badgesub='колісна база подовженої версії', statsub='22" — нові диски',
             q1='А вам подобаються авто', q2='без решітки радіатора?'),
  'lv': dict(t1=f'Genesis G90', t2='<br>bez restes', sub='Flagmanis ieguva lukturus visā platumā',
             items=['Lukturi visā platumā restes vietā', 'Ekrāns izbīdās no paneļa', 'Diski – 22 collas', 'Slēdži no stikla un alumīnija'],
             factsnote='tālāk skaitļi →', big='+70', bigunit=f'{NB}mm', bigcap='sedana garums',
             badge=f'+190{NB}mm', badgesub='garās versijas garenbāze', statsub='22" – jaunie diski',
             q1='Vai jums patīk auto', q2='bez radiatora restes?')},
 'q7': {'cover': 'dark', 'photo': 'q7_38767327.jpg', 'photo2': 'q7_9927971.jpg', 'photo3': 'q7_9541998.jpg', 'photo4': 'q7_14487752.jpg', 'pos2': '50% 60%', 'pos3': '50% 55%',
  'ua': dict(badgeC='', title1='Електричний Audi Q7?', title2='чутки', sub='Audi поки офіційно мовчить',
             facts='ЩО КАЖУТЬ ЧУТКИ',
             items=['Сім місць', 'Новий стиль Audi', 'Два електромотори', 'Поряд зі звичайним Q7'],
             factsnote='далі цифри →', big='2028?', bigunit='', bigcap='можливий рік виходу',
             badge='7', badgesub='місць', statsub='2 — електромотори',
             q1='А ви б узяли', q2='електричний Audi Q7?'),
  'lv': dict(badgeC='', title1='Elektriskais Audi Q7?', title2='baumas', sub='Audi oficiāli pagaidām klusē',
             facts='KO SAKA BAUMAS',
             items=['Septiņas vietas', 'Jaunais Audi stils', 'Divi elektromotori', 'Līdzās parastajam Q7'],
             factsnote='tālāk skaitļi →', big='2028?', bigunit='', bigcap='iespējamais gads',
             badge='7', badgesub='vietas', statsub='2 – elektromotori',
             q1='Vai jūs ņemtu', q2='elektrisko Audi Q7?')},
}

DAYS = {
 '2026-12-12': {'ua': ['ev', 'mas'], 'lv': ['ev', 'mas']},
 '2026-12-13': {'ua': ['amg', 'm5'], 'lv': ['amg', 'm5']},
 '2026-12-14': {'ua': ['g90', 'q7'], 'lv': ['g90', 'q7']},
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
