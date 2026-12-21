import asyncio, os, sys
sys.path.insert(0, '/home/claude/day')
import tpl
from tpl import *
from playwright.async_api import async_playwright

# Creatives for 22.12.2026. 10:00 = light (edit) cover, 20:00 = dark cover.
REPO = '/home/claude/am-media'
CR = {'ps_': 'Porsche', 'por_': 'Porsche', 'bw_': 'Petroyle'}
for f in os.listdir('/home/claude/day/photos'):
    for pre, b in CR.items():
        if f.startswith(pre):
            tpl.PHOTO_CR[f] = {'ua': f'Фото: {b}', 'lv': f'Foto: {b}'}

NB = '\u00a0'
N = {
 'porsche': {'cover': 'edit', 'photo': 'ps_keys.jpg', 'photo2': 'por_342975.jpg', 'photo3': 'ps_mag.jpg', 'photo4': 'ps_sketch.jpg', 'pos2': '50% 50%', 'pos3': '50% 45%',
  'ua': dict(t1='Хлопчик виріс', t2='<br>і повернувся<br>в салон', sub='Продовження легендарної реклами Porsche',
             items=['Школярем він узяв у салоні візитку й пообіцяв повернутися', 'Porsche зняла продовження з тим самим актором', 'На екрані — його життя з 2007 до 2026 року', 'Візитку він зберіг'],
             factsnote='далі цифри →', big='20+', bigunit=f'{NB}років', bigcap='чекали на продовження реклами',
             badge=f'2,5{NB}хвилини', badgesub='триває новий ролик', statsub='Його зняли на справжню кіноплівку',
             qsize=100, q1='А про яке авто', q2=f'<br>ви мріяли<br>в{NB}дитинстві?'),
  'lv': dict(t1='Puika izaudzis', t2='<br>un atgriezies salonā', sub='Leģendārās Porsche reklāmas turpinājums',
             items=['Skolas gados viņš salonā paņēma vizītkarti un apsolīja atgriezties', 'Porsche uzņēma turpinājumu ar to pašu aktieri', 'Ekrānā – viņa dzīve no 2007. līdz 2026. gadam', 'Vizītkarti viņš ir saglabājis'],
             factsnote='tālāk skaitļi →', big='20+', bigunit=f'{NB}gadi', bigcap='līdz reklāmas turpinājumam',
             badge=f'2,5{NB}minūtes', badgesub='ilgst jaunā reklāma', statsub='Tā uzņemta uz īstas kinolentes',
             q1='Par kādu auto', q2='jūs sapņojāt bērnībā?')},
 'm3gtr': {'cover': 'dark', 'photo': 'bw_p3r_3.jpg', 'photo2': 'bw_p3r_1.jpg', 'photo3': 'bw_p3r_2.jpg', 'photo4': 'bw_ae_13.jpg', 'pos2': '50% 60%', 'pos3': '50% 50%',
  'ua': dict(badgeC='', title1='BMW M3 GTR', title2='повертається', sub='Легенда Need for Speed: 10 нових авто від Petroyle', facts='ЩО ОБІЦЯЮТЬ',
             items=[f'Атмосферний V8 на 4,8{NB}л', f'Вага 1{NB}200{NB}кг і кузов із карбону', f'Лише 10{NB}авто на весь світ', 'Повністю покажуть у 2027 році'],
             factsnote='далі цифри →', big='500', bigunit=f'{NB}к.с.', bigcap='обіцяна потужність',
             badge=f'1{NB}200{NB}кг', badgesub='обіцяна вага', statsub='Авто поки показали лише під чохлом',
             qsize=100, q1='А ви грали', q2=f'<br>в{NB}Need for Speed?'),
  'lv': dict(badgeC='', title1='BMW M3 GTR', title2='<span style="display:inline-block;margin-top:14px">atgriežas</span>', tsize=104, sub='Need for Speed leģenda: 10 jauni auto no Petroyle', facts='KO SOLA',
             items=[f'Atmosfērisks 4,8{NB}l V8 dzinējs', f'1200{NB}kg svars un oglekļa šķiedras virsbūve', f'Tikai 10{NB}auto visā pasaulē', 'Pilnībā parādīs 2027. gadā'],
             factsnote='tālāk skaitļi →', big='500', bigunit=f'{NB}ZS', bigcap='solītā jauda',
             badge=f'1200{NB}kg', badgesub='solītais svars', statsub='Pagaidām auto parādīts tikai zem pārsega',
             qsize=88, q1='Vai jūs esat spēlējuši', q2='<br>Need for Speed?')},
}

DAYS = {
 '2026-12-22': {'ua': ['porsche', 'm3gtr'], 'lv': ['porsche', 'm3gtr']},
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
