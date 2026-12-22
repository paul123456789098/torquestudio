#!/usr/bin/env python3
# Решение за владельцем, не включено: линия в логотипе Obra Gris двигается 30 раз в секунду вместо частоты экрана.
# Запуск из корня репозитория:  python3 .github/speed/reports/obra-gris/logo-30.py
# Зачем: линия стоит под общей областью со всеми стёклами страницы. Любой её сдвиг Хром считает поводом пересчитать их все:
# на первом экране стекло во весь экран, в Work и Studio — все карточки с преломлением. При 120 Гц это 120 пересчётов в секунду,
# хотя фон за стёклами меняется 30 раз. С этой правкой линия двигается в тех же кадрах, что и фон, и лишних пересчётов нет.
# Поверх ленты фон не рисуется, там линия идёт как раньше.
P = 'obra-gris.html'
s = open(P, encoding='utf8').read()
def rep(a, b):
    global s
    assert s.count(a) == 1, (s.count(a), a[:80])
    s = s.replace(a, b)
rep("""  var sraf=0, stim=0;
""", """  var sraf=0, stim=0;
  /* линия логотипа двигается в тех же кадрах, что и лист: её отдельные кадры заставляли браузер заново считать все стёкла страницы */
  var scan=document.getAnimations?document.getAnimations().filter(function(a){ return a.animationName==='mkScan'; })[0]:null;
""")
rep("""    if(hidden()) return;          /* лист полностью закрыт кадром — цикл не крутим вовсе */
""", """    if(hidden()){ if(scan&&scan.playState==='paused') scan.play(); return; }          /* лист полностью закрыт кадром — цикл не крутим вовсе */
    if(scan){ if(scan.playState!=='paused') scan.pause(); scan.currentTime=((+scan.currentTime||0)+Math.min(100,now-last))%4200; }
""")
open(P, 'w', encoding='utf8').write(s)
print('ok')
