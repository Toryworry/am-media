import asyncio, os, sys
sys.path.insert(0, '/home/claude/day')
import tpl
from tpl import *
from playwright.async_api import async_playwright

# Creatives for 11.12.2026. 10:00 VW ID. Polo Euro NCAP (light), 20:00 Ford Ranger Raptor Special Edition (dark).
REPO = '/home/claude/am-media'

for f in os.listdir('/home/claude/day/photos'):
    if f.startswith('idpolo_'):
        tpl.PHOTO_CR[f] = {'ua': 'Фото: Volkswagen', 'lv': 'Foto: Volkswagen'}
    if f.startswith('raptor_'):
        tpl.PHOTO_CR[f] = {'ua': 'Фото: Ford', 'lv': 'Foto: Ford'}

NB = '\u00a0'
N = {
 'idpolo': {'cover': 'edit', 'ptop': 500, 'photo': 'idpolo_00791.jpg', 'photo2': 'idpolo_01347.jpg', 'photo3': 'idpolo_00371.jpg', 'photo4': 'idpolo_00805.jpg', 'pos2': '50% 60%', 'pos3': '50% 55%',
  'ua': dict(t1=f'VW ID.{NB}Polo', t2='<br>5 зірок, але…', sub='Оцінка Euro NCAP залежить від комплектації',
             items=['Стандартне оснащення — 4 зірки', 'З пакетом допомоги водієві — 5 зірок', f'100% у бічному ударі', 'Для базової Trend пакет — за доплату'],
             factsnote='далі цифри →', big='91', bigunit='%', bigcap='захист у разі аварії',
             badge=f'4{NB}→{NB}5', badgesub='зірок з пакетом ACC', statsub=f'24{NB}995{NB}€ — ціна ID.{NB}Polo Trend у Німеччині',
             q1='А ви звертаєте увагу на краш-тести,', q2='коли вибираєте авто?'),
  'lv': dict(t1=f'VW ID.{NB}Polo', t2='<br>5 zvaigznes, bet…', sub='Euro NCAP vērtējums atkarīgs no komplektācijas',
             items=['Standarta aprīkojums – 4 zvaigznes', 'Ar palīgsistēmu paketi – 5 zvaigznes', '100% sānu triecienā', 'Bāzes Trend versijai pakete – par piemaksu'],
             factsnote='tālāk skaitļi →', big='91', bigunit='%', bigcap='aizsardzība avārijā',
             badge=f'4{NB}→{NB}5', badgesub='zvaigznes ar ACC paketi', statsub=f'24{NB}995{NB}€ – ID.{NB}Polo Trend cena Vācijā',
             q1='Vai jūs, izvēloties auto, skatāties', q2='Euro NCAP testu rezultātus?')},
 'raptor': {'cover': 'dark', 'photo': 'raptor_03.jpg', 'photo2': 'raptor_10.jpg', 'photo3': 'raptor_00.jpg', 'photo4': 'raptor_01.jpg', 'pos2': '50% 50%', 'pos3': '50% 50%',
  'ua': dict(badgeC='', title1=f'Ranger{NB}Raptor', title2='гоночна спецверсія', sub='Ford показав пікап на честь перемог у пустелі',
             items=['Три трофеї на капоті й номер 773', 'Ролета на кузов, що закривається кнопкою', 'Ковані диски з помаранчевими кільцями', f'Бітурбо V6 3.0 і повний привід'],
             factsnote='далі цифри →', big='$52', bigunit=f'{NB}тис.', bigcap=f'вживаний Ranger 2023–2025 за даними AUTOMOTO.UA',
             badge=f'292{NB}к.с.', badgesub='потужність', statsub='2027 — старт замовлень у Європі',
             q1=f'А ви б узяли Ranger{NB}Raptor', q2='у гоночному стилі?'),
  'lv': dict(badgeC='', title1=f'Ranger{NB}Raptor', title2='sacīkšu versija', sub='Ford parādīja pikapu par godu uzvarām tuksnesī',
             items=['Trīs trofejas un numurs 773', 'Elektrisks kravas kastes pārsegs standartā', 'Kalti diski ar oranžiem gredzeniem', 'V6 3.0 ar diviem turbo un pilnpiedziņa'],
             factsnote='tālāk skaitļi →', big='292', bigunit=f'{NB}ZS', bigcap='jauda',
             badge=f'491{NB}Nm', badgesub='griezes moments', statsub='2027 – pasūtījumu sākums Eiropā',
             q1=f'Vai jūs ņemtu Ranger{NB}Raptor', q2='sacīkšu stilā?')},
}

DAYS = {
 '2026-12-11': {'ua': ['idpolo', 'raptor'], 'lv': ['idpolo', 'raptor']},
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
