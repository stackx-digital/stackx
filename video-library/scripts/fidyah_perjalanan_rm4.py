"""Video 'Perjalanan RM4 anda' (trust angle, ~37s): from payment to rice to distribution to a photo report.
Real photos from the site's 'Update Agihan' reports; light brand background (same as the other Apple-style videos).
FMT=916 (1080x1920 Reels/Stories) or FMT=45 (1080x1350 Feed).
Usage: FMT=916 python3 fidyah_perjalanan_rm4.py [preview seconds ...]"""
import math, sys, subprocess
import numpy as np
from PIL import Image, ImageDraw, ImageFilter
import imageio_ffmpeg
import fidyah_meta_ads as B
import fidyah_siri5_si_mati as S5                  # shared: photo crop/shadow cards, location chips, URL pill
from fidyah_meta_ads import (W, H, FPS, Y, sprite, place, life, layer, alpha_img, font, clamp, ease_out, ease_io,
                             BLUE, SKY, NAVY, GREY, PURE, LINE, TINT, H2, TINY, CAP)

DUR = 37.0
N = int(FPS * DUR)
OUT = B.SP + f'perjalanan_rm4_{B.FMT}.mp4'
WAV = B.SP + 'music_perjalanan_rm4.wav'
CUT = [0, 4.2, 24.2, 31.0]          # hook, journey (4 steps x 5s), photo reports, CTA
GOLD, GOLD_D = (242, 190, 92), (214, 150, 40)
AG = B.ASSETS + 'fid/agihan/'

def top_pill(f, a, s='BAYAR FIDYAH ONLINE'):
    fnt = font('Inter-SemiBold', 26)
    w = int(fnt.getlength(s)) + 44
    lay = layer(); d = ImageDraw.Draw(lay)
    d.rounded_rectangle((W / 2 - w / 2, Y(0), W / 2 + w / 2, Y(48)), 24, fill=TINT + (255,))
    d.text((W / 2, Y(24)), s, font=fnt, fill=BLUE + (255,), anchor='mm')
    f.alpha_composite(alpha_img(lay, a))

