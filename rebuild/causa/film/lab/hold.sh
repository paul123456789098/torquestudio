#!/bin/bash
# waits for the frame that is being counted here, then keeps the others back: hold.sh [free]
[ "$1" = free ] && { rm -f /tmp/hold; exit; }; touch /tmp/hold; while pgrep -f "run.py [sp]_" >/dev/null; do sleep 2; done
