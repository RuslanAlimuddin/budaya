# PROMPT PENAMBANGAN BAHAN BUDAYA — BAGIAN 1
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
5. Bahasa Indonesia sehari-hari yang wajar, bukan terjemahan kata-per-kata yang
   kaku dan bukan terjemahan Inggris mentah.
6. Contoh kalimat: buat sendiri, alami, dipakai dalam situasi nyata
   (sekolah, kerja, keluarga, berita, percakapan). Bukan kutipan sastra.
   Setiap contoh punya hanzi, pinyin (aturan nomor 4), dan arti Indonesia.
   Contoh harus MEMUAT entri itu persis (utuh) bila memungkinkan.
7. "sumber": isi "data_internet" bila teks entri berasal dari daftar yang
   diberikan pengguna (MODE ISI), atau "buatan_gpt" bila kamu yang memilih
   dan menyusun. Jangan menulis alamat web kecuali kamu yakin benar;
   kalau tidak, "sumber_ref": null.
8. "kata_kunci": 2–5 kata sulit (bukan semua kata) dengan hanzi, pinyin, arti
   Indonesia. Ini akan dicocokkan dengan kamus aplikasi, jadi tulis dalam
   bentuk kamus (bukan bentuk berimbuhan khusus).
9. "tema": pilih 1–3 dari daftar tetap ini saja:
   keluarga, persahabatan, belajar, kerja, uang, waktu, alam, hewan, makanan,
   kesehatan, emosi, sifat_watak, moral, politik_sejarah, perang_strategi,
   usaha_ketekunan, kehati_hatian, kesombongan_kerendahan, cinta, perjalanan,
   cuaca, lainnya.
10. "tingkat": "pemula" | "menengah" | "lanjut" (sulit-tidaknya bagi pelajar).
11. "keyakinan": "yakin" | "perlu_dicek".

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
Minimal 3 contoh kalimat per entri (lebih banyak lebih baik, sampai 5).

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
  "struktur": pola bagian, mis. "2+2", "1+3", "paralel", "sebab-akibat",
  "jenis_asal": "sejarah" | "fabel" | "sastra" | "filsafat" | "peristiwa" | "lainnya",
  "nuansa": "positif" | "negatif" | "netral",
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
  "pola_kalimat": pola tata bahasanya, mis. "dua klausa sejajar", "bila…maka",
  "makna_kiasan_lengkap": 2–3 kalimat,
  "pesan_moral": 1 kalimat,
  "kapan_dipakai": 1–2 kalimat,
  "versi_lain": [bentuk/ucapan lain yang dikenal, hanzi saja] atau [],
  "daerah_dikenal": "umum" atau nama daerah bila khas,
  "padanan_peribahasa_indonesia": setara atau null,
  "pemakaian_tata_bahasa_menarik": 1 kalimat tentang pola bahasanya yang
     berguna bagi pelajar (mis. 一…就…, 越…越…), atau null
```

### C3. Kode GY — Ungkapan sehari-hari (惯用语)

```
KATEGORI: GY — Ungkapan sehari-hari (惯用语): frasa tetap yang arti
keseluruhannya berbeda dari arti kata-katanya, sering berbentuk
verba + objek (mis. 吃醋, 拍马屁, 走后门, 开夜车).

KOLOM TAMBAHAN:
  "bentuk": "verba_objek" | "frasa_lain",
  "bisa_dipisah": true/false (apakah bagian verba dan objek bisa disisipi,
     mis. 吃醋 → 吃了醋 / 吃他的醋),
  "contoh_pemisahan": 1 contoh bentuk terpisah, atau null,
  "register": "santai" | "netral" | "kasar_hati_hati",
  "nuansa": "positif" | "negatif" | "netral" | "ejekan",
  "makna_kiasan_lengkap": 2–3 kalimat,
  "dialog_mini": [ {"p": "A", "hanzi": "", "pinyin": "", "id": ""},
                   {"p": "B", "hanzi": "", "pinyin": "", "id": ""} ]
     (percakapan 2–4 baris yang memakai ungkapan itu),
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
  "konteks": 1–2 kalimat latar ucapan,
  "makna_lengkap": 2–3 kalimat penjelasan isi,
  "penerapan_masa_kini": 1–2 kalimat penerapan pada kehidupan sekarang,
  "kata_sulit_klasik": [ {"hanzi": "", "pinyin": "", "id": "arti dalam konteks kuno"} ]
     (untuk karakter yang artinya berbeda dari Mandarin modern, mis. 说 = senang),
  "terjemah_bebas": terjemahan alami dalam Indonesia
Catatan: dalam teks klasik, "arti_harfiah" boleh diisi terjemahan per frasa,
dan "makna" adalah maksud keseluruhan. Wajib isi "kata_sulit_klasik" bila ada.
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
Nilai manual (sampel acak per batch) untuk: ketepatan arti, kewajaran contoh, kebenaran asal-usul.
