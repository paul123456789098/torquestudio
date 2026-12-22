#!/bin/bash
# two pages at a time; each opens the old and the new version together
cd /home/claude/w/orch; : > log/ab.txt
run(){ while read -r pg prof st; do [ -z "$pg" ] && continue; for i in $(seq 1 60); do [ "$(memfree)" -ge 2200 ] && break; sleep 3; done; node ab.js "$pg" "$prof" "$st" 2>&1 | grep -v agent-proxy | tail -1 >> log/ab.txt; done; }
cat > /tmp/ab.1 <<'L'
/404.html desk 9000
/404.html phone 9000
/lp/site/causa/ desk 9000
/lp/site/causa/ phone 9000
/lp/site/spille/ desk 25000
/lp/site/spille/ phone 25000
/lp/site/lucky/ desk 20000
/lp/site/lucky/ phone 20000
/lp/site/domain/ desk 20000
/lp/site/domain/ phone 20000
/lp/site/spiko/ desk 25000
/lp/site/spiko/ phone 25000
L
cat > /tmp/ab.2 <<'L'
/sonde/ desk 9000
/sonde/ phone 9000
/umbra.html desk 9000
/umbra.html phone 9000
/lp/site/tx/ desk 20000
/lp/site/tx/ phone 20000
/lp/site/vera/ desk 25000
/lp/site/vera/ phone 25000
/lp/site/boom/ desk 30000
/lp/site/boom/ phone 30000
/lp/site/fspin/ desk 30000
/lp/site/fspin/ phone 30000
L
run < /tmp/ab.1 & run < /tmp/ab.2 & wait; echo ALL DONE >> log/ab.txt
