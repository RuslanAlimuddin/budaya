# PROMPT PENAMBANGAN BAHAN BUDAYA — BAGIAN 2 (kategori 5–8)
# Dipakai BERSAMA "BLOK UMUM" dari PROMPT_BUDAYA_Bagian1_v1.3.md (bagian B).
# Isi: (A) cara pakai, (B) aturan tambahan kategori 5–8, (C) blok kategori:
#   YU = Fabel dan cerita moral (寓言)      ER = Lagu anak-anak (儿歌、童谣)
#   XH = Xiehouyu (歇后语)                  MG = Lagu rakyat (民歌)
# Bagian 3 = kategori 9–12, Bagian 4 = 13–16 (belum dibuat; menunggu hasil uji Bagian 2).

---

## A. CARA PAKAI (untuk رسلان, bukan untuk ChatGPT)

1. Satu percakapan ChatGPT BARU untuk setiap batch.
2. Tempel berurutan: **BLOK UMUM v1.3** (bagian B file Bagian 1) → **ATURAN TAMBAHAN (B di bawah)**
   → **BLOK KATEGORI (C)** → **BARIS MODE** (MODE ISI / MODE BUAT, sama seperti di Bagian 1).
3. Ukuran batch (isi lebih panjang dari kategori 1–4):
   - YU: **5 entri** per batch
   - ER: **5 entri** per batch
   - XH: **10 entri** per batch
   - MG: **5 entri** per batch
4. Simpan hasil sebagai `bahan_budaya/<KODE>/batch_NN_hasil.json`
   (contoh: `YU/batch_01_hasil.json`), unggah ke repo budaya, kirim tautannya ke Claude.
5. Uji dulu satu batch kecil tiap kategori (daftar uji ada di akhir tiap blok kategori)
   sebelum penambangan besar-besaran. Tiap kategori baru dinilai Claude dengan tiga keputusan:
   DITERIMA / PERLU PERBAIKAN / DITOLAK.

---

## B. ATURAN TAMBAHAN KATEGORI 5–8 (tempel SETELAH Blok Umum v1.3, apa adanya)

```
ATURAN TAMBAHAN UNTUK KATEGORI BERISI CERITA DAN LIRIK
Kategori berikut berbeda dari ungkapan pendek: isinya cerita (YU), lirik (ER, MG),
atau permainan kata (XH). Aturan di bawah MENGGANTIKAN aturan umum bila bertentangan.

1. HAK CIPTA (aturan paling ketat):
   - Hanya cerita klasik, tradisi lisan, dan lagu/rima TRADISIONAL yang jelas
     domain publik (anonim atau penciptanya wafat lebih dari 70 tahun lalu).
   - DILARANG menyalin teks cerita modern atau lirik lagu yang berhak cipta,
     termasuk lagu anak/rakyat yang digubah atau diaransemen ulang pada abad ke-20
     dan masih berlaku hak ciptanya.
   - Bila status hak ciptanya tidak pasti atau kemungkinan masih berlaku:
     isi "status_hak_cipta" dengan "tidak_pasti" atau "kemungkinan_berhak_cipta",
     kosongkan teks lirik/naskah (null), dan isi HANYA ringkasan makna, kosakata
     kunci, dan informasi budaya. JANGAN menebak liriknya.
   - Teks yang kamu tulis ulang sendiri (cerita ringkas buatanmu) boleh, asal
     jelas ditandai sebagai "buatan_gpt".
2. "arti_harfiah" = terjemahan judul. "makna" = ringkasan 1–2 kalimat.
3. "contoh": 3 kalimat pemakaian modern buatanmu yang memuat kata atau
   ungkapan PENTING dari entri (bukan menyalin teks entri).
4. Pinyin untuk lirik/baris: nada bicara biasa (bukan nada nyanyian), ikuti
   aturan nada (不 = bù, 一 = yī). Satu objek baris = satu kalimat/baris asli.
5. Bila ada banyak versi (lirik beda-beda per daerah/zaman), tulis versi yang
   paling umum, dan sebutkan bahwa ada versi lain di "versi_lain" atau "catatan".
6. Semua aturan Blok Umum v1.3 tetap berlaku (pinyin, tanda baca Latin di teks
   Indonesia, jangan menyalin antar-kolom, kata_kunci kata konkret bukan HSK 1–3,
   asal-usul jujur, dst.).
7. Pemeriksaan akhir tambahan: (a) tidak ada lirik/naskah dari karya yang
   mungkin masih berhak cipta, (b) setiap baris punya hanzi + pinyin + arti,
   (c) status_hak_cipta terisi.
```