def pill(text, fnt, bg, fg, padx=30, h=60):
    w = int(fnt.getlength(text)) + 2 * padx
    im = Image.new('RGBA', (w, h), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    d.rounded_rectangle((0, 0, w - 1, h - 1), h // 2, fill=bg + (255,))
    d.text((w / 2, h / 2), text, font=fnt, fill=fg + (255,), anchor='mm')
    return im

def coin(size=260):
    im = Image.new('RGBA', (size + 40, size + 40), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    sh = Image.new('RGBA', im.size, (0, 0, 0, 0)); ImageDraw.Draw(sh).ellipse((24, 36, 24 + size, 36 + size), fill=(15, 40, 80, 55))
    im.alpha_composite(sh.filter(ImageFilter.GaussianBlur(10)))
    d.ellipse((20, 20, 20 + size, 20 + size), fill=GOLD_D + (255,))
    d.ellipse((32, 32, 8 + size, 8 + size), fill=GOLD + (255,))
    d.ellipse((52, 52, size - 12, size - 12), outline=(255, 236, 190, 255), width=5)
    d.text((20 + size / 2, 20 + size / 2 - 8), 'RM4', font=font('InterDisplay-Bold', int(size * 0.34)), fill=NAVY + (255,), anchor='mm')
    d.text((20 + size / 2, 20 + size / 2 + size * 0.24), 'sehari', font=font('Inter-SemiBold', int(size * 0.12)), fill=NAVY + (255,), anchor='mm')
    return im
COIN = coin()

# ---------- 1. hook ----------
HF = font('InterDisplay-Bold', 76)
def scene_hook(f, t):
    e = CUT[1] + 0.3
    a, b, s = life(t, 0.0, e, fin=0.6, fout=0.4)
    top_pill(f, a)
    bob = math.sin(t * 2.2) * 8
    place(f, COIN, W / 2, Y(250) + bob, a, s, b)
    ka, kb, ks = life(t, 0.5, e, fin=0.6, fout=0.4)
    place(f, sprite('Ke mana perginya', HF, NAVY), W / 2, Y(560), ka, ks, kb)
    la, lb, ls = life(t, 0.9, e, fin=0.6, fout=0.4)
    place(f, sprite('fidyah yang kita bayar?', HF, grad='green'), W / 2, Y(660), la, ls, lb)
    ma, mb, ms = life(t, 1.9, e, fin=0.6, fout=0.4)
    place(f, sprite('Ikuti perjalanannya.', font('InterDisplay-SemiBold', 46), GREY), W / 2, Y(800), ma, ms, mb)

# ---------- 2. the journey ----------
CWD, CHT = 820, 440
def inner_pay():
    im = Image.new('RGBA', (CWD, CHT), TINT + (255,)); d = ImageDraw.Draw(im)
    c = coin(250); im.alpha_composite(c, (30, (CHT - c.height) // 2 + 6))
    d.text((340, 120), 'Fidyah RM4', font=font('InterDisplay-Bold', 54), fill=NAVY + (255,), anchor='lm')
    d.text((340, 178), 'bagi sehari puasa', font=font('Inter-Medium', 34), fill=GREY + (255,), anchor='lm')
    x = 340
    for txt in ('FPX', 'Kad', 'QR'):
        p = pill(txt, font('InterDisplay-Bold', 32), PURE, BLUE, 30, 64); im.alpha_composite(p, (x, 250)); x += p.width + 16
    d.text((340, 352), 'Resit rasmi terus ke emel', font=font('Inter-Medium', 30), fill=GREY + (255,), anchor='lm')
    return im
def inner_report():
    im = Image.new('RGBA', (CWD, CHT), PURE + (255,)); d = ImageDraw.Draw(im)
    ph = S5.crop_to(AG + 'a2.jpg', 330, 330).convert('RGBA')
    m = Image.new('L', ph.size, 0); ImageDraw.Draw(m).rounded_rectangle((0, 0, 329, 329), 26, fill=255); ph.putalpha(m)
    im.alpha_composite(ph, (40, 55))
    d.text((420, 70), 'UPDATE AGIHAN', font=font('Inter-SemiBold', 26), fill=BLUE + (255,), anchor='lm')
    d.text((420, 112), '20 Oktober 2026', font=font('Inter-Medium', 28), fill=GREY + (255,), anchor='lm')
    for i, ln in enumerate(('Agihan Fidyah', 'Rumah Ngaji', 'Semporna')):
        d.text((420, 175 + i * 50), ln, font=font('InterDisplay-Bold', 40), fill=NAVY + (255,), anchor='lm')
    p = pill('Semporna, Sabah', font('Inter-SemiBold', 28), TINT, BLUE, 28, 56); im.alpha_composite(p, (420, 335))
    return im
STEP_CARDS = [S5.shadow_card(inner_pay(), 34, 12),
              S5.shadow_card(S5.crop_to(B.ASSETS + 'fid/gal/g1.jpg', CWD, CHT), 34, 12),
              S5.shadow_card(S5.crop_to(AG + 'a10.jpg', CWD, CHT), 34, 12),
              S5.shadow_card(inner_report(), 34, 12)]
STEPS = [('Anda bayar', 'RM4 sehari, online dalam beberapa minit', 4.2),
         ('Disediakan sebagai beras', 'Secupak beras bagi setiap hari puasa', 9.2),
         ('Diagihkan kepada asnaf', 'Fakir miskin & asnaf, melalui projek Dapur Ihsan', 14.2),
         ('Dilaporkan kepada anda', 'Gambar, lokasi & jumlah penerima di laman', 19.2)]
def badge(n, done):
    im = Image.new('RGBA', (80, 80), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    if done:
        d.ellipse((3, 3, 76, 76), fill=BLUE + (255,)); d.line([(23, 41), (35, 53), (58, 28)], fill=PURE + (255,), width=8, joint='curve')
    else:
        d.ellipse((3, 3, 76, 76), fill=PURE + (255,), outline=BLUE + (255,), width=6)
        d.text((40, 40), str(n), font=font('InterDisplay-Bold', 38), fill=BLUE + (255,), anchor='mm')
    return im
BADGES = {(n, d_): badge(n, d_) for n in range(1, 5) for d_ in (False, True)}

def scene_journey(f, t):
    s0, e = CUT[1], CUT[2] + 0.3
    a, b, s = life(t, s0, e)
    place(f, sprite('Perjalanan fidyah anda', font('Inter-SemiBold', 34), BLUE), W / 2, Y(30), a, 1, b)
    for i, (ttl, sub, t0) in enumerate(STEPS):
        t_end = STEPS[i + 1][2] + 0.5 if i < 3 else e
        ca, cb, cs = life(t, t0, t_end, fin=0.6, fout=0.5)
        if ca > 0.01: place(f, STEP_CARDS[i], W / 2, Y(308), ca, cs, cb)
    # timeline rows under the picture
    y0 = 618
    for i, (ttl, sub, t0) in enumerate(STEPS):
        ra, rb, rs = life(t, t0 - 0.1, e, fin=0.6, fout=0.4)
        if ra <= 0.01: continue
        yy = y0 + i * 94
        done = t >= (STEPS[i + 1][2] if i < 3 else t0 + 3.2)
        place(f, BADGES[(i + 1, done)], 100, Y(yy), ra, 1, rb)
        hs = sprite(ttl, font('InterDisplay-Bold', 40), NAVY if not done or i == 3 else NAVY)
        place(f, hs, 160 + hs.width / 2 - 40 + (1 - ra) * 30, Y(yy - 20), ra, 1, rb)
        ss = sprite(sub, font('Inter-Medium', 26), GREY)
        place(f, ss, 160 + ss.width / 2 - 40 + (1 - ra) * 30, Y(yy + 22), ra, 1, rb)
        if i < 3:
            na = clamp((t - STEPS[i + 1][2] + 0.1) / 0.5)
            lay = layer(); d = ImageDraw.Draw(lay)
            d.line([(100, Y(yy) + 42), (100, Y(yy) + 42 + 18 * na)], fill=BLUE + (255,), width=5)
            f.alpha_composite(alpha_img(lay, ra))

# ---------- 3. recent photo reports ----------
def scene_reports(f, t):
    s0, e = CUT[2], CUT[3] + 0.3
    a, b, s = life(t, s0, e)
    place(f, sprite('Laporan agihan terkini', font('Inter-SemiBold', 34), BLUE), W / 2, Y(30), a, 1, b)
    order = [0, 1, 3]                                          # a2 Semporna, a6 Lahad Datu, a11 Rumah Ngaji
    per = 1.9
    for k, gi in enumerate(order):
        st = s0 + 0.3 + k * per
        if t < st - 0.05: continue
        card = S5.GAL[gi][0]
        kk = ease_out((t - st) / 0.6)
        out = 1.0 if k == len(order) - 1 else 1 - ease_io((t - st - per) / 0.5)
        if out <= 0.01: continue
        im = card.rotate((-2.5, 2.0, -1.5)[k] * (1 - 0.3 * kk), resample=Image.BICUBIC, expand=True)
        place(f, im, W / 2 + (1 - kk) * (260 if k % 2 else -260), Y(400), a * kk * out, 0.97 + 0.03 * kk, b)
        ca = clamp((t - st - 0.3) / 0.4) * out
        place(f, S5.CHIPS[gi], W / 2, Y(735), a * ca, 1, b)
    ka, kb, ks = life(t, s0 + 2.3, e)
    place(f, sprite('Setiap fidyah,', font('InterDisplay-Bold', 62), NAVY), W / 2, Y(840), ka, ks, kb)
    la, lb, ls = life(t, s0 + 2.8, e)
    place(f, sprite('dilaporkan dengan gambar.', font('InterDisplay-Bold', 62), grad='green'), W / 2, Y(920), la, ls, lb)

# ---------- 4. CTA ----------
def scene_outro(f, t):
    s0 = CUT[3]
    a, b, s = life(t, s0, DUR + 1)
    top_pill(f, a)
    for i, ln in enumerate(['Jangan Tangguh,', 'Puasa Hutang kita', 'Dengan Allah']):
        ka, kb, ks = life(t, s0 + 0.2 + i * 0.3, DUR + 1)
        place(f, sprite(ln, H2, grad='green' if i == 2 else None), W / 2, Y(220 + i * 100), ka, ks, kb)
    pa = life(t, s0 + 1.3, DUR + 1)[0]
    x = max(0, t - s0 - 1.3)
    sp = 1 - math.exp(-x * 9) * math.cos(x * 20) if t >= s0 + 1.3 else 0
    place(f, S5.PILL, W / 2, Y(620), pa, max(0.01, sp))
    la, lb, _ = life(t, s0 + 1.9, DUR + 1)
    place(f, sprite('Platform oleh', TINY, GREY), W / 2, Y(790), la, 1, lb)
    place(f, B.LOGO, W / 2, Y(880), la, 1, lb)

def render(t):
    f = B.bg(t)
    if t < CUT[1] + 0.4: scene_hook(f, t)
    if CUT[1] - 0.1 <= t < CUT[2] + 0.4: scene_journey(f, t)
    if CUT[2] - 0.1 <= t < CUT[3] + 0.4: scene_reports(f, t)
    if t >= CUT[3] - 0.1: scene_outro(f, t)
    out = f.convert('RGB')
    fade = clamp((t - (DUR - 0.6)) / 0.6)
    if fade > 0: out = Image.blend(out, Image.new('RGB', (W, H), (248, 251, 255)), fade)
    return out

if __name__ == '__main__':
    if len(sys.argv) > 1:
        for ts in sys.argv[1:]: render(float(ts)).save(f'{B.SP}pr_{B.FMT}_{ts}.jpg', quality=85)
        sys.exit()
    ff = imageio_ffmpeg.get_ffmpeg_exe()
    p = subprocess.Popen([ff, '-y', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f'{W}x{H}', '-r', str(FPS), '-i', '-',
                          '-i', WAV, '-map', '0:v', '-map', '1:a', '-c:v', 'libx264', '-preset', 'medium', '-crf', '21',
                          '-pix_fmt', 'yuv420p', '-c:a', 'aac', '-b:a', '192k', '-shortest', '-movflags', '+faststart', OUT],
                         stdin=subprocess.PIPE, stderr=subprocess.DEVNULL)
    for i in range(N): p.stdin.write(render(i / FPS).tobytes())
    p.stdin.close(); p.wait(); print('done', OUT)
