# Holiday carousels in the usual auto-news style: premieres, winter kit, saved search (UA), 5 mistakes (LV), Passat, Dakar, after holidays.
import asyncio, os, sys
sys.path[:0]=['/home/claude/day']
import tpl; from tpl import *
REPO='/home/claude/am-media'; NB='\u00a0'; W=1080
for k,b in {'m3a.jpg':'BMW','m3b.jpg':'BMW','fiat_t1.jpg':'Fiat','bx_fi.jpg':'Porsche','idt1.jpg':'Volkswagen','idt2.jpg':'Volkswagen','ps1.jpg':'Volkswagen','ps2.jpg':'Volkswagen','ps3.jpg':'Volkswagen','ps03.jpg':'Volkswagen','pv1.jpg':'Volkswagen','pv2.jpg':'Volkswagen','pb9.jpg':'Volkswagen'}.items():
    tpl.PHOTO_CR[k]={'ua':f'Фото: {b}','lv':f'Foto: {b}'}
BG,FG,LINE='#F6F5F2','#111','#DDD9D2'
def card(m,i,n,photo,pos,title,items,note,ph=560):
    rows=''.join(f'<div style="display:flex;gap:26px;align-items:baseline;padding:21px 0;border-top:2px solid {LINE}"><div style="flex:none;width:18px;height:18px;border-radius:50%;background:{m["accent"]};transform:translateY(-4px)"></div><div style="font-size:{40 if len(s)<=60 else 36}px;font-weight:500;line-height:1.25">{s}</div></div>' for s in items)
    fs=66 if len(title)<=20 else 54 if len(title)<=28 else 46
    return page(1080,1350,BG,FG,f'''{top(m,56,f'0{i} / 0{n}','pill',pfg=FG)}
<img src="{PH}{photo}" style="position:absolute;left:48px;top:160px;width:984px;height:{ph}px;object-fit:cover;object-position:{pos};border-radius:32px">
<div style="position:absolute;left:84px;top:{ph+108}px;transform:rotate(-3deg);background:{m['accent']};color:{m['ink']};{COND};font-size:{fs}px;padding:6px 24px 10px;max-width:900px">{title}</div>
{pcr(m,photo,'#8a8a8a',f'right:72px;top:{ph+172}px')}
<div style="position:absolute;left:72px;right:72px;top:{ph+242}px">{rows}</div>
<div style="position:absolute;left:72px;bottom:52px;{CAV};font-size:52px;transform:rotate(-2deg)">{note}</div>''')
def cta(m,i,n,photo,q1,q2,qs=88):
    return slide_cta(m,{'cover':'edit','photo':photo,'photo4':photo},dict(q1=q1,q2='<br>'+q2,qsize=qs),i,n)
def search_ui(m,i,n):
    chips=''.join(f'<div style="border:3px solid #cfcac1;background:#fff;border-radius:18px;padding:22px 30px;font-size:36px;font-weight:500;display:flex;justify-content:space-between"><span style="color:#777">{a}</span><span>{b}</span></div>' for a,b in (('Марка','Toyota'),('Модель','Corolla'),('Рік','від 2018'),('Ціна','до 15 000 $')))
    return page(1080,1350,BG,FG,f'''{top(m,56,f'0{i} / 0{n}','pill',pfg=FG)}
<div style="position:absolute;left:72px;top:190px;right:72px;{COND};font-size:92px;line-height:.94">Натисніть <span style="color:{m['accent']}">«Зберегти пошук»</span></div>
<div style="position:absolute;left:72px;right:72px;top:450px;display:flex;flex-direction:column;gap:20px">{chips}<div style="background:{m['accent']};color:#111;border-radius:18px;padding:28px;font-size:42px;font-weight:700;text-align:center;margin-top:14px">♡ Зберегти пошук</div></div>
<div style="position:absolute;left:72px;right:72px;top:1085px;font-size:36px;font-weight:500;color:#444">Фільтри збережуться, вводити їх щоразу наново не треба</div>
<div style="position:absolute;left:72px;bottom:52px;{CAV};font-size:52px;transform:rotate(-2deg)">далі ще простіше →</div>''')
def st_list(m,photo,pos,title,items):
    mm=dict(m); mm['facts']=title
    return story_facts(mm,{'photo2':photo,'pos2':pos},dict(items=items),'dark')
