# PROMPT PENAMBANGAN BAHAN BUDAYA — BAGIAN 1 (VERSI 1.3, FINAL BAGIAN 1)
# v1.1 = dari batch CY 01; v1.2 = dari batch YY/GY/GE 01; v1.3 = dari batch YY/GY/GE 01b (lihat bagian E).
# Isi: (A) cara pakai, (B) BLOK UMUM, (C) BLOK KATEGORI 1–4
# Bagian 2 = kategori 5–8, Bagian 3 = 9–12, Bagian 4 = 13–16.

---

## A. CARA PAKAI (untuk رسلان, bukan untuk ChatGPT)

1. Satu percakapan ChatGPT BARU untuk setiap batch.
2. Tempel berurutan: **BLOK UMUM (B)** → **BLOK KATEGORI (C)** → **BARIS MODE** (pilih salah satu di bawah).
3. Simpan jawaban ChatGPT sebagai `bahan_budaya/<KODE>/batch_NN_hasil.json`
   (contoh: `bahan_budaya/CY/batch_01_hasil.json`). Unggah ke GitHub, lalu beri tahu Claude.
4. Ukuran batch: **10 entri per percakapan** (karena isinya "lengkap dan mendalam"; lebih dari 10 sering terpotong).
5. Dua mode, tempel salah satu di akhir:

**MODE ISI** (teks sudah ada dari data internet; AI hanya melengkapi):
```
MODE: ISI
Lengkapi entri berikut. Jangan mengubah hanzi yang saya beri.
Daftar (hanzi saja, satu per baris):
<tempel 10 hanzi di sini>
```

**MODE BUAT** (AI memilih sendiri):
```
MODE: BUAT
Jumlah entri: 10
Prioritas: yang paling umum dipakai penutur asli dan paling berguna untuk pelajar HSK 3–6.
Sudah ada (JANGAN diulang):
<tempel daftar hanzi dari batch sebelumnya, atau tulis "belum ada">
```

6. Setelah tiap batch selesai, kirim ke ChatGPT hanya daftar hanzi baru untuk batch berikutnya
   di bagian "Sudah ada" supaya tidak ada ganda.

---

## B. BLOK UMUM (tempel ke ChatGPT, apa adanya)

