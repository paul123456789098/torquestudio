#!/bin/bash
# small stand-ins, to build the page while the real pictures are being taken
cd /home/claude/work/film; F='"W":960,"H":520,"PLATE":1'; S='"SH":{"dw":960,"thr":0.04}'
R(){ nice -n 4 python3.13 run.py "$1" > /tmp/P.log 2>&1; echo "$2 $(date +%T) $(grep -c Traceback /tmp/P.log)" >> /tmp/place.log; }
R "{\"file\":\"sign.py\",\"TAG\":\"p_sign\",$F,\"S\":10,\"FR\":700,$S}" sign
R "{\"file\":\"sign.py\",\"TAG\":\"p_sg0\",$F,\"S\":10,\"FR\":0,\"CROP\":[0.66,0.965,0.0,0.77],\"SH\":{\"thr\":0.04}}" sg0
R "{\"file\":\"sign.py\",\"TAG\":\"p_sgc\",\"W\":960,\"H\":520,\"S\":6,\"CLIP\":[32,56,80,104,130,162,198,234,266,298,346,398,450,540],\"DT\":10.0,\"CROP\":[0.66,0.965,0.0,0.77],\"SH\":{\"thr\":0.05}}" sgc
R "{\"file\":\"names.py\",\"TAG\":\"p_rk0\",$F,\"S\":10,\"SLIDE\":0.0,$S}" rk0
R "{\"file\":\"names.py\",\"TAG\":\"p_rk1\",$F,\"S\":10,\"SLIDE\":1.0,$S}" rk1
R "{\"file\":\"price2.py\",\"TAG\":\"p_pr1\",$F,\"S\":10,\"SLIDE\":1.0,$S}" pr1
R "{\"file\":\"price2.py\",\"TAG\":\"p_pr0\",$F,\"S\":10,\"SLIDE\":0.0,$S}" pr0
R "{\"file\":\"board2.py\",\"TAG\":\"p_bd\",$F,\"S\":10,\"PHASE\":0.0,$S}" bd
R "{\"file\":\"board2.py\",\"TAG\":\"p_bdp\",\"W\":960,\"H\":520,\"S\":10,\"PHASES\":[1.0],\"SH\":{\"thr\":0.04}}" bdp
R "{\"file\":\"board2.py\",\"TAG\":\"p_bdh\",\"W\":480,\"H\":260,\"S\":10,\"PHASES\":[0.17,0.33,0.5,0.67,0.83],\"SH\":{\"thr\":0.04}}" bdh
R "{\"file\":\"desk2.py\",\"TAG\":\"p_dk\",$F,\"S\":10,$S}" dk
touch /tmp/place.done
