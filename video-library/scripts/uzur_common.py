"""Shared pieces for the five 'anak jaga ibu bapa uzur' videos (framework: 1 ad set, 1 persona, 1 angle)."""
import math, sys, subprocess, os
import numpy as np
from PIL import Image, ImageDraw, ImageFilter
import imageio_ffmpeg
import fidyah_meta_ads as B
import fidyah_siri5_si_mati as S5
from fidyah_meta_ads import (W, H, FPS, Y, sprite, place, life, layer, alpha_img, font, clamp, ease_out, ease_io,
                             BLUE, SKY, NAVY, GREY, PURE, LINE, TINT, H2, BIG, TINY, CAP)
HERE = os.path.dirname(os.path.abspath(__file__))
OUTD = B.SP

def top_pill(f, a, s='BAYAR FIDYAH ONLINE'):
    fnt = font('Inter-SemiBold', 26)
    w = int(fnt.getlength(s)) + 44
    lay = layer(); d = ImageDraw.Draw(lay)
    d.rounded_rectangle((W / 2 - w / 2, Y(0), W / 2 + w / 2, Y(48)), 24, fill=TINT + (255,))
    d.text((W / 2, Y(24)), s, font=fnt, fill=BLUE + (255,), anchor='mm')
    f.alpha_composite(alpha_img(lay, a))

def outro(f, t, s0, dur):
    a, b, s = life(t, s0, dur + 1)
    top_pill(f, a)
    for i, ln in enumerate(['Jangan Tangguh,', 'Puasa Hutang kita', 'Dengan Allah']):
        ka, kb, ks = life(t, s0 + 0.15 + i * 0.28, dur + 1)
        place(f, sprite(ln, H2, grad='green' if i == 2 else None), W / 2, Y(220 + i * 100), ka, ks, kb)
    pa = life(t, s0 + 1.2, dur + 1)[0]
    x = max(0, t - s0 - 1.2)
    sp = 1 - math.exp(-x * 9) * math.cos(x * 20) if t >= s0 + 1.2 else 0
    place(f, S5.PILL, W / 2, Y(620), pa, max(0.01, sp))
    la, lb, _ = life(t, s0 + 1.8, dur + 1)
    place(f, sprite('Platform oleh', TINY, GREY), W / 2, Y(790), la, 1, lb)
    place(f, B.LOGO, W / 2, Y(880), la, 1, lb)

def pill(text, fnt, bg, fg, padx=30, h=64):
    w = int(fnt.getlength(text)) + 2 * padx
    im = Image.new('RGBA', (w, h), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    d.rounded_rectangle((0, 0, w - 1, h - 1), h // 2, fill=bg + (255,))
    d.text((w / 2, h / 2), text, font=fnt, fill=fg + (255,), anchor='mm')
    return im

def music_akustik(path, dur, cuts, spark, bpm=100):
    subprocess.run([sys.executable, os.path.join(HERE, 'musik_akustik.py'), path, str(dur), ','.join(str(c) for c in cuts), str(spark), str(bpm)], check=True, capture_output=True)

def run(render, dur, out, wav, tag, make_music):
    """no args: full render with audio; args: preview frames at those seconds"""
    if len(sys.argv) > 1:
        for ts in sys.argv[1:]: render(float(ts)).save(f'{OUTD}{tag}_{B.FMT}_{ts}.jpg', quality=86)
        return
    make_music(wav)
    ff = imageio_ffmpeg.get_ffmpeg_exe()
    p = subprocess.Popen([ff, '-y', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f'{W}x{H}', '-r', str(FPS), '-i', '-',
                          '-i', wav, '-map', '0:v', '-map', '1:a', '-c:v', 'libx264', '-preset', 'medium', '-crf', '21',
                          '-pix_fmt', 'yuv420p', '-c:a', 'aac', '-b:a', '192k', '-shortest', '-movflags', '+faststart', out],
                         stdin=subprocess.PIPE, stderr=subprocess.DEVNULL)
    for i in range(int(FPS * dur)): p.stdin.write(render(i / FPS).tobytes())
    p.stdin.close(); p.wait(); print('done', out)

def finish(f, t, dur):
    out = f.convert('RGB')
    fade = clamp((t - (dur - 0.6)) / 0.6)
    if fade > 0: out = Image.blend(out, Image.new('RGB', (W, H), (248, 251, 255)), fade)
    return out
