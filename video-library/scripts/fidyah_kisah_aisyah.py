"""Kisah Aisyah (comic-style animation, ~51s): she skipped fasts while ill, Ramadan passed and she forgot to make them up.
Insaf grows, she realises it is a debt to Allah, finds bayarfidyahonline.com and pays the fidyah.
All art is original (drawn by comic_art.py). FMT=916 (1080x1920) or FMT=45 (1080x1350).
Usage: FMT=916 python3 fidyah_kisah_aisyah.py [preview seconds ...]"""
import math, sys, subprocess, wave
import numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter
import imageio_ffmpeg
import fidyah_meta_ads as B
import fidyah_siri5_si_mati as S5                      # piano music bed + URL pill
import comic_art as C
from comic_art import Art, INK, SKIN, HIJAB, BAJU, WHITE, stroke_union, drop, bust
from fidyah_meta_ads import W, H, FPS, Y, clamp, ease_out, ease_io, BLUE, NAVY, GREY, PURE, TINT, TINY, H2, sprite, place, life, layer, alpha_img, font

DUR = 51.0
N = int(FPS * DUR)
OUT = B.SP + f'kisah_aisyah_{B.FMT}.mp4'
WAV = B.SP + f'kisah_aisyah_{B.FMT}.wav'
PW, PH = 1020, 940
PX, PY = (W - PW) // 2, Y(30)
CUTS = [0, 7.0, 14.0, 22.0, 29.5, 38.5, 45.0]          # scene starts; last = CTA
SWIPE = 0.38

FP = B.FD
def cf(w, s, ss=2): return ImageFont.truetype(FP + f'PlusJakartaSans-{w}.ttf', int(s * ss))
def back_out(x):
    x = clamp(x); c = 1.6
    return 1 + (c + 1) * (x - 1) ** 3 + c * (x - 1) ** 2

# ------------------------------------------------------------------ comic furniture
def wrap(text, f, maxw, ss=2):
    words, lines, cur = text.split(), [], ''
    for w_ in words:
        t = (cur + ' ' + w_).strip()
        if f.getlength(t) / ss <= maxw: cur = t
        else: lines.append(cur); cur = w_
    return lines + [cur]

_cache = {}
def caption(text, maxw=520, size=34):
    k = ('cap', text, maxw, size)
    if k not in _cache:
        f = cf('Medium', size); lines = wrap(text, f, maxw)
        w = int(max(f.getlength(l) for l in lines) / 2) + 48; h = int(len(lines) * size * 1.3) + 34
        A = Art(w + 10, h + 10, 2)
        A.rrect((8, 8, w + 4, h + 4), 4, (0, 0, 0, 110), 0)
        A.rrect((3, 3, w - 1, h - 1), 3, WHITE, 5)
        for i, l in enumerate(lines): A.text((24, 17 + size * 0.65 + i * size * 1.3), l, f, INK, 'lm')
        _cache[k] = A.finish()
    return _cache[k]

def speech(text, maxw=430, size=34, tail='bl', bold=False):
    k = ('sp', text, maxw, size, tail)
    if k not in _cache:
        f = cf('Bold' if bold else 'Medium', size); lines = wrap(text, f, maxw)
        tw = int(max(f.getlength(l) for l in lines) / 2); w = tw + 64; h = int(len(lines) * size * 1.3) + 48
        A = Art(w + 70, h + 110, 2)
        x0, y0 = 30, 20
        tx = x0 + (w * 0.22 if 'l' in tail else w * 0.78)
        tip = (tx + (-34 if 'l' in tail else 34), y0 + h + 78)
        tri = [(tx - 22, y0 + h - 6), (tx + 24, y0 + h - 6), tip]
        A.poly(tri, INK, 0); A.line(tri + [tri[0]], INK, 6, False)
        A.rrect((x0, y0, x0 + w, y0 + h), 44, WHITE, 6)
        A.poly([(tx - 17, y0 + h - 4), (tx + 19, y0 + h - 4), (tip[0] + (3 if 'l' in tail else -3), tip[1] - 10)], WHITE, 0)
        for i, l in enumerate(lines): A.text((x0 + w / 2, y0 + 24 + size * 0.65 + i * size * 1.3), l, f, INK, 'mm')
        _cache[k] = A.finish()
    return _cache[k]

def thought(content, tail='br', pad=40):
    """cloud-ish thought bubble around an RGBA content sprite, with a trail of small bubbles towards the thinker"""
    k = ('th', id(content), tail)
    if k not in _cache:
        cw, ch = content.size; w, h = cw + 2 * pad + 40, ch + 2 * pad + 40
        A = Art(w + 170, h + 190, 2)
        ox, oy = (20 if 'r' in tail else 150), 20
        shapes = [('e', (ox, oy, ox + w, oy + h))]
        n = 9
        for i in range(n):
            a = 2 * math.pi * i / n
            rr = 70
            shapes.append(('e', (ox + w / 2 + (w / 2 - 20) * math.cos(a) - rr, oy + h / 2 + (h / 2 - 20) * math.sin(a) - rr * 0.8,
                                 ox + w / 2 + (w / 2 - 20) * math.cos(a) + rr, oy + h / 2 + (h / 2 - 20) * math.sin(a) + rr * 0.8)))
        stroke_union(A, shapes, WHITE, 6)
        sx = (ox + w * 0.28) if 'l' in tail else (ox + w * 0.72)
        dirx = -1 if 'l' in tail else 1
        for j, r in enumerate((26, 18, 11)):
            cx_ = sx + dirx * (30 + j * 38); cy_ = oy + h + 36 + j * 40
            A.ellipse((cx_ - r, cy_ - r, cx_ + r, cy_ + r), WHITE, 5)
        A.paste(content, (ox + (w - cw) / 2, oy + (h - ch) / 2))
        _cache[k] = A.finish()
    return _cache[k]

