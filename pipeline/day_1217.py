import asyncio, os, sys
sys.path.insert(0, '/home/claude/day')
import tpl
from tpl import *
from playwright.async_api import async_playwright

# Creatives for 17.12.2026. 10:00 = light (edit) cover, 20:00 = dark cover.
REPO = '/home/claude/am-media'
CR = {'glc_': 'Mercedes-Benz'}   # px_ = Pexels, not signed
for f in os.listdir('/home/claude/day/photos'):
    for pre, b in CR.items():
        if f.startswith(pre):
            tpl.PHOTO_CR[f] = {'ua': f'Фото: {b}', 'lv': f'Foto: {b}'}

NB = '\u00a0'
N = {
 'fary': {'cover': 'edit', 'photo': 'px_11914217.jpg', 'photo2': 'px_13265191.jpg', 'photo3': 'px_12742617.jpg', 'photo4': 'px_9949086.jpg', 'pos2': '50% 52%', 'pos3': '50% 55%',
  'ua': dict(t1='Штраф', t2='<br>за сліпучі фари', sub='Українці подали петицію до Кабміну', facts='ЩО ПРОПОНУЮТЬ',
             items=[f'Штраф 1{NB}700–3{NB}400{NB}грн за перше порушення', 'За повторне — позбавлення прав або затримання авто', f'Перевірки фар просто на{NB}дорозі', 'Відповідальність для автосервісів'],
             factsnote='далі цифри →', big=f'3{NB}400', bigunit=f'{NB}грн', bigcap='найбільший штраф, який пропонують',
             badge=f'340 або 510{NB}грн', badgesub='такий штраф зараз', statsub='Поки це лише петиція, а не закон',
             q1='А вас часто засліплюють', q2='зустрічні авто?')},
 'ep': {'cover': 'edit', 'photo': 'px_20500734.jpg', 'photo2': 'px_31513702.jpg', 'photo3': 'px_39049420.jpg', 'photo4': 'px_15610996.jpg', 'pos2': '50% 60%', 'pos3': '50% 40%',
  'lv': dict(t1='Benzīna auto', t2='<br>arī pēc 2035?', sub='Eiropas Parlaments atbalsta maigākus noteikumus',
             items=['CO₂ izmeši – mīnus 95%, nevis 100%', 'Daļu jauno benzīna auto varētu pārdot arī turpmāk', 'Tas attiecas tikai uz jauniem auto', 'Vēl nav likums – priekšā sarunas'],
             factsnote='tālāk skaitļi →', big='363', bigcap='deputāti nobalsoja par',
             badge='189', badgesub='deputāti nobalsoja pret', statsub='Eiropas Parlamenta balsojums 15. decembrī',
             q1='Vai jūs 2035. gadā pirktu', q2='jaunu benzīna auto?')},
 'glc': {'cover': 'dark', 'photo': 'glc_01.jpg', 'photo2': 'glc_09.jpg', 'photo3': 'glc_08.jpg', 'photo4': 'glc_03.jpg', 'pos2': '50% 68%', 'pos3': '50% 65%',
  'ua': dict(badgeC='', title1='Електричний', title2='AMG GLC 53', sub='Звучить як бензиновий',
             items=[f'680{NB}к.с. і повний привід', f'3,3 секунди до 100{NB}км/год', f'Запас ходу — до 621{NB}км', f'У Німеччині — від 87{NB}346{NB}€'],
             factsnote='далі цифри →', big='680', bigunit=f'{NB}к.с.', bigcap='потужність електричного GLC 53',
             badge=f'3,3{NB}с', badgesub='до 100 км/год', statsub=f'До 621{NB}км — запас ходу за WLTP',
             q1='Штучний звук мотора:', q2='<br>ви за чи проти?'),
  'lv': dict(badgeC='', title1='Elektriskais', title2='AMG GLC 53', sub='Skan kā benzīna auto',
             items=[f'680{NB}ZS un pilnpiedziņa', f'Līdz 100{NB}km/h – 3,3 sekundēs', f'Nobraukums – līdz 621{NB}km', f'Vācijā – no 87{NB}346{NB}€'],
             factsnote='tālāk skaitļi →', big='680', bigunit=f'{NB}ZS', bigcap='elektriskā GLC 53 jauda',
             badge=f'3,3{NB}s', badgesub='līdz 100 km/h', statsub=f'Līdz 621{NB}km – nobraukums pēc WLTP',
             q1='Mākslīga dzinēja skaņa:', q2='par vai pret?')},
}

DAYS = {
 '2026-12-17': {'ua': ['fary', 'glc'], 'lv': ['ep', 'glc']},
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
