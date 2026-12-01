"""Video 'Mitos: Dah qada', takkan kena fidyah?' (Vox explainer, ~45s) for the lewat qada' segment.
Light blue-white paper, cut-outs, highlighter and marker (helpers shared with fidyah_siri3_ibu_hamil.py).
FMT=916 (1080x1920 Reels/Stories) or FMT=45 (1080x1350 Feed).
Usage: FMT=916 python3 fidyah_mitos_qada.py [preview seconds ...]"""
import sys, math, subprocess
import numpy as np
from PIL import Image, ImageDraw
import imageio_ffmpeg
import fidyah_siri3_ibu_hamil as V
import fidyah_meta_ads as B                        # same animated white-to-blue website background as 'Tak pernah terlambat'
from fidyah_siri3_ibu_hamil import (W, H, FPS, Y, CX, BLACK, BOLD, MED, SEMI, MONO, INK, GREY, YELLOW, RED, BLUE, PAPER,
                                    clamp, ease_out, back_out, q, life, place, text_at, text_img, highlight, marker_ellipse,
                                    marker_line, label, cutout, centered_label, drop, layer, load_sq, boil)

DUR = 45.0
GREY = (100, 116, 139)                                  # cool slate: readable on the blue background (replaces the warm grey)
GREEN = (22, 150, 95)


N = int(FPS * DUR)
OUT = V.SP + f'mitos_qada_{V.FMT}_silent.mp4'
CUTS = [0, 4.2, 9.0, 24.0, 32.0, 38.6]
KAT = cutout(load_sq(V.IMGDIR + '8.webp', 420), border=14, angle=-3, seed=401)

# ---------- 1. hook ----------
def s_hook(f, t, tq):
    a = life(t, 0.05, 4.4)
    drop(f, KAT, CX, Y(250), tq, 0.1, a, 410, t)
    text_at(f, "Dah qada' puasa.", BLACK(68), CX, Y(590), INK, a * clamp((tq - 0.7) / 0.2), anchor='c', seed=411, t=t)
    text_at(f, 'Takkan masih kena', BLACK(80), CX, Y(690), INK, a * clamp((tq - 1.2) / 0.2), anchor='c', seed=412, t=t)
    highlight(f, BLACK(120), CX, Y(820 + 8), 'fidyah?', 'fidyah?', ease_out((tq - 2.4) / 0.4) * a, seed=413, anchor='c')
    text_at(f, 'fidyah?', BLACK(120), CX, Y(820), INK, a * clamp((tq - 1.9) / 0.2), anchor='c', seed=414, t=t)

# ---------- 2. title: it depends on one thing ----------
def s_title(f, t, tq):
    a = life(t, 4.2, 9.2)
    centered_label(f, 'MITOS ATAU FAKTA?', Y(60), clamp((tq - 4.3) / 0.3) * a, 420, t)
    text_at(f, 'Jawapannya', BLACK(100), CX, Y(260), INK, a * clamp((tq - 4.8) / 0.2), anchor='c', seed=421, t=t)
    text_at(f, 'bergantung pada', MED(52), CX, Y(370), GREY, a * clamp((tq - 5.4) / 0.2), anchor='c', seed=422, t=t)
    highlight(f, BLACK(110), CX, Y(510 + 8), 'satu perkara', 'satu perkara', ease_out((tq - 6.4) / 0.4) * a, seed=423, anchor='c')
    text_at(f, 'satu perkara', BLACK(110), CX, Y(510), INK, a * clamp((tq - 5.9) / 0.2), anchor='c', seed=424, t=t)
    text_at(f, "BILA qada' dibuat", BLACK(70), CX, Y(700), INK, a * clamp((tq - 7.4) / 0.2), anchor='c', seed=425, t=t)
    marker_line(f, CX - 330, Y(752), CX + 330, Y(748), ease_out((tq - 7.9) / 0.5) * a, seed=426)

# ---------- 3. timeline ----------
def dot(f, x, y, r, prog, color=INK):
    if prog <= 0: return
    lay = layer(); d = ImageDraw.Draw(lay); rr = r * back_out(prog)
    d.ellipse((x - rr, y - rr, x + rr, y + rr), fill=color + (255,)); f.alpha_composite(lay)

def band(f, x0, x1, y0, y1, prog, color, alpha=210, seed=0):
    if prog <= 0: return
    lay = layer(); d = ImageDraw.Draw(lay)
    d.polygon([(x0, y0), (x0 + (x1 - x0) * prog, y0 + 3), (x0 + (x1 - x0) * prog, y1 - 2), (x0 + 4, y1)], fill=color + (alpha,))
    f.alpha_composite(lay)