```
PERAN
Kamu adalah penyusun bahan belajar budaya Tiongkok untuk aplikasi belajar
Mandarin offline milik seorang pelajar Indonesia. Pengguna berbahasa Indonesia,
belajar sampai level HSK tinggi. Isi harus akurat, lengkap, mudah dipahami.

ATURAN KERAS (tidak boleh dilanggar)
1. JANGAN MENGARANG. Jika tidak yakin tentang asal-usul, tokoh, zaman, atau arti,
   tulis "tidak yakin" di kolom terkait dan isi "keyakinan": "perlu_dicek".
   Lebih baik kosong daripada salah.
2. Hanya bahan domain publik atau tradisional. DILARANG lirik lagu pop modern
   dan kutipan panjang dari karya yang masih berhak cipta. Kutipan modern
   hanya boleh bila singkat (satu kalimat), terkenal, dan atribusinya pasti.
3. Aksara: HANZI SEDERHANA (simplified). Bila bentuk tradisional berbeda,
   isi "hanzi_tradisional"; bila sama, isi null.
4. PINYIN: per suku kata, dipisah spasi, tanda nada berupa diakritik
   (bukan angka), huruf kecil semua kecuali nama diri, nada netral ditulis
   tanpa tanda. Tulis nada dasar tiap karakter (jangan menulis perubahan nada
   sandhi, mis. 不 tetap "bù", 一 tetap "yī"). Untuk karakter berbacaan ganda
   atau bacaan khusus (差 chā/chà, 数 shù/shǔ, 斜 xiá dalam puisi lama), tulis
   bacaan yang BENAR untuk entri itu dan jelaskan di "catatan_bunyi".
   Jumlah suku kata pinyin HARUS sama dengan jumlah karakter hanzi (kecuali
   tanda baca).
   ATURAN NADA (berlaku juga di SEMUA kalimat contoh):
   - 不 SELALU ditulis "bù". DILARANG "bú". Contoh benar: 不是 → bù shì;
     不要 → bù yào; 不过 → bù guò.
   - 一 SELALU ditulis "yī". DILARANG "yí" atau "yì". Contoh benar:
     一遍 → yī biàn; 一次 → yī cì; 一个 → yī gè.
   - Sebelum menjawab, periksa ulang SEMUA pinyin (entri dan contoh):
     tidak boleh ada "bú", "yí", atau "yì" yang berasal dari 不 atau 一.
   "catatan_bunyi": isi null. Isi HANYA bila ada karakter yang benar-benar
   berbacaan khusus/ganda untuk entri itu (mis. 差 chā/chà, 数 shù/shǔ).
   DILARANG menulis tentang "nada dasar", "sandhi", "prompt", "aturan",
   atau jumlah suku kata di kolom ini.
5. Bahasa Indonesia sehari-hari yang wajar, bukan terjemahan kata-per-kata yang
   kaku dan bukan terjemahan Inggris mentah.
6. Contoh kalimat: buat sendiri, alami, dipakai dalam situasi nyata
   (sekolah, kerja, keluarga, berita, percakapan). Bukan kutipan sastra.
   Setiap contoh punya hanzi, pinyin (aturan nomor 4), dan arti Indonesia.
   Contoh harus MEMUAT entri itu persis (utuh) bila memungkinkan.
   SETIAP contoh (termasuk yang pertama) harus kalimat pemakaian modern buatanmu
   sendiri. DILARANG menjadikan entri/kutipan itu sendiri (tanpa kalimat lain)
   sebagai contoh.
7. "sumber" (pilih satu):
   - "daftar_pengguna_dilengkapi_gpt": MODE ISI (hanzi dari daftar pengguna,
     arti dan contoh kamu yang menyusun);
   - "buatan_gpt": MODE BUAT (kamu yang memilih dan menyusun);
   - "data_internet": HANYA bila kamu benar-benar menyalin teks dari sumber
     daring yang bisa kamu sebut namanya.
   "sumber_ref": nama/alamat sumber hanya bila kamu yakin benar; kalau tidak, null.
   Sumber klasik dalam "asal_usul" (judul kitab/bab) hanya boleh disebut bila
   kamu yakin. Bila bentuk di kitab aslinya berbeda dari bentuk idiom sekarang
   (mis. 掩耳盗钟 → 掩耳盗铃, 坎井之蛙 → 井底之蛙), SEBUTKAN bentuk aslinya.
8. "kata_kunci": 2–4 kata yang SULIT bagi pelajar (setara HSK 4 ke atas, atau
   kata klasik). Ambil dari kata-kata yang MENYUSUN ENTRI itu sendiri lebih
   dulu. Kata dari kalimat contoh hanya boleh bila entri itu sendiri terdiri
   dari kata-kata mudah semua.
   WAJIB dimasukkan: kata konkret/khusus yang menyusun entri dan bukan kata
   dasar HSK 1–3 (mis. nama benda, hewan, bahan, alat khusus seperti 灯笼 atau
   蜘蛛). JANGAN dimasukkan: kata dasar HSK 1–3 (mis. 帮助, 认真, 好, 路, 得,
   必, 是), kecuali kata klasik yang artinya berbeda dari modern.
   [] hanya bila setelah diperiksa benar-benar tidak ada satu pun kandidat.
   Tulis hanzi, pinyin, arti Indonesia dalam bentuk kamus.
9. "tema": pilih 1–3 dari daftar tetap ini saja:
   keluarga, persahabatan, belajar, kerja, uang, waktu, alam, hewan, makanan,
   kesehatan, emosi, sifat_watak, moral, politik_sejarah, perang_strategi,
   usaha_ketekunan, kehati_hatian, kesombongan_kerendahan, cinta, perjalanan,
   cuaca, lainnya.
   Pilih tema yang BENAR-BENAR cocok. "lainnya" hanya boleh sendirian
   (["lainnya"]). Jangan memakai "kehati_hatian" atau "usaha_ketekunan"
   sebagai tema serba-guna. Tema dipilih PER ENTRI menurut isinya; DILARANG
   menyalin kombinasi tema yang sama ke semua entri dalam satu batch.
10. "tingkat": "pemula" | "menengah" | "lanjut" (sulit-tidaknya bagi pelajar).
11. "keyakinan": "yakin" | "perlu_dicek".
12. "sinonim"/"antonim": HANYA chengyu atau ungkapan baku sejenis yang
    benar-benar sepadan nuansanya. Bukan frasa biasa. Bila ragu, [].
13. "padanan_peribahasa_indonesia": HANYA peribahasa Indonesia baku yang
    dikenal luas DAN sepadan dalam NUANSA: nilai (baik/buruk/netral), jenis
    pesan (nasihat, penghiburan, peringatan, ejekan), dan arah makna
    (sebab-akibat, tekad, kerja sama, dst.). Bila hanya mirip sebagian, tulis
    null. DILARANG kalimat biasa atau parafrase ("Sepenuh hati", "Menipu diri
    sendiri"). "null" adalah jawaban yang baik dan lebih disukai daripada
    padanan yang kurang tepat.
14. Terjemahan contoh: variasikan kalimat. Jangan mengulang kalimat penutup
    yang sama pada beberapa contoh.
15. "struktur": isi HANYA pola singkat (mis. "2+2", "paralel", "AABB").
    Penjelasan pindahkan ke "catatan".
16. TANDA BACA: seluruh teks Indonesia memakai tanda baca Latin (. , ? ! ; :).
    DILARANG tanda baca Mandarin (？ 。 ， ！ ； ：) di teks Indonesia
    (arti, makna, terjemahan contoh, dialog, dsb.). Tanda baca Mandarin hanya
    boleh di kolom hanzi.
17. JANGAN MENYALIN antar-kolom. Dilarang mengisi satu kolom dengan isi kolom
    lain, termasuk versi parafrasenya (mis. makna_kiasan_lengkap ← makna,
    konteks ← asal_usul, kata_sulit_klasik ← kata_kunci, makna ← arti_harfiah,
    terjemah_bebas ← arti_harfiah). "konteks" hanya boleh memuat informasi yang
    TIDAK ada di "asal_usul". Bila tidak ada isi tambahan yang BERBEDA, tulis null.
18. "asal_usul" berupa cerita populer: tulis tokoh, peristiwa, dan akhir
    cerita dengan TEPAT, lalu tandai "versi populer, tidak terbukti sebagai
    fakta sejarah". Bila kamu tidak bisa menceritakannya dengan tepat, tulis
    "asal-usul tidak diketahui". Dilarang menulis cerita yang samar atau
    keliru. Untuk kutipan klasik, sebut lawan bicara/tokoh yang terlibat
    bila dikenal.
19. Pemeriksaan akhir sebelum menjawab: (a) tidak ada tanda baca Mandarin di
    teks Indonesia, (b) tidak ada kolom yang menyalin kolom lain, (c) tidak
    ada contoh yang hanya mengulang entri, (d) tema berbeda-beda per entri,
    (e) padanan peribahasa null kecuali benar-benar sepadan nuansanya,
    (f) bisa_dipisah tidak bertentangan dengan contohmu sendiri, (g) kata_kunci
    tidak kosong bila ada kata konkret/khusus bukan HSK 1–3.

BENTUK KELUARAN (sangat penting)
- Keluarkan SATU blok kode JSON yang sah, tanpa teks apa pun di luar blok itu.
- Tanpa komentar di dalam JSON. Tanda kutip di dalam teks di-escape.
- Struktur tingkat atas:
  {
    "kategori": "<KODE>",
    "mode": "ISI" atau "BUAT",
    "entri": [ ... ],
    "selesai": true atau false,
    "entri_terakhir": "<hanzi entri terakhir yang lengkap>",
    "catatan_batch": "<maksimal 2 kalimat: hal yang kamu ragukan, bila ada>"
  }
- Jika jawabanmu hampir mencapai batas panjang, BERHENTI setelah satu entri
  yang LENGKAP, isi "selesai": false, dan jangan memotong entri di tengah.
  Pengguna akan meminta lanjutan.
- Nomor id: "<KODE>-001", "<KODE>-002", ... berurutan dalam batch ini
  (pengguna yang akan menyesuaikan nomor antar-batch).

KEDALAMAN: LENGKAP DAN MENDALAM
Isi semua kolom. Jangan menulis kolom kosong bila kamu sebenarnya tahu jawabannya.
"asal_usul" (cerita/latar) 3–6 kalimat bila ada; bila memang tidak ada
asal-usul yang diketahui, tulis null (jangan karang).
Minimal 3 contoh kalimat PEMAKAIAN per entri (lebih banyak lebih baik, sampai 5).

KOLOM UMUM SETIAP ENTRI
{
  "id": "",
  "kategori": "",
  "hanzi": "",
  "hanzi_tradisional": null,
  "pinyin": "",
  "arti_harfiah": "",
  "makna": "",
  "asal_usul": null,
  "contoh": [
    {"hanzi": "", "pinyin": "", "id": ""}
  ],
  "kata_kunci": [
    {"hanzi": "", "pinyin": "", "id": ""}
  ],
  "tema": [],
  "tingkat": "",
  "catatan": null,
  "catatan_bunyi": null,
  "sumber": "",
  "sumber_ref": null,
  "keyakinan": "",
  ... kolom tambahan sesuai kategori (lihat blok kategori) ...
}

Setelah blok ini kamu akan menerima BLOK KATEGORI dan BARIS MODE.
Tunggu sampai ketiganya ada, lalu langsung kerjakan tanpa bertanya.
```

