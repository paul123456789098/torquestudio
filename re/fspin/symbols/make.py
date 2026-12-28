import re,json
FS=re.findall(r'<path d="([^"]+)" fill="black"',open('../logo_1.svg').read())
W='#f3efe6';R='#e01f1f';Y='#ffb51c'
def wrap(b): return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 500 600">{b}</svg>'
S={}
bar='M52 118H448V196L432 224H76L52 188Z'; leg='M424 246L274 500H138L288 246Z'
S['seven']=wrap(f'<g fill="none" stroke="{W}" stroke-width="54" stroke-linejoin="miter" stroke-miterlimit="3"><path d="{bar}"/><path d="{leg}"/></g><g fill="none" stroke="#000" stroke-width="26" stroke-linejoin="miter" stroke-miterlimit="3"><path d="{bar}"/><path d="{leg}"/></g><path d="{bar}" fill="{R}"/><path d="{leg}" fill="{R}"/>')
# BAR: three stencil plates
def plate(y,h,c): return f'<path d="M40 {y}H460V{y+h-18}L444 {y+h}H56L40 {y+h-18}Z" fill="{c}"/>'
def bar_txt(y,c='#000',k=1.0):
    # hand-cut letters in the spirit of the wordmark, 300 x 78 box
    B='M0 0H76Q92 0 92 16V28Q92 37 84 39Q92 41 92 50V62Q92 78 76 78H0V46H72V32H0Z M0 0'
    g=lambda x,p:f'<g transform="translate({x} {y})"><path d="{p}" fill="{c}"/></g>'
    b='M0 0H72Q90 0 90 17V27Q90 36 82 39Q90 42 90 51V61Q90 78 72 78H0V0ZM20 17V31H70V17ZM20 47V61H70V47Z'
    a='M42 0H66Q76 0 80 9L108 78H85L79 62H31L25 78H2L30 9Q34 0 42 0ZM38 45H72L60 16H50Z'
    r='M0 0H72Q90 0 90 17V34Q90 49 75 51L92 78H67L51 52H20V78H0ZM20 17V35H70V17Z'
    return g(92,b)+g(192,a)+g(308,r)
S['bar']=wrap(plate(104,122,W)+bar_txt(126)+plate(240,122,R)+bar_txt(262)+plate(376,122,W)+bar_txt(398))
S['cherry']=wrap(f'<path d="M318 96Q236 150 176 300" fill="none" stroke="{W}" stroke-width="20" stroke-linecap="square"/><path d="M322 100Q352 190 350 330" fill="none" stroke="{W}" stroke-width="20" stroke-linecap="square"/><path d="M322 92Q392 40 462 92Q404 160 322 104Z" fill="{W}"/><path d="M340 96Q392 78 440 92" stroke="#000" stroke-width="9" fill="none"/><circle cx="160" cy="388" r="104" fill="{R}"/><circle cx="346" cy="424" r="104" fill="#000"/><circle cx="346" cy="424" r="90" fill="{R}"/><path d="M96 372A70 70 0 0 1 150 322" fill="none" stroke="{W}" stroke-width="20"/><path d="M290 412A62 62 0 0 1 338 366" fill="none" stroke="{W}" stroke-width="18"/>')
S['bell']=wrap(f'<path d="M250 86Q274 86 274 110V122Q372 146 378 262Q382 360 432 410V432H68V410Q118 360 122 262Q128 146 226 122V110Q226 86 250 86Z" fill="{Y}"/><path d="M68 452H432V486H68Z" fill="{Y}"/><path d="M200 504H300Q296 546 250 546Q204 546 200 504Z" fill="{R}"/><path d="M176 180Q160 220 160 290Q160 340 146 380" fill="none" stroke="#000" stroke-width="16"/>')
import math
def star(cx,cy,R1,r1,n=5,rot=-90):
    return 'M'+'L'.join(f'{cx+(R1 if i%2==0 else r1)*math.cos(math.radians(rot+i*180/n)):.1f} {cy+(R1 if i%2==0 else r1)*math.sin(math.radians(rot+i*180/n)):.1f}' for i in range(2*n))+'Z'
S['star']=wrap(f'<path d="{star(250,318,232,98)}" fill="{Y}"/><path d="{star(250,318,168,71)}" fill="#000"/><path d="{star(250,318,140,59)}" fill="{Y}"/>')
fs=''.join(f'<path d="{p}"/>' for p in FS)
S['coin']=wrap(f'<circle cx="250" cy="300" r="206" fill="{Y}"/><circle cx="250" cy="300" r="180" fill="#000"/><circle cx="250" cy="300" r="166" fill="{Y}"/><g transform="translate(108 157) scale(1.56)" fill="#000">{fs}</g>')
S['gem']=wrap(f'<path d="M140 140H360L460 268L250 500L40 268Z" fill="{W}"/><path d="M140 140L176 268L250 500M360 140L324 268L250 500M40 268H460M176 268L250 140L324 268" fill="none" stroke="#000" stroke-width="13" stroke-linejoin="bevel"/>')
S['bolt']=wrap(f'<path d="M310 78L96 340H232L190 522L412 246H272Z" fill="{Y}"/>')
S['fs']=wrap(f'<path d="M70 100H430Q450 100 450 120V482Q450 502 430 502H70Q50 502 50 482V120Q50 100 70 100Z" fill="{R}"/><g transform="translate(50 102) scale(2.2)" fill="{W}">{fs}</g>')
for k,v in S.items(): open(k+'.svg','w').write(v)
open('sheet.html','w').write('<body style="margin:0;background:#141414;display:flex;gap:10px;padding:10px">'+''.join(f'<div style="width:200px;height:240px">{v}</div>' for v in S.values()))