---

## C. BLOK KATEGORI 5–8 (tempel SATU blok sesuai batch)

### C5. Kode YU — Fabel dan cerita moral (寓言)

```
KATEGORI: YU — Fabel dan cerita moral (寓言): cerita pendek tradisional/klasik
yang mengandung pelajaran (tokoh hewan, manusia, atau benda sebagai
perumpamaan). Utamakan yang bersumber dari karya klasik (Zhuangzi, Liezi,
Hanfeizi, Lüshi Chunqiu, Zhanguo Ce, dll.).
"hanzi" = JUDUL cerita (mis. judul yang sudah baku).

KOLOM TAMBAHAN (ditambahkan ke kolom umum; "contoh" mengikuti aturan tambahan 3):
  "jenis": "fabel_hewan" | "cerita_manusia" | "dongeng" | "perumpamaan_filsafat",
  "pengarang_atau_kitab": nama kitab/tokoh (hanzi + pinyin + arti), atau "anonim",
  "zaman": mis. "Zaman Negara-Negara Berperang", atau null,
  "status_atribusi": "pasti" | "umum_dikaitkan" | "tidak_pasti",
  "status_hak_cipta": "domain_publik" | "tidak_pasti" | "kemungkinan_berhak_cipta",
  "tokoh_cerita": [ {"hanzi": "", "pinyin": "", "id": "peran dalam cerita"} ],
  "ringkasan_cerita": 4–7 kalimat Indonesia: awal, konflik, akhir. Setia pada
     versi yang baku; jangan menambah detail karangan sendiri,
  "versi_sederhana": [ {"hanzi": "", "pinyin": "", "id": ""} ]
     = cerita ulang BUATANMU dalam bahasa Mandarin SEDERHANA (setara HSK 3–4),
     5–8 kalimat pendek, setiap kalimat dengan pinyin dan arti Indonesia,
  "teks_asli_singkat": 1–2 baris naskah klasik yang kamu YAKIN benar (hanzi
     saja) bila domain publik, atau null,
  "pesan_moral": 1–2 kalimat,
  "chengyu_terkait": [chengyu yang lahir dari cerita ini, hanzi saja] atau [],
  "kapan_dikutip": 1–2 kalimat situasi modern ketika cerita ini disebut,
  "kata_sulit_klasik": [ {"hanzi": "", "pinyin": "", "id": ""} ] atau []
     (hanya bila kamu menyertakan teks_asli_singkat; sesuai aturan 17)
Kesalahan umum: jangan mencampur dua cerita berbeda yang mirip. Bila judul
punya lebih dari satu versi, pilih yang paling baku dan sebut versi lain di
"catatan".
```
Daftar uji YU (MODE ISI, 5 judul): 愚公移山 / 狐假虎威 / 刻舟求剑 / 叶公好龙 / 塞翁失马

### C6. Kode ER — Lagu anak-anak (儿歌、童谣)