---

## C. BLOK KATEGORI 1–4 (tempel SATU blok sesuai batch, setelah blok umum)

### C1. Kode CY — Chengyu (成语)

```
KATEGORI: CY — Chengyu (成语), idiom empat karakter (atau lebih, bila baku).

KOLOM TAMBAHAN (ditambahkan ke kolom umum):
  "jumlah_karakter": angka,
  "struktur": pola singkat saja, mis. "2+2", "1+3", "paralel", "AABB",
  "jenis_asal": "sejarah" (tokoh/peristiwa nyata) | "fabel" (cerita
     perumpamaan dengan tokoh/hewan rekaan) | "sastra" (puisi/prosa) |
     "filsafat" (kitab pemikiran) | "peristiwa" | "lainnya",
  "nuansa": "positif" | "negatif" | "netral"
     (bila punya dua pemakaian berbeda, pilih yang dominan dan jelaskan
      pemakaian lainnya di "catatan"),
  "register": "formal" | "netral" | "sehari-hari",
  "makna_kiasan_lengkap": penjelasan makna kiasan 2–3 kalimat,
  "kapan_dipakai": 1–2 kalimat situasi pemakaian yang tepat,
  "sinonim": [chengyu lain yang mirip, hanzi saja],
  "antonim": [chengyu lain yang berlawanan, hanzi saja],
  "kesalahan_umum": salah paham/salah pakai yang sering terjadi, atau null,
  "padanan_peribahasa_indonesia": peribahasa Indonesia yang setara, atau null
     (isi HANYA bila benar-benar setara; jangan memaksakan)

"asal_usul": ceritakan kisah/sumber klasik (tokoh, zaman, kitab) bila diketahui.
Contoh minimal 3, dengan situasi yang berbeda-beda.
```