def text_sprite(lines, size=40, color=INK, weight='Bold', gap=1.25):
    f = cf(weight, size)
    w = int(max(f.getlength(l[0] if isinstance(l, tuple) else l) for l in lines) / 2) + 20; h = int(len(lines) * size * gap) + 16
    A = Art(w, h, 2)
    for i, l in enumerate(lines):
        t, col = (l if isinstance(l, tuple) else (l, color))
        A.text((w / 2, 8 + size * 0.62 + i * size * gap), t, f, col, 'mm')
    return A.finish()

def put(base, img, cx, cy, a=1.0, s=1.0, dx=0, dy=0):
    if a <= 0.01 or s <= 0.01: return
    if abs(s - 1) > 0.004: img = img.resize((max(1, int(img.width * s)), max(1, int(img.height * s))), Image.LANCZOS)
    if a < 0.999:
        img = img.copy(); img.putalpha(img.getchannel('A').point(lambda v: int(v * a)))
    base.alpha_composite(img, (int(cx - img.width / 2 + dx), int(cy - img.height / 2 + dy)))

def appear(t, t0, dur=0.45):
    k = (t - t0) / dur
    return clamp(k * 2.5), back_out(k) if k < 1 else 1.0

def wob(t, seed=0, amp=2.0):
    q = math.floor(t * 8)
    r = np.random.default_rng(q * 31 + seed)
    return r.uniform(-amp, amp), r.uniform(-amp, amp)

# ------------------------------------------------------------------ scene art (static backgrounds, 1020x940)
def star(A, x, y, r, col=(255, 245, 190)):
    A.poly([(x, y - r), (x + r * .3, y - r * .3), (x + r, y), (x + r * .3, y + r * .3), (x, y + r), (x - r * .3, y + r * .3), (x - r, y), (x - r * .3, y - r * .3)], col, 0)

def window(A, box, night=True):
    x0, y0, x1, y1 = box
    A.rrect(box, 10, (44, 64, 128) if night else (170, 215, 245), 7)
    A.ellipse((x0 + 150, y0 + 40, x0 + 230, y0 + 120), (255, 240, 180), 5)                    # moon
    A.ellipse((x0 + 176, y0 + 28, x0 + 256, y0 + 108), (44, 64, 128), 0)                        # crescent cut
    for sx, sy, sr in ((60, 70, 9), (110, 160, 7), (210, 190, 8), (60, 230, 6), (240, 250, 7)): star(A, x0 + sx, y0 + sy, sr)
    A.line([((x0 + x1) / 2, y0), ((x0 + x1) / 2, y1)], INK, 7); A.line([(x0, (y0 + y1) / 2 + 20), (x1, (y0 + y1) / 2 + 20)], INK, 7)
    A.rrect(box, 10, None, 9)

def bg_bedroom():
    A = Art(PW, PH, 2, (238, 205, 150, 255))
    A.rrect((-20, 770, PW + 20, PH + 20), 0, (176, 122, 88), 7)
    window(A, (60, 70, 380, 400))
    for xs in (30, 345):                                                                        # curtains
        A.poly([(xs, 50), (xs + 80, 50), (xs + 62, 430), (xs + 4, 430)], (98, 170, 110), 6)
        A.line([(xs + 26, 60), (xs + 22, 420)], (70, 140, 85), 4)
    # wall calendar
    A.rrect((650, 80, 900, 300), 6, WHITE, 6); A.rrect((650, 80, 900, 150), 6, (214, 80, 80), 6)
    A.text((775, 116), 'RAMADAN', cf('ExtraBold', 34), WHITE, 'mm')
    for r in range(3):
        for c in range(6): A.ellipse((672 + c * 36, 172 + r * 36, 692 + c * 36, 192 + r * 36), (225, 230, 240), 0)
    A.ellipse((842, 62, 870, 90), (255, 240, 180), 4)
    # bed frame + pillow + headboard
    A.rrect((130, 360, 890, 700), 40, (150, 100, 70), 7)
    A.rrect((300, 430, 720, 590), 60, WHITE, 7)
    # bedside table with a lamp, medicine and a glass of water
    A.rrect((885, 560, 1030, 790), 12, (160, 110, 78), 7); A.line([(885, 640), (1030, 640)], INK, 6)
    A.rrect((935, 520, 975, 562), 6, (230, 230, 120), 6); A.poly([(910, 470), (1000, 470), (975, 522), (935, 522)], (255, 214, 90), 6)
    A.rrect((915, 520, 955, 560), 4, WHITE, 5); A.rrect((912, 508, 958, 524), 4, (214, 80, 80), 5)       # medicine bottle
    A.rrect((960, 524, 1000, 560), 8, (170, 215, 245), 5)                                               # glass
    return A.finish()

def fg_blanket():
    A = Art(PW, PH, 2)
    A.rrect((90, 600, 930, 880), 60, (92, 176, 172), 8)
    for i, x in enumerate(range(140, 900, 90)): A.line([(x, 640), (x - 14, 860)], (70, 150, 148), 7)
    A.arc((100, 590, 930, 700), 180, 360, INK, 0)
    A.rrect((90, 800, 930, 940), 20, (150, 100, 70), 8)
    return A.finish()

BG1, FG1 = bg_bedroom(), fg_blanket()
_MINI_CAL = {}

