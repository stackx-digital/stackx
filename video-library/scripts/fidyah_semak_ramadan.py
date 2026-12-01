"""Video 'Semak sebelum Ramadan' (checklist + simulasi kalkulator di laman web, ~28s fast cut) from the maroon 'Ramadan dah nak dekat' poster angle.
Apple-style light brand background (same as 'Tak pernah terlambat'), laid out in the Meta safe box.
FMT=916 (1080x1920 Reels/Stories) or FMT=45 (1080x1350 Feed).
Usage: FMT=916 python3 fidyah_semak_ramadan.py [preview seconds ...]"""
import math, sys, subprocess
import numpy as np
from PIL import Image, ImageDraw, ImageFilter
import imageio_ffmpeg
import fidyah_meta_ads as B
from fidyah_meta_ads import (W, H, FPS, Y, sprite, place, life, layer, alpha_img, font, clamp, ease_out, ease_io,
                             BLUE, SKY, NAVY, GREY, PURE, LINE, TINT, H2, BIG, TINY, wrap, CAP)

DUR = 28.5
N = int(FPS * DUR)
OUT = B.SP + f'semak_ramadan_{B.FMT}.mp4'
WAV = B.SP + 'music_semak_ramadan.wav'
CUT = [0, 3.0, 16.0, 23.2]          # hook, checklist, calculator simulation, outro
GOLD = (242, 190, 92)

def top_pill(f, a, s='BAYAR FIDYAH ONLINE'):
    fnt = font('Inter-SemiBold', 26)
    w = int(fnt.getlength(s)) + 44
    lay = layer(); d = ImageDraw.Draw(lay)
    d.rounded_rectangle((W / 2 - w / 2, Y(0), W / 2 + w / 2, Y(48)), 24, fill=TINT + (255,))
    d.text((W / 2, Y(24)), s, font=fnt, fill=BLUE + (255,), anchor='mm')
    f.alpha_composite(alpha_img(lay, a))

# ---------- 1. hook: the moon over Ramadan ----------
def moon(size=240):
    im = Image.new('RGBA', (size + 40, size + 40), (0, 0, 0, 0))
    big = Image.new('L', (size * 4, size * 4), 0); d = ImageDraw.Draw(big)
    d.ellipse((0, 0, size * 4 - 1, size * 4 - 1), fill=255)
    d.ellipse((size * 1.1, -size * 0.25, size * 4.1, size * 3.75), fill=0)             # bite out of the disc -> crescent
    m = big.resize((size, size), Image.LANCZOS)
    k = np.clip(np.linspace(0, 1, size)[None, :, None] * 0.5 + np.linspace(0, 1, size)[:, None, None] * 0.5, 0, 1)
    col = (np.array(BLUE) * (1 - k) + np.array(SKY) * k).astype('uint8')
    c = Image.fromarray(np.broadcast_to(col, (size, size, 3)).copy()).convert('RGBA'); c.putalpha(m)
    im.alpha_composite(c, (20, 20))
    d2 = ImageDraw.Draw(im); sx, sy = size * 0.82 + 20, size * 0.3 + 20                   # small gold star
    pts = []
    for i in range(10):
        ang = -math.pi / 2 + i * math.pi / 5; r = 26 if i % 2 == 0 else 11
        pts.append((sx + r * math.cos(ang), sy + r * math.sin(ang)))
    d2.polygon(pts, fill=GOLD + (255,))
    return im
MOON = moon()
def scene_hook(f, t):
    e = CUT[1] + 0.3
    a, b, s = life(t, 0.0, e, fin=0.6, fout=0.4)
    top_pill(f, a)
    sway = math.sin(t * 1.6) * 6
    place(f, MOON, W / 2, Y(230) + sway, a, s, b)
    place(f, sprite('Ramadan', BIG), W / 2, Y(500), a, s, b)
    ka, kb, ks = life(t, 0.3, e, fin=0.5, fout=0.4)
    place(f, sprite('dah nak dekat.', BIG, grad='green'), W / 2, Y(620), ka, ks, kb)
    la, lb, ls = life(t, 0.8, e, fin=0.5, fout=0.4)
    place(f, sprite('Hutang puasa dah disemak?', font('InterDisplay-SemiBold', 50), GREY), W / 2, Y(790), la, ls, lb)