### C2. Kode YY — Pepatah rakyat (谚语)

```
KATEGORI: YY — Pepatah rakyat (谚语): ujaran turun-temurun berupa nasihat
atau pengamatan hidup (bukan chengyu empat karakter).

KOLOM TAMBAHAN:
  "jenis": "nasihat_hidup" | "cuaca_pertanian" | "kesehatan" | "hubungan_orang" | "kerja_usaha" | "lainnya",
  "pola_kalimat": pola STRUKTUR tata bahasa saja, mis. "dua klausa sejajar",
     "bila…maka", "pengulangan A…A…" (bukan parafrase makna),
  "makna_kiasan_lengkap": penjelasan TAMBAHAN yang berbeda dari "makna"
     (nuansa, batas pemakaian); bila tidak ada tambahan, null,
  "pesan_moral": 1 kalimat,
  "kapan_dipakai": 1–2 kalimat,
  "versi_lain": [bentuk lain yang dikenal, ATAU pasangan baris/bentuk lengkap
     yang biasa menyertai ucapan itu; hanzi saja]. PERIKSA dahulu; tulis []
     hanya bila kamu yakin tidak ada,
  "daerah_dikenal": "umum" atau nama daerah bila khas,
  "padanan_peribahasa_indonesia": sesuai aturan 13 (sepadan nuansa) atau null,
  "pemakaian_tata_bahasa_menarik": 1 kalimat tentang pola bahasanya yang
     berguna bagi pelajar (mis. 一…就…, 越…越…), atau null
```

