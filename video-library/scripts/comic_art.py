"""Tiny comic-art toolkit (thick ink outlines, flat colours, super-sampled) + the original character 'Aisyah'.
All artwork is drawn from scratch with PIL; no reference art is copied."""
import math, random
from PIL import Image, ImageDraw, ImageFont, ImageFilter

INK = (28, 22, 40)
SKIN, SKIN_D = (247, 206, 170), (232, 178, 138)
HIJAB, HIJAB_D = (126, 104, 196), (104, 84, 174)       # soft purple tudung
BAJU, BAJU_D = (240, 138, 150), (219, 112, 126)        # dusty rose baju kurung
BLUSH = (255, 150, 150)
WHITE = (255, 255, 255)

class Art:
    def __init__(self, w, h, ss=2, bg=None):
        self.w, self.h, self.ss = w, h, ss
        self.im = Image.new('RGBA', (w * ss, h * ss), bg or (0, 0, 0, 0))
        self.d = ImageDraw.Draw(self.im)
    def S(self, v): return v * self.ss
    def P(self, pts): return [(x * self.ss, y * self.ss) for x, y in pts]
    def ellipse(self, box, fill=None, ow=7, out=INK):
        x0, y0, x1, y1 = [v * self.ss for v in box]
        self.d.ellipse((x0, y0, x1, y1), fill=fill, outline=out if ow else None, width=int(ow * self.ss) if ow else 0)
    def rrect(self, box, r, fill=None, ow=7, out=INK):
        x0, y0, x1, y1 = [v * self.ss for v in box]
        self.d.rounded_rectangle((x0, y0, x1, y1), r * self.ss, fill=fill, outline=out if ow else None, width=int(ow * self.ss) if ow else 0)
    def poly(self, pts, fill=None, ow=7, out=INK):
        p = self.P(pts)
        if fill: self.d.polygon(p, fill=fill)
        if ow: self.d.line(p + [p[0], p[1]], fill=out, width=int(ow * self.ss), joint='curve')
    def line(self, pts, color=INK, w=7, round_ends=True):
        p = self.P(pts); self.d.line(p, fill=color, width=int(w * self.ss), joint='curve')
        if round_ends:
            r = w * self.ss / 2
            for x, y in (p[0], p[-1]): self.d.ellipse((x - r, y - r, x + r, y + r), fill=color)
    def arc(self, box, a0, a1, color=INK, w=7):
        x0, y0, x1, y1 = [v * self.ss for v in box]
        self.d.arc((x0, y0, x1, y1), a0, a1, fill=color, width=int(w * self.ss))
    def curve(self, pts, color=INK, w=7, n=24):
        """quadratic/cubic-ish smooth curve through control points (Catmull-Rom)"""
        P = [pts[0]] + list(pts) + [pts[-1]]; out = []
        for i in range(1, len(P) - 2):
            p0, p1, p2, p3 = P[i - 1], P[i], P[i + 1], P[i + 2]
            for k in range(n):
                t = k / n; t2, t3 = t * t, t * t * t
                out.append(tuple(0.5 * ((2 * p1[j]) + (-p0[j] + p2[j]) * t + (2 * p0[j] - 5 * p1[j] + 4 * p2[j] - p3[j]) * t2 + (-p0[j] + 3 * p1[j] - 3 * p2[j] + p3[j]) * t3) for j in (0, 1)))
        out.append(pts[-1]); self.line(out, color, w)
    def paste(self, im, xy, ss_scaled=False):
        if not ss_scaled and im.size != (0, 0):
            im = im.resize((int(im.width * self.ss), int(im.height * self.ss)), Image.LANCZOS)
        self.im.alpha_composite(im, (int(xy[0] * self.ss), int(xy[1] * self.ss)))
        self.d = ImageDraw.Draw(self.im)
    def text(self, xy, s, fnt, fill=INK, anchor='mm'):
        self.d.text((xy[0] * self.ss, xy[1] * self.ss), s, font=fnt, fill=fill, anchor=anchor)
    def finish(self):
        return self.im.resize((self.w, self.h), Image.LANCZOS)

def fnt(path, size, ss=2): return ImageFont.truetype(path, int(size * ss))