def tick_mark(f, cx, cy, prog, color=GREEN, w=10):
    if prog <= 0: return
    lay = layer(); d = ImageDraw.Draw(lay)
    p1, p2, p3 = (cx - 24, cy), (cx - 7, cy + 20), (cx + 28, cy - 24)
    k = clamp(prog * 2)
    d.line([p1, (p1[0] + (p2[0] - p1[0]) * k, p1[1] + (p2[1] - p1[1]) * k)], fill=color + (255,), width=w)
    if prog > 0.5:
        k2 = (prog - 0.5) * 2
        d.line([p2, (p2[0] + (p3[0] - p2[0]) * k2, p2[1] + (p3[1] - p2[1]) * k2)], fill=color + (255,), width=w)
    f.alpha_composite(lay)

def s_timeline(f, t, tq):
    a = life(t, 9.0, 24.2)
    label(f, '01  GARIS MASA', 60, Y(40), clamp((tq - 9.1) / 0.3) * a, seed=430, t=t)
    yb, n1, n2, xe = Y(330), 200, 640, 990
    marker_line(f, 90, yb, n1, yb, ease_out((tq - 9.6) / 0.3) * a, seed=431, width=9, color=INK)
    marker_line(f, n1, yb, n2, yb, ease_out((tq - 10.4) / 0.9) * a, seed=432, width=9, color=INK)
    marker_line(f, n2, yb, xe, yb, ease_out((tq - 12.9) / 0.7) * a, seed=433, width=9, color=INK)
    # arrow head at the end of the line
    if tq > 13.4:
        lay = layer(); d = ImageDraw.Draw(lay)
        d.line([(xe - 28, yb - 24), (xe, yb), (xe - 28, yb + 24)], fill=INK + (int(255 * a),), width=9, joint='curve'); f.alpha_composite(lay)
    dot(f, n1, yb, 24, clamp((tq - 10.4) / 0.3) * a)
    text_at(f, 'Ramadan ini', BLACK(38), n1, Y(250), INK, a * clamp((tq - 10.6) / 0.2), anchor='c', seed=434, t=t)
    text_at(f, 'puasa ditinggalkan', MED(27), n1, Y(402), GREY, a * clamp((tq - 11.4) / 0.2), anchor='c', seed=435, t=t)
    dot(f, n2, yb, 24, clamp((tq - 12.9) / 0.3) * a, RED)
    text_at(f, 'Ramadan seterusnya', BLACK(38), n2, Y(250), INK, a * clamp((tq - 13.0) / 0.2), anchor='c', seed=436, t=t)
    # zone A: the window to make up the fast
    band(f, n1 + 30, n2 - 30, Y(440), Y(520), ease_out((tq - 14.2) / 0.6) * a, YELLOW, seed=1)
    text_at(f, 'TEMPOH QADA', BLACK(40), (n1 + n2) / 2, Y(480), INK, a * clamp((tq - 14.8) / 0.2), anchor='c', seed=437, t=t)
    text_at(f, "Qada' di sini:", MED(34), (n1 + n2) / 2 - 30, Y(585), GREY, a * clamp((tq - 15.6) / 0.2), anchor='c', seed=438, t=t)
    text_at(f, 'tiada fidyah', BLACK(52), (n1 + n2) / 2 - 30, Y(655), INK, a * clamp((tq - 16.2) / 0.2), anchor='c', seed=439, t=t)
    tick_mark(f, (n1 + n2) / 2 - 262, Y(652), ease_out((tq - 16.8) / 0.4) * a)
    # zone B: late, without a valid excuse
    band(f, n2 + 30, xe - 20, Y(440), Y(520), ease_out((tq - 17.8) / 0.5) * a, (255, 196, 190), seed=2)
    text_at(f, 'LEWAT', BLACK(40), (n2 + xe) / 2 + 5, Y(480), RED, a * clamp((tq - 18.3) / 0.2), anchor='c', seed=440, t=t)
    text_at(f, 'Lewat tanpa uzur:', MED(34), (n2 + xe) / 2 + 5, Y(585), GREY, a * clamp((tq - 18.8) / 0.2), anchor='c', seed=441, t=t)
    text_at(f, "qada' + fidyah", BLACK(52), (n2 + xe) / 2 + 5, Y(655), INK, a * clamp((tq - 19.4) / 0.2), anchor='c', seed=442, t=t)
    marker_ellipse(f, (n2 + xe) / 2 + 12, Y(660), 186, 54, ease_out((tq - 20.2) / 0.5) * a, seed=443, width=6)
    # punchline
    text_at(f, "Bukan soal sudah atau belum qada'...", BLACK(46), CX, Y(790), INK, a * clamp((tq - 21.4) / 0.2), anchor='c', seed=444, t=t)
    highlight(f, BLACK(86), CX, Y(895 + 8), 'tetapi BILA.', 'BILA', ease_out((tq - 22.6) / 0.4) * a, seed=445, anchor='c')
    text_at(f, 'tetapi BILA.', BLACK(86), CX, Y(895), INK, a * clamp((tq - 22.1) / 0.2), anchor='c', seed=446, t=t)

