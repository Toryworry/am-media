import asyncio, os, sys
sys.path.insert(0, '/home/claude/day')
import tpl
from tpl import *
from playwright.async_api import async_playwright

# Creatives for 19–21.12.2026 (Friday batch). 10:00 = light (edit) cover, 20:00 = dark cover.
REPO = '/home/claude/am-media'
CR = {'bra_': 'Brabus', 'dz_': 'Denza', 'bmw_': 'BMW', 'tv_': 'Vinile', 'vin_': 'Vinile', 'hr_': 'Horse Powertrain', 'anc_': 'ANCAP'}
for f in os.listdir('/home/claude/day/photos'):
    for pre, b in CR.items():
        if f.startswith(pre):
            tpl.PHOTO_CR[f] = {'ua': f'Фото: {b}', 'lv': f'Foto: {b}'}
            if b == 'Vinile': tpl.PHOTO_CR[f] = {'ua': 'Зображення: Vinile', 'lv': 'Attēls: Vinile'}

NB = '\u00a0'
F = {'ua': 'далі цифри →', 'lv': 'tālāk skaitļi →'}
N = {
 'brabus': {'cover': 'edit', 'photo': 'bra_12.jpg', 'photo2': 'bra_5.jpg', 'photo3': 'bra_8.jpg', 'photo4': 'bra_2.jpg', 'pos2': '50% 62%', 'pos3': '50% 60%',
  'ua': dict(t1='Brabus ×', t2='<br>Elie Saab', sub='Три авто в єдиному екземплярі',
             items=[f'Бордовий Mercedes G{NB}63 — 800{NB}к.с.', f'Темно-зелений Bentley — 900{NB}к.с.', f'Золотистий Rolls-Royce — 700{NB}к.с.', 'Салони зі стьобаної шкіри'],
             big='900', bigunit=f'{NB}к.с.', bigcap='найпотужніше з трьох авто — Bentley', badge=f'637{NB}388{NB}€', badgesub='ціна найдешевшого', statsub='Кожне авто — в одному екземплярі',
             q1='Mercedes, Bentley', q2='чи Rolls-Royce?'),
  'lv': dict(t1='Brabus ×', t2='<br>Elie Saab', sub='Trīs auto vienā eksemplārā',
             items=[f'Bordo Mercedes G{NB}63 – 800{NB}ZS', f'Tumši zaļš Bentley – 900{NB}ZS', f'Zeltains Rolls-Royce – 700{NB}ZS', 'Saloni no stepētas ādas'],
             big='900', bigunit=f'{NB}ZS', bigcap='jaudīgākais no trim – Bentley', badge=f'637{NB}388{NB}€', badgesub='lētākā auto cena', statsub='Katrs auto – vienā eksemplārā',
             q1='Mercedes, Bentley', q2='vai Rolls-Royce?')},
 'denza': {'cover': 'dark', 'photo': 'dz_41.jpg', 'photo2': 'dz_37.jpg', 'photo3': 'dz_26.jpg', 'photo4': 'dz_p3.jpg', 'pos2': '50% 55%', 'pos3': '50% 60%',
  'ua': dict(badgeC='', title1='Denza Z', title2='побив Porsche', sub='Рекорд Нюрбургринга серед серійних електрокарів',
             items=[f'На 4,6{NB}с швидше за Taycan Turbo GT', f'1{NB}604{NB}к.с. і три електромотори', f'До сотні — за 1,96{NB}с', f'336{NB}км/год на прямій'],
             big='6:50,9', bigunit='', bigcap='час кола на Нюрбургринзі', badge='6:55,5', badgesub='Porsche Taycan Turbo GT', statsub=f'Різниця — 4,6{NB}секунди',
             q1='А ви б проміняли', q2='Porsche на Denza?'),
  'lv': dict(badgeC='', title1='Denza Z', title2='pārspēj Porsche', sub='Nirburgringas rekords starp sērijveida elektroauto',
             items=[f'Par 4,6{NB}s ātrāk nekā Taycan Turbo GT', f'1604{NB}ZS un trīs elektromotori', f'0–100{NB}km/h – 1,96{NB}s', f'336{NB}km/h taisnē'],
             big='6:50,9', bigunit='', bigcap='apļa laiks Nirburgringā', badge='6:55,5', badgesub='Porsche Taycan Turbo GT', statsub=f'Starpība – 4,6{NB}sekundes',
             q1='Vai jūs mainītu', q2='<br class="b">Porsche pret Denza?')},
 'bmw': {'cover': 'edit', 'photo': 'bmw_3.jpg', 'photo2': 'bmw_i.jpg', 'photo3': 'bmw_ic.jpg', 'photo4': 'bmw_cta.jpg', 'pos2': '50% 70%', 'pos3': '50% 60%',
  'ua': dict(t1='BMW змінює', t2='<br>головного дизайнера', sub='Адріан ван Хойдонк іде з посади',
             items=[f'Посаду передадуть 1{NB}квітня 2027 року', 'Новий дизайнер — Максиміліан Міссоні', 'Раніше він керував дизайном Polestar', 'У BMW він працює з 2024 року'],
             big='18', bigunit=f'{NB}років', bigcap='ван Хойдонк керував дизайном BMW', badge='1992', badgesub='рік, коли він прийшов у BMW', statsub='На фото: концепти i8 та i3, 2011 рік',
             q1='Який BMW', q2='<br>найгарніший?'),
  'lv': dict(t1='BMW maina', t2='<br>galveno dizaineru', sub='Adrians van Hoidonks atstāj amatu',
             items=[f'Amatu nodos 2027. gada 1.{NB}aprīlī', 'Jaunais dizaineris – Maksimiliāns Misoni', 'Iepriekš viņš vadīja Polestar dizainu', 'BMW viņš strādā kopš 2024. gada'],
             big='18', bigunit=f'{NB}gadi', bigcap='van Hoidonks vadīja BMW dizainu', badge='1992', badgesub='gads, kad viņš sāka strādāt BMW', statsub='Attēlā: i8 un i3 koncepti, 2011. gads',
             q1='Kurš BMW', q2='<br>ir skaistākais?')},
 'vinile': {'cover': 'dark', 'photo': 'tv_schuin-voor.jpg', 'photo2': 'tv_open-schakelcoulisse.jpg', 'photo3': 'tv_zijaanzicht.jpg', 'photo4': 'tv_schuin-achter.jpg', 'pos2': '50% 35%', 'pos3': '50% 60%',
  'ua': dict(badgeC='', title1='Range Rover V12', title2='на механіці', sub='Проєкт італійської Vinile',
             items=[f'Атмосферний V12 на 5,5{NB}л', 'Шестиступенева механіка', 'Тридверний кузов', 'Таке авто зроблять лише одне'],
             big='442', bigunit=f'{NB}к.с.', bigcap='потужність V12', badge=f'550{NB}Н·м', badgesub='крутний момент', statsub='Поки що це комп’ютерні зображення',
             q1='А вам подобається', q2='такий Range Rover?'),
  'lv': dict(badgeC='', title1='Range Rover V12', title2='ar manuālo kārbu', sub='Itālijas Vinile projekts',
             items=[f'5,5{NB}l atmosfēriskais V12', 'Sešpakāpju manuālā ātrumkārba', 'Trīsdurvju virsbūve', 'Šādu auto uzbūvēs tikai vienu'],
             big='442', bigunit=f'{NB}ZS', bigcap='V12 jauda', badge=f'550{NB}Nm', badgesub='griezes moments', statsub='Pagaidām tie ir datorattēli',
             q1='Vai jums patīk', q2='<br>šāds Range Rover?')},
 'horse': {'cover': 'edit', 'photo': 'hr_1.jpg', 'photo2': 'hr_w3.jpg', 'photo3': 'hr_w1.jpg', 'photo4': 'hr_w2.jpg',
  'ua': dict(t1='Електромобіль', t2='<br>стане гібридом?', sub='Новий мотор від Renault і Geely',
             items=[f'Бензиновий мотор на 2,0{NB}л', 'Ставлять замість переднього електромотора', 'Тільки для заводів, не для переробки', 'Виробництво — з 2028 року'],
             big='252', bigunit=f'{NB}к.с.', bigcap='потужність нового блока', badge=f'400{NB}Н·м', badgesub='крутний момент', statsub='Horse F20 — розробка Renault і Geely',
             q1='Гібрид чи', q2='<br>електромобіль?'),
  'lv': dict(t1='Elektroauto kļūs', t2='<br>par hibrīdu?', sub='Jauns dzinējs no Renault un Geely',
             items=[f'2,0{NB}l benzīna dzinējs', 'Uzstāda priekšējā elektromotora vietā', 'Tikai rūpnīcām, ne pārbūvei', 'Ražošana – no 2028. gada'],
             big='252', bigunit=f'{NB}ZS', bigcap='jaunā bloka jauda', badge=f'400{NB}Nm', badgesub='griezes moments', statsub='Horse F20 izstrādājuši Renault un Geely',
             q1='Hibrīds vai', q2='<br>elektroauto?')},
 'ancap': {'cover': 'dark', 'photo': 'anc_k1.png', 'photo2': 'anc_f2.png', 'photo3': 'anc_g1.png', 'photo4': 'anc_g2.png', 'pos2': '50% 55%', 'pos3': '50% 60%',
  'ua': dict(badgeC='', title1='0 зірок', title2='за безпеку', sub='Три нові авто провалили краш-тести',
             items=['KGM Musso EV: бракує двох подушок', 'Foton Tunland V9: порвалася подушка', 'GAC Emzoom: ризик травм для дитини', 'Тести провели в Австралії'],
             big=f'0{NB}/{NB}5', bigunit='', bigcap='стільки зірок отримало кожне авто', badge='3', badgesub='моделі провалили тест', statsub='На фото — краш-тест GAC Emzoom',
             q1='А ви дивитеся', q2='<br>на зірки безпеки?'),
  'lv': dict(badgeC='', title1='<span style="display:inline-block;padding-bottom:18px">0 zvaigžņu</span>', title2='par drošību', tsize=104, sub='Trīs jauni auto izgāzās sadursmju testos',
             items=['KGM Musso EV: trūkst divu spilvenu', 'Foton Tunland V9: pārplīsa spilvens', 'GAC Emzoom: traumu risks bērnam', 'Testi veikti Austrālijā'],
             big=f'0{NB}/{NB}5', bigunit='', bigcap='tik zvaigžņu saņēma katrs auto', badge='3', badgesub='modeļi izgāzās testā', statsub='Attēlā – GAC Emzoom sadursmes tests',
             q1='Vai jūs skatāties', q2='<br class="b">uz drošības zvaigznēm?')},
}
DAYS = {'2026-12-19': ['brabus', 'denza'], '2026-12-20': ['bmw', 'vinile'], '2026-12-21': ['horse', 'ancap']}
ONLY = sys.argv[1:]