def stroke_union(art, shapes, fill, ow=8):
    """draw several overlapping shapes as ONE outlined blob (black pass first, colour pass on top)"""
    for kind, a in shapes:
        if kind == 'e':
            x0, y0, x1, y1 = a; art.ellipse((x0 - ow, y0 - ow, x1 + ow, y1 + ow), INK, 0)
        elif kind == 'p':
            art.poly(a, INK, 0); art.line(a + [a[0]], INK, ow * 2, False)
        elif kind == 'r':
            box, r = a; x0, y0, x1, y1 = box; art.rrect((x0 - ow, y0 - ow, x1 + ow, y1 + ow), r + ow, INK, 0)
    for kind, a in shapes:
        if kind == 'e': art.ellipse(a, fill, 0)
        elif kind == 'p': art.poly(a, fill, 0)
        elif kind == 'r': art.rrect(a[0], a[1], fill, 0)

def drop(art, x, y, s=1.0, color=(120, 190, 255)):
    pts = [(x, y - 26 * s), (x + 15 * s, y + 4 * s), (x + 9 * s, y + 20 * s), (x, y + 24 * s), (x - 9 * s, y + 20 * s), (x - 15 * s, y + 4 * s)]
    art.poly(pts, color, 4)

def bust_chibi(expr=None, lower=False, hands=None, size=(700, 860)):
    """Aisyah, a young woman in a tudung and baju kurung. expr: dict(eyes, brows, mouth, blush, tear, sweat, pack).
    hands: None | 'chin' | 'chest' | 'lap'. Returns an RGBA sprite (size at 1x, origin top-left)."""
    e = dict(eyes='open', brows='neutral', mouth='smile', blush=True, tear=False, sweat=False, pack=False)
    e.update(expr or {})
    W_, H_ = size
    A = Art(W_, H_, 2)
    cx = W_ / 2
    # body: baju kurung with a soft hijab drape over the shoulders
    if lower:
        stroke_union(A, [('e', (cx - 330, 700, cx + 330, H_ + 160))], BAJU, 8)               # skirt dome (sitting)
        A.arc((cx - 250, 760, cx + 250, 1000), 200, 340, BAJU_D, 9)
    stroke_union(A, [('r', ((cx - 285, 610, cx + 285, 840 if not lower else 800), 120))], BAJU, 8)
    stroke_union(A, [('e', (cx - 240, 450, cx + 240, 770))], HIJAB, 8)                     # drape
    A.arc((cx - 170, 560, cx + 170, 760), 30, 150, HIJAB_D, 9)
    # head: hijab ring + face
    stroke_union(A, [('e', (cx - 218, 100, cx + 218, 610))], HIJAB, 8)
    A.ellipse((cx - 172, 166, cx + 172, 540), SKIN, 7)
    # fringe covering the forehead (only the lower rim is outlined)
    A.ellipse((cx - 182, 110, cx + 182, 318), HIJAB, 0)
    A.arc((cx - 182, 110, cx + 182, 318), 8, 172, INK, 7)
    A.arc((cx - 172, 166, cx + 172, 540), 330, 30, INK, 7)
    # face
    ex, ey = 72, 404
    if e['eyes'] == 'open':
        for sx in (-1, 1):
            A.ellipse((cx + sx * ex - 25, ey - 35, cx + sx * ex + 25, ey + 35), INK, 0)
            A.ellipse((cx + sx * ex - 6, ey - 22, cx + sx * ex + 12, ey - 4), WHITE, 0)
            A.ellipse((cx + sx * ex - 14, ey + 8, cx + sx * ex - 4, ey + 18), WHITE, 0)
    elif e['eyes'] == 'closed':
        for sx in (-1, 1): A.arc((cx + sx * ex - 28, ey - 16, cx + sx * ex + 28, ey + 24), 20, 160, INK, 8)
    elif e['eyes'] == 'happy':
        for sx in (-1, 1): A.arc((cx + sx * ex - 28, ey - 10, cx + sx * ex + 28, ey + 34), 200, 340, INK, 8)
    elif e['eyes'] == 'sad':
        for sx in (-1, 1):
            A.ellipse((cx + sx * ex - 25, ey - 32, cx + sx * ex + 25, ey + 34), INK, 0)
            A.ellipse((cx + sx * ex - 8, ey - 16, cx + sx * ex + 14, ey + 6), WHITE, 0)
            A.ellipse((cx + sx * ex - 14, ey + 12, cx + sx * ex - 4, ey + 22), WHITE, 0)
    elif e['eyes'] == 'wide':
        for sx in (-1, 1):
            A.ellipse((cx + sx * ex - 31, ey - 40, cx + sx * ex + 31, ey + 40), WHITE, 6)
            A.ellipse((cx + sx * ex - 14, ey - 18, cx + sx * ex + 14, ey + 16), INK, 0)
    br = e['brows']
    for sx in (-1, 1):
        if br == 'sad': pts = [(cx + sx * 108, ey - 46), (cx + sx * 76, ey - 60), (cx + sx * 40, ey - 80)]
        elif br == 'up': pts = [(cx + sx * 108, ey - 78), (cx + sx * 74, ey - 92), (cx + sx * 40, ey - 78)]
        else: pts = [(cx + sx * 108, ey - 66), (cx + sx * 74, ey - 78), (cx + sx * 40, ey - 68)]
        A.curve(pts, INK, 9)
    A.curve([(cx - 7, 466), (cx, 475), (cx + 9, 468)], INK, 5)                          # nose
    my = 506
    m = e['mouth']
    if m == 'smile': A.arc((cx - 40, my - 30, cx + 40, my + 24), 20, 160, INK, 7)
    elif m == 'big':
        A.d.pieslice(tuple(v * 2 for v in (cx - 44, my - 28, cx + 44, my + 34)), 0, 180, fill=(150, 50, 70), outline=INK, width=14)
    elif m == 'sad': A.arc((cx - 34, my, cx + 34, my + 44), 200, 340, INK, 7)
    elif m == 'small': A.arc((cx - 16, my - 6, cx + 16, my + 14), 20, 160, INK, 6)
    elif m == 'o': A.ellipse((cx - 14, my - 4, cx + 14, my + 22), (150, 50, 70), 5)
    else: A.line([(cx - 20, my + 6), (cx + 20, my + 6)], INK, 6)
    if e['blush']:
        for sx in (-1, 1): A.ellipse((cx + sx * 118 - 30, 452, cx + sx * 118 + 30, 486), BLUSH + (150,), 0)
    if e['pack']:                                           # cold pack on the forehead
        A.rrect((cx - 70, 190, cx + 70, 254), 14, (150, 205, 255), 6)
        A.line([(cx - 40, 210), (cx + 40, 210)], WHITE, 6); A.line([(cx - 40, 232), (cx + 20, 232)], WHITE, 6)
    if e['sweat']: drop(A, cx + 166, 330, 1.0)
    if e['tear']: drop(A, cx - 84, ey + 66, 0.95)
    # hands
    def hand(x, y, s=1.0, ang=0):
        h = Art(150, 150, 2)
        h.ellipse((30, 40, 118, 118), SKIN, 7)
        for k in range(3): h.line([(52 + k * 20, 48), (52 + k * 20, 62)], INK, 4)
        h.ellipse((78, 24, 118, 78), SKIN, 7)
        im = h.finish().rotate(ang, expand=True, resample=Image.BICUBIC)
        im = im.resize((int(im.width * s), int(im.height * s)), Image.LANCZOS)
        A.paste(im, (x - im.width / 2, y - im.height / 2))
    def sleeve(p0, p1, wd=74):
        A.line([p0, p1], INK, wd + 14); A.line([p0, p1], BAJU, wd)
    if hands == 'chin':
        sleeve((cx + 262, 820), (cx + 168, 600)); hand(cx + 148, 560, 1.05, 20)
    elif hands == 'chest':
        sleeve((cx - 250, 760), (cx - 60, 700)); sleeve((cx + 250, 760), (cx + 60, 700))
        hand(cx - 36, 690, 1.0, -15); hand(cx + 36, 690, 1.0, 15)
    elif hands == 'lap':
        sleeve((cx - 240, 690), (cx - 70, 860)); sleeve((cx + 240, 690), (cx + 70, 860))
        hand(cx - 50, 880, 0.95); hand(cx + 50, 880, 0.95)
    return A.finish()

