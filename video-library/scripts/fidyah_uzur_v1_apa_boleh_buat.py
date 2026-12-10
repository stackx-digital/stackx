"""Framework 'anak jaga ibu bapa uzur' / Video 1 (Problem aware, hook 1): "Mak tak larat puasa lagi. Apa kita boleh buat?" (~24s).
Apple-style light brand background, laid out in the Meta safe box. FMT=916 or FMT=45.
Usage: FMT=916 python3 fidyah_uzur_v1_apa_boleh_buat.py [preview seconds ...]"""
import math
from uzur_common import *

DUR = 24.0
OUT = OUTD + f'uzur_v1_apa_boleh_buat_{B.FMT}.mp4'
WAV = OUTD + 'music_uzur_v1.wav'
CUT = [0, 4.4, 17.5]
CARD = S5.shadow_card(S5.crop_to(B.ASSETS + 'fid/kat_warga-emas.webp', 470, 470), 36, 14)

def scene_hook(f, t):
    e = CUT[1] + 0.3
    a, b, s = life(t, 0.0, e, fin=0.6, fout=0.4)
    top_pill(f, a)
    place(f, CARD, W / 2, Y(335) + math.sin(t * 1.6) * 5, a, s, b)
    ka, kb, ks = life(t, 0.5, e, fin=0.5, fout=0.4)
    place(f, sprite('Mak tak larat', BIG, NAVY), W / 2, Y(665), ka, ks, kb)
    la, lb, ls = life(t, 0.85, e, fin=0.5, fout=0.4)
    place(f, sprite('puasa lagi...', BIG, grad='green'), W / 2, Y(785), la, ls, lb)
    ma, mb, ms = life(t, 1.9, e, fin=0.6, fout=0.4)
    place(f, sprite('Apa yang kita boleh buat?', font('InterDisplay-SemiBold', 46), GREY), W / 2, Y(910), ma, ms, mb)

QS = ['Kena ganti ke nanti?', 'Macam mana dengan puasa mak?', 'Kita boleh tolong macam mana?']
QT = [4.9, 7.4, 9.9]
def q_card(text, w=900, h=130):
    im = Image.new('RGBA', (w + 50, h + 60), (0, 0, 0, 0))
    sh = Image.new('RGBA', im.size, (0, 0, 0, 0)); ImageDraw.Draw(sh).rounded_rectangle((25, 34, 25 + w, 34 + h), 40, fill=(15, 40, 80, 40))
    im.alpha_composite(sh.filter(ImageFilter.GaussianBlur(12)))
    d = ImageDraw.Draw(im)
    d.rounded_rectangle((25, 20, 25 + w, 20 + h), 40, fill=PURE + (255,), outline=LINE + (255,), width=2)
    d.ellipse((50, 42, 50 + 86, 42 + 86), fill=TINT + (255,))
    d.text((93, 86), '?', font=font('InterDisplay-Bold', 58), fill=BLUE + (255,), anchor='mm')
    d.text((170, 85), text, font=font('InterDisplay-Bold', 40), fill=NAVY + (255,), anchor='lm')
    return im
QCARDS = [q_card(t) for t in QS]
CHECK = pill('Fidyah, bagi warga emas yang uzur', font('InterDisplay-Bold', 40), BLUE, PURE, 44, 96)

def scene_questions(f, t):
    s0, e = CUT[1], CUT[2] + 0.3
    a, b, s = life(t, s0, e)
    mini = S5.shadow_card(S5.crop_to(B.ASSETS + 'fid/kat_warga-emas.webp', 220, 220), 28, 12)
    place(f, mini, W / 2, Y(150), a, s, b)
    shift = ease_io((t - 12.6) / 0.6) * 80                        # the questions slide up to make room for the answer
    for i, (card, t0) in enumerate(zip(QCARDS, QT)):
        ka, kb, ks = life(t, t0, e, fin=0.6)
        if ka > 0.01: place(f, card, W / 2, Y(450 + i * 150 - shift), ka * (1 - 0.45 * ease_io((t - 12.6) / 0.6)), ks, kb)
    ra, rb, rs = life(t, 13.0, e, fin=0.6)
    place(f, sprite('Ada jalan yang mudah.', H2, grad='green'), W / 2, Y(800), ra, rs, rb)
    ca, cb, cs = life(t, 14.3, e, fin=0.6)
    place(f, CHECK, W / 2, Y(915), ca, cs, cb)

def render(t):
    f = B.bg(t)
    if t < CUT[1] + 0.4: scene_hook(f, t)
    if CUT[1] - 0.1 <= t < CUT[2] + 0.4: scene_questions(f, t)
    if t >= CUT[2] - 0.1: outro(f, t, CUT[2], DUR)
    return finish(f, t, DUR)

if __name__ == '__main__':
    run(render, DUR, OUT, WAV, 'uzur1', lambda w: S5.build_audio(w, DUR, CUT[1:] + [DUR - 1]))
