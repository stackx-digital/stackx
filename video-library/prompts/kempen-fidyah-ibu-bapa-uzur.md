# Kempen Fidyah, ad set 2: anak yang menjaga ibu bapa uzur (6 iklan)

Framework sama seperti `kempen-fidyah-6-iklan.md`: **1 ad set · 1 persona · 1 angle**, 3 tahap kesedaran × 2 hook = 6 iklan.
Gambar ringkas: `assets/kempen/matriks_kempen_uzur.png` (dijana oleh `scripts/fidyah_matriks_uzur.py`).

| Perkara | Pilihan |
|---|---|
| **Persona** | Anak 28–50 tahun yang menjaga ibu bapa warga emas atau uzur |
| **Angle** | Bayarkan fidyah untuk mak atau ayah: mudah, dan tanda kasih |
| **Yang diuji** | Hook (3 saat pertama) dan tahap kesedaran |

> Audiens dibiarkan luas (Malaysia, umur 25–55, Bahasa Melayu). Meta tidak membenarkan sasaran berdasarkan agama atau kesihatan.
> Persona hanya untuk menulis mesej. Elak "Mak anda uzur?" dalam teks iklan.

## Enam iklan

| Iklan | Tahap | Hook (3 saat pertama) | Video | Fail skrip |
|---|---|---|---|---|
| **Ad 1** | Problem · Hook 1 | "Mak tak larat puasa lagi. Apa yang kita boleh buat?" | Apa kita boleh buat (24s) | `fidyah_uzur_v1_apa_boleh_buat.py` |
| **Ad 2** | Solution · Hook 1 | "Mak uzur, tak boleh puasa. Qada' atau fidyah?" | Qada' atau fidyah, papan keputusan Vox (39s) | `fidyah_uzur_v3_qada_atau_fidyah.py` |
| **Ad 3** | Product · Hook 1 | "RM120 untuk satu Ramadan mak. Kira sendiri." | Kira sendiri, simulasi kalkulator sebenar (24.6s) | `fidyah_uzur_v5_kira_sendiri.py` |
| **Ad 4** | Problem · Hook 2 | "Ayah dah 80, tak boleh puasa lagi." | Chat keluarga (28s) | `fidyah_uzur_v2_chat.py` |
| **Ad 5** | Solution · Hook 2 | "3 perkara tentang fidyah warga emas yang ramai tak tahu." | Tiga perkara, kad bergerak (26s) | `fidyah_uzur_v4_tiga_perkara.py` |
| **Ad 6** | Product · Hook 2 | "Aisyah bayarkan fidyah untuk mak. Tahun ni, mak tak larat puasa." | Animasi komik Aisyah dan mak, dengan skrin kalkulator sebenar (40s) | `fidyah_uzur_v6_aisyah_mak.py` |

Cadangan simpanan: video chat warga emas sedia ada (Siri 1, 41.7s) boleh menggantikan Ad 6 jika perlu (`fidyah_siri1_warga_emas.py`).

Semua video ada saiz 9:16 (Reels, Stories) dan 4:5 (Feed), dengan muzik dijana oleh kod dan teks di skrin.

## Teks iklan

**Ad 1** · tajuk: *Mak tak larat puasa? Ada jalan mudah*
```
Mak tak larat puasa lagi... 🥺

Kena ganti ke nanti? Macam mana dengan puasa mak? Kita boleh tolong macam mana?

Ada jalan yang mudah: fidyah, bagi warga emas yang uzur dan tiada harapan untuk ganti kemudian.
Kira & bayar dalam beberapa minit 👉 www.bayarfidyahonline.com
```

**Ad 2** · tajuk: *Qada' atau fidyah untuk mak?*
```
Mak uzur, tak boleh puasa: qada' atau fidyah? 🤔

✅ Ada harapan sembuh (uzur sementara) → qada' bila sembuh
✅ Tiada harapan (warga emas / sakit berpanjangan) → fidyah sahaja, tiada qada'
🍚 Secupak beras = RM4 sehari. 30 hari = RM120.

Rujuk doktor jika ragu. Kira jumlah tepat 👉 www.bayarfidyahonline.com
```

