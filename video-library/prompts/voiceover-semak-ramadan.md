# Voiceover: "Semak sebelum Ramadan" (40 saat) untuk ElevenLabs

Selari dengan `scripts/fidyah_semak_ramadan.py` (versi 2: senarai semak + simulasi kalkulator di laman web + CTA).
Sekitar 85 perkataan: rentak sederhana, nada mesra dan membimbing, seperti kawan yang menolong menyemak senarai.

## Nada

- **Watak:** pemandu yang tenang dan jelas, seperti kawan yang menolong anda menyemak sesuatu sebelum Ramadan. Bukan menakutkan, bukan menjerit.
- **Emosi:** ingin tahu pada hook, jelas dan membantu pada tiga soalan, ringan dan memudahkan pada simulasi, hangat dan mengajak pada penutup.
- **Suara:** Malique (seperti video lain) atau suara lelaki / perempuan yang mesra.

## Skrip mengikut babak

| Masa | Babak di skrin | Bacaan |
|---|---|---|
| 0.0 – 4.2 | Hook, bulan sabit | Ramadan dah nak dekat... Hutang puasa dah disemak? |
| 4.5 – 10.7 | Soalan 1 | Pertama. Ada puasa yang belum diganti? Qadak dahulu, sebelum Ramadan tiba. |
| 10.7 – 16.9 | Soalan 2 | Kedua. Qadak tertangguh, melepasi Ramadan lepas? Fidyah berganda, ikut bilangan tahun. |
| 16.9 – 24.6 | Soalan 3 | Ketiga. Ada keluarga yang uzur, atau yang telah tiada? Fidyah boleh dibayar, bagi pihak mereka. |
| 24.6 – 34.0 | Simulasi kalkulator | Nak tahu jumlahnya? Buka laman web. Pilih kategori... lewat qadak puasa. Masukkan hari yang ditinggalkan... tujuh hari. Tambah gandaan... tiga tahun. Jumlahnya... lapan puluh empat ringgit. |
| 34.0 – 40.0 | CTA | Jangan tangguh. Puasa, hutang kita dengan Allah. Bayar fidyah online dot com. |

## Teks untuk ditampal: Eleven v3 (tag nada + jeda yang v3 faham)

```
[curious] Ramadan dah nak dekat... Hutang puasa dah disemak?
[pause]
[clear] Pertama. Ada puasa yang belum diganti?
Qadak dahulu... sebelum Ramadan tiba.
[pause]
Kedua. Qadak tertangguh, melepasi Ramadan lepas?
Fidyah berganda... ikut bilangan tahun.
[pause]
Ketiga. Ada keluarga yang uzur... atau yang telah tiada?
Fidyah boleh dibayar... bagi pihak mereka.
[long pause]
[friendly] Nak tahu jumlahnya? Buka laman web.
Pilih kategori... lewat qadak puasa.
Masukkan hari yang ditinggalkan... tujuh hari.
Tambah gandaan... tiga tahun.
[emphasis] Jumlahnya... lapan puluh empat ringgit.
[pause]
[warm] Jangan tangguh... Puasa, hutang kita dengan Allah.
Bayar fidyah online dot com.
```

Jika `[pause]` / `[long pause]` dibaca kuat atau tidak berkesan, buang tag itu; titik tiga dan baris baru sudah memberi jeda.

## Teks untuk ditampal: Multilingual v2 (jeda tepat)

```
Ramadan dah nak dekat... <break time="0.4s" /> Hutang puasa dah disemak? <break time="0.8s" />
Pertama. <break time="0.3s" /> Ada puasa yang belum diganti? <break time="0.4s" /> Qadak dahulu, sebelum Ramadan tiba. <break time="1.0s" />
Kedua. <break time="0.3s" /> Qadak tertangguh, melepasi Ramadan lepas? <break time="0.4s" /> Fidyah berganda, ikut bilangan tahun. <break time="1.0s" />
Ketiga. <break time="0.3s" /> Ada keluarga yang uzur, atau yang telah tiada? <break time="0.4s" /> Fidyah boleh dibayar, bagi pihak mereka. <break time="1.2s" />
Nak tahu jumlahnya? <break time="0.3s" /> Buka laman web. <break time="0.5s" />
Pilih kategori... <break time="0.2s" /> lewat qadak puasa. <break time="0.5s" />
Masukkan hari yang ditinggalkan... <break time="0.2s" /> tujuh hari. <break time="0.5s" />
Tambah gandaan... <break time="0.2s" /> tiga tahun. <break time="0.5s" />
Jumlahnya... <break time="0.3s" /> lapan puluh empat ringgit. <break time="0.9s" />
Jangan tangguh. <break time="0.3s" /> Puasa, hutang kita dengan Allah. <break time="0.4s" />
Bayar fidyah online dot com.
```

## Tetapan

| Tetapan | Nilai |
|---|---|
| Stability | 45 – 55% (v3: "Natural") |
| Similarity | 75% |
| Style exaggeration | 0 – 15% |
| Speed | 0.95 – 1.0 |
| Speaker boost | Hidup |

Sasaran panjang audio: 38 hingga 44 saat. Jika lebih panjang, saya akan sesuaikan masa video mengikut audio.

## Tip sebutan
- **qada'** → "qadak".
- **RM84** → "lapan puluh empat ringgit".
- **bayarfidyahonline.com** → "bayar fidyah online dot com".
- Jika sebutan "fidyah" tersasar, cuba ejaan "fid-yah" dalam teks bacaan sahaja.
