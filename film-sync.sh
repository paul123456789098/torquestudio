# copies the working sources of the film into the repo (no renders, no geometry)
S=${1:-/home/claude/film}; D=$(dirname "$0")/film; mkdir -p $D/bl $D/c $D/t; cp $S/*.py $D/; cp $S/bl/*.py $D/bl/; cp $S/c/*.c $D/c/; cp $S/t/*.py $S/t/*.mjs $D/t/ 2>/dev/null; true
