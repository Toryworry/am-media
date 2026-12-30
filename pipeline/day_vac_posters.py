# Holiday posters (memes, games, engagement): style of the 1 Jan "promises" carousel.
import asyncio, os, sys
sys.path[:0]=['/home/claude/day','/home/claude/am-media/pipeline']
from day_vac1b import *
def cr(t): return f'<div style="position:absolute;right:64px;bottom:22px;font-size:17px;color:#8a8378">{t}</div>'
def disc(x,y,d,m): return f'<div style="position:absolute;left:{x-d/2:.0f}px;top:calc({y-d/2:.0f}px + @Ypx);width:{d:.0f}px;height:{d:.0f}px;border-radius:50%;background:{m["accent"]};color:#fff;font-family:SofiaXC;font-weight:900;font-size:{d*.8:.0f}px;line-height:{d*.98:.0f}px;text-align:center">?</div>'
def ph(*a): return a
QU={'ua':dict(f='відповідь — на останньому слайді',ans='Відповіді',cnt='скільки вгадали? пишіть у коментарях ↓',photo='Фото'),
    'lv':dict(f='atbilde – pēdējā slaidā',ans='Atbildes',cnt='cik atpazināt? rakstiet komentāros ↓',photo='Foto')}
W4=[(.519,.511,.17),(.45,.50,.18),(.514,.514,.29),(.50,.52,.14)]
R4=[(0.6824, 0.4059, 0.1016), (0.4545, 0.3365, 0.165), (0.5115, 0.2925, 0.1596), (0.3729, 0.3321, 0.0629)]
def game(mk, kind):
    m=MK[mk];q=QU[mk]; out=[]
    if kind=='wheel':
        t={'ua':[('Вгадай авто',760,0),('за кермом',950,34)],'lv':[('Atpazīsti auto',760,0),('pēc stūres',950,56)]}[mk]
        out.append(dict(l=t,img='w0.jpg',round=1,shadow=0,x=330,y=640,w=640,h=640,c=(270,600,560),sub={'ua':'4 керма й жодного логотипа','lv':'4 stūres un neviena logotipa'}[mk],subw=230,suby=740,star=(960,590),bar=(0,740),extra=disc(330+.5*640,640+.5*640,130,m)))
        for k in range(4):
            fx,fy,fd=R4[k]
            out.append(dict(l=[({'ua':'Кермо','lv':'Stūre'}[mk],420,0)],img=f'r{k+1}.jpg',rect=1,shadow=0,x=64,y=500,w=952,h=657,c=(560,380,440),sub='',suby=2500,star=(90,400),bar=(0,330),
              extra=disc(64+fx*952,500+fy*952,max(fd*952,72),m)+f'<div style="position:absolute;right:64px;top:calc(180px + @Ypx);font-family:SofiaXC;font-weight:900;font-size:300px;line-height:.74;color:{m["accent"]}">{k+1}</div>',foot=q['f']))
        names={'ua':['VW Beetle, «Жук»','Ford Mustang','Fiat 500','BMW iX'],'lv':['VW Beetle, «Vabole»','Ford Mustang','Fiat 500','BMW iX']}[mk];th='w';c=f"{q['photo']}: Volkswagen, Fiat, BMW"
    else:
        t={'ua':[('Вгадай авто',760,0),('за ліхтарями',950,34)],'lv':[('Atpazīsti auto',760,0),('pēc lukturiem',950,56)]}[mk]
        q7='url(@)'
        out.append(dict(l=t,img='t0.jpg',round=1,shadow=0,x=330,y=640,w=640,h=640,c=(270,600,560),sub={'ua':'уявіть, що їдете за ним уночі','lv':'iedomājieties, ka naktī braucat tam aiz muguras'}[mk],subw=205,suby=740,star=(960,590),bar=(0,740)))
        for k in range(4):
            out.append(dict(l=[({'ua':'Ліхтарі','lv':'Lukturi'}[mk],440,0)],img=f't{k+1}.jpg',rect=1,shadow=0,x=64,y=500,w=952,h=657,c=(560,380,440),sub='',suby=2500,star=(90,400),bar=(0,330),
              extra=f'<div style="position:absolute;right:64px;top:calc(180px + @Ypx);font-family:SofiaXC;font-weight:900;font-size:300px;line-height:.74;color:{m["accent"]}">{k+1}</div>',foot=q['f']))
        names=['Hyundai Santa Fe','Nissan Skyline','Škoda Octavia','Ford Mustang'];th='t';c=f"{q['photo']}: Hyundai, Nissan, Škoda"
    rows=''.join(f'<div style="display:flex;align-items:center;gap:36px;padding:17px 0;border-top:2px solid #CFC8BC"><div style="width:170px;height:170px;border-radius:50%;background:url({PH}{th}{k+1}.jpg) center/cover"></div><div style="font-family:SofiaXC;font-weight:900;font-size:64px;color:{m["accent"]};width:44px">{k+1}</div><div style="font-family:SofiaXC;font-weight:900;font-size:78px;line-height:1;font-feature-settings:&quot;ss01&quot;">{nm}</div></div>' for k,nm in enumerate(names))
    out.append(dict(l=[(q['ans'],600 if mk=='ua' else 520,0)],img='w0.jpg',none=1,shadow=0,x=0,y=0,w=0,h=0,c=(860,120,360),sub='',suby=2500,bar=(0,480),foot=q['cnt'],extra=f'<div style="position:absolute;left:64px;right:64px;top:370px">{rows}</div>'+cr(c)))
    return out
