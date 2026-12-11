"""Ad set 'lewat qada' puasa' (framework Meta: 1 ad set, 1 persona, 1 angle; 3 tahap kesedaran x 2 hook = 6 video).
Persona: dewasa 25-45 yang bertangguh qada' puasa. Angle: makin lama tangguh, fidyah makin bertambah (7 hari x RM4 x tahun).
Usage: FMT=916 python3 fidyah_lq_iklan.py v1|v2|v3|v4|v5|v6 [preview seconds ...]   (FMT=45 untuk 4:5)
  v1 Problem H1  "Hutang puasa tahun lepas. Dah qada'?"       v4 Solution H2 "3 langkah langsaikan hutang puasa"
  v2 Problem H2  "Tangguh setahun lagi. Fidyah naik."         v5 Product H1  "7 hari x RM4 x 3 tahun = RM84" (kalkulator sebenar)
  v3 Solution H1 "Qada' tertangguh: qada' + fidyah"           v6 Product H2  "Dari kira hingga bayar < 3 minit"
"""
import math, sys
from uzur_common import *

TAG = sys.argv[1] if len(sys.argv) > 1 and sys.argv[1].startswith('v') else 'v1'
PREV = sys.argv[2:] if len(sys.argv) > 1 and sys.argv[1].startswith('v') else []
sys.argv = [sys.argv[0]] + PREV                       # uzur_common.run() membaca argv untuk pratonton
RED = (214, 60, 60)
GOLD, GOLD_D = (242, 190, 92), (214, 150, 40)
H1F = font('InterDisplay-Bold', 92); H2F = font('InterDisplay-Bold', 74); SUBF = font('Inter-Medium', 40)

def txt(f, t, s, st, e, y, fnt=H1F, fill=NAVY, grad=None, x=W / 2, fin=0.5, fout=0.4):
    a, b, k = life(t, st, e, fin=fin, fout=fout)
    place(f, sprite(s, fnt, fill, grad=grad), x, Y(y), a, k, b)

def sub(f, t, s, st, e, y, maxw=880, fnt=SUBF):
    a, b, _ = life(t, st, e, fin=0.5, fout=0.4)
    for j, ln in enumerate(B.wrap(s, fnt, maxw)):
        place(f, sprite(ln, fnt, GREY), W / 2, Y(y + j * 54), a, 1, b)