### C3. Kode GY — Ungkapan sehari-hari (惯用语)

```
KATEGORI: GY — Ungkapan sehari-hari (惯用语): frasa tetap yang arti
keseluruhannya berbeda dari arti kata-katanya, sering berbentuk
verba + objek (mis. 吃豆腐, 泡汤, 碰钉子, 唱反调).

KOLOM TAMBAHAN:
  "bentuk": "verba_objek" | "frasa_lain",
  "bisa_dipisah": true/false. UJI dengan tiga pola: V+了+O, V+过+O,
     V+了+jumlah/keterangan+(的)+O (mis. 碰了钉子 / 碰了好几次钉子).
     Bila salah satu pola lazim dipakai penutur asli → true.
     Bila SALAH SATU contoh kalimatmu sendiri menyisipkan sesuatu (了, 过, 的,
     jumlah, kata ganti) di antara verba dan objek, bisa_dipisah WAJIB true;
     jangan bertentangan dengan contohmu sendiri,
  "contoh_pemisahan": 1 kalimat bentuk terpisah yang WAJAR didengar penutur
     asli (tulis ulang bila terdengar janggal); null bila bisa_dipisah false,
  "register": "santai" | "netral" | "kasar_hati_hati",
  "nuansa": "positif" | "negatif" | "netral" | "ejekan",
  "makna_kiasan_lengkap": penjelasan TAMBAHAN yang berbeda dari "makna"
     (nuansa, batas pemakaian); bila tidak ada tambahan, null,
  "dialog_mini": [ {"p": "A", "hanzi": "", "pinyin": "", "id": ""},
                   {"p": "B", "hanzi": "", "pinyin": "", "id": ""} ]
     (percakapan 2–4 baris yang memakai ungkapan itu; teks Indonesia
      memakai tanda baca Latin sesuai aturan 16),
  "kesalahan_umum": atau null
Beri tanda "register": "kasar_hati_hati" untuk ungkapan yang kurang sopan.
```

### C4. Kode GE — Kata-kata bijak (格言、名言)

