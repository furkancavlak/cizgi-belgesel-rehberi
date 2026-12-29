"""Moves three still pictures like a paper puppet theatre. No video model, no graphics card.

  python make_layers.py            once, draws stand-in pictures (or put your own into layers/)
  python animate.py                out/scene.mp4
  python animate.py --frame 2.9    one still, to check a moment before the full render
  python animate.py --rubber       the mistake from the video: hand and pen bend like rubber
"""
import argparse, json, math, shutil, subprocess
from pathlib import Path
import cv2
import numpy as np

HERE = Path(__file__).resolve().parent
cv2.setNumThreads(1)


# ---------------------------------------------------------------- time

def ease(x):
    x = min(1.0, max(0.0, x))
    return x * x * (3 - 2 * x)


def keys(t, *k):
    """keys(t, (0, 1), (2, 5)): value between ordered points, always a soft start and a soft stop."""
    if t <= k[0][0]: return k[0][1]
    for (a, va), (b, vb) in zip(k, k[1:]):
        if t < b: return va + (vb - va) * ease((t - a) / (b - a))
    return k[-1][1]


# ---------------------------------------------------------------- pictures

def load(path):
    if not path.exists(): raise SystemExit(f'missing picture: {path}  (run make_layers.py first)')
    im = cv2.imdecode(np.fromfile(str(path), np.uint8), cv2.IMREAD_COLOR)
    if im is None: raise SystemExit(f'cannot read picture: {path}')
    return im.astype(np.float32) / 255


def key_green(im):
    """Green background -> alpha. Green light left on the edges is pulled down to the other two colours."""
    b, g, r = cv2.split(im)
    other = np.maximum(b, r)
    alpha = 1 - np.clip((g - other - .08) / .45, 0, 1)
    return np.dstack([b, np.minimum(g, other * 1.02 + .02) * (alpha < .999) + g * (alpha >= .999), r]), alpha


def polygon(shape, points, soft=0):
    m = np.zeros(shape[:2], np.float32)
    cv2.fillPoly(m, [np.array(points, np.int32)], 1.0, cv2.LINE_AA)
    return cv2.GaussianBlur(m, (0, 0), soft) if soft else m


# ---------------------------------------------------------------- character

