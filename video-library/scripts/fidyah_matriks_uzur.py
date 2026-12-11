"""Creative-testing matrix, ad set 2 (anak yang menjaga ibu bapa uzur): 1 ad set, 1 persona, 1 angle, 6 ads
(3 awareness stages x 2 hooks), laid out like a social carousel slide. Thumbnails are real hook frames from our videos.
Usage: python3 fidyah_matriks_uzur.py   -> video-library/output/matriks_kempen_uzur.png"""
import os, math
from PIL import Image, ImageDraw, ImageFont, ImageFilter
LIB = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(LIB, 'output') + '/'
FD = os.path.join(LIB, 'fonts', 'pjs', 'PlusJakartaSans-2.7.1', 'ttf') + '/'
MONO = '/usr/share/fonts/truetype/dejavu/DejaVuSansMono-Bold.ttf'
SS = 2
W, H = 1400, 2440
def F(w, s): return ImageFont.truetype(FD + f'PlusJakartaSans-{w}.ttf', int(s * SS))
def M(s): return ImageFont.truetype(MONO, int(s * SS))
INK, GREY, BLUE = (14, 14, 20), (110, 112, 124), (6, 107, 227)
RED, GOLD, GREEN = (160, 40, 60), (196, 150, 40), (46, 150, 90)

img = Image.new('RGB', (W * SS, H * SS), (246, 247, 250)); d = ImageDraw.Draw(img)
for x in range(0, W, 44): d.line((x * SS, 0, x * SS, H * SS), fill=(238, 239, 243), width=SS)
for y in range(0, H, 44): d.line((0, y * SS, W * SS, y * SS), fill=(238, 239, 243), width=SS)

def S(v): return int(v * SS)
def shadowed(box, r, fill=(255, 255, 255), blur=18, off=10, alpha=40):
    global img, d
    x0, y0, x1, y1 = box
    sh = Image.new('RGBA', img.size, (0, 0, 0, 0))
    ImageDraw.Draw(sh).rounded_rectangle((S(x0), S(y0 + off), S(x1), S(y1 + off)), S(r), fill=(30, 40, 70, alpha))
    sh = sh.filter(ImageFilter.GaussianBlur(S(blur)))
    img = Image.alpha_composite(img.convert('RGBA'), sh).convert('RGB'); d = ImageDraw.Draw(img)
    d.rounded_rectangle((S(x0), S(y0), S(x1), S(y1)), S(r), fill=fill)

def text(x, y, s, f, fill=INK, anchor='la', spacing=0):
    if spacing:
        w = sum(f.getlength(c) for c in s) + spacing * SS * (len(s) - 1)
        cx = x * SS - (w / 2 if anchor[0] == 'm' else 0)
        for c in s:
            d.text((cx, y * SS), c, font=f, fill=fill, anchor='l' + anchor[1]); cx += f.getlength(c) + spacing * SS
    else: d.text((S(x), S(y)), s, font=f, fill=fill, anchor=anchor)

def wrap(s, f, maxw):
    out, cur = [], ''
    for w_ in s.split():
        t = (cur + ' ' + w_).strip()
        if f.getlength(t) / SS <= maxw: cur = t
        else: out.append(cur); cur = w_
    return out + [cur]

def dashed_rrect(box, r, dash=9, gap=8, width=3, color=INK):
    x0, y0, x1, y1 = box; pts = []
    def arc(cx, cy, a0):
        for k in range(0, 13): a = math.radians(a0 + k * 7.5); pts.append((cx + r * math.cos(a), cy + r * math.sin(a)))
    pts.append((x0 + r, y0)); pts.append((x1 - r, y0)); arc(x1 - r, y0 + r, -90)
    pts.append((x1, y1 - r)); arc(x1 - r, y1 - r, 0)
    pts.append((x0 + r, y1)); arc(x0 + r, y1 - r, 90)
    pts.append((x0, y0 + r)); arc(x0 + r, y0 + r, 180)
    pts.append(pts[0])
    pen, acc = True, 0.0
    for (ax, ay), (bx, by) in zip(pts, pts[1:]):
        L = math.hypot(bx - ax, by - ay); pos = 0
        while pos < L:
            seg = min((dash if pen else gap) - acc, L - pos)
            if pen: d.line((S(ax + (bx - ax) * pos / L), S(ay + (by - ay) * pos / L), S(ax + (bx - ax) * (pos + seg) / L), S(ay + (by - ay) * (pos + seg) / L)), fill=color, width=S(width))
            pos += seg; acc += seg
            if acc >= (dash if pen else gap) - 1e-6: pen = not pen; acc = 0.0

# ---------- title ----------
text(W / 2, 60, 'Ad set 2: ibu bapa uzur', F('ExtraBold', 78), INK, 'ma')
text(W / 2, 160, '6 iklan, 1 persona, 1 angle', F('ExtraBoldItalic', 78), BLUE, 'ma')
shadowed((50, 330, W - 50, H - 50), 44)

# ---------- pills + persona / angle ----------
x = 100
for lab in ('1 ad set', '1 persona', '1 angle'):
    f = F('ExtraBold', 36); w = f.getlength(lab) / SS + 64
    shadowed((x, 380, x + w, 450), 35, blur=10, off=6, alpha=45); text(x + w / 2, 415, lab, f, INK, 'mm'); x += w + 36
f = F('Medium', 27)
text(100, 490, 'Persona: ', F('ExtraBold', 27), INK); text(100 + F('ExtraBold', 27).getlength('Persona: ') / SS, 490, 'anak 28–50 tahun yang menjaga ibu bapa warga emas / uzur', f, GREY)
text(100, 534, 'Angle: ', F('ExtraBold', 27), INK); text(100 + F('ExtraBold', 27).getlength('Angle: ') / SS, 534, 'bayarkan fidyah untuk mak / ayah: mudah, tanda kasih', f, GREY)