def cov(t1,t2,sub,photo,pt=560,tag=None): return dict(t1=t1,t2=t2,sub=sub,photo=photo,pt=pt,tag=tag)
NX={'ua':'далі →','lv':'tālāk →'}
P={}
P['2027-01-02','premieres']={
 'ua':(cov('4 прем\'єри','<br>початку 2027 року','Записуйте дати, щоб не пропустити','m3a.jpg'),[
   ('m3b.jpg','50% 60%','BMW M3 · 6 січня',['Перший електричний M3 в історії','Чотири мотори','Близько 850 к.с. за попередніми даними']),
   ('fiat_t1.jpg','50% 60%','Fiat · 8 січня',['Маленьке авто під чохлом','Покажуть на автосалоні в Брюсселі','Силует нагадує Fiat 500']),
   ('bx_fi.jpg','50% 60%','Porsche Boxster · 23 лютого',['Новий 718 Boxster лише електричний','Бензинової версії не буде','Привід на задні колеса']),
   ('idt1.jpg','50% 60%','VW ID. Tiguan · на початку року',['Замінить ID.4 та ID.5','До 600 км на одному заряді (WLTP)',f'У Німеччині від 42{NB}695 €'])],
   ('idt2.jpg','А на яку новинку','чекаєте ви?'),('ДАТИ',['BMW M3 — 6 січня','Fiat — 8 січня','Porsche Boxster — 23 лютого','VW ID. Tiguan — на початку року'],'bx_fi.jpg')),
 'lv':(cov('4 pirmizrādes','<br>2027. gada sākumā','Pierakstiet datumus, lai nepalaistu garām','m3a.jpg'),[
   ('m3b.jpg','50% 60%','BMW M3 · 6. janvārī',['Pirmais elektriskais M3 vēsturē','Četri motori','Aptuveni 850 ZS pēc provizoriskiem datiem']),
   ('fiat_t1.jpg','50% 60%','Fiat · 8. janvārī',['Neliela automašīna zem pārsega','To parādīs autoizstādē Briselē','Siluets atgādina Fiat 500']),
   ('bx_fi.jpg','50% 60%','Porsche Boxster · 23. februārī',['Jaunais 718 Boxster tikai elektrisks','Benzīna versijas nebūs','Aizmugures piedziņa']),
   ('idt1.jpg','50% 60%','VW ID. Tiguan · gada sākumā',['Aizstās ID.4 un ID.5','Ar vienu uzlādi līdz 600 km (WLTP)',f'Vācijā no 42{NB}695 €'])],
   ('idt2.jpg','Kuru jaunumu','gaidāt jūs?'),('DATUMI',['BMW M3 – 6. janvārī','Fiat – 8. janvārī','Porsche Boxster – 23. februārī','VW ID. Tiguan – gada sākumā'],'bx_fi.jpg'))}
P['2027-01-03','kit']={
 'ua':(cov('Що має лежати','<br>в авто взимку','Перевірте свій багажник','px_376361.jpg',tag='КОРИСНЕ'),[
   ('px_6817024.jpg','50% 40%','Щітка, скребок, лопатка',['Щітка зі скребком для снігу й льоду','Невелика лопатка, якщо авто замело']),
   ('px_7568447.jpg','50% 72%','Дроти і трос',['Дроти для прикурювання','Буксирувальний трос']),
   ('px_6674388.jpg','50% 50%','Ліхтарик, рукавиці, плед',['Ліхтарик і світловідбивний жилет','Теплі рукавиці','Плед, якщо доведеться чекати на допомогу']),
   ('px_10994097.jpg','50% 50%','Зарядка, вода, омивач',['Зарядка для телефону','Вода і щось перекусити','Запас зимового омивача'])],
   ('px_13807443.jpg','А що завжди','возите ви?'),('ЧЕКЛИСТ',['Щітка, скребок, лопатка','Дроти для прикурювання і трос','Ліхтарик, рукавиці, плед','Зарядка, вода, зимовий омивач'],'px_6817024.jpg')),
 'lv':(cov('Kam ziemā','<br>jābūt auto','Pārbaudiet savu bagāžnieku','px_376361.jpg',tag='NODERĪGI'),[
   ('px_6817024.jpg','50% 40%','Birste, skrāpis, lāpstiņa',['Birste ar skrāpi sniegam un ledum','Neliela lāpsta, ja auto iesnidzis']),
   ('px_7568447.jpg','50% 72%','Palaišanas vadi un trose',['Palaišanas vadi','Vilkšanas trose']),
   ('px_6674388.jpg','50% 50%','Lukturītis, cimdi, pleds',['Lukturītis un atstarojošā veste','Silti cimdi','Pleds, ja būs jāgaida palīdzība']),
   ('px_10994097.jpg','50% 50%','Lādētājs, ūdens, šķidrums',['Telefona lādētājs','Ūdens un kaut kas uzkodām','Ziemas logu šķidruma rezerve'])],
   ('px_13807443.jpg','Ko vienmēr','vedat līdzi jūs?'),('SARAKSTS',['Birste, skrāpis, lāpstiņa','Palaišanas vadi un trose','Lukturītis, cimdi, pleds','Lādētājs, ūdens, logu šķidrums'],'px_6817024.jpg'))}
