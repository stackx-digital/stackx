"""Ambil tangkapan skrin kalkulator sebenar bayarfidyahonline.com untuk kategori 'Warga emas / uzur' (30 hari x RM4 = RM120).
Hasil: assets/fid/ui_uzur/u00.jpg ... + tap.json (kedudukan ketikan dalam piksel 1170x2532).
Perlu: pip install playwright, Chromium dan domain bayarfidyahonline.com dibenarkan dalam tetapan rangkaian."""
import os, glob, subprocess, base64, hashlib, json
from playwright.sync_api import sync_playwright
from PIL import Image
LIB = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
UI = os.path.join(LIB, 'assets', 'fid', 'ui_uzur'); os.makedirs(UI, exist_ok=True)
EXE = next(iter(glob.glob('/opt/pw-browsers/chromium*/chrome-linux/chrome') + ['/opt/pw-browsers/chromium']))
args = []
CA = '/root/.ccr/agent-proxy-ca.crt'
if os.path.exists(CA):
    der = subprocess.run(f"openssl x509 -in {CA} -pubkey -noout | openssl pkey -pubin -outform der", shell=True, capture_output=True).stdout
    args.append('--ignore-certificate-errors-spki-list=' + base64.b64encode(hashlib.sha256(der).digest()).decode())
taps, frames = {}, []
with sync_playwright() as p:
    b = p.chromium.launch(executable_path=EXE if os.path.exists(EXE) else None, args=args)
    pg = b.new_page(viewport={'width': 390, 'height': 844}, device_scale_factor=3, is_mobile=True, has_touch=True)
    pg.goto('https://www.bayarfidyahonline.com/', wait_until='networkidle', timeout=60000)
    pg.add_style_tag(content='a[href*="wa.me"], a[href*="whatsapp"], [class*="fixed"]:not(header):not(header *){display:none !important}')
    n = 0
    def snap(tag=''):
        global n
        pg.wait_for_timeout(1400)               # the total counts up with an animation: wait until it settles
        path = os.path.join(UI, f'u{n:02d}.png'); pg.screenshot(path=path)
        Image.open(path).convert('RGB').save(path[:-4] + '.jpg', quality=90); os.remove(path)
        frames.append(tag); n += 1
    def center(loc):
        bb = loc.bounding_box(); return [round((bb['x'] + bb['width'] / 2) * 3), round((bb['y'] + bb['height'] / 2) * 3)]
    snap('hero')
    pg.get_by_text('Kalkulator Fidyah', exact=True).first.scroll_into_view_if_needed()
    pg.evaluate("window.scrollBy(0, -40)"); pg.wait_for_timeout(600)
    snap('calc_1')                                                   # default: Warga emas / uzur, 1 hari = RM4
    taps['category'] = center(pg.locator('select').first)
    plus = pg.get_by_label('Tambah Bilangan hari ditinggalkan')
    taps['plus'] = center(plus)
    count = 1
    for target in (5, 10, 15, 20, 25, 30):
        while count < target: plus.click(); count += 1
        snap(f'days_{target}')
        if 'plus_visible' not in taps: taps['plus_visible'] = center(plus)          # where the + button really is on screen once scrolled into view
    pg.evaluate("window.scrollBy(0, 330)"); pg.wait_for_timeout(500)
    btn = pg.get_by_role('button', name='Bayar RM')
    taps['pay'] = center(btn.first)
    snap('pay')
    b.close()
json.dump({'taps': taps, 'frames': frames}, open(os.path.join(UI, 'tap.json'), 'w'))
print('siap:', n, frames, taps)
