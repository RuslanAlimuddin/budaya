# PROMPT PENAMBANGAN BAHAN BUDAYA — BAGIAN 2 (VERSI 2.1) — kategori 5–8
# Dipakai BERSAMA "BLOK UMUM" dari PROMPT_BUDAYA_Bagian1_v1.3.md (bagian B).
# v2.0 = Bagian 2 pertama; v2.1 = revisi dari evaluasi batch_01 (lihat bagian E).
#   YU = Fabel dan cerita moral (寓言)      ER = Lagu anak-anak (儿歌、童谣)
#   XH = Xiehouyu (歇后语)                  MG = Lagu rakyat (民歌)
# Bagian 3 = kategori 9–12, Bagian 4 = 13–16 (belum dibuat; menunggu hasil uji Bagian 2).

---

## A. CARA PAKAI (untuk رسلان, bukan untuk ChatGPT)

1. Satu percakapan ChatGPT BARU untuk setiap batch.
2. Tempel berurutan: **BLOK UMUM v1.3** (bagian B file Bagian 1) → **ATURAN TAMBAHAN (bagian B
   di bawah)** → **BLOK KATEGORI (bagian C)** → **BARIS MODE** (MODE ISI / MODE BUAT, sama
   seperti di Bagian 1).
3. Ukuran batch: YU 5 entri, ER 5 entri, XH 10 entri, MG 5 entri.
4. Simpan hasil sebagai `<KODE>/batch_NN_hasil.json` di repo budaya
   (uji ulang ini: `YU/batch_01b_hasil.json`, `ER/…`, `XH/…`, `MG/…`).
5. Daftar uji ulang = DAFTAR YANG SAMA seperti uji pertama (ada di akhir tiap blok kategori),
   supaya bisa dibandingkan langsung dengan batch_01.

---

## B. ATURAN TAMBAHAN KATEGORI 5–8 (tempel SETELAH Blok Umum v1.3, apa adanya)

```
ATURAN TAMBAHAN UNTUK KATEGORI BERISI CERITA, LIRIK, DAN PERMAINAN KATA
Aturan di bawah MENGGANTIKAN aturan umum bila bertentangan.

1. HAK CIPTA (paling ketat):
   - Boleh ditulis lengkap: cerita klasik, serta rima/lagu TRADISIONAL ANONIM berusia lama
     (turun-temurun, tanpa pencipta tercatat). Anonim berusia lama dianggap
     "domain_publik" MESKI versinya beragam; tulis versi yang PALING UMUM dan
     tandai versi lain di "versi_lain" atau "catatan".
   - DILARANG menyalin teks cerita modern atau lirik lagu yang punya pencipta tercatat
     dan masih berhak cipta (termasuk lagu yang digubah/diaransemen ulang pada abad ke-20).
   - Bila ragu apakah berhak cipta: "status_hak_cipta": "tidak_pasti" atau
     "kemungkinan_berhak_cipta", teks lirik/naskah null, dan isi HANYA makna,
     kosakata, dan informasi budaya. JANGAN menebak lirik.
2. "arti_harfiah" = TERJEMAHAN judul/teks ke bahasa Indonesia. DILARANG menyalin hanzi
   ke kolom ini. "makna" = ringkasan 1–2 kalimat Indonesia.
3. BAHASA: semua kolom penjelasan memakai bahasa INDONESIA. DILARANG kalimat penjelasan
   berbahasa Mandarin. Hanzi hanya sebagai kutipan atau di kolom hanzi.
4. NILAI PILIHAN (enum): nilai seperti "tidak_pasti", "domain_publik", "yakin" HANYA
   boleh ditulis di kolom yang memintanya. DILARANG mengisi kolom teks (makna,
   sejarah_singkat, dll.) dengan nilai pilihan.
5. TEMA (menggantikan daftar tema di Blok Umum): pilih 1–3 dari daftar ini SAJA:
   keluarga, persahabatan, belajar, kerja, uang, waktu, alam, hewan, makanan,
   kesehatan, emosi, sifat_watak, moral, politik_sejarah, perang_strategi,
   usaha_ketekunan, kehati_hatian, kesombongan_kerendahan, cinta, perjalanan,
   cuaca, anak, musik_lagu, bahasa_permainan_kata, budaya_tradisi, cerita_rakyat,
   nasihat_hidup, lainnya.
   Tema dipilih PER ENTRI menurut isinya; DILARANG menyalin kombinasi tema yang sama
   ke semua entri. "lainnya" hanya boleh sendirian.
6. CONTOH ("contoh"): 3 kalimat pemakaian modern buatanmu yang MEMUAT ungkapan/kata
   penting entri secara nyata dalam situasi sehari-hari. DILARANG contoh yang hanya
   menjelaskan atau mendefinisikan entri ("Ungkapan ini dipakai untuk…"), dan
   DILARANG contoh yang tidak memuat ungkapan/kata penting entri.
7. DILARANG komentar meta di dalam data (mis. "di sini", "dalam pemeriksaan ini",
   "sesuai prompt", "tidak dipastikan di sini"). Tulis isinya langsung. Bila tidak tahu,
   tulis "tidak diketahui" atau null.
8. Pinyin untuk lirik/baris: nada bicara biasa (bukan nada nyanyian); aturan nada Blok Umum
   (不 = bù, 一 = yī) berlaku di SEMUA bidang (entri, contoh, baris, dialog, versi sederhana).
9. Semua aturan Blok Umum v1.3 tetap berlaku (pinyin per suku kata, tanda baca Latin di
   teks Indonesia, jangan menyalin antar-kolom, kata_kunci kata konkret bukan HSK 1–3,
   asal-usul jujur, pemeriksaan akhir, dst.).
10. PEMERIKSAAN AKHIR TAMBAHAN sebelum menjawab: (a) tidak ada lirik/naskah dari karya
    yang mungkin berhak cipta, (b) setiap baris punya hanzi + pinyin + arti,
    (c) tidak ada kalimat penjelasan berbahasa Mandarin, (d) tidak ada nilai pilihan di
    kolom teks, (e) tema berbeda-beda per entri dan semuanya dari daftar, (f) setiap contoh
    memuat entri/kata pentingnya, (g) tidak ada komentar meta.
```

