"""Measures any video the way a phone shows it: python check.py out/scene.mp4 [shot seconds, default 1]

dark   : average brightness of the 360 pixel wide picture is very low, the shot may be black on a phone
frozen : almost nothing changes from frame to frame, the shot may look dead (sometimes that is on purpose)
"""
import sys
import cv2
import numpy as np

DARK, STILL = 28, .25           # out of 255; starting values for this example, set your own by looking at your film

v = cv2.VideoCapture(sys.argv[1]); fps = v.get(cv2.CAP_PROP_FPS) or 24; step = float(sys.argv[2]) if len(sys.argv) > 2 else 1.0
light, move, last = [], [], None
while True:
    ok, f = v.read()
    if not ok: break
    g = cv2.cvtColor(cv2.resize(f, (360, round(360 * f.shape[0] / f.shape[1])), interpolation=cv2.INTER_AREA), cv2.COLOR_BGR2GRAY).astype(np.float32)
    light.append(g.mean()); move.append(0 if last is None else np.abs(g - last).mean()); last = g
if not light: raise SystemExit('cannot read this video')
n = max(1, round(fps * step)); print(f'{len(light)} frames, {len(light) / fps:.2f} s\n second  light  movement')
for i in range(0, len(light), n):
    a, b = float(np.mean(light[i:i + n])), float(np.mean(move[max(1, i):i + n] or [0]))
    print(f'{i / fps:7.1f} {a:6.1f} {b:9.2f}  ' + ' '.join(x for x, bad in (('dark', a < DARK), ('frozen', b < STILL)) if bad))
