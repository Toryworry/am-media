import asyncio, os, sys
sys.path.insert(0, '/home/claude/day')
from tpl import *
# 01.01 carousel "promises of every driver": editorial poster style
REPO='/home/claude/am-media'; W=1080; BG='#E9E4DB'; INK='#141312'
FIT='''<script>document.fonts.ready.then(()=>{document.querySelectorAll('[data-w]').forEach(e=>{const w=+e.dataset.w;e.style.fontSize='100px';let r=e.scrollWidth/100;const s=e.firstChild.getBoundingClientRect().width/100;e.style.fontSize=(w/s)+'px'});const B=document.getElementById('bar');if(B){const big=[...document.querySelectorAll('[data-w]')].sort((a,b)=>b.dataset.w-a.dataset.w)[0].getBoundingClientRect();B.style.top=(big.top+big.height*.5-23)+'px'};document.body.dataset.ok=1})</script>'''
STAR='<svg width="{0}" height="{0}" viewBox="0 0 100 100"><path d="M50 0 L54 42 L78 22 L58 46 L100 50 L58 54 L78 78 L54 58 L50 100 L46 58 L22 78 L42 54 L0 50 L42 46 L22 22 L46 42Z" fill="#141312"/></svg>'
SM='font-size:19px;letter-spacing:3.5px;text-transform:uppercase;line-height:1.5;font-weight:500'
def lines(ls):
    # each line: (text, width, gap before)
    return ''.join(f'<div data-w="{w}" style="font-family:SofiaXC;font-weight:900;font-feature-settings:&quot;ss01&quot;;text-transform:uppercase;line-height:.74;letter-spacing:-.012em;white-space:nowrap;margin-top:{g}px"><span>{t}</span></div>' for t,w,g in ls)
