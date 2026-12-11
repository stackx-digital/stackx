"""Framework 'anak jaga ibu bapa uzur' / Video 6 (Product aware, hook 2): "Aisyah bayarkan fidyah untuk mak" (~40s).
Comic-style animation (original character Aisyah from comic_art.py) with the real calculator screens for Warga emas / uzur.
Reuses the building blocks of fidyah_kisah_aisyah.py. FMT=916 or FMT=45.
Usage: FMT=916 python3 fidyah_uzur_v6_aisyah_mak.py [preview seconds ...]"""
import math, sys, json, subprocess, wave
import numpy as np
from PIL import Image, ImageDraw, ImageFilter
import imageio_ffmpeg
import fidyah_kisah_aisyah as K
import comic_art as C
from comic_art import Art, INK, WHITE, bust
from fidyah_kisah_aisyah import (B, S5, W, H, FPS, PW, PH, PX, PY, SWIPE, put, appear, wob, scaled, caption, speech, thought, text_sprite,
                                 cf, star, window, halftone, PMASK, PBORDER, PSHADOW, clamp, ease_io, ease_out, Y, sprite, layer, alpha_img, life, font)

DUR = 40.0
OUT = B.SP + f'uzur_v6_aisyah_mak_{B.FMT}.mp4'
WAV = B.SP + f'uzur_v6_aisyah_mak_{B.FMT}.wav'
CUTS = [0, 7.0, 15.0, 27.0, 34.0]            # panels start; last = CTA
UI_DIR = B.ASSETS + 'fid/ui_uzur/'
PLUS = json.load(open(UI_DIR + 'tap.json'))['taps']['plus_visible']

# ---------------------------------------------------------------- panel 1: Aisyah sees mum is no longer able to fast
def bg_living():
    A = Art(PW, PH, 2, (246, 220, 170, 255))
    A.rrect((-20, 780, PW + 20, PH + 20), 0, (186, 136, 100), 7)
    window(A, (620, 90, 940, 420), night=False)
    A.rrect((90, 560, 700, 800), 60, (96, 150, 190), 8)                      # sofa
    A.rrect((90, 470, 700, 640), 50, (116, 170, 210), 8)
    A.rrect((130, 690, 660, 780), 30, (80, 132, 172), 0)
    A.rrect((780, 600, 960, 800), 10, (160, 110, 78), 7)                      # side table with a framed photo
    A.rrect((810, 520, 930, 610), 8, WHITE, 6)
    return A.finish()
BG1 = bg_living()
MAK_IMG = Image.open(B.ASSETS + 'fid/kat_warga-emas.webp').convert('RGB')
def mak_card(size=300):
    im = S5.crop_to(B.ASSETS + 'fid/kat_warga-emas.webp', size, size).convert('RGBA')
    m = Image.new('L', im.size, 0); ImageDraw.Draw(m).rounded_rectangle((0, 0, size - 1, size - 1), 30, fill=255); im.putalpha(m)
    A = Art(size + 20, size + 20, 2); A.paste(im, (10, 10)); A.rrect((10, 10, size + 10, size + 10), 30, None, 6)
    return A.finish()
MAK = mak_card()
WORRY = scaled(bust(dict(eyes='sad', brows='sad', mouth='small')), 0.62)
WORRY_B = scaled(bust(dict(eyes='closed', brows='sad', mouth='small')), 0.62)
def scene1(t):
    tt = t - CUTS[0]
    p = BG1.copy()
    put(p, WORRY_B if (tt % 3.2) < 0.15 else WORRY, 330, 640 + math.sin(tt * 1.8) * 3)
    p.alpha_composite(MAK.resize((110, 110), Image.LANCZOS), (820, 515)) if False else None
    th = appear(tt, 1.6)
    if tt > 1.6: put(p, thought(MAK, 'bl', 26), 700 - 65 * 0.9 * th[1], 330, th[0], 0.9 * th[1], *wob(tt, 21, 1.5))
    if tt < 3.6: c = appear(tt, 0.3); put(p, caption('Mak Aisyah dah 78 tahun.', 520), 300, 70, c[0], c[1])
    else: c = appear(tt, 3.7); put(p, caption("Tahun ni, mak tak larat berpuasa lagi...", 600), 350, 80, c[0], c[1])
    return p

