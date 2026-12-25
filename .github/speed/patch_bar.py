#!/usr/bin/env python3
"""The "concept by Torque" strip on Umbra, Obskura, Undergrove and Obra Gris (25.12.2026). Run once from the repo root.
It was the only live glass of these pages, always in view, under a fill of 90%. One live backdrop filter in the window makes Chrome on a Mac put the whole window
together by itself for every frame (see patch_light.py). The fill is 96% now, as on Lamplight, and there is no filter."""
import os, sys
ROOT = os.path.realpath(sys.argv[1] if len(sys.argv) > 1 else os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
A = 'background:rgba(10,8,6,.9);-webkit-backdrop-filter:blur(12px);backdrop-filter:blur(12px);'
for f in ['umbra.html', 'obskura.html', 'undergrove.html', 'obra-gris.html']:
    p = os.path.join(ROOT, f)
    s = open(p, encoding='utf-8', newline='').read()
    assert s.count(A) == 1, f
    open(p, 'w', encoding='utf-8', newline='').write(s.replace(A, 'background:rgba(10,8,6,.96);'))
    print(f)
