#!/bin/bash
# sources, packed pictures and the build of the film into the branch re/spille (never main)
set -e
R=/home/claude/torquestudio/re/spille; mkdir -p $R/film $R/build; cd /home/claude/work/film
rm -rf $R/film/src $R/film/bl; cp -r src bl $R/film/; rm -rf $R/film/bl/__pycache__ $R/film/bl/todo_test.json
cp *.py *.sh index.src.html sections.html $R/film/; mkdir -p $R/film/gen; cp gen/*.svg gen/*.json $R/film/gen/
if [ "$2" = all ]; then rm -rf $R/film/pk $R/film/tex; cp -r pk $R/film/; rm -f $R/film/pk/OLDLENS; cp -r tex $R/film/; rm -f $R/film/tex/*.npy; fi
cp dist/spillehallen.html $R/build/index.html
cd /home/claude/torquestudio; [ "$(git branch --show-current)" = re/spille ]; git add re/spille; git commit -q -m "${1:-spille: film}"; git push -q origin re/spille 2>&1 | grep -v -i proxy || true; git log -1 --format='%H %s'
