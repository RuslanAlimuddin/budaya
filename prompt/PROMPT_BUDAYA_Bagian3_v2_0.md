# PROMPT PENAMBANGAN BAHAN BUDAYA — BAGIAN 3 (VERSI 2.0) — kategori 9–12
# Dipakai BERSAMA "BLOK UMUM" dari PROMPT_BUDAYA_Bagian1_v1.3.md (bagian B) DAN
# "ATURAN TAMBAHAN v2.2" dari PROMPT_BUDAYA_v2_2_tambahan.md (poin 11–18, WAJIB).
#   TK = Teka-teki dan permainan bahasa (谜语/文字游戏, termasuk 绕口令 dan 对联)
#   FL = Filsafat Tiongkok (中国哲学, semua aliran)
#   SM = Simbol dan kepercayaan keberuntungan (吉祥文化)
#   FT = Festival dan tradisi (传统节日)
# Bagian 4 = kategori 13–16 (belum dibuat; menunggu hasil uji Bagian 3).

---

## A. CARA PAKAI (untuk رسلان, bukan untuk ChatGPT)

1. Satu percakapan ChatGPT BARU untuk setiap batch.
2. Tempel berurutan: **BLOK UMUM v1.3** (bagian B file Bagian 1) → **ATURAN TAMBAHAN v2.2**
   (poin 11–18, dari PROMPT_BUDAYA_v2_2_tambahan.md) → **ATURAN TAMBAHAN KHUSUS Bagian 3**
   (bagian B di bawah) → **BLOK KATEGORI** (bagian C, satu sesuai batch) → **BARIS MODE**
   (MODE ISI / MODE BUAT, sama seperti Bagian 1/2).
3. Ukuran batch UJI PERTAMA (pengecualian per kategori, WAJIB diikuti persis):
   - **TK: 7 entri** (satu per jenis — 字谜/谐音谜/数字谜/物谜/灯谜/绕口令/对联), supaya
     seluruh skema TK teruji sekaligus.
   - **FL, SM, FT: 5 entri** masing-masing (sesuai Daftar Uji di bagian C).
   Untuk batch PRODUKSI (setelah uji pertama lolos), keempat kategori memakai 5 entri per
   batch; isi tiap entri lebih panjang dari Bagian 1/2. Catatan: bisa diperbesar (mis.
   8–10) pada kesempatan lain bila kualitasnya tetap terjaga dengan batch lebih besar.
4. Simpan hasil sebagai `<KODE>/batch_NN_hasil.json` di repo budaya; uji ulang:
   `<KODE>/batch_NNb_hasil.json`.
5. Setiap kategori diuji dengan SATU batch kecil sesuai ukuran di poin 3 (TK=7, FL/SM/FT=5
   entri dari daftar uji di bawah) sebelum penambangan besar-besaran dimulai. Daftar uji
   ulang = DAFTAR YANG SAMA seperti uji pertama; jawaban uji TIDAK dimasukkan ke dalam
   prompt.

---

## B. ATURAN TAMBAHAN KHUSUS BAGIAN 3 (tempel SETELAH Blok Umum + v2.2, apa adanya)