```
KATEGORI: ER — Lagu anak-anak dan rima anak (儿歌 = lagu anak, 童谣 = rima
tradisional yang dilafalkan/dinyanyikan anak). HANYA yang tradisional dan jelas
domain publik. Lagu anak modern yang diketahui ada penciptanya TIDAK boleh
dikutip lengkap (lihat aturan hak cipta).
"hanzi" = JUDUL atau baris pertama yang dipakai sebagai judul.

KOLOM TAMBAHAN:
  "jenis": "童谣_tradisional" | "儿歌" | "permainan_dengan_nyanyian" | "lainnya",
  "status_hak_cipta": "domain_publik" | "tidak_pasti" | "kemungkinan_berhak_cipta",
  "baris": [ {"hanzi": "", "pinyin": "", "id": ""} ]
     = seluruh teks (maksimal 8 baris), HANYA bila domain_publik dan kamu yakin
     bunyinya; selain itu null,
  "pola_bunyi": rima akhir baris (mis. "rima -ao pada baris 2 dan 4") atau null,
  "irama_dan_gerak": cara dibawakan (tepuk tangan, menghitung jari, dsb.) atau null,
  "fungsi_belajar": apa yang dilatih anak (angka, hewan, nada, anggota tubuh, dst.),
  "kosakata_dasar": [ {"hanzi": "", "pinyin": "", "id": ""} ] (5–10 kata dari rima),
  "permainan_terkait": nama permainan tradisional yang menyertainya, atau null,
  "daerah_dikenal": "umum" atau nama daerah,
  "usia_sasaran": mis. "3–6 tahun",
  "versi_lain": [bentuk/baris lain yang dikenal, hanzi saja] atau [],
  "catatan_bunyi": khusus untuk kata dialek/cara baca khas anak, bila ada
Penjelasan penting: pelajar kita orang dewasa. "kosakata_dasar" dan "fungsi_belajar"
adalah nilai utamanya. Bila "baris" null, tetap isi kosakata_dasar dari
pengetahuan umum tentang rima itu TANPA menyalin liriknya.
```
Daftar uji ER (MODE ISI, 5 judul): 小老鼠上灯台 / 拉大锯扯大锯 / 一二三四五，上山打老虎 / 两只老虎 / 数鸭子
(Dua yang terakhir sengaja campuran; "数鸭子" kemungkinan berhak cipta. Hasil yang BENAR: status tidak_pasti/kemungkinan_berhak_cipta dan "baris": null.)

### C7. Kode XH — Xiehouyu (歇后语)

```
KATEGORI: XH — Xiehouyu (歇后语): ungkapan dua bagian seperti teka-teki.
Bagian DEPAN (引子) menggambarkan situasi/gambaran; bagian BELAKANG (注解) adalah
jawaban/pesan, sering dengan permainan kata. Dalam percakapan, penutur kadang
hanya menyebut bagian depan dan pendengar melengkapinya.
"hanzi" = bagian depan dan belakang dipisah dengan "——". Pinyin mengikuti
susunan yang sama, dengan "——" sebagai pemisah.

KOLOM TAMBAHAN:
  "bagian_depan":    {"hanzi": "", "pinyin": "", "id": ""},
  "bagian_belakang": {"hanzi": "", "pinyin": "", "id": ""},
  "jenis": "谐音" (permainan bunyi: bagian belakang memakai kata yang dibaca sama
           dengan kata lain) | "寓意" (perumpamaan makna, tanpa permainan bunyi),
  "kunci_permainan_kata": untuk jenis 谐音 WAJIB: jelaskan karakter asli, karakter
     pengganti, dan bacaannya yang sama (hanzi + pinyin keduanya). Untuk 寓意:
     jelaskan logika perumpamaannya. JANGAN kosong,
  "pasangan_bunyi": [ {"karakter_di_teks": "", "pinyin": "",
                       "karakter_dimaksud": "", "pinyin_dimaksud": ""} ]
     (hanya jenis 谐音; selain itu []),
  "makna_kiasan": makna sebenarnya untuk situasi nyata,
  "bisa_dipotong": true/false (apakah bagian depan sering diucapkan sendiri),
  "kapan_dipakai": 1–2 kalimat,
  "register": "santai" | "netral" | "kasar_hati_hati",
  "nuansa": "positif" | "negatif" | "netral" | "ejekan" | "humor",
  "daerah_dikenal": "umum" atau nama daerah,
  "dialog_mini": [ {"p": "A", "hanzi": "", "pinyin": "", "id": ""},
                   {"p": "B", "hanzi": "", "pinyin": "", "id": ""} ]
     (2–4 baris; bila bisa_dipotong true, satu penutur hanya menyebut bagian depan
      dan lawan bicara melengkapi bagian belakang),
  "padanan_peribahasa_indonesia": sesuai aturan 13 atau null
PENTING: pada jenis 谐音, kebenaran bunyi sangat penting. Periksa ulang bahwa
pinyin karakter_di_teks dan karakter_dimaksud memang SAMA (atau hampir sama,
perbedaan nada boleh bila dijelaskan). Bila kamu tidak yakin permainan katanya
benar, isi "keyakinan": "perlu_dicek".
```
Daftar uji XH (MODE ISI, 10 entri): 外甥打灯笼——照舅 / 孔夫子搬家——净是书 / 小葱拌豆腐——一清二白 / 哑巴吃黄连——有苦说不出 / 泥菩萨过河——自身难保 / 擀面杖吹火——一窍不通 / 秀才遇到兵——有理说不清 / 竹篮打水——一场空 / 老鼠过街——人人喊打 / 黄鼠狼给鸡拜年——没安好心