async def main():
    jobs = []
    for date, keys in DAYS.items():
        for mk in ('ua', 'lv'):
            d = f'{REPO}/{date}/{mk}'; os.makedirs(d, exist_ok=True)
            for key in keys:
                if ONLY and key not in ONLY: continue
                n = dict(N[key]); t = {**n[mk], 'factsnote': F[mk]}; m = dict(MK[mk])
                cov = {'dark': cover_card, 'edit': cover_edit}[n['cover']](m, n, t)
                jobs += [(f'{d}/{key}_1.jpg', cov, 1350), (f'{d}/{key}_2.jpg', slide_facts(m, n, t, 2, 4), 1350),
                         (f'{d}/{key}_3.jpg', slide_stat(m, n, t, 3, 4), 1350), (f'{d}/{key}_4.jpg', slide_cta(m, n, t, 4, 4), 1350),
                         (f'{d}/{key}_story1.jpg', story_cover(m, n, t), 1920),
                         (f'{d}/{key}_story2.jpg', story_facts(m, n, t, 'light' if n['cover'] == 'dark' else 'dark'), 1920)]
    async with async_playwright() as p:
        b = await p.chromium.launch(); pg = await b.new_page()
        for path, html, h in jobs:
            await pg.set_viewport_size({'width': 1080, 'height': h})
            open('/home/claude/day/d.html', 'w').write(html)
            await pg.goto('file:///home/claude/day/d.html'); await pg.evaluate('document.fonts.ready'); await pg.wait_for_timeout(250)
            await pg.screenshot(path=path, type='jpeg', quality=90)
        await b.close()
    print(len(jobs), 'images')
asyncio.run(main())
