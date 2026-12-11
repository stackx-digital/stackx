# Ad set lewat qada' puasa: 6 video baharu (ikut framework Meta)

Struktur: **1 ad set · 1 persona · 1 angle**, dengan 3 tahap kesedaran × 2 hook = 6 iklan.
Semua enam dibina baharu supaya **angle sama sepenuhnya**. Berbeza daripada `kempen-fidyah-6-iklan.md`, yang memakai video lama dengan sub-angle berlainan.

| Perkara | Pilihan |
|---|---|
| **Persona** | Dewasa 25–45 tahun yang bertangguh qada' puasa |
| **Angle** | Makin lama tangguh, fidyah makin bertambah (7 hari × RM4 × bilangan tahun). Mulakan hari ini. |
| **Yang diuji** | Hook (3 saat pertama) dan tahap kesedaran |
| **Skrip pembina** | `scripts/fidyah_lq_iklan.py` (`FMT=916 python3 fidyah_lq_iklan.py v1`..`v6`, `FMT=45` untuk 4:5) |

> Meta tidak membenarkan sasaran berdasarkan agama. Biarkan audiens luas: Malaysia, 25–55, Bahasa Melayu.
> Elak "Anda belum qada'?" dalam teks iklan. Guna pernyataan umum atau cerita.

## Enam iklan

| # | Tahap · Hook | Hook (3 saat pertama) | Isi | Masa | Nama iklan |
|---|---|---|---|---|---|
| **V1** | Problem · H1 | "Hutang puasa tahun lepas. Dah qada'?" | Kalendar 7 hari ditanda, "nanti aku qada'", Ramadan tiba semula | 22 s | `P-H1-HutangTahunLepas` |
| **V2** | Problem · H2 | "Tangguh qada' setahun lagi? Fidyah pun naik." | Carta bar RM28 → RM56 → RM84 → RM112 | 26 s | `P-H2-FidyahNaik` |
| **V3** | Solution · H1 | "Qada' tertangguh lepas Ramadan? Ini yang perlu dibuat." | 3 kad: qada' dahulu, fidyah lewat, kira sebelum bayar | 30 s | `S-H1-QadaDanFidyah` |
| **V4** | Solution · H2 | "3 langkah langsaikan hutang puasa." | Kira, bayar fidyah lewat, mula qada' | 28 s | `S-H2-TigaLangkah` |
| **V5** | Product · H1 | "7 hari × RM4 × 3 tahun = RM84" | Kalkulator laman sebenar (paparan telefon), RM28 → RM56 → RM84 | 26 s | `Pr-H1-KalkulatorRM84` |
| **V6** | Product · H2 | "3 minit: dari kira hingga bayar." | Kira, isi maklumat, bayar (FPX/kad/QR), resit ke emel | 24 s | `Pr-H2-TigaMinit` |

Fail video (9:16 dan 4:5): `output/lq_v{1-6}_*_{916,45}.mp4`. Gambar kecil boleh dijana dengan pratonton skrip.

## Skrip ElevenLabs (suara perempuan atau lelaki, tenang dan jelas)

Tip: tulis jeda dengan "…" dan baris kosong. Waktu skrin ditanda supaya mudah disegerakkan.

### V1: Hutang puasa tahun lepas (22 s)
```
Hutang puasa tahun lepas… dah qada'?

Ramai niat nak ganti lepas raya. Ramai terlupa.

Tujuh hari tertinggal. Lepas raya, kerja bertimbun, balik kampung.
Ramadan seterusnya tiba… qada' masih belum bermula.

Jangan tangguh. Puasa, hutang kita dengan Allah.
Semak di bayar fidyah online dot com.
```

### V2: Tangguh, fidyah naik (26 s)
```
Tangguh qada' setahun lagi? Fidyah pun naik.

Tujuh hari tertinggal. Tujuh hari darab empat ringgit… dua puluh lapan ringgit.
Tahun kedua, lima puluh enam.
Tahun ketiga, lapan puluh empat.
Tahun keempat, satu ratus dua belas ringgit.

Makin lama, makin besar.

Jangan tangguh. Puasa, hutang kita dengan Allah.
```

### V3: Qada' dan fidyah (30 s)
```
Qada' tertangguh lepas Ramadan? Ini yang perlu dibuat.

Satu. Qada' dahulu. Ganti hari yang ditinggalkan. Fidyah tidak menggantikan qada'.

Dua. Fidyah lewat. Jika qada' tertangguh melepasi Ramadan seterusnya tanpa uzur,
empat ringgit sehari, ikut bilangan tahun.

Tiga. Kira sebelum bayar. Tujuh hari darab empat ringgit darab tiga tahun, lapan puluh empat ringgit.
Kalkulator di laman terus kira.

Jangan tangguh. Puasa, hutang kita dengan Allah.
```

### V4: Tiga langkah (28 s)
```
Tiga langkah langsaikan hutang puasa. Mula hari ini, tak perlu tunggu Ramadan.

Satu. Kira hari tertinggal. Berapa hari, berapa tahun tertangguh.
Dua. Bayar fidyah lewat. Empat ringgit sehari, darab hari, darab tahun. Terus dari telefon.
Tiga. Mula qada' puasa. Fidyah tidak menggantikan qada'.

Selesai. Hati pun lega.

Jangan tangguh. Puasa, hutang kita dengan Allah.
```