# ---------------------------------------------------------------- panel 2: she works it out
def calc_sprite(rows):
    A = Art(480, 340, 2)
    A.text((240, 34), 'Warga emas uzur:', cf('Bold', 34), INK, 'mm')
    lines = [('Fidyah sahaja', (190, 60, 60)), ('30 hari x RM4', INK)]
    for i, (l, col) in enumerate(lines[:max(0, rows - 1)]): A.text((240, 94 + i * 52), l, cf('ExtraBold', 40), col, 'mm')
    if rows >= 3:
        A.rrect((60, 214, 420, 304), 24, (255, 232, 140), 6)
        A.text((240, 259), '= RM120', cf('ExtraBold', 62), INK, 'mm')
    return A.finish()
CALCS = {r: calc_sprite(r) for r in (2, 3)}
def scene2(t):
    tt = t - CUTS[1]
    p = K.BG4.copy()
    put(p, K.THINK_BLINK if (tt % 3.2) < 0.15 else K.THINK_OPEN, 320, 650 + math.sin(tt * 1.8) * 3)
    th = appear(tt, 1.0)
    if tt > 1.0:
        rows = 2 if tt < 2.6 else 3
        put(p, thought(CALCS[rows], 'bl', 28), 700 - 65 * th[1], 360, th[0], th[1], *wob(tt, 22, 1.5))
    if tt < 3.8: c = appear(tt, 0.3); put(p, caption('Dia tahu: bagi warga emas yang uzur, cukup dengan fidyah.', 600), 350, 80, c[0], c[1])
    else: c = appear(tt, 3.9); put(p, caption('Seringkas itu, kalau dibayar online.', 560), 330, 80, c[0], c[1])
    if tt > 5.4: c = appear(tt, 5.4); put(p, speech('Aisyah bayarkan untuk mak.', 380, 36, 'bl'), 760, 800, c[0], c[1])
    return p

# ---------------------------------------------------------------- panel 3: the real calculator on her phone
SCR_W, SCR_H = K.SCR_W, K.SCR_H
_m = B.UI_SHOTS[0].getchannel('A')
def _ui(i):
    im = Image.open(UI_DIR + f'u{i:02d}.jpg').convert('RGB').resize((SCR_W, SCR_H), Image.LANCZOS).convert('RGBA'); im.putalpha(_m); return im
UI = [_ui(i) for i in range(9)]
SIM = [(2.6, 0, None), (4.0, 1, None), *[(4.8 + j * 0.8, 2 + j, PLUS) for j in range(6)], (10.6, 8, None)]
def scene3(t):
    tt = t - CUTS[2]
    p = K.BG5.copy()
    spr = K.LOOK_HAPPY if tt > 10.2 else (K.LOOK_WIDE if 2.8 < tt < 3.7 else K.LOOK_OPEN)
    put(p, spr, 205, 800 + math.sin(tt * 1.8) * 3)
    px, py = 775, 482
    put(p, K.PHONE, px, py)
    idx = None
    for a_, i_, _ in SIM:
        if tt >= a_: idx = i_
    sx0, sy0 = px - SCR_W / 2, py - SCR_H / 2
    if idx is None:
        scr = Image.new('RGBA', (SCR_W, SCR_H), (255, 255, 255, 255)); scr.putalpha(_m)
        prog = clamp((tt - 1.9) / 0.7); ImageDraw.Draw(scr).rectangle((0, 90, int(SCR_W * prog), 96), fill=(6, 107, 227))
        p.alpha_composite(scr, (int(sx0), int(sy0)))
    else: p.alpha_composite(UI[idx], (int(sx0), int(sy0)))
    if tt < 3.4:
        nchar = min(21, int(max(0, tt - 0.4) / 0.08)); txt = 'bayarfidyahonline.com'[:nchar]
        a = clamp((tt - 0.1) / 0.3) * clamp((3.4 - tt) / 0.3)
        put(p, K.url_bar(txt, int(tt * 3) % 2 == 0), px, sy0 + 40, a)
    lay = Image.new('RGBA', (PW, PH), (0, 0, 0, 0)); d = ImageDraw.Draw(lay)
    for a_, i_, pos in SIM:
        if pos is None: continue
        k = (tt - a_ + 0.12) / 0.5
        if 0 <= k <= 1:
            cx, cy = sx0 + pos[0] * SCR_W / 1170, sy0 + pos[1] * SCR_W / 1170; r = 16 + 22 * k
            d.ellipse((cx - r, cy - r, cx + r, cy + r), fill=(6, 107, 227, int(90 * (1 - k))), outline=(6, 107, 227, int(220 * (1 - k))), width=4)
    p.alpha_composite(lay)
    if tt > 9.4:
        k = appear(tt, 9.4, 0.5)
        put(p, K.BURST, 300, 320, k[0], 0.98 * k[1], *wob(tt, 23, 2)); put(p, RM120, 300, 320, k[0], 0.72 * k[1])
    if tt < 5.2: c = appear(tt, 0.3); put(p, caption('Aisyah buka bayarfidyahonline.com di telefon.', 420), 280, 110, c[0], c[1])
    else: c = appear(tt, 5.3); put(p, caption('Warga emas / uzur, 30 hari. Jumlah terus dikira.', 420), 280, 110, c[0], c[1])
    if tt > 10.4: k = appear(tt, 10.4); put(p, speech('Mudahnya!', 260, 36, 'bl'), 250, 570, k[0], k[1])
    return p
