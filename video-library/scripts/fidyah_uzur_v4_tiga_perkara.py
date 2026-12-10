"""Framework 'anak jaga ibu bapa uzur' / Video 4 (Solution aware, hook 2): "3 perkara tentang fidyah warga emas yang ramai tak tahu" (~26s).
Apple-style kinetic cards on the light brand background, laid out in the Meta safe box.
Usage: FMT=916 python3 fidyah_uzur_v4_tiga_perkara.py [preview seconds ...]"""
import math
from uzur_common import *

DUR = 26.0
OUT = OUTD + f'uzur_v4_tiga_perkara_{B.FMT}.mp4'
WAV = OUTD + 'music_uzur_v4.wav'
CUT = [0, 3.9, 19.8]
ITEMS = [(["Tak perlu qada'.", 'Fidyah sahaja.'], 'Jika uzur dan tiada harapan untuk ganti kemudian.', 4.1),
         (['RM4 sehari.', 'Secupak beras.'], '30 hari = RM120 untuk satu Ramadan penuh.', 9.7),
         (['Anak boleh', 'bantu bayarkan.'], 'Bagi pihak mak atau ayah, terus dari telefon.', 15.3)]
GOLD, GOLD_D = (242, 190, 92), (214, 150, 40)
HF = font('InterDisplay-Bold', 92)

def badge(n, size=150):
    A = Image.new('RGBA', (size + 30, size + 30), (0, 0, 0, 0)); d = ImageDraw.Draw(A)
    sh = Image.new('RGBA', A.size, (0, 0, 0, 0)); ImageDraw.Draw(sh).ellipse((16, 24, 16 + size, 24 + size), fill=(6, 60, 160, 70))
    A.alpha_composite(sh.filter(ImageFilter.GaussianBlur(8)))
    k = np.clip(np.linspace(0, 1, size)[None, :, None] * 0.5 + np.linspace(0, 1, size)[:, None, None] * 0.5, 0, 1)
    col = (np.array(BLUE) * (1 - k) + np.array(SKY) * k).astype('uint8')
    c = Image.fromarray(np.broadcast_to(col, (size, size, 3)).copy()).convert('RGBA')
    m = Image.new('L', (size, size), 0); ImageDraw.Draw(m).ellipse((0, 0, size - 1, size - 1), fill=255); c.putalpha(m)
    A.alpha_composite(c, (8, 8))
    ImageDraw.Draw(A).text((8 + size / 2, 8 + size / 2 - 4), str(n), font=font('InterDisplay-Bold', int(size * 0.62)), fill=PURE + (255,), anchor='mm')
    return A
BADGES = [badge(n) for n in (1, 2, 3)]
HOOK_BADGE = badge(3, 250)

def icon1():                                                    # "Qada'" struck out, "Fidyah sahaja" lit
    im = Image.new('RGBA', (860, 220), (0, 0, 0, 0))
    a = pill("Qada'", font('InterDisplay-Bold', 50), (232, 236, 244), (140, 150, 170), 44, 104); im.alpha_composite(a, (30, 58))
    d = ImageDraw.Draw(im); d.line([(20, 110), (30 + a.width + 10, 110)], fill=(214, 60, 60, 255), width=9)
    d.polygon([(290, 90), (350, 110), (290, 130)], fill=BLUE + (255,))
    b = pill('Fidyah sahaja', font('InterDisplay-Bold', 50), BLUE, PURE, 44, 104); im.alpha_composite(b, (390, 58))
    return im