```
KATEGORI: GE — Kata-kata bijak (格言 = maksim/adagium, 名言 = ucapan terkenal).
Utamakan yang bersumber dari karya klasik atau tokoh kuno (Konfusius, Laozi,
Mencius, Zhuangzi, Sunzi, Han Fei, dll.) dan peribahasa bijak tradisional.
Kutipan tokoh modern hanya bila singkat, terkenal, dan atribusi pasti.

KOLOM TAMBAHAN:
  "tokoh": nama (hanzi + pinyin + padanan Indonesia) atau "tidak diketahui",
  "zaman": mis. "Musim Semi dan Gugur", "Dinasti Han", atau null,
  "sumber_karya": judul kitab/karya (hanzi + pinyin + arti), atau null,
  "bab_atau_bagian": mis. "学而篇", atau null,
  "status_atribusi": "pasti" | "umum_dikaitkan" | "tidak_pasti",
     (isi "umum_dikaitkan" bila orang biasa menyebut tokoh itu padahal sumbernya
      tidak terbukti; jangan menyebut "pasti" bila ragu),
  "konteks": 1–2 kalimat latar ucapan: siapa berbicara kepada siapa dan
     dalam hal apa (bila dikenal). JANGAN menyalin "asal_usul"; bila tidak
     ada informasi yang berbeda, null,
  "makna_lengkap": 2–3 kalimat penjelasan isi,
  "penerapan_masa_kini": 1–2 kalimat penerapan pada kehidupan sekarang,
  "kata_sulit_klasik": [ {"hanzi": "", "pinyin": "", "id": "arti dalam konteks kuno"} ]
     (HANYA karakter yang arti atau bacaannya berbeda dari Mandarin modern,
      termasuk karakter pinjam 通假字 dan bacaan khusus; sebutkan bentuk
      modernnya, mis. 女 = 汝 "kamu"). JANGAN menyalin "kata_kunci",
  "terjemah_bebas": terjemahan alami yang LEBIH MENGALIR daripada arti_harfiah;
     bila sama atau nyaris sama dengan arti_harfiah, tulis null
Catatan: dalam teks klasik, "arti_harfiah" boleh diisi terjemahan per frasa,
dan "makna" adalah maksud keseluruhan (tidak boleh sama dengan arti_harfiah;
bila sama, tulis null). Wajib isi "kata_sulit_klasik" bila ada.
Contoh pemakaian (minimal 3) adalah kalimat modern buatanmu; kutipan itu
sendiri tidak boleh menjadi contoh.
```

---

## D. CATATAN UNTUK CLAUDE (saat kurasi nanti; tidak ditempel ke ChatGPT)

Pemeriksaan mesin yang akan dilakukan pada setiap hasil:
- JSON sah; semua kolom umum + kolom kategori ada.
- Jumlah suku kata pinyin = jumlah karakter hanzi.
- Hanzi ganda antar-batch (duplikat) dan terhadap data internet.
- `kata_kunci` dicocokkan ke `app_words.json`; yang tidak ada → daftar terpisah (bukan ditambahkan otomatis).
- `contoh[].hanzi` memuat `hanzi` entri (utuh) — dilaporkan yang tidak.
- `keyakinan = perlu_dicek` dan `status_atribusi ≠ pasti` dipisah untuk ditinjau.
- `tema` hanya dari daftar tetap (22 nilai); di luar daftar → dilaporkan.
- Tidak ada "bú"/"yí"/"yì"(dari 不/一) di pinyin entri maupun contoh.
- `catatan_bunyi` null kecuali berbacaan khusus; tidak memuat kata "prompt"/"aturan"/"sandhi".
- `sumber` hanya salah satu dari 3 nilai; `kata_kunci` tidak berisi kata HSK 1–3.
- Tidak ada ？。，！；： di kolom teks Indonesia (arti, makna, contoh[].id, dialog).
- Tidak ada kolom yang isinya identik dengan kolom lain (makna_kiasan_lengkap/makna, konteks/asal_usul, kata_sulit_klasik/kata_kunci, makna/arti_harfiah).
- `contoh[].hanzi` ≠ `hanzi` (contoh bukan sekadar mengulang entri).
- `kata_kunci[].hanzi` muncul di `hanzi` entri (atau dilaporkan).
- Kombinasi `tema` tidak identik di semua entri satu batch.
- Padanan peribahasa dinilai manual untuk kesepadanan nuansa.
- `bisa_dipisah=false` tidak boleh berdampingan dengan contoh yang menyisipkan sesuatu di antara V dan O.
- `kata_kunci` kosong dilaporkan bila entri memuat kata konkret/khusus; `kata_kunci` HSK 1–3 dilaporkan.
- `terjemah_bebas` identik/nyaris identik dengan `arti_harfiah` dilaporkan.
Nilai manual (sampel acak per batch) untuk: ketepatan arti, kewajaran contoh, kebenaran asal-usul.

