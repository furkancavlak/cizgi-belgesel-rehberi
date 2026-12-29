"""Draws three stand-in layers so the example runs without any image model.

In a real film an image model paints these three pictures and you replace the files:
  layers/city.png       the farthest layer, only the view outside the window
  layers/room.png       the empty room, nobody in it
  layers/character.png  only the character, flat green background, eyes white and without pupils
"""
from pathlib import Path
import random
from PIL import Image, ImageDraw, ImageFilter

OUT = Path(__file__).resolve().parent / 'layers'
S = 2                       # everything is drawn twice as large and scaled down, so edges are smooth
INK = (24, 20, 26)


def canvas(w, h, colour):
    im = Image.new('RGB', (w * S, h * S), colour)
    return im, ImageDraw.Draw(im)


def pts(*p):
    return [(x * S, y * S) for x, y in p]


def limb(d, points, width, colour, outline=7):
    for w, c in ((width + 2 * outline, INK), (width, colour)):
        p = pts(*points)
        d.line(p, fill=c, width=w * S, joint='curve')
        for x, y in p:
            d.ellipse([x - w * S / 2, y - w * S / 2, x + w * S / 2, y + w * S / 2], fill=c)


def shape(d, points, colour, outline=7):
    p = pts(*points)
    d.polygon(p, fill=colour)
    d.line(p + p[:2], fill=INK, width=outline * S, joint='curve')


def oval(d, cx, cy, rx, ry, colour, outline=6):
    d.ellipse([(cx - rx) * S, (cy - ry) * S, (cx + rx) * S, (cy + ry) * S], fill=colour, outline=INK, width=outline * S)


def save(im, name):
    im.resize((im.width // S, im.height // S), Image.LANCZOS).save(OUT / name)


def city():
    im, d = canvas(1600, 900, (14, 34, 48))
    for y in range(900 * S):
        k = y / (900 * S)
        d.line([(0, y), (1600 * S, y)], fill=(int(12 + 26 * k), int(30 + 50 * k), int(46 + 52 * k)))
    oval(d, 640, 210, 46, 46, (236, 232, 206), 0)
    rnd = random.Random(4)
    for base, tone in ((420, (22, 50, 62)), (500, (12, 28, 38))):
        x = 0
        while x < 1600:
            w, top = rnd.randint(60, 130), base + rnd.randint(-110, 60)
            d.rectangle([x * S, top * S, (x + w) * S, 900 * S], fill=tone)
            for wy in range(top + 14, 760, 24):
                for wx in range(x + 10, x + w - 14, 20):
                    if rnd.random() < .22:
                        d.rectangle([wx * S, wy * S, (wx + 8) * S, (wy + 11) * S], fill=(232, 178, 92))
            x += w + rnd.randint(0, 8)
    save(im, 'city.png')


def room():
    im, d = canvas(1600, 900, (70, 84, 88))
    for x in range(0, 1600, 80):
        d.line(pts((x, 0), (x, 640)), fill=(64, 77, 81), width=3 * S)
    d.rectangle([250 * S, 90 * S, 850 * S, 560 * S], fill=(38, 30, 26))          # window frame, the hole is cut later
    d.rectangle([276 * S, 116 * S, 824 * S, 534 * S], fill=(30, 60, 74))
    d.rectangle([230 * S, 552 * S, 870 * S, 580 * S], fill=(58, 44, 34))
    for i, h in enumerate((150, 176, 160, 184, 140, 168)):                         # books on a shelf
        c = [(128, 62, 48), (52, 92, 90), (166, 124, 62), (88, 66, 96), (60, 100, 74), (140, 90, 60)][i]
        d.rectangle([(1150 + i * 38) * S, (440 - h) * S, (1182 + i * 38) * S, 440 * S], fill=c, outline=INK, width=4 * S)
    d.rectangle([1120 * S, 440 * S, 1420 * S, 460 * S], fill=(72, 52, 38))
    d.rectangle([0, 640 * S, 1600 * S, 900 * S], fill=(112, 76, 50))              # the desk, also a nearer layer
    d.rectangle([0, 640 * S, 1600 * S, 652 * S], fill=(150, 104, 68))
    for y in (700, 762, 836):
        d.line(pts((0, y), (1600, y + 6)), fill=(102, 68, 44), width=4 * S)
    shape(d, [(640, 716), (930, 716), (972, 860), (600, 860)], (238, 230, 208), 5)  # blank paper
    limb(d, [(1000, 0), (1000, 120)], 5, (60, 58, 60), 4)                           # hanging lamp, stays in one depth
    shape(d, [(928, 232), (1072, 232), (1034, 118), (966, 118)], (246, 196, 104), 6)
    save(im, 'room.png')


def character():
    fur, light, knit = (222, 138, 66), (246, 214, 170), (54, 112, 116)
    im, d = canvas(900, 820, (0, 255, 0))
    shape(d, [(300, 640), (322, 470), (380, 408), (520, 408), (578, 470), (600, 640)], knit)
    for x in (360, 420, 480, 540):
        d.line(pts((x, 470), (x, 634)), fill=(46, 98, 102), width=4 * S)
    limb(d, [(334, 500), (262, 600), (330, 668)], 62, knit)                         # resting arm
    oval(d, 352, 676, 44, 32, fur)
    limb(d, [(566, 500), (706, 640), (596, 700)], 62, knit)                         # writing arm
    limb(d, [(592, 654), (514, 780)], 13, (34, 36, 44), 5)                          # pen: long barrel
    shape(d, [(520, 768), (504, 760), (497, 800)], (226, 190, 96), 4)                # pen: nib, tip at 497,800
    oval(d, 566, 706, 50, 38, fur)
    for x in (548, 570):
        d.arc([(x - 12) * S, 700 * S, (x + 12) * S, 738 * S], 10, 100, fill=INK, width=4 * S)
    shape(d, [(268, 210), (290, 60), (392, 134)], fur)
    shape(d, [(632, 210), (610, 60), (508, 134)], fur)
    shape(d, [(290, 168), (303, 96), (350, 134)], light, 0)
    shape(d, [(610, 168), (597, 96), (550, 134)], light, 0)
    d.rounded_rectangle([262 * S, 122 * S, 638 * S, 410 * S], 130 * S, fill=fur, outline=INK, width=8 * S)
    for x in (420, 450, 480):
        d.line(pts((x, 134), (x, 172)), fill=(176, 94, 40), width=11 * S)
    oval(d, 450, 350, 84, 48, light, 0)
    for s in (-1, 1):
        for y in (334, 356):
            d.line(pts((450 + s * 100, y), (450 + s * 216, y + (y - 345) * 1.4)), fill=INK, width=4 * S)
    shape(d, [(432, 318), (468, 318), (450, 338)], (150, 62, 62), 4)
    oval(d, 376, 256, 50, 54, (255, 255, 255))                                       # eyes stay empty, animate.py fills them
    oval(d, 524, 256, 50, 54, (255, 255, 255))
    save(im, 'character.png')


if __name__ == '__main__':
    OUT.mkdir(exist_ok=True)
    city(); room(); character()
    print('layers ->', OUT)