def coin(size=210):
    im = Image.new('RGBA', (size + 20, size + 20), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    d.ellipse((10, 10, 10 + size, 10 + size), fill=GOLD_D + (255,)); d.ellipse((20, 20, size, size), fill=GOLD + (255,))
    d.ellipse((38, 38, size - 18, size - 18), outline=(255, 236, 190, 255), width=4)
    d.text((10 + size / 2, 10 + size / 2 - 6), 'RM4', font=font('InterDisplay-Bold', int(size * 0.34)), fill=NAVY + (255,), anchor='mm')
    d.text((10 + size / 2, 10 + size / 2 + size * 0.24), 'sehari', font=font('Inter-SemiBold', int(size * 0.11)), fill=NAVY + (255,), anchor='mm')
    return im
def icon2():
    im = Image.new('RGBA', (860, 240), (0, 0, 0, 0))
    im.alpha_composite(coin(), (60, 5))
    ImageDraw.Draw(im).text((330, 120), '=', font=font('InterDisplay-Bold', 90), fill=NAVY + (255,), anchor='mm')
    bowl = Image.new('RGBA', (360, 230), (0, 0, 0, 0)); d = ImageDraw.Draw(bowl)
    d.ellipse((60, 30, 300, 120), fill=(255, 255, 255, 255), outline=(200, 210, 230, 255), width=5)
    d.chord((30, 70, 330, 230), 0, 180, fill=(234, 243, 254, 255), outline=(6, 107, 227, 255), width=7)
    d.text((180, 190), 'secupak beras', font=font('Inter-SemiBold', 30), fill=NAVY + (255,), anchor='mm')
    im.alpha_composite(bowl, (420, 0))
    return im
def icon3():
    im = Image.new('RGBA', (860, 230), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    for x, col, ch in ((140, (13, 148, 136), 'A'), (720, (232, 96, 70), 'M')):
        d.ellipse((x - 85, 30, x + 85, 200), fill=col + (255,))
        d.text((x, 115), ch, font=font('InterDisplay-Bold', 96), fill=PURE + (255,), anchor='mm')
    d.line([(250, 115), (610, 115)], fill=BLUE + (255,), width=10); d.polygon([(610, 88), (665, 115), (610, 142)], fill=BLUE + (255,))
    d.ellipse((380, 50, 480, 130), fill=(255, 230, 235, 255))
    d.ellipse((396, 66, 432, 102), fill=(232, 80, 100, 255)); d.ellipse((428, 66, 464, 102), fill=(232, 80, 100, 255))
    d.polygon([(397, 88), (463, 88), (430, 122)], fill=(232, 80, 100, 255))
    d.text((140, 215), 'Anak', font=font('Inter-SemiBold', 28), fill=GREY + (255,), anchor='mm')
    d.text((720, 215), 'Mak / Ayah', font=font('Inter-SemiBold', 28), fill=GREY + (255,), anchor='mm')
    return im
ICONS = [icon1(), icon2(), icon3()]

def scene_hook(f, t):
    e = CUT[1] + 0.3
    a, b, s = life(t, 0.0, e, fin=0.6, fout=0.4)
    top_pill(f, a)
    k = 1 + 0.06 * math.sin(t * 3)
    place(f, HOOK_BADGE, W / 2, Y(280), a, s * k, b)
    for i, (txt, st, fnt, gr) in enumerate((('perkara tentang fidyah', 0.5, HF, False), ('warga emas', 0.8, HF, True))):
        ka, kb, ks = life(t, st, e, fin=0.5, fout=0.4)
        place(f, sprite(txt, font('InterDisplay-Bold', 74), grad='green' if gr else None), W / 2, Y(570 + i * 100), ka, ks, kb)
    ma, mb, ms = life(t, 1.6, e, fin=0.5, fout=0.4)
    place(f, sprite('yang ramai tak tahu.', font('InterDisplay-SemiBold', 52), GREY), W / 2, Y(790), ma, ms, mb)

def scene_items(f, t):
    s0, e = CUT[1], CUT[2] + 0.3
    a, b, s = life(t, s0, e)
    for i, (lines, sub, t0) in enumerate(ITEMS):
        t_end = ITEMS[i + 1][2] + 0.45 if i < 2 else e
        ka, kb, ks = life(t, t0, t_end, fin=0.55, fout=0.45)
        if ka <= 0.01: continue
        dx = (1 - ease_out((t - t0) / 0.6)) * 70
        place(f, BADGES[i], 130 + dx, Y(80), ka, ks, kb)
        place(f, sprite(f'{i + 1} / 3', font('Inter-SemiBold', 34), GREY), W - 130 - dx, Y(80), ka, 1, kb)
        place(f, ICONS[i], W / 2 + dx, Y(380), ka, ks, kb)
        for j, ln in enumerate(lines):
            la, lb, ls = life(t, t0 + 0.25 + j * 0.2, t_end, fin=0.5, fout=0.4)
            place(f, sprite(ln, HF, grad='green' if j == 1 else None), W / 2 + dx, Y(630 + j * 108), la, ls, lb)
        sa, sb, ss = life(t, t0 + 0.9, t_end, fin=0.5, fout=0.4)
        for j, ln in enumerate(B.wrap(sub, font('Inter-Medium', 38), 860)):
            place(f, sprite(ln, font('Inter-Medium', 38), GREY), W / 2 + dx, Y(868 + j * 52), sa, 1, sb)
    # progress dots
    lay = layer(); d = ImageDraw.Draw(lay)
    for i in range(3):
        on = t >= ITEMS[i][2]
        d.ellipse((W / 2 - 60 + i * 60 - 10, Y(975) - 10, W / 2 - 60 + i * 60 + 10, Y(975) + 10), fill=(BLUE if on else LINE) + (255,))
    f.alpha_composite(alpha_img(lay, a))

def render(t):
    f = B.bg(t)
    if t < CUT[1] + 0.4: scene_hook(f, t)
    if CUT[1] - 0.1 <= t < CUT[2] + 0.4: scene_items(f, t)
    if t >= CUT[2] - 0.1: outro(f, t, CUT[2], DUR)
    return finish(f, t, DUR)

if __name__ == '__main__':
    run(render, DUR, OUT, WAV, 'uzur4', lambda w: music_akustik(w, DUR, [3.9, 15.3, 19.8], 15.5, 108))