---

## C. BLOK KATEGORI 5–8 (tempel SATU blok sesuai batch)

### C5. Kode YU — Fabel dan cerita moral (寓言)

```
KATEGORI: YU — Fabel dan cerita moral (寓言): cerita pendek tradisional/klasik yang
mengandung pelajaran. Utamakan karya klasik (Zhuangzi, Liezi, Hanfeizi, Lüshi Chunqiu,
Zhanguo Ce, Xinxu, Huainanzi, dll.).
"hanzi" = JUDUL cerita (judul baku).

KOLOM TAMBAHAN:
  "jenis": "fabel_hewan" (tokoh UTAMA hewan) | "cerita_manusia" (tokoh utama manusia,
     meski ada unsur ajaib) | "dongeng" (dunia ajaib/dewa) | "perumpamaan_filsafat"
     (cerita sebagai argumen filsafat),
  "pengarang_atau_kitab": nama kitab/tokoh (hanzi + pinyin + arti), atau "anonim",
  "zaman": mis. "Zaman Negara-Negara Berperang". Bila penanggalan kitab diperdebatkan,
     tulis "penanggalan diperdebatkan" dan sebut rentangnya, atau null,
  "status_atribusi": "pasti" | "umum_dikaitkan" | "tidak_pasti",
  "status_hak_cipta": "domain_publik" | "tidak_pasti" | "kemungkinan_berhak_cipta",
  "tokoh_cerita": [ {"hanzi": "", "pinyin": "", "id": "peran dalam cerita"} ],
  "ringkasan_cerita": 4–7 kalimat Indonesia: awal, konflik, akhir. Setia pada versi baku;
     jangan menambah detail karangan sendiri,
  "versi_sederhana": [ {"hanzi": "", "pinyin": "", "id": ""} ]
     = cerita ulang BUATANMU dalam Mandarin SEDERHANA (setara HSK 3–4), 5–8 kalimat
     pendek, tiap kalimat dengan pinyin dan arti Indonesia,
  "teks_asli_singkat": 1–2 baris NASKAH KLASIK ASLI yang kamu YAKIN benar (hanzi saja,
     bukan judul, bukan ringkasan), atau null,
  "pesan_moral": 1–2 kalimat,
  "chengyu_terkait": [chengyu lain yang lahir dari cerita ini, hanzi saja] atau []
     (jangan mengulang judul sendiri bila judulnya sudah chengyu yang sama),
  "kapan_dikutip": 1–2 kalimat situasi modern ketika cerita ini disebut,
  "kata_sulit_klasik": WAJIB bila "teks_asli_singkat" terisi: 2–4 karakter dari teks itu
     yang arti/bacaannya berbeda dari Mandarin modern, masing-masing
     {"hanzi": "", "pinyin": "", "id": "arti klasik; bandingkan arti modern"}.
     [] hanya bila "teks_asli_singkat" null.
"kata_kunci": nama tokoh/tempat/benda khusus; DILARANG kata dasar HSK 1–3 (mis. 好).
Bila judul punya beberapa versi, pilih yang paling baku dan sebut lainnya di "catatan".
```
Daftar uji YU (MODE ISI, 5 judul): 愚公移山 / 狐假虎威 / 刻舟求剑 / 叶公好龙 / 塞翁失马

