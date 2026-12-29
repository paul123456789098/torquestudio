set -e
R=/home/claude/torquestudio/re-clover; cd /home/claude/torquestudio; git checkout -q re/clover
if [ -d $R/bake ]; then mkdir -p $R/webgl; for d in bake blender pk site tools; do [ -d $R/$d ] && [ ! -d $R/webgl/$d ] && git mv $R/$d $R/webgl/$d; done; [ -f $R/webgl/README.md ] || git mv $R/README.md $R/webgl/README.md; fi
copy(){ mkdir -p "$2"; find "$2" -mindepth 1 -maxdepth 1 ! -name .keep -exec rm -r {} +; (cd "$1" && tar cf - "${@:3}" .) | (cd "$2" && tar xf -); }
copy /home/claude/film $R/film --exclude=./data --exclude=./fin --exclude=__pycache__ --exclude='*.exr' --exclude=./t1.py --exclude=./t2.py --exclude=./t4.py --exclude='./t6*.py' --exclude=./t7.py --exclude=./t8.py --exclude=./wall.py --exclude='./var*.sh' --exclude='./prox*.sh' --exclude=./mock.py
copy /home/claude/w2/site $R/site --exclude=./node_modules --exclude=./fonts --exclude=./media --exclude=./index.html --exclude=./src/meta.gen.js
copy /home/claude/w2/tools $R/tools --exclude=__pycache__
copy /home/claude/w2/media $R/media
cp /home/claude/w2/doc/README.md $R/README.md; cp /home/claude/w2/doc/IDEA.md /home/claude/torquestudio/IDEA.md
grep -rniE "pavlo|/Users/|higgsfield|secret|password" $R/film $R/site $R/tools $R/README.md IDEA.md | grep -v "Binary" | cut -c1-160 | head -5 || true
du -sh $R/film $R/site $R/media $R/tools
