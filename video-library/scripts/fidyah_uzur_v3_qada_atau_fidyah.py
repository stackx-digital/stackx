"""Framework 'anak jaga ibu bapa uzur' / Video 3 (Solution aware, hook 1): "Mak uzur: qada' atau fidyah?" (~39s).
Vox-style decision board (cut-outs, highlighter, marker) on the light brand background, in the Meta safe box.
Usage: FMT=916 python3 fidyah_uzur_v3_qada_atau_fidyah.py [preview seconds ...]"""
import math, sys, subprocess
import numpy as np
from PIL import Image, ImageDraw
import fidyah_siri3_ibu_hamil as V
import fidyah_meta_ads as B
from fidyah_siri3_ibu_hamil import (W, H, FPS, Y, CX, BLACK, MED, MONO, INK, YELLOW, RED, BLUE, clamp, ease_out, back_out, q, life, place,
                                    text_at, highlight, marker_ellipse, marker_line, label, cutout, centered_label, drop, load_sq, note)
from uzur_common import run, music_akustik, finish, outro, OUTD

GREY = (100, 116, 139)
DUR = 39.0
OUT = OUTD + f'uzur_v3_qada_atau_fidyah_{B.FMT}.mp4'
WAV = OUTD + 'music_uzur_v3.wav'
CUTS = [0, 4.2, 9.0, 26.6, 33.0]
MAK = cutout(load_sq(B.ASSETS + 'fid/kat_warga-emas.webp', 420), border=14, angle=-3, seed=501)

def s_hook(f, t, tq):
    a = life(t, 0.05, 4.5)
    drop(f, MAK, CX, Y(240), tq, 0.1, a, 510, t)
    text_at(f, 'Mak uzur,', BLACK(72), CX, Y(580), INK, a * clamp((tq - 0.7) / 0.2), anchor='c', seed=511, t=t)
    text_at(f, 'tak boleh puasa.', BLACK(72), CX, Y(665), INK, a * clamp((tq - 1.1) / 0.2), anchor='c', seed=512, t=t)
    highlight(f, BLACK(92), CX, Y(820 + 8), "Qada' atau fidyah?", 'fidyah?', ease_out((tq - 2.6) / 0.4) * a, seed=513, anchor='c')
    text_at(f, "Qada' atau fidyah?", BLACK(92), CX, Y(820), INK, a * clamp((tq - 2.0) / 0.2), anchor='c', seed=514, t=t)

def s_title(f, t, tq):
    a = life(t, 4.2, 9.2)
    centered_label(f, 'SATU SOALAN PENTING', Y(60), clamp((tq - 4.3) / 0.3) * a, 520, t)
    text_at(f, 'Ada harapan', BLACK(108), CX, Y(300), INK, a * clamp((tq - 4.8) / 0.2), anchor='c', seed=521, t=t)
    highlight(f, BLACK(70), CX, Y(430 + 6), 'untuk ganti kemudian?', 'ganti kemudian?', ease_out((tq - 6.2) / 0.4) * a, seed=522, anchor='c')
    text_at(f, 'untuk ganti kemudian?', BLACK(70), CX, Y(430), INK, a * clamp((tq - 5.5) / 0.2), anchor='c', seed=523, t=t)
    marker_line(f, CX - 320, Y(490), CX + 320, Y(487), ease_out((tq - 7.0) / 0.5) * a, seed=524)
    text_at(f, 'Itulah yang menentukan jawapannya.', MED(40), CX, Y(640), GREY, a * clamp((tq - 7.6) / 0.2), anchor='c', seed=525, t=t)
    text_at(f, 'Rujuk doktor jika ragu.', MED(34), CX, Y(700), GREY, a * clamp((tq - 8.1) / 0.2), anchor='c', seed=526, t=t)

TOP = note([('Mak uzur,', BLACK(46), INK), ('tidak boleh berpuasa', MED(34), GREY)], 640, 150, 530, -1.5)
LEFT = note([('ADA HARAPAN', BLACK(42), INK), ('uzur sementara, cth. demam', MED(27), GREY)], 440, 170, 531, 2.0)
RIGHT = note([('TIADA HARAPAN', BLACK(42), INK), ('warga emas / sakit berpanjangan', MED(25), GREY)], 440, 170, 532, -2.0)