P['2027-01-05','search']={'ua':(cov('Шукаєте авто','<br>у новому році?','Не налаштовуйте фільтри щоразу наново','zvans2_px3760534.jpg',tag='AUTOMOTO.UA'),[
   ('cover_px14714414.jpg','50% 45%','Налаштуйте фільтри',['Марка, модель, рік, ціна й місто','Оголошення зі 100+ автосайтів в одному місці']),
   'UI',
   ('px_29217852.jpg','50% 45%','Повертайтеся будь-коли',['Відкрийте збережений пошук, коли зручно','Без десятка вкладок і однакових фільтрів'])],
   ('cena_px18213067.jpg','Яке авто','шукаєте ви?'),('ЯК ЦЕ ПРАЦЮЄ',['Оберіть марку, модель, рік і ціну','Натисніть «Зберегти пошук»','Повертайтеся, коли зручно'],'cover_px14714414.jpg'))}
P['2027-01-06','passat']={
 'ua':(cov('VW Passat:','<br>чому він досі всюди','Понад 50 років на дорогах','ps1.jpg',tag='ІСТОРІЯ МОДЕЛІ'),[
   ('ps2.jpg','50% 50%','1973: перший Passat',['З\'явився на рік раніше за Golf','Мотор спереду й передній привід','Дизайн створив Джорджетто Джуджаро']),
   ('pv1.jpg','50% 60%','1974: універсал',['За нього Passat полюбили родини','І ті, хто багато їздить']),
   'STAT',
   ('pb9.jpg','35% 78%','З 2023: лише універсал',['Вийшло дев\'яте покоління','Седана в Європі більше немає'])],
   ('ps03.jpg','А у вашій родині','був Passat?'),('ІСТОРІЯ',['1973: перший Passat','1974: з\'явився універсал','2019: 30-мільйонний Passat','2023: у Європі лише універсал'],'pv1.jpg')),
 'lv':(cov('VW Passat: kāpēc','<br>tas joprojām ir visur','Vairāk nekā 50 gadi uz ceļiem','ps1.jpg',tag='MODEĻA VĒSTURE'),[
   ('ps2.jpg','50% 50%','1973: pirmais Passat',['Parādījās gadu pirms Golf','Motors priekšā un priekšējā piedziņa','Dizainu veidoja Džordžeto Džudžaro']),
   ('pv1.jpg','50% 60%','1974: universālis',['Tā dēļ Passat iemīļoja ģimenes','Un tie, kas daudz brauc']),
   'STAT',
   ('pb9.jpg','35% 78%','No 2023: tikai universālis',['Iznāca devītā paaudze','Sedana Eiropā vairs nav'])],
   ('ps03.jpg','Vai jūsu ģimenē','ir bijis Passat?'),('VĒSTURE',['1973: pirmais Passat','1974: parādās universālis','2019: 30 miljonais Passat','2023: Eiropā tikai universālis'],'pv1.jpg'))}
P['2027-01-09','dakar']={
 'ua':(cov('Стартує','<br>«Дакар-2027»','9–23 січня: з Португалії до Марокко','px_30180761.jpg'),[
   ('px_18186229.jpg','50% 45%','Маршрут',['Старт — Лоле, Португалія','Фініш — 23 січня в Марракеші','12 етапів і пролог']),
   'STAT',
   ('px_5530156.jpg','50% 40%','Що особливого',['Уперше за 20 років ралі повертається в Африку','Уперше виступить Aston Martin','Лише один день відпочинку, 17 січня'])],
   ('px_5530157.jpg','А ви б наважилися','на такий маршрут?'),('ЩО ВІДОМО',['9–23 січня','Португалія → Марокко','12 етапів і пролог',f'7{NB}824 км'],'px_18186229.jpg')),
 'lv':(cov('Sākas Dakaras','<br>rallijs 2027','9.–23. janvāris: no Portugāles uz Maroku','px_30180761.jpg'),[
   ('px_18186229.jpg','50% 45%','Maršruts',['Starts – Loule, Portugālē','Finišs – 23. janvārī Marrākešā','12 posmi un prologs']),
   'STAT',
   ('px_5530156.jpg','50% 40%','Kas īpašs',['Pirmo reizi 20 gadu laikā rallijs atgriežas Āfrikā','Pirmo reizi startēs Aston Martin','Tikai viena atpūtas diena, 17. janvārī'])],
   ('px_5530157.jpg','Vai jūs uzdrošinātos','doties šādā maršrutā?'),('KAS ZINĀMS',['9.–23. janvāris','Portugāle → Maroka','12 posmi un prologs','7824 km'],'px_18186229.jpg'))}