# ---------- 2. the checklist ----------
CARD_W, CARD_H = 900, 250
def card_bg():
    im = Image.new('RGBA', (CARD_W + 60, CARD_H + 70), (0, 0, 0, 0))
    sh = Image.new('RGBA', im.size, (0, 0, 0, 0))
    ImageDraw.Draw(sh).rounded_rectangle((30, 44, 30 + CARD_W, 44 + CARD_H), 38, fill=(15, 40, 80, 40))
    im.alpha_composite(sh.filter(ImageFilter.GaussianBlur(14)))
    ImageDraw.Draw(im).rounded_rectangle((30, 30, 30 + CARD_W, 30 + CARD_H), 38, fill=PURE, outline=LINE, width=2)
    return im
CARD = card_bg()
QS = [(["Ada puasa yang", 'belum diganti?'], "Qada' dahulu sebelum Ramadan tiba", 3.3),
      (["Qada' tertangguh melepasi", 'Ramadan lepas?'], 'Fidyah berganda ikut bilangan tahun', 7.4),
      (['Ada keluarga uzur atau', 'yang telah tiada?'], 'Fidyah boleh dibayar bagi pihak mereka', 11.5)]
QF = font('InterDisplay-Bold', 42)
def chip_img(text):
    fnt = font('Inter-SemiBold', 29); w = int(fnt.getlength(text)) + 56
    im = Image.new('RGBA', (w, 62), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    d.rounded_rectangle((0, 0, w - 1, 61), 31, fill=TINT + (255,))
    d.text((w / 2, 31), text, font=fnt, fill=BLUE + (255,), anchor='mm')
    return im
CHIPS = [chip_img(r) for _, r, _ in QS]
BADGE = {}
def badge(n, done):
    k = (n, done)
    if k not in BADGE:
        im = Image.new('RGBA', (110, 110), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
        if done:
            d.ellipse((5, 5, 104, 104), fill=BLUE + (255,))
            d.line([(32, 56), (48, 72), (80, 38)], fill=PURE + (255,), width=10, joint='curve')
        else:
            d.ellipse((5, 5, 104, 104), fill=PURE + (255,), outline=BLUE + (255,), width=7)
            d.text((55, 55), str(n), font=font('InterDisplay-Bold', 52), fill=BLUE + (255,), anchor='mm')
        BADGE[k] = im
    return BADGE[k]

def scene_check(f, t):
    s0, e = CUT[1], CUT[2] + 0.3
    a, b, s = life(t, s0, e)
    place(f, sprite('Semak sebelum Ramadan', font('Inter-SemiBold', 36), BLUE), W / 2, Y(40), a, 1, b)
    for i, (lines, res, t0) in enumerate(QS):
        ka, kb, ks = life(t, t0, e, fin=0.5)
        if ka <= 0.01: continue
        y0 = 110 + i * 285                                           # card top inside the 1000px box
        place(f, CARD, W / 2, Y(y0 + CARD_H / 2), ka, ks, kb)
        left = W / 2 - CARD_W / 2
        done = t >= t0 + 1.1
        pulse = 1 + (0.18 * math.sin(clamp((t - t0 - 1.1) / 0.35) * math.pi) if done else 0)
        place(f, badge(i + 1, done), left + 92, Y(y0 + 100), ka, pulse, kb)
        for j, ln in enumerate(lines):
            spr = sprite(ln, QF, NAVY)
            place(f, spr, left + 170 + spr.width / 2 - 40, Y(y0 + 66 + j * 54), ka, 1, kb)
        ca, cb, cs = life(t, t0 + 1.2, e, fin=0.5)
        ch = CHIPS[i]
        place(f, ch, left + 170 + ch.width / 2 - 4 + (1 - ca) * 40, Y(y0 + 196), ca, cs, cb)

# ---------- 3. simulation of the real calculator (mobile view of bayarfidyahonline.com) ----------
SCR_W, SCR_H, UI_SC = B.SCR_W, B.SCR_H, B.UI_SC
# (seconds after the scene starts, screenshot index, tap position in the 1170x2532 screenshot)
SIM_TAPS = [(1.0, 1, (580, 990)),                                          # pick the category: Lewat qada' puasa
            *[(1.8 + j * 0.32, 2 + j, (1001, 1266)) for j in range(6)],    # days 2 -> 7
            (4.1, 8, (1001, 1518)), (4.75, 9, (1001, 1518))]                # delay multiplier 1 -> 2 -> 3 years
def phone_sim(f, t, a, b, X, Y_, s0):
    if a <= 0.01: return
    lay = layer(); d = ImageDraw.Draw(lay)
    rise = int(110 * (1 - ease_out((t - s0) / 0.6)))
    x0, y0 = X, Y_ + rise
    x1, y1 = x0 + SCR_W + 32, y0 + SCR_H + 32
    d.rounded_rectangle((x0 + 8, y0 + 24, x1 + 8, y1 + 24), 62, fill=(15, 40, 80, 30))
    d.rounded_rectangle((x0, y0, x1, y1), 62, fill=(18, 24, 36, 255), outline=(60, 70, 90, 255), width=5)
    idx = 0
    for tt, i, _ in SIM_TAPS:
        if t >= s0 + tt: idx = i
    lay.alpha_composite(B.UI_SHOTS[idx], (x0 + 16, y0 + 16))
    d = ImageDraw.Draw(lay)
    for tt, i, (px, py) in SIM_TAPS:
        k = (t - s0 - tt + 0.12) / 0.5
        if 0 <= k <= 1:
            cx, cy = x0 + 16 + px * UI_SC, y0 + 16 + py * UI_SC
            r = 16 + 20 * k
            d.ellipse((cx - r, cy - r, cx + r, cy + r), fill=(6, 107, 227, int(90 * (1 - k))), outline=(6, 107, 227, int(210 * (1 - k))), width=3)
    if b > 0.3: lay = lay.filter(ImageFilter.GaussianBlur(b * 0.5))
    f.alpha_composite(alpha_img(lay, a))

SIM_STEPS = [('1', 'Pilih kategori', "Lewat qada' puasa", 1.0), ('2', 'Masukkan hari', '7 hari ditinggalkan', 1.8),
             ('3', 'Tambah gandaan', 'Lewat 3 tahun', 4.1)]
def scene_calc(f, t):
    s0, e = CUT[2], CUT[3] + 0.3
    a, b, s = life(t, s0, e)
    place(f, sprite('Kira di laman web', font('Inter-SemiBold', 36), BLUE), 330, Y(40), a, 1, b)
    pa, pb, _ = life(t, s0, e, fin=0.6)
    phone_sim(f, t, pa, pb, 610, Y(100), s0)
    hf, sf = font('InterDisplay-Bold', 40), font('Inter-Medium', 27)
    for i, (n, ttl, sub, st) in enumerate(SIM_STEPS):
        sa, sb, _ = life(t, s0 + st - 0.2, e, fin=0.6)
        if sa <= 0.01: continue
        y = Y(170 + i * 175)
        lay = layer(); d = ImageDraw.Draw(lay)
        d.ellipse((50, y, 114, y + 64), fill=BLUE + (255,))
        d.text((82, y + 32), n, font=CAP, fill=PURE + (255,), anchor='mm')
        d.text((134, y + 2), ttl, font=hf, fill=NAVY + (255,), anchor='lt')
        d.text((134, y + 56), sub, font=sf, fill=GREY + (255,), anchor='lt')
        f.alpha_composite(alpha_img(lay, sa))
    ra, rb, rs = life(t, s0 + 5.2, e, fin=0.5)
    place(f, sprite('Jumlah fidyah', font('Inter-Medium', 32), GREY), 250, Y(720), ra, 1, rb)
    place(f, sprite('RM84', font('InterDisplay-Bold', 130), grad='green'), 250, Y(810), ra, rs, rb)
    place(f, sprite('7 hari × RM4 × 3 tahun', font('Inter-Medium', 28), GREY), 250, Y(900), ra, 1, rb)

# ---------- 4. outro ----------
def url_pill():
    fnt = font('InterDisplay-Bold', 46); s_ = 'www.bayarfidyahonline.com'
    w = int(fnt.getlength(s_)) + 90
    im = Image.new('RGBA', (w, 104), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    d.rounded_rectangle((0, 0, w - 1, 103), 52, fill=BLUE)
    d.text((w / 2, 52), s_, font=fnt, fill=PURE, anchor='mm')
    return im
PILL = url_pill()
def scene_outro(f, t):
    s0 = CUT[3]
    a, b, s = life(t, s0, DUR + 1)
    top_pill(f, a)
    for i, ln in enumerate(['Jangan Tangguh,', 'Puasa Hutang kita', 'Dengan Allah']):
        ka, kb, ks = life(t, s0 + 0.15 + i * 0.25, DUR + 1)
        place(f, sprite(ln, H2, grad='green' if i == 2 else None), W / 2, Y(220 + i * 100), ka, ks, kb)
    pa = life(t, s0 + 1.1, DUR + 1)[0]
    x = max(0, t - s0 - 1.1)
    sp = 1 - math.exp(-x * 9) * math.cos(x * 20) if t >= s0 + 1.1 else 0
    place(f, PILL, W / 2, Y(620), pa, max(0.01, sp))
    la, lb, _ = life(t, s0 + 1.7, DUR + 1)
    place(f, sprite('Platform oleh', TINY, GREY), W / 2, Y(790), la, 1, lb)
    place(f, B.LOGO, W / 2, Y(880), la, 1, lb)

def render(t):
    f = B.bg(t)
    if t < CUT[1] + 0.4: scene_hook(f, t)
    if CUT[1] - 0.1 <= t < CUT[2] + 0.4: scene_check(f, t)
    if CUT[2] - 0.1 <= t < CUT[3] + 0.4: scene_calc(f, t)
    if t >= CUT[3] - 0.1: scene_outro(f, t)
    out = f.convert('RGB')
    fade = clamp((t - (DUR - 0.6)) / 0.6)
    if fade > 0: out = Image.blend(out, Image.new('RGB', (W, H), (248, 251, 255)), fade)
    return out

if __name__ == '__main__':
    if len(sys.argv) > 1:
        for ts in sys.argv[1:]: render(float(ts)).save(f'{B.SP}sr_{B.FMT}_{ts}.jpg', quality=85)
        sys.exit()
    ff = imageio_ffmpeg.get_ffmpeg_exe()
    p = subprocess.Popen([ff, '-y', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f'{W}x{H}', '-r', str(FPS), '-i', '-',
                          '-i', WAV, '-map', '0:v', '-map', '1:a', '-c:v', 'libx264', '-preset', 'medium', '-crf', '21',
                          '-pix_fmt', 'yuv420p', '-c:a', 'aac', '-b:a', '192k', '-shortest', '-movflags', '+faststart', OUT],
                         stdin=subprocess.PIPE, stderr=subprocess.DEVNULL)
    for i in range(N): p.stdin.write(render(i / FPS).tobytes())
    p.stdin.close(); p.wait(); print('done', OUT)
