#!/usr/bin/env python3
# Не включено: выигрыш видно только на настоящей видеокарте. Стекло первого экрана Obra Gris без backdrop-filter.
# Запуск из корня репозитория:  python3 .github/speed/reports/obra-gris/hero-glass-copy.py
# Зачем: за рамкой первого экрана только фоновый лист, он меняется 30 раз в секунду. Но в логотипе всегда едет линия, она внутри рамки,
# и Хром пересчитывает размытие во весь экран на каждом обновлении экрана. Здесь лист рисуется второй раз, с тем же фильтром
# и обрезкой по той же рамке: размытие считается, только когда меняется лист.
# Картинка: при 1x разница до 2 из 255; при 2x на 0,01% точек у самого края рамки до 19 (линия, выходящая за край).
# Если включить logo-30.py, эта правка не нужна.
P = 'obra-gris.html'
s = open(P, encoding='utf8').read()
def rep(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a[:90])
    s=s.replace(a,b)
grad="radial-gradient(130% 100% at 76% 4%,#151a20 0%,#0d1013 38%,#08090a 78%)"
assert s.count(grad)==1
rep(""".field canvas{position:absolute;inset:0;width:100%;height:100%}
""",""".field canvas{position:absolute;inset:0;width:100%;height:100%}
/* стекло первого экрана. За ним только лист, поэтому лист рисуется второй раз с тем же фильтром и обрезается по той же рамке.
   backdrop-filter здесь пересчитывался на каждом обновлении экрана: в логотипе всегда едет линия, а она внутри рамки */
.hgview{display:none;position:absolute;inset:0;background:"""+grad+""";filter:blur(4px) saturate(1.06) brightness(.88)}
""")
rep("""<div class="field" aria-hidden="true"><canvas id="sheet"></canvas></div>""","""<div class="field" aria-hidden="true"><canvas id="sheet"></canvas><div class="hgview" id="hgView"><canvas></canvas></div></div>""")
rep("""  -webkit-backdrop-filter:blur(4px) saturate(1.06) brightness(.88);
  backdrop-filter:blur(4px) saturate(1.06) brightness(.88);
  background:rgba(226,233,240,.012)}""","""  background:rgba(226,233,240,.012)}""")
# the copy follows the sheet
rep("""  function size(){ W=innerWidth; H=innerHeight; cv.width=W*DPR; cv.height=H*DPR; ctx.setTransform(DPR,0,0,DPR,0,0); }
  size(); addEventListener('resize',size,{passive:true});
""","""  var view=document.getElementById('hgView'), copy=view.firstChild, cctx=copy.getContext('2d');       /* тот же лист под стеклом первого экрана */
  function size(){ W=innerWidth; H=innerHeight; cv.width=W*DPR; cv.height=H*DPR; ctx.setTransform(DPR,0,0,DPR,0,0); copy.width=0; }
  size(); addEventListener('resize',size,{passive:true});
""")
rep("""    if(now-lastSpawn>1100 && lines.length<MAX)""","""    if(view.style.display==='block'){ if(copy.width!==cv.width){ copy.width=cv.width; copy.height=cv.height; }
      cctx.clearRect(0,0,copy.width,copy.height); cctx.drawImage(cv,0,0); }

    if(now-lastSpawn>1100 && lines.length<MAX)""")
# geometry comes from the hero panel
a=s.index("      if(hg){ hg.style.height=H+'px';"); b=s.index("    /* первый экран живёт внутри рамки")
s=s[:a]+"""      if(hg){ hg.style.height=H+'px'; hg.style.borderRadius=R+'px'; hg.style.opacity=fade.toFixed(3); }
      if(vw){ var on=fade>=0.0005&&innerWidth>880, vc=on?'inset('+ht.toFixed(1)+'px 14px '+(innerHeight-ht-H).toFixed(1)+'px 14px round '+R+'px)':'';
        if(on!==vOn){ vOn=on; vw.style.display=on?'block':''; } if(on){ if(vc!==vClip){ vClip=vc; vw.style.clipPath=vc; } vw.style.opacity=fade.toFixed(3); } }
    }

"""+s[b:]
rep("lastClip='', rq=0, lastGp=-1, lastGl='';","lastClip='', rq=0, lastGp=-1, vw=document.getElementById('hgView'), vOn=false, vClip='';")
rep("    var hr=hero?hero.getBoundingClientRect():null;\n","    var hr=hero?hero.getBoundingClientRect():null, ht=hg?hg.getBoundingClientRect().top:navTop;\n")
open(P, 'w', encoding='utf8').write(s)
print('ok')