_p=poster
def poster2(m,s,i,n,H):
    h=_p(m,s,i,n,H)
    if s.get('rect'):
        a=h.index('<div style="position:absolute;left:64px;top:500px') if '<div style="position:absolute;left:64px;top:500px' in h else -1
    return h
ONE={
 'warm':('2027-01-04',{'ua':dict(l=[('«Прогрію',560,0),('5 хвилин',950,34),('і поїду»',560,34)],sub='минуло 40 хвилин',bar=(0,700)),
                       'lv':dict(l=[('«Iesildīšu',560,0),('5 minūtes',950,56),('un braukšu»',620,44)],sub='pagājušas 40 minūtes',bar=(0,700))},
         dict(img='k_snow.png',x=90,y=850,w=960,h=422,c=(600,640,420),subw=420,suby=760,star=(520,770),foot='')),
 'golf1':('2027-01-07',{'ua':dict(l=[('Яким було',560,0),('ваше перше',740,34),('авто?',760,36)],sub='марка, рік і найсмішніша історія ↓',bar=(0,560)),
                        'lv':dict(l=[('Kāds bija',560,0),('jūsu pirmais',800,44),('auto?',620,46)],sub='marka, gads un smieklīgākais stāsts ↓',bar=(0,560))},
         dict(img='k_golf1.png',x=60,y=905,w=970,h=396,c=(660,740,330),subw=420,suby=800,star=(960,700),foot='',cr='Volkswagen')),
 'morning':('2027-01-11',{'ua':dict(l=[('Авто сьогодні',620,0),('завелося',950,34),('з першого разу.',620,40),('Я — ні.',400,34)],sub='понеділок, ранок',bar=(0,760)),
                          'lv':dict(l=[('Auto šorīt',480,0),('iedarbojās',950,56),('ar pirmo reizi.',620,44),('Es – nē.',340,44)],sub='pirmdienas rīts',bar=(0,760))},
         dict(img='k_citro.png',x=440,y=835,w=600,h=456,c=(650,690,340),subw=300,suby=1110,star=(960,640),foot='',cr='Citroën')),
 'colour':('2027-01-11',{'ua':dict(l=[('Якого кольору',800,0),('ваше авто?',950,34)],sub='і чи обрали б ви цей колір знову? ↓',bar=(0,700))},
         dict(img='k_f1.png',x=330,y=905,w=420,h=346,c=(330,560,430),subw=230,suby=620,star=(930,600),foot='',cr='Fiat',extra3=1)),
}
async def main():
    only=sys.argv[1:]; jobs=[]
    def add(date,mk,key,slides,single):
        d=f'{REPO}/{date}/{mk}'; os.makedirs(d,exist_ok=True); n=len(slides)
        for i,s in enumerate(slides,1):
            s=dict(s); s.setdefault('foot','')
            for H,suf in ([(1350,str(i))]+([(1920,'story1')] if i==1 else [])):
                v=dict(s)
                if H==1920 and key=='push': v.update(x=70,w=1010,h=612,y=1004,c=(560,760,480),star=(930,560))
                if H==1920: v['auto']=0; v['extra']=v.get('extra','')
                jobs.append((f'{d}/{key}_{suf}.jpg',poster(MK[mk],v,i,n,H),H))
    for mk in ('ua','lv'):
        add('2027-01-02',mk,'wheels',game(mk,'wheel'),0); add('2027-01-08',mk,'lights',game(mk,'tail'),0)
        t={'ua':[('в оголошенні:',360,0),('сів і поїхав',950,40),('у житті:',210,44),('сів, вийшов,',520,36),('штовхнув,',430,36),('поїхав',290,34)],
           'lv':[('sludinājumā:',360,0),('sēdies un brauc',950,56),('dzīvē:',180,50),('iesēdies,',340,44),('izkāp, pastum',500,40),('un brauc',280,40)]}[mk]
        add('2027-01-08',mk,'push',[dict(l=t,bar=(0,700),img='k_push.png',x=300,y=877,w=780,h=473,shadow=0,c=(600,640,430),star=(90,1130),suby=2500,sub='')],1)
        for key,(date,tx,g) in ONE.items():
            if mk not in tx: continue
            s={**g,**tx[mk]}; e=''
            if s.get('cr'): e+=cr({'ua':'Фото: ','lv':'Foto: '}[mk]+s['cr'])
            if s.get('extra3'):
                e+=''.join(f'<div style="position:absolute;left:{x+15}px;top:calc(1215px + @Ypx);width:330px;height:50px;border-radius:50%;background:rgba(20,15,10,.4);filter:blur(16px)"></div><img src="{PH}{f}" style="position:absolute;left:{x}px;top:calc({y}px + @Ypx);width:{w}px">' for f,x,y,w in (('k_f0.png',20,965,360),('k_f2.png',705,965,360)))
            s['extra']=e; add(date,mk,key,[s],1)
    async with async_playwright() as p:
        b=await p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox','--disable-background-networking']); pg=await b.new_page()
        for path,html,H in jobs:
            if only and not any(o in path for o in only): continue
            open('/home/claude/day/d.html','w').write(html); await pg.set_viewport_size({'width':W,'height':H}); await pg.goto('file:///home/claude/day/d.html')
            await pg.wait_for_selector('body[data-ok]'); await pg.wait_for_timeout(200); await pg.screenshot(path=path,type='jpeg',quality=90)
        await b.close()
    print(len(jobs))
asyncio.run(main())