### V5: Kalkulator RM84 (26 s)
```
Tujuh hari, darab empat ringgit, darab tiga tahun… lapan puluh empat ringgit.
Fidyah qada' lewat. Kira sendiri, kurang satu minit.

Di laman bayar fidyah online, pilih "Lewat qada' puasa".
Tambah hari yang tertinggal… tujuh.
Tambah gandaan tahun… tiga.
Jumlah terus dikira. Lapan puluh empat ringgit.

Bayar guna FPX, kad atau QR.

Jangan tangguh. Puasa, hutang kita dengan Allah.
```

### V6: Tiga minit (24 s)
```
Tiga minit. Dari kira hingga bayar.
Selesaikan fidyah qada' lewat dari telefon.

Satu. Kira. Hari darab empat ringgit darab tahun, terus nampak jumlah.
Dua. Isi nama dan emel untuk resit.
Tiga. Bayar guna FPX, kad atau QR.
Empat. Resit sampai ke emel. Simpan sebagai bukti.

Tak sampai tiga minit.

Jangan tangguh. Puasa, hutang kita dengan Allah.
```

## Teks iklan Meta

**V1** · tajuk: *Hutang puasa tahun lepas, dah qada'?*
```
Niat nak ganti lepas raya… tup-tup Ramadan dah nak datang lagi 😅
Tujuh hari tertinggal, makin lama makin sukar nak mula.
Semak status hutang puasa dan kira jumlahnya di sini 👇
www.bayarfidyahonline.com
```

**V2** · tajuk: *Tangguh setahun lagi, fidyah pun naik*
```
7 hari × RM4 = RM28 (1 tahun)
RM56 (2 tahun) · RM84 (3 tahun) · RM112 (4 tahun)
Kalau qada' tertangguh melepasi Ramadan seterusnya tanpa uzur, fidyah dikira ikut tahun.
Kira jumlah tepat dalam 1 minit 👉 www.bayarfidyahonline.com
```

**V3** · tajuk: *Qada' tertangguh? Ini yang perlu dibuat*
```
1️⃣ Qada' dahulu. Fidyah tidak menggantikan qada'.
2️⃣ Fidyah lewat bagi qada' yang tertangguh tanpa uzur: RM4 sehari, ikut tahun.
3️⃣ Kira dahulu sebelum bayar.
👉 www.bayarfidyahonline.com
```

**V4** · tajuk: *3 langkah langsaikan hutang puasa*
```
Mula hari ini, tak perlu tunggu Ramadan:
✅ Kira hari tertinggal
✅ Bayar fidyah lewat (RM4 sehari × hari × tahun)
✅ Mula qada' puasa
Kira terus 👉 www.bayarfidyahonline.com
```

**V5** · tajuk: *7 hari × RM4 × 3 tahun = RM84*
```
Kalkulator fidyah qada' lewat: pilih kategori, tambah hari dan tahun, jumlah terus dikira.
Bayar guna FPX, kad atau QR. Resit terus ke emel.
Kira sendiri 👉 www.bayarfidyahonline.com
```

**V6** · tajuk: *Dari kira hingga bayar, 3 minit*
```
Kira ➜ isi maklumat ➜ bayar ➜ resit ke emel.
Selesai dari telefon, tak sampai 3 minit.
Tunaikan fidyah 👉 www.bayarfidyahonline.com
```

CTA: Ketahui Lebih Lanjut untuk V1–V4. V5 dan V6 boleh guna butang bayar atau derma jika tersedia.

## Susun dalam Ads Manager dan baca keputusan

Sama seperti `kempen-fidyah-6-iklan.md`: objektif Sales (acara Purchase, atau klik "Bayar" jika Pixel belum merekod), 1 ad set 6 iklan, 9:16 untuk Reels dan Stories, 4:5 untuk Feed.
Ukuran: hook rate (tonton 3 s ÷ paparan), hold rate, CTR pautan dan kos setiap bayaran. Jika hook rate rendah, tukar 3 saat pertama sahaja.
Waktu terbaik menaikkan bajet: Januari 2027 (Syaaban). Ramadan dijangka sekitar 8 Februari 2027.

## Perlu disahkan sebelum diterbitkan

- Penasihat syariah ihsanku perlu mengesahkan: fidyah lewat dikenakan jika qada' tertangguh **melepasi Ramadan seterusnya tanpa uzur**, gandaan ikut tahun (mengikut kalkulator laman), dan fidyah **tidak menggantikan** qada'.
- Angka RM28/56/84/112 ialah 7 hari × RM4 × 1–4 tahun. Hanya RM28, RM56 dan RM84 ditunjukkan pada kalkulator sebenar dalam V5.
- Muzik dijana sendiri (tiada hak cipta). Audio tiada lagi suara. Muat naik suara ElevenLabs dan saya segerakkan setiap video.