def smooth_pts(pts, n=14, closed=True):
    P = list(pts)
    if closed: P = [P[-1]] + P + [P[0], P[1]]
    else: P = [P[0]] + P + [P[-1]]
    out = []
    for i in range(1, len(P) - 2):
        p0, p1, p2, p3 = P[i - 1], P[i], P[i + 1], P[i + 2]
        for k in range(n):
            t = k / n; t2, t3 = t * t, t * t * t
            out.append(tuple(0.5 * ((2 * p1[j]) + (-p0[j] + p2[j]) * t + (2 * p0[j] - 5 * p1[j] + 4 * p2[j] - p3[j]) * t2 + (-p0[j] + 3 * p1[j] - 3 * p2[j] + p3[j]) * t3) for j in (0, 1)))
    return out

BROW = (74, 52, 46)
LIP, LIP_D = (214, 104, 116), (186, 78, 92)
IRIS = (86, 54, 44)

def _hand(kind, flip=False):
    """a simple but properly-fingered comic hand; returns RGBA ~ 170x170"""
    h = Art(170, 170, 2)
    def finger(p0, p1, w=24):
        h.line([p0, p1], INK, w + 10); 
    pal = [(40, 70), (120, 66), (132, 128), (60, 146)]
    if kind == 'curl':                                    # fingers curled (supporting the chin)
        h.ellipse((34, 60, 130, 150), SKIN, 7)
        for i in range(4):
            x = 46 + i * 21
            h.ellipse((x - 11, 36 + abs(i - 1.5) * 4, x + 11, 76 + abs(i - 1.5) * 4), SKIN, 6)
        h.ellipse((96, 84, 150, 124), SKIN, 6)
        for i in range(3): h.line([(48 + i * 24, 78), (52 + i * 24, 92)], SKIN_D, 4)
    elif kind == 'flat':                                  # flat hand, fingers together
        h.ellipse((30, 60, 120, 150), SKIN, 7)
        for i, ang in enumerate((-12, -4, 4, 12)):
            x0, y0 = 50 + i * 20, 72
            x1, y1 = x0 + 40 * math.sin(math.radians(ang)) * 0.6, y0 - 56
            h.line([(x0, y0), (x1, y1)], INK, 32); 
        for i, ang in enumerate((-12, -4, 4, 12)):
            x0, y0 = 50 + i * 20, 72
            x1, y1 = x0 + 40 * math.sin(math.radians(ang)) * 0.6, y0 - 56
            h.line([(x0, y0), (x1, y1)], SKIN, 20)
        h.ellipse((30, 60, 120, 150), SKIN, 0)
        h.arc((30, 60, 120, 150), 190, 350, INK, 0)
        h.line([(28, 112), (6, 86)], INK, 32); h.line([(28, 112), (6, 86)], SKIN, 20)
    im = h.finish()
    return im.transpose(Image.FLIP_LEFT_RIGHT) if flip else im

