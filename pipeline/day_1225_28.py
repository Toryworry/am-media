import asyncio, os, sys
sys.path.insert(0, '/home/claude/day')
import tpl
from tpl import *
from playwright.async_api import async_playwright

# Creatives for 25-28.12.2026 (same news UA and LV). 10:00 = light (edit) cover, 20:00 = dark cover.
REPO = '/home/claude/am-media'
CR = {'toy_': 'Toyota', 'bug_': 'Bugatti', 'am_': 'Aston Martin', 'f40_': 'duPont REGISTRY', 'enzo_dk': 'DK Engineering', 'volvo_': 'Volvo'}
for f in os.listdir('/home/claude/day/photos'):
    for pre, b in CR.items():
        if f.startswith(pre):
            tpl.PHOTO_CR[f] = {'ua': f'Фото: {b}', 'lv': f'Foto: {b}'}

NB = '\u00a0'
FN = dict(ua='далі цифри →', lv='tālāk skaitļi →')
N = {
 'toyota': {'cover': 'edit', 'photo': 'toy_grgt.jpg', 'photo2': 'toy_g20e.jpg', 'photo3': 'toy_v8m1.jpg', 'photo4': 'toy_yarism2.jpg', 'pos2': '50% 35%', 'pos3': '50% 50%',
  'ua': dict(t1='Нові мотори', t2='<br>Toyota', sub="З'являться в кількох моделях",
             items=['Бензиновий 2.0 з турбіною', 'V8 4.0 з двома турбінами', 'У GR GT V8 працює з електромотором', 'Моделі й терміни поки не названі'],
             factsnote=FN['ua'], big='650', bigunit=f'{NB}к.с.', bigcap='найпотужніший мотор в історії Toyota',
             badge=f'850{NB}Н·м', badgesub='крутний момент V8', statsub='V8 у гібридному спорткарі GR GT',
             qsize=88, q1='А в яку Toyota', q2='<br>ви б поставили V8?'),
  'lv': dict(t1='Jaunie Toyota', t2='<br>motori', sub='Parādīsies vairākos modeļos',
             items=['Benzīna 2.0 ar turbīnu', 'V8 4.0 ar divām turbīnām', 'GR GT modelī V8 strādā ar elektromotoru', 'Modeļi un termiņi vēl nav nosaukti'],
             factsnote=FN['lv'], big='650', bigunit=f'{NB}ZS', bigcap='jaudīgākais motors Toyota vēsturē',
             badge=f'850{NB}Nm', badgesub='V8 griezes moments', statsub='V8 hibrīda sporta auto GR GT',
             qsize=88, q1='Kurā Toyota', q2='<br>jūs ieliktu V8?')},
 'bugatti': {'cover': 'dark', 'photo': 'bug_7.jpg', 'photo2': 'bug_8.jpg', 'photo3': 'bug_9.jpg', 'photo4': 'bug_3.jpg', 'pos2': '50% 50%', 'pos3': '50% 55%',
  'ua': dict(badgeC='', title1='Bugatti Mistral', title2='Royale', sub='Єдиний у світі, на честь легенди 1920-х',
             items=['Сріблястий кузов і сині карбонові деталі', 'Синій салон і біла плетена шкіра', 'Танцюючий слон на кришці мотора', 'Останній Bugatti з мотором W16'],
             factsnote=FN['ua'], big='1600', bigunit=f'{NB}к.с.', bigcap='потужність мотора W16',
             badge=f'2,4{NB}с', badgesub='до сотні', statsub=f'Максимальна швидкість — 420{NB}км/год',
             qsize=96, q1='А вам такий', q2='<br>стиль подобається?'),
  'lv': dict(badgeC='', title1='Bugatti Mistral', title2='Royale', sub='Vienīgais pasaulē, par godu 20. gadu leģendai',
             items=['Sudrabaina virsbūve un zilas karbona detaļas', 'Zils salons un balta pīta āda', 'Dejojošs zilonis uz motora pārsega', 'Pēdējais Bugatti ar W16 motoru'],
             factsnote=FN['lv'], big='1600', bigunit=f'{NB}ZS', bigcap='W16 motora jauda',
             badge=f'2,4{NB}s', badgesub='0–100 km/h', statsub=f'Maksimālais ātrums – 420{NB}km/h',
             qsize=96, q1='Vai jums patīk', q2='<br>šāds stils?')},
 'audi': {'cover': 'edit', 'photo': 'px_13627425.jpg', 'photo2': 'px_33707847.jpg', 'photo3': 'px_5063634.jpg', 'photo4': 'px_4728866.jpg', 'pos2': '50% 60%', 'pos3': '50% 55%',
  'ua': dict(t1='Audi тестує', t2='<br>автопілот 4 рівня', sub='На автобанах Німеччини',
             items=['Авто їде саме, водій може не стежити за дорогою', 'Дозвіл видало транспортне відомство Німеччини', 'Систему розробили самі Audi і Cariad', "Поки лише тести, водій за кермом обов'язковий"],
             factsnote=FN['ua'], big='130', bigunit=f'{NB}км/год', bigcap='максимальна швидкість на тестах',
             badge='4 рівень', badgesub='водій може не стежити за дорогою', statsub='Продавати систему поки не можна',
             qsize=88, q1='А ви б довірили', q2='<br>авто кермувати?'),
  'lv': dict(t1='Audi testē', t2='<br>4. līmeņa autopilotu', sub='Uz Vācijas autobāņiem',
             items=['Auto brauc pats, vadītājs var nesekot ceļam', 'Atļauju izsniedza Vācijas transporta iestāde', 'Sistēmu izstrādāja paši Audi un Cariad', 'Pagaidām tikai testi, vadītājs pie stūres obligāts'],
             factsnote=FN['lv'], big='130', bigunit=f'{NB}km/h', bigcap='maksimālais ātrums testos',
             badge='4. līmenis', badgesub='vadītājs var nesekot ceļam', statsub='Pārdot sistēmu pagaidām nedrīkst',
             qsize=84, q1='Vai jūs uzticētu', q2='<br>auto vadīt pašam?')},
 'aston': {'cover': 'dark', 'photo': 'am_front.jpg', 'photo2': 'am_rear.jpg', 'photo3': 'am_front.jpg', 'photo4': 'am_rear.jpg', 'pos2': '50% 60%', 'pos3': '30% 60%',
  'ua': dict(badgeC='', title1='Aston Martin', title2='їде на «Дакар»', sub='Уперше в історії марки',
             items=['Три авто для Алонсо, Льоба і Мораеса', 'V6 3.0 з двома турбінами', 'Повний привід і шини 37 дюймів', 'Бак на 500 літрів'],
             factsnote=FN['ua'], big='355', bigunit=f'{NB}к.с.', bigcap='більше не дозволяють правила «Дакару»',
             badge='3 авто', badgesub='Алонсо, Льоб і Мораес', statsub='Позашляховик назвали Dreadnought',
             qsize=96, q1='За кого', q2='<br>будете вболівати?'),
  'lv': dict(badgeC='', title1='Aston Martin', title2='dodas uz «Dakaru»', sub='Pirmo reizi zīmola vēsturē',
             items=['Trīs auto Alonso, Lēbam un Moraesam', 'V6 3.0 ar divām turbīnām', 'Pilnpiedziņa un 37 collu riepas', '500 litru degvielas tvertne'],
             factsnote=FN['lv'], big='355', bigunit=f'{NB}ZS', bigcap='vairāk neļauj «Dakaras» noteikumi',
             badge='3 auto', badgesub='Alonso, Lēbs un Moraess', statsub='Bezceļu auto nosaukts Dreadnought',
             qsize=96, q1='Par ko', q2='<br>jutīsiet līdzi?')},
 'ruchnyk': {'cover': 'edit', 'photo': 'px_13807443.jpg', 'photo2': 'px_18029612.jpg', 'photo3': 'px_11299909.jpg', 'photo4': 'px_376361.jpg', 'pos2': '50% 50%', 'pos3': '50% 50%',
  'ua': dict(t1='Ручник', t2='<br>у мороз', sub='Ставити чи ні?',
             items=['На рівному місці — без ручника', 'На механіці — перша або задня передача', 'На автоматі — режим P', 'На схилі — ручник і упор під колесо'],
             factsnote=FN['ua'], big='0', bigunit=f'{NB}°C', bigcap='нижче — мокрі колодки можуть примерзнути',
             badge='не лийте окріп', badgesub='на примерзлі колеса', statsub='Краще прогріти авто й обережно рушити',
             qsize=88, q1='А у вас колись', q2='<br>примерзав ручник?'),
  'lv': dict(t1='Rokas bremze', t2='<br>salā', sub='Atstāt vai ne?',
             items=['Uz līdzena ceļa – bez rokas bremzes', 'Manuālā kārba – 1. vai atpakaļgaitas pārnesums', 'Automāts – režīms P', 'Slīpumā – rokas bremze un ķīlis zem riteņa'],
             factsnote=FN['lv'], big='0', bigunit=f'{NB}°C', bigcap='zem šīs temperatūras slapji kluči var piesalt',
             badge='nelejiet verdošu ūdeni', badgesub='uz piesalušiem riteņiem', statsub='Labāk iesildīt auto un uzmanīgi pabraukt',
             qsize=84, q1='Vai jums ir piesalusi', q2='<br>rokas bremze?')},
 'volvo': {'cover': 'dark', 'photo': 'volvo_saper.jpg', 'photo2': 'px_15828798.jpg', 'photo3': 'volvo_saper.jpg', 'photo4': 'px_17312706.jpg', 'pos2': '50% 50%', 'pos3': '80% 45%',
  'ua': dict(badgeC='', title1='Volvo захищає', title2='екрани', sub='Але кнопки все одно повертає',
             items=['На дорогу водії дивляться 80% часу', 'Так само, як і 20 років тому', 'Решта — дзеркала й приладова панель', 'Фізичних кнопок стане більше'],
             factsnote=FN['ua'], big='0,5%', bigunit='', bigcap='стільки часу водії дивляться на екрани',
             badge='80%', badgesub='часу — на дорогу', statsub='За даними Volvo',
             qsize=96, q1='Вам зручніше', q2='<br>екран чи кнопки?'),
  'lv': dict(badgeC='', title1='Volvo aizstāv', title2='ekrānus', sub='Taču pogas tik un tā atgriež',
             items=['Uz ceļu vadītāji skatās 80% laika', 'Tāpat kā pirms 20 gadiem', 'Pārējais – spoguļi un mērinstrumenti', 'Fizisko pogu būs vairāk'],
             factsnote=FN['lv'], big='0,5%', bigunit='', bigcap='tik daudz laika vadītāji skatās uz ekrāniem',
             badge='80%', badgesub='laika – uz ceļu', statsub='Pēc Volvo datiem',
             qsize=90, q1='Kas jums ērtāk:', q2='<br>ekrāns vai pogas?')},
 'f40': {'cover': 'edit', 'photo': 'f40_7d0f4b.jpg', 'photo2': 'f40_ea7fd1.jpg', 'photo3': 'f40_eng.jpg', 'photo4': 'f40_6429b2.jpg', 'pos2': '50% 55%', 'pos3': '50% 45%',
  'ua': dict(t1='F40 отримала', t2='<br>деталі LM', sub='Ставки вже понад 3,3 млн доларів',
             items=['1990 рік, сріблястий колір', 'Пробіг — 12 863 км', 'V8 2.9 з двома турбінами і механіка', 'Торги тривають до 5 січня'],
             factsnote=FN['ua'], big='19', bigunit='', bigcap='стільки зробили гоночних F40 LM',
             badge=f'$3,3{NB}млн+', badgesub='поточна ставка', statsub='Ця F40 — дорожня, доведена деталями LM',
             qsize=96, q1='А ви б хотіли', q2='<br>таку F40?'),
  'lv': dict(t1='F40 ar', t2='<br>LM detaļām', sub='Solījumi jau pārsniedz 3,3 milj. dolāru',
             items=['1990. gads, sudrabaina krāsa', 'Nobraukums – 12 863 km', 'V8 2.9 ar divām turbīnām un manuālā kārba', 'Izsole ilgst līdz 5. janvārim'],
             factsnote=FN['lv'], big='19', bigunit='', bigcap='tik sacīkšu F40 LM uzbūvēja',
             badge=f'$3,3{NB}milj.+', badgesub='pašreizējais solījums', statsub='Šī F40 ir ielas auto ar LM detaļām',
             qsize=96, q1='Vai jūs gribētu', q2='<br>šādu F40?')},
 'enzo': {'cover': 'dark', 'photo': 'enzo_dk.jpg', 'photo2': 'enzo24_d52bd2.jpg', 'photo3': 'enzo24_main.jpg', 'photo4': 'enzo24_aa80e5.jpg', 'pos2': '50% 50%', 'pos3': '50% 60%',
  'ua': dict(badgeC='', title1='Ferrari Enzo', title2='на механіці', sub='Британці роблять те, чого не зробила Ferrari',
             items=['З заводу — лише пелюстки за кермом', 'Тепер у салоні три педалі', 'Класична решітка для важеля', 'Мотор — атмосферний V12 на 6 л'],
             factsnote=FN['ua'], big='$10+', bigunit=f'{NB}млн', bigcap='стільки коштують деякі Enzo',
             badge='3 педалі', badgesub='замість пелюсток', statsub='Переробку робить DK Engineering',
             qsize=96, q1='А ви б', q2='<br>зважилися на таке?'),
  'lv': dict(badgeC='', title1='Ferrari Enzo', title2='ar manuālo kārbu', sub='Briti dara to, ko nedarīja Ferrari',
             items=['No rūpnīcas – tikai lāpstiņas pie stūres', 'Tagad salonā trīs pedāļi', 'Klasisks sviras režģis', 'Motors – atmosfēriskais 6 l V12'],
             factsnote=FN['lv'], big='$10+', bigunit=f'{NB}milj.', bigcap='tik maksā daži Enzo',
             badge='3 pedāļi', badgesub='lāpstiņu vietā', statsub='Pārbūvi veic DK Engineering',
             qsize=96, q1='Vai jūs', q2='<br>uzdrošinātos?')},
}

DAYS = {
 '2026-12-25': ['toyota', 'bugatti'],
 '2026-12-26': ['audi', 'aston'],
 '2026-12-27': ['ruchnyk', 'volvo'],
 '2026-12-28': ['f40', 'enzo'],
}
ONLY = sys.argv[1:]

async def main():
    jobs = []
    for date, keys in DAYS.items():
        for mk in ('ua', 'lv'):
            d = f'{REPO}/{date}/{mk}'; os.makedirs(d, exist_ok=True)
            for key in keys:
                if ONLY and key not in ONLY and date not in ONLY: continue
                n = dict(N[key]); t = n[mk]
                m = dict(MK[mk])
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