# ---------------- grafik ----------------
def calendar(marks, size=150, gap=14, cols=7, rows=1, done=0):
    w = cols * size + (cols - 1) * gap; h = rows * size + (rows - 1) * gap
    im = Image.new('RGBA', (w + 20, h + 20), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    for i in range(cols * rows):
        x, y = 10 + (i % cols) * (size + gap), 10 + (i // cols) * (size + gap)
        d.rounded_rectangle((x, y, x + size, y + size), 22, fill=(255, 255, 255, 255), outline=(200, 214, 236, 255), width=4)
        d.text((x + size / 2, y + size * 0.3), str(i + 1), font=font('Inter-SemiBold', int(size * 0.26)), fill=GREY + (255,), anchor='mm')
        if i < marks:
            c = RED if i >= done else (13, 148, 136)
            if i >= done:
                d.line([(x + 34, y + size * 0.52), (x + size - 34, y + size - 26)], fill=c + (255,), width=11)
                d.line([(x + size - 34, y + size * 0.52), (x + 34, y + size - 26)], fill=c + (255,), width=11)
            else:
                d.line([(x + 36, y + size * 0.72), (x + size * 0.45, y + size - 28), (x + size - 32, y + size * 0.5)], fill=c + (255,), width=12)
    return im

def bar_chart(vals, labels, hi, w=900, h=560):
    im = Image.new('RGBA', (w, h + 90), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    n = len(vals); bw = int(w / n * 0.62)
    for i, (v, lb) in enumerate(zip(vals, labels)):
        x = int(w / n * (i + 0.5)); bh = int(h * v / hi)
        d.rounded_rectangle((x - bw // 2, h - bh, x + bw // 2, h), 20, fill=(BLUE if i < n - 1 else RED) + (255,))
        d.text((x, h + 44), lb, font=font('Inter-SemiBold', 34), fill=GREY + (255,), anchor='mm')
    return im

def phone_body(SW, SH):
    bw, bh = SW + 36, SH + 36
    im = Image.new('RGBA', (bw + 40, bh + 40), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    sh = Image.new('RGBA', im.size, (0, 0, 0, 0)); ImageDraw.Draw(sh).rounded_rectangle((24, 34, bw + 14, bh + 24), 62, fill=(15, 40, 80, 40))
    im.alpha_composite(sh.filter(ImageFilter.GaussianBlur(14)))
    d.rounded_rectangle((10, 10, bw + 6, bh + 6), 62, fill=(18, 24, 36, 255), outline=(60, 70, 90, 255), width=5)
    return im
SCR_W, SCR_H = B.SCR_W, B.SCR_H
UI_SC = SCR_W / 1170
UID = B.ASSETS + 'fid/ui/'
_m = Image.new('L', (SCR_W, SCR_H), 0); ImageDraw.Draw(_m).rounded_rectangle((0, 0, SCR_W - 1, SCR_H - 1), 46, fill=255)
def _ui(i):
    im = Image.open(UID + f's{i:02d}.jpg').convert('RGB').resize((SCR_W, SCR_H), Image.LANCZOS).convert('RGBA'); im.putalpha(_m); return im
UI = {}
def ui(i):
    if i not in UI: UI[i] = _ui(i)
    return UI[i]
PHONE = None
def draw_phone(f, t, s0, e, idx_at, x0, y0, taps=()):
    """idx_at(tt) -> indeks tangkapan skrin; taps = [(masa, (px,py))] dalam koordinat skrin 1170x2532."""
    global PHONE
    if PHONE is None: PHONE = phone_body(SCR_W, SCR_H)
    pa, pb, _ = life(t, s0, e, fin=0.6)
    tt = t - s0
    rise = int(110 * (1 - ease_out(tt / 0.6)))
    lay = layer(); lay.alpha_composite(PHONE, (int(x0 - 10), int(y0 - 10 + rise)))
    lay.alpha_composite(ui(idx_at(tt)), (int(x0 + 18), int(y0 + 18 + rise)))
    d = ImageDraw.Draw(lay)
    for ts, pos in taps:
        k = (tt - ts + 0.15) / 0.5
        if 0 <= k <= 1:
            cx, cy = x0 + 18 + pos[0] * UI_SC, y0 + 18 + rise + pos[1] * UI_SC
            r = 16 + 22 * k
            d.ellipse((cx - r, cy - r, cx + r, cy + r), fill=(6, 107, 227, int(90 * (1 - k))), outline=(6, 107, 227, int(220 * (1 - k))), width=4)
    f.alpha_composite(alpha_img(lay, pa))

def coin(label, size=250):
    im = Image.new('RGBA', (size + 20, size + 20), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    d.ellipse((10, 10, 10 + size, 10 + size), fill=GOLD_D + (255,)); d.ellipse((20, 20, size, size), fill=GOLD + (255,))
    d.ellipse((40, 40, size - 20, size - 20), outline=(255, 236, 190, 255), width=4)
    d.text((10 + size / 2, 10 + size / 2), label, font=font('InterDisplay-Bold', int(size * 0.3)), fill=NAVY + (255,), anchor='mm')
    return im

def step_row(f, t, n, title, desc, st, e, y):
    a, b, k = life(t, st, e, fin=0.55, fout=0.4)
    if a <= 0.01: return
    dx = (1 - ease_out((t - st) / 0.55)) * 70
    lay = layer(); d = ImageDraw.Draw(lay)
    d.rounded_rectangle((70 + dx, Y(y), W - 70 + dx, Y(y + 200)), 34, fill=(255, 255, 255, 255), outline=(200, 214, 236, 255), width=4)
    d.ellipse((104 + dx, Y(y + 48), 208 + dx, Y(y + 152)), fill=BLUE + (255,))
    d.text((156 + dx, Y(y + 98)), str(n), font=font('InterDisplay-Bold', 62), fill=PURE + (255,), anchor='mm')
    d.text((240 + dx, Y(y + 62)), title, font=font('InterDisplay-Bold', 46), fill=NAVY + (255,), anchor='lm')
    d.text((240 + dx, Y(y + 128)), desc, font=font('Inter-Medium', 32), fill=GREY + (255,), anchor='lm')
    f.alpha_composite(alpha_img(lay, a))

# ---------------- video ----------------
def mk_v1():                                            # PROBLEM / HOOK 1 (~22s)
    DUR, CUT = 22.0, [0, 4.0, 16.4]
    def hook(f, t):
        e = CUT[1] + 0.3
        a, _, _ = life(t, 0, e); top_pill(f, a)
        txt(f, t, 'Hutang puasa', 0.1, e, 330, H1F)
        txt(f, t, 'tahun lepas.', 0.5, e, 440, H1F)
        txt(f, t, "Dah qada'?", 1.3, e, 600, font('InterDisplay-Bold', 130), grad='green')
        sub(f, t, 'Ramai niat nak ganti lepas raya. Ramai terlupa.', 2.2, e, 790)
    def body(f, t):
        s0, e = CUT[1], CUT[2] + 0.3
        a, b, _ = life(t, s0, e)
        txt(f, t, "Janji 'nanti aku qada''", s0 + 0.2, s0 + 5.0, 120, font('InterDisplay-Bold', 66))
        ca, cb, ck = life(t, s0 + 0.8, e, fin=0.6)
        nm = min(7, int(max(0, t - s0 - 1.0) / 0.35) + 1) if t > s0 + 1.0 else 0
        place(f, calendar(nm, 175, 14, 4, 2), W / 2, Y(410), ca, ck, cb)
        txt(f, t, '7 hari tertinggal', s0 + 4.2, s0 + 6.0, 790, font('InterDisplay-Bold', 76), RED)
        # fasa 2: Ramadan datang, hutang belum selesai
        txt(f, t, 'Lepas raya... kerja, balik kampung.', s0 + 6.0, e, 790, font('InterDisplay-Bold', 54), NAVY)
        sub(f, t, "Ramadan seterusnya tiba. Qada' masih belum bermula.", s0 + 7.2, e, 880)
    def render(t):
        f = B.bg(t)
        if t < CUT[1] + 0.4: hook(f, t)
        if CUT[1] - 0.1 <= t < CUT[2] + 0.4: body(f, t)
        if t >= CUT[2] - 0.1: outro(f, t, CUT[2], DUR)
        return finish(f, t, DUR)
    return DUR, render, [CUT[1], 10.5, CUT[2]], 11.0, 96

def mk_v2():                                            # PROBLEM / HOOK 2 (~26s): grafik bar naik
    DUR, CUT = 26.0, [0, 3.8, 19.6]
    def hook(f, t):
        e = CUT[1] + 0.3
        a, _, _ = life(t, 0, e); top_pill(f, a)
        txt(f, t, "Tangguh qada'", 0.1, e, 360, H1F)
        txt(f, t, 'setahun lagi?', 0.6, e, 470, H1F)
        txt(f, t, 'Fidyah pun naik.', 1.4, e, 640, font('InterDisplay-Bold', 92), RED)
        sub(f, t, '7 hari tertinggal. Lihat apa jadi setiap tahun.', 2.3, e, 800)
    VALS, LBL = [28, 56, 84, 112], ['Tahun 1', 'Tahun 2', 'Tahun 3', 'Tahun 4']
    def body(f, t):
        s0, e = CUT[1], CUT[2] + 0.3
        a, b, _ = life(t, s0, e)
        txt(f, t, '7 hari × RM4', s0 + 0.2, e, 110, font('InterDisplay-Bold', 62), NAVY)
        txt(f, t, 'ditambah setiap tahun tertangguh', s0 + 0.5, e, 190, font('Inter-SemiBold', 36), GREY)
        tt = t - s0
        lay = layer()
        vals = [VALS[j] * (ease_out((tt - (1.2 + j * 2.6)) / 1.0) if tt > 1.2 + j * 2.6 else 0) for j in range(4)]
        ca = life(t, s0 + 1.0, e, fin=0.5)
        ch = bar_chart(vals, LBL, 140, 900, 600)
        place(f, ch, W / 2, Y(560), ca[0], 1, ca[1])
        for j in range(4):
            st = 1.2 + j * 2.6 + 0.7
            if tt > st:
                x = int(W / 2 - 450 + 900 / 4 * (j + 0.5))
                va, vb, vk = life(t, s0 + st, e, fin=0.4)
                place(f, sprite(f'RM{VALS[j]}', font('InterDisplay-Bold', 52), RED if j == 3 else NAVY), x, Y(560 - 345 + 600 - int(600 * VALS[j] / 140) - 50), va, vk, vb)
        txt(f, t, 'Makin lama, makin besar.', s0 + 11.4, e, 930, font('InterDisplay-Bold', 54), BLUE)
    def render(t):
        f = B.bg(t)
        if t < CUT[1] + 0.4: hook(f, t)
        if CUT[1] - 0.1 <= t < CUT[2] + 0.4: body(f, t)
        if t >= CUT[2] - 0.1: outro(f, t, CUT[2], DUR)
        return finish(f, t, DUR)
    return DUR, render, [CUT[1], 13.0, CUT[2]], 13.2, 100

def mk_v3():                                            # SOLUTION / HOOK 1 (~30s): qada' DAN fidyah, apa beza
    DUR, CUT = 30.0, [0, 4.0, 23.6]
    def hook(f, t):
        e = CUT[1] + 0.3
        a, _, _ = life(t, 0, e); top_pill(f, a)
        txt(f, t, "Qada' tertangguh", 0.1, e, 340, H1F)
        txt(f, t, 'lepas Ramadan?', 0.5, e, 450, H1F)
        txt(f, t, 'Ini yang perlu dibuat.', 1.4, e, 640, font('InterDisplay-Bold', 80), grad='green')
        sub(f, t, 'Dua perkara. Tak rumit.', 2.4, e, 790)
    CARDS = [("Qada' dahulu", 'Ganti hari yang ditinggalkan. Fidyah tidak menggantikan qada\'.', 4.2),
             ('Fidyah lewat', 'Jika tertangguh melepasi Ramadan seterusnya tanpa uzur: RM4 sehari, ikut bilangan tahun.', 10.2),
             ('Kira sebelum bayar', '7 hari × RM4 × 3 tahun = RM84. Kalkulator di laman terus kira.', 16.4)]
    def body(f, t):
        s0, e = CUT[1], CUT[2] + 0.3
        a, b, _ = life(t, s0, e)
        for i, (ttl, ds, st) in enumerate(CARDS):
            t_end = CARDS[i + 1][2] + 0.4 if i < 2 else e
            ka, kb, ks = life(t, st, t_end, fin=0.55, fout=0.45)
            if ka <= 0.01: continue
            dx = (1 - ease_out((t - st) / 0.6)) * 70
            lay = layer(); d = ImageDraw.Draw(lay)
            d.ellipse((W / 2 - 100 + dx, Y(220), W / 2 + 100 + dx, Y(420)), fill=BLUE + (255,))
            d.text((W / 2 + dx, Y(322)), str(i + 1), font=font('InterDisplay-Bold', 130), fill=PURE + (255,), anchor='mm')
            f.alpha_composite(alpha_img(lay, ka))
            place(f, sprite(ttl, font('InterDisplay-Bold', 82), grad='green' if i == 2 else None), W / 2 + dx, Y(540), ka, ks, kb)
            for j, ln in enumerate(B.wrap(ds, font('Inter-Medium', 42), 860)):
                place(f, sprite(ln, font('Inter-Medium', 42), GREY), W / 2 + dx, Y(660 + j * 60), ka, 1, kb)
        lay = layer(); d = ImageDraw.Draw(lay)
        for i in range(3):
            on = t >= CARDS[i][2]
            d.ellipse((W / 2 - 60 + i * 60 - 10, Y(975) - 10, W / 2 - 60 + i * 60 + 10, Y(975) + 10), fill=(BLUE if on else LINE) + (255,))
        f.alpha_composite(alpha_img(lay, a))
    def render(t):
        f = B.bg(t)
        if t < CUT[1] + 0.4: hook(f, t)
        if CUT[1] - 0.1 <= t < CUT[2] + 0.4: body(f, t)
        if t >= CUT[2] - 0.1: outro(f, t, CUT[2], DUR)
        return finish(f, t, DUR)
    return DUR, render, [CUT[1], 16.4, CUT[2]], 16.6, 100

def mk_v4():                                            # SOLUTION / HOOK 2 (~28s): 3 langkah
    DUR, CUT = 28.0, [0, 3.8, 21.6]
    def hook(f, t):
        e = CUT[1] + 0.3
        a, _, _ = life(t, 0, e); top_pill(f, a)
        place(f, coin('3', 260), W / 2, Y(270), a, 1 + 0.04 * math.sin(t * 3), 0)
        txt(f, t, 'langkah langsaikan', 0.4, e, 540, H1F)
        txt(f, t, 'hutang puasa.', 0.8, e, 650, H1F, grad='green')
        sub(f, t, 'Mula hari ini, tak perlu tunggu Ramadan.', 2.0, e, 800)
    STEPS = [('Kira hari tertinggal', 'Berapa hari dan berapa tahun tertangguh.', 4.0),
             ("Bayar fidyah lewat", 'RM4 sehari × hari × tahun. Terus dari telefon.', 9.6),
             ("Mula qada' puasa", 'Fidyah tidak menggantikan qada\'.', 15.2)]
    def body(f, t):
        s0, e = CUT[1], CUT[2] + 0.3
        a, b, _ = life(t, s0, e)
        txt(f, t, 'Langkah demi langkah', s0 + 0.1, e, 60, font('Inter-SemiBold', 38), BLUE)
        for i, (ttl, ds, st) in enumerate(STEPS):
            step_row(f, t, i + 1, ttl, ds, st, e, 190 + i * 250)
        ra, rb, rk = life(t, 18.4, e, fin=0.5)
        place(f, sprite('Selesai. Hati pun lega.', font('InterDisplay-Bold', 58), grad='green'), W / 2, Y(960), ra, rk, rb)
    def render(t):
        f = B.bg(t)
        if t < CUT[1] + 0.4: hook(f, t)
        if CUT[1] - 0.1 <= t < CUT[2] + 0.4: body(f, t)
        if t >= CUT[2] - 0.1: outro(f, t, CUT[2], DUR)
        return finish(f, t, DUR)
    return DUR, render, [CUT[1], 15.0, CUT[2]], 15.2, 104

def mk_v5():                                            # PRODUCT / HOOK 1 (~26s): skrin kalkulator sebenar
    DUR, CUT = 26.0, [0, 3.8, 20.2]
    def hook(f, t):
        e = CUT[1] + 0.3
        a, b, s = life(t, 0, e, fin=0.6, fout=0.4); top_pill(f, a)
        txt(f, t, '7 hari × RM4', 0.1, e, 270, font('InterDisplay-Bold', 92))
        txt(f, t, '× 3 tahun', 0.5, e, 380, font('InterDisplay-Bold', 92))
        place(f, sprite('= RM84', font('InterDisplay-Bold', 210), grad='green'), W / 2, Y(600), a, s * (1 + 0.03 * math.sin(t * 3)), b)
        sub(f, t, "Fidyah qada' lewat. Kira sendiri, kurang 1 minit.", 1.8, e, 800)
    # (masa selepas adegan bermula, indeks tangkapan skrin)
    SIM = [(0.4, 1), (1.6, 2), (2.4, 3), (3.2, 4), (4.0, 5), (4.8, 6), (5.6, 7), (8.0, 8), (9.4, 9)]
    TAPS = [(1.6, (1000, 1265)), (2.4, (1000, 1265)), (3.2, (1000, 1265)), (4.0, (1000, 1265)), (4.8, (1000, 1265)), (5.6, (1000, 1265)), (8.0, (1000, 1515)), (9.4, (1000, 1515))]
    def idx(tt):
        i = 1
        for a_, k in SIM:
            if tt >= a_: i = k
        return i
    STEPS = [('1', 'Pilih Lewat qada\' puasa', 1.4), ('2', 'Tambah hari tertinggal: 7', 2.6), ('3', 'Tambah gandaan tahun: 3', 8.0)]
    def body(f, t):
        s0, e = CUT[1], CUT[2] + 0.3
        a, b, _ = life(t, s0, e)
        txt(f, t, 'Kira di laman web', s0 + 0.2, e, 40, font('Inter-SemiBold', 36), BLUE, x=330)
        draw_phone(f, t, s0, e, idx, 610, Y(100), TAPS)
        hf = font('InterDisplay-Bold', 38)
        for i, (n, ttl, st) in enumerate(STEPS):
            sa, sb, _ = life(t, s0 + st, e, fin=0.6)
            if sa <= 0.01: continue
            y = Y(190 + i * 170)
            lay = layer(); d = ImageDraw.Draw(lay)
            d.ellipse((50, y, 114, y + 64), fill=BLUE + (255,)); d.text((82, y + 32), n, font=CAP, fill=PURE + (255,), anchor='mm')
            for j, ln in enumerate(B.wrap(ttl, hf, 400)):
                d.text((134, y + 4 + j * 46), ln, font=hf, fill=NAVY + (255,), anchor='lt')
            f.alpha_composite(alpha_img(lay, sa))
        ra, rb, rk = life(t, s0 + 8.2, e, fin=0.5)
        place(f, sprite('Perlu dibayar', font('Inter-Medium', 32), GREY), 250, Y(700), ra, 1, rb)
        place(f, sprite('RM84', font('InterDisplay-Bold', 140), grad='green'), 250, Y(800), ra, rk, rb)
        place(f, sprite('7 hari × RM4 × 3', font('Inter-Medium', 28), GREY), 250, Y(895), ra, 1, rb)
        ca, cb, ck = life(t, s0 + 11.6, e, fin=0.5)
        place(f, pill('FPX · Kad · QR', font('InterDisplay-Bold', 34), TINT, BLUE, 34, 68), 250, Y(965), ca, ck, cb)
    def render(t):
        f = B.bg(t)
        if t < CUT[1] + 0.4: hook(f, t)
        if CUT[1] - 0.1 <= t < CUT[2] + 0.4: body(f, t)
        if t >= CUT[2] - 0.1: outro(f, t, CUT[2], DUR)
        return finish(f, t, DUR)
    return DUR, render, [CUT[1], 12.0, CUT[2]], 12.2, 100

def mk_v6():                                            # PRODUCT / HOOK 2 (~24s): kira hingga bayar dalam 3 minit
    DUR, CUT = 24.0, [0, 3.6, 18.2]
    def hook(f, t):
        e = CUT[1] + 0.3
        a, b, s = life(t, 0, e, fin=0.6, fout=0.4); top_pill(f, a)
        place(f, sprite('3 minit', font('InterDisplay-Bold', 200), grad='green'), W / 2, Y(330), a, s * (1 + 0.03 * math.sin(t * 3)), b)
        txt(f, t, 'Dari kira hingga bayar.', 0.6, e, 560, font('InterDisplay-Bold', 70))
        sub(f, t, "Selesaikan fidyah qada' lewat dari telefon.", 1.6, e, 700)
    ROWS = [('Kira', 'Hari × RM4 × tahun, terus nampak jumlah', 4.0), ('Isi maklumat', 'Nama dan emel untuk resit', 8.2),
            ('Bayar', 'FPX, kad atau QR', 12.0), ('Resit ke emel', 'Selesai. Simpan sebagai bukti', 15.0)]
    def body(f, t):
        s0, e = CUT[1], CUT[2] + 0.3
        a, b, _ = life(t, s0, e)
        for i, (ttl, ds, st) in enumerate(ROWS):
            step_row(f, t, i + 1, ttl, ds, st - 0.3, e, 90 + i * 225)
        ra, rb, rk = life(t, 16.0, e, fin=0.5)
        place(f, sprite('Tak sampai 3 minit.', font('InterDisplay-Bold', 54), grad='green'), W / 2, Y(985), ra, rk, rb)
    def render(t):
        f = B.bg(t)
        if t < CUT[1] + 0.4: hook(f, t)
        if CUT[1] - 0.1 <= t < CUT[2] + 0.4: body(f, t)
        if t >= CUT[2] - 0.1: outro(f, t, CUT[2], DUR)
        return finish(f, t, DUR)
    return DUR, render, [CUT[1], 11.0, CUT[2]], 11.2, 100

NAMA = {'v1': 'p_h1_hutang_tahun_lepas', 'v2': 'p_h2_tangguh_fidyah_naik', 'v3': 's_h1_qada_dan_fidyah',
        'v4': 's_h2_tiga_langkah', 'v5': 'pr_h1_kalkulator_rm84', 'v6': 'pr_h2_tiga_minit'}
if __name__ == '__main__':
    DUR, render, cuts, spark, bpm = {'v1': mk_v1, 'v2': mk_v2, 'v3': mk_v3, 'v4': mk_v4, 'v5': mk_v5, 'v6': mk_v6}[TAG]()
    run(render, DUR, OUTD + f'lq_{TAG}_{NAMA[TAG]}_{B.FMT}.mp4', OUTD + f'music_lq_{TAG}.wav', f'lq{TAG}',
        lambda w: subprocess.run([sys.executable, os.path.join(HERE, 'musik_insaf.py'), w, str(DUR), ','.join(str(c) for c in cuts), str(spark), str(bpm)], check=True, capture_output=True))