### C6. Kode ER — Lagu anak-anak (儿歌、童谣)

```
KATEGORI: ER — Lagu anak dan rima anak (儿歌 = lagu anak, 童谣 = rima tradisional yang
dilafalkan/dinyanyikan anak).
"hanzi" = JUDUL atau baris pertama yang dipakai sebagai judul.

KOLOM TAMBAHAN:
  "jenis": "童谣_tradisional" (rima anonim turun-temurun) | "儿歌" (lagu anak, bisa
     bercipta) | "permainan_dengan_nyanyian" (rima yang menyertai gerak/permainan) | "lainnya",
  "status_hak_cipta": "domain_publik" | "tidak_pasti" | "kemungkinan_berhak_cipta"
     (rima tradisional anonim = domain_publik; lagu modern/aransemen = bukan),
  "baris": [ {"hanzi": "", "pinyin": "", "id": ""} ]
     = teks versi PALING UMUM (maksimal 8 baris) bila domain_publik dan kamu yakin
     bunyinya; selain itu null. Variasi lain di "versi_lain",
  "pola_bunyi": rima yang KONKRET (mis. "baris 2 dan 4 berakhir bunyi -ao") atau
     "tidak berima jelas" atau null. DILARANG jawaban samar,
  "irama_dan_gerak": cara dibawakan secara KONKRET (tepuk, hitung jari, dll.) atau null,
  "fungsi_belajar": apa yang dilatih anak (angka, hewan, anggota tubuh, dst.),
  "kosakata_dasar": [ {"hanzi": "", "pinyin": "", "id": ""} ] (5–10 kata dari rima),
  "permainan_terkait": nama permainan tradisional yang menyertainya, atau null,
  "daerah_dikenal": "umum" atau nama daerah,
  "usia_sasaran": mis. "3–6 tahun",
  "versi_lain": [bentuk/baris lain yang dikenal, hanzi saja] atau []
Pelajar kita orang dewasa: "kosakata_dasar" dan "fungsi_belajar" adalah nilai utama.
Untuk lagu modern/berhak cipta, "baris" null dan kosakata tetap diisi dari pengetahuan
umum tentang tema lagunya TANPA menyalin liriknya.
```
Daftar uji ER (MODE ISI, 5 judul): 小老鼠上灯台 / 拉大锯扯大锯 / 一二三四五，上山打老虎 / 两只老虎 / 数鸭子
(Hasil yang BENAR: tiga rima tradisional pertama berstatus domain_publik dengan "baris" terisi versi paling umum; dua yang terakhir "baris": null.)

### C7. Kode XH — Xiehouyu (歇后语)