def bust(expr=None, lower=False, hands=None, size=(700, 900)):
    """Aisyah (semi-realistic comic): adult proportions, almond eyes, lips, tudung with folds, shoulders and fingered hands."""
    e = dict(eyes='open', brows='neutral', mouth='smile', blush=True, tear=False, sweat=False, pack=False)
    e.update(expr or {})
    W_, H_ = size
    A = Art(W_, H_, 2)
    cx = W_ / 2
    if lower:
        stroke_union(A, [('e', (cx - 330, 720, cx + 330, H_ + 200))], BAJU, 8)
        A.arc((cx - 250, 790, cx + 250, 1040), 200, 340, BAJU_D, 9)
    # shoulders / baju kurung
    bb = 920 if not lower else 860
    torso = smooth_pts([(cx - 140, 560), (cx - 240, 604), (cx - 316, 684), (cx - 336, 780), (cx - 336, bb), (cx + 336, bb), (cx + 336, 780),
                        (cx + 316, 684), (cx + 240, 604), (cx + 140, 560)], 10, True)
    stroke_union(A, [('p', torso)], BAJU, 8)
    # hijab: head wrap + drape over the chest, one outlined shape
    drape = smooth_pts([(cx - 130, 470), (cx - 192, 540), (cx - 236, 624), (cx - 222, 706), (cx - 130, 748), (cx, 760),
                        (cx + 130, 748), (cx + 222, 706), (cx + 236, 624), (cx + 192, 540), (cx + 130, 470)], 10, True)
    stroke_union(A, [('e', (cx - 176, 78, cx + 176, 572)), ('p', drape)], HIJAB, 8)
    # folds in the hijab
    for sx in (-1, 1):
        A.curve([(cx + sx * 110, 552), (cx + sx * 160, 620), (cx + sx * 180, 690)], HIJAB_D, 7)
        A.curve([(cx + sx * 50, 590), (cx + sx * 70, 660), (cx + sx * 80, 728)], HIJAB_D, 6)
    A.arc((cx - 150, 560, cx + 150, 740), 50, 130, HIJAB_D, 8)
    # face
    A.ellipse((cx - 138, 150, cx + 138, 524), SKIN, 7)
    A.arc((cx - 126, 162, cx + 126, 512), 335, 50, SKIN_D, 14)                          # soft shading on the right cheek
    A.arc((cx - 126, 162, cx + 126, 512), 100, 160, SKIN_D, 10)                         # under the chin
    # fringe of the tudung over the forehead
    A.ellipse((cx - 152, 96, cx + 152, 296), HIJAB, 0)
    A.arc((cx - 152, 104, cx + 152, 308), 14, 166, SKIN_D, 12)
    A.arc((cx - 152, 96, cx + 152, 296), 14, 166, INK, 7)
    A.arc((cx - 138, 150, cx + 138, 524), 340, 20, INK, 7)
    # eyes
    ey, ex = 346, 64
    for sx in (-1, 1):
        x = cx + sx * ex
        if e['eyes'] in ('open', 'sad', 'wide'):
            wide = e['eyes'] == 'wide'
            hw, hh = (37, 24) if not wide else (39, 31)
            A.ellipse((x - hw, ey - hh, x + hw, ey + hh), WHITE, 5)
            ir = 19
            A.ellipse((x - ir, ey - ir + (3 if e['eyes'] == 'sad' else 0), x + ir, ey + ir + (3 if e['eyes'] == 'sad' else 0)), IRIS, 0)
            A.ellipse((x - 9, ey - 9 + (3 if e['eyes'] == 'sad' else 0), x + 9, ey + 9 + (3 if e['eyes'] == 'sad' else 0)), (24, 16, 20), 0)
            A.ellipse((x - 10, ey - 12, x - 1, ey - 3), WHITE, 0)
            A.arc((x - hw - 2, ey - hh - 6, x + hw + 2, ey + hh + 2), 192, 348, INK, 9)         # heavy upper lid
            A.line([(x + sx * hw, ey - 6), (x + sx * (hw + 11), ey - 15)], INK, 6)                # lash flick
            if e['eyes'] == 'sad':
                A.line([(x - 34, ey - 12), (x + 34, ey - 4)] if sx > 0 else [(x - 34, ey - 4), (x + 34, ey - 12)], SKIN, 0)
        elif e['eyes'] == 'closed':
            A.arc((x - 34, ey - 18, x + 34, ey + 22), 18, 162, INK, 8)
            A.line([(x + sx * 32, ey + 8), (x + sx * 42, ey + 16)], INK, 5)
        elif e['eyes'] == 'happy':
            A.arc((x - 34, ey - 8, x + 34, ey + 32), 200, 340, INK, 8)
    br = e['brows']
    for sx in (-1, 1):
        if br == 'sad': pts = [(cx + sx * 96, ey - 40), (cx + sx * 64, ey - 54), (cx + sx * 28, ey - 76)]
        elif br == 'up': pts = [(cx + sx * 94, ey - 66), (cx + sx * 62, ey - 82), (cx + sx * 28, ey - 70)]
        else: pts = [(cx + sx * 94, ey - 54), (cx + sx * 62, ey - 68), (cx + sx * 28, ey - 58)]
        A.curve(pts, BROW, 10)
    # nose
    A.curve([(cx + 3, 376), (cx + 9, 424), (cx - 4, 440)], INK, 5)
    A.arc((cx - 17, 430, cx + 15, 452), 20, 170, INK, 5)
    # mouth
    my = 482; m = e['mouth']
    if m == 'smile':
        A.curve([(cx - 38, my - 4), (cx - 18, my + 6), (cx, my + 8), (cx + 18, my + 6), (cx + 38, my - 4)], INK, 6)
        A.ellipse((cx - 22, my + 6, cx + 22, my + 24), LIP, 5)
    elif m == 'big':
        A.d.pieslice(tuple(v * 2 for v in (cx - 44, my - 24, cx + 44, my + 36)), 0, 180, fill=(160, 56, 76), outline=INK, width=12)
        A.rrect((cx - 34, my - 4, cx + 34, my + 8), 3, WHITE, 0)
    elif m == 'sad':
        A.curve([(cx - 32, my + 14), (cx - 14, my + 2), (cx, my), (cx + 14, my + 2), (cx + 32, my + 14)], INK, 6)
        A.ellipse((cx - 20, my + 12, cx + 20, my + 28), LIP, 5)
    elif m == 'small':
        A.curve([(cx - 24, my - 2), (cx, my + 8), (cx + 24, my - 2)], INK, 6)
        A.ellipse((cx - 14, my + 6, cx + 14, my + 20), LIP, 5)
    elif m == 'o': A.ellipse((cx - 14, my - 6, cx + 14, my + 26), (150, 50, 70), 5)
    else: A.line([(cx - 26, my + 4), (cx + 26, my + 4)], INK, 6)
    if e['blush']:
        for sx in (-1, 1): A.ellipse((cx + sx * 92 - 32, 424, cx + sx * 92 + 32, 462), BLUSH + (110,), 0)
    if e['pack']:
        A.rrect((cx - 66, 120, cx + 66, 186), 14, (150, 205, 255), 6)
        A.line([(cx - 38, 140), (cx + 38, 140)], WHITE, 6); A.line([(cx - 38, 162), (cx + 18, 162)], WHITE, 6)
    if e['sweat']: drop(A, cx + 156, 350, 1.0)
    if e['tear']: drop(A, cx - 86, ey + 78, 0.95)
    # arms and hands
    def sleeve(p0, p1, wd=84):
        A.line([p0, p1], INK, wd + 14); A.line([p0, p1], BAJU, wd)
        A.line([p0, p1], BAJU_D, 6)
    def put_hand(kind, x, y, s=1.0, ang=0, flip=False):
        im = _hand(kind, flip).rotate(ang, expand=True, resample=Image.BICUBIC)
        im = im.resize((int(im.width * s), int(im.height * s)), Image.LANCZOS)
        A.paste(im, (x - im.width / 2, y - im.height / 2))
    if hands == 'chin':
        sleeve((cx + 290, 900), (cx + 150, 640)); put_hand('curl', cx + 104, 552, 1.15, -22)
    elif hands == 'chest':
        sleeve((cx - 280, 830), (cx - 70, 720)); sleeve((cx + 280, 830), (cx + 70, 720))
        put_hand('flat', cx - 48, 690, 1.0, 62); put_hand('flat', cx + 48, 690, 1.0, -62, True)
    elif hands == 'lap':
        sleeve((cx - 250, 700), (cx - 70, 870)); sleeve((cx + 250, 700), (cx + 70, 870))
        put_hand('curl', cx - 46, 900, 1.0, 10); put_hand('curl', cx + 46, 900, 1.0, -10, True)
    return A.finish()

if __name__ == '__main__':
    import sys
    sheet = Image.new('RGBA', (700 * 4, 900 * 2), (230, 200, 150, 255))
    variants = [dict(eyes='sad', brows='sad', mouth='sad', sweat=True, pack=True), dict(eyes='closed', mouth='sad', tear=True),
                dict(eyes='open', brows='up', mouth='small', hands='chin'), dict(eyes='happy', mouth='big', hands='chest'),
                dict(), dict(eyes='wide', brows='up', mouth='o'), dict(eyes='sad', brows='sad', mouth='sad', tear=True, lower=True, hands='lap'), dict(eyes='open')]
    for i, v in enumerate(variants):
        v = dict(v); hands = v.pop('hands', None); lower = v.pop('lower', False)
        sheet.alpha_composite(bust(v, lower=lower, hands=hands), ((i % 4) * 700, (i // 4) * 900))
    sheet.convert('RGB').resize((1400, 900)).save(sys.argv[1] if len(sys.argv) > 1 else 'bust_sheet.jpg', quality=88)
