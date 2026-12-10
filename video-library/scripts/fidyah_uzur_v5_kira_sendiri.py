"""Framework 'anak jaga ibu bapa uzur' / Video 5 (Product aware, hook 1): "RM120 untuk satu Ramadan mak. Kira sendiri." (~25s).
Real mobile screens of the calculator (kategori Warga emas / uzur, 30 hari x RM4 = RM120), captured by tangkap_kalkulator_uzur.py.
Usage: FMT=916 python3 fidyah_uzur_v5_kira_sendiri.py [preview seconds ...]"""
import math, json
from uzur_common import *

DUR = 24.6
OUT = OUTD + f'uzur_v5_kira_sendiri_{B.FMT}.mp4'
WAV = OUTD + 'music_uzur_v5.wav'
CUT = [0, 3.8, 18.6]
UI_DIR = B.ASSETS + 'fid/ui_uzur/'
TAP = json.load(open(UI_DIR + 'tap.json'))['taps']
PLUS = TAP['plus_visible']                                       # where the + button sits on screen (1170x2532 px)

SCR_W, SCR_H = B.SCR_W, B.SCR_H
UI_SC = SCR_W / 1170
_mask = Image.new('L', (SCR_W, SCR_H), 0); ImageDraw.Draw(_mask).rounded_rectangle((0, 0, SCR_W - 1, SCR_H - 1), 46, fill=255)
def _ui(i):
    im = Image.open(UI_DIR + f'u{i:02d}.jpg').convert('RGB').resize((SCR_W, SCR_H), Image.LANCZOS).convert('RGBA'); im.putalpha(_mask); return im
UI = [_ui(i) for i in range(9)]
# (seconds after the scene starts, screenshot index, tap position or None)
SIM = [(0.5, 0, None), (2.2, 1, None),
       *[(3.5 + j * 0.9, 2 + j, PLUS) for j in range(6)],          # 5, 10, 15, 20, 25, 30 days (taps on +)
       (11.6, 8, None)]                                              # scrolled: payment options (FPX / Kad / QR)
BODY_W, BODY_H = SCR_W + 36, SCR_H + 36

def phone_body():
    im = Image.new('RGBA', (BODY_W + 40, BODY_H + 40), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    sh = Image.new('RGBA', im.size, (0, 0, 0, 0)); ImageDraw.Draw(sh).rounded_rectangle((24, 34, BODY_W + 14, BODY_H + 24), 62, fill=(15, 40, 80, 40))
    im.alpha_composite(sh.filter(ImageFilter.GaussianBlur(14)))
    d.rounded_rectangle((10, 10, BODY_W + 6, BODY_H + 6), 62, fill=(18, 24, 36, 255), outline=(60, 70, 90, 255), width=5)
    return im
PHONE = phone_body()

def scene_hook(f, t):
    e = CUT[1] + 0.3
    a, b, s = life(t, 0.0, e, fin=0.6, fout=0.4)
    top_pill(f, a)
    place(f, sprite('RM120', font('InterDisplay-Bold', 230), grad='green'), W / 2, Y(300), a, s * (1 + 0.03 * math.sin(t * 3)), b)
    ka, kb, ks = life(t, 0.6, e, fin=0.5, fout=0.4)
    place(f, sprite('untuk satu Ramadan mak.', font('InterDisplay-Bold', 66), NAVY), W / 2, Y(560), ka, ks, kb)
    la, lb, ls = life(t, 1.4, e, fin=0.5, fout=0.4)
    place(f, sprite('Kira sendiri. Kurang 1 minit.', font('InterDisplay-SemiBold', 46), GREY), W / 2, Y(690), la, ls, lb)

STEPS = [('1', 'Pilih kategori', 'Warga emas / uzur', 2.2), ('2', 'Masukkan hari', '30 hari = satu Ramadan', 3.5),
         ('3', 'Jumlah dikira', 'automatik, terus nampak', 8.6)]
def scene_sim(f, t):
    s0, e = CUT[1], CUT[2] + 0.3
    a, b, s = life(t, s0, e)
    tt = t - s0
    place(f, sprite('Kira di laman web', font('Inter-SemiBold', 36), BLUE), 330, Y(40), a, 1, b)
    lay = layer(); d = ImageDraw.Draw(lay)
    rise = int(110 * (1 - ease_out(tt / 0.6)))
    x0, y0 = 610, Y(100) + rise
    d.rounded_rectangle((x0 - 10 + 0, y0 - 10, x0 - 10 + 0, y0 - 10), 0, fill=None)
    f.alpha_composite(alpha_img(lay, 0))
    pa, pb, _ = life(t, s0, e, fin=0.6)
    lay2 = layer(); lay2.alpha_composite(PHONE, (int(x0 - 10), int(y0 - 10)))
    idx = 0
    for a_, i_, _p in SIM:
        if tt >= a_: idx = i_
    lay2.alpha_composite(UI[idx], (int(x0 + 18), int(y0 + 18)))
    d2 = ImageDraw.Draw(lay2)
    for a_, i_, pos in SIM:
        if pos is None: continue
        k = (tt - a_ + 0.15) / 0.5
        if 0 <= k <= 1:
            cx, cy = x0 + 18 + pos[0] * UI_SC, y0 + 18 + pos[1] * UI_SC
            r = 16 + 22 * k
            d2.ellipse((cx - r, cy - r, cx + r, cy + r), fill=(6, 107, 227, int(90 * (1 - k))), outline=(6, 107, 227, int(220 * (1 - k))), width=4)
    f.alpha_composite(alpha_img(lay2, pa))
    hf, sf = font('InterDisplay-Bold', 40), font('Inter-Medium', 27)
    for i, (n, ttl, sub, st) in enumerate(STEPS):
        sa, sb, _ = life(t, s0 + st - 0.2, e, fin=0.6)
        if sa <= 0.01: continue
        y = Y(170 + i * 175)
        lay3 = layer(); d3 = ImageDraw.Draw(lay3)
        d3.ellipse((50, y, 114, y + 64), fill=BLUE + (255,))
        d3.text((82, y + 32), n, font=CAP, fill=PURE + (255,), anchor='mm')
        d3.text((134, y + 2), ttl, font=hf, fill=NAVY + (255,), anchor='lt')
        d3.text((134, y + 56), sub, font=sf, fill=GREY + (255,), anchor='lt')
        f.alpha_composite(alpha_img(lay3, sa))
    ra, rb, rs = life(t, s0 + 8.7, e, fin=0.5)
    place(f, sprite('Jumlah fidyah', font('Inter-Medium', 32), GREY), 250, Y(720), ra, 1, rb)
    place(f, sprite('RM120', font('InterDisplay-Bold', 130), grad='green'), 250, Y(810), ra, rs, rb)
    place(f, sprite('30 hari × RM4', font('Inter-Medium', 28), GREY), 250, Y(900), ra, 1, rb)
    ca, cb, cs = life(t, s0 + 11.8, e, fin=0.5)
    place(f, pill('FPX · Kad · QR', font('InterDisplay-Bold', 34), TINT, BLUE, 34, 68), 250, Y(965), ca, cs, cb)

def render(t):
    f = B.bg(t)
    if t < CUT[1] + 0.4: scene_hook(f, t)
    if CUT[1] - 0.1 <= t < CUT[2] + 0.4: scene_sim(f, t)
    if t >= CUT[2] - 0.1: outro(f, t, CUT[2], DUR)
    return finish(f, t, DUR)

if __name__ == '__main__':
    run(render, DUR, OUT, WAV, 'uzur5', lambda w: music_akustik(w, DUR, [3.8, 12.0, 18.6], 12.2, 100))