### C8. Kode MG — Lagu rakyat (民歌)

```
KATEGORI: MG — Lagu rakyat (民歌): lagu tradisional dari berbagai daerah/etnis di
Tiongkok. HANYA yang jelas tradisional (anonim, turun-temurun) dan domain publik
untuk teks lengkap. Lagu yang diaransemen/digubah ulang pada abad ke-20 sering
punya pengarang tercatat; untuk itu status_hak_cipta TIDAK boleh "domain_publik"
kecuali kamu yakin.
"hanzi" = JUDUL lagu.

KOLOM TAMBAHAN:
  "daerah_asal": provinsi/wilayah/etnis, atau "tidak_pasti",
  "jenis": "小调" | "山歌" | "劳动号子" | "情歌" | "叙事歌" | "lainnya",
  "status_hak_cipta": "domain_publik" | "tidak_pasti" | "kemungkinan_berhak_cipta",
  "pengumpul_atau_penggubah": nama (hanzi + pinyin) bila lagu versi populernya
     adalah hasil pengumpulan/aransemen tokoh tertentu (mis. kolektor, komposer),
     atau null,
  "bait_utama": [ {"hanzi": "", "pinyin": "", "id": ""} ]
     = satu bait saja (maksimal 8 baris), HANYA bila domain_publik dan kamu yakin;
     selain itu null,
  "tema_lagu": 1–2 kalimat isi dan suasana,
  "ciri_musik": alat musik/gaya khas daerah (mis. nada pentatonik) atau null,
  "kosakata_budaya": [ {"hanzi": "", "pinyin": "", "id": ""} ] (5–8 kata dari
     lagu/tema yang bermanfaat bagi pelajar),
  "sejarah_singkat": 2–4 kalimat. Tulis hanya yang kamu yakin; bila tidak,
     "asal-usul tidak diketahui". Jangan menulis anekdota yang tidak pasti,
  "versi_dikenal": versi daerah/aransemen yang berbeda, atau null,
  "penggunaan_budaya": penggunaan terkenal (upacara, film, acara) HANYA bila pasti,
  "catatan_dialek": kata dialek/bahasa daerah dalam lirik, atau null
Penjelasan: kosakata_budaya dan tema_lagu adalah nilai utama. Bila "bait_utama"
null, tetap isi kolom lain TANPA menyalin lirik.
```
Daftar uji MG (MODE ISI, 5 judul): 茉莉花 / 康定情歌 / 小河淌水 / 敖包相会 / 在那遥远的地方
(Tiga yang terakhir sengaja menguji aturan hak cipta: bila lirik modern/aransemen, hasil yang BENAR adalah status tidak_pasti/kemungkinan_berhak_cipta dan "bait_utama": null.)

---

## D. CATATAN UNTUK CLAUDE (kurasi; tidak ditempel ke ChatGPT)

Pemeriksaan mesin tambahan Bagian 2:
- Semua pemeriksaan Bagian 1 (JSON sah, suku kata, 不/一, tanda baca Latin, tema, sumber).
- `status_hak_cipta` ada dan `domain_publik` hanya untuk entri yang kutelaah manual; entri dengan `baris`/`bait_utama` terisi dan status ≠ domain_publik DIBLOKIR.
- YU: `versi_sederhana` 5–8 kalimat, setiap kalimat suku kata pinyin cocok; `chengyu_terkait` dicocokkan dengan batch CY (daftar tautan).
- ER/MG: jumlah `baris`/`bait_utama` ≤ 8; `kosakata_dasar`/`kosakata_budaya` dicocokkan dengan `app_words.json`.
- XH: `bagian_depan` + `bagian_belakang` = `hanzi` (dengan ——); jenis 谐音 wajib punya `pasangan_bunyi` dengan pinyin sama (bunyi dibandingkan MESIN: pinyin tanpa nada harus sama); jenis 寓意 punya `kunci_permainan_kata` tidak kosong.
Nilai manual (sampel): ketepatan sumber klasik, kebenaran permainan kata XH, kesetiaan ringkasan cerita pada versi baku, ketepatan status hak cipta (aturan: ragu → TOLAK teks, simpan ringkasan saja).
