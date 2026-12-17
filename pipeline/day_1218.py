import asyncio, os, sys
sys.path.insert(0, '/home/claude/day')
import tpl
from tpl import *
from playwright.async_api import async_playwright

# Creatives for 18.12.2026. 10:00 = light (edit) cover, 20:00 = dark cover.
REPO = '/home/claude/am-media'
CR = {'ae_': 'Shelby American'}   # px_ = Pexels, not signed
for f in os.listdir('/home/claude/day/photos'):
    for pre, b in CR.items():
        if f.startswith(pre):
            tpl.PHOTO_CR[f] = {'ua': f'Фото: {b}', 'lv': f'Foto: {b}'}

NB = '\u00a0'
N = {
 'progriv': {'cover': 'edit', 'photo': 'px_376361.jpg', 'photo2': 'px_5233282.jpg', 'photo3': 'px_6674388.jpg', 'photo4': 'px_291761.jpg', 'pos2': '50% 45%', 'pos3': '50% 50%',
  'ua': dict(t1='Прогрівати', t2='<br>авто взимку?', sub='Що показав тест ADAC', facts='ЩО ПОКАЗАВ ТЕСТ',
             items=[f'Мотор працював на місці 4{NB}хвилини при{NB}−10{NB}°C', f'Олива прогрілася лише до −7{NB}°C', f'Згоріло приблизно 0,1{NB}л пального', 'Порада: рушати одразу, без високих обертів'],
             factsnote='далі цифри →', big='−7', bigunit=f'{NB}°C', bigcap='температура оливи після прогріву',
             badge=f'−10{NB}°C', badgesub='було надворі', statsub=f'Мотор прогрівали на місці 4{NB}хвилини',
             q1='А ви прогріваєте', q2='авто взимку?'),
  'lv': dict(t1='Vai ziemā', t2='<br>jāsilda auto?', sub='Ko parādīja ADAC tests', facts='KO PARĀDĪJA TESTS',
             items=[f'Dzinējs 4{NB}minūtes darbojās uz vietas −10{NB}°C temperatūrā', f'Eļļa sasila tikai līdz −7{NB}°C', f'Iztērēts aptuveni 0,1{NB}l degvielas', 'Padoms: braukt uzreiz, bez augstiem apgriezieniem'],
             factsnote='tālāk skaitļi →', big='−7', bigunit=f'{NB}°C', bigcap='eļļas temperatūra pēc sildīšanas',
             badge=f'−10{NB}°C', badgesub='bija ārā', statsub=f'Dzinēju uz vietas sildīja 4{NB}minūtes',
             q1='Vai jūs ziemā', q2='<br>sildāt auto?')},
 'shelby': {'cover': 'dark', 'photo': 'ae_22.jpg', 'photo2': 'ae_26.jpg', 'photo3': 'ae_38.jpg', 'photo4': 'ae_24.jpg', 'pos2': '50% 48%', 'pos3': '50% 45%',
  'ua': dict(badgeC='', title1='Shelby', title2='Super Snake', sub='Ювілейний Mustang до 60-річчя легенди',
             items=[f'V8: 480{NB}к.с. або понад 850{NB}к.с. з{NB}компресором', 'Механіка або автомат', f'Для США зроблять лише 300{NB}авто', f'Ціна у США — від $192{NB}885'],
             factsnote='далі цифри →', big='850+', bigunit=f'{NB}к.с.', bigcap='потужність з компресором',
             badge=f'480{NB}к.с.', badgesub='без компресора', statsub='Мотор V8 на 5,0 л',
             q1='А ви б хотіли проїхатися', q2='на такому Mustang?'),
  'lv': dict(badgeC='', title1='Shelby', title2='Super Snake', sub='Jubilejas Mustang leģendas 60 gadiem',
             items=[f'V8: 480{NB}ZS vai vairāk nekā 850{NB}ZS ar kompresoru', 'Manuālā vai automātiskā ātrumkārba', f'ASV tirgum izgatavos tikai 300{NB}auto', f'Cena ASV – no 192{NB}885{NB}$'],
             factsnote='tālāk skaitļi →', big='850+', bigunit=f'{NB}ZS', bigcap='jauda ar kompresoru',
             badge=f'480{NB}ZS', badgesub='bez kompresora', statsub='5,0 l V8 dzinējs',
             q1='Vai jūs gribētu izbraukt', q2='ar šādu Mustang?')},
}

DAYS = {
 '2026-12-18': {'ua': ['progriv', 'shelby'], 'lv': ['progriv', 'shelby']},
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