P['2027-01-10','after']={
 'ua':(cov('Авто простояло','<br>всі свята?','Перевірте його перед поїздкою','px_13807443.jpg',tag='КОРИСНЕ'),[
   ('px_19948487.jpg','50% 70%','Тиск у шинах',['На морозі він падає','Підкачайте до норми, яку вказав виробник']),
   ('px_4374843.jpg','50% 62%','Акумулятор і рідини',['Стартер крутить повільно? Зарядіть акумулятор','Перевірте рівень мастила','Омивач має бути зимовий']),
   ('px_6610203.jpg','50% 50%','Сніг і двірники',['Приберіть сніг з даху, фар і номерів','Двірники примерзли? Спершу відігрійте скло']),
   ('px_376361.jpg','50% 60%','Перші гальмування',['На дисках могла з\'явитися легка іржа','Гальмуйте обережно, вона швидко зітреться'])],
   ('px_17312706.jpg','А ваше авто','відпочило на свята?'),('ПЕРЕВІРТЕ',['Тиск у шинах','Акумулятор, мастило, омивач','Сніг на даху й фарах','Перші гальмування — обережно'],'px_6610203.jpg')),
 'lv':(cov('Auto stāvēja','<br>visus svētkus?','Pārbaudiet to pirms brauciena','px_13807443.jpg',tag='NODERĪGI'),[
   ('px_19948487.jpg','50% 70%','Spiediens riepās',['Salā tas krītas','Piepumpējiet līdz ražotāja norādītajai normai']),
   ('px_4374843.jpg','50% 62%','Akumulators un šķidrumi',['Starteris griežas lēni? Uzlādējiet akumulatoru','Pārbaudiet eļļas līmeni','Logu šķidrumam jābūt ziemas']),
   ('px_6610203.jpg','50% 50%','Sniegs un slotiņas',['Notīriet sniegu no jumta, lukturiem un numurzīmēm','Slotiņas piesalušas? Vispirms atsildiet stiklu']),
   ('px_376361.jpg','50% 60%','Pirmā bremzēšana',['Uz diskiem varēja parādīties viegla rūsa','Bremzējiet uzmanīgi, tā ātri nodils'])],
   ('px_17312706.jpg','Vai jūsu auto','svētkos atpūtās?'),('PĀRBAUDIET',['Spiediens riepās','Akumulators, eļļa, logu šķidrums','Sniegs uz jumta un lukturiem','Pirmoreiz bremzējiet uzmanīgi'],'px_6610203.jpg'))}
STAT={('passat','ua'):dict(big='30',bigunit=f'{NB}млн',bigcap='авто Passat випустили до 2019 року',badge='1973',badgesub='рік прем\'єри',statsub='Його знають усі: батьки, сусіди, інструктори',ph='pv2.jpg'),
 ('passat','lv'):dict(big='30',bigunit=f'{NB}milj.',bigcap='Passat saražoti līdz 2019. gadam',badge='1973',badgesub='pirmizrādes gads',statsub='To pazīst visi: tēti, kaimiņi, instruktori',ph='pv2.jpg'),
 ('dakar','ua'):dict(big=f'7{NB}824',bigunit=f'{NB}км',bigcap='увесь маршрут',badge=f'4{NB}341 км',badgesub='на швидкість',statsub='Найдовша спецділянка — 500 км',ph='px_30180761.jpg'),
 ('dakar','lv'):dict(big='7824',bigunit=f'{NB}km',bigcap='viss maršruts',badge='4341 km',badgesub='uz ātrumu',statsub='Garākais ātrumposms – 500 km',ph='px_30180761.jpg')}
