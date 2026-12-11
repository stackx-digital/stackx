"""Gabungkan semua skrip ElevenLabs (prompts/voiceover-*.md) ke dalam satu fail: prompts/semua-skrip-elevenlabs.md
Guna: python3 scripts/gabung_skrip_vo.py"""
import os, re
P = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), 'prompts')
order = [
 ('voiceover-fidyah-elevenlabs.md', 'Video Vox "Bayar Fidyah Online" (40 saat), video asal'),
 ('voiceover-siri1-warga-emas.md', 'Siri 1: Warga emas uzur, chat story (41.7 saat)'),
 ('voiceover-siri5-si-mati.md', 'Siri 5: Bagi pihak si mati (57 saat)'),
 ('voiceover-khas-lewat-qada-tua.md', 'Video khas: "Tak pernah terlambat", lewat qada\' sejak muda (56 saat)'),
 ('voiceover-mitos-qada.md', 'Mitos: "Dah qada\', takkan kena fidyah?" (45 saat)'),
 ('voiceover-semak-ramadan.md', 'Semak sebelum Ramadan (28.5 saat, versi pantas)'),
 ('voiceover-ibu-bapa-uzur.md', 'Ad set 2: anak jaga ibu bapa uzur, 6 video (video 6 ialah chat warga emas)'),
]
out = ['# Semua skrip ElevenLabs: kempen Bayar Fidyah Online', '',
       'Satu fail untuk semua skrip suara. Setiap bahagian ada teks untuk **Eleven v3** (tag nada) dan **Multilingual v2** (jeda tepat `<break>`), serta jadual masa mengikut babak video.',
       '', '## Tetapan umum', '',
       '- **Suara:** Malique (atau suara lain yang mesra dan jelas). **Nada:** tenang, mesra, bukan nada iklan yang menjerit.',
       '- **Tetapan:** Stability 45–55% (v3: "Natural"), Similarity 75%, Style 0–15%, Speed 0.95–1.0, Speaker boost hidup, MP3 44.1 kHz.',
       '- **Sebutan:** "qada\'" ditulis "qadak"; nombor ditulis penuh; "bayarfidyahonline.com" ditulis "bayar fidyah online dot com".',
       '- Jika `[pause]` dibaca kuat atau tidak berkesan dalam v3, buang tag itu. Titik tiga dan baris baru sudah memberi jeda.',
       '- Selepas jana, hantar fail MP3 supaya masa video diselaraskan dengan audio. Muzik diperlahankan sendiri setiap kali suara berbunyi.',
       '', '## Isi kandungan', '']
for i, (f, title) in enumerate(order, 1): out.append(f'{i}. [{title}](#bahagian-{i})')
out += ['', '**Video yang belum ada skrip suara dalam fail:** Siri 3 (ibu hamil dan menyusu), Siri 4 (lewat qada\'), Sembang kawan, Perjalanan RM4, Kisah Aisyah, Syria Care.', '', '---', '']
for i, (f, title) in enumerate(order, 1):
    body = open(os.path.join(P, f), encoding='utf-8').read().strip().split('\n')
    if body and body[0].startswith('# '): body = body[1:]
    body = ['#' + l if re.match(r'^#{1,5} ', l) else l for l in body]
    out += [f'<a id="bahagian-{i}"></a>', '', f'## Bahagian {i}: {title}', ''] + body + ['', '---', '']
open(os.path.join(P, 'semua-skrip-elevenlabs.md'), 'w', encoding='utf-8').write('\n'.join(out))
print('siap')