# ---------- columns ----------
CW, GAPX, X0 = 360, 32, 200
cols = [('Problem', RED, 'tahu mak/ayah tak mampu puasa'), ('Solution', GOLD, 'tahu ada fidyah, belum pasti'), ('Product', GREEN, 'kenal platform, belum bayar')]
for i, (name, col, sub) in enumerate(cols):
    cx = X0 + i * (CW + GAPX) + CW / 2
    text(cx, 600, name, F('ExtraBoldItalic', 62), INK, 'ma')
    text(cx, 690, 'AWARE', M(24), (70, 72, 82), 'ma', spacing=5)
    text(cx, 726, sub, F('Medium', 22), GREY, 'ma')
    for k in range(15): d.ellipse((S(cx - 100 + k * 14.2 - 3.5), S(776 - 3.5), S(cx - 100 + k * 14.2 + 3.5), S(776 + 3.5)), fill=col)

# ---------- cards ----------
ADS = [  # (ad no, col, row, thumb file, hook, asset)
    (1, 0, 0, 'uzur1_916_2.5.jpg', 'Mak tak larat puasa lagi. Apa yang kita boleh buat?', 'VIDEO · APA KITA BOLEH BUAT'),
    (2, 1, 0, 'uzur3_916_3.5.jpg', "Mak uzur, tak boleh puasa. Qada' atau fidyah?", "VIDEO · QADA' ATAU FIDYAH"),
    (3, 2, 0, 'uzur5_916_2.0.jpg', 'RM120 untuk satu Ramadan mak. Kira sendiri.', 'VIDEO · KIRA SENDIRI'),
    (4, 0, 1, 's1_916_1.8.jpg', 'Ayah dah 80, tak boleh puasa lagi.', 'VIDEO · CHAT KELUARGA'),
    (5, 1, 1, 'uzur4_916_2.5.jpg', '3 perkara tentang fidyah warga emas yang ramai tak tahu.', 'VIDEO · TIGA PERKARA'),
    (6, 2, 1, 'uzur6_916_5.0.jpg', 'Aisyah bayarkan fidyah untuk mak. Tahun ni, mak tak larat puasa.', 'VIDEO · KOMIK AISYAH & MAK')]
CH, ROWY = 540, [820, 1400]
for r, y0 in enumerate(ROWY):
    text(110, y0 + 230, 'HOOK', M(34), INK, 'la'); text(110, y0 + 272, str(r + 1), M(34), INK, 'la')
for no, c, r, fn, hook, asset in ADS:
    x0 = X0 + c * (CW + GAPX); y0 = ROWY[r]
    dashed_rrect((x0, y0, x0 + CW, y0 + CH), 26)
    th = Image.open(OUT + fn).convert('RGB').crop((0, 260, 1080, 1260)).resize((S(CW - 32), S((CW - 32) * 1000 / 1080)), Image.LANCZOS)
    m = Image.new('L', th.size, 0); ImageDraw.Draw(m).rounded_rectangle((0, 0, th.width - 1, th.height - 1), S(18), fill=255)
    img.paste(th, (S(x0 + 16), S(y0 + 16)), m)
    tcx, tcy = x0 + CW - 16 - 40, y0 + 16 + (CW - 32) * 1000 / 1080 - 40            # small play badge in the corner, never over the hook text
    d.ellipse((S(tcx - 24), S(tcy - 24), S(tcx + 24), S(tcy + 24)), fill=(255, 255, 255), outline=(220, 224, 234), width=S(2))
    d.polygon([(S(tcx - 7), S(tcy - 11)), (S(tcx - 7), S(tcy + 11)), (S(tcx + 12), S(tcy))], fill=INK)
    ty = y0 + 16 + (CW - 32) * 1000 / 1080 + 18
    text(x0 + 22, ty, f'Ad {no}', F('ExtraBold', 42), INK)
    for j, ln in enumerate(wrap(hook, F('Bold', 24), CW - 44)): text(x0 + 22, ty + 56 + j * 32, ln, F('Bold', 24), (40, 42, 52))
    text(x0 + 22, y0 + CH - 34, asset, M(15), GREY, 'la')

# ---------- footer: how to read the results ----------
fy = 2000
text(100, fy, 'Cara baca keputusan (hari 5–7)', F('ExtraBold', 36), INK)
items = [('Hook rate', 'tonton 3 saat ÷ paparan: hook mana yang berhenti jari?'), ('Hold rate', 'tonton lebih 15 saat ÷ tonton 3 saat: cerita menahan?'),
         ('CTR pautan', 'klik ke laman ÷ paparan: mesej menarik minat?'), ('Kos / bayaran', 'ukuran akhir: iklan mana yang benar-benar dibayar?')]
for i, (a, b) in enumerate(items):
    yy = fy + 64 + i * 56
    d.ellipse((S(104), S(yy + 12), S(120), S(yy + 28)), fill=BLUE)
    text(138, yy, a, F('ExtraBold', 27), INK); text(138 + F('ExtraBold', 27).getlength(a) / SS + 14, yy + 2, b, F('Medium', 24), GREY)
text(100, fy + 300, 'Pemenang? Tulis 3 hook baharu pada tahap yang sama, dan kekalkan 1 ad set.', F('Bold', 26), BLUE)
text(W / 2, H - 110, 'Bayar Fidyah Online · www.bayarfidyahonline.com', F('SemiBold', 24), GREY, 'ma')

out = img.resize((W, H), Image.LANCZOS)
out.save(OUT + 'matriks_kempen_uzur.png'); print('ok', out.size)