```
KATEGORI: XH — Xiehouyu (歇后语): ungkapan dua bagian seperti teka-teki. Bagian DEPAN
(引子) menggambarkan situasi; bagian BELAKANG (注解) adalah jawaban/pesan, sering dengan
permainan kata. Dalam percakapan, penutur kadang hanya menyebut bagian depan.
"hanzi" = bagian depan dan belakang dipisah "——". Pinyin mengikuti susunan yang sama,
dengan "——" sebagai pemisah.

KOLOM TAMBAHAN (SEMUA harus terisi dengan isi nyata, bukan kalimat pengisi):
  "arti_harfiah": TERJEMAHAN Indonesia seluruh ungkapan, bagian depan lalu bagian
     belakang dipisah tanda " — " (bukan menyalin hanzi),
  "bagian_depan":    {"hanzi": "", "pinyin": "", "id": "TERJEMAHAN bagian depan"},
  "bagian_belakang": {"hanzi": "", "pinyin": "", "id": "TERJEMAHAN bagian belakang"},
  "jenis": "谐音" (ada permainan bunyi) | "寓意" (perumpamaan makna tanpa permainan bunyi),
     CARA MENENTUKAN: periksa SETIAP karakter di bagian belakang (dan bagian depan);
     bila ada karakter yang dibaca SAMA dengan karakter lain yang memberi makna kedua →
     "谐音". Bila tidak ada → "寓意". Jangan menebak: periksa karakter satu per satu,
  "kunci_permainan_kata": dalam BAHASA INDONESIA. Untuk 谐音: jelaskan karakter asli,
     karakter yang dimaksud, dan bacaannya yang sama (hanzi + pinyin keduanya). Untuk 寓意:
     jelaskan logika perumpamaannya. DILARANG kosong,
  "pasangan_bunyi": [ {"karakter_di_teks": "", "pinyin": "",
                       "karakter_dimaksud": "", "pinyin_dimaksud": ""} ]
     (jenis 谐音 saja; selain itu []),
  "makna_kiasan": makna sebenarnya untuk situasi nyata, dalam Indonesia,
  "bisa_dipotong": true/false. Nilai PER ENTRI (apakah bagian depan lazim diucapkan
     sendiri dan pendengar memahami bagian belakangnya),
  "kapan_dipakai": 1–2 kalimat situasi, dalam Indonesia,
  "register": "santai" | "netral" | "kasar_hati_hati",
  "nuansa": "positif" | "negatif" | "netral" | "ejekan" | "humor",
  "daerah_dikenal": "umum" atau nama daerah,
  "dialog_mini": 2–4 baris percakapan ALAMI dan UNIK untuk entri ini, memakai ungkapan
     itu dalam situasi nyata (BUKAN percakapan "tahukah kamu kelanjutannya?"); tiap baris
     {"p": "A"/"B", "hanzi": "", "pinyin": "", "id": "terjemahan nyata"}.
     Bila bisa_dipotong true, boleh satu penutur hanya menyebut bagian depan dan lawan
     bicara menanggapi dengan makna belakangnya,
  "padanan_peribahasa_indonesia": sesuai aturan 13 Blok Umum atau null
"contoh" (3 kalimat): masing-masing MEMUAT bagian depan atau seluruh ungkapan dalam
kalimat yang nyata, atau kata kunci belakangnya dipakai langsung bila ungkapan itu
dikutip. DILARANG kalimat definisi.
PENTING untuk 谐音: periksa bahwa pinyin karakter_di_teks dan karakter_dimaksud sama
(beda nada boleh bila dijelaskan). Bila ragu, isi "keyakinan": "perlu_dicek".
```
Daftar uji XH (MODE ISI, 10 entri): 外甥打灯笼——照舅 / 孔夫子搬家——净是书 / 小葱拌豆腐——一清二白 / 哑巴吃黄连——有苦说不出 / 泥菩萨过河——自身难保 / 擀面杖吹火——一窍不通 / 秀才遇到兵——有理说不清 / 竹篮打水——一场空 / 老鼠过街——人人喊打 / 黄鼠狼给鸡拜年——没安好心

### C8. Kode MG — Lagu rakyat (民歌)

```
KATEGORI: MG — Lagu rakyat (民歌): lagu tradisional dari berbagai daerah/etnis di Tiongkok.
Teks lengkap HANYA untuk lagu anonim tradisional yang jelas domain publik. Lagu yang
diaransemen/digubah ulang pada abad ke-20 sering punya tokoh tercatat; untuk itu
status_hak_cipta TIDAK boleh "domain_publik" kecuali kamu yakin.
"hanzi" = JUDUL lagu.

KOLOM TAMBAHAN (tiap kolom hanya berisi isi yang SESUAI namanya):
  "makna": ringkasan 1–2 kalimat tentang isi dan suasana lagu (BUKAN kode status),
  "daerah_asal": provinsi/wilayah/etnis, atau "tidak diketahui",
  "jenis": "小调" | "山歌" | "劳动号子" | "情歌" | "叙事歌" | "lainnya",
  "status_hak_cipta": "domain_publik" | "tidak_pasti" | "kemungkinan_berhak_cipta",
  "pengumpul_atau_penggubah": NAMA tokoh (hanzi + pinyin + perannya, mis. "pengumpul",
     "pengaransemen", "pencipta") bila versi populernya terkait tokoh tertentu dan kamu
     yakin; selain itu null. Kalimat penjelasan panjang DILARANG di kolom ini
     (pindahkan ke "sejarah_singkat"),
  "bait_utama": [ {"hanzi": "", "pinyin": "", "id": ""} ]
     = satu bait (maksimal 8 baris) HANYA bila domain_publik dan kamu yakin; selain itu null,
  "tema_lagu": 1–2 kalimat isi dan suasana,
  "ciri_musik": gaya musik umum yang kamu YAKIN (tangga nada, alat musik khas, tempo, gaya
     vokal), atau "tidak diketahui",
  "kosakata_budaya": [ {"hanzi": "", "pinyin": "", "id": ""} ] (5–8 kata bermanfaat
     dari tema lagu; hindari kata dasar HSK 1–3),
  "sejarah_singkat": 2–4 kalimat yang kamu yakin; bila tidak, "asal-usul tidak diketahui".
     Tempat penjelasan tentang pengumpulan/aransemen/versi populer,
  "versi_dikenal": versi/aransemen yang berbeda, KONKRET (siapa/kapan) bila kamu yakin;
     selain itu null,
  "penggunaan_budaya": penggunaan terkenal (upacara, film, acara) HANYA bila pasti;
     selain itu null. BUKAN tempat nama tokoh,
  "catatan_dialek": kata dialek/bahasa daerah dalam lirik, atau null
Nilai utama: "makna", "tema_lagu", "kosakata_budaya", dan "sejarah_singkat". Bila
"bait_utama" null, tetap isi kolom lain TANPA menyalin lirik.
```
Daftar uji MG (MODE ISI, 5 judul): 茉莉花 / 康定情歌 / 小河淌水 / 敖包相会 / 在那遥远的地方
(Lagu modern/aransemen: "bait_utama" null, status bukan domain_publik. Yang BENAR juga: "makna" berisi ringkasan, bukan kode.)

