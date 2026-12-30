import asyncio, os, sys
sys.path.insert(0, '/home/claude/day')
import tpl
from tpl import *
from playwright.async_api import async_playwright

# Creatives for 31.12.2026. 10:00 = light (edit) cover, 20:00 = dark cover.
REPO = '/home/claude/am-media'
CR = {'fiat_': 'Fiat', 'cc_': 'Tesla'}
for f in os.listdir('/home/claude/day/photos'):
    for pre, b in CR.items():
        if f.startswith(pre):
            tpl.PHOTO_CR[f] = {'ua': f'Фото: {b}', 'lv': f'Foto: {b}'}

NB = '\u00a0'
N = {
 'fiat': {'cover': 'edit', 'photo': 'fiat_t1.jpg', 'photo2': 'fiat_500a.jpg', 'photo3': 'fiat_500b.jpg', 'photo4': 'fiat_t1.jpg', 'pos2': '50% 55%', 'pos3': '50% 60%',
  'ua': dict(t1='Fiat готує сюрприз', t2='<br>до автосалону', sub='Маленьке авто під чохлом покажуть у Брюсселі',
             items=['Прем\'єра — 8 січня в Брюсселі', 'Силует нагадує Fiat 500', 'Назви й ціни поки немає', 'Поруч покажуть Grizzly і Grizzly Fastback'],
             factsnote='далі цифри →', big='70', bigunit=f'{NB}років', bigcap='виповнюється Fiat 500',
             badge='1957', badgesub='рік прем\'єри першого Fiat 500', statsub='Свято почнуть у Брюсселі',
             qsize=80, q1='А як ви думаєте,', q2='<br>що Fiat ховає під чохлом?'),
  'lv': dict(t1='Fiat gatavo pārsteigumu', t2='<br>autoizstādei', sub='Nelielu auto zem pārsega parādīs Briselē',
             items=['Pirmizrāde – 8. janvārī Briselē', 'Siluets atgādina Fiat 500', 'Nosaukuma un cenas pagaidām nav', 'Blakus parādīs Grizzly un Grizzly Fastback'],
             factsnote='tālāk skaitļi →', big='70', bigunit=f'{NB}gadi', bigcap='Fiat 500 jubileja',
             badge='1957', badgesub='pirmā Fiat 500 pirmizrādes gads', statsub='Svinības sāksies Briselē',
             qsize=80, q1='Kā jums šķiet,', q2='<br>ko Fiat slēpj zem pārsega?')},
 'cybercab': {'cover': 'dark', 'photo': 'cc_night.jpg', 'photo2': 'cc_front.jpg', 'photo3': 'cc_drive.jpg', 'photo4': 'cc_store.jpg', 'pos2': '50% 60%', 'pos3': '50% 55%',
  'ua': dict(badgeC='', title1='Tesla забороняє', title2='перепродавати Cybercab', sub='Штраф — щонайменше $50 000',
             items=[f'Ціна — $29{NB}990 і $299 щомісяця', 'Продати можна лише за згодою Tesla', 'Tesla може будь-коли викупити авто', 'Tesla може віддалено вимкнути авто'],
             factsnote='далі цифри →', big=f'$50{NB}000', bigunit='', bigcap='штраф за продаж без згоди Tesla',
             badge=f'$29{NB}990', badgesub='ціна Cybercab', statsub='І ще $299 щомісяця за підписку',
             qsize=80, q1='А ви б купили авто,', q2='<br>яке не можна перепродати?'),
  'lv': dict(badgeC='', title1='Tesla aizliedz', title2='tālākpārdot Cybercab', sub='Sods – vismaz 50 000 $',
             items=[f'Cena – 29{NB}990 $ un 299 $ mēnesī', 'Pārdot drīkst tikai ar Tesla piekrišanu', 'Tesla jebkurā brīdī var to atpirkt', 'Tesla var to attālināti izslēgt'],
             factsnote='tālāk skaitļi →', big=f'50{NB}000{NB}$', bigunit='', bigcap='sods par pārdošanu bez Tesla piekrišanas',
             badge=f'29{NB}990{NB}$', badgesub='Cybercab cena', statsub='Un vēl 299 $ mēnesī par abonementu',
             qsize=76, q1='Vai jūs pirktu automašīnu,', q2='<br>kuru nedrīkst pārdot tālāk?')},
}

DAYS = {
 '2026-12-31': {'ua': ['fiat', 'cybercab'], 'lv': ['fiat', 'cybercab']},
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