# ---------- 4. example receipt ----------
def s_example(f, t, tq):
    a = life(t, 24.0, 32.2)
    label(f, '02  CONTOH', 60, Y(40), clamp((tq - 24.1) / 0.3) * a, seed=450, t=t)
    rc_a = a * clamp((tq - 24.4) / 0.15)
    cy = Y(390)
    if rc_a > 0:
        k = back_out((tq - 24.4) / 0.35)
        rw, rh = 660, 520
        rc = Image.new('RGBA', (rw, rh), (252, 250, 245, 255)); d = ImageDraw.Draw(rc)
        mono = MONO(30)
        lines = [("QADA' LEWAT 1 TAHUN", 24.8), ('', 0), ('Hari ditinggalkan ..... 7', 25.4), ("Qada' ............ 7 hari", 26.0),
                 ('Fidyah ....... 7 x RM4.00', 26.6), ('-' * 25, 27.1), ('JUMLAH FIDYAH ... RM28.00', 27.5)]
        for i, (ln, st) in enumerate(lines):
            if not ln: continue
            n = int(len(ln) * clamp((tq - st) / 0.35))
            d.text((40, 44 + i * 64), ln[:n], font=mono, fill=INK)
        cy = Y(390) - 180 * (1 - k)
        place(f, cutout(rc, border=0, angle=-1.5, seed=451), CX, cy, rc_a, 1.0, 452, t)
        marker_ellipse(f, CX + 108, cy + 168, 104, 44, ease_out((tq - 28.2) / 0.5) * a, seed=453, color=RED)
    text_at(f, 'Lewat 3 tahun?', BLACK(60), CX, Y(780), INK, a * clamp((tq - 29.0) / 0.2), anchor='c', seed=454, t=t)
    highlight(f, BLACK(110), CX, Y(890 + 8), 'RM84', 'RM84', ease_out((tq - 30.0) / 0.4) * a, seed=455, anchor='c')
    text_at(f, 'RM84', BLACK(110), CX, Y(890), INK, a * clamp((tq - 29.6) / 0.2), anchor='c', seed=456, t=t)
    text_at(f, 'Bertambah RM28 bagi setiap tahun yang dilewatkan.', MED(25), CX, Y(965), GREY, a * clamp((tq - 30.8) / 0.2), anchor='c', seed=457, t=t)