# ------------------------------------------------------------------ characters (pre-rendered variants)
def scaled(im, s): return im.resize((int(im.width * s), int(im.height * s)), Image.LANCZOS)
SICK_OPEN = scaled(bust(dict(eyes='sad', brows='sad', mouth='sad', sweat=True, pack=True)), 0.64)
SICK_BLINK = scaled(bust(dict(eyes='closed', brows='sad', mouth='sad', sweat=True, pack=True)), 0.64)

def mini_calendar(marked, w=360, h=250):
    A = Art(w, h, 2)
    A.rrect((6, 6, w - 6, h - 6), 14, WHITE, 6); A.rrect((6, 6, w - 6, 60), 14, (214, 80, 80), 6)
    A.text((w / 2, 34), 'RAMADAN', cf('ExtraBold', 30), WHITE, 'mm')
    k = 0
    for r in range(2):
        for c in range(4):
            if r == 1 and c == 3: break
            x, y = 40 + c * 78, 100 + r * 70
            if k < marked:
                A.line([(x - 18, y - 18), (x + 18, y + 18)], (214, 60, 60), 8); A.line([(x - 18, y + 18), (x + 18, y - 18)], (214, 60, 60), 8)
            else: A.ellipse((x - 8, y - 8, x + 8, y + 8), (205, 212, 230), 0)
            k += 1
    return A.finish()

def scene1(t):
    s0 = CUTS[0]; tt = t - s0
    p = BG1.copy()
    bob = math.sin(tt * 1.9) * 3
    blink = (tt % 3.1) < 0.14
    put(p, SICK_BLINK if blink else SICK_OPEN, 510, 410 + bob)
    p.alpha_composite(FG1)
    if tt > 0.2:                                                                    # snore / fever puffs
        for k in range(3):
            ph = (tt * 0.8 + k / 3) % 1
            put(p, text_sprite(['z'], 40 + 14 * k, (255, 255, 255), 'ExtraBold'), 700 + 40 * ph + 18 * k, 330 - 160 * ph - 40 * k, 1 - ph, 1)
    c1 = appear(tt, 0.35); c2 = appear(tt, 3.7)
    if tt < 3.5: put(p, caption('Aisyah jatuh sakit di bulan Ramadan...', 560), 330, 70, c1[0], c1[1])
    else:
        put(p, caption('Doktor suruh dia berehat. Terpaksa tinggal puasa 7 hari.', 600), 350, 90, c2[0], c2[1])
    th = appear(tt, 2.0)
    if tt > 2.0:
        nmk = min(7, int((tt - 2.2) / 0.28) + 1) if tt > 2.2 else 0
        if nmk not in _MINI_CAL: _MINI_CAL[nmk] = mini_calendar(nmk)
        cal = thought(_MINI_CAL[nmk], 'bl')
        put(p, cal, 812 - 65 * 0.72 * th[1], 330, th[0], 0.72 * th[1], *wob(tt, 3, 1.5))
    return p