```
ATURAN TAMBAHAN UNTUK KATEGORI TEKA-TEKI, FILSAFAT, SIMBOL, DAN FESTIVAL
Aturan di bawah MENGGANTIKAN aturan umum bila bertentangan.

1. TEMA: pilih 1–3 dari daftar 28 nilai ini SAJA (menggantikan daftar tema Blok Umum):
   keluarga, persahabatan, belajar, kerja, uang, waktu, alam, hewan, makanan,
   kesehatan, emosi, sifat_watak, moral, politik_sejarah, perang_strategi,
   usaha_ketekunan, kehati_hatian, kesombongan_kerendahan, cinta, perjalanan,
   cuaca, anak, musik_lagu, bahasa_permainan_kata, budaya_tradisi, cerita_rakyat,
   nasihat_hidup, lainnya.
   Tema dipilih PER ENTRI menurut isinya; DILARANG menyalin kombinasi tema yang sama
   ke semua entri. "lainnya" hanya boleh sendirian.
2. HAK CIPTA: kutipan teks KLASIK (dari kitab berusia ratusan tahun, mis. 论语, 道德经,
   孙子兵法) boleh ditulis LENGKAP dalam bahasa Mandarin (hanzi) karena domain publik.
   TERJEMAHAN Indonesia-nya WAJIB terjemahanmu SENDIRI, bukan salinan dari terjemahan
   penerbit/penulis modern tertentu yang mungkin berhak cipta. Legenda/cerita rakyat
   ditulis sebagai "versi populer", bukan versi satu penulis modern tertentu.
3. NADA DESKRIPTIF UNTUK KEPERCAYAAN: bagian yang menyangkut keberuntungan/kepercayaan
   rakyat (khusus SM) ditulis dengan nada MENJELASKAN, bukan menganjurkan atau menilai
   benar/salah. Tandai eksplisit sebagai "kepercayaan populer" di kolom yang diminta.
4. TANGGAL FESTIVAL (khusus FT): gunakan kalender sesuai DASAR penetapan waktu festival.
   (a) Jika festival ditetapkan pada HARI TERTENTU dalam kalender lunar Tiongkok, isi
       "tanggal_lunar" dengan format baku, mis. "正月初一", "五月初五", "八月十五".
   (b) Jika festival mengikuti BULAN/PERIODE lunar tetapi hari perayaannya dipilih
       secara lokal atau berubah-ubah (mis. "阴历五月中下旬择日"), isi
       "tanggal_lunar": null karena tidak ada tanggal-hari baku yang dapat ditulis tanpa
       mengarang. Di "catatan", tulis bulan/periode lunar, jelaskan bahwa hari dipilih
       secara lokal, dan sebutkan wilayah/komunitas yang terdokumentasi. Jika ada tanggal
       sipil modern yang ditetapkan untuk perayaan bersama, jelaskan terpisah sebagai
       praktik modern; jangan menyamakannya dengan tanggal tradisional.
   (c) Festival yang ditentukan oleh istilah matahari (节气), khususnya 清明节, WAJIB
       mengisi "tanggal_lunar": null; isi "tanggal_masehi_kira_kira" dengan rentang sesuai
       dan jelaskan dasar mataharinya di "catatan".
   (d) Festival yang mengikuti kalender etnis/lokal berbeda dari kalender lunar Tiongkok
       (mis. kalender Dai atau Tibet) WAJIB mengisi "tanggal_lunar": null; tuliskan nama
       kalender, tanggal/periode lokal bila tersedia, serta alasan null di "catatan".
   Jangan memaksakan tanggal lunar Tiongkok untuk kasus (b), (c), atau (d).
5. ADAT DAERAH (khusus FT): adat/makanan yang berbeda per daerah WAJIB disebut nama
   daerahnya eksplisit (mis. "di selatan Tiongkok... sedangkan di utara..."); DILARANG
   menulis satu adat daerah seolah berlaku umum di seluruh Tiongkok.
6. ATRIBUSI FILSAFAT (khusus FL): bedakan tegas makna ASLI/klasik suatu konsep dari
   tafsir modern atau tafsir aliran lain (mis. Neo-Konfusianisme menafsirkan ulang
   konsep klasik); kolom yang membahas ini WAJIB menyebut keduanya secara terpisah bila
   berbeda, bukan mencampurnya jadi satu kalimat.
7. ISTILAH TEKNIS DIJELASKAN: istilah klasik yang dipakai (mis. nama aliran, nama kitab,
   istilah 对仗, dsb.) WAJIB dijelaskan singkat dalam Indonesia saat pertama disebut dalam
   suatu entri, bukan diasumsikan sudah diketahui pembaca.
8. VERIFIKASI JAWABAN (khusus TK): untuk jenis yang punya jawaban tunggal (字谜/谐音谜/
   数字谜/物谜/灯谜), jawaban WAJIB benar secara logika dan dapat diverifikasi langkah
   demi langkah; DILARANG membuat teka-teki dengan jawaban yang dipaksakan.
9. KONTEKS 灯谜 (khusus TK): setiap entri berjenis "灯谜" WAJIB mengisi field "catatan"
   dengan keterangan bahwa teka-teki ini termasuk tradisi Festival Lentera (元宵节); JANGAN
   menaruh keterangan ini di "konteks_pemakaian" (field itu khusus 对联).
10. PEMERIKSAAN AKHIR TAMBAHAN sebelum menjawab: (a) tidak ada terjemahan yang disalin dari
   sumber berhak cipta tertentu, (b) kolom kepercayaan (SM) bernada deskriptif dan
   bertanda "kepercayaan populer", (c) tanggal FT dalam format lunar, (d) adat daerah FT
   disebut nama daerahnya, (e) tema berbeda-beda per entri dan dari daftar 28, (f) jawaban
   TK benar dan bisa diverifikasi, (g) istilah teknis dijelaskan, (h) semua poin v2.2
   (11–18) terpenuhi, (i) entri 灯谜 punya "catatan" berisi konteks Festival Lentera.
```

---

## C. BLOK KATEGORI 9–12 (tempel SATU blok sesuai batch)

### C9. Kode TK — Teka-teki dan permainan bahasa (谜语/文字游戏)