RM120 = text_sprite(['RM120'], 86, INK, 'ExtraBold')

# ---------------------------------------------------------------- panel 4: relief
def receipt():
    A = Art(420, 500, 2)
    A.rrect((16, 22, 410, 492), 24, (0, 0, 0, 70), 0); A.rrect((6, 6, 404, 480), 24, WHITE, 7)
    A.ellipse((150, 28, 266, 144), (70, 190, 120), 6); A.line([(176, 88), (200, 112), (244, 62)], WHITE, 14)
    A.text((205, 186), 'Pembayaran berjaya', cf('ExtraBold', 34), INK, 'mm')
    A.text((205, 258), 'RM120.00', cf('ExtraBold', 74), (6, 107, 227), 'mm')
    A.line([(50, 312), (360, 312)], (210, 216, 232), 4)
    A.text((205, 352), 'Fidyah warga emas / uzur', cf('Medium', 26), (90, 105, 130), 'mm')
    A.rrect((70, 392, 340, 454), 30, (234, 243, 254), 0); A.text((205, 424), 'Resit dihantar ke emel', cf('Bold', 28), (6, 107, 227), 'mm')
    return A.finish()
RECEIPT = receipt()
def scene4(t):
    tt = t - CUTS[3]
    p = K.BG6.copy()
    put(p, K.HAPPY_B if (tt % 3.0) < 0.14 else K.HAPPY, 345, 640 + math.sin(tt * 2.2) * 4)
    r = appear(tt, 1.0, 0.55)
    if tt > 1.0: put(p, RECEIPT, 790, 560, r[0], r[1], *wob(tt, 24, 1.2))
    for i, (sx, sy, sr) in enumerate(((600, 250, 26), (940, 330, 20), (130, 340, 22), (560, 700, 18), (900, 860, 22), (90, 560, 16))):
        k = clamp((tt - 1.3 - i * 0.12) / 0.3)
        if k > 0:
            A = Art(100, 100, 2); star(A, 50, 50, sr * (0.8 + 0.3 * math.sin(tt * 5 + i)), (255, 255, 255)); put(p, A.finish(), sx, sy, k)
    if tt < 3.4: c = appear(tt, 0.3); put(p, caption('Alhamdulillah... fidyah mak sudah dibayar.', 560), 330, 70, c[0], c[1])
    else: c = appear(tt, 3.5); put(p, speech('Tenang hati. Semoga mak pun tenang.', 460, 36, 'br'), 330, 190, c[0], c[1])
    return p

SCENES = [scene1, scene2, scene3, scene4]

# ---------------------------------------------------------------- page composition (same as fidyah_kisah_aisyah)
def scene_index(t):
    i = 0
    for k, c in enumerate(CUTS[:-1]):
        if t >= c: i = k
    return i
