#!/usr/bin/env python3
"""Draws the AFF3CT curve of the homepage (_includes/aff3ct-curve.svg) from data/aff3ct-fer.json.

Data simulated with AFF3CT v4.7.4-28-gf9a14ad on 2026-12-24, 60 to 1000 frame errors per point:
  aff3ct -C POLAR -K 1024 -N 2048 --enc-type POLAR --enc-fb-gen-method GA --enc-fb-noise 0.794 --chn-type AWGN --mdm-type BPSK
         --chn-implem FAST --qnt-type POW2 -p 8 -s 0.25 --dec-implem FAST
  SC:   --dec-type SC
  List: --dec-type ASCL -L <list> --crc-type 32-GZIP --crc-size 16 --crc-poly 0x1021 (1008 information bits)
"""
import json, math, pathlib

root = pathlib.Path(__file__).resolve().parent.parent
data = json.loads((root / "data/aff3ct-fer.json").read_text())
X0, X1, Y0, Y1 = 38, 410, 10, 226
DB0, DB1, DECADES = 0.5, 3.25, 5
x = lambda db: X0 + (db - DB0) / (DB1 - DB0) * (X1 - X0)
y = lambda fer: Y0 - math.log10(fer) / DECADES * (Y1 - Y0)


def smooth(p):
    """Monotone cubic interpolation (Fritsch-Carlson), as Bezier segments: no overshoot between points."""
    n = len(p)
    d = [(p[i + 1][1] - p[i][1]) / (p[i + 1][0] - p[i][0]) for i in range(n - 1)]
    m = [d[0]] + [0 if d[i - 1] * d[i] <= 0 else 2 * d[i - 1] * d[i] / (d[i - 1] + d[i]) for i in range(1, n - 1)] + [d[-1]]
    path = f"M{p[0][0]:.1f} {p[0][1]:.1f}"
    for i in range(n - 1):
        h = (p[i + 1][0] - p[i][0]) / 3
        path += (f"C{p[i][0] + h:.1f} {p[i][1] + m[i] * h:.1f} {p[i + 1][0] - h:.1f} {p[i + 1][1] - m[i + 1] * h:.1f}"
                 f" {p[i + 1][0]:.1f} {p[i + 1][1]:.1f}")
    return path


out = ['<svg class="fer-curve" viewBox="0 0 420 268" role="img" aria-label="Frame error rate of a polar code against '
       'signal-to-noise ratio, simulated with AFF3CT: errors fall faster as the decoder list grows from 1 to 32">',
       f'<clipPath id="fer-clip"><rect x="{X0}" y="0" width="{X1 - X0 + 8}" height="{Y1}" /></clipPath>', '<g class="fer-grid">']
for k in range(DECADES + 1):
    v = Y0 + k * (Y1 - Y0) / DECADES
    label = "1" if k == 0 else f'10<tspan dy="-4" class="fer-exp">−{k}</tspan>'
    out.append(f'<path d="M{X0} {v:.0f}H{X1}" /><text x="{X0 - 8}" y="{v + 4:.0f}" text-anchor="end">{label}</text>')
for db in (0.5, 1, 1.5, 2, 2.5, 3):
    out.append(f'<text x="{x(db):.0f}" y="{Y1 + 17}" text-anchor="middle">{db:g}</text>')
out.append(f'<text x="{(X0 + X1) / 2:.0f}" y="{Y1 + 36}" text-anchor="middle">Signal-to-noise ratio Eb/N0 (dB)</text></g>')
out.append('<g clip-path="url(#fer-clip)">')
for i, series in enumerate(data):
    points = [(x(a), y(b)) for a, b in series["points"]]
    dots = "".join(f'<circle cx="{a:.1f}" cy="{b:.1f}" r="2.4" />' for a, b in points)
    out.append(f'<g class="fer-{i}"><path d="{smooth(points)}" />{dots}</g>')
out.append('</g><g class="fer-legend"><text x="52" y="123" class="fer-legend-title">Decoder list size</text>')
for i, series in enumerate(data):
    v = 139 + 17 * i
    out.append(f'<g class="fer-{i}"><path d="M52 {v}h20" /><circle cx="62" cy="{v}" r="2.4" /></g>'
               f'<text x="79" y="{v + 4}">{series["name"]}</text>')
out.append("</g></svg>")
(root / "_includes/aff3ct-curve.svg").write_text("\n".join(out) + "\n")
