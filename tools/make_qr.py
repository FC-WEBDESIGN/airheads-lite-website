#!/usr/bin/env python3
"""Draws the branded Airheads Lite QR code, pointing to https://lite.airheads.app/get.
Highest error correction (H), so the helmet in the middle does not stop it scanning.
Usage: python3 tools/make_qr.py OUTPUT_FOLDER [URL]   (needs segno; URL defaults to the /get link)"""
import pathlib, re, sys
import segno
URL = sys.argv[2] if len(sys.argv) > 2 else 'https://lite.airheads.app/get'
NAVY, WHITE = '#0C1926', '#FFFFFF'
ROOT = pathlib.Path(__file__).resolve().parent.parent
out = pathlib.Path(sys.argv[1] if len(sys.argv) > 1 else '.')
out.mkdir(parents=True, exist_ok=True)

qr = segno.make(URL, error='h', boost_error=False)
m = [list(r) for r in qr.matrix]
n = len(m)
Q = 4                      # quiet zone, in modules
size = n + 2 * Q
hole = 9 if n >= 33 else 7  # centre square cleared for the helmet, in modules
h0 = (n - hole) // 2

def finder(r, c):
    return (r < 7 and c < 7) or (r < 7 and c >= n - 7) or (r >= n - 7 and c < 7)

rects = []
for r in range(n):
    for c in range(n):
        if not m[r][c] or finder(r, c):
            continue
        if h0 <= r < h0 + hole and h0 <= c < h0 + hole:
            continue
        rects.append(f'M{c+Q} {r+Q}h1v1h-1z')
eyes = ''
for (r, c) in [(0, 0), (0, n - 7), (n - 7, 0)]:
    x, y = c + Q, r + Q
    eyes += (f'<path fill="{NAVY}" fill-rule="evenodd" d="M{x} {y}h7v7h-7zM{x+1} {y+1}v5h5v-5z"/>'
             f'<rect x="{x+2}" y="{y+2}" width="3" height="3" fill="{NAVY}"/>')

# Helmet: the white helmet artwork on a navy tile
helm = (ROOT / 'public/assets/airheads-helmet-white.svg').read_text()
vb = re.search(r'viewBox="([^"]+)"', helm).group(1)
inner = helm[helm.index('>', helm.index('<svg')) + 1: helm.rindex('</svg>')]
tile = hole - 1
tx = ty = Q + h0 + 0.5
pad = 1.05
aw, ah = 116.5, 109.75
hw = tile - 2 * pad
hh = hw * ah / aw
hy = ty + (tile - hh) / 2
centre = (f'<rect x="{tx}" y="{ty}" width="{tile}" height="{tile}" fill="{NAVY}"/>'
          f'<svg x="{tx+pad}" y="{hy}" width="{hw}" height="{hh}" viewBox="{vb}">{inner}</svg>')
svg = (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {size} {size}" shape-rendering="crispEdges">'
       f'<title>QR code: {URL}</title><rect width="{size}" height="{size}" fill="{WHITE}"/>'
       f'<path fill="{NAVY}" d="{"".join(rects)}"/>{eyes}'
       f'<g shape-rendering="geometricPrecision">{centre}</g></svg>')
(out / 'airheads-lite-qr.svg').write_text(svg)
print(f'{URL}: version {qr.version}, error {qr.error}, {n} modules, centre {hole}x{hole}')
