# Parametrised acoustic bed: python3 musik_akustik.py out.wav DUR cut1,cut2,.. SPARK_TIME [BPM]
# cheerful acoustic style (plucked guitar, marimba, shaker, warm pad), all synthesised.
# Plucked-guitar arpeggios, marimba accents, soft shaker, warm pad and round bass, all synthesised (no samples, no copyright).
# Cuts: 4.2 (journey), 24.2 (photo reports), 31.0 (CTA); sparkle when the report appears (step 4).
import os
LIB = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))   # video-library/
OUT = os.path.join(LIB, 'output') + '/'
os.makedirs(OUT, exist_ok=True)
import numpy as np, wave, sys

OUTPATH = sys.argv[1]
SR, DUR = 44100, float(sys.argv[2])
N = int(SR * DUR)
rng = np.random.default_rng(8)
L = np.zeros(N); R = np.zeros(N)
CUTS = [float(x) for x in sys.argv[3].split(',')]
RM84 = float(sys.argv[4])

def hz(m): return 440 * 2 ** ((m - 69) / 12)
def add(x, st, gain=1.0, pan=0.5):
    i0 = int(st * SR)
    if i0 >= N or i0 < 0: return
    x = x[:N - i0]
    L[i0:i0 + len(x)] += x * gain * (1 - pan) * 1.4
    R[i0:i0 + len(x)] += x * gain * pan * 1.4

def pluck(m, dur=1.4):
    """soft nylon-guitar pluck: harmonics that fade faster the higher they are, tiny pitch drop at the attack"""
    n = int(dur * SR); t = np.arange(n) / SR; f = hz(m)
    f_t = f * (1 + 0.004 * np.exp(-t * 40))
    ph = 2 * np.pi * np.cumsum(f_t) / SR
    x = sum(np.sin(ph * k) / k ** 1.25 * np.exp(-t * (2.6 + 1.8 * k)) for k in range(1, 9))
    x += rng.normal(0, 1, n) * np.exp(-t * 90) * 0.05              # pick noise
    return x * np.minimum(1, t / 0.002)

def marimba(m, dur=0.9):
    n = int(dur * SR); t = np.arange(n) / SR; f = hz(m)
    x = np.sin(2 * np.pi * f * t) * np.exp(-t * 7) + 0.45 * np.sin(2 * np.pi * f * 4.0 * t) * np.exp(-t * 18) + 0.15 * np.sin(2 * np.pi * f * 9.2 * t) * np.exp(-t * 40)
    return x * np.minimum(1, t / 0.001)

def bell(m, dur=2.2):
    n = int(dur * SR); t = np.arange(n) / SR; f = hz(m)
    x = sum(np.sin(2 * np.pi * f * r * t) * a * np.exp(-t * d) for r, a, d in ((1, 1, 2.2), (2.76, 0.4, 3.5), (5.4, 0.18, 6.0)))
    return x * np.minimum(1, t / 0.002)

def pad(notes, dur, gain=0.03):
    n = int(dur * SR); t = np.arange(n) / SR; x = np.zeros(n)
    for m in notes:
        for det in (-0.07, 0.0, 0.07):
            x += np.sin(2 * np.pi * hz(m) * 2 ** (det / 12) * t + rng.uniform(0, 6)) + 0.3 * np.sin(2 * np.pi * hz(m) * 2 * t)
    env = np.minimum(1, t / 0.9) * np.minimum(1, (dur - t) / 0.9)
    return x * env * gain / len(notes)

def bass(m, dur=0.55):
    n = int(dur * SR); t = np.arange(n) / SR
    return np.sin(2 * np.pi * hz(m) * t) * np.exp(-t * 4.0) * np.minimum(1, t / 0.006) + 0.25 * np.sin(2 * np.pi * hz(m) * 2 * t) * np.exp(-t * 8)

def shaker(d=0.07):
    n = int(d * SR); x = np.diff(rng.normal(0, 1, n + 1))
    return x * np.exp(-np.arange(n) / SR * 55)

def kick():
    n = int(0.3 * SR); t = np.arange(n) / SR
    f = 52 + 70 * np.exp(-t * 30)
    return np.sin(2 * np.pi * np.cumsum(f) / SR) * np.exp(-t * 11) * 0.8

def rim():
    n = int(0.08 * SR); t = np.arange(n) / SR
    return (np.sin(2 * np.pi * 1700 * t) * 0.5 + rng.normal(0, 1, n) * 0.3) * np.exp(-t * 60)

