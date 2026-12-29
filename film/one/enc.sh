#!/bin/bash
# enc.sh reel p|m crop crf preset : the picture or the map of a reel, as AV1, groups of eight
cd /home/claude/work/one; R=$1; K=$2; IN=${IN:-/home/claude/work/dump/$R.mkv}; S=""
ffmpeg -y -loglevel error -i $IN -vf "${S}crop=$3,scale=out_color_matrix=bt709:out_range=tv:flags=lanczos+accurate_rnd,format=yuv420p" -r 24 -c:v libsvtav1 -preset $5 -crf $4 -g 8 -svtav1-params "tune=0:enable-overlays=0:scd=0:enable-qm=${QM:-0}:lp=1" -color_primaries bt709 -color_trc iec61966-2-1 -colorspace bt709 -color_range tv -movflags +faststart -an ${V:-v}/$R$K.mp4 2>&1 | grep -v Svt
echo "$R$K crf $4 $(stat -c %s ${V:-v}/$R$K.mp4) $(ffprobe -v error -select_streams v -count_packets -show_entries stream=nb_read_packets,width,height,color_transfer -of csv=p=0 ${V:-v}/$R$K.mp4) $(date -u +%T)"
