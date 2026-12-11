# Muzik menginsafkan (reflektif, perlahan, kunci minor): piano lembut + tali hangat + cello panjang, tiada perkusi.
# Guna: python3 musik_insaf.py out.wav DUR cut1,cut2,cut3 SPARK [BPM]   (antara muka sama dengan musik_akustik.py)
# Semua disintesis sendiri (tiada sampel, tiada hak cipta). Naik perlahan, dan selesai dengan akord major yang lega.
import numpy as np, wave, sys
OUTPATH = sys.argv[1]
SR, DUR = 44100, float(sys.argv[2]); N = int(SR * DUR)
CUTS = [float(x) for x in sys.argv[3].split(',')]; SPARK = float(sys.argv[4])
BPM = min(float(sys.argv[5]) if len(sys.argv) > 5 else 66, 66) * 0.95; BEAT = 60 / BPM; BAR = BEAT * 4
rng = np.random.default_rng(21)
L = np.zeros(N); R = np.zeros(N)
def hz(m): return 440 * 2 ** ((m - 69) / 12)
def add(x, st, g=1.0, pan=0.5):
    i0 = int(st * SR)
    if i0 >= N or i0 < 0: return
    x = x[:N - i0]; L[i0:i0 + len(x)] += x * g * (1 - pan) * 1.4; R[i0:i0 + len(x)] += x * g * pan * 1.4

def piano(m, dur=3.2):
    n = int(dur * SR); t = np.arange(n) / SR; f = hz(m)
    x = sum(np.sin(2 * np.pi * f * k * (1 + 0.0004 * k * k) * t) / k ** 1.4 * np.exp(-t * (0.9 + 0.7 * k)) for k in range(1, 8))
    x += rng.normal(0, 1, n) * np.exp(-t * 120) * 0.02
    return x * np.minimum(1, t / 0.004)
def strings(notes, dur, g=0.035):
    n = int(dur * SR); t = np.arange(n) / SR; x = np.zeros(n)
    for m in notes:
        for det in (-0.09, 0.0, 0.09):
            ph = rng.uniform(0, 6); f = hz(m) * 2 ** (det / 12)
            x += sum(np.sin(2 * np.pi * f * k * t + ph) / k ** 1.6 for k in range(1, 6)) * (1 + 0.12 * np.sin(2 * np.pi * 4.6 * t + ph))
    env = np.minimum(1, t / 2.2) * np.minimum(1, (dur - t) / 2.0)
    return x * env * g / len(notes)
def cello(m, dur):
    n = int(dur * SR); t = np.arange(n) / SR
    x = sum(np.sin(2 * np.pi * hz(m) * k * t) / k ** 1.3 for k in range(1, 7)) * (1 + 0.06 * np.sin(2 * np.pi * 5 * t))
    return x * np.minimum(1, t / 0.5) * np.minimum(1, (dur - t) / 0.8)
def bell(m, dur=3.0):
    n = int(dur * SR); t = np.arange(n) / SR; f = hz(m)
    return sum(np.sin(2 * np.pi * f * r * t) * a * np.exp(-t * d) for r, a, d in ((1, 1, 1.4), (2.76, 0.3, 2.6), (5.4, 0.12, 5))) * np.minimum(1, t / 0.003)

# Am - F - C - G (i - VI - III - VII), kemudian Dm - Am - F - E (rasa taubat) pada bahagian tengah
PROG_A = [(45, (57, 60, 64, 69)), (41, (53, 57, 60, 65)), (48, (55, 60, 64, 67)), (43, (55, 59, 62, 67))]
PROG_B = [(38, (53, 57, 62, 65)), (45, (57, 60, 64, 69)), (41, (53, 57, 60, 65)), (40, (52, 56, 59, 64))]
def prog_at(t):
    b = int(t // BAR); return (PROG_B if (CUTS[1] <= t and (b // 4) % 2 == 0) else PROG_A)[b % 4]
END = CUTS[2]
for b in range(int(END / BAR) + 1):
    st = b * BAR
    if st >= END: break
    root, notes = prog_at(st)
    add(strings(notes[:3] if st < CUTS[0] else notes, BAR + 1.5, 0.03 if st < CUTS[0] else 0.042), st, 1, 0.5)
    add(cello(root, BAR * 0.98), st, 0.28 if st < CUTS[0] else 0.34, 0.45)
# piano jarang: 1 nota setiap setengah bar pada awal, arpeggio lembut selepas potongan pertama
for i in range(int(END / (BEAT))):
    st = i * BEAT; root, notes = prog_at(st); k = i % 4
    if st < CUTS[0]:
        if k in (0, 2): add(piano(notes[3] + (12 if k == 2 else 0), 3.2), st, 0.16, 0.4 + 0.2 * (k == 2))
    else:
        seq = [notes[0] + 12, notes[2] + 12, notes[3] + 12, notes[2] + 12]
        add(piano(seq[k], 3.0), st, 0.13 + 0.05 * (k == 0), 0.35 + 0.1 * k)
# loceng lembut pada setiap potongan, dan satu nota harapan pada SPARK (RM84 / momen jumlah)
for c in CUTS:
    add(bell(88, 3.0), c, 0.05, 0.55)
for k, m in enumerate((76, 79, 83, 88)):
    add(bell(m, 3.0), SPARK + k * 0.18, 0.06, 0.4 + 0.07 * k)
# penutup: akord C major yang lega
add(strings((60, 64, 67, 72), DUR - END + 2.0, 0.06), END)
add(cello(48, DUR - END + 1.0), END, 0.4, 0.45)
for k, m in enumerate((60, 64, 67, 72, 76)): add(piano(m, 4.0), END + 0.15 + k * 0.28, 0.2, 0.3 + 0.08 * k)

def reverb(x, secs=2.6, wet=0.34, seed=0):
    n = int(SR * secs); ir = np.random.default_rng(seed).normal(0, 1, n) * np.exp(-np.linspace(0, 6, n)); ir /= np.sqrt((ir ** 2).sum())
    nfft = 1 << int(np.ceil(np.log2(len(x) + n))); y = np.fft.irfft(np.fft.rfft(x, nfft) * np.fft.rfft(ir, nfft), nfft)[:len(x)]
    return (1 - wet) * x + wet * y
L, R = reverb(L, seed=1), reverb(R, seed=2)
fade = np.ones(N); fo = int(2.5 * SR); fade[-fo:] = np.linspace(1, 0, fo) ** 1.4; fi = int(1.0 * SR); fade[:fi] = np.linspace(0, 1, fi)
mix = np.stack([L, R], 1) * fade[:, None]
mix = np.tanh(mix / np.percentile(np.abs(mix), 99.9) * 0.85) * 0.88
with wave.open(OUTPATH, 'wb') as w:
    w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes((mix * 32767).astype('<i2').tobytes())
print('musik insaf ok')