```
KATEGORI: TK — Teka-teki dan permainan bahasa. Mencakup SEMUA tujuh jenis berikut:
字谜 (teka-teki karakter, jawaban = satu karakter), 谐音谜 (teka-teki homofon berupa
kata/kalimat, jawaban = idiom/kata lewat bunyi sama; BUKAN teka-teki angka — lihat 数字谜),
数字谜 (teka-teki angka, jawaban lewat permainan bunyi/operasi angka, mis. 9999),
物谜 (tebak benda), 灯谜 (teka-teki lentera, format serupa 字谜/谐音谜/数字谜 tapi tradisi
Festival Lentera), 绕口令 (pelintir lidah, TIDAK punya jawaban), 对联 (kuplet berpasangan,
TIDAK punya jawaban).
"hanzi" = teks teka-teki/pelintir lidah/kuplet itu sendiri (untuk 对联: baris atas dan
bawah digabung dengan tanda "；" di antaranya; untuk 绕口令: seluruh teks pelintir lidah).

KOLOM TAMBAHAN:
  "jenis": "字谜" | "谐音谜" | "数字谜" | "物谜" | "灯谜" | "绕口令" | "对联",

  SEMUA field di bawah ini WAJIB ada di setiap entri (JSON key tetap muncul); nilainya
  diisi null atau [] sesuai TABEL NILAI FIELD PER JENIS persis di bawah skema ini —
  DILARANG mengubah bentuknya sendiri (mis. string kosong "" sebagai pengganti null).

  "soal": HANYA untuk jenis yang memang punya "soal" terpisah dari jawaban (字谜/谐音谜/
     数字谜/物谜/灯谜) — teks teka-teki yang dibacakan, sama dengan "hanzi" bila satu
     baris. Untuk 绕口令 dan 对联: WAJIB null — teksnya SUDAH lengkap di "hanzi" (绕口令)
     atau di "lian_atas"/"lian_bawah" (对联), jadi "soal" tidak perlu mengulangnya,
  "jawaban": TIPE = objek {"hanzi": "", "pinyin": "", "id": "arti jawaban"} ATAU null
     (null HANYA untuk 绕口令/对联, sesuai TABEL NILAI FIELD PER JENIS di bawah),
  "sumber_verifikasi": TIPE = string ATAU null (null HANYA untuk 绕口令/对联). Isi string:
     pembuktian eksplisit mengapa jawaban benar (untuk 数字谜: operasi
     matematis + penjelasan bagaimana operasi itu mengarah ke SETIAP karakter jawaban,
     bukan hanya sebagian; untuk 谐音谜/灯谜 bila lewat bunyi: bukti bunyi sama; untuk
     字谜/物谜: bukti logika bentuk/makna). DILARANG menetapkan jawaban hanya karena "umum
     diketahui" tanpa pembuktian tertulis ini. KHUSUS 数字谜: bila jawaban adalah idiom
     yang memang KONVENSIONAL dikenal untuk pola angka itu tetapi operasi matematisnya
     TIDAK bisa menjelaskan semua karakter idiom secara utuh, tulis penjelasan sejauh yang
     bisa dibuktikan DAN tulis "keyakinan": "perlu_dicek" — JANGAN menulis seolah
     pembuktian itu lengkap padahal tidak,
  "keyakinan": "yakin" | "perlu_dicek" (tulis "perlu_dicek" dan jelaskan keraguan di
     "catatan" bila kamu tidak yakin jawabannya benar; JANGAN memaksakan satu jawaban),
  "penjelasan_logika": uraian LANGKAH DEMI LANGKAH (dalam Indonesia) mengapa jawaban itu
     benar,
  "komponen_karakter": [ {"komponen": "", "peran": "ditambah" | "dikurangi" | "digabung",
     "hanzi_hasil": ""} ] (bagaimana komponen membentuk karakter jawaban),
  "petunjuk_bertahap": [2–3 petunjuk dari samar ke jelas, tiap petunjuk string Indonesia],
  "tingkat_kesulitan": "mudah" | "sedang" | "sulit",
  "bunyi_sulit": [ {"bunyi": "mis. sh vs s", "contoh_kata": "hanzi dari teks ini"} ]
     (pasangan bunyi yang dilatih: sh/s, zh/z, l/n, dst.),
  "fungsi_latihan": apa yang dilatih (pelafalan bunyi tertentu, kecepatan bicara, dst.),
  "lian_atas": {"hanzi": "", "pinyin": ""},
  "lian_bawah": {"hanzi": "", "pinyin": ""},
  "heng_pi": {"hanzi": "", "pinyin": ""} (papan horizontal, tidak selalu ada). Bila heng_pi ditambahkan sebagai pelengkap editorial dan bukan bagian yang tercatat pada sumber pasangan utama, nyatakan hal itu di "catatan"; jangan mengatribusikannya kepada sumber pasangan utama,
  "pola_pasangan": penjelasan 对仗 dalam Indonesia (kelas kata, makna lawan/sejalan, nada),
  "konteks_pemakaian": HANYA untuk 对联 (mis. "ditempel di pintu saat Tahun Baru Imlek");
     untuk jenis lain field ini WAJIB null sesuai tabel — field ini BUKAN tempat konteks
     tradisi 灯谜. Konteks tradisi Festival Lentera untuk 灯谜 WAJIB ditulis di "catatan"
     (field umum dari Blok Umum), bukan di "konteks_pemakaian"; SATU tempat ini saja yang
     dipakai untuk konteks 灯谜, supaya tidak ada dua field yang bertentangan,

"kata_kunci": kata/istilah sulit atau khas budaya; DILARANG kata dasar HSK 1–3.
```

TABEL NILAI FIELD PER JENIS (ikuti PERSIS; "–" berarti field itu tidak ada hubungannya
dengan jenis ini dan WAJIB diisi null, atau [] bila field berbentuk larik):

| Field               | 字谜/物谜/灯谜 | 谐音谜/数字谜 | 绕口令 | 对联 |
|---|---|---|---|---|
| soal                | isi          | isi          | –(null) | –(null) |
| jawaban             | isi          | isi          | null    | null    |
| sumber_verifikasi   | isi          | isi (WAJIB)  | null    | null    |
| keyakinan           | isi          | isi          | null    | null    |
| penjelasan_logika   | isi          | isi          | null    | null    |
| komponen_karakter   | [] (isi hanya bila 字谜) | [] | [] | [] |
| petunjuk_bertahap   | isi          | isi          | []      | []      |
| tingkat_kesulitan   | isi          | isi          | null    | null    |
| bunyi_sulit         | []           | []           | isi     | []      |
| fungsi_latihan      | null         | null         | isi     | null    |
| lian_atas           | null         | null         | null    | isi     |
| lian_bawah          | null         | null         | null    | isi     |
| heng_pi             | null         | null         | null    | isi atau null |
| pola_pasangan       | null         | null         | null    | isi     |
| konteks_pemakaian   | null         | null         | null    | isi     |
Daftar uji TK (MODE ISI, 7 entri — satu per jenis, supaya seluruh skema teruji; setiap
entri berjawaban diberi tautan sumber yang mendukung klasifikasi DAN jawabannya, bukan
sekadar diklaim "sudah diverifikasi"):
1. 字谜: 人靠树下乘凉（打一字）
2. 谐音谜: 增加十两（打一城市）
3. 数字谜: 9999（打一成语）
4. 物谜: 麻屋子，红帐子，里面住着白胖子（打一食物）
5. 灯谜: 一箭穿心（打一字）
6. 绕口令: 四是四，十是十
7. 对联: 春回大地；福满人间，横批：欢度春节

