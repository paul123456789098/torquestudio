#!/bin/bash
export OPDIR=/home/claude/work/bl OPTEX=/home/claude/work/bl/tex
cd /home/claude/work/film; python3.13 "$@" 2>&1 | grep -iE "error|Trace|line [0-9]|Saved|^>>" | tail -8