def s_tree(f, t, tq):
    a = life(t, 9.0, 27.0)
    label(f, '01  DUA KEADAAN', 60, Y(40), clamp((tq - 9.1) / 0.3) * a, seed=540, t=t)
    drop(f, TOP, CX, Y(190), tq, 9.3, a, 541, t, 120)
    LX, RX = 280, 800
    marker_line(f, CX - 60, Y(275), LX, Y(385), ease_out((tq - 10.4) / 0.5) * a, seed=542)
    drop(f, LEFT, LX, Y(480), tq, 11.0, a, 543, t, 100)
    marker_line(f, LX, Y(580), LX, Y(690), ease_out((tq - 13.0) / 0.4) * a, seed=544)
    highlight(f, BLACK(48), LX, Y(770 + 6), "Qada' bila sembuh", "Qada' bila sembuh", ease_out((tq - 14.2) / 0.4) * a, seed=545, anchor='c')
    text_at(f, "Qada' bila sembuh", BLACK(48), LX, Y(770), INK, a * clamp((tq - 13.7) / 0.2), anchor='c', seed=546, t=t)
    text_at(f, 'tiada fidyah', MED(32), LX, Y(842), GREY, a * clamp((tq - 15.0) / 0.2), anchor='c', seed=547, t=t)
    marker_line(f, CX + 60, Y(275), RX, Y(385), ease_out((tq - 17.0) / 0.5) * a, seed=548)
    drop(f, RIGHT, RX, Y(480), tq, 17.6, a, 549, t, 100)
    marker_line(f, RX, Y(580), RX, Y(690), ease_out((tq - 19.6) / 0.4) * a, seed=550)
    highlight(f, BLACK(54), RX, Y(770 + 6), 'Fidyah sahaja', 'Fidyah sahaja', ease_out((tq - 21.0) / 0.4) * a, seed=551, anchor='c')
    text_at(f, 'Fidyah sahaja', BLACK(54), RX, Y(770), INK, a * clamp((tq - 20.5) / 0.2), anchor='c', seed=552, t=t)
    marker_ellipse(f, RX, Y(775), 214, 50, ease_out((tq - 22.0) / 0.5) * a, seed=553)
    text_at(f, 'tiada qada', MED(32), RX, Y(852), GREY, a * clamp((tq - 23.0) / 0.2), anchor='c', seed=554, t=t)
    text_at(f, 'secupak beras (RM4) sehari', MED(28), RX, Y(900), GREY, a * clamp((tq - 24.0) / 0.2), anchor='c', seed=555, t=t)

def s_example(f, t, tq):
    a = life(t, 26.6, 33.2)
    label(f, '02  CONTOH', 60, Y(40), clamp((tq - 26.7) / 0.3) * a, seed=560, t=t)
    rc_a = a * clamp((tq - 27.0) / 0.15)
    cy = Y(390)
    if rc_a > 0:
        k = back_out((tq - 27.0) / 0.35)
        rw, rh = 660, 520
        rc = Image.new('RGBA', (rw, rh), (252, 250, 245, 255)); d = ImageDraw.Draw(rc)
        mono = MONO(30)
        lines = [('WARGA EMAS UZUR', 27.4), ('', 0), ('Hari ......... 30', 28.0), ('Kadar ... RM4.00', 28.6), ('-' * 25, 29.1), ('JUMLAH ... RM120.00', 29.5)]
        for i, (ln, st) in enumerate(lines):
            if not ln: continue
            n = int(len(ln) * clamp((tq - st) / 0.35))
            d.text((40, 54 + i * 70), ln[:n], font=mono, fill=INK)
        cy = Y(390) - 180 * (1 - k)
        place(f, cutout(rc, border=0, angle=-1.5, seed=561), CX, cy, rc_a, 1.0, 562, t)
        marker_ellipse(f, CX - 14, cy + 168, 112, 40, ease_out((tq - 30.2) / 0.5) * a, seed=563)
    text_at(f, 'Satu Ramadan penuh:', BLACK(56), CX, Y(780), INK, a * clamp((tq - 30.9) / 0.2), anchor='c', seed=564, t=t)
    highlight(f, BLACK(110), CX, Y(895 + 8), 'RM120', 'RM120', ease_out((tq - 31.6) / 0.4) * a, seed=565, anchor='c')
    text_at(f, 'RM120', BLACK(110), CX, Y(895), INK, a * clamp((tq - 31.2) / 0.2), anchor='c', seed=566, t=t)

def render(t):
    tq = q(t)
    f = B.bg(t)
    if t < 4.6: s_hook(f, t, tq)
    if 4.0 <= t < 9.4: s_title(f, t, tq)
    if 8.8 <= t < 27.4: s_tree(f, t, tq)
    if 26.4 <= t < 33.4: s_example(f, t, tq)
    c0 = max(c for c in CUTS if c <= t)
    z = 1.0 + min(0.03, 0.006 * (t - c0))
    if z > 1.001:
        w, h = int(W / z), int(H / z)
        f = f.crop(((W - w) // 2, (H - h) // 2, (W - w) // 2 + w, (H - h) // 2 + h)).resize((W, H), Image.BILINEAR)
    if t >= 32.8: outro(f, t, CUTS[-1], DUR)
    return finish(f, t, DUR)

if __name__ == '__main__':
    run(render, DUR, OUT, WAV, 'uzur3', lambda w: music_akustik(w, DUR, [4.2, 26.6, 33.0], 29.6, 96))
