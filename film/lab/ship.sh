#!/bin/bash
# what changed goes to the Mac in one archive: ship.sh name file...  (paths inside film/; bl/* lands in the root)
n=$1; shift; rm -rf /tmp/ship; mkdir -p /tmp/ship/geo; cd /home/claude/og/film; for f in "$@"; do case $f in bl/*) cp $f /tmp/ship/;; geo/*) cp $f /tmp/ship/geo/;; *) cp $f /tmp/ship/;; esac; done; cd /tmp/ship; [ -d geo ] && rmdir --ignore-fail-on-non-empty geo; tar -cf - . | split -b 24m - /mnt/user-data/outputs/up/${n}_; ls -la /mnt/user-data/outputs/up/${n}_*