---

## E. RIWAYAT REVISI

**v1.1** (dari evaluasi batch CY 01, 29 Nov 2026) — 7 perbaikan:
1. `catatan_bunyi` hanya untuk bacaan khusus; selain itu null (aturan 4).
2. 不 selalu bù, 一 selalu yī, dengan contoh benar dan cek ulang (aturan 4).
3. `padanan_peribahasa_indonesia` hanya peribahasa baku (aturan 13).
4. `sinonim`/`antonim` hanya chengyu/ungkapan baku (aturan 12).
5. `struktur` hanya pola singkat (aturan 15; C1).
6. `sumber` punya 3 nilai yang jelas; bentuk asli kitab disebut (aturan 7).
7. `kata_kunci` hanya kata sulit; `tema` tidak serba-guna; terjemahan contoh tidak monoton (aturan 8, 9, 14).

**v1.2** (dari evaluasi batch YY, GY, GE 01, 29 Nov 2026) — 11 perbaikan:
1. Padanan peribahasa harus sepadan NUANSA; null lebih disukai (aturan 13).
2. `versi_lain` (YY) wajib memeriksa pasangan baris/bentuk lengkap (C2).
3. Contoh pertama tidak boleh sekadar mengulang kutipan (aturan 6; C4).
4. Dilarang menyalin antar-kolom (aturan 17; C2, C3, C4).
5. Tanda baca Latin di teks Indonesia (aturan 16; C3 dialog).
6. Tema dipilih per entri (aturan 9).
7. Cerita populer harus akurat atau "asal-usul tidak diketahui"; sebut lawan bicara kutipan klasik (aturan 18).
8. `bisa_dipisah` diuji dengan 3 pola; `contoh_pemisahan` harus wajar (C3).
9. `pola_kalimat` = struktur tata bahasa, bukan parafrase (C2).
10. `kata_kunci` diambil dari entri sendiri lebih dulu (aturan 8).
11. `kata_sulit_klasik` mencakup karakter pinjam dan bentuk modernnya; `konteks` bukan salinan (C4). Pemeriksaan akhir wajib (aturan 19).
Contoh di prompt sengaja diganti (C3: 吃豆腐, 泡汤, 碰钉子, 唱反调) agar uji ulang adil.

**v1.3** (dari evaluasi batch YY/GY/GE 01b, 29 Nov 2026) — 4 perbaikan; Bagian 1 dinyatakan LULUS:
1. `bisa_dipisah` tidak boleh bertentangan dengan contoh sendiri (C3; aturan 19f).
2. `kata_kunci` diseimbangkan: kata konkret/khusus wajib, kata dasar HSK 1–3 dilarang (aturan 8; 19g).
3. Larangan menyalin diperluas: terjemah_bebas dan parafrase konteks (aturan 17; C4).
4. Pemeriksaan akhir (aturan 19) ditambah butir f dan g.
Hasil uji 01b: 13 dari 15 entri diterima, 0 ditolak.
