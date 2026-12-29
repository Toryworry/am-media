import asyncio, os, sys
sys.path.insert(0, '/home/claude/day')
import tpl
from tpl import *
from playwright.async_api import async_playwright

# Creatives for 30.12.2026. 10:00 = light (edit) cover, 20:00 = dark cover.
REPO = '/home/claude/am-media'
CR = {'alp_': 'Alpine', 'c2cv_': 'Citroën', 'm3_': 'BMW'}
for f in os.listdir('/home/claude/day/photos'):
    for pre, b in CR.items():
        if f.startswith(pre):
            tpl.PHOTO_CR[f] = {'ua': f'Фото: {b}', 'lv': f'Foto: {b}'}

NB = '\u00a0'
N = {
 'alpine': {'cover': 'edit', 'photo': 'alp_f.jpg', 'photo2': 'alp_f5.jpg', 'photo3': 'alp_f6.jpg', 'photo4': 'alp_f17.jpg', 'pos2': '50% 55%', 'pos3': '50% 50%',
  'ua': dict(t1='Alpine просить власників', t2='<br>A390 не їздити', sub='Через ризик займання заднього мотора',
             items=['Версії GT і GTS з повним приводом', 'Причина — дефект інвертора заднього мотора', 'Авто заберуть на перевірку евакуатором', 'Пожеж поки не було'],
             factsnote='далі цифри →', big=f'1{NB}152', bigunit='', bigcap='авто попросили не експлуатувати',
             badge=f'GT{NB}і{NB}GTS', badgesub='повнопривідні версії', statsub='Пожеж поки не було',
             qsize=80, q1='А ви б купили Alpine A390', q2='<br>після такої новини?'),
  'lv': dict(t1='Alpine lūdz A390', t2='<br>īpašniekus nebraukt', sub='Aizmugures motora aizdegšanās riska dēļ',
             items=['GT un GTS versijas ar pilnpiedziņu', 'Iemesls – aizmugures motora invertora defekts', 'Automašīnas aizvedīs pārbaudei ar evakuatoru', 'Ugunsgrēku pagaidām nav bijis'],
             factsnote='tālāk skaitļi →', big=f'1{NB}152', bigunit='', bigcap='automašīnas lūgts neizmantot',
             badge=f'GT{NB}un{NB}GTS', badgesub='pilnpiedziņas versijas', statsub='Ugunsgrēku pagaidām nav bijis',
             qsize=80, q1='Vai jūs pirktu Alpine A390', q2='<br>pēc šādām ziņām?')},
 'tax183': {'cover': 'dark', 'photo': 'px_7144207.jpg', 'photo2': 'px_9810172.jpg', 'photo3': 'px_11773871.jpg', 'photo4': 'px_97079.jpg', 'pos2': '50% 70%', 'pos3': '50% 50%',
  'ua': dict(badgeC='', title1='Продати авто без податку', title2='— лише через пів року', sub='Нове правило діє з 1 січня', tsize=70,
             items=[f'18% ПДФО + 5% військовий збір', f'183{NB}дні рахують від реєстрації авто на вас', 'Податок — із усієї суми продажу', 'Авто, отримане в спадщину, — виняток'],
             factsnote='далі цифри →', big='23%', bigunit='', bigcap=f'податок, якщо продати раніше ніж через 183{NB}дні',
             badge=f'18%{NB}+{NB}5%', badgesub='ПДФО і військовий збір', statsub='Рахують із усієї суми продажу',
             qsize=66, q1='А ви колись продавали авто', q2='<br>раніше ніж через пів року після покупки?')},
 'brussels': {'cover': 'dark', 'photo': 'm3_084.jpg', 'photo2': 'c2cv_vl.jpg', 'photo3': 'px_39121913.jpg', 'photo4': 'c2cv_hr.jpg', 'pos2': '50% 60%', 'pos3': '50% 55%',
  'lv': dict(badgeC='', title1='Briseles autoizstāde:', title2='ko parādīs janvārī', sub='8.–17. janvārī',
             items=[f'Elektriskais BMW M3 – ap 850{NB}ZS', 'Citroën 2CV koncepts', 'Jeep Recon pirmo reizi Eiropā', 'Lynk & Co – pirmo reizi Briselē'],
             factsnote='tālāk skaitļi →', big='68', bigunit='', bigcap='zīmoli izstādē',
             badge=f'8.–17.{NB}janvāris', badgesub='izstāde Briselē', statsub='103. Briseles autoizstāde',
             qsize=80, q1='Vai jūs brauktu', q2='<br>uz autoizstādi Briselē?')},
}

DAYS = {
 '2026-12-30': {'ua': ['alpine', 'tax183'], 'lv': ['alpine', 'brussels']},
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