class Character:
    def __init__(self, cfg, layer, rubber):
        self.c, self.rubber = cfg, rubber
        self.rgb, self.alpha = key_green(load(layer))
        h, w = self.alpha.shape
        self.gx, self.gy = np.meshgrid(np.arange(w, dtype=np.float32), np.arange(h, dtype=np.float32))
        self.head = polygon((h, w), cfg['head']['polygon'], cfg['head']['soft'])
        k = cfg['hand']; ex, ey = k['elbow']; wx, wy = k['wrist']
        if rubber:      # every point slides by its own amount: the pen bends
            fx, fy = k['fist']
            self.hand = np.exp(-((self.gx - fx) ** 2 + (self.gy - fy) ** 2) / (2 * 40 ** 2))
        else:           # hand and pen are one hard piece, only the forearm between elbow and wrist bends
            along = np.clip(((self.gx - ex) * (wx - ex) + (self.gy - ey) * (wy - ey)) / ((wx - ex) ** 2 + (wy - ey) ** 2), 0, 1)
            self.hand = along * along * (3 - 2 * along) * np.clip(polygon((h, w), k['polygon'], k['soft']) * 1.6, 0, 1)

    def nib(self, shift):
        """Where the pen really touches, so that the ink always starts at the tip."""
        x, y = self.c['hand']['nib']; w = float(self.hand[min(y, self.hand.shape[0] - 1), x]) if self.rubber else 1.0
        return x + shift[0] * w, y + shift[1] * w

    def face(self, look, lid, brow, mouth, pupil):
        im = self.rgb.copy()
        for i, (cx, cy, rx, ry) in enumerate(self.c['eyes']):
            x0, x1, y0, y1 = cx - rx - 2, cx + rx + 3, cy - ry - 2, cy + ry + 3
            part = im[y0:y1, x0:x1]; gx, gy = self.gx[y0:y1, x0:x1], self.gy[y0:y1, x0:x1]
            eye = np.clip((1 - np.sqrt(((gx - cx) / rx) ** 2 + ((gy - cy) / ry) ** 2)) * rx / 1.5, 0, 1)
            px, py, r = cx + look[0] * rx * .5, cy + look[1] * ry * .45, self.c['pupil'] * pupil
            dot = np.clip(r - np.hypot(gx - px, gy - py) + .5, 0, 1) * eye
            part[:] = part * (1 - dot[..., None]) + np.array([.10, .07, .08], np.float32) * dot[..., None]
            glint = np.clip(r * .3 - np.hypot(gx - px + r * .35, gy - py + r * .4) + .5, 0, 1) * eye
            part[:] = part * (1 - glint[..., None]) + glint[..., None]
            if lid > .01:       # the lid takes its colour from the skin right above the eye, never one flat colour
                edge = y0 + lid * (y1 - y0) + 6 * lid * (1 - ((gx - cx) / rx) ** 2)
                cover = np.clip(edge - gy + .5, 0, 1) * eye
                skin = np.repeat(im[cy - ry - 16:cy - ry - 15, x0:x1], part.shape[0], axis=0)
                part[:] = part * (1 - cover[..., None]) + skin * cover[..., None]
                line = np.clip(2.6 - np.abs(edge - gy), 0, 1) * eye
                part[:] = part * (1 - line[..., None]) + np.array([.10, .08, .09], np.float32) * line[..., None]
            tilt = (-1 if i == 0 else 1) * brow[1]
            y = cy - ry - 20 - brow[0]
            cv2.line(im, (int(cx - rx * .8), int(y + tilt)), (int(cx + rx * .8), int(y - tilt)), (.10, .08, .09), 13, cv2.LINE_AA)
        mx, my = self.c['mouth']
        cv2.ellipse(im, (mx, my), (17, int(2 + 15 * mouth)), 0, 0, 360, (.20, .12, .34), -1, cv2.LINE_AA)
        cv2.ellipse(im, (mx, my), (17, int(2 + 15 * mouth)), 0, 0, 360, (.10, .08, .09), 4, cv2.LINE_AA)
        return im

    def draw(self, t, look=(0, 0), lid=0, brow=(0, 0), mouth=0, pupil=1, head=0, shift=(0, 0)):
        im = self.face(look, lid, brow, mouth, pupil)
        x, y = self.gx.copy(), self.gy.copy()
        w = self.hand
        for _ in range(2):      # look the weight up where the piece came from, so a hard piece stays hard
            w = cv2.remap(self.hand, self.gx - w * shift[0], self.gy - w * shift[1], cv2.INTER_LINEAR)
        x -= w * shift[0]; y -= w * shift[1]
        a = -math.radians(head) * self.head; px, py = self.c['head']['pivot']; dx, dy = x - px, y - py
        x, y = px + dx * np.cos(a) - dy * np.sin(a), py + dx * np.sin(a) + dy * np.cos(a)
        y += 2.6 * math.sin(t * 2 * math.pi / 3.2) * self.head      # breath
        m = (x.astype(np.float32), y.astype(np.float32), cv2.INTER_LINEAR)
        return cv2.remap(im, *m, borderMode=cv2.BORDER_REPLICATE), cv2.remap(self.alpha, *m)


# ---------------------------------------------------------------- scene

