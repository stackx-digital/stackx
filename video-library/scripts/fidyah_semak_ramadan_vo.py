"""'Semak sebelum Ramadan' re-timed to the ElevenLabs voiceover (46s). Same scenes as fidyah_semak_ramadan.py.
Writes a silent video; the music bed comes from fidyah_semak_ramadan_vo_music.py; mix the voice with fidyah_vo_mix.py.
Usage: FMT=916 python3 fidyah_semak_ramadan_vo.py [preview seconds ...]"""
import sys, subprocess
import numpy as np
import imageio_ffmpeg
import fidyah_semak_ramadan as V

DUR = 46.0
N = int(V.FPS * DUR)
OUT = V.B.SP + f'semak_ramadan_vo_{V.B.FMT}_silent.mp4'
# (narration time, time in the 28.5s animation): each card, tick, tap and the RM84 land on the matching words
WARP = [(0, 0), (0.3, 0.3), (1.9, 0.8), (3.1, 2.4), (3.85, 3.3),                    # hook -> "Pertama" (card 1)
        (7.25, 4.4), (7.7, 4.5),                                                      # card 1 tick, "Qadak dahulu..." chip
        (10.8, 7.4), (14.3, 8.5), (14.65, 8.6),                                       # "Kedua" card 2, tick, "Fidyah berganda" chip
        (17.7, 11.5), (21.65, 12.6), (22.1, 12.7),                                    # "Ketiga" card 3, tick, chip
        (25.9, 16.0), (27.5, 17.0), (29.0, 17.8), (32.3, 19.45),                      # calculator: category tap, days 2 -> 7
        (33.4, 20.1), (34.4, 20.75), (39.35, 21.2),                                   # delay multiplier, RM84 on "lapan puluh empat ringgit"
        (40.4, 23.0), (40.76, 23.35), (41.54, 23.6), (42.3, 23.85),                   # CTA lines
        (43.3, 24.3), (44.0, 24.9), (46.0, 28.5)]                                     # URL on "bayar fidyah online dot com"
XS, YS = [a for a, _ in WARP], [b for _, b in WARP]
def warp(T): return float(np.interp(T, XS, YS))

if __name__ == '__main__':
    if len(sys.argv) > 1:
        for ts in sys.argv[1:]: V.render(warp(float(ts))).save(f'{V.B.SP}srvo_{V.B.FMT}_{ts}.jpg', quality=85)
        sys.exit()
    ff = imageio_ffmpeg.get_ffmpeg_exe()
    p = subprocess.Popen([ff, '-y', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f'{V.W}x{V.H}', '-r', str(V.FPS), '-i', '-',
                          '-c:v', 'libx264', '-preset', 'medium', '-crf', '21', '-pix_fmt', 'yuv420p', '-movflags', '+faststart', OUT],
                         stdin=subprocess.PIPE, stderr=subprocess.DEVNULL)
    for i in range(N): p.stdin.write(V.render(warp(i / V.FPS)).tobytes())
    p.stdin.close(); p.wait(); print('done', OUT)