def build():
    jobs=[]
    for (date,key),per in P.items():
        for mk,(c,cards,q,sl) in per.items():
            m=dict(MK[mk]); 
            if c['tag']: m['tag']=c['tag']
            d=f'{REPO}/{date}/{mk}'; n=len(cards)+2
            nn={'photo':c['photo'],'ptop':c['pt'],'cover':'edit'}
            jobs.append((f'{d}/{key}_1.jpg',cover_edit(m,nn,c),1350))
            for i,k in enumerate(cards,2):
                note=NX[mk]
                if k=='UI': h=search_ui(m,i,n)
                elif k=='STAT':
                    s=STAT[key,mk]; h=slide_stat(m,{'cover':'edit','photo':s['ph'],'photo3':s['ph']},s,i,n)
                else: h=card(m,i,n,k[0],k[1],k[2],k[3],note)
                jobs.append((f'{d}/{key}_{i}.jpg',h,1350))
            jobs.append((f'{d}/{key}_{n}.jpg',cta(m,n,n,q[0],q[1],q[2],84 if max(len(q[1]),len(q[2]))<=17 else 74),1350))
            jobs.append((f'{d}/{key}_story1.jpg',story_cover(m,nn,c),1920))
            jobs.append((f'{d}/{key}_story2.jpg',st_list(m,sl[2],'50% 50%',sl[0],sl[1]),1920))
    # LV 05.01: 5 mistakes, last slide = packages from sell_lv.py
    m=dict(MK['lv']); m['tag']='PĀRDEVĒJIEM'; d=f'{REPO}/2027-01-05/lv'
    c=cov('5 kļūdas,','<br>pārdodot auto','Pārbaudiet, vai nepieļaujat kādu no tām','cover_px14714414.jpg'); nn={'photo':c['photo'],'ptop':560,'cover':'edit'}
    jobs.append((f'{d}/mistakes_1.jpg',cover_edit(m,nn,c),1350))
    T=[('px_15900146.jpg','50% 60%','Netīrs auto un tumšas bildes',['Nomazgājiet auto un izņemiet mantas no salona','Fotografējiet dienasgaismā, nevis garāžā']),
       ('cena_px18213067.jpg','50% 50%','«Cena pēc vienošanās»',['Norādiet konkrētu cenu','Ja esat gatavs kaulēties, tā arī uzrakstiet']),
       ('foto_px17092438.jpg','50% 45%','Noklusēti defekti',['Pircējs tos tik un tā pamanīs apskatē','Labāk uzrakstiet uzreiz un pievienojiet foto']),
       ('px_4374843.jpg','50% 62%','Iesildīts motors pirms apskates',['Pircējs grib dzirdēt aukstu startu','Silts motors rada liekus jautājumus']),
       ('px_7144207.jpg','50% 50%','Darījums steigā',['Par samaksu vienojieties iepriekš','Noslēdziet rakstisku līgumu','Nokārtojiet īpašnieka maiņu CSDD'])]
    for i,k in enumerate(T,2): jobs.append((f'{d}/mistakes_{i}.jpg',card(m,i,7,*k,'tālāk →' if i<6 else 'un kā izcelties →'),1350))
    src=open(f'{REPO}/pipeline/sell_lv.py').read(); a=src.index('PK = ['); b=src.index("NOTES = ["); g=dict(globals()); g.update(m=m,NB=NB,BG=BG,FG=FG,LINE=LINE,SUB='#444',TOTAL=7); exec(src[a:b],g)
    jobs.append((f'{d}/mistakes_7.jpg',g['packages'](),1350))
    jobs.append((f'{d}/mistakes_story1.jpg',story_cover(m,nn,c),1920))
    jobs.append((f'{d}/mistakes_story2.jpg',st_list(m,'foto_px17092438.jpg','50% 45%','5 KĻŪDAS',['Netīrs auto un tumšas bildes','«Cena pēc vienošanās»','Noklusēti defekti','Iesildīts motors pirms apskates','Darījums steigā']),1920))
    return jobs
async def main():
    only=sys.argv[1:]
    async with async_playwright() as p:
        b=await p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox','--disable-background-networking']); pg=await b.new_page()
        for path,html,H in build():
            if only and not any(o in path for o in only): continue
            os.makedirs(os.path.dirname(path),exist_ok=True)
            open('/home/claude/day/d.html','w').write(html); await pg.set_viewport_size({'width':W,'height':H}); await pg.goto('file:///home/claude/day/d.html')
            await pg.evaluate('document.fonts.ready'); await pg.wait_for_timeout(250); await pg.screenshot(path=path,type='jpeg',quality=90)
        await b.close()
asyncio.run(main())