# ---- shared bits for the other scenes
def halftone(base, dot, step=30, corner='br', rmax=10):
    A = Art(PW, PH, 2, base + (255,))
    cx, cy = (PW, PH) if corner == 'br' else (0, 0)
    for gy in range(0, PH + step, step):
        for gx in range(0, PW + step, step):
            d_ = math.hypot(gx - cx, gy - cy) / (PW * 0.85)
            r = rmax * max(0, 1 - d_)
            if r > 1: A.ellipse((gx - r + (step / 2 if (gy // step) % 2 else 0), gy - r, gx + r + (step / 2 if (gy // step) % 2 else 0), gy + r), dot, 0)
    return A

def icon(kind, size=200):
    A = Art(size, size, 2); k = size / 160
    def P(pts): return [(x * k, y * k) for x, y in pts]
    if kind == 'moon':
        A.ellipse((20 * k, 14 * k, 140 * k, 134 * k), (255, 214, 90), 6)
        A.ellipse((58 * k, 0, 168 * k, 120 * k), WHITE, 6)
        A.ellipse((70 * k, 4 * k, 160 * k, 116 * k), WHITE, 0)
    elif kind == 'ketupat':
        A.poly(P([(80, 8), (152, 70), (80, 132), (8, 70)]), (118, 190, 90), 6)
        for t in (-1, 0, 1):
            A.line(P([(80 + t * 22 - 40, 70 - 50), (80 + t * 22 + 40, 70 + 50)]), (60, 130, 60), 4)
            A.line(P([(80 + t * 22 + 40, 70 - 50), (80 + t * 22 - 40, 70 + 50)]), (60, 130, 60), 4)
        A.poly(P([(80, 8), (152, 70), (80, 132), (8, 70)]), None, 6)
        A.line(P([(80, 132), (80, 156)]), INK, 5); A.line(P([(72, 132), (68, 154)]), INK, 4); A.line(P([(88, 132), (92, 154)]), INK, 4)
    elif kind == 'laptop':
        A.rrect((24 * k, 22 * k, 136 * k, 108 * k), 8, (84, 94, 128), 6)
        for i, w_ in enumerate((70, 50, 60)): A.line(P([(40, 44 + i * 18), (40 + w_, 44 + i * 18)]), (190, 210, 255), 5)
        A.poly(P([(8, 112), (152, 112), (140, 132), (20, 132)]), (172, 178, 194), 6)
    return A.finish()

def cal_page(title, line2, kind, hdr=(214, 80, 80), w=470, h=560):
    A = Art(w + 30, h + 30, 2)
    A.rrect((16, 22, w + 10, h + 14), 22, (0, 0, 0, 70), 0)
    A.rrect((6, 6, w, h), 22, WHITE, 7); A.rrect((6, 6, w, 120), 22, hdr, 7); A.rrect((6, 80, w, 120), 0, hdr, 0); A.line([(7, 120), (w - 1, 120)], INK, 7)
    for x in (130, w - 130): A.rrect((x - 10, -8, x + 10, 40), 8, INK, 0)
    A.text(((w + 6) / 2, 66), title, cf('ExtraBold', 54), WHITE, 'mm')
    A.paste(icon(kind, 220), ((w - 220) / 2 + 4, 160))
    A.text(((w + 6) / 2, 470), line2, cf('ExtraBold', 64), INK, 'mm')
    return A.finish()
PAGES = [cal_page('RAMADAN', '2024', 'moon'), cal_page('HARI RAYA', 'Syawal', 'ketupat', (60, 150, 100)),
         cal_page('KERJA', 'Sibuk...', 'laptop', (70, 110, 190)), cal_page('RAMADAN', '2025', 'moon'), cal_page('RAMADAN', '2026', 'moon')]
FLIPS = [1.4, 2.7, 4.0, 5.3]
DOTS = text_sprite(['...'], 80, INK, 'ExtraBold')

BG2 = halftone((196, 226, 248), (165, 205, 238)).finish()
MINI_OPEN = scaled(bust(dict(eyes='open', brows='neutral', mouth='small')), 0.55)
MINI_BLINK = scaled(bust(dict(eyes='closed', brows='neutral', mouth='small')), 0.55)
def scene2(t):
    tt = t - CUTS[1]
    p = BG2.copy()
    for i in range(len(PAGES) - 1, -1, -1):
        fl = FLIPS[i] if i < len(FLIPS) else 99
        if tt >= fl + 0.5: continue
        pg = PAGES[i]
        if tt >= fl:
            k = ease_io((tt - fl) / 0.5)
            pg = pg.rotate(24 * k, expand=True, resample=Image.BICUBIC)
            put(p, pg, 640 - 480 * k, 440 - 330 * k, 1 - k, 1 - 0.15 * k)
        else:
            put(p, pg, 640, 440, 1, 1, *wob(tt, i, 1.5))
    put(p, MINI_BLINK if (tt % 2.8) < 0.14 else MINI_OPEN, 215, 760 + math.sin(tt * 2) * 3)
    th = appear(tt, 0.7)
    if tt > 0.7:
        put(p, thought(DOTS, 'bl', 24), 285 - 65 * 0.7 * th[1], 410, th[0], 0.7 * th[1])
    if tt < 3.6: c = appear(tt, 0.3); put(p, caption('Ramadan berlalu... Hari Raya tiba, kerja pun sibuk.', 600), 350, 90, c[0], c[1])
    else: c = appear(tt, 3.7); put(p, caption('Tahun demi tahun... Aisyah terlupa untuk ganti puasanya.', 640), 370, 90, c[0], c[1])
    return p

# ---- scene 3: insaf at night
def bg_night():
    A = Art(PW, PH, 2, (38, 46, 96, 255))
    A.rrect((-20, 760, PW + 20, PH + 20), 0, (62, 52, 78), 7)
    window(A, (640, 70, 960, 400))
    A.ellipse((690, 80, 800, 190), (255, 240, 180, 60), 0)
    for xs in (610, 925):
        A.poly([(xs, 50), (xs + 80, 50), (xs + 62, 430), (xs + 4, 430)], (98, 150, 150), 6)
    # sejadah
    A.poly([(230, 800), (790, 800), (850, 930), (170, 930)], (58, 160, 112), 7)
    A.poly([(262, 812), (758, 812), (806, 916), (214, 916)], None, 5)
    A.line([(270, 826), (750, 826)], (230, 210, 120), 5)
    # standing lamp
    A.line([(110, 330), (110, 760)], INK, 14); A.line([(110, 330), (110, 760)], (120, 100, 80), 8)
    A.poly([(60, 250), (160, 250), (190, 336), (30, 336)], (255, 214, 90), 6)
    A.ellipse((60, 756, 160, 790), (120, 100, 80), 6)
    A = A
    return A.finish()
BG3 = bg_night()
LOW_SAD = scaled(bust(dict(eyes='sad', brows='sad', mouth='sad'), lower=True, hands='lap', size=(700, 1000)), 0.66)
LOW_BLINK = scaled(bust(dict(eyes='closed', brows='sad', mouth='sad'), lower=True, hands='lap', size=(700, 1000)), 0.66)

def ledger():
    A = Art(420, 300, 2)
    A.poly([(14, 40), (206, 24), (206, 270), (14, 284)], WHITE, 6); A.poly([(214, 24), (406, 40), (406, 284), (214, 270)], WHITE, 6)
    A.line([(210, 22), (210, 272)], INK, 6)
    for i in range(5): A.line([(34, 80 + i * 38), (184, 70 + i * 38)], (170, 180, 210), 4); A.line([(236, 70 + i * 38), (386, 80 + i * 38)], (170, 180, 210), 4)
    A.text((112, 56), 'HUTANG', cf('ExtraBold', 34), (214, 60, 60), 'mm')
    A.text((310, 66), '7 hari', cf('ExtraBold', 46), INK, 'mm')
    A.poly([(262, 150), (350, 150), (350, 220), (262, 220)], None, 0)
    A.text((310, 180), 'puasa', cf('Bold', 38), INK, 'mm')
    A.line([(262, 214), (356, 214)], (214, 60, 60), 7)
    return A.finish()
LEDGER = ledger()
def scene3(t):
    tt = t - CUTS[2]
    p = BG3.copy()
    bob = math.sin(tt * 1.7) * 3
    spr = LOW_BLINK if (tt % 3.4) < 0.16 else LOW_SAD
    sx, sy = 500 - spr.width / 2, PH - spr.height + 120 + bob
    p.alpha_composite(spr, (int(sx), int(sy)))
    if tt > 0.8:                                                                 # tears roll down
        ph = ((tt - 0.8) % 1.5) / 1.5
        for sxn in (-1, 1):
            put(p, _tear(), sx + (350 + sxn * 64) * 0.66, sy + (426 + 120 * ph) * 0.66, (1 - ph) * 0.95, 0.9)
    if tt < 4.4:
        c = appear(tt, 0.3); put(p, caption('Lama-kelamaan, hati mula rasa insaf...', 560), 330, 70, c[0], c[1])
        th = appear(tt, 1.7)
        if tt > 1.7: put(p, thought(LEDGER, 'br', 24), 300 + 65 * 0.62 * th[1], 330, th[0], 0.62 * th[1], *wob(tt, 5, 1.5))
    else:
        c = appear(tt, 4.7); put(p, speech('Rupanya... puasa itu hutang aku dengan Allah.', 440, 36, 'br'), 330, 260, c[0], c[1])
    return p
def _tear():
    A = Art(40, 50, 2); drop(A, 20, 26, 0.9); return A.finish()

# ---- scene 4: she works it out
BG4 = halftone((252, 232, 196), (240, 208, 150)).finish()
THINK_OPEN = scaled(bust(dict(eyes='open', brows='up', mouth='small'), hands='chin'), 0.72)
THINK_BLINK = scaled(bust(dict(eyes='closed', brows='up', mouth='small'), hands='chin'), 0.72)
def calc_sprite(rows=4):
    A = Art(470, 330, 2)
    A.text((235, 34), 'Hutang puasa:', cf('Bold', 34), INK, 'mm')
    lines = [("Qada' 7 hari", INK), ('+ fidyah lewat', (190, 60, 60)), ('7 x RM4 x 2 tahun', INK)]
    for i, (l, col) in enumerate(lines[:max(0, rows - 1)]): A.text((235, 92 + i * 50), l, cf('ExtraBold', 38), col, 'mm')
    if rows >= 4:
        A.rrect((60, 236, 410, 316), 22, (255, 232, 140), 6)
        A.text((235, 276), '= RM56', cf('ExtraBold', 58), INK, 'mm')
    return A.finish()
CALCS = {r: calc_sprite(r) for r in (2, 3, 4)}
def scene4(t):
    tt = t - CUTS[3]
    p = BG4.copy()
    put(p, THINK_BLINK if (tt % 3.2) < 0.15 else THINK_OPEN, 320, 650 + math.sin(tt * 1.8) * 3)
    th = appear(tt, 1.1)
    if tt > 1.1:
        rows = min(4, 2 + int((tt - 1.2) / 0.7))
        put(p, thought(CALCS[rows], 'bl', 28), 700 - 65 * th[1], 360, th[0], th[1], *wob(tt, 7, 1.5))
    if tt < 3.8:
        c = appear(tt, 0.3); put(p, caption('Dia tahu... hutang dengan Allah mesti dilunaskan.', 580), 345, 80, c[0], c[1])
    else:
        c = appear(tt, 3.9); put(p, caption("Qada' puasa, dan bayar fidyah kerana terlewat.", 600), 355, 80, c[0], c[1])
    if tt > 5.6:
        c = appear(tt, 5.6); put(p, speech('Boleh bayar online tak ya?', 380, 36, 'bl'), 740, 790, c[0], c[1])
    return p

# ---- scene 5: the website on her phone
BG5 = halftone((200, 236, 226), (168, 218, 204), rmax=11).finish()
SCR_W, SCR_H = B.SCR_W, B.SCR_H
PHONE_W, PHONE_H = SCR_W + 36, SCR_H + 36
def phone_body():
    A = Art(PHONE_W + 40, PHONE_H + 40, 2)
    A.rrect((24, 34, PHONE_W + 14, PHONE_H + 24), 62, (0, 0, 0, 70), 0)
    A.rrect((10, 10, PHONE_W + 6, PHONE_H + 6), 62, (30, 34, 46), 8)
    return A.finish()
PHONE = phone_body()
SIM = [(2.6, 0, None), (3.8, 1, (580, 990)), *[(4.6 + j * 0.3, 2 + j, (1001, 1266)) for j in range(6)], (6.9, 8, (1001, 1518))]
def url_bar(txt, caret):
    k = ('url', txt, caret)
    if k not in _cache:
        A = Art(350, 56, 2); A.rrect((4, 4, 346, 52), 24, WHITE, 5)
        A.text((22, 29), ('\U0001f512' if False else '') + txt + ('|' if caret else ''), cf('SemiBold', 24), INK, 'lm')
        _cache[k] = A.finish()
    return _cache[k]
LOOK_OPEN = scaled(bust(dict(eyes='open', brows='up', mouth='small')), 0.62)
LOOK_WIDE = scaled(bust(dict(eyes='wide', brows='up', mouth='o')), 0.62)
LOOK_HAPPY = scaled(bust(dict(eyes='happy', brows='neutral', mouth='big')), 0.62)
def burst(w=380, h=250, col=(255, 224, 90)):
    A = Art(w, h, 2); pts = []
    n = 14
    for i in range(n * 2):
        a = math.pi * i / n; r = 1.0 if i % 2 == 0 else 0.72
        pts.append((w / 2 + (w / 2 - 10) * r * math.cos(a), h / 2 + (h / 2 - 10) * r * math.sin(a)))
    A.poly(pts, col, 6)
    return A.finish()
BURST = burst()
RM56 = text_sprite(['RM56'], 86, INK, 'ExtraBold')
def scene5(t):
    tt = t - CUTS[4]
    p = BG5.copy()
    spr = LOOK_HAPPY if tt > 7.4 else (LOOK_WIDE if 3.0 < tt < 3.9 else LOOK_OPEN)
    put(p, spr, 205, 800 + math.sin(tt * 1.8) * 3)
    px, py = 775, 482
    put(p, PHONE, px, py)
    idx = None
    for a_, i_, _ in SIM:
        if tt >= a_: idx = i_
    sx0, sy0 = px - SCR_W / 2, py - SCR_H / 2
    if idx is None:
        scr = Image.new('RGBA', (SCR_W, SCR_H), (255, 255, 255, 255)); m = B.UI_SHOTS[0].getchannel('A'); scr.putalpha(m)
        prog = clamp((tt - 1.9) / 0.7)
        d = ImageDraw.Draw(scr); d.rectangle((0, 90, int(SCR_W * prog), 96), fill=(6, 107, 227))
        p.alpha_composite(scr, (int(sx0), int(sy0)))
    else:
        p.alpha_composite(B.UI_SHOTS[idx], (int(sx0), int(sy0)))
    if tt < 3.4:                                                                  # typing the address
        nchar = int(clamp((tt - 0.4) / 0.07) ); txt = 'bayarfidyahonline.com'[:nchar] if True else ''
        nchar = min(21, int(max(0, tt - 0.4) / 0.08)); txt = 'bayarfidyahonline.com'[:nchar]
        a = clamp((tt - 0.1) / 0.3) * clamp((3.4 - tt) / 0.3)
        put(p, url_bar(txt, int(tt * 3) % 2 == 0), px, sy0 + 40, a)
    # tap ripples
    lay = Image.new('RGBA', (PW, PH), (0, 0, 0, 0)); d = ImageDraw.Draw(lay)
    for a_, i_, pos in SIM:
        if pos is None: continue
        k = (tt - a_ + 0.12) / 0.5
        if 0 <= k <= 1:
            cx, cy = sx0 + pos[0] * SCR_W / 1170, sy0 + pos[1] * SCR_W / 1170
            r = 16 + 22 * k
            d.ellipse((cx - r, cy - r, cx + r, cy + r), fill=(6, 107, 227, int(90 * (1 - k))), outline=(6, 107, 227, int(220 * (1 - k))), width=4)
    p.alpha_composite(lay)
    if tt > 7.0:
        k = appear(tt, 7.0, 0.5)
        put(p, BURST, 300, 320, k[0], 0.98 * k[1], *wob(tt, 9, 2))
        put(p, RM56, 300, 320, k[0], 0.72 * k[1])
    c = appear(tt, 0.3)
    put(p, caption('Aisyah mencari di internet... dan jumpa bayarfidyahonline.com', 420), 280, 110, c[0], c[1])
    if tt > 7.8:
        k = appear(tt, 7.8); put(p, speech('Mudahnya! Terus boleh kira.', 340, 34, 'bl'), 250, 560, k[0], k[1])
    return p

# ---- scene 6: relief
def rays():
    A = Art(PW, PH, 2, (255, 238, 196, 255)); cx, cy = PW / 2, 520
    n = 28
    for i in range(n):
        if i % 2: continue
        a0, a1 = 2 * math.pi * i / n, 2 * math.pi * (i + 1) / n
        A.poly([(cx, cy), (cx + 1500 * math.cos(a0), cy + 1500 * math.sin(a0)), (cx + 1500 * math.cos(a1), cy + 1500 * math.sin(a1))], (255, 224, 150), 0)
    return A.finish()
BG6 = rays()
HAPPY = scaled(bust(dict(eyes='happy', brows='neutral', mouth='big'), hands='chest'), 0.76)
HAPPY_B = scaled(bust(dict(eyes='closed', brows='neutral', mouth='big'), hands='chest'), 0.76)
def receipt():
    A = Art(420, 500, 2)
    A.rrect((16, 22, 410, 492), 24, (0, 0, 0, 70), 0)
    A.rrect((6, 6, 404, 480), 24, WHITE, 7)
    A.ellipse((150, 28, 266, 144), (70, 190, 120), 6)
    A.line([(176, 88), (200, 112), (244, 62)], WHITE, 14)
    A.text((205, 186), 'Pembayaran berjaya', cf('ExtraBold', 34), INK, 'mm')
    A.text((205, 258), 'RM56.00', cf('ExtraBold', 74), (6, 107, 227), 'mm')
    A.line([(50, 312), (360, 312)], (210, 216, 232), 4)
    A.text((205, 352), '7 hari x RM4 x 2 tahun', cf('Medium', 26), (90, 105, 130), 'mm')
    A.rrect((70, 392, 340, 454), 30, (234, 243, 254), 0)
    A.text((205, 424), 'Resit dihantar ke emel', cf('Bold', 28), (6, 107, 227), 'mm')
    return A.finish()
RECEIPT = receipt()
def scene6(t):
    tt = t - CUTS[5]
    p = BG6.copy()
    put(p, HAPPY_B if (tt % 3.0) < 0.14 else HAPPY, 345, 640 + math.sin(tt * 2.2) * 4)
    r = appear(tt, 1.0, 0.55)
    if tt > 1.0: put(p, RECEIPT, 790, 560, r[0], r[1], *wob(tt, 11, 1.2))
    for i, (sx, sy, sr) in enumerate(((600, 250, 26), (940, 330, 20), (130, 340, 22), (560, 700, 18), (900, 860, 22), (90, 560, 16))):
        k = clamp((tt - 1.3 - i * 0.12) / 0.3)
        if k > 0:
            A = Art(100, 100, 2); star(A, 50, 50, sr * (0.8 + 0.3 * math.sin(tt * 5 + i)), (255, 255, 255)); A.ellipse((0, 0, 0, 0), None, 0)
            put(p, A.finish(), sx, sy, k)
    if tt < 3.6: c = appear(tt, 0.3); put(p, caption('Alhamdulillah... satu hutang selesai.', 540), 320, 70, c[0], c[1])
    else:
        c = appear(tt, 3.7); put(p, speech("Lega! Lepas ni, qada' puasa 7 hari pula.", 460, 36, 'br'), 330, 190, c[0], c[1])
    return p

SCENES = [scene1, scene2, scene3, scene4, scene5, scene6]

# ------------------------------------------------------------------ page composition
def rounded_mask():
    m = Image.new('L', (PW, PH), 0); ImageDraw.Draw(m).rounded_rectangle((0, 0, PW - 1, PH - 1), 26, fill=255); return m
PMASK = rounded_mask()
def border_img():
    A = Art(PW + 20, PH + 20, 2)
    A.rrect((12, 12, PW + 4, PH + 4), 26, None, 10)
    return A.finish()
PBORDER = border_img()
def panel_shadow():
    sh = Image.new('RGBA', (PW + 120, PH + 120), (0, 0, 0, 0))
    ImageDraw.Draw(sh).rounded_rectangle((60, 78, 60 + PW, 78 + PH), 26, fill=(20, 40, 90, 70))
    return sh.filter(ImageFilter.GaussianBlur(18))
PSHADOW = panel_shadow()

def scene_index(t):
    i = 0
    for k, c in enumerate(CUTS[:-1]):
        if t >= c: i = k
    return i

def panel_at(t, i):
    p = SCENES[i](t)
    tt = t - CUTS[i]
    z = 1.0 + 0.03 * clamp(tt / (CUTS[i + 1] - CUTS[i]))
    if z > 1.002:
        w, h = int(PW / z), int(PH / z)
        p = p.crop(((PW - w) // 2, (PH - h) // 2, (PW - w) // 2 + w, (PH - h) // 2 + h)).resize((PW, PH), Image.BILINEAR)
    p.putalpha(Image.composite(p.getchannel('A'), Image.new('L', (PW, PH), 0), PMASK))
    return p

PILL_URL = S5.PILL
def outro(f, t):
    s0 = CUTS[-1] + 0.15
    a, b, sc_ = life(t, s0, DUR + 1)
    fnt = font('Inter-SemiBold', 26); lab = 'BAYAR FIDYAH ONLINE'; w = int(fnt.getlength(lab)) + 44
    lay = layer(); d = ImageDraw.Draw(lay)
    d.rounded_rectangle((W / 2 - w / 2, Y(0), W / 2 + w / 2, Y(48)), 24, fill=TINT + (255,)); d.text((W / 2, Y(24)), lab, font=fnt, fill=BLUE + (255,), anchor='mm')
    f.alpha_composite(alpha_img(lay, a))
    for i, ln in enumerate(['Jangan Tangguh,', 'Puasa Hutang kita', 'Dengan Allah']):
        ka, kb, ks = life(t, s0 + 0.2 + i * 0.3, DUR + 1)
        place(f, sprite(ln, H2, grad='green' if i == 2 else None), W / 2, Y(220 + i * 100), ka, ks, kb)
    pa = life(t, s0 + 1.3, DUR + 1)[0]
    x = max(0, t - s0 - 1.3)
    sp = 1 - math.exp(-x * 9) * math.cos(x * 20) if t >= s0 + 1.3 else 0
    place(f, PILL_URL, W / 2, Y(620), pa, max(0.01, sp))
    la, lb, _ = life(t, s0 + 1.9, DUR + 1)
    place(f, sprite('Platform oleh', TINY, GREY), W / 2, Y(790), la, 1, lb)
    place(f, B.LOGO, W / 2, Y(880), la, 1, lb)
    na, nb, _ = life(t, s0 + 2.4, DUR + 1)
    place(f, sprite('Kisah ilustrasi. Watak Aisyah ialah watak rekaan.', font('Inter-Medium', 24), GREY), W / 2, Y(968), na, 1, nb)

def render(t):
    f = B.bg(t)
    if t < CUTS[-1] + 0.4:
        i = scene_index(t) if t < CUTS[-1] else len(SCENES) - 1
        nxt = t - (CUTS[i + 1] - SWIPE) if i + 1 < len(CUTS) else -1
        offs = [(i, 0)]
        if 0 <= nxt and i + 1 < len(SCENES): offs = [(i, -int(PW * 0.5 * ease_io(nxt / SWIPE))), (i + 1, int(PW * (1 - ease_io(nxt / SWIPE))) + 30)]
        if t >= CUTS[-1]: offs = [(len(SCENES) - 1, -int(PW * ease_io((t - CUTS[-1]) / SWIPE)))]
        for si, dx in offs:
            tt_ = t if si == i or t >= CUTS[-1] else max(t, CUTS[si])
            f.alpha_composite(PSHADOW, (PX - 60 + dx, PY - 50))
            f.alpha_composite(panel_at(tt_, si), (PX + dx, PY))
            f.alpha_composite(PBORDER, (PX - 10 + dx, PY - 10))
    if t >= CUTS[-1]: outro(f, t)
    out = f.convert('RGB')
    fade = clamp((t - (DUR - 0.6)) / 0.6)
    if fade > 0: out = Image.blend(out, Image.new('RGB', (W, H), (248, 251, 255)), fade)
    return out

# ------------------------------------------------------------------ audio: soft piano bed + comic SFX
SR = 44100
R = np.random.default_rng(3)
def _env(n, a=0.002, d=0.08):
    t_ = np.arange(n) / SR; return np.minimum(1, t_ / a) * np.exp(-t_ / d)
def _tone(f0, f1, dur, d=0.06, harm=(1,)):
    n = int(dur * SR); t_ = np.arange(n) / SR; fr = f0 * (f1 / f0) ** (t_ / dur)
    ph = 2 * np.pi * np.cumsum(fr) / SR
    return sum(np.sin(ph * h_) / (i + 1) ** 1.4 for i, h_ in enumerate(harm)) * _env(n, 0.002, d)
def fx(name):
    if name == 'pop': return _tone(500, 900, 0.1, 0.04, (1, 2)) * 0.5
    if name == 'whoosh':
        n = int(0.34 * SR); x = R.normal(0, 1, n); c = np.cumsum(x) / np.arange(1, n + 1)            # crude low-pass
        x = (x - 6 * c) * np.sin(np.pi * np.linspace(0, 1, n)) ** 2; return x * 0.22
    if name == 'flip':
        n = int(0.2 * SR); x = np.diff(np.r_[0, R.normal(0, 1, n)]) * np.sin(np.pi * np.linspace(0, 1, n)) ** 2; return x * 0.2
    if name == 'tick': return _tone(2600, 2600, 0.02, 0.006) * 0.35
    if name == 'key': return np.diff(np.r_[0, R.normal(0, 1, int(0.02 * SR))]) * _env(int(0.02 * SR), 0.0005, 0.003) * 0.07
    if name == 'ding':
        x = np.zeros(int(1.6 * SR))
        for j, fq in enumerate((1047, 1319, 1568)):
            s_ = _tone(fq, fq, 1.1, 0.4, (1, 2)) * 0.2; i0 = int(j * 0.08 * SR); x[i0:i0 + len(s_)] += s_
        return x
    if name == 'sparkle':
        x = np.zeros(int(1.0 * SR))
        for j, fq in enumerate((2093, 2637, 3136, 3951)):
            s_ = _tone(fq, fq * 1.01, 0.5, 0.12) * 0.1; i0 = int(j * 0.07 * SR); x[i0:i0 + len(s_)] += s_
        return x
    return np.zeros(1)
def events():
    ev = []
    for i in range(1, 6): ev.append((CUTS[i] - SWIPE + 0.04, 'whoosh'))
    ev.append((CUTS[-1], 'whoosh'))
    for tt in (CUTS[0] + 2.0, CUTS[1] + 0.7, CUTS[2] + 1.7, CUTS[2] + 4.7, CUTS[3] + 1.1, CUTS[3] + 5.6, CUTS[4] + 7.8, CUTS[5] + 1.0, CUTS[5] + 3.7): ev.append((tt, 'pop'))
    for f_ in FLIPS: ev.append((CUTS[1] + f_, 'flip'))
    for a_, _, pos in SIM:
        if pos: ev.append((CUTS[4] + a_, 'tick'))
    for k in range(21): ev.append((CUTS[4] + 0.4 + k * 0.08, 'key'))
    ev.append((CUTS[4] + 7.0, 'ding')); ev.append((CUTS[5] + 1.3, 'sparkle')); ev.append((CUTS[-1] + 1.45, 'sparkle'))
    return ev
def build_audio(path):
    tmp = path[:-4] + '_music.wav'
    S5.build_audio(tmp, DUR, CUTS[1:])
    with wave.open(tmp) as w: mus = np.frombuffer(w.readframes(w.getnframes()), '<i2').reshape(-1, 2).astype(np.float32) / 32768
    n = len(mus); fxm = np.zeros(n)
    for tt, name in events():
        x = fx(name); i0 = int(tt * SR)
        if 0 <= i0 < n: fxm[i0:i0 + len(x)] += x[:n - i0]
    out = np.tanh((mus * 0.9 + fxm[:, None]) * 1.05) * 0.92
    with wave.open(path, 'wb') as w:
        w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes((out * 32767).astype('<i2').tobytes())

if __name__ == '__main__':
    if len(sys.argv) > 1:
        for ts in sys.argv[1:]: render(float(ts)).save(f'{B.SP}ka_{B.FMT}_{ts}.jpg', quality=88)
        sys.exit()
    ff = imageio_ffmpeg.get_ffmpeg_exe()
    build_audio(WAV)
    p = subprocess.Popen([ff, '-y', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f'{W}x{H}', '-r', str(FPS), '-i', '-',
                          '-i', WAV, '-map', '0:v', '-map', '1:a', '-c:v', 'libx264', '-preset', 'medium', '-crf', '21',
                          '-pix_fmt', 'yuv420p', '-c:a', 'aac', '-b:a', '192k', '-shortest', '-movflags', '+faststart', OUT],
                         stdin=subprocess.PIPE, stderr=subprocess.DEVNULL)
    for i in range(N): p.stdin.write(render(i / FPS).tobytes())
    p.stdin.close(); p.wait(); print('done', OUT)
