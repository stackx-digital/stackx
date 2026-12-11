"""Selaraskan lima video 'anak jaga ibu bapa uzur' dengan suara ElevenLabs (assets/vo/ibu-bapa-uzur/).
Setiap video ada jadual WARP: (masa dalam bacaan, masa dalam animasi asal). Muzik dijana semula mengikut masa baharu.
Guna: FMT=916 python3 fidyah_uzur_vo.py v1|v2|v3|v4|v5 [saat pratonton ...]   -> output/uzur_vo_{v}_{FMT}.mp4"""
import os, sys, subprocess, wave, importlib
import numpy as np
import imageio_ffmpeg
HERE = os.path.dirname(os.path.abspath(__file__))
LIB = os.path.dirname(HERE)
VO = os.path.join(LIB, 'assets', 'vo', 'ibu-bapa-uzur') + '/'
OUTD = os.path.join(LIB, 'output') + '/'
FMT = os.environ.get('FMT', '916')
which = sys.argv[1]
previews = [float(x) for x in sys.argv[2:]]

CONF = {
 'v1': dict(mod='fidyah_uzur_v1_apa_boleh_buat', dur=23.6, vo=['v1.mp3'], warp=[
    (0, 0), (0.4, 0.5), (0.9, 0.85), (2.0, 1.9), (3.6, 3.9), (4.8, 4.9), (6.6, 7.4), (8.3, 9.9), (11.4, 13.0), (13.0, 14.3),
    (15.55, 17.5), (15.75, 17.65), (16.9, 17.93), (18.0, 18.21), (19.25, 18.7), (20.0, 19.3), (23.6, 24.0)]),
 'v2': dict(mod='fidyah_uzur_v2_chat', dur=36.0, vo=['v2a.mp3', 'v2b.mp3'], warp=[
    (0, 0.0), (1.85, 0.4), (2.4, 0.9), (4.2, 1.6), (5.8, 3.4), (22.4, 20.0), (24.9, 22.0), (25.3, 22.1), (28.4, 22.18), (28.55, 22.22),
    (29.84, 22.52), (30.7, 22.8), (32.87, 23.3), (33.8, 23.9), (36.0, 28.0)]),
 'v3': dict(mod='fidyah_uzur_v3_qada_atau_fidyah', dur=47.0, vo=['v3.mp3'], warp=[
    (0.0, 0.0), (0.2, 0.7), (0.9, 1.1), (2.1, 2.0), (2.75, 2.6), (3.6, 4.2), (4.0, 4.3), (7.9, 4.8), (8.6, 5.5), (9.2, 6.2), (9.6, 7.0),
    (10.3, 7.6), (10.9, 8.3), (11.2, 9.0), (11.3, 9.3), (11.5, 10.4), (11.8, 11.0), (13.0, 13.0), (15.5, 13.7), (16.0, 14.2), (17.2, 15.0),
    (19.1, 17.0), (19.6, 17.6), (21.0, 19.6), (23.7, 20.5), (24.2, 21.0), (24.6, 22.0), (25.1, 23.0), (26.7, 24.0), (29.3, 26.6), (29.6, 27.0),
    (30.0, 27.4), (31.0, 28.0), (32.8, 28.6), (34.0, 29.1), (34.5, 29.5), (35.5, 30.2), (36.6, 30.9), (36.9, 31.2), (37.5, 31.6), (38.8, 32.9),
    (38.9, 33.0), (39.0, 33.15), (40.3, 33.43), (41.4, 33.71), (43.4, 34.2), (44.3, 34.8), (47.0, 39.0)]),
 'v4': dict(mod='fidyah_uzur_v4_tiga_perkara', dur=36.5, vo=['v4.mp3'], warp=[
    (0, 0.1), (0.4, 0.5), (1.6, 0.8), (2.9, 1.6), (4.9, 3.9), (5.5, 4.1), (6.1, 4.35), (8.2, 4.55), (8.5, 5.0), (14.4, 9.7), (15.3, 9.95),
    (16.6, 10.15), (19.4, 10.6), (22.6, 15.3), (23.6, 15.55), (24.8, 15.75), (26.0, 16.2), (27.9, 19.8), (28.06, 19.95), (29.45, 20.23),
    (30.4, 20.51), (32.55, 21.0), (33.3, 21.6), (36.5, 26.0)]),
 'v5': dict(mod='fidyah_uzur_v5_kira_sendiri', dur=34.0, vo=['v5.mp3'], warp=[
    (0, 0.0), (0.3, 0.1), (2.42, 0.6), (4.2, 1.4), (5.0, 3.7), (5.3, 3.8), (5.8, 4.3), (6.9, 6.0), (9.4, 7.3), (9.6, 7.5), (10.3, 8.2),
    (11.0, 9.1), (11.6, 10.0), (12.1, 10.9), (12.6, 11.8), (14.1, 12.5), (16.9, 15.4), (17.1, 15.6), (22.0, 18.6), (22.1, 18.75),
    (23.94, 19.03), (25.2, 19.31), (27.1, 19.8), (28.5, 20.4), (34.0, 24.6)]),
}
cfg = CONF[which]
sys.path.insert(0, HERE)
M = importlib.import_module(cfg['mod'])
XS, YS = [a for a, _ in cfg['warp']], [b for _, b in cfg['warp']]
warp = lambda T: float(np.interp(T, XS, YS))
unwarp = lambda t: float(np.interp(t, YS, XS))
DUR = cfg['dur']
tag = f'uzur_vo_{which}_{FMT}'