class Scene:
    def __init__(self, cfg, rubber=False):
        self.c = cfg; L = cfg['layers']
        self.far, self.room = load(HERE / L['far']), load(HERE / L['room'])
        self.who = Character(cfg['character'], HERE / L['character'], rubber)
        self.window, self.desk = polygon(self.room.shape, cfg['window'], 1), polygon(self.room.shape, cfg['desk'])
        self.word = {w['word']: w for w in cfg['words']}
        W, H = cfg['size']; y, x = np.mgrid[0:H, 0:W].astype(np.float32); self.sx, self.sy = x, y
        self.vignette = 1 - .42 * np.clip(np.hypot((x - W / 2) / W, (y - H / 2) / H) * 1.5 - .25, 0, 1)

    def view(self, t, depth):
        """Camera matrix of one layer. Near layers move more than far ones: that difference is the depth."""
        c = self.c['camera']; W, H = self.c['size']; k = ease(t / self.c['duration'])
        (ax, ay, aw), (bx, by, bw) = c['from'], c['to']
        cx, cy = ax + (bx - ax) * k * depth, ay + (by - ay) * k * depth
        z = W / (aw + (bw - aw) * k * (.35 + .65 * depth))
        return np.array([[z, 0, W / 2 - cx * z], [0, z, H / 2 - cy * z]], np.float32)

    def warp(self, im, m, border=cv2.BORDER_REPLICATE):
        return cv2.warpAffine(im, m, tuple(self.c['size']), flags=cv2.INTER_LINEAR, borderMode=border)

    def pen(self, t):
        """Hand movement while signing: loops from left to right, the hand arrives and leaves softly."""
        w = self.word['imza']; k = min(1, max(0, (t - w['start']) / (w['end'] - w['start'])))
        x = -42 + 84 * k; loop = math.sin(math.pi * k) ** .5 if 0 < k < 1 else 0
        lift = -15 * keys(t, (w['end'], 0), (w['end'] + .35, 1)) - 18 * keys(t, (w['start'] - .4, 1), (w['start'] - .05, 0))
        return x + 9 * loop * math.sin(k * 26), 11 * loop * math.cos(k * 26) + lift

    def light(self, t):
        """The lamp dies in three steps, exactly on the spoken word."""
        s = self.word['karanlık']['start']
        return keys(t, (s, 1), (s + .06, .55), (s + .26, .55), (s + .32, .25), (s + .52, .25), (s + .60, 0))

    def frame(self, t):
        d, W, H = self.c['depth'], *self.c['size']
        far, mid, near = (self.view(t, d[k]) for k in ('far', 'room', 'near'))
        f = self.warp(self.room, mid)
        hole = self.warp(self.window, mid, cv2.BORDER_CONSTANT)[..., None]
        f = f * (1 - hole) + self.warp(self.far, far) * hole
        desk = self.warp(self.desk, near, cv2.BORDER_REPLICATE)[..., None]
        f = f * (1 - desk) + self.warp(self.room, near) * desk

        # ink first, the hand lies on top of it
        c = self.c['character']; at = lambda p: near @ np.array([c['x'] + p[0] * c['scale'], c['y'] + p[1] * c['scale'], 1])
        w = self.word['imza']
        line = [at(self.who.nib(self.pen(s))) for s in np.arange(w['start'], min(t, w['end']) + 1e-6, 1 / 120)]
        if len(line) > 1:
            cv2.polylines(f, [np.round(np.array(line) * 16).astype(np.int32)], False, (.30, .13, .10), 4, cv2.LINE_AA, 4)

        # acting: eyes first, head three frames later, then the rest
        s, q = self.word['karanlık']['start'], self.word['kim']['start']; lag = 3 / self.c['fps']
        gaze = lambda u: (keys(u, (0, -.1), (s + .06, .1), (s + .20, .95), (q - .1, .95), (q + .08, 0)),
                          keys(u, (0, .8), (s + .06, .8), (s + .20, .25), (q - .1, .25), (q + .08, .05)))
        look, late = gaze(t), gaze(t - lag)
        lid = keys(t, (0, .34), (s + .06, .34), (s + .16, 0), (q + .3, 0), (q + .7, .12))
        for b in (1.35, s + 1.05, q + .55):     # blinks
            lid = max(lid, 1 - min(1, abs(t - b) / .11))
        im, alpha = self.who.draw(t, look, lid, brow=(keys(t, (s + .06, 0), (s + .24, 16), (q, 16), (q + .3, 10)), keys(t, (s + .06, 5), (s + .24, -7))), mouth=keys(t, (s + .2, 0), (s + .4, .55), (q, .5), (q + .3, .1)),
                                  pupil=keys(t, (s + .06, 1), (s + .2, .72), (q + .4, .72), (q + .8, .95)), head=2.2 * late[0] + 1.5 * (late[1] - .8), shift=self.pen(t))
        m = near @ np.array([[c['scale'], 0, c['x']], [0, c['scale'], c['y']], [0, 0, 1]], np.float32)
        alpha = self.warp(alpha, m, cv2.BORDER_CONSTANT)
        z = near[0, 0]; shadow = cv2.GaussianBlur(cv2.warpAffine(alpha, np.float32([[1, 0, -16 * z], [0, 1, 13 * z]]), (W, H)), (0, 0), 9 * z)
        f *= 1 - .5 * (shadow * desk[..., 0])[..., None]
        f = f * (1 - alpha[..., None]) + self.warp(im, m) * alpha[..., None]

        # light: one warm source, deep petrol shadows, moonlight through the window (colours are BGR)
        L = self.light(t); lx, ly = near @ np.array([self.c['lamp']['x'], self.c['lamp']['y'], 1], np.float32); r = self.c['lamp']['radius'] * z
        sx, sy = self.sx[::8, ::8], self.sy[::8, ::8]      # soft light needs no detail, an eighth of the size is enough
        glow = cv2.resize(np.exp(-(((sx - lx) / r) ** 2 + ((sy - ly) / (r * .8)) ** 2) * 2.2), (W, H))
        moon = .42 + .22 * keys(t, (s + .6, 0), (s + 2, 1))
        lamp = np.array([.42, .82, 1.22], np.float32) * (glow * L)[..., None]
        cold = np.array([1.05, .82, .60], np.float32) * moon
        outside = hole * (1 - alpha[..., None])
        f *= ((lamp + cold) * (1 - outside) + outside * (.85 + .25 * (1 - L))) * self.vignette[..., None]
        noise = np.random.default_rng(int(t * 1000)).normal(0, .008, (H, W, 1)).astype(np.float32)
        return (np.clip(f + noise, 0, 1) * 255 + .5).astype(np.uint8)


