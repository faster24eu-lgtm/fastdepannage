#!/usr/bin/env python3
"""Service-area map for the Wallonia landing page: ~45 min drive from the base, Wallonia only.

Usage: python3 -I zone_wallonie.py <natural-earth-dir> <out.png>
The 45-minute line is an estimate from typical drive times to surrounding towns.
"""
import json, math, sys
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from shapely.geometry import shape, box, Polygon, Point
from shapely.ops import unary_union

D, OUT = sys.argv[1], sys.argv[2]
import os
MOB = os.environ.get("MOB") == "1"
EXT = (3.25, 4.70, 50.12, 50.82) if MOB else (2.95, 4.95, 49.98, 50.92)
VIEW = box(EXT[0], EXT[2], EXT[1], EXT[3])
M = (3.8886, 50.4519)  # base
LIMIT = 45

# typical drive minutes from the base, no traffic (estimates)
A = [
 ("Mons",3.9523,50.4542,10),("Quaregnon",3.8650,50.4400,8),("Saint-Ghislain",3.8190,50.4490,10),
 ("Boussu",3.7950,50.4340,12),("Frameries",3.8960,50.4070,12),("Dour",3.7780,50.3960,18),
 ("Quiévrain",3.6830,50.4050,20),("Hensies",3.6840,50.4330,18),("Bernissart",3.6450,50.4760,25),
 ("Péruwelz",3.5900,50.5090,30),("Beloeil",3.7340,50.5490,22),("Leuze-en-Hainaut",3.6160,50.6000,30),
 ("Tournai",3.3890,50.6060,35),("Antoing",3.4500,50.5670,35),("Ath",3.7770,50.6290,25),
 ("Lessines",3.8360,50.7110,35),("Enghien",4.0390,50.6950,35),("Silly",3.9240,50.6480,30),
 ("Soignies",4.0710,50.5790,22),("Braine-le-Comte",4.1370,50.6090,25),("Écaussinnes",4.1660,50.5640,28),
 ("Nivelles",4.3260,50.5980,35),("La Louvière",4.1880,50.4800,22),("Binche",4.1650,50.4110,22),
 ("Manage",4.2350,50.5050,25),("Charleroi",4.4440,50.4110,35),("Fontaine-l'Évêque",4.3240,50.4090,30),
 ("Thuin",4.2860,50.3400,35),("Beaumont",4.2380,50.2370,40),("Erquelinnes",4.1100,50.3060,35),
 ("Chimay",4.3170,50.0480,65),("Philippeville",4.5430,50.1960,55),("Fleurus",4.5500,50.4840,40),
 ("Gembloux",4.6910,50.5610,50),("Wavre",4.6110,50.7170,45),("Waterloo",4.3990,50.7150,42),
 ("Bruxelles",4.3517,50.8503,50),("Halle",4.2340,50.7340,40),("Mouscron",3.2160,50.7440,45),
 ("Renaix",3.6000,50.7460,45),("Grammont",3.8820,50.7730,45),("Namur",4.8720,50.4670,55),
 ("Walcourt",4.4330,50.2530,50),("Gerpinnes",4.5250,50.3380,45),("Châtelet",4.5260,50.4040,42),
 ("Comines",3.0080,50.7700,55),("Lille",3.0573,50.6292,55),("Valenciennes",3.5230,50.3570,25),
 ("Maubeuge",3.9730,50.2780,30),("Bavay",3.7940,50.2980,20),("Le Quesnoy",3.6360,50.2480,35),
]
kx = math.cos(math.radians(M[1]))
def polar(lon, lat):
    dx = (lon - M[0]) * kx; dy = lat - M[1]
    return math.atan2(dy, dx), math.hypot(dx, dy)
pts = sorted((lambda b, r: (b, r * LIMIT / m))(*polar(lo, la)) for _, lo, la, m in A)
def interp(b):
    n = len(pts)
    for i in range(n):
        b0, r0 = pts[i]; b1, r1 = pts[(i + 1) % n]
        if i == n - 1: b1 += 2 * math.pi
        bb = b if b >= b0 else b + 2 * math.pi
        if b0 <= bb <= b1:
            return r0 + ((bb - b0) / (b1 - b0) if b1 > b0 else 0) * (r1 - r0)
    return pts[0][1]
