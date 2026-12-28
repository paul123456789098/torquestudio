#!/bin/bash
# pack every set whose render is newer than its picture
cd /home/claude/work/film; C=/root/claude-blend/out/re_spille/film; G=/mnt/user-data/uploads/claude-blend/out/re_spille/film
nw(){ for d in $G $C $C/px; do [ -e $d/$1 ] && { echo $d/$1; return; }; done; }
L=""; while read n f p; do s=$(nw $f); [ -n "$s" ] && [ "$s" -nt pk/$p ] && L="$L $n"; done <<T
hall hall.exr hall.avif
mach mach.exr mach.avif
mach_b mach_b.exr mach_b.avif
torch_f torch_f_full.exr torch_f.avif
torch_a torch_a_amb.exr torch_a.avif
drums_w drums_w.exr drums_w.avif
drums_b drums_b.exr drums_b.avif
plates plates/bg.exr plbg.avif
bulbs bulbs.exr bulbs.avif
count_w count_w.exr count_w.avif
count_b count_b.exr count_b.avif
paper_w paper_w.exr paper_w.avif
paper_b paper_b.exr paper_b.avif
paper_h paper_h.exr paper_h.avif
mirror mirror.exr mirror.avif
table_sky table_sky_sky.exr table_sky.avif
table_lamp table_lamp_lamp.exr table_lamp.avif
table_scr table_scr_scr.exr table_scr.avif
pano pano.exr pano.avif
knob knob/5.exr knob_5.avif
torch torch/27.exr torch_27.avif
sun sun/59.exr sun_59.avif
hall_v hall_v.exr hall_v.avif
mach_v mach_v.exr mach_v.avif
mach_v_b mach_v_b.exr mach_v_b.avif
torch_v_f torch_v_f_full.exr torch_v_f.avif
torch_v_a torch_v_a_amb.exr torch_v_a.avif
torch_v torch_v/27.exr torch_v_27.avif
drums_v_w drums_v_w.exr drums_v_w.avif
drums_v_b drums_v_b.exr drums_v_b.avif
mirror_v mirror_v.exr mirror_v.avif
count_v_w count_v_w.exr count_v_w.avif
count_v_b count_v_b.exr count_v_b.avif
knob_v knob_v/5.exr knob_v_5.avif
T
echo "to pack:$L"; [ -n "$L" ] && nice -n 3 python3 pack_film.py $L | grep -v "_[0-9]* (\|_[0-9]*_a (" ; du -sh pk | cut -f1