def main():
    p = argparse.ArgumentParser(); p.add_argument('--frame', type=float, nargs='*'); p.add_argument('--rubber', action='store_true')
    a = p.parse_args(); cfg = json.loads((HERE / 'scene.json').read_text(encoding='utf-8')); sc = Scene(cfg, a.rubber)
    out = HERE / 'out'; out.mkdir(exist_ok=True); name = 'rubber' if a.rubber else 'scene'
    if a.frame:
        for t in a.frame:
            cv2.imencode('.png', sc.frame(t))[1].tofile(str(out / f'{name}-{t:05.2f}.png')); print(out / f'{name}-{t:05.2f}.png')
        return
    W, H = cfg['size']; n = round(cfg['duration'] * cfg['fps']); mp4 = out / f'{name}.mp4'
    if shutil.which('ffmpeg'):
        ff = subprocess.Popen(['ffmpeg', '-y', '-v', 'error', '-f', 'rawvideo', '-pix_fmt', 'bgr24', '-s', f'{W}x{H}', '-r', str(cfg['fps']), '-i', '-',
                               '-c:v', 'libx264', '-crf', '17', '-pix_fmt', 'yuv420p', '-movflags', '+faststart', str(mp4)], stdin=subprocess.PIPE)
        for i in range(n): ff.stdin.write(sc.frame(i / cfg['fps']).tobytes())
        ff.stdin.close()
        if ff.wait(): raise SystemExit('ffmpeg failed')
    else:
        v = cv2.VideoWriter(str(mp4), cv2.VideoWriter_fourcc(*'mp4v'), cfg['fps'], (W, H))
        for i in range(n): v.write(sc.frame(i / cfg['fps']))
        v.release()
    print(mp4, n, 'frames')


if __name__ == '__main__':
    main()
