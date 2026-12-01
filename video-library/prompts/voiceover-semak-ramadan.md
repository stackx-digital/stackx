# Voiceover: "Semak sebelum Ramadan" (28.5 saat, versi pantas) untuk ElevenLabs

Selari dengan `scripts/fidyah_semak_ramadan.py` (senarai semak + simulasi kalkulator di laman web + CTA).
Sekitar 64 perkataan: rentak pantas tetapi jelas (kira-kira 2.3 perkataan sesaat).

## Nada

- **Watak:** pemandu yang tenang dan jelas, seperti kawan yang menolong menyemak senarai sebelum Ramadan. Bukan menakutkan, bukan menjerit.
- **Emosi:** ingin tahu pada hook, jelas dan bertenaga pada tiga soalan, ringan pada simulasi, hangat pada penutup.
- **Suara:** Malique (seperti video lain) atau suara lelaki / perempuan yang mesra.

## Skrip mengikut babak

| Masa | Babak di skrin | Bacaan |
|---|---|---|
| 0.0 – 3.0 | Hook, bulan sabit | Ramadan dah nak dekat... Hutang puasa dah disemak? |
| 3.3 – 7.3 | Soalan 1 | Ada puasa belum diganti? Qadak dahulu, sebelum Ramadan. |
| 7.4 – 11.4 | Soalan 2 | Qadak lewat melepasi Ramadan lepas? Fidyah berganda, ikut tahun. |
| 11.5 – 16.0 | Soalan 3 | Ada keluarga uzur, atau yang telah tiada? Fidyah boleh dibayar, bagi pihak mereka. |
| 16.0 – 23.2 | Simulasi kalkulator | Nak tahu jumlahnya? Pilih kategori, lewat qadak. Tujuh hari. Tiga tahun. Lapan puluh empat ringgit. |
| 23.2 – 28.5 | CTA | Jangan tangguh. Puasa, hutang kita dengan Allah. Bayar fidyah online dot com. |

## Teks untuk ditampal: Eleven v3 (tag nada + jeda yang v3 faham)

```
[curious] Ramadan dah nak dekat... Hutang puasa dah disemak?
[clear] Ada puasa belum diganti? Qadak dahulu... sebelum Ramadan.
Qadak lewat melepasi Ramadan lepas? Fidyah berganda... ikut tahun.
Ada keluarga uzur... atau yang telah tiada? Fidyah boleh dibayar... bagi pihak mereka.
[pause]
[friendly] Nak tahu jumlahnya? Pilih kategori... lewat qadak.
Tujuh hari. Tiga tahun. [emphasis] Lapan puluh empat ringgit.
[pause]
[warm] Jangan tangguh... Puasa, hutang kita dengan Allah.
Bayar fidyah online dot com.
```

Jika `[pause]` dibaca kuat atau tidak berkesan, buang tag itu; titik tiga dan baris baru sudah memberi jeda.

## Teks untuk ditampal: Multilingual v2 (jeda tepat)

```
Ramadan dah nak dekat... <break time="0.3s" /> Hutang puasa dah disemak? <break time="0.4s" />
Ada puasa belum diganti? <break time="0.2s" /> Qadak dahulu, sebelum Ramadan. <break time="0.4s" />
Qadak lewat melepasi Ramadan lepas? <break time="0.2s" /> Fidyah berganda, ikut tahun. <break time="0.4s" />
Ada keluarga uzur, atau yang telah tiada? <break time="0.2s" /> Fidyah boleh dibayar, bagi pihak mereka. <break time="0.7s" />
Nak tahu jumlahnya? <break time="0.2s" /> Pilih kategori, lewat qadak. <break time="0.3s" />
Tujuh hari. <break time="0.2s" /> Tiga tahun. <break time="0.3s" /> Lapan puluh empat ringgit. <break time="0.6s" />
Jangan tangguh. <break time="0.3s" /> Puasa, hutang kita dengan Allah. <break time="0.3s" />
Bayar fidyah online dot com.
```

## Tetapan

| Tetapan | Nilai |
|---|---|
| Stability | 45 – 55% (v3: "Natural") |
| Similarity | 75% |
| Style exaggeration | 0 – 15% |
| Speed | 1.0 – 1.05 (lebih pantas sedikit daripada video lain) |
| Speaker boost | Hidup |

Sasaran panjang audio: 26 hingga 30 saat. Jika lebih panjang, saya akan sesuaikan masa video mengikut audio.

## Tip sebutan
- **qada'** → "qadak".
- **RM84** → "lapan puluh empat ringgit".
- **bayarfidyahonline.com** → "bayar fidyah online dot com".
- Jika sebutan "fidyah" tersasar, cuba ejaan "fid-yah" dalam teks bacaan sahaja.
