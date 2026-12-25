"""Alle Schritte aller Knoten als PNG zur Kontrolle: python3 bogen.py ausgabe.png [von bis]"""
import sys
import knoten, vorschau
from gen_knoten import plan
L = []
v, b = (int(sys.argv[2]), int(sys.argv[3])) if len(sys.argv) > 3 else (0, 99)
for k in knoten.K[v:b]:
    for s in plan(k):
        L.append((s['bild'], s['bis'], s['neu']))
vorschau.tafel(L, sys.argv[1], 6, 330, 220)