(Jawaban acuan, sumber, DAN tingkat keyakinan Claude sendiri — ChatGPT WAJIB tetap menulis
pembuktiannya sendiri di "sumber_verifikasi", bukan sekadar meniru daftar ini; Claude
MENILAI MANUAL hasil ChatGPT terhadap catatan di bawah ini saat kurasi, bukan mencocokkan
otomatis:
1. 休 (人+木=休, orang bersandar pada pohon) — yakin. Sumber yang menampilkan teka-teki
   sejenis beserta jawaban dan penjelasan bentuk:
   https://jingyan.baidu.com/article/e52e36151707da01c70c5128.html
   Bentuk karakter 休 terdiri dari 亻 (orang) dan 木 (pohon); jangan mengklaim bahwa
   sumber tersebut membuktikan sejarah asal aksara di luar penjelasan yang dicantumkan.
2. 天津 (Tiānjīn). Mekanisme: "增加十两" = "添十两" = "添一斤" = "添斤" (tiān jīn), yang
   bunyinya sama dengan nama kota "天津" (Tiānjīn) — ini teka-teki 谐音 (permainan bunyi),
   bukan teka-teki bentuk karakter. Sumber 每日頭條, "謎語、制謎與猜射技巧",
   https://kknews.cc/zh-tw/news/x3rvg2o.html, menjelaskan contoh ini melalui metode
   直諧法 (homofon langsung). Sumber Sohu,
   https://www.sohu.com/a/523005350_121124015, juga menyebut format teka-teki ini sebagai
   梨花格. Kedua istilah tersebut merujuk pada aspek klasifikasi yang berbeda dalam
   sumber masing-masing; jangan memaksakan satu istilah menghapus yang lain. Data boleh
   menjelaskan keduanya dengan atribusi sumber yang tepat. Yakin untuk pasangan jawaban
   天津 dan mekanisme 添斤 ~ 天津.
3. 万无一失 (jawaban yang tercatat untuk 9999 dalam kompilasi teka-teki angka:
   https://ks3-cn-beijing.ksyun.com/attachment/eb3ebabf8764c549d96ca96e34f3a087#page=63
   Sumber tersebut mencantumkan pasangan 9999（成语）→万无一失. CATATAN PENTING: sumber
   membuktikan bahwa pasangan ini tercatat, tetapi tidak memberikan derivasi lengkap
   karakter demi karakter. Hubungan 9999 = 10000−1 hanya menunjukkan "万" dikurangi "一";
   itu BELUM membuktikan bagaimana operasi menghasilkan seluruh empat karakter idiom
   (termasuk "无" dan "失"). ChatGPT WAJIB menyatakan keterbatasan ini dan memakai
   "keyakinan": "perlu_dicek", kecuali menemukan penjelasan penuh yang dapat diverifikasi.
   Jangan mengarang derivasi agar jawaban tampak terbukti.
4. 花生 — yakin, versi teka-teki "麻屋子，红帐子，里面住着白胖子" terdokumentasi dalam
   sumber berikut:
   - Asosiasi Sastra dan Seni Rakyat Tiongkok (CFLAS):
     https://www.cflas.com.cn/resource//uploads/docs/20190722/9577a21d7c7945daa5f4061aa5ff6809.pdf
   - CCTV 科教台:
     https://kejiao.cntv.cn/2013/12/12/ARTI1386828602788725_4.shtml
   Keduanya mencantumkan teka-teki dan jawaban 花生. Penjelasan kulit luar, selaput merah,
   dan biji putih adalah interpretasi petunjuk; jangan mengklaim rincian itu sebagai
   penjelasan sumber bila sumber hanya mencantumkan pasangan teka-teki-jawaban.
5. 必 (心 ditembus oleh 丿/anak panah membentuk karakter 必). Rujukan jawaban:
   https://www.italki.com/en/article/805
   https://chinese-forums.com/forums/topic/14419-chinese-riddles
   Sumber konteks 元宵节 (Festival Lentera) yang lebih eksplisit:
   https://www.huayuworld.org/upload/eBookstore/PDF/%E7%AC%AC%E4%BA%8C%E8%AA%9E%E8%A8%80%E6%95%99%E6%9D%90/080.%E5%AD%B8%E8%8F%AF%E8%AA%9E%E5%90%91%E5%89%8D%E8%B5%B0%E7%AC%AC%E4%B9%9D%E5%86%8A-%E6%95%99%E5%B8%AB%E6%89%8B%E5%86%8A.pdf
   Sumber pendukung ini menunjukkan contoh tersebut digunakan dalam aktivitas pengajaran
   bertema 元宵节; jangan menggeneralisasikannya sebagai bukti bahwa seluruh praktik 灯谜
   selalu seragam secara historis. Field "catatan" WAJIB menyebut konteks sesuai aturan B.9.
6. Tidak ada jawaban (绕口令; melatih pembeda bunyi "si" dan "shi").
7. Tidak ada jawaban (对联).)

### C10. Kode FL — Filsafat Tiongkok (中国哲学)

```
KATEGORI: FL — Filsafat Tiongkok klasik. Mencakup SEMUA aliran utama: 儒家 (Konfusianisme),
道家 (Taoisme), 墨家 (Mohisme), 法家 (Legalisme), 兵家 (Ahli strategi perang), 名家 (Logikawan),
阴阳家 (Yin-Yang), dan aliran lain yang relevan.
"hanzi" = istilah/konsep inti (mis. 仁, 无为, 兼爱, 法治) atau nama kutipan pendek terkenal.

KOLOM TAMBAHAN:
  "aliran": "儒家" | "道家" | "墨家" | "法家" | "兵家" | "名家" | "阴阳家" | "lainnya",
  "konsep_inti": penjelasan makna istilah dalam Indonesia, 2–4 kalimat,
  "tokoh_utama": [ {"hanzi": "", "pinyin": "", "peran": "mis. pencetus, penafsir utama"} ]
     HANYA bila yakin; ragu → [],
  "kitab_sumber": {"hanzi": "", "pinyin": "", "status": "yakin" | "tidak_pasti"}
     atau null bila sumber kitabnya memang tidak diketahui/tidak ada kitab tunggal,
  "kutipan_pendukung": {"hanzi": "kutipan klasik pendek asli (domain publik)",
     "pinyin": "", "id": "TERJEMAHANMU SENDIRI, bukan salinan terjemahan penerbit"}
     atau null bila tidak ada kutipan yang kamu yakin,
  "penjelasan_konsep": uraian lebih dalam (3–5 kalimat) tentang cara konsep ini bekerja
     dalam pemikiran aliran tersebut,
  "klasik_vs_tafsir": WAJIB diisi bila konsep punya tafsir berbeda di era berbeda (mis.
     Neo-Konfusianisme menafsir ulang); jelaskan ASLI dan TAFSIR terpisah. Bila tidak ada
     tafsir berbeda yang kamu yakin, tulis "tidak ada tafsir berbeda yang signifikan",
  "relevansi_modern": 1–2 kalimat bagaimana konsep ini masih disebut/dipakai sekarang,
  "istilah_terkait": [konsep lain yang berhubungan erat, hanzi saja] atau [],
"kata_kunci": istilah filsafat, nama tokoh/kitab; DILARANG kata dasar HSK 1–3.
```
Daftar uji FL (MODE ISI, 5 istilah): 仁（儒家） / 无为（道家） / 兼爱（墨家） /
法治（法家） / 知己知彼（兵家，孙子兵法）
(Khusus 法治: "klasik_vs_tafsir" WAJIB memisahkan tegas dua hal — makna KLASIK di 法家
[hukum/aturan sebagai alat kekuasaan penguasa demi ketertiban, bukan membatasi penguasa
itu sendiri] vs konsep MODERN "rule of law"/negara hukum [hukum di atas semua pihak
termasuk penguasa, berasal dari pemikiran Barat]. DILARANG menulis seolah keduanya satu
pengertian yang sama.)

### C11. Kode SM — Simbol dan kepercayaan keberuntungan (吉祥文化)

```
KATEGORI: SM — Simbol budaya yang dianggap membawa keberuntungan: hewan, tumbuhan, warna,
angka, benda. Hubungan dengan makna keberuntungan sering lewat 谐音 (bunyi sama).
"hanzi" = nama simbol (mis. 蝙蝠, 鱼, 红色, 八).

KOLOM TAMBAHAN:
  "jenis_simbol": "hewan" | "tumbuhan" | "warna" | "angka" | "benda" | "lainnya",
  "makna_keberuntungan": penjelasan makna baik yang dikaitkan, dalam Indonesia,
  "dasar_hubungan": "谐音" | "bentuk_tampilan" | "tradisi_kepercayaan" | "lainnya",
  "penjelasan_hubungan": WAJIB detail; untuk "谐音" sebutkan karakter yang bunyinya sama
     (hanzi + pinyin keduanya, mis. 蝠 fú ~ 福 fú = keberuntungan); untuk lainnya jelaskan
     logikanya,
  "konteks_pemakaian": kapan/di mana simbol ini muncul (pernikahan, Imlek, dekorasi rumah,
     dst.),
  "status_kepercayaan": SELALU "kepercayaan_populer" (nada deskriptif, bukan anjuran),
  "variasi_daerah": perbedaan makna/pemakaian per daerah bila ada, atau "umum di seluruh
     Tiongkok",
"kata_kunci": nama simbol dan istilah terkait; DILARANG kata dasar HSK 1–3.
```
Daftar uji SM (MODE ISI, 5 simbol): 蝙蝠 / 鱼 / 红色 / 数字八 / 龙

### C12. Kode FT — Festival dan tradisi (传统节日)

```
KATEGORI: FT — Festival dan tradisi Tiongkok.
"hanzi" = nama festival (mis. 春节, 清明节, 端午节, 中秋节, 七夕).

KOLOM TAMBAHAN:
  "tanggal_lunar": Jika festival ditetapkan pada HARI TERTENTU dalam kalender lunar
     Tiongkok, WAJIB format PERSIS "<bulan lunar><tanggal lunar>" dalam hanzi: bulan
     正月/二月/.../腊月 dan tanggal 初一...初十, 十一...二十, 廿一...廿九, atau 三十.
     Contoh: "正月初一", "五月初五", "八月十五", "七月初七".
     Isi null dalam tiga keadaan:
     (1) festival hanya memiliki jendela/periode bulan lunar dan hari dipilih lokal/tidak
         tetap (mis. "阴历五月中下旬择日"); tulis bulan/periode lunar, praktik pemilihan
         hari, dan komunitas/daerahnya di "catatan". Jangan mengarang hari lunar;
     (2) festival ditentukan oleh istilah matahari (节气), mis. 清明节; jelaskan dasar
         mataharinya di "catatan" dan isi "tanggal_masehi_kira_kira" dengan rentang
         yang sesuai (mis. sekitar 4–6 April);
     (3) festival mengikuti kalender etnis/lokal berbeda dari kalender lunar Tiongkok
         (mis. kalender Dai atau Tibet); tulis nama kalender serta tanggal/periode lokal
         bila tersedia di "catatan".
     Jika ada tanggal sipil modern yang ditetapkan terpisah dari tradisi lokal, jelaskan
     kedua dasar tersebut secara terpisah di "catatan"; jangan menukar tanggal modern
     dengan tanggal tradisional. DILARANG memaksakan tanggal lunar Tiongkok pada (1)–(3).
  "tanggal_masehi_kira_kira": rentang tanggal Masehi perkiraan (mis. "akhir Januari–
     Februari"), atau null bila festival memang tanggal tetap,
  "asal_usul_legenda": cerita asal-usul, ditandai "versi populer" di awal kalimat; JANGAN
     ditulis seolah fakta sejarah pasti,
  "adat_dan_kegiatan": [ {"kegiatan": "", "daerah": "umum" atau nama daerah spesifik} ]
     (3–6 butir; adat yang berbeda per daerah WAJIB menyebut nama daerahnya),
  "makanan_khas": [ {"hanzi": "", "pinyin": "", "id": "", "daerah": "umum" atau nama
     daerah} ] (2–5 butir),
  "makna_filosofis": 1–2 kalimat makna di balik perayaan (reuni keluarga, mengenang leluhur,
     dst.),
  "variasi_daerah": ringkasan perbedaan antar daerah/etnis bila signifikan, atau "umumnya
     dirayakan serupa di seluruh Tiongkok",
"kata_kunci": nama festival, istilah adat; DILARANG kata dasar HSK 1–3.
```
Daftar uji FT (MODE ISI, 5 festival): 春节 / 清明节 / 端午节 / 中秋节 / 七夕

---

## D. CATATAN UNTUK CLAUDE (kurasi; tidak ditempel ke ChatGPT)

Pemeriksaan mesin tambahan Bagian 3 (selain pemeriksaan Bagian 1/2):
- `tema` hanya dari 28 nilai; kombinasi tidak identik di semua entri satu batch.
- TK: setiap field diperiksa PERSIS sesuai TABEL NILAI FIELD PER JENIS di blok C9 (bukan
  aturan terpisah) — jenis berjawaban (字谜/谐音谜/数字谜/物谜/灯谜) wajib "jawaban",
  "sumber_verifikasi", "penjelasan_logika" terisi nyata (bukan kalimat pengisi); 字谜 wajib
  "komponen_karakter" terisi; 绕口令/对联 wajib semua field jawaban = null (bukan {});
  field apa pun yang menurut tabel seharusnya null/[] tetapi terisi → DIBLOKIR (indikasi
  format tidak konsisten). "keyakinan": "perlu_dicek" dilaporkan ke رسلان untuk dicek
  manual, bukan otomatis ditolak. Entri "灯谜" wajib "catatan" berisi konteks Festival
  Lentera; "konteks_pemakaian" tetap null untuk 灯谜 (bukan tempatnya).
- FL: khusus entri 法治 (atau istilah hukum lain), "klasik_vs_tafsir" wajib memisahkan
  eksplisit pengertian klasik vs modern (periksa kata "modern"/"rule of law" muncul di
  salah satu sisi penjelasan); "kitab_sumber" boleh null.
- FL: `kutipan_pendukung.id` tidak boleh identik kata demi kata dengan terjemahan baku yang
  umum beredar (indikasi disalin) — periksa manual bila mencurigakan; `klasik_vs_tafsir`
  tidak boleh kosong tanpa penjelasan.
- SM: `status_kepercayaan` selalu "kepercayaan_populer"; `penjelasan_hubungan` untuk jenis
  谐音 wajib menyebut pasangan hanzi+pinyin yang bunyinya sama.
- FT: validasi `tanggal_lunar` menurut dasar festival. Hari lunar yang baku wajib
  memakai pola bulan lunar (正月–腊月) + tanggal (初一–三十). Jika hanya ada jendela/periode
  bulan lunar dan hari dipilih lokal, wajib null; `catatan` harus menyebut bulan/periode,
  pemilihan hari, serta komunitas/daerah. Festival berbasis 节气 dan kalender etnis/lokal
  berbeda juga wajib null dengan dasar dan periode dijelaskan. Pisahkan tanggal sipil
  modern dari praktik tradisional bila keduanya ada. Jangan menolak null yang berdasar
  atau menerima tanggal lunar yang dipaksakan. Setiap butir `adat_dan_kegiatan`/
  `makanan_khas` wajib ada field "daerah".
- Semua kategori: pemeriksaan v2.2 poin 11–18 (boilerplate, komentar meta, atribusi,
  ejaan nama, kata_kunci HSK 1–3, bahasa Indonesia di kolom makna, contoh bernada definisi).
Nilai manual (sampel): kebenaran logika jawaban TK, ketepatan atribusi tokoh/kitab FL,
kewajaran hubungan 谐音 SM, akurasi tanggal lunar dan legenda FT (dari ingatan Claude,
belum dari kitab sumber primer — PERLU DICEK bila meragukan, dicek dari pengetahuan Claude
sendiri sesuai kesepakatan 10 Des 2026).



---

## E. RIWAYAT REVISI

**v1.0** (10 Des 2026) — pembuatan pertama Bagian 3, berdasarkan keputusan رسلان:
cakupan TK mencakup semua 6 jenis termasuk 绕口令 dan 对联; FL mencakup semua aliran
filsafat; ukuran batch 5 entri (terbuka diperbesar nanti); daftar tema 28 (sudah ada
sejak v2.1) dipakai sejak awal, tidak disusun ulang.

**v1.1** (10 Des 2026, dari dua ronde audit ChatGPT sebelum uji batch pertama; v1.0 belum
pernah dipakai untuk batch sungguhan sehingga semua perbaikan digabung jadi satu versi) —
perbaikan:
1. Jawaban acuan 9999 diganti dari 久而久之 (salah, tidak terbukti) menjadi 万无一失
   (10000−1=9999 → 万 dikurangi 一 → 万无一失); ditambah kolom "sumber_verifikasi" dan
   "keyakinan" WAJIB untuk jenis berjawaban tunggal, supaya ChatGPT membuktikan sendiri
   logikanya, bukan menebak/mencontoh.
2. Jenis "数字谜" (teka-teki angka) ditambahkan, sehingga TK kini mencakup TUJUH jenis
   (字谜, 谐音谜, 数字谜, 物谜, 灯谜, 绕口令, 对联), dipisah dari 谐音谜.
3. FL: ditambah instruksi eksplisit untuk 法治 memisahkan pengertian klasik 法家 dari
   konsep modern "rule of law"; "kitab_sumber" boleh null.
4. "tanggal_lunar" FT diberi pola format pasti (bulan 正月–腊月 + tanggal 初一–廿九/三十,
   dengan 21–29 memakai 廿 bukan 二十 ganda).
5. "sumber_verifikasi" dipastikan WAJIB untuk SEMUA jenis berjawaban tunggal
   (字谜/谐音谜/数字谜/物谜/灯谜), bukan hanya sebagian; bagian D (pemeriksaan mesin)
   disamakan persis dengan bagian C9.
6. TABEL NILAI FIELD PER JENIS ditambahkan di blok C9: tiap field TK (jawaban,
   sumber_verifikasi, komponen_karakter, bunyi_sulit, lian_atas, dst.) kini punya nilai
   null/[]/isi yang ditetapkan tegas per jenis, supaya format JSON tidak berbeda-beda
   antar batch/antar jenis.
7. Nama file dan judul diselaraskan: berkas ini PROMPT_BUDAYA_Bagian3_v1_1.md
   menggantikan PROMPT_BUDAYA_Bagian3_v1_0.md.
Belum diuji batch sungguhan — menunggu رسلان menjalankan uji pertama tiap kategori.

**v1.2** (10 Des 2026, audit ketiga ChatGPT) — perbaikan konsistensi daftar jenis TK:
1. Paragraf pembuka C9 dan aturan tambahan B.8 diperbarui menyebut TUJUH jenis (termasuk
   数字谜); sebelumnya baru skema/tabel yang diperbarui, paragraf penjelasan tertinggal.
2. Deskripsi 谐音谜 di paragraf pembuka diperjelas (kata/kalimat lewat bunyi sama) dan
   contoh teka-teki angka dihapus dari situ karena sudah jadi jenis "数字谜" tersendiri.
3. "soal": dipertegas WAJIB null untuk 绕口令/对联 (teksnya sudah ada di "hanzi" atau
   "lian_atas"/"lian_bawah", jadi tidak perlu diulang di "soal").
4. Daftar uji TK diperluas dari 5 menjadi 7 entri — satu contoh per jenis (termasuk 谐音谜,
   物谜, 灯谜 yang sebelumnya belum ada), supaya seluruh skema benar-benar teruji sebelum
   batch produksi; jawaban acuan untuk 谐音谜 (孔夫子搬家) sengaja ditandai "dinilai manual
   saat kurasi" karena lebih dikenal sebagai xiehouyu, bukan dipaksakan jadi jawaban pasti.
Belum diuji batch sungguhan — menunggu رسلان menjalankan uji pertama tiap kategori.

**v1.3** (10 Des 2026, audit keempat ChatGPT) — perbaikan konkret berdasar verifikasi
pencarian web (bukan sekadar redaksi):
1. Ukuran batch uji pertama dipertegas sebagai PENGECUALIAN eksplisit: TK=7 entri (satu
   per jenis), FL/SM/FT=5 entri; batch produksi setelah lolos uji tetap 5 entri semua
   kategori. Sebelumnya bagian A ("5 entri semua kategori") dan daftar uji TK (7 entri)
   kontradiktif.
2. Contoh uji 谐音谜 diganti dari 孔夫子搬家 (yang memang 歇后语, bukan 谐音谜 berdiri
   sendiri) menjadi "别丢掉（打一字：去）" — dikonfirmasi dari materi ajar akademik
   (OCW National Taiwan University) yang secara eksplisit menggolongkannya sebagai
   metode "谐音法" murni.
3. Penjelasan 9999→万无一失 diperhalus: TIDAK lagi diklaim sebagai pembuktian matematis
   lengkap untuk keempat karakter idiom (karena memang belum terbukti sejauh itu); prompt
   sekarang eksplisit mengizinkan/mewajibkan "keyakinan": "perlu_dicek" bila pembuktian
   penuhnya tidak ditemukan, baik oleh ChatGPT maupun saat kurasi.
4. Contoh uji 物谜 diganti dari susunan kalimat karangan sendiri ("...sepuluh saudara
   mengangkatnya...") ke versi yang benar-benar terdokumentasi luas: "麻屋子，红帐子，
   里面住着白胖子" (花生). Contoh uji 灯谜 (一箭穿心→必) dikonfirmasi dari dua sumber
   independen dan diberi catatan konteks tradisi Festival Lentera.
Belum diuji batch sungguhan — menunggu رسلان menjalankan uji pertama tiap kategori.

**v1.4** (10 Des 2026, audit kelima ChatGPT) — perbaikan tanpa menulis ulang bagian yang
sudah benar (FL/SM/FT, hak cipta, v2.2 tidak diubah):
1. Bagian A poin 5 diselaraskan dengan poin 3: eksplisit TK=7 entri, FL/SM/FT=5 entri
   (sebelumnya poin 5 masih menyebut "5 entri" untuk semua kategori, kontradiksi dengan
   poin 3).
2. Contoh 谐音谜 "别丢掉→去" DIHAPUS (salah klasifikasi: mekanismenya menghilangkan
   goresan 丿 dari 丢, jadi 字谜 berbasis bentuk, bukan homofon). Diganti dengan contoh
   yang genuinely homofon: "增加十两（打一城市）→天津" ("添斤" tiān jīn ~ "天津" Tiānjīn),
   diklasifikasikan eksplisit sebagai "直諧法" oleh sumber 每日頭條 (tautan disertakan).
3. Tipe field "jawaban" (objek atau null) dan "sumber_verifikasi" (string atau null)
   didefinisikan eksplisit di skema C9, merujuk ke TABEL NILAI FIELD PER JENIS sebagai
   acuan utama.
4. Konflik 灯谜: "konteks_pemakaian" dipertegas HANYA untuk 对联 (tetap null untuk jenis
   lain); konteks tradisi Festival Lentera untuk 灯谜 dipindah seluruhnya ke field
   "catatan" (ditambahkan sebagai aturan tambahan B.9 dan pemeriksaan mesin bagian D),
   bukan lagi disebut dua tempat berbeda.
5. Tautan sumber ditambahkan untuk contoh uji 谐音谜 (kknews.cc), 数字谜 (kompilasi di
   ks3-cn-beijing.ksyun.com, dari audit v1.3), 物谜 (dicatat sebagai versi yang
   terdokumentasi luas), dan 灯谜 (italki.com + chinese-forums.com).
Belum diuji batch sungguhan — menunggu رسلان menjalankan uji pertama tiap kategori. Belum
dianggap lolos audit sampai ChatGPT mengonfirmasi v1.4 ini.

**v1.5** (11 Des 2026, audit keenam ChatGPT) — perbaikan keterlacakan sumber dan batas klaim:
1. Tautan 谐音谜 diperbaiki ke URL artikel 每日頭條 yang benar-benar menampilkan contoh 增加十兩→天津 dan penjelasan 添斤/天津.
2. 物谜 花生 kini mencantumkan URL langsung CFLAS dan CCTV yang mendokumentasikan teka-teki serta jawabannya.
3. 数字谜 9999→万无一失 kini mencantumkan URL PDF kompilasi teka-teki yang menampilkan pasangan tersebut. Prompt menegaskan bahwa pencatatan pasangan bukan bukti derivasi lengkap; gunakan keyakinan "perlu_dicek" bila seluruh karakter belum dapat dijelaskan.
4. 灯谜 一箭穿心→必 ditambah tautan buku panduan pengajaran yang memuat contoh dalam kegiatan 元宵节; klaim dibatasi pada konteks yang benar-benar didukung sumber.
5. FL/SM/FT, skema JSON, aturan hak cipta, dan aturan tambahan v2.2 tidak diubah.
Belum diuji batch sungguhan; menunggu hasil uji pertama kategori TK, FL, SM, dan FT.

**v1.8** (11 Des 2026, audit sumber TK-003) — penegasan standar bukti:
1. Pasangan 9999→万无一失 dan redaksi 九千九百九十九→万无一失 tercatat dalam beberapa kompilasi. Catatan tersebut membuktikan peredaran pasangan soal-jawaban, bukan otomatis derivasi logika lengkap.
2. Bila sumber untuk redaksi 九千九百九十九 memberi label 卷帘格, jangan otomatis menerapkan label itu pada redaksi 9999 tunggal tanpa bukti bahwa bentuk dan aturan 格-nya sama.
3. Penjelasan 9999=10000−1 hanya menghubungkan 万 dan 一; unsur 无 dan 失 tetap harus dijelaskan oleh sumber/derivasi yang dapat diverifikasi. Jangan menaikkan keyakinan hanya karena pasangan jawaban ditemukan berulang.
4. Varian berbeda yang memuat empat angka 9999 dan angka 1 tambahan tidak boleh dipakai untuk membuktikan soal 9999 tunggal.

**v1.7** (11 Des 2026, audit konsistensi klasifikasi TK-002 dan skema TK) — perbaikan:
1. Panduan TK-002 kini membedakan mekanisme homofon 直諧法 yang dicatat 每日頭條 dari format 梨花格 yang dicatat Sohu. Keduanya ditulis dengan atribusi sumber, bukan diperlakukan sebagai klasifikasi yang saling meniadakan.
2. Audit skema mengingatkan bahwa field `sumber_verifikasi` dan `keyakinan` wajib null untuk 绕口令 dan 对联; bukti sumber umum tetap dicatat di `sumber_ref`.

**v1.6** (11 Des 2026, audit kesiapan eksekusi FT) — koreksi pengecualian kalender:
1. Kolom tanggal FT diperjelas untuk festival berbasis 节气 (istilah matahari). Khusus 清明节, tanggal_lunar harus null karena tanggalnya tidak ditetapkan oleh kalender lunar; alasan dicatat di catatan dan rentang tanggal Masehi diisi pada tanggal_masehi_kira_kira.
2. Aturan ini mencegah pemaksaan tanggal lunar yang tidak benar. Festival yang memang berbasis lunar tetap wajib memakai format tanggal lunar yang ditentukan.
Belum mengubah daftar uji FT atau bagian lain.


**v1.9** (11 Des 2026, audit atribusi 对联) — bila 横批/ heng_pi merupakan pelengkap editorial yang tidak tercatat bersama pasangan baris atas-bawah pada sumber utama, data harus menyatakannya secara eksplisit di catatan dan tidak boleh mengatribusikannya kepada sumber pasangan utama. Skema field dan daftar uji tidak berubah.


**v2.0** (11 Des 2026, audit FT-044 瑟宾节) — perbaikan penanggalan:
1. Menambahkan aturan untuk festival dengan jendela bulan lunar yang diketahui, tetapi
   hari perayaannya dipilih lokal/tidak tetap. Dalam kasus ini `tanggal_lunar` wajib null;
   bulan/periode dan cara pemilihan hari harus dijelaskan di `catatan`.
2. Memisahkan tanggal tradisional dari tanggal sipil modern yang ditetapkan untuk
   perayaan bersama; keduanya tidak boleh diperlakukan sebagai satu dasar kalender.
3. Menyelaraskan aturan B.4, B.10, C12, dan pemeriksaan mesin D.
4. Mempertahankan pengecualian 节气, kalender etnis/lokal, serta revisi TK dan atribusi
   对联 dari versi terdahulu. Tidak ada field JSON baru.