**Ad 3** · tajuk: *Fidyah mak: RM120 untuk satu Ramadan*
```
RM120 untuk satu Ramadan mak. 🤍

Pilih "Warga emas / uzur", masukkan 30 hari, jumlah terus dikira.
Bayar FPX, kad atau QR. Resit rasmi terus ke emel.

Kira sendiri, kurang 1 minit 👉 www.bayarfidyahonline.com
```

**Ad 4** · tajuk: *Ayah tak boleh puasa lagi: apa kita boleh buat?*
```
"Doktor cakap ayah tak boleh puasa dah. Umur dah 80." 😔

Tahun ni pertama kali ayah tak puasa. Kita nak buat yang terbaik untuk ayah... tapi tak tahu mula dari mana.

Ramai anak lalui perkara yang sama. Jom semak apa yang boleh dibuat 👉 www.bayarfidyahonline.com
```

**Ad 5** · tajuk: *3 perkara tentang fidyah warga emas*
```
3 perkara tentang fidyah warga emas yang ramai tak tahu:

1️⃣ Tak perlu qada' jika uzur dan tiada harapan untuk ganti kemudian: fidyah sahaja.
2️⃣ RM4 sehari = secupak beras. 30 hari = RM120.
3️⃣ Anak boleh bantu bayarkan bagi pihak mak atau ayah, terus dari telefon.

👉 www.bayarfidyahonline.com
```

**Ad 6** · tajuk: *Anak boleh bayarkan fidyah mak*
```
Mak dah 78 tahun. Tahun ni, mak tak larat berpuasa lagi... 🤍

Aisyah tahu: bagi warga emas yang uzur, cukup dengan fidyah. Dia buka laman web, pilih "Warga emas / uzur", masukkan 30 hari. Jumlah terus dikira: RM120.

Bayar FPX, kad atau QR. Resit terus ke emel. Selesai untuk mak.
(Kisah ilustrasi.)
👉 www.bayarfidyahonline.com
```

CTA: **Ketahui Lebih Lanjut** untuk Ad 1, 2, 4, 5. Ad 3 dan 6 boleh guna butang bayar atau derma jika tersedia.
Nama iklan: `P-H1-ApaBoleh`, `S-H1-QadaFidyah`, `Pr-H1-KiraSendiri`, `P-H2-ChatKeluarga`, `S-H2-TigaPerkara`, `Pr-H2-ChatMak`.

## Cara susun dan baca keputusan

Sama seperti ad set pertama (`kempen-fidyah-6-iklan.md`): 1 kempen Sales, 1 ad set, 6 iklan, bajet sekurang-kurangnya sekitar RM10 sehari bagi setiap iklan, dan keputusan dibaca selepas 5–7 hari melalui hook rate, hold rate, CTR pautan dan kos setiap bayaran.
Jalankan **ad set ini berasingan** daripada ad set lewat qada', jangan campur dalam satu ad set, supaya persona dan angle tidak bercampur.

## Skrin kalkulator sebenar (Ad 3)

Skrin dalam Ad 3 diambil terus daripada bayarfidyahonline.com (paparan telefon, kategori Warga emas / uzur, 30 hari = RM 120.00) oleh `scripts/tangkap_kalkulator_uzur.py`.
Hasilnya di `assets/fid/ui_uzur/`. Jumlah di laman **beranimasi mengira naik**, jadi tangkapan skrin mesti menunggu animasi selesai. Jika laman berubah (kadar, susun atur), jalankan semula skrip itu dan render semula Ad 3.

## Perhatian

- **Syariah:** minta penasihat syariah ihsanku mengesahkan: (1) warga emas uzur dan tiada harapan ganti kemudian, fidyah sahaja tanpa qada'; (2) anak boleh membayar bagi pihak ibu bapa yang masih hidup; (3) pembahagian "ada harapan / tiada harapan" dalam Ad 2.
- Dakwaan "RM4 sehari = secupak beras" mengikut kadar di laman. Kadar sebenar boleh berbeza ikut negeri.
- Watak dan perbualan dalam Ad 4 dan Ad 6 ialah contoh ilustrasi, bukan testimoni sebenar.
- Ad 6 ialah animasi komik, jadi gayanya berbeza daripada Ad 4 (chat story). Watak Aisyah ialah watak rekaan, jadi labelkan sebagai kisah ilustrasi.