def panel_at(t, i):
    p = SCENES[i](t); tt = t - CUTS[i]
    z = 1.0 + 0.03 * clamp(tt / (CUTS[i + 1] - CUTS[i]))
    if z > 1.002:
        w, h = int(PW / z), int(PH / z)
        p = p.crop(((PW - w) // 2, (PH - h) // 2, (PW - w) // 2 + w, (PH - h) // 2 + h)).resize((PW, PH), Image.BILINEAR)
    p.putalpha(Image.composite(p.getchannel('A'), Image.new('L', (PW, PH), 0), PMASK)); return p

def outro(f, t):
    s0 = CUTS[-1] + 0.15
    a, b, sc_ = life(t, s0, DUR + 1)
    fnt = font('Inter-SemiBold', 26); lab = 'BAYAR FIDYAH ONLINE'; w = int(fnt.getlength(lab)) + 44
    lay = layer(); d = ImageDraw.Draw(lay)
    d.rounded_rectangle((W / 2 - w / 2, Y(0), W / 2 + w / 2, Y(48)), 24, fill=B.TINT + (255,)); d.text((W / 2, Y(24)), lab, font=fnt, fill=B.BLUE + (255,), anchor='mm')
    f.alpha_composite(alpha_img(lay, a))
    for i, ln in enumerate(['Jangan Tangguh,', 'Puasa Hutang kita', 'Dengan Allah']):
        ka, kb, ks = life(t, s0 + 0.2 + i * 0.3, DUR + 1)
        place_ = B.place; place_(f, sprite(ln, B.H2, grad='green' if i == 2 else None), W / 2, Y(220 + i * 100), ka, ks, kb)
    pa = life(t, s0 + 1.3, DUR + 1)[0]; x = max(0, t - s0 - 1.3)
    sp = 1 - math.exp(-x * 9) * math.cos(x * 20) if t >= s0 + 1.3 else 0
    B.place(f, S5.PILL, W / 2, Y(620), pa, max(0.01, sp))
    la, lb, _ = life(t, s0 + 1.9, DUR + 1)
    B.place(f, sprite('Platform oleh', B.TINY, B.GREY), W / 2, Y(790), la, 1, lb); B.place(f, B.LOGO, W / 2, Y(880), la, 1, lb)
    na, nb, _ = life(t, s0 + 2.4, DUR + 1)
    B.place(f, sprite('Kisah ilustrasi. Watak Aisyah ialah watak rekaan.', font('Inter-Medium', 24), B.GREY), W / 2, Y(968), na, 1, nb)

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
            f.alpha_composite(PSHADOW, (PX - 60 + dx, PY - 50)); f.alpha_composite(panel_at(tt_, si), (PX + dx, PY)); f.alpha_composite(PBORDER, (PX - 10 + dx, PY - 10))
    if t >= CUTS[-1]: outro(f, t)
    out = f.convert('RGB')
    fade = clamp((t - (DUR - 0.6)) / 0.6)
    if fade > 0: out = Image.blend(out, Image.new('RGB', (W, H), (248, 251, 255)), fade)
    return out

# ---------------------------------------------------------------- audio: soft piano + comic sfx
def events():
    ev = [(CUTS[i] - SWIPE + 0.04, 'whoosh') for i in range(1, 4)] + [(CUTS[-1], 'whoosh')]
    ev += [(c + o, 'pop') for c, o in ((0, 1.6), (CUTS[1], 1.0), (CUTS[1], 5.4), (CUTS[2], 10.4), (CUTS[3], 1.0), (CUTS[3], 3.5))]
    ev += [(CUTS[2] + a, 'tick') for a, _, pos in SIM if pos]
    ev += [(CUTS[2] + 0.4 + k * 0.08, 'key') for k in range(21)]
    ev += [(CUTS[2] + 9.4, 'ding'), (CUTS[3] + 1.3, 'sparkle'), (CUTS[-1] + 1.45, 'sparkle')]
    return ev
def build_audio(path):
    tmp = path[:-4] + '_music.wav'
    S5.build_audio(tmp, DUR, CUTS[1:])
    with wave.open(tmp) as w: mus = np.frombuffer(w.readframes(w.getnframes()), '<i2').reshape(-1, 2).astype(np.float32) / 32768
    n = len(mus); fxm = np.zeros(n)
    for tt, name in events():
        x = K.fx(name); i0 = int(tt * K.SR)
        if 0 <= i0 < n: fxm[i0:i0 + len(x)] += x[:n - i0]
    out = np.tanh((mus * 0.9 + fxm[:, None]) * 1.05) * 0.92
    with wave.open(path, 'wb') as w:
        w.setnchannels(2); w.setsampwidth(2); w.setframerate(K.SR); w.writeframes((out * 32767).astype('<i2').tobytes())

if __name__ == '__main__':
    if len(sys.argv) > 1:
        for ts in sys.argv[1:]: render(float(ts)).save(f'{B.SP}uzur6_{B.FMT}_{ts}.jpg', quality=88)
        sys.exit()
    ff = imageio_ffmpeg.get_ffmpeg_exe()
    build_audio(WAV)
    p = subprocess.Popen([ff, '-y', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f'{W}x{H}', '-r', str(FPS), '-i', '-', '-i', WAV, '-map', '0:v', '-map', '1:a',
                          '-c:v', 'libx264', '-preset', 'medium', '-crf', '21', '-pix_fmt', 'yuv420p', '-c:a', 'aac', '-b:a', '192k', '-shortest', '-movflags', '+faststart', OUT],
                         stdin=subprocess.PIPE, stderr=subprocess.DEVNULL)
    for i in range(int(FPS * DUR)): p.stdin.write(render(i / FPS).tobytes())
    p.stdin.close(); p.wait(); print('done', OUT)
