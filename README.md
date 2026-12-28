# Spiko concept

Страница целиком собирается в один HTML без внешних запросов.

    cd tools && npm install && cd ..
    node tools/build.mjs            # dist/index.html
    node tools/dev.mjs              # http://127.0.0.1:8123, /d/ отдаёт dist

- `src/`: разметка, стили и сцены. `engine.js` рисует каждый предмет в свою цель и кладёт её на страницу, `metal.js` это один материал на весь металл, `env.js` это свет студии, `s_*.js` это разделы сверху вниз.
- `bin/`: готовая геометрия (`.spk`) и карты. `assets/`: картинки. `fonts/`: шрифты и логотип.
- `blender/`: геометрия и запекание, нужен `bpy` под Python 3.13. `make_coins.py`, `make_movement.py --ao`, `make_props.py --ao` кладут сырьё в `build/`, затем:

      node tools/pack.mjs build/coin bin/coin.spk 0.0003
      node tools/pack.mjs build/movement bin/movement.spk 0.0003 rotor
      node tools/pack.mjs build/props bin/props.spk 0.0004 rc,win,porc

- `tools/still.py` снимает с готовой страницы картинку первой монеты: она стоит на экране, пока грузится живая.
- `tools/load.js` открывает собранную страницу из ветки в обычном браузере: удобно смотреть на настоящей видеокарте и мерить кадры.