def render_silent(path):
    ff = imageio_ffmpeg.get_ffmpeg_exe()
    W_, H_ = M.W if hasattr(M, 'W') else None, M.H if hasattr(M, 'H') else None
    p = subprocess.Popen([ff, '-y', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f'{W_}x{H_}', '-r', '30', '-i', '-',
                          '-c:v', 'libx264', '-preset', 'medium', '-crf', '21', '-pix_fmt', 'yuv420p', '-movflags', '+faststart', path],
                         stdin=subprocess.PIPE, stderr=subprocess.DEVNULL)
    for i in range(int(30 * DUR)): p.stdin.write(M.render(warp(i / 30)).tobytes())
    p.stdin.close(); p.wait()

def music(path):
    if which == 'v1':
        M.S5.build_audio(path, DUR, [unwarp(4.4), unwarp(17.5), unwarp(23.0)])
    elif which == 'v2':
        SR = M.SR; n = int(DUR * SR); fx = np.zeros(n)
        for tt, name, arg in M.SFX:
            x = M.sfx(name, arg); i0 = int(unwarp(tt) * SR)
            if 0 <= i0 < n: fx[i0:i0 + len(x)] += x[:n - i0]
        bed = M.lofi(DUR); bed *= 0.34 / max(1e-6, np.percentile(np.abs(bed), 99.9))
        out = np.tanh((bed + fx[:, None] * 0.8) * 1.1) * 0.92
        with wave.open(path, 'wb') as w:
            w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes((out * 32767).astype('<i2').tobytes())
    elif which == 'v3':
        M.music_akustik(path, DUR, [unwarp(4.2), unwarp(26.6), unwarp(33.0)], unwarp(29.6), 96)
    elif which == 'v4':
        M.music_akustik(path, DUR, [unwarp(3.9), unwarp(15.3), unwarp(19.8)], unwarp(15.5), 108)
    elif which == 'v5':
        M.music_akustik(path, DUR, [unwarp(3.8), unwarp(12.0), unwarp(18.6)], unwarp(12.5), 100)

def narration():
    """one file per video; video 2 has two clips (hook and closing) placed on a silent track"""
    ff = imageio_ffmpeg.get_ffmpeg_exe(); SR = 44100
    def load(f):
        raw = subprocess.run([ff, '-loglevel', 'error', '-i', VO + f, '-f', 's16le', '-ac', '1', '-ar', str(SR), '-'], capture_output=True).stdout
        return np.frombuffer(raw, '<i2').astype(np.float32) / 32768
    if len(cfg['vo']) == 1: return VO + cfg['vo'][0]
    a, b = load(cfg['vo'][0]), load(cfg['vo'][1])
    n = int((DUR - 0.5) * SR); x = np.zeros(n, np.float32)
    x[:len(a)] += a; i0 = int(24.9 * SR); x[i0:i0 + len(b)] += b[:n - i0]
    path = OUTD + 'narasi_uzur_v2.wav'
    with wave.open(path, 'wb') as w:
        w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR); w.writeframes((x * 32767).astype('<i2').tobytes())
    return path

if previews:
    for T in previews: M.render(warp(T)).save(f'{OUTD}{tag}_{T}.jpg', quality=86)
    sys.exit()
os.makedirs(OUTD, exist_ok=True)
silent, wav, final = OUTD + tag + '_silent.mp4', OUTD + tag + '_music.wav', OUTD + tag + '.mp4'
render_silent(silent); music(wav)
subprocess.run([sys.executable, os.path.join(HERE, 'fidyah_vo_mix.py'), narration(), wav, silent, final], check=True)
print('done', final)
