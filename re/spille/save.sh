# copies the sources and the build into the branch re/spille (never main)
set -e
R=/home/claude/torquestudio/re/spille; mkdir -p $R/build $R/out
cd /home/claude/work/sp
rm -rf $R/src $R/bl $R/gen $R/fonts $R/snd $R/tex
tar cf - --exclude __pycache__ --exclude 'test_*' --exclude 'gen/w' --exclude 'gen/app*.js' --exclude 'gen/env_*' src bl fonts snd gen tex | tar xf - -C $R
cp out/*_ao.png out/*_wall.png $R/out/
cp env_day.png env_night.png env_day_night.json index.src.html sections.html logo_src.svg package.json *.py *.mjs b.sh save.sh $R/
[ -f dist/spillehallen.html ] && cp dist/spillehallen.html $R/build/index.html
cd /home/claude/torquestudio; [ "$(git branch --show-current)" = re/spille ]; git add re/spille; git commit -q -m "${1:-spille: sources and build}"; git push -q origin re/spille 2>&1 | grep -v -i proxy || true; git log -1 --format='%H %s'; du -sh re/spille
