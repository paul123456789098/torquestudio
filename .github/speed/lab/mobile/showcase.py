from PIL import Image,ImageDraw,ImageFont
A='/home/claude/w/orch/at/'
F=lambda s,b=1: ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans%s.ttf'%('-Bold' if b else ''),s)
BG=(24,24,27);W=330;G=14;PG=54;TOP=84
def phone(n,h):
    im=Image.open(A+n+'.png').convert('RGB');im=im.resize((W,round(im.height*W/im.width)),Image.LANCZOS)
    o=Image.new('RGB',(W,h),BG);o.paste(im.crop((0,0,W,min(h,im.height))),(0,0));return o
def sheet(rows,out,land=None):
    c=max(len(r) for r in rows);hs=[]
    for r in rows: hs.append(max(min(round(Image.open(A+n+'.png').height*W/Image.open(A+n+'.png').width),632) for p in r for n in p[1:3]))
    w=PG+c*(2*W+G+PG);hh=sum(h+TOP+PG for h in hs)+20;lw=(w-3*PG)//2
    if land: lh=round(340*lw/844);hh+=len(land)*(lh+TOP+PG)
    o=Image.new('RGB',(w,hh),BG);d=ImageDraw.Draw(o);y=20
    def two(x,x2,t):
        d.text((x,y),t,font=F(24),fill=(255,255,255));d.text((x,y+42),'Было (сейчас на лайве)',font=F(18,0),fill=(255,150,110));d.text((x2,y+42),'Стало',font=F(18,0),fill=(130,230,150))
    for r,h in zip(rows,hs):
        for i,(t,a,b) in enumerate(r):
            x=PG+i*(2*W+G+PG);two(x,x+W+G,t);o.paste(phone(a,h),(x,y+TOP-10));o.paste(phone(b,h),(x+W+G,y+TOP-10))
        y+=h+TOP+PG
    for t,a,b in land or []:
        two(PG,2*PG+lw,t)
        for k,n in enumerate((a,b)): o.paste(Image.open(A+n+'.png').convert('RGB').resize((lw,lh),Image.LANCZOS),(PG+k*(lw+PG),y+TOP-10))
        y+=lh+TOP+PG
    o.save(A+out,quality=90);print(out,o.size)
sheet([[('Главная: кнопка звука на второй кнопке','ohm-0','nhm-0'),('Opply: нажал на меню','mn-8650-_lp_site_opply_','mn-8651-_lp_site_opply_'),('Vera: нажал на меню','mn-8650-_lp_site_vera_','mn-8651-_lp_site_vera_')],
 [('Domain Money: нажал на меню','mn-8650-_lp_site_domain_','mn-8651-_lp_site_domain_'),('Formula Spin: кнопка на плитках','ofs2-6600','nfs2-6600'),('Opply: третья цифра обрезана','oop-_why','nop-_why')]],'mobile-1-before-after.jpg')
sheet([[('Opply: текст у края, вкладки срезаны','opi-_pillars','npi-_pillars'),('Obskura: шапка окна спрятана','obo-pv2','obn-pv2'),('Causa Prima: подпись обрезана','oca-_verbs','nca-_verbs')],
 [('Блог: таблица не влезала','ota-_rd_table','nta-_rd_table'),('Sonde: полоса внизу сцены','oso-_numbers','nso-_numbers'),('Domain Money: полоса внизу','odo2-_fee','ndo2-_fee')]],'mobile-2-before-after.jpg',[('Booming, телефон боком: пункты закрытого меню лежали на первом экране','lo-00','ln-00'),('Domain Money, телефон боком: заголовок под шапкой','lo-02','ln-02')])