---

## D. CATATAN UNTUK CLAUDE (kurasi; tidak ditempel ke ChatGPT)

Pemeriksaan mesin tambahan Bagian 2 (selain pemeriksaan Bagian 1):
- `tema` hanya dari 28 nilai (22 lama + anak, musik_lagu, bahasa_permainan_kata, budaya_tradisi, cerita_rakyat, nasihat_hidup); kombinasi tidak identik di semua entri.
- `makna`/`sejarah_singkat`/`tema_lagu` tidak boleh sama dengan nilai enum (tidak_pasti, domain_publik, kemungkinan_berhak_cipta, yakin, perlu_dicek).
- `arti_harfiah` ≠ `hanzi` (tidak boleh salinan hanzi).
- Tidak ada kalimat berbahasa Mandarin di kolom Indonesia (deteksi blok hanzi panjang di kolom teks).
- `status_hak_cipta` ≠ domain_publik dengan `baris`/`bait_utama` terisi → DIBLOKIR.
- YU: `teks_asli_singkat` ≠ `hanzi` (bukan judul); `kata_sulit_klasik` terisi bila teks asli terisi; `versi_sederhana` 5–8 kalimat dengan suku kata cocok.
- ER: `baris` ≤ 8; status domain_publik dinilai manual; `kosakata_dasar` dicocokkan dengan `app_words.json`.
- XH: `bagian_depan.id` dan `bagian_belakang.id` bukan kalimat pengisi (daftar kalimat pengisi dari batch_01 dipakai sebagai pola penolakan); `dialog_mini` tidak identik antar entri; setiap `contoh` memuat bagian depan/belakang; 谐音 punya `pasangan_bunyi` dengan pinyin tanpa nada sama.
- MG: `pengumpul_atau_penggubah` pendek (nama), bukan kalimat panjang; `ciri_musik` tidak kosong semua.
Nilai manual (sampel): ketepatan sumber klasik, kebenaran permainan kata XH, kesetiaan ringkasan cerita, ketepatan status hak cipta (ragu → blokir teks, simpan makna saja).

---

## E. RIWAYAT REVISI

**v2.1** (dari evaluasi batch_01 YU/ER/XH/MG, 30 Nov 2026) — perbaikan:
1. Daftar tema diperluas (anak, musik_lagu, bahasa_permainan_kata, budaya_tradisi, cerita_rakyat, nasihat_hidup) (aturan tambahan 5).
2. XH: `arti_harfiah` dan terjemah depan/belakang wajib nyata; `dialog_mini` unik dan alami; `contoh` harus memuat ungkapan; penjelasan wajib Indonesia; cara menentukan 谐音 vs 寓意 per karakter (C7; aturan tambahan 2, 3, 6).
3. MG: tiap kolom hanya berisi isi yang sesuai nama; `makna` bukan kode status; `pengumpul_atau_penggubah` = nama; `ciri_musik` diisi bila yakin (C8; aturan tambahan 4).
4. YU: `teks_asli_singkat` = baris naskah asli, bukan judul; `kata_sulit_klasik` wajib bila ada; definisi `jenis`; catatan penanggalan diperdebatkan (C5).
5. ER: rima tradisional anonim = domain publik, tulis versi paling umum; `pola_bunyi`/`irama_dan_gerak` konkret (aturan tambahan 1; C6).
6. Larangan komentar meta, nilai enum di kolom teks, dan kalimat penjelasan berbahasa Mandarin (aturan tambahan 3, 4, 7).
Contoh jawaban uji tidak dimasukkan ke dalam prompt supaya uji ulang adil.