BPM = float(sys.argv[5]) if len(sys.argv) > 5 else 100; BEAT = 60 / BPM; BAR = BEAT * 4          # 2.4 s per bar
# C - G - Am - F, a bright and friendly loop
prog = [(48, (60, 64, 67, 72)), (43, (59, 62, 67, 74)), (45, (57, 60, 64, 69)), (41, (57, 60, 65, 69))]
MEL = [[76, 74, 72, 74], [74, 71, 67, 71], [72, 69, 72, 76], [77, 76, 72, 69]]    # marimba tune per bar
def bar_info(t): return prog[int(t // BAR) % 4], int(t // BAR) % 4

END = CUTS[2]
for b in range(int(DUR / BAR) + 1):
    st = b * BAR
    if st >= END: break
    (root, notes), bi = prog[b % 4], b % 4
    add(pad(notes, BAR + 0.5, 0.032 if st < CUTS[0] else 0.04), st, 1.0, 0.5)

# arpeggio on the plucked guitar: sparse in the hook, steady 8ths from the first cut
for i in range(int(END / (BEAT / 2))):
    st = i * BEAT / 2
    (root, notes), bi = bar_info(st)
    step = i % 8
    if st < CUTS[0] and step not in (0, 3, 5): continue
    seq = [notes[0], notes[1], notes[2], notes[3], notes[2], notes[1], notes[2], notes[1]]
    vel = 0.9 + 0.2 * (step == 0) - 0.12 * (step % 2)
    add(pluck(seq[step], 1.3), st, 0.17 * vel, 0.35 + 0.3 * (step % 3) / 2)

# bass on beats 1 and 3 from the first cut
for b in range(int(CUTS[0] / BEAT), int(END / BEAT)):
    st = b * BEAT
    if b % 2 == 0: add(bass(bar_info(st)[0][0]), st, 0.34)

# light percussion: shaker on offbeats from the first cut; kick + rim click join in the calculator section
for b in range(int(CUTS[0] / BEAT), int(END / BEAT)):
    st = b * BEAT
    add(shaker(), st + BEAT / 2, 0.14 if st < CUTS[1] else 0.19, 0.62)
    if st >= CUTS[0] + 8:
        add(shaker(0.04), st, 0.07, 0.38)
    if st >= CUTS[1]:
        add(kick(), st, 0.42)
        if b % 2: add(rim(), st, 0.22, 0.55)

# marimba tune, one note per beat, from the calculator section (lifts the energy), also a hint under question 2 and 3
for b in range(int(CUTS[0] / BEAT), int(END / BEAT)):
    st = b * BEAT
    (_, _), bi = bar_info(st)
    if st >= CUTS[1] or (st >= 10.0 and b % 2 == 0):
        add(marimba(MEL[bi][b % 4] + 0, 0.9), st + BEAT * 0.5 * (b % 2 == 1) * 0, 0.12 if st < CUTS[1] else 0.16, 0.7)

# soft chimes at every cut, a sparkle on RM84, and a bright ending
for c in CUTS:
    for k, m in enumerate((84, 88, 91)):
        add(bell(m, 2.0), c + k * 0.07, 0.06, 0.5 + 0.1 * k - 0.1)
for k, m in enumerate((84, 88, 91, 96)):
    add(bell(m, 1.8), RM84 + k * 0.09, 0.07, 0.4 + 0.07 * k)
add(pad((60, 64, 67, 72), DUR - END + 0.5, 0.055), END)
for k, m in enumerate((60, 64, 67, 72, 76, 79)):
    add(pluck(m, 2.2), END + k * 0.11, 0.2, 0.3 + 0.08 * k)
add(bass(48, 1.4), END, 0.34)

def reverb(x, secs=1.5, wet=0.2, seed=0):
    n = int(SR * secs)
    ir = np.random.default_rng(seed).normal(0, 1, n) * np.exp(-np.linspace(0, 7, n)); ir /= np.sqrt((ir ** 2).sum())
    nfft = 1 << int(np.ceil(np.log2(len(x) + n)))
    y = np.fft.irfft(np.fft.rfft(x, nfft) * np.fft.rfft(ir, nfft), nfft)[:len(x)]
    return (1 - wet) * x + wet * y
L, R = reverb(L, seed=1), reverb(R, seed=2)

fade = np.ones(N); fo = int(2.0 * SR); fade[-fo:] = np.linspace(1, 0, fo) ** 1.4
fi = int(0.3 * SR); fade[:fi] = np.linspace(0, 1, fi)
mix = np.stack([L, R], 1) * fade[:, None]
mix = np.tanh(mix / np.percentile(np.abs(mix), 99.9) * 0.85) * 0.88
with wave.open(OUTPATH, 'wb') as w:
    w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR)
    w.writeframes((mix * 32767).astype('<i2').tobytes())
print('music2 ok')
