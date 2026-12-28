#!/bin/bash
export OPDIR=/home/claude/work/bl OPTEX=/home/claude/work/bl/tex
python3.13 "$@" 2>&1 | grep -iE "error|Trace|line [0-9]|^>>" | tail -8
