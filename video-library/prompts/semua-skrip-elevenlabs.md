# Semua skrip ElevenLabs: kempen Bayar Fidyah Online

Satu fail untuk semua skrip suara. Setiap bahagian ada teks untuk **Eleven v3** (tag nada) dan **Multilingual v2** (jeda tepat `<break>`), serta jadual masa mengikut babak video.

## Tetapan umum

- **Suara:** Malique (atau suara lain yang mesra dan jelas). **Nada:** tenang, mesra, bukan nada iklan yang menjerit.
- **Tetapan:** Stability 45–55% (v3: "Natural"), Similarity 75%, Style 0–15%, Speed 0.95–1.0, Speaker boost hidup, MP3 44.1 kHz.
- **Sebutan:** "qada'" ditulis "qadak"; nombor ditulis penuh; "bayarfidyahonline.com" ditulis "bayar fidyah online dot com".
- Jika `[pause]` dibaca kuat atau tidak berkesan dalam v3, buang tag itu. Titik tiga dan baris baru sudah memberi jeda.
- Selepas jana, hantar fail MP3 supaya masa video diselaraskan dengan audio. Muzik diperlahankan sendiri setiap kali suara berbunyi.

## Isi kandungan

1. [Video Vox "Bayar Fidyah Online" (40 saat), video asal](#bahagian-1)
2. [Siri 1: Warga emas uzur, chat story (41.7 saat)](#bahagian-2)
3. [Siri 5: Bagi pihak si mati (57 saat)](#bahagian-3)
4. [Video khas: "Tak pernah terlambat", lewat qada' sejak muda (56 saat)](#bahagian-4)
5. [Mitos: "Dah qada', takkan kena fidyah?" (45 saat)](#bahagian-5)
6. [Semak sebelum Ramadan (28.5 saat, versi pantas)](#bahagian-6)
7. [Ad set 2: anak jaga ibu bapa uzur, 6 video (video 6 ialah chat warga emas)](#bahagian-7)

**Video yang belum ada skrip suara dalam fail:** Siri 3 (ibu hamil dan menyusu), Siri 4 (lewat qada'), Sembang kawan, Perjalanan RM4, Kisah Aisyah, Syria Care.

---

<a id="bahagian-1"></a>

## Bahagian 1: Video Vox "Bayar Fidyah Online" (40 saat), video asal


Skrip ini selari dengan video `scripts/fidyah_vox_40s.py` (dan versi biru 40s, masa babak sama).
Sekitar 95 perkataan untuk 40 saat, iaitu kira-kira 2.4 perkataan sesaat: rentak tenang ala narator Vox.

### Nada

- **Watak:** narator penerangan yang tenang, jelas dan mesra, seperti kawan yang pandai menerangkan. Bukan iklan yang menjerit.
- **Emosi:** ingin tahu pada soalan pembuka, yakin dan jelas semasa menerangkan, hangat dan mengajak pada penutup.
- **Rentak:** sederhana; berhenti sejenak (0.3 hingga 0.6 saat) selepas setiap perkara penting.
- **Bahasa:** Bahasa Melayu baku, sebutan jelas. Angka disebut penuh (empat ringgit, lapan puluh empat ringgit).

### Skrip mengikut babak

| Masa | Babak di skrin | Bacaan | Nada |
|---|---|---|---|
| 0.0 – 2.3 | "Ada hutang puasa yang belum diganti?" | Ada hutang puasa... yang belum diganti? | Ingin tahu, perlahan |
| 2.3 – 4.5 | FIDYAH · Panduan ringkas | Mungkin, anda perlu bayar fidyah. | Tenang, yakin |
| 4.5 – 7.0 | Secupak beras = 700 gram | Secupak beras, bagi setiap hari puasa yang ditinggalkan. | Menerangkan |
| 7.0 – 13.7 | 01 Siapa perlu bayar (3 kad) | Siapa yang perlu bayar? Warga emas yang uzur... pesakit kronik... dan ibu hamil, yang bimbangkan keselamatan anaknya. | Jelas, satu per satu |
| 13.7 – 20.5 | 3 kad seterusnya | Begitu juga ibu menyusu... mereka yang melewatkan qada' hingga Ramadan berikutnya... dan waris, bagi pihak si mati. | Sama |
| 20.5 – 29.0 | 02 Cara kira + resit | Cara kiranya mudah. Hari, darab kadar, darab tahun. Tujuh hari, empat ringgit sehari, lewat tiga tahun... jumlahnya, lapan puluh empat ringgit. | Tenang, tekan pada jumlah |
| 29.0 – 33.5 | 03 Bayar online (kalkulator) | Bayar terus dari telefon. Kira, bayar, dan terima resit... dalam masa kurang tiga minit. | Ringkas, yakin |
| 33.5 – 37.0 | 04 Galeri agihan | Dan setiap sumbangan, sampai kepada yang memerlukan. | Hangat |
| 37.0 – 40.0 | Penutup + alamat laman | Tunaikan fidyah anda hari ini, di bayar fidyah online dot com. | Mengajak, mesra |

### Teks untuk ditampal: Eleven v3 (dengan tag nada)

Tag dalam kurungan siku ialah petunjuk nada untuk model Eleven v3; ia tidak dibaca. Titik tiga (...) memberi jeda.

```
[curious] Ada hutang puasa... yang belum diganti?
[calm] Mungkin, anda perlu bayar fidyah.
Secupak beras, bagi setiap hari puasa yang ditinggalkan.

[clear] Siapa yang perlu bayar? Warga emas yang uzur... pesakit kronik... dan ibu hamil, yang bimbangkan keselamatan anaknya.
Begitu juga ibu menyusu... mereka yang melewatkan qadak hingga Ramadan berikutnya... dan waris, bagi pihak si mati.

[calm] Cara kiranya mudah. Hari, darab kadar, darab tahun.
Tujuh hari, empat ringgit sehari, lewat tiga tahun... [emphasis] jumlahnya, lapan puluh empat ringgit.

[confident] Bayar terus dari telefon. Kira, bayar, dan terima resit... dalam masa kurang tiga minit.
[warm] Dan setiap sumbangan, sampai kepada yang memerlukan.
[warm] Tunaikan fidyah anda hari ini, di bayar fidyah online dot com.
```

### Teks untuk ditampal: Multilingual v2 (dengan jeda tepat)

Model v2 tidak membaca tag nada, tetapi menyokong tag jeda `<break time="..." />`.

```
Ada hutang puasa... yang belum diganti? <break time="0.5s" />
Mungkin, anda perlu bayar fidyah. <break time="0.4s" />
Secupak beras, bagi setiap hari puasa yang ditinggalkan. <break time="0.6s" />
Siapa yang perlu bayar? <break time="0.3s" /> Warga emas yang uzur. <break time="0.3s" /> Pesakit kronik. <break time="0.3s" /> Dan ibu hamil, yang bimbangkan keselamatan anaknya. <break time="0.6s" />
Begitu juga ibu menyusu. <break time="0.3s" /> Mereka yang melewatkan qadak hingga Ramadan berikutnya. <break time="0.3s" /> Dan waris, bagi pihak si mati. <break time="0.7s" />
Cara kiranya mudah. <break time="0.3s" /> Hari, darab kadar, darab tahun. <break time="0.5s" />
Tujuh hari, empat ringgit sehari, lewat tiga tahun. <break time="0.4s" /> Jumlahnya, lapan puluh empat ringgit. <break time="0.7s" />
Bayar terus dari telefon. <break time="0.2s" /> Kira, bayar, dan terima resit, dalam masa kurang tiga minit. <break time="0.5s" />
Dan setiap sumbangan, sampai kepada yang memerlukan. <break time="0.5s" />
Tunaikan fidyah anda hari ini, di bayar fidyah online dot com.
```

### Prompt suara (Voice Design)

Guna di ElevenLabs > Voices > **Voice Design** jika tiada suara Melayu yang sesuai dalam Voice Library.

Lelaki:
```
A warm, clear Malaysian Malay male narrator in his early 30s. Calm, friendly and trustworthy documentary explainer voice,
like a Vox video narrator. Standard Malay (bahasa baku) pronunciation, medium pace, gentle smile in the voice,
confident but never salesy. Clean studio recording, close microphone, no background noise, no music.
```

Perempuan:
```
A warm, clear Malaysian Malay female narrator in her late 20s. Calm, caring and articulate explainer voice,
like a Vox documentary narrator. Standard Malay (bahasa baku) pronunciation, medium pace, soft and reassuring,
friendly without sounding like an advert. Clean studio recording, close microphone, no background noise, no music.
```

Teks contoh untuk Voice Design (perlu sekurang-kurangnya kira-kira 100 aksara): guna perenggan "Cara kiranya mudah..." di atas.

### Tetapan dicadangkan

| Tetapan | Nilai | Sebab |
|---|---|---|
| Model | Eleven v3 (nada lebih ekspresif) atau Eleven Multilingual v2 (lebih stabil, sokong `<break>`) | Kedua-duanya menyokong Bahasa Melayu |
| Stability | 45 – 55% (v3: pilih "Natural") | Ada emosi tetapi tidak berubah-ubah |
| Similarity | 75% | Kekal pada suara asal |
| Style exaggeration | 0 – 15% | Nada tenang, bukan dramatik |
| Speed | 0.95 – 1.0 | Muat dalam 40 saat |
| Speaker boost | Hidup | Suara lebih jelas atas muzik |
| Format | MP3 44.1 kHz 192 kbps atau WAV | Untuk digabungkan dengan video |

### Tip sebutan

- **qada'** ditulis "qadak" dalam teks bacaan supaya hentian glotis disebut betul.
- **RM84** ditulis "lapan puluh empat ringgit"; **RM4** ditulis "empat ringgit".
- **bayarfidyahonline.com** ditulis "bayar fidyah online dot com".
- Jika ada sebutan yang salah, ubah ejaan dalam teks bacaan sahaja (contoh "fid-yah"), atau guna kamus sebutan (Pronunciation Dictionary) ElevenLabs.
- Jana **setiap babak berasingan** jika mahu masa yang tepat, kemudian susun ikut jadual masa di atas.

### Selepas jana

Hantar fail MP3/WAV kepada Claude: suara akan diselaraskan dengan video, muzik diperlahankan secara automatik
semasa suara berbunyi (ducking), dan video akhir dikeluarkan semula.

---

<a id="bahagian-2"></a>

## Bahagian 2: Siri 1: Warga emas uzur, chat story (41.7 saat)


Selari dengan `scripts/fidyah_siri1_warga_emas.py`. Sekitar 85 perkataan: rentak tenang, ada ruang untuk bunyi chat.

### Nada

- **Watak:** narator mesra seperti anak yang menjaga ibu, bercerita kepada kawan. Prihatin, bukan iklan.
- **Emosi:** sayu pada pembuka, lega bila jawapan muncul, hangat dan mengajak pada penutup.
- **Suara dicadangkan:** perempuan lewat 20-an / awal 30-an (sama dengan suara Voice Design dalam `voiceover-fidyah-elevenlabs.md`).

### Skrip mengikut babak

| Masa | Babak di skrin | Bacaan |
|---|---|---|
| 0.0 – 3.4 | Hook + notifikasi | Mak dah tak larat puasa tahun ni... |
| 3.4 – 13.0 | Chat Kak Long, Angah, Adik | Umur mak dah tujuh puluh lapan. Doktor pun kata, mak tak boleh puasa lagi. Jadi... kena ganti ke nanti? |
| 13.0 – 19.0 | Kad "Warga emas uzur" | Bagi warga emas yang uzur, dan tiada harapan untuk ganti... tak perlu qadak. Bayar fidyah sahaja. |
| 19.0 – 27.0 | Kira + kad RM120 | Kiranya mudah. Sehari, secupak beras, empat ringgit. Tiga puluh hari... seratus dua puluh ringgit. |
| 27.0 – 35.5 | Pautan + "Dah bayar" | Anak-anak boleh bayarkan untuk mak, terus dari telefon. Resit pun terus masuk emel. |
| 35.7 – 41.7 | Penutup siri | Jangan tangguh. Puasa, hutang kita dengan Allah. Bayar fidyah online dot com. |

### Teks untuk ditampal: Eleven v3 (dengan tag nada)

```
[sad] Mak dah tak larat puasa tahun ni...
[soft] Umur mak dah tujuh puluh lapan. Doktor pun kata, mak tak boleh puasa lagi.
[curious] Jadi... kena ganti ke nanti?

[calm] Bagi warga emas yang uzur, dan tiada harapan untuk ganti... tak perlu qadak. Bayar fidyah sahaja.

[clear] Kiranya mudah. Sehari, secupak beras, empat ringgit.
Tiga puluh hari... [emphasis] seratus dua puluh ringgit.

[warm] Anak-anak boleh bayarkan untuk mak, terus dari telefon. Resit pun terus masuk emel.

[warm] Jangan tangguh. Puasa, hutang kita dengan Allah.
Bayar fidyah online dot com.
```

### Teks untuk ditampal: Multilingual v2 (dengan jeda tepat)

```
Mak dah tak larat puasa tahun ni... <break time="1.0s" />
Umur mak dah tujuh puluh lapan. <break time="0.3s" /> Doktor pun kata, mak tak boleh puasa lagi. <break time="0.5s" />
Jadi... kena ganti ke nanti? <break time="1.2s" />
Bagi warga emas yang uzur, dan tiada harapan untuk ganti... <break time="0.3s" /> tak perlu qadak. Bayar fidyah sahaja. <break time="1.0s" />
Kiranya mudah. <break time="0.3s" /> Sehari, secupak beras, empat ringgit. <break time="0.4s" />
Tiga puluh hari... <break time="0.3s" /> seratus dua puluh ringgit. <break time="1.2s" />
Anak-anak boleh bayarkan untuk mak, terus dari telefon. <break time="0.3s" /> Resit pun terus masuk emel. <break time="1.0s" />
Jangan tangguh. <break time="0.3s" /> Puasa, hutang kita dengan Allah. <break time="0.4s" />
Bayar fidyah online dot com.
```

### Tetapan

Sama seperti `voiceover-fidyah-elevenlabs.md`: Stability 45–55%, Similarity 75%, Style 0–15%, Speed 0.95–1.0, Speaker boost hidup, MP3 44.1 kHz.
Sasaran panjang audio: 36 hingga 40 saat. Hantar fail MP3 kepada Claude untuk diselaraskan dengan video.

---

<a id="bahagian-3"></a>

## Bahagian 3: Siri 5: Bagi pihak si mati (57 saat)


Selari dengan `scripts/fidyah_siri5_si_mati.py`. Sekitar 110 perkataan: rentak perlahan (±2 perkataan sesaat), banyak ruang bernafas.

### Nada

- **Watak:** anak yang mengenang arwah ayahnya, bercerita dengan tenang. Lembut, penuh hormat; bukan sedih berlebihan, bukan iklan.
- **Emosi:** sayu dan perlahan pada pembuka, tenang dan jelas pada hukum, khusyuk pada hadis, hangat dan penuh harapan pada penutup.
- **Suara:** lelaki 30-an yang hangat dan rendah (Malique boleh, tetapi lebih perlahan), atau perempuan yang lembut.

### Skrip mengikut babak

| Masa | Babak di skrin | Bacaan |
|---|---|---|
| 0.0 – 5.5 | Pusara, cahaya pagi | Arwah ayah... ada puasa yang belum diganti. |
| 5.5 – 17.5 | Garis masa | Ramadan terakhirnya, arwah sakit. Lima belas hari tak dapat berpuasa. Alhamdulillah, arwah sempat sihat semula... tapi pergi, sebelum sempat qadak. Hutang puasanya... masih ada. |
| 17.5 – 24.5 | Bila waris perlu bayar | Jika arwah sempat sihat tapi belum qadak, waris tunaikan fidyah. Jika sakit hingga meninggal dunia, tiada fidyah. |
| 24.5 – 34.5 | Hadis | Dalam hadis riwayat at-Tirmizi: Sesiapa yang mati, sedangkan dia masih mempunyai puasa Ramadan, hendaklah diberi makan seorang miskin, bagi setiap hari yang ditinggalkannya. |
| 34.5 – 43.0 | Kad RM60 | Lima belas hari, empat ringgit sehari... enam puluh ringgit. Diambil dari harta arwah, sebelum faraid. Nyatakan nama arwah semasa membayar. |
| 43.0 – 51.0 | Gambar Update Agihan | Dan setiap hari yang tertinggal... menjadi makanan, untuk yang memerlukan. |
| 51.0 – 57.0 | Penutup siri | Jangan tangguh. Puasa, hutang kita dengan Allah. Bayar fidyah online dot com. |

### Teks untuk ditampal: Eleven v3 (tag nada + jeda yang v3 faham)

```
[softly] Arwah ayah... ada puasa yang belum diganti.
[long pause]
[gentle] Ramadan terakhirnya, arwah sakit. Lima belas hari... tak dapat berpuasa.
Alhamdulillah, arwah sempat sihat semula... [sad] tapi pergi, sebelum sempat qadak.
Hutang puasanya... masih ada.
[long pause]
[calm] Jika arwah sempat sihat tapi belum qadak... waris tunaikan fidyah.
Jika sakit hingga meninggal dunia... tiada fidyah.
[pause]
[reverent] Dalam hadis riwayat at-Tirmizi:
Sesiapa yang mati, sedangkan dia masih mempunyai puasa Ramadan... hendaklah diberi makan seorang miskin, bagi setiap hari yang ditinggalkannya.
[long pause]
[clear] Lima belas hari, empat ringgit sehari... enam puluh ringgit.
Diambil dari harta arwah, sebelum faraid. Nyatakan nama arwah semasa membayar.
[pause]
[warm] Dan setiap hari yang tertinggal... menjadi makanan, untuk yang memerlukan.
[pause]
[warm] Jangan tangguh... Puasa, hutang kita dengan Allah.
Bayar fidyah online dot com.
```

Jika `[pause]` / `[long pause]` dibaca kuat atau tidak berkesan, buang tag itu; titik tiga dan baris baru sudah memberi jeda.

### Teks untuk ditampal: Multilingual v2 (jeda tepat)

```
Arwah ayah... ada puasa yang belum diganti. <break time="1.2s" />
Ramadan terakhirnya, arwah sakit. <break time="0.3s" /> Lima belas hari, tak dapat berpuasa. <break time="0.5s" />
Alhamdulillah, arwah sempat sihat semula. <break time="0.4s" /> Tapi pergi, sebelum sempat qadak. <break time="0.6s" />
Hutang puasanya... masih ada. <break time="1.2s" />
Jika arwah sempat sihat tapi belum qadak, waris tunaikan fidyah. <break time="0.4s" />
Jika sakit hingga meninggal dunia, tiada fidyah. <break time="1.0s" />
Dalam hadis riwayat at-Tirmizi: <break time="0.5s" />
Sesiapa yang mati, sedangkan dia masih mempunyai puasa Ramadan, <break time="0.3s" /> hendaklah diberi makan seorang miskin, bagi setiap hari yang ditinggalkannya. <break time="1.2s" />
Lima belas hari, empat ringgit sehari. <break time="0.4s" /> Enam puluh ringgit. <break time="0.5s" />
Diambil dari harta arwah, sebelum faraid. <break time="0.3s" /> Nyatakan nama arwah semasa membayar. <break time="1.0s" />
Dan setiap hari yang tertinggal, <break time="0.3s" /> menjadi makanan, untuk yang memerlukan. <break time="1.0s" />
Jangan tangguh. <break time="0.3s" /> Puasa, hutang kita dengan Allah. <break time="0.4s" />
Bayar fidyah online dot com.
```

### Tetapan

| Tetapan | Nilai |
|---|---|
| Stability | 55 – 65% (v3: "Natural"): lebih stabil untuk nada khusyuk |
| Similarity | 75% |
| Style exaggeration | 0 – 10% |
| Speed | 0.9 – 0.95 (lebih perlahan daripada video lain) |
| Speaker boost | Hidup |

Sasaran panjang audio: 50 hingga 55 saat.

### Tip sebutan
- **qada'** → "qadak"; **at-Tirmizi** → jika tersalah sebut, tulis "at-Tir-mi-zi".
- **faraid** → jika disebut "fa-raid", tulis "fa-ra-id".
- **RM60** → "enam puluh ringgit".

---

<a id="bahagian-4"></a>

## Bahagian 4: Video khas: "Tak pernah terlambat", lewat qada' sejak muda (56 saat)


Selari dengan `scripts/fidyah_khas_lewat_qada_tua.py`. Sekitar 110 perkataan, rentak perlahan dan reflektif.

### Nada

- **Watak:** lelaki matang (40-an hingga 50-an) yang bercerita seperti abang atau sahabat yang pernah melalui perkara sama. Tidak menghukum, tidak berceramah.
- **Emosi:** reflektif pada pembuka, insaf pada babak taubat, jelas dan tenang pada langkah dan kiraan, penuh harapan pada penutup.
- **Suara:** Malique (sedikit lebih perlahan) atau suara lelaki yang lebih dewasa dan hangat.

### Skrip mengikut babak

| Masa | Babak di skrin | Bacaan |
|---|---|---|
| 0.0 – 5.0 | Hook | Puasa yang ditinggal masa muda... masih boleh dilunaskan. |
| 5.0 – 15.0 | Tahun 1996 ke 2026, 30 titik | Ini kisah ramai di antara kita. Tinggal puasa sepuluh hari, tanpa uzur. Tahun berganti tahun... tiga puluh Ramadan berlalu. Dan puasa itu... masih belum diganti. |
| 15.0 – 22.0 | Ilustrasi + Az-Zumar 53 | Kini, hati terdetik untuk bertaubat. Allah berfirman: Janganlah kamu berputus asa, dari rahmat Allah. |
| 22.0 – 31.0 | Dua langkah | Apa yang perlu dibuat? Pertama, qadak setiap hari yang ditinggalkan. Kedua, bayar fidyah lewat qadak, yang berganda ikut bilangan Ramadan. |
| 31.0 – 41.0 | Kiraan RM1,200 | Contohnya, sepuluh hari, empat ringgit sehari, tiga puluh Ramadan... seribu dua ratus ringgit. Kalkulator akan kira gandaannya, secara automatik. |
| 41.0 – 49.5 | Gambar agihan | Fidyah ini sampai kepada asnaf yang memerlukan. Tak pernah terlambat... untuk mula melunaskan. |
| 49.5 – 56.0 | Penutup | Jangan tangguh. Puasa, hutang kita dengan Allah. Bayar fidyah online dot com. |

### Teks untuk ditampal: Eleven v3 (tag nada + jeda yang v3 faham)

```
[reflective] Puasa yang ditinggal masa muda... [softly] masih boleh dilunaskan.
[long pause]
[calm] Ini kisah ramai di antara kita.
Tinggal puasa sepuluh hari... tanpa uzur.
Tahun berganti tahun... tiga puluh Ramadan berlalu.
[sad] Dan puasa itu... masih belum diganti.
[long pause]
[gentle] Kini, hati terdetik untuk bertaubat.
[reverent] Allah berfirman: Janganlah kamu berputus asa... dari rahmat Allah.
[pause]
[clear] Apa yang perlu dibuat?
Pertama, qadak setiap hari yang ditinggalkan.
Kedua, bayar fidyah lewat qadak... yang berganda ikut bilangan Ramadan.
[pause]
Contohnya, sepuluh hari, empat ringgit sehari, tiga puluh Ramadan... [emphasis] seribu dua ratus ringgit.
Kalkulator akan kira gandaannya, secara automatik.
[pause]
[warm] Fidyah ini sampai kepada asnaf yang memerlukan.
[hopeful] Tak pernah terlambat... untuk mula melunaskan.
[pause]
[warm] Jangan tangguh... Puasa, hutang kita dengan Allah.
Bayar fidyah online dot com.
```

Jika `[pause]` / `[long pause]` dibaca kuat atau tidak berkesan, buang tag itu; titik tiga dan baris baru sudah memberi jeda.

### Teks untuk ditampal: Multilingual v2 (jeda tepat)

```
Puasa yang ditinggal masa muda... <break time="0.4s" /> masih boleh dilunaskan. <break time="1.0s" />
Ini kisah ramai di antara kita. <break time="0.4s" />
Tinggal puasa sepuluh hari, tanpa uzur. <break time="0.5s" />
Tahun berganti tahun... <break time="0.3s" /> tiga puluh Ramadan berlalu. <break time="0.5s" />
Dan puasa itu... masih belum diganti. <break time="1.0s" />
Kini, hati terdetik untuk bertaubat. <break time="0.5s" />
Allah berfirman: <break time="0.3s" /> Janganlah kamu berputus asa, dari rahmat Allah. <break time="1.0s" />
Apa yang perlu dibuat? <break time="0.4s" />
Pertama, qadak setiap hari yang ditinggalkan. <break time="0.4s" />
Kedua, bayar fidyah lewat qadak, yang berganda ikut bilangan Ramadan. <break time="0.8s" />
Contohnya, sepuluh hari, empat ringgit sehari, tiga puluh Ramadan. <break time="0.4s" /> Seribu dua ratus ringgit. <break time="0.5s" />
Kalkulator akan kira gandaannya, secara automatik. <break time="0.8s" />
Fidyah ini sampai kepada asnaf yang memerlukan. <break time="0.4s" />
Tak pernah terlambat... <break time="0.3s" /> untuk mula melunaskan. <break time="0.8s" />
Jangan tangguh. <break time="0.3s" /> Puasa, hutang kita dengan Allah. <break time="0.4s" />
Bayar fidyah online dot com.
```

### Tetapan

| Tetapan | Nilai |
|---|---|
| Stability | 50 – 60% (v3: "Natural") |
| Similarity | 75% |
| Style exaggeration | 0 – 15% |
| Speed | 0.92 – 0.97 |
| Speaker boost | Hidup |

Sasaran panjang audio: 50 hingga 55 saat.

### Tip sebutan
- **qada'** → "qadak".
- **RM1,200** → "seribu dua ratus ringgit".
- **Az-Zumar** tidak dibaca (hanya di skrin); jika mahu disebut, tambah "surah Az-Zumar, ayat lima puluh tiga".

---

<a id="bahagian-5"></a>

## Bahagian 5: Mitos: "Dah qada', takkan kena fidyah?" (45 saat)


Selari dengan `scripts/fidyah_mitos_qada.py`. Sekitar 100 perkataan: rentak sederhana, nada penerang yang yakin dan mesra.

### Nada

- **Watak:** penerang yang tenang dan yakin, seperti kawan yang pandai menerangkan, dengan sedikit rasa ingin tahu pada soalan pembuka. Bukan menakut-nakutkan.
- **Emosi:** ingin tahu pada hook, jelas dan tersusun pada garis masa, penegasan pada "tetapi bila" dan "FAKTA", hangat pada penutup.
- **Suara:** Malique (seperti video lain) atau suara lelaki / perempuan muda yang jelas.

### Skrip mengikut babak

| Masa | Babak di skrin | Bacaan |
|---|---|---|
| 0.0 – 4.2 | Hook | Dah qadak puasa. Takkan masih kena... fidyah? |
| 4.2 – 9.0 | Mitos atau fakta? | Mitos atau fakta? Jawapannya bergantung pada satu perkara: bila qadak itu dibuat. |
| 9.0 – 24.0 | Garis masa | Katakan puasa ditinggalkan pada Ramadan ini. Dari sekarang hingga Ramadan seterusnya, itulah tempoh qadak. Qadak dalam tempoh ini, tiada fidyah. Tetapi jika dilewatkan melepasi Ramadan seterusnya, tanpa uzur... wajib qadak dan fidyah. Bukan soal sudah atau belum qadak... tetapi bila. |
| 24.0 – 32.0 | Resit | Contohnya, tujuh hari, lewat setahun. Tujuh hari, darab empat ringgit... dua puluh lapan ringgit. Lewat tiga tahun? Lapan puluh empat ringgit. Bertambah dua puluh lapan ringgit, bagi setiap tahun. |
| 32.0 – 38.6 | FAKTA | Fakta. Dah qadak pun boleh kena fidyah, kalau lewat. Lewat kerana uzur? Tiada fidyah lewat. Rujuk pejabat agama negeri jika ragu. |
| 38.6 – 45.0 | Penutup | Jangan tangguh. Puasa, hutang kita dengan Allah. Bayar fidyah online dot com. |

### Teks untuk ditampal: Eleven v3 (tag nada + jeda yang v3 faham)

```
[curious] Dah qadak puasa. Takkan masih kena... fidyah?
[pause]
[playful] Mitos atau fakta?
[clear] Jawapannya bergantung pada satu perkara... bila qadak itu dibuat.
[long pause]
[calm] Katakan puasa ditinggalkan pada Ramadan ini.
Dari sekarang hingga Ramadan seterusnya... itulah tempoh qadak.
Qadak dalam tempoh ini... tiada fidyah.
[pause]
Tetapi jika dilewatkan melepasi Ramadan seterusnya, tanpa uzur... [emphasis] wajib qadak dan fidyah.
[pause]
Bukan soal sudah atau belum qadak... [emphasis] tetapi bila.
[long pause]
[clear] Contohnya, tujuh hari, lewat setahun.
Tujuh hari, darab empat ringgit... dua puluh lapan ringgit.
Lewat tiga tahun? [emphasis] Lapan puluh empat ringgit.
Bertambah dua puluh lapan ringgit, bagi setiap tahun.
[long pause]
[confident] Fakta. Dah qadak pun boleh kena fidyah... kalau lewat.
[calm] Lewat kerana uzur? Tiada fidyah lewat. Rujuk pejabat agama negeri jika ragu.
[pause]
[warm] Jangan tangguh... Puasa, hutang kita dengan Allah.
Bayar fidyah online dot com.
```

Jika `[pause]` / `[long pause]` dibaca kuat atau tidak berkesan, buang tag itu; titik tiga dan baris baru sudah memberi jeda.

### Teks untuk ditampal: Multilingual v2 (jeda tepat)

```
Dah qadak puasa. Takkan masih kena... fidyah? <break time="0.8s" />
Mitos atau fakta? <break time="0.5s" />
Jawapannya bergantung pada satu perkara... bila qadak itu dibuat. <break time="1.0s" />
Katakan puasa ditinggalkan pada Ramadan ini. <break time="0.4s" />
Dari sekarang hingga Ramadan seterusnya, itulah tempoh qadak. <break time="0.4s" />
Qadak dalam tempoh ini, tiada fidyah. <break time="0.7s" />
Tetapi jika dilewatkan melepasi Ramadan seterusnya, tanpa uzur... <break time="0.3s" /> wajib qadak dan fidyah. <break time="0.7s" />
Bukan soal sudah atau belum qadak... <break time="0.3s" /> tetapi bila. <break time="1.0s" />
Contohnya, tujuh hari, lewat setahun. <break time="0.4s" />
Tujuh hari, darab empat ringgit... <break time="0.3s" /> dua puluh lapan ringgit. <break time="0.5s" />
Lewat tiga tahun? <break time="0.3s" /> Lapan puluh empat ringgit. <break time="0.4s" />
Bertambah dua puluh lapan ringgit, bagi setiap tahun. <break time="0.9s" />
Fakta. <break time="0.3s" /> Dah qadak pun boleh kena fidyah, kalau lewat. <break time="0.6s" />
Lewat kerana uzur? Tiada fidyah lewat. <break time="0.3s" /> Rujuk pejabat agama negeri jika ragu. <break time="0.8s" />
Jangan tangguh. <break time="0.3s" /> Puasa, hutang kita dengan Allah. <break time="0.4s" />
Bayar fidyah online dot com.
```

### Tetapan

| Tetapan | Nilai |
|---|---|
| Stability | 45 – 55% (v3: "Natural") |
| Similarity | 75% |
| Style exaggeration | 0 – 15% |
| Speed | 0.95 – 1.0 |
| Speaker boost | Hidup |

Sasaran panjang audio: 42 hingga 48 saat.

### Tip sebutan
- **qada'** → "qadak".
- **RM28 / RM84** → "dua puluh lapan ringgit" / "lapan puluh empat ringgit".
- **bayarfidyahonline.com** → "bayar fidyah online dot com".
- Jika sebutan "fidyah" tersasar, cuba ejaan "fid-yah" dalam teks bacaan sahaja.

---

<a id="bahagian-6"></a>

## Bahagian 6: Semak sebelum Ramadan (28.5 saat, versi pantas)


Selari dengan `scripts/fidyah_semak_ramadan.py` (senarai semak + simulasi kalkulator di laman web + CTA).
Sekitar 64 perkataan: rentak pantas tetapi jelas (kira-kira 2.3 perkataan sesaat).

### Nada

- **Watak:** pemandu yang tenang dan jelas, seperti kawan yang menolong menyemak senarai sebelum Ramadan. Bukan menakutkan, bukan menjerit.
- **Emosi:** ingin tahu pada hook, jelas dan bertenaga pada tiga soalan, ringan pada simulasi, hangat pada penutup.
- **Suara:** Malique (seperti video lain) atau suara lelaki / perempuan yang mesra.

### Skrip mengikut babak

| Masa | Babak di skrin | Bacaan |
|---|---|---|
| 0.0 – 3.0 | Hook, bulan sabit | Ramadan dah nak dekat... Hutang puasa dah disemak? |
| 3.3 – 7.3 | Soalan 1 | Ada puasa belum diganti? Qadak dahulu, sebelum Ramadan. |
| 7.4 – 11.4 | Soalan 2 | Qadak lewat melepasi Ramadan lepas? Fidyah berganda, ikut tahun. |
| 11.5 – 16.0 | Soalan 3 | Ada keluarga uzur, atau yang telah tiada? Fidyah boleh dibayar, bagi pihak mereka. |
| 16.0 – 23.2 | Simulasi kalkulator | Nak tahu jumlahnya? Pilih kategori, lewat qadak. Tujuh hari. Tiga tahun. Lapan puluh empat ringgit. |
| 23.2 – 28.5 | CTA | Jangan tangguh. Puasa, hutang kita dengan Allah. Bayar fidyah online dot com. |

### Teks untuk ditampal: Eleven v3 (tag nada + jeda yang v3 faham)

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

### Teks untuk ditampal: Multilingual v2 (jeda tepat)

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

### Tetapan

| Tetapan | Nilai |
|---|---|
| Stability | 45 – 55% (v3: "Natural") |
| Similarity | 75% |
| Style exaggeration | 0 – 15% |
| Speed | 1.0 – 1.05 (lebih pantas sedikit daripada video lain) |
| Speaker boost | Hidup |

Sasaran panjang audio: 26 hingga 30 saat. Jika lebih panjang, saya akan sesuaikan masa video mengikut audio.

### Tip sebutan
- **qada'** → "qadak".
- **RM84** → "lapan puluh empat ringgit".
- **bayarfidyahonline.com** → "bayar fidyah online dot com".
- Jika sebutan "fidyah" tersasar, cuba ejaan "fid-yah" dalam teks bacaan sahaja.

---

<a id="bahagian-7"></a>

## Bahagian 7: Ad set 2: anak jaga ibu bapa uzur, 6 video (video 6 ialah chat warga emas)


Selari dengan skrip dalam `scripts/fidyah_uzur_v*.py`. Setiap video ada teks untuk **Eleven v3** (tag nada) dan **Multilingual v2** (jeda tepat).
Selepas jana, hantar fail MP3 supaya masa video diselaraskan dengan audio, seperti video lain.

### Nada dan tetapan (semua video)

- **Watak:** anak yang mesra dan prihatin, bercakap tenang dan jelas. Bukan nada iklan yang menjerit.
- **Suara:** Malique (seperti video lain), atau suara perempuan yang lembut.
- **Tetapan:** Stability 45–55% (v3: "Natural"), Similarity 75%, Style 0–15%, Speed 0.95–1.0, Speaker boost hidup.
- **Sebutan:** "qada'" ditulis "qadak". Nombor ditulis penuh. "bayarfidyahonline.com" ditulis "bayar fidyah online dot com".
- Jika `[pause]` dibaca kuat atau tidak berkesan dalam v3, buang tag itu. Titik tiga dan baris baru sudah memberi jeda.

---

### Video 1: "Apa kita boleh buat" (24 saat, Problem · Hook 1)

| Masa | Di skrin | Bacaan |
|---|---|---|
| 0 – 4.4 | Hook | Mak tak larat puasa lagi... Apa yang kita boleh buat? |
| 4.9 – 11.5 | Tiga soalan | Kena ganti ke nanti? Macam mana dengan puasa mak? Kita boleh tolong macam mana? |
| 12.8 – 17.5 | Jawapan | Ada jalan yang mudah. Fidyah... bagi warga emas yang uzur. |
| 17.5 – 24 | CTA | Jangan tangguh. Puasa, hutang kita dengan Allah. Bayar fidyah online dot com. |

**Eleven v3**
```
[curious] Mak tak larat puasa lagi... Apa yang kita boleh buat?
[pause]
[soft] Kena ganti ke nanti?
Macam mana dengan puasa mak?
Kita boleh tolong macam mana?
[pause]
[warm] Ada jalan yang mudah. Fidyah... bagi warga emas yang uzur.
[pause]
[warm] Jangan tangguh... Puasa, hutang kita dengan Allah.
Bayar fidyah online dot com.
```

**Multilingual v2**
```
Mak tak larat puasa lagi... <break time="0.3s" /> Apa yang kita boleh buat? <break time="0.6s" />
Kena ganti ke nanti? <break time="0.4s" /> Macam mana dengan puasa mak? <break time="0.4s" /> Kita boleh tolong macam mana? <break time="0.9s" />
Ada jalan yang mudah. <break time="0.4s" /> Fidyah... bagi warga emas yang uzur. <break time="0.9s" />
Jangan tangguh. <break time="0.3s" /> Puasa, hutang kita dengan Allah. <break time="0.4s" />
Bayar fidyah online dot com.
```

---

### Video 2: "Chat keluarga" (28 saat, Problem · Hook 2)

Perbualan chat dibaca dalam teks di skrin, jadi suara hanya untuk pembuka dan penutup.
**Jana dua klip berasingan**, dan saya akan letakkan di masa yang betul (klip A pada 0 saat, klip B pada 22.2 saat).

| Klip | Masa | Bacaan |
|---|---|---|
| **A** | 0 – 3.4 | Ayah dah lapan puluh... tak boleh puasa lagi. Apa yang kita boleh buat? |
| **B** | 22.2 – 28 | Ramai anak lalui perkara yang sama. Jangan tangguh. Puasa, hutang kita dengan Allah. Bayar fidyah online dot com. |

**Eleven v3, klip A**
```
[soft] Ayah dah lapan puluh... tak boleh puasa lagi.
[pause]
[curious] Apa yang kita boleh buat?
```
**Eleven v3, klip B**
```
[warm] Ramai anak lalui perkara yang sama.
[pause]
Jangan tangguh... Puasa, hutang kita dengan Allah.
Bayar fidyah online dot com.
```
**Multilingual v2, klip A**
```
Ayah dah lapan puluh... <break time="0.3s" /> tak boleh puasa lagi. <break time="0.5s" /> Apa yang kita boleh buat?
```
**Multilingual v2, klip B**
```
Ramai anak lalui perkara yang sama. <break time="0.6s" />
Jangan tangguh. <break time="0.3s" /> Puasa, hutang kita dengan Allah. <break time="0.4s" />
Bayar fidyah online dot com.
```

---

### Video 3: "Qada' atau fidyah?" (39 saat, Solution · Hook 1)

| Masa | Di skrin | Bacaan |
|---|---|---|
| 0 – 4.4 | Hook | Mak uzur, tak boleh puasa. Qadak atau fidyah? |
| 4.8 – 9 | Satu soalan penting | Jawapannya bergantung pada satu soalan: ada harapan, untuk ganti kemudian? |
| 9 – 17 | Cabang kiri | Jika ada harapan... uzur sementara, contohnya demam... qadak bila sembuh. Tiada fidyah. |
| 17 – 26.6 | Cabang kanan | Jika tiada harapan... warga emas, atau sakit berpanjangan... fidyah sahaja. Tiada qadak. Secupak beras... empat ringgit sehari. |
| 26.6 – 33 | Contoh resit | Contohnya, tiga puluh hari... empat ringgit sehari... seratus dua puluh ringgit. Satu Ramadan penuh. |
| 33 – 39 | CTA | Jangan tangguh. Puasa, hutang kita dengan Allah. Bayar fidyah online dot com. |

**Eleven v3**
```
[curious] Mak uzur, tak boleh puasa. Qadak atau fidyah?
[pause]
[clear] Jawapannya bergantung pada satu soalan: ada harapan, untuk ganti kemudian?
[pause]
Jika ada harapan... uzur sementara, contohnya demam... qadak bila sembuh. Tiada fidyah.
[pause]
Jika tiada harapan... warga emas, atau sakit berpanjangan... fidyah sahaja. Tiada qadak.
Secupak beras... empat ringgit sehari.
[long pause]
[calm] Contohnya, tiga puluh hari... empat ringgit sehari... [emphasis] seratus dua puluh ringgit. Satu Ramadan penuh.
[pause]
[warm] Jangan tangguh... Puasa, hutang kita dengan Allah.
Bayar fidyah online dot com.
```

**Multilingual v2**
```
Mak uzur, tak boleh puasa. <break time="0.3s" /> Qadak atau fidyah? <break time="0.6s" />
Jawapannya bergantung pada satu soalan: <break time="0.3s" /> ada harapan, untuk ganti kemudian? <break time="0.9s" />
Jika ada harapan... <break time="0.3s" /> uzur sementara, contohnya demam... <break time="0.3s" /> qadak bila sembuh. <break time="0.3s" /> Tiada fidyah. <break time="0.8s" />
Jika tiada harapan... <break time="0.3s" /> warga emas, atau sakit berpanjangan... <break time="0.3s" /> fidyah sahaja. <break time="0.3s" /> Tiada qadak. <break time="0.4s" />
Secupak beras... <break time="0.3s" /> empat ringgit sehari. <break time="1.0s" />
Contohnya, tiga puluh hari... <break time="0.3s" /> empat ringgit sehari... <break time="0.3s" /> seratus dua puluh ringgit. <break time="0.4s" /> Satu Ramadan penuh. <break time="0.9s" />
Jangan tangguh. <break time="0.3s" /> Puasa, hutang kita dengan Allah. <break time="0.4s" />
Bayar fidyah online dot com.
```

---

### Video 4: "Tiga perkara" (26 saat, Solution · Hook 2)

| Masa | Di skrin | Bacaan |
|---|---|---|
| 0 – 3.9 | Hook | Tiga perkara tentang fidyah warga emas... yang ramai tak tahu. |
| 4.1 – 9.7 | Perkara 1 | Satu. Tak perlu qadak... jika uzur, dan tiada harapan untuk ganti kemudian. Fidyah sahaja. |
| 9.7 – 15.3 | Perkara 2 | Dua. Empat ringgit sehari... secupak beras. Tiga puluh hari, seratus dua puluh ringgit. |
| 15.3 – 19.8 | Perkara 3 | Tiga. Anak boleh bantu bayarkan, bagi pihak mak atau ayah. |
| 19.8 – 26 | CTA | Jangan tangguh. Puasa, hutang kita dengan Allah. Bayar fidyah online dot com. |

**Eleven v3**
```
[curious] Tiga perkara tentang fidyah warga emas... yang ramai tak tahu.
[pause]
[clear] Satu. Tak perlu qadak... jika uzur, dan tiada harapan untuk ganti kemudian. Fidyah sahaja.
[pause]
Dua. Empat ringgit sehari... secupak beras. Tiga puluh hari, [emphasis] seratus dua puluh ringgit.
[pause]
Tiga. Anak boleh bantu bayarkan, bagi pihak mak atau ayah.
[pause]
[warm] Jangan tangguh... Puasa, hutang kita dengan Allah.
Bayar fidyah online dot com.
```

**Multilingual v2**
```
Tiga perkara tentang fidyah warga emas... <break time="0.3s" /> yang ramai tak tahu. <break time="0.5s" />
Satu. <break time="0.2s" /> Tak perlu qadak... <break time="0.3s" /> jika uzur, dan tiada harapan untuk ganti kemudian. <break time="0.3s" /> Fidyah sahaja. <break time="0.7s" />
Dua. <break time="0.2s" /> Empat ringgit sehari... <break time="0.3s" /> secupak beras. <break time="0.3s" /> Tiga puluh hari, seratus dua puluh ringgit. <break time="0.7s" />
Tiga. <break time="0.2s" /> Anak boleh bantu bayarkan, <break time="0.3s" /> bagi pihak mak atau ayah. <break time="0.8s" />
Jangan tangguh. <break time="0.3s" /> Puasa, hutang kita dengan Allah. <break time="0.4s" />
Bayar fidyah online dot com.
```

---

### Video 5: "Kira sendiri" (24.6 saat, Product · Hook 1)

| Masa | Di skrin | Bacaan |
|---|---|---|
| 0 – 3.8 | Hook | Seratus dua puluh ringgit... untuk satu Ramadan mak. Kira sendiri. |
| 4.2 – 6 | Telefon naik | Buka laman web. |
| 6 – 7.3 | Langkah 1 | Pilih kategori... warga emas. |
| 7.3 – 11.8 | Langkah 2 (hari naik) | Masukkan hari... tiga puluh hari. |
| 12.5 – 14.8 | Jumlah | Jumlahnya... seratus dua puluh ringgit. |
| 15.4 – 18.4 | Cara bayar | Bayar guna FPX, kad atau QR. Resit terus ke emel. |
| 18.6 – 24.6 | CTA | Jangan tangguh. Puasa, hutang kita dengan Allah. Bayar fidyah online dot com. |

**Eleven v3**
```
[excited] Seratus dua puluh ringgit... untuk satu Ramadan mak. Kira sendiri.
[pause]
[friendly] Buka laman web. Pilih kategori... warga emas.
Masukkan hari... tiga puluh hari.
[emphasis] Jumlahnya... seratus dua puluh ringgit.
[calm] Bayar guna FPX, kad atau QR. Resit terus ke emel.
[pause]
[warm] Jangan tangguh... Puasa, hutang kita dengan Allah.
Bayar fidyah online dot com.
```

**Multilingual v2**
```
Seratus dua puluh ringgit... <break time="0.3s" /> untuk satu Ramadan mak. <break time="0.3s" /> Kira sendiri. <break time="0.7s" />
Buka laman web. <break time="0.4s" /> Pilih kategori... <break time="0.2s" /> warga emas. <break time="0.4s" />
Masukkan hari... <break time="0.2s" /> tiga puluh hari. <break time="0.6s" />
Jumlahnya... <break time="0.3s" /> seratus dua puluh ringgit. <break time="0.5s" />
Bayar guna FPX, kad atau QR. <break time="0.3s" /> Resit terus ke emel. <break time="0.8s" />
Jangan tangguh. <break time="0.3s" /> Puasa, hutang kita dengan Allah. <break time="0.4s" />
Bayar fidyah online dot com.
```

---

### Video 6: Chat warga emas "Mak dah tak larat puasa tahun ni..." (41.7 saat, Product · Hook 2)

Video sedia ada (Siri 1). Skripnya sama dengan `voiceover-siri1-warga-emas.md`. Jika anda sudah jana audio daripada skrip ini, tidak perlu jana semula.

**Jadual masa**

| Masa | Babak di skrin | Bacaan |
|---|---|---|
| 0.0 – 3.4 | Hook + notifikasi | Mak dah tak larat puasa tahun ni... |
| 3.4 – 13.0 | Chat Kak Long, Angah, Adik | Umur mak dah tujuh puluh lapan. Doktor pun kata, mak tak boleh puasa lagi. Jadi... kena ganti ke nanti? |
| 13.0 – 19.0 | Kad "Warga emas uzur" | Bagi warga emas yang uzur, dan tiada harapan untuk ganti... tak perlu qadak. Bayar fidyah sahaja. |
| 19.0 – 27.0 | Kira + kad RM120 | Kiranya mudah. Sehari, secupak beras, empat ringgit. Tiga puluh hari... seratus dua puluh ringgit. |
| 27.0 – 35.5 | Pautan + "Dah bayar" | Anak-anak boleh bayarkan untuk mak, terus dari telefon. Resit pun terus masuk emel. |
| 35.7 – 41.7 | Penutup siri | Jangan tangguh. Puasa, hutang kita dengan Allah. Bayar fidyah online dot com. |

**Eleven v3 (dengan tag nada)**

```
[sad] Mak dah tak larat puasa tahun ni...
[soft] Umur mak dah tujuh puluh lapan. Doktor pun kata, mak tak boleh puasa lagi.
[curious] Jadi... kena ganti ke nanti?

[calm] Bagi warga emas yang uzur, dan tiada harapan untuk ganti... tak perlu qadak. Bayar fidyah sahaja.

[clear] Kiranya mudah. Sehari, secupak beras, empat ringgit.
Tiga puluh hari... [emphasis] seratus dua puluh ringgit.

[warm] Anak-anak boleh bayarkan untuk mak, terus dari telefon. Resit pun terus masuk emel.

[warm] Jangan tangguh. Puasa, hutang kita dengan Allah.
Bayar fidyah online dot com.
```

**Multilingual v2 (dengan jeda tepat)**

```
Mak dah tak larat puasa tahun ni... <break time="1.0s" />
Umur mak dah tujuh puluh lapan. <break time="0.3s" /> Doktor pun kata, mak tak boleh puasa lagi. <break time="0.5s" />
Jadi... kena ganti ke nanti? <break time="1.2s" />
Bagi warga emas yang uzur, dan tiada harapan untuk ganti... <break time="0.3s" /> tak perlu qadak. Bayar fidyah sahaja. <break time="1.0s" />
Kiranya mudah. <break time="0.3s" /> Sehari, secupak beras, empat ringgit. <break time="0.4s" />
Tiga puluh hari... <break time="0.3s" /> seratus dua puluh ringgit. <break time="1.2s" />
Anak-anak boleh bayarkan untuk mak, terus dari telefon. <break time="0.3s" /> Resit pun terus masuk emel. <break time="1.0s" />
Jangan tangguh. <break time="0.3s" /> Puasa, hutang kita dengan Allah. <break time="0.4s" />
Bayar fidyah online dot com.
```

---

### Perhatian

- Hukum dalam skrip (warga emas uzur: fidyah sahaja tanpa qada'; anak bayar bagi pihak ibu bapa; pembahagian "ada harapan / tiada harapan") perlu disahkan penasihat syariah ihsanku. Lihat `kempen-fidyah-ibu-bapa-uzur.md`.
- Sasaran panjang audio: Video 1: 22–24 saat, Video 3: 36–40 saat, Video 4: 24–26 saat, Video 5: 22–25 saat. Jika lebih panjang, saya sesuaikan masa video mengikut audio.

---