def poster(m, s, i, n, H):
    if H==1920 and s.get('auto',1): s={**s,'x':250,'y':800,'w':780,'h':610,'c':(610,600,400),'suby':700,'subw':560,'foot':'','sub':'усі обіцянки в пості ↗' if m['lang']=='ua' else 'visas apņemšanās ierakstā ↗','star':(900,520)}
    st=H==1920; oy=190 if st else 0
    ar='<svg width="56" height="30" viewBox="0 0 56 30" fill="none" stroke="#141312" stroke-width="3"><path d="M0 15H53M40 2l13 13-13 13"/></svg>'
    shadow=f'<div style="position:absolute;left:{s["x"]+s["w"]*.04}px;top:{s["y"]+oy*1.6+s["h"]-34}px;width:{s["w"]*.92}px;height:56px;border-radius:50%;background:rgba(20,15,10,.42);filter:blur(20px)"></div>' if s.get('shadow',1) else ''
    y2=oy*1.6
    pic=f'<img src="{PH}{s["img"]}" style="position:absolute;left:{s["x"]}px;top:{s["y"]+y2}px;width:{s["w"]}px">' if not s.get('round') else f'<div style="position:absolute;left:{s["x"]}px;top:{s["y"]+y2}px;width:{s["w"]}px;height:{s["w"]}px;border-radius:50%;background:url({PH}{s["img"]}) center/cover"></div>'
    if s.get('rect'): pic=f'<div style="position:absolute;left:{s["x"]}px;top:{s["y"]+y2}px;width:{s["w"]}px;height:{s["h"]}px;border-radius:40px;background:url({PH}{s["img"]}) center/cover"></div>'
    if s.get('none'): pic=''
    c=s['c']; bar=s['bar']
    return page(W,H,BG,INK,f"""
<div style="position:absolute;left:64px;right:64px;top:{230 if st else 56}px;display:flex;align-items:center;gap:32px"><img src="{m['logo']}" style="height:{m['logoH']}px"><div style="flex:1;height:2px;background:#141312"></div><div style="font-size:26px;font-weight:500">{'' if st or n==1 else f'{i}/{n}'}</div>{ar if i<n else ''}</div>
<div style="position:absolute;left:{c[0]}px;top:{c[1]+y2}px;width:{c[2]}px;height:{c[2]}px;border-radius:50%;background:{m['accent']}"></div>
<div style="position:absolute;left:60px;top:{s.get('ty',178)+oy}px">{lines(s['l'])}</div>
<div id="bar" style="position:absolute;left:0;top:0;width:{bar[1]}px;height:46px;background:{m['accent']};opacity:.9;mix-blend-mode:multiply"></div>
{shadow}{pic}
<div style="position:absolute;left:64px;top:{s['suby']+y2}px;width:{s.get('subw',340)}px;font-size:34px;line-height:1.22;font-weight:500">{s['sub']}<div style="width:80px;height:2px;background:#141312;margin-top:26px"></div></div>
{f'<div style="position:absolute;left:{s["star"][0]}px;top:{s["star"][1]+y2}px">{STAR.format(64)}</div>' if s.get('star') else ''}
<div style="position:absolute;left:64px;bottom:{300 if st else 48}px;{SM}">{s['foot']}</div>{s.get('extra','').replace('@Y',str(int(y2)))}{FIT}""")
F={'ua':'2027 / обіцянки / чесно','lv':'2027 / apņemšanās / godīgi'}
S={'ua':[
 dict(l=[('Обіцянки',950,0),('на рік',330,34),('кожного',420,30),('автомобіліста',640,30)],img='v_front.png',x=440,y=838,w=600,h=469,c=(660,700,330),bar=(300,760),sub='гортайте й шукайте тут себе',subw=300,suby=1080,star=(960,640)),
 dict(l=[('Мити авто',620,0),('щотижня',950,40)],img='v_foam.png',x=190,y=730,w=830,h=590,c=(560,590,420),bar=(480,700),sub='діє до першого дощу',subw=420,suby=640,star=(70,900)),
 dict(l=[('Заправлятися',950,0),('до того, як',420,34),('загориться',470,36),('лампочка',400,36)],img='v_gauge.jpg',round=1,shadow=0,x=440,y=640,w=600,h=600,c=(400,600,600),bar=(260,640),sub='діє до першого ранку, коли спізнюєтесь',subw=300,suby=1010,star=(950,540)),
 dict(l=[('Прибрати',470,0),('нарешті',400,34),('в багажнику',950,40)],img='v_trunk.png',x=430,y=680,w=560,h=655,c=(600,620,430),bar=(600,560),sub='діє до першої поїздки на дачу',subw=310,suby=880,star=(80,790)),
 dict(l=[('А що',240,0),('пообіцяли',950,34),('своєму авто',520,40),('ви?',210,34)],img='v_blue.png',x=440,y=690,w=590,h=592,c=(560,620,420),bar=(400,700),sub='пишіть у коментарях ↓',subw=300,suby=1060,star=(90,960)),
],'lv':[
 dict(l=[('Katra',300,0),('autovadītāja',640,46),('apņemšanās',950,62),('2027. gadam',470,56)],img='v_front.png',x=440,y=838,w=600,h=469,c=(660,700,330),bar=(520,760),sub='šķirstiet un atrodiet sevi',subw=300,suby=1000,star=(960,640)),
 dict(l=[('Mazgāt auto',620,0),('katru nedēļu',950,56)],img='v_foam.png',x=190,y=730,w=830,h=590,c=(560,590,420),bar=(420,700),sub='spēkā līdz pirmajam lietum',subw=440,suby=640,star=(70,900)),
 dict(l=[('Uzpildīt',420,0),('degvielu,',950,46),('pirms iedegas',500,50),('lampiņa',340,36)],img='v_gauge.jpg',round=1,shadow=0,x=440,y=660,w=600,h=600,c=(400,620,600),bar=(440,640),sub='spēkā līdz pirmajam rītam, kad kavējat',subw=300,suby=1010,star=(950,600)),
 dict(l=[('Beidzot',400,0),('sakārtot',440,46),('bagāžnieku',950,54)],img='v_trunk.png',x=430,y=680,w=560,h=655,c=(600,620,430),bar=(600,560),sub='spēkā līdz pirmajam braucienam uz laukiem',subw=310,suby=880,star=(80,790)),
 dict(l=[('Ko savam auto',560,0),('apsolījāt',950,50),('jūs?',250,44)],img='v_blue.png',x=440,y=690,w=590,h=592,c=(560,620,420),bar=(440,700),sub='rakstiet komentāros ↓',subw=300,suby=1000,star=(90,880)),
]}
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox','--disable-background-networking']); pg=await b.new_page()
        for mk in S:
            d=f'{REPO}/2027-01-01/{mk}'; os.makedirs(d,exist_ok=True)
            for i,s in enumerate(S[mk],1):
                s['foot']='' if i==2 else F[mk]
                for H,suf in ([(1350,str(i))]+([(1920,'story1')] if i==1 else [])):
                    open('/home/claude/day/d.html','w').write(poster(MK[mk],s,i,5,H))
                    await pg.set_viewport_size({'width':W,'height':H}); await pg.goto('file:///home/claude/day/d.html')
                    await pg.wait_for_selector('body[data-ok]'); await pg.wait_for_timeout(250)
                    await pg.screenshot(path=f'{d}/promises_{suf}.jpg',type='jpeg',quality=90)
        await b.close()
if __name__=='__main__': asyncio.run(main())