# ---------- 5. verdict ----------
def stamp(text, w=560, h=200):
    im = Image.new('RGBA', (w, h), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    d.rounded_rectangle((10, 10, w - 10, h - 10), 22, fill=(252, 250, 245, 255), outline=RED + (255,), width=12)
    d.rounded_rectangle((30, 30, w - 30, h - 30), 12, outline=RED + (255,), width=4)
    d.text((w / 2, h / 2 + 4), text, font=BLACK(118), fill=RED + (255,), anchor='mm')
    return im.rotate(-7, expand=True, resample=Image.BICUBIC)
STAMP = stamp('FAKTA')

def s_verdict(f, t, tq):
    a = life(t, 32.0, 38.8)
    label(f, '03  JAWAPAN', 60, Y(40), clamp((tq - 32.1) / 0.3) * a, seed=460, t=t)
    k = (tq - 32.5) / 0.3
    if k > 0:
        s = 1.8 - 0.8 * back_out(k)                           # slam in
        place(f, STAMP, CX, Y(270), a * clamp(k / 0.3), s, 461, t, 1.0)
    text_at(f, "Dah qada' pun", BLACK(76), CX, Y(520), INK, a * clamp((tq - 33.6) / 0.2), anchor='c', seed=462, t=t)
    text_at(f, 'boleh kena fidyah,', BLACK(76), CX, Y(615), INK, a * clamp((tq - 34.2) / 0.2), anchor='c', seed=463, t=t)
    highlight(f, BLACK(76), CX, Y(710 + 6), 'kalau lewat.', 'kalau lewat.', ease_out((tq - 35.2) / 0.4) * a, seed=464, anchor='c')
    text_at(f, 'kalau lewat.', BLACK(76), CX, Y(710), INK, a * clamp((tq - 34.8) / 0.2), anchor='c', seed=465, t=t)
    text_at(f, "Lewat kerana uzur (cth. sakit berpanjangan)?", MED(29), CX, Y(840), GREY, a * clamp((tq - 36.2) / 0.2), anchor='c', seed=466, t=t)
    text_at(f, 'Tiada fidyah lewat. Rujuk pejabat agama negeri jika ragu.', MED(25), CX, Y(888), GREY, a * clamp((tq - 36.8) / 0.2), anchor='c', seed=467, t=t)

# ---------- 6. outro ----------
def s_outro(f, t, tq):
    a = life(t, 38.6, 46.0)
    centered_label(f, 'BAYAR FIDYAH ONLINE', Y(60), clamp((tq - 38.7) / 0.3) * a, 470, t)
    for i, ln in enumerate(['Jangan Tangguh,', 'Puasa Hutang kita', 'Dengan Allah']):
        st = 39.0 + i * 0.35
        if i == 2: highlight(f, BLACK(80), CX, Y(420 + 6), ln, ln, ease_out((tq - 40.3) / 0.4) * a, seed=471, anchor='c')
        text_at(f, ln, BLACK(80), CX, Y(220 + i * 100), INK, a * clamp((tq - st) / 0.2), anchor='c', seed=472 + i, t=t)
    highlight(f, BLACK(56), CX, Y(600 + 6), 'www.bayarfidyahonline.com', 'www.bayarfidyahonline.com', ease_out((tq - 41.1) / 0.5) * a, seed=476, anchor='c')
    text_at(f, 'www.bayarfidyahonline.com', BLACK(56), CX, Y(600), INK, a * clamp((tq - 40.9) / 0.2), anchor='c', seed=477, t=t)
    text_at(f, 'Platform oleh', MED(28), CX, Y(760), GREY, a * clamp((tq - 41.7) / 0.2), anchor='c', seed=478, t=t)
    place(f, V.logo, CX, Y(840), a * clamp((tq - 41.7) / 0.2), 1.0, 479, t, 1.0)

def render(t):
    tq = q(t)
    f = B.bg(t)
    if t < 4.6: s_hook(f, t, tq)
    if 4.0 <= t < 9.4: s_title(f, t, tq)
    if 8.8 <= t < 24.4: s_timeline(f, t, tq)
    if 23.8 <= t < 32.4: s_example(f, t, tq)
    if 31.8 <= t < 39.0: s_verdict(f, t, tq)
    if t >= 38.4: s_outro(f, t, tq)
    c0 = max(c for c in CUTS if c <= t)
    z = 1.0 + min(0.03, 0.006 * (t - c0))
    if z > 1.001:
        w, h = int(W / z), int(H / z)
        f = f.crop(((W - w) // 2, (H - h) // 2, (W - w) // 2 + w, (H - h) // 2 + h)).resize((W, H), Image.BILINEAR)
    arr = np.asarray(f.convert('RGB')).astype('float32')
    fade = clamp((t - (DUR - 0.6)) / 0.6)
    if fade > 0: arr = arr * (1 - fade) + np.array((248, 251, 255), 'float32') * fade
    return Image.fromarray(arr.clip(0, 255).astype('uint8'))

if __name__ == '__main__':
    if len(sys.argv) > 1:
        for ts in sys.argv[1:]: render(float(ts)).save(f'{V.SP}mq_{V.FMT}_{ts}.jpg', quality=85)
        sys.exit()
    ff = imageio_ffmpeg.get_ffmpeg_exe()
    p = subprocess.Popen([ff, '-y', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f'{W}x{H}', '-r', str(FPS), '-i', '-',
                          '-c:v', 'libx264', '-preset', 'medium', '-crf', '20', '-pix_fmt', 'yuv420p', '-movflags', '+faststart', OUT],
                         stdin=subprocess.PIPE, stderr=subprocess.DEVNULL)
    for i in range(N): p.stdin.write(render(i / FPS).tobytes())
    p.stdin.close(); p.wait(); print('done', OUT)