steps = [math.radians(a) for a in range(-180, 180, 2)]
R = [interp(b) for b in steps]
for _ in range(4):
    R = [(R[i-2] + 2*R[i-1] + 3*R[i] + 2*R[(i+1) % len(R)] + R[(i+2) % len(R)]) / 9 for i in range(len(R))]
iso = Polygon([(M[0] + r * math.cos(b) / kx, M[1] + r * math.sin(b)) for b, r in zip(steps, R)])

def load(name):
    return json.load(open(f"{D}/{name}.geojson", encoding="utf-8"))["features"]
wal = unary_union([shape(f["geometry"]) for f in load("ne_10m_admin_1_states_provinces")
                   if f["properties"].get("adm0_a3") == "BEL" and f["properties"].get("region") == "Walloon"])
zone = iso.intersection(wal)

fig, ax = plt.subplots(figsize=(6.5, 5.6) if MOB else (12, 7.6), dpi=110)
ax.set_facecolor("#dfe7ec")
def draw(geom, **kw):
    if geom.is_empty: return
    for g in getattr(geom, "geoms", [geom]):
        if g.geom_type == "Polygon": ax.fill(*g.exterior.xy, **kw)
        elif g.geom_type == "LineString": ax.plot(*g.xy, **kw)
        else: draw(g, **kw)
for f in load("ne_10m_admin_0_countries"):
    g = shape(f["geometry"]).intersection(VIEW)
    draw(g, color="#f4f3ee" if f["properties"]["ADMIN"] == "Belgium" else "#e6e5df", zorder=1)
for f in load("ne_10m_urban_areas"):
    g = shape(f["geometry"])
    if g.intersects(VIEW): draw(g.intersection(VIEW), color="#dcd9cf", zorder=2)
for f in load("ne_10m_roads"):
    p = f["properties"]
    if p.get("type") != "Major Highway": continue
    g = shape(f["geometry"])
    if g.intersects(VIEW): draw(g.intersection(VIEW), color="#b9b6ad", lw=1.3, zorder=3)
for f in load("ne_10m_admin_0_countries"):
    g = shape(f["geometry"])
    if g.intersects(VIEW): draw(g.boundary.intersection(VIEW), color="#8a877f", lw=1.1, zorder=4)
for g in getattr(zone, "geoms", [zone]):
    if g.area < 0.001: continue
    ax.fill(*g.exterior.xy, color="#5fd13a", alpha=0.28, zorder=5)
    ax.plot(*g.exterior.xy, color="#2f9e10", lw=3, zorder=6)
label = ["Mons","Dour","Tournai","Ath","Lessines","Enghien","Soignies",
         "Nivelles","La Louvière","Binche","Charleroi","Thuin","Beaumont","Péruwelz",
         "Fleurus","Waterloo","Mouscron"]
MOBL = {"Mons","Tournai","Ath","Soignies","La Louvière","Charleroi","Binche","Nivelles","Péruwelz","Beaumont","Enghien"}
for n, lo, la, m in A:
    if MOB and n not in MOBL: continue
    if n not in label or not zone.buffer(0.01).contains(Point(lo, la)): continue
    ax.plot(lo, la, "o", ms=6 if MOB else 5, color="#0b0c0b", zorder=8)
    ax.text(lo + 0.02, la + 0.01, n, fontsize=13 if MOB else 10, weight="bold", color="#111", zorder=9,
            bbox=dict(boxstyle="round,pad=0.15", fc="white", ec="none", alpha=0.8))
ax.plot(*M, marker="*", ms=22, color="#5fd13a", mec="#0b0c0b", mew=1.5, zorder=10)
for nm, x, y in ([("FRANCE", 3.32, 50.2)] if MOB else [("FRANCE", 3.25, 50.15), ("BRUXELLES", 4.25, 50.86), ("FLANDRE", 3.45, 50.86)]):
    ax.text(x, y, nm, fontsize=12, color="#8a877f", weight="bold", zorder=4)
ax.set_xlim(EXT[0], EXT[1]); ax.set_ylim(EXT[2], EXT[3]); ax.set_aspect(1 / kx)
ax.set_xticks([]); ax.set_yticks([])
for s in ax.spines.values(): s.set_visible(False)
plt.tight_layout(pad=0)
plt.savefig(OUT, dpi=110, bbox_inches="tight", pad_inches=0)
km = math.sqrt(zone.area * 111.32**2 * kx / math.pi); print("saved", OUT, "equiv radius km", round(km))
