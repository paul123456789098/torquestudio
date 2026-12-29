#!/bin/bash
# the new pictures one by one on this machine. Few samples: the denoiser has clean guides
cd /home/claude/work/film
R(){ n=$1; shift; [ -f /tmp/L_$n.ok ] && return; echo "== $n $(date +%T)" >> /tmp/local.log; python3.13 run.py "$1" > /tmp/L_$n.log 2>&1; grep -q Traceback /tmp/L_$n.log && echo "   $n FAILED" >> /tmp/local.log; touch /tmp/L_$n.ok; echo "   $n done $(date +%T)" >> /tmp/local.log; }
S='"SH":{"dw":2880,"thr":0.03,"bounces":4}'; C='"SH":{"thr":0.03,"bounces":4}'; F='"W":2880,"H":1560,"PLATE":1'; W='"CROP":[0.575,0.965,0.0,0.77]'
R sign "{\"file\":\"sign.py\",\"TAG\":\"c_sign\",$F,\"S\":32,\"FR\":700,$S}"
R sg0 "{\"file\":\"sign.py\",\"TAG\":\"c_sg0\",$F,\"S\":32,\"FR\":0,$W,$C}"
R sgc "{\"file\":\"sign.py\",\"TAG\":\"c_sgc\",\"W\":1920,\"H\":1040,\"S\":10,\"CLIP\":$(cat /tmp/st.json),\"DT\":4.0,$W,\"SH\":{\"thr\":0.06,\"bounces\":3}}"
R cart2 "{\"file\":\"cart2.py\",\"TAG\":\"c_cart2\",$F,\"S\":32,$S}"
R rk0 "{\"file\":\"names.py\",\"TAG\":\"c_rk0\",$F,\"S\":28,\"SLIDE\":0.0,$S}"
R rk1 "{\"file\":\"names.py\",\"TAG\":\"c_rk1\",$F,\"S\":24,\"SLIDE\":1.0,$S}"
R pr1 "{\"file\":\"price2.py\",\"TAG\":\"c_pr1\",$F,\"S\":24,\"SLIDE\":1.0,$S}"
R pr0 "{\"file\":\"price2.py\",\"TAG\":\"c_pr0\",$F,\"S\":20,\"SLIDE\":0.0,$S}"
R bd "{\"file\":\"board2.py\",\"TAG\":\"c_bd\",$F,\"S\":28,\"PHASE\":0.0,$S}"
R bdp "{\"file\":\"board2.py\",\"TAG\":\"c_bdp\",\"W\":2880,\"H\":1560,\"S\":28,\"PHASES\":[1.0],$C}"
R bdh "{\"file\":\"board2.py\",\"TAG\":\"c_bdh\",\"W\":1440,\"H\":780,\"S\":16,\"PHASES\":[0.17,0.33,0.5,0.67,0.83],\"SH\":{\"thr\":0.05,\"bounces\":4}}"
R dk "{\"file\":\"desk2.py\",\"TAG\":\"c_dk\",$F,\"S\":28,$S}"
R paper "{\"file\":\"morning.py\",\"TAG\":\"w6_morn\",\"W\":2880,\"H\":3466,\"S\":40,\"PLATE\":1,\"HEM\":1,\"CROP\":[0.47,0.91,0.37,0.86],\"SH\":{\"dw\":1440,\"thr\":0.02}}"
touch /tmp/local.done
