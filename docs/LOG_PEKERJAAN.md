# LOG PEKERJAAN — PERPUSTAKAAN BUDAYA MANDARIN

## 2026-11-29 — Uji coba CY ISI dan instruksi evaluasi
- Pengguna menetapkan Claude sebagai evaluator dengan keputusan per entri: DITERIMA, PERLU PERBAIKAN, atau DITOLAK.
- Pemeriksaan mesin mencakup JSON, kesesuaian jumlah suku kata pinyin dengan karakter, duplikasi, tema, dan kecocokan kata kunci.
- Penilaian isi mencakup ketepatan bahasa/budaya, konteks pemakaian, kualitas bahasa Indonesia, struktur, dan keunikan.
- Batch CY 01 pertama menghasilkan 5 diterima dan 5 perlu perbaikan. Evaluasi rinci tersimpan di `CY/evaluasi_batch_01_claude.md`.
- Prompt v1.1 ditetapkan sebagai acuan terbaru. Repo `mandarin_app` tidak diubah.

## 2026-11-29 — CY batch 01b lulus
- Pengguna menyampaikan hasil evaluasi Claude: 10 dari 10 entri CY batch 01b DITERIMA.
- Ketujuh pola kesalahan batch 01 dinyatakan sudah hilang.
- Claude melaporkan struktur kolom benar, pinyin sesuai, tema valid, contoh memuat idiom, seluruh 38 kemunculan 不/一 benar sebagai bù/yī, catatan_bunyi null, dan sumber MODE ISI benar.
- Peringatan awal terhadap yì pada karakter 意 dikoreksi sebagai false positive; yì pada 意 memang benar.
- BLOK UMUM dan C1 (CY) dinyatakan memenuhi standar.
- Usulan menambah instruksi tentang tokoh dan pihak yang berbicara dalam asal-usul dicatat, tetapi prompt v1.1 tidak diubah tanpa persetujuan. Tema CY-003 ditunda untuk kurasi Claude; asal-usul 半途而废 tetap kosong sampai diverifikasi.

## 2026-11-29 — Pembuatan batch uji YY, GY, GE
- Atas usulan evaluator, dibuat tiga batch kecil, masing-masing lima entri, dengan BLOK UMUM + blok kategori C2/C3/C4 dari prompt v1.1 dan MODE ISI.
- YY: `YY/batch_01_hasil.json`, lima pepatah: 三个臭皮匠，顶个诸葛亮 / 一寸光阴一寸金 / 一分耕耘，一分收获 / 种瓜得瓜，种豆得豆 / 车到山前必有路.
- GY: `GY/batch_01_hasil.json`, lima ungkapan: 吃醋 / 拍马屁 / 走后门 / 开夜车 / 炒鱿鱼.
- GE: `GE/batch_01_hasil.json`, lima kutipan: 学而时习之，不亦说乎 / 三人行，必有我师焉 / 己所不欲，勿施于人 / 知之为知之，不知为不知，是知也 / 上善若水.
- Semua file diunggah ke repo `budaya`. GE diperbarui lagi agar setiap entri memiliki minimal tiga contoh sesuai prompt.
- Validasi pasca-unggah memeriksa parse JSON, jumlah entri, pinyin entri/contoh, dialog mini GY, tema, dan sumber MODE ISI. Ketiga file masih memerlukan evaluasi isi oleh Claude.
- Commit awal YY: `8c466dbc8fee6e9468431a5ae7df4ddcf223764c`; GY: `b08574c437cb1dd5571896384969c2b4beb77eef`; GE diperbarui pada commit `42cc947d83932ee258319e1efeed14fe9672ae94`.
- Tidak ada perubahan pada repo referensi `mandarin_app`.

### Langkah berikutnya
Kirim ketiga tautan batch YY, GY, dan GE kepada Claude untuk evaluasi per entri. Jangan mulai batch kategori lain atau Bagian 2–4 sebelum hasil uji ini dinilai.


## 2026-11-29 — Uji ulang YY, GY, GE batch 01b dengan prompt v1.2
- Mengikuti temuan evaluasi Claude atas 15 entri batch 01, dibuat ulang tiga batch kecil memakai prompt resmi `prompt/PROMPT_BUDAYA_Bagian1_v1.2.md`.
- YY: `YY/batch_01b_hasil.json`; Hanzi sama dengan batch 01. Diperbaiki bentuk alternatif/pasangan pepatah, struktur pola kalimat, nuansa padanan, pesan moral, dan sumber kata kunci.
- GY: `GY/batch_01b_hasil.json`; Hanzi sama dengan batch 01. Asal-usul yang tidak pasti tidak dipaksakan, pemisahan diuji ulang, contoh pemisahan diperbaiki atau dikosongkan, tanda baca dialog diperbaiki, dan kata kunci yang bukan bagian ungkapan dikosongkan.
- GE: `GE/batch_01b_hasil.json`; Hanzi sama dengan batch 01. Semua contoh menjadi kalimat pemakaian modern, konteks dibedakan dari asal-usul, dan catatan klasik diperbaiki (termasuk 说 yuè, 知 zhì = 智, serta 子路 sebagai lawan bicara pada kutipan yang relevan).
- Pemeriksaan otomatis: ketiga file valid JSON, masing-masing 5 entri, kolom kategori tersedia, pinyin entri/contoh/dialog GY sesuai jumlah karakter Hanzi, tidak ada contoh GE yang hanya mengulang kutipan.
- File berhasil diunggah ke repo. Commit terakhir per file: YY `6e1ddfd57ecc4d6da914b20c4fbe16a52cac1858`; GY `cdce1847971e0572819ca6cc45c6cc34b1be5292`; GE `b93ce252cb8155e66e6e99c11b32e63098bfd8b7`.
- Status: **MENUNGGU EVALUASI CLAUDE**. Belum memulai kategori baru atau Bagian 2.


## 2026-11-30 — Bagian 1 lulus; Bagian 2 batch uji 01 dibuat
- Evaluasi Claude untuk YY/GY/GE batch 01b: 13 DITERIMA, 2 PERLU PERBAIKAN, 0 DITOLAK. Bagian 1 dinyatakan memenuhi standar. YY 5/5 dan GE 5/5 diterima; GY-004 开夜车 dan GY-005 炒鱿鱼 akan dikoreksi Claude saat kurasi bersama kata_kunci GY. Tidak mengulang batch Bagian 1.
- Membaca prompt resmi Bagian 1 v1.3 dan Bagian 2 kategori 5–8. Mengikuti daftar uji yang ditetapkan.
- Membuat dan mengunggah YU/batch_01_hasil.json (5 entri), ER/batch_01_hasil.json (5 entri), XH/batch_01_hasil.json (10 entri), dan MG/batch_01_hasil.json (5 entri).
- ER: seluruh baris null; MG: seluruh bait_utama null. Keputusan konservatif karena status versi lirik/aransemen belum dipastikan. Tidak menyalin lirik yang berpotensi dilindungi.
- XH: 外甥打灯笼——照舅 dan 孔夫子搬家——净是书 dicatat sebagai 谐音 dengan pasangan bunyi; delapan lainnya sebagai 寓意.
- Validasi otomatis: JSON sah; jumlah entri tepat; minimal tiga contoh; pinyin cocok dengan Hanzi pada entri, contoh, dialog, dan cerita ulang; 不 dan 一 dicek; YU memiliki 5–8 kalimat cerita ulang; kata_kunci minimal dua; teks lirik kosong ketika status hak cipta bukan domain publik.
- Commit file terakhir saat log ini dibuat: YU 23c3b28b5b356cd91b24ffc1b9c18052f03b6fb9; ER 0efff7680e20be819c2afce10a2a965ee0f2e1b9; XH f1b910f7166aacf2e325854697908dbf2d749eb4; MG 2cf3c169a245704308c9c87cc272e88eee71284a.
- Status: Bagian 2 batch 01 terunggah dan menunggu evaluasi Claude. Validasi mesin tidak menggantikan evaluasi ahli.


## 2026-11-30 — Revisi Bagian 2 batch 01b dengan prompt v2.1
- Membaca prompt terbaru `prompt/PROMPT_BUDAYA_Bagian2_v2.1.md` bersama BLOK UMUM v1.3. Prompt v2.1 menggantikan prompt Bagian 2 sebelumnya.
- Hasil evaluasi Claude atas batch 01 menjadi dasar revisi: 9 DITERIMA, 16 PERLU PERBAIKAN, 0 DITOLAK. YU: 4/1; ER: 5/0; XH: 0/10; MG: 0/5.
- Membuat batch 01b dengan daftar entri yang sama. File batch 01 tidak diubah.
- YU: mengganti teks_asli_singkat dengan kutipan naskah klasik, menambah kosakata klasik, menandai penanggalan 《列子》 sebagai diperdebatkan, mengubah jenis 叶公好龙 menjadi cerita_manusia.
- ER: memasukkan tiga versi rima tradisional anonim yang umum (masing-masing 4 baris), membuat pola bunyi/gerak konkret, dan mempertahankan baris null untuk 两只老虎 serta 数鸭子.
- XH: memperbaiki arti_harfiah dan terjemahan bagian depan/belakang; menyusun ulang penjelasan dan contoh; membuat dialog mini kontekstual; mencatat pasangan bunyi 舅/旧, 书/输, dan 青/清 sebagai 谐音.
- MG: makna kini berupa ringkasan lagu; pengumpul/penggubah berupa nama atau null; tema_lagu, ciri_musik, sejarah_singkat, versi_dikenal, dan penggunaan_budaya diisi terpisah. Bait tetap null karena status versi populer/aransemen tidak dipastikan bebas hak cipta.
- Pemeriksaan mesin: keempat JSON sah; jumlah entri tepat; contoh minimal tiga per entri; pinyin sesuai jumlah Hanzi pada struktur yang diperiksa (pemisah XH —— dikecualikan); versi_sederhana YU 5–8 kalimat; baris ER tidak lebih dari 8; tema sesuai daftar v2.1; MG tidak memuat bait dengan status hak cipta meragukan.
- Catatan validasi: pemeriksaan mesin tidak dapat membuktikan ketepatan sumber klasik, kelaziman versi rima, kebenaran permainan kata, fakta musik, atau status hukum hak cipta. Evaluasi Claude tetap diperlukan.
- File dan commit terakhir: YU `0748a84afa7b29687222cb950ca8b3eeb08b42d2`; ER `4be82f6deb50f91197d0ee3d66b146c3bfc4b2fa`; XH `19bb4e4ce5f7f596af88063692cf202344035659`; MG `1cec2691c936d2de03756a462470d9ffd7ac1af1`.
- Status: **MENUNGGU EVALUASI CLAUDE**. Bagian 3–4 tetap ditunda.


## 2026-12-09 — Bagian 2 batch 01b memenuhi standar
- Claude mengevaluasi 25 entri batch 01b: 22 DITERIMA, 3 PERLU PERBAIKAN, 0 DITOLAK. Dibanding batch 01 (9 diterima, 16 perlu perbaikan), peningkatan menjadi 22 diterima.
- Rincian: YU 5/5 diterima; ER 4 diterima, ER-001 perlu perbaikan; XH 9 diterima, XH-002 perlu perbaikan; MG 4 diterima, MG-002 perlu perbaikan.
- Claude menyatakan Bagian 2 memenuhi standar. Tidak diperlukan uji ulang penuh. Tiga koreksi minor akan dilakukan Claude pada tahap kurasi.
- ER-001: makna harus konsisten dengan teks empat baris rima; hapus keterangan bahwa tikus turun setelah melihat kucing karena teks yang dipakai tidak menyebut kucing.
- XH-002: koreksi nama Kong Huzi menjadi Kong Fuzi/Konfusius; ubah contoh ketiga yang menggunakan bentuk terpotong dan tidak idiomatis.
- MG-002: atribusi 王洛宾 pada 康定情歌 diragukan; kolom pengumpul/penggubah harus null kecuali sumber tepercaya memastikan nama dan perannya.
- Catatan kecil: makna XH-001/002 perlu Indonesia; hindari boilerplate dan komentar meta berulang pada catatan/versi_lain; kata_kunci jangan diisi kata HSK dasar; YU perlu chengyu_terkait relevan (mis. 塞翁失马 — 焉知非福); beberapa contoh perlu berupa pemakaian nyata, bukan definisi.
- Hak cipta: Claude mengonfirmasi tidak ada lirik yang statusnya berhak cipta disalin. Lagu modern/aransemen yang statusnya tidak pasti tetap tanpa kutipan lirik.
- Prompt v2.2 direncanakan menambahkan aturan anti-boilerplate, atribusi hanya jika yakin, pemeriksaan transliterasi nama, chengyu_terkait dan kata_kunci. Prompt tersebut belum tersedia dalam repo saat catatan ini dibuat.
- Langkah berikutnya: tunggu Claude menyelesaikan kurasi tiga entri dan menyerahkan prompt Bagian 2 v2.2 serta prompt Bagian 3 kategori 9–12. Audit prompt Bagian 3 sebelum membuat batch. Jangan mulai tanpa prompt resmi.
- Repo mandarin_app tetap baca-saja; tidak ada perubahan di sana.


## 2026-12-10 — Prompt v2.2 dan audit awal Bagian 3
- Pengguna menyerahkan dua prompt baru melalui tautan GitHub. Keduanya diambil langsung dari branch `main` dan dibaca penuh: `prompt/PROMPT_BUDAYA_v2_2_tambahan.md` (SHA `a1ababfda339e5c0b37499c072e6c57f45f815bd`) dan `prompt/PROMPT_BUDAYA_Bagian3_v1_0.md` (SHA `6087ba5e589ffac81d7721769edc636c6b9ec8b3`). BLOK UMUM v1.3 turut diperiksa.
- Aturan v2.2 poin 11–18 dinilai dapat diterapkan; Bagian 2 tetap lulus dan tidak perlu retest penuh.
- Audit Bagian 3: struktur TK/FL/SM/FT dan batch 5 entri/kategori pada dasarnya layak. Namun ditemukan ketidaksesuaian TK: `9999` dimasukkan sebagai 谐音谜, sementara jenis 数字谜 tidak ada di daftar jenis. Jawaban acuan `久而久之` tidak disertai derivasi yang meyakinkan; sumber teka-teki angka yang ditemukan mencatat `9999` sebagai `万无一失` dalam konteks `10000-1=9999` (bukan bukti bahwa jawaban itu satu-satunya jawaban, tetapi cukup untuk meminta verifikasi ulang).
- FL: `法治` perlu dibedakan antara gagasan klasik 法家 dan konsep modern rule of law.
- Klarifikasi skema yang disarankan: izinkan `kitab_sumber: null` bila sumber tidak diketahui; tetapkan tipe `jawaban` TK sebagai objek/null secara eksplisit; perjelas format `tanggal_lunar` FT.
- Prinsip hak cipta: teks klasik domain publik tidak membuat terjemahan modern otomatis bebas hak cipta; terjemahan Indonesia harus dibuat sendiri.
- Tidak ada file batch yang dibuat dan tidak ada prompt resmi yang diedit. Langkah berikutnya: minta revisi/klarifikasi prompt dari penyusun sebelum membuat batch uji TK/FL/SM/FT. Repo `mandarin_app` tidak disentuh.


## 2026-12-13 — Konsolidasi blueprint dan koreksi cakupan audit FT
- Menetapkan `docs/BLUEPRINT_INDUK.md` sebagai peta jangka panjang proyek, mencakup tujuan, 16 kategori, tahapan 0–7, gerbang mutu, posisi kategori, prioritas pendek, dan aturan memilih pekerjaan.
- Memperbarui status proyek agar mencerminkan alur kerja mandiri ChatGPT setelah Claude tidak lagi terlibat. Hasil evaluasi Claude sebelumnya tetap dipertahankan sebagai catatan historis.
- Memastikan branch aktif `audit-bagian3-v1.6-penanggalan-festival`; tidak menyentuh `main` atau repo `mandarin_app`.
- Menemukan ketidaksesuaian metadata audit FT: daftar `reviewed_ids` berisi 340 ID unik dan `reviewed_id_count=340`, tetapi salah satu limitation lama masih menyatakan 262 diperiksa dan 78 belum diperiksa.
- Koreksi membedakan dua cakupan: pemeriksaan relasi/duplikasi terarah mencakup 340/340 ID; verifikasi fakta setiap klaim terhadap sumber primer bukan audit menyeluruh dan tetap harus dilakukan secara selektif saat ada kebutuhan.
- Register master FT diselaraskan agar langkah berikutnya tidak lagi menunggu laporan/keputusan Claude.
- Tidak ada batch historis yang diubah, tidak ada prompt resmi yang diubah, dan tidak ada perubahan pada `mandarin_app`.


## 2026-12-13 — Verifikasi persetujuan dan hasil koreksi FT Batch 61
- Pengguna kembali menyetujui lima koreksi FT-301–FT-305. Pemeriksaan riwayat branch menunjukkan seluruh koreksi tersebut sebenarnya sudah diterapkan pada 2026-12-12 melalui commit `5555d89606a49304a07ecc594b65d7b44628f6fa` (`Koreksi Batch 61: struktur kegiatan, makanan, dan tanggal`).
- Karena perubahan sudah ada pada file aktif, tidak dibuat penulisan ulang atau commit duplikat.
- Verifikasi isi terkini `FT/batch_61_hasil.json`: lima ID tepat (FT-301–FT-305); `makanan_khas` kosong pada kelima entri; `adat_dan_kegiatan` berupa array objek dengan field `kegiatan` dan `daerah`, sesuai struktur Batch 60.
- Jumlah kegiatan: FT-301=6, FT-302=6, FT-303=6, FT-304=5, FT-305=5.
- Koreksi substantif yang terkonfirmasi: FT-301 memisahkan durasi ritual tiga hari dari masa 封山 hingga 农历八月十五; FT-302 menjelaskan bahwa ritual awalnya terutama dilakukan kaum laki-laki nelayan sebelum meluas; FT-303 mempertahankan rentang kegiatan lokal dari 腊月二十三 hingga 次年二月初二; FT-304 tidak memaksakan tanggal harian yang tidak tetap; FT-305 mempertahankan waktu tradisional 腊月二十八至除夕夜.
- JSON berhasil diparse. Batch 60 hanya dibaca sebagai pembanding skema dan tidak diubah. Tidak ada batch lain, prompt, `main`, atau repo `mandarin_app` yang diubah dalam verifikasi ini.
- Kesimpulan: **FT Batch 61 — lima koreksi telah diterapkan dan terverifikasi; tidak ada perubahan ulang yang diperlukan.**


## 2026-12-13 — Koreksi Batch 62 (FT-306–FT-310)
- Atas persetujuan pengguna, koreksi diterapkan hanya pada FT-306 dan FT-310.
- FT-306: `tanggal_lunar` diubah menjadi `null` karena jadwal Ding'an dan Haikou berbeda; rincian masing-masing wilayah dipertahankan di `catatan`.
- FT-310: `tanggal_lunar` diubah menjadi `null` karena pelaksanaan bergiliran pada rentang bulan lunar kedelapan–kesepuluh; tema `hewan` dihapus sehingga tersisa `alam`, `musik_lagu`, dan `budaya_tradisi`.
- FT-307, FT-308, dan FT-309 tidak diubah.
- File yang diubah: `FT/batch_62_hasil.json` dan `docs/LOG_PEKERJAAN.md`. Tidak ada perubahan pada prompt, batch lain, `main`, atau `mandarin_app`.
- Commit koreksi data: `5d43d1bddff164e73b077357e9b6cbf44ad7ccc7`; commit perapian catatan FT-306: `fb9040647625dbdacdc7a25761dd85e27aae2458`.


## 2026-12-13 — Koreksi Batch 63 (FT-311–FT-315)
- Atas persetujuan pengguna, diterapkan dua koreksi pada `FT/batch_63_hasil.json`.
- FT-312: `tanggal_lunar` diubah menjadi `null` karena tradisi 跑黄河 berlangsung selama tiga hari (正月十四至十六), bukan satu tanggal tunggal. Perkiraan Masehi diperjelas menjadi sekitar Februari–Maret.
- FT-313: `tanggal_lunar` diubah menjadi `二月十三`, yaitu hari utama/正诞 波罗诞; catatan tetap menjelaskan rangkaian pekan kuil berlangsung tanggal 11–13 bulan kedua.
- FT-311, FT-314, dan FT-315 tidak diubah. Tidak ada perubahan pada prompt, batch lain, `main`, atau repo `mandarin_app`.
- Commit koreksi data: `b9b8067f8189362d6241042c884468f7c62a9cfe`.

## 2026-12-13 — Koreksi Batch 65 (FT-321–FT-325)
- Atas persetujuan pengguna, diterapkan satu koreksi pada `FT/batch_65_hasil.json`.
- FT-323: `tanggal_lunar` diubah menjadi `null` karena tanggal prosesi 迎春绕境 di Anxi ditetapkan secara lokal melalui 筊杯投卜, bukan satu tanggal lunar universal. Catatan diperjelas bahwa prosesi berlangsung tiga hari pada awal musim semi sekitar Tahun Baru Imlek dan jadwal dapat berbeda menurut komunitas/penyelenggara.
- FT-321, FT-322, FT-324, dan FT-325 tidak diubah. Tidak ada perubahan pada prompt, batch lain, `main`, atau repo `mandarin_app`.
- Commit koreksi data: `88a023a6e5c50bf2f3042acfde4f7203ff8739bc`.


## 2026-12-13 — Koreksi Batch 66 (FT-326–FT-330)
- Atas persetujuan pengguna, diterapkan empat koreksi pada `FT/batch_66_hasil.json`.
- FT-327: `tanggal_lunar` diseragamkan menjadi `五月十八`; rincian kegiatan pendahuluan tanggal 16–17 tetap dijelaskan dalam `catatan`.
- FT-328: `tanggal_lunar` diseragamkan menjadi `八月廿三`; keterangan bahwa tanggal tersebut merupakan 黄大仙宝诞 tetap dipertahankan dalam `catatan`.
- FT-329: `tanggal_lunar` diubah menjadi `null` karena jadwal prosesi berbeda antar-desa; catatan menjelaskan rentang bulan pertama lunar dan contoh jadwal lokal.
- FT-330: `tanggal_lunar` diseragamkan menjadi `四月廿七`; catatan diperbarui mengikuti keterangan sumber resmi pemerintah daerah mengenai pelaksanaan tahunan.
- FT-326 tidak diubah. Tidak ada perubahan pada prompt, batch lain, `main`, atau repo `mandarin_app`.
- Commit koreksi data: `5a61ce942888bf2b927b43bf5fe214be15a3ae74`.

## 2026-12-13 — Koreksi Batch 67 (FT-331–FT-335)
- Atas persetujuan pengguna, diterapkan koreksi terbatas pada `FT/batch_67_hasil.json`.
- Kelima kolom `asal_usul_legenda` diawali penanda `Versi populer: ` sesuai ketentuan prompt.
- FT-333: catatan disederhanakan pada keterangan yang didukung sumber resmi, yaitu peserta perempuan berusia minimal 16 tahun; klaim perbedaan batas usia 18 tahun dihapus karena rujukan pemerintah daerah yang dicantumkan tidak mendukung klaim tersebut.
- Rujukan perencanaan penghijauan Kabupaten Xichou yang tidak relevan dihapus dari `sumber_ref` FT-333; sumber resmi warisan budaya tetap dipertahankan.
- FT-331–FT-335, tanggal lunar, daftar makanan, dan bagian lain tidak diubah. Tidak ada penambahan makanan tanpa bukti.
- Tidak ada perubahan pada prompt, batch lain, `main`, atau repo `mandarin_app`.
- Commit koreksi data: `d80ce592b7913f6f74ff04ac597c73a0807c8e8a`.

## 2026-12-13 — Koreksi Batch 68 (FT-336–FT-340)
- Atas persetujuan pengguna, diterapkan satu koreksi terbatas pada FT/batch_68_hasil.json.
- FT-337: tanggal_lunar diseragamkan menjadi 三月廿八; keterangan pembatasan festival besar pada tahun 甲子 tetap berada di catatan dan diringkas pada tanggal_masehi_kira_kira.
- Empat entri lain tidak diubah. Tidak ada penambahan makanan tanpa bukti.
- Tidak ada perubahan pada prompt, batch lain, main, atau repo mandarin_app.
- Commit koreksi data: 373dfc8ab3d03933d19322fd9ae93d1b9cfcd1cb.

## 2026-12-13 — FT batch 69 dibuat dan divalidasi
- Setelah persetujuan pengguna, menyusun FT/batch_69_hasil.json untuk FT-341–345: 祭祀兄弟公出海仪式, 龙神赛会, 炼火, 壮族会鼓习俗, dan 大安校水柜习俗.
- Seluruh lima entri dipilih setelah pemeriksaan nama terhadap 340 entri sebelumnya; tidak mengulang lima kandidat awal yang ternyata sudah ada pada batch terdahulu.
- Sumber utama berasal dari 中国非物质文化遗产网 dan pemerintah Kabupaten Lintan. Penanggalan dibedakan menurut bukti: FT-342 memakai 五月初五 sebagai hari pembukaan dengan rangkaian tiga hari; FT-345 memakai 八月二十; FT-341 dan FT-343 bernilai null karena mengikuti kegiatan pelayaran atau jadwal lokal; FT-344 bernilai null karena berlangsung dalam rentang perayaan Tahun Baru Imlek.
- makanan_khas dibiarkan kosong pada kelima entri karena sumber yang diperiksa tidak menghubungkan hidangan tertentu secara cukup kuat dengan masing-masing tradisi. Tidak menambahkan makanan berdasarkan dugaan daerah.
- Validasi pasca-unggah: JSON dapat diparse; lima ID berurutan FT-341–345; pinyin nama dan 15 contoh sesuai jumlah karakter Hanzi; setiap entri memiliki minimal tiga contoh dan 3–6 kegiatan dengan daerah; struktur field penanggalan dan legenda tersedia. Tidak ada kesalahan validasi mesin yang ditemukan.
- File dibuat pada commit 5feb6e04fe9815bfbaafe2044b0fbd0cd779d155, kemudian koreksi redaksi Indonesia dan tema FT-344 pada commit ebc427b8c55d3ced2b250996a4ab375b07e01ee4. Blob batch terakhir: 68124648fd6f644a30b186f35581272d2a822d8f.
- Status: batch tersedia untuk pemeriksaan isi lanjutan. Validasi mesin tidak menggantikan pemeriksaan fakta dan kualitas budaya per entri.


## 2026-12-13 — Audit isi dan koreksi Batch 69 (FT-341–FT-345)
- Atas persetujuan pengguna, diterapkan koreksi isi pada kelima entri Batch 69.
- FT-341: dipisahkan sejarah perkembangan ritual sejak masa Dinasti Ming dari dua cerita lisan tentang asal kepercayaan kepada 兄弟公; ditambahkan keterangan bahwa praktik yang semula didominasi laki-laki berkembang menjadi kepercayaan masyarakat pesisir yang lebih luas.
- FT-342: dipisahkan catatan sejarah penempatan pasukan dan penghormatan kepada 18 tokoh dari penjelasan perkembangan kepercayaan rakyat kepada 龙神.
- FT-343: dipisahkan akar penghormatan terhadap api dan perpaduannya dengan kepercayaan kepada Hu Gong dari penjelasan simbolis api dalam cerita populer.
- FT-344: sejarah perkembangan sejak masa Song dan kejayaan pada masa Qing dipisahkan dari dua cerita rakyat tentang genderang; kolom variasi daerah diterjemahkan ke bahasa Indonesia.
- FT-345: riwayat kebakaran 1836 dan latihan 1916 dipusatkan pada asal-usul sejarah. Kolom legenda menjelaskan secara terbuka bahwa sumber yang diperiksa tidak mencatat legenda supernatural tersendiri.
- Tanggal, kegiatan, tema, dan daftar makanan tidak diubah. makanan_khas tetap kosong karena bukti hubungan hidangan tertentu dengan tradisi belum memadai; tidak ada makanan yang dikarang.
- File yang diubah hanya FT/batch_69_hasil.json dan docs/LOG_PEKERJAAN.md. Prompt resmi, batch lain, main, dan repo mandarin_app tidak disentuh.
- Commit koreksi data: 3477ed5e73d3f86cf7bf3d3fd801e4a8b67265e1.


## 2026-12-13 — Pembuatan FT Batch 70 (FT-346–FT-350)
- Atas persetujuan pengguna atas lima kandidat, dibuat `FT/batch_70_hasil.json` di branch aktif.
- Entri: FT-346 秀山苗族羊马节; FT-347 巴音居日合乌拉祭; FT-348 梅源芒种开犁节; FT-349 内乡打春牛习俗; FT-350 送大暑船.
- Sumber utama berasal dari 中国非物质文化遗产网 dan pemerintah/pusat pelestarian budaya daerah. Asal-usul historis dipisahkan dari cerita lisan; entri tanpa legenda spesifik menyatakannya secara terbuka, tanpa mengarang cerita.
- Penanggalan yang mengikuti jieqi atau siklus hari bercabang tidak dipaksakan menjadi tanggal lunar tetap. Makanan hanya dicatat bila sumber menyebutkannya secara eksplisit; FT-350 tetap kosong.
- Pemeriksaan teknis pasca-unggah: JSON valid; ID tepat FT-346–FT-350; masing-masing memiliki tiga contoh; jumlah suku kata pinyin cocok dengan jumlah karakter Hanzi pada entri, contoh, dan kata kunci; setiap entri memiliki enam kegiatan. Jumlah makanan tercatat FT-346=1, FT-347=2, FT-348=1, FT-349=1, FT-350=0.
- Commit pembuatan batch: `267cdde065545c5648b14aad6e7991d4d269180a`.
- File batch aktif terverifikasi dengan blob SHA `f3ca4ae663655d36d65b30890ad11f859151b4e4`.
- Tidak ada batch lama, prompt resmi, register historis, branch `main`, atau repo `mandarin_app` yang diubah.
- Status: Batch 70 selesai disusun dan lolos pemeriksaan teknis dasar; pemeriksaan isi selektif tetap dapat dilakukan bila ditemukan bukti baru.

- Pemeriksaan terhadap daftar tema khusus Bagian 3 menemukan bahwa draf awal memuat beberapa label tema di luar 28 nilai yang diizinkan. Seluruh tema FT-346–FT-350 diselaraskan ke daftar resmi (1–3 tema per entri) sebelum dinyatakan selesai. Koreksi skema tema: `7a90c0b18ede52dc3e8e909e2426a590cf12d4a4`.

## 2026-12-13 — Pembuatan Batch 71 FT-351–355
- Setelah persetujuan pengguna, disusun lima entri baru: 瑶族祝著节 (FT-351), 壮族侬峒节 (FT-352), 元宵节（瑷珲上元节） (FT-353), 端午节（西塞神舟会） (FT-354), dan 端午节（五大连池药泉会） (FT-355).
- Sumber utama seluruh entri adalah dokumentasi proyek pada 中国非物质文化遗产网. Informasi tanggal dan kegiatan dibatasi pada rincian yang tercantum di halaman resmi.
- Penanggalan: FT-351 = 五月廿九; FT-352 = null karena tanggal dipilih per komunitas 峒 dalam rentang musim semi dan sebagian musim gugur; FT-353 = 正月十五; FT-354 = 五月十八 sebagai hari pelepasan kapal (rangkaian dimulai 四月初八); FT-355 = 五月初五 sebagai inti Duanwu dengan kegiatan lokal 五月初四–初六.
- Makanan khas dibiarkan [] pada kelima entri karena sumber resmi yang diperiksa tidak mengaitkan hidangan tertentu secara cukup jelas dengan tradisi masing-masing. Tidak menambahkan makanan berdasarkan dugaan.
- Pemeriksaan struktur menemukan dan memperbaiki satu salah nama properti pada FT-353 (contoh → contoh) serta satu bagian makna filosofis yang sempat tertinggal dalam bahasa Mandarin; keduanya diperbaiki sebelum pencatatan final.
- File: `FT/batch_71_hasil.json`. Commit data awal: `c06398dab5158ca4bfd06b972e13b998fc38e1a1`; koreksi struktur dan bahasa: `c538ef92e9363405ca6294f43adf5ce7f213e340`.
- Tidak ada perubahan pada `main`, prompt resmi, batch sebelumnya, atau repo `mandarin_app`.
- Status: batch dibuat dan menunggu audit isi serta validasi teknis akhir. Catatan: aturan prompt meminta 2–5 makanan khas; bukti yang tersedia belum cukup untuk mengisi tanpa spekulasi. Isu ini perlu diputuskan sebagai kebijakan mutu/evidensi sebelum memaksa isian.


## 2026-12-13 — Pembuatan Batch 72 (FT-356–FT-360)
- Setelah persetujuan pengguna atas lima kandidat, dibuat `FT/batch_72_hasil.json`:
  - FT-356 端午节（嘉兴端午习俗） — Jiaxing, Zhejiang.
  - FT-357 端午节（大澳龙舟游涌） — Tai O, Hong Kong.
  - FT-358 七夕节（天河乞巧习俗） — Tianhe dan kawasan Guangzhou, Guangdong.
  - FT-359 中秋节（泽州中秋习俗） — Zezhou, Shanxi.
  - FT-360 重阳节（上蔡重阳习俗） — Shangcai, Henan.
- Kandidat disaring terhadap register relasi FT-001–340 dan batch 69–71. Tidak ditemukan nama identik untuk kelima entri; FT-358 tetap berkaitan secara tematik dengan tradisi Qixi yang telah ada, tetapi didokumentasikan sebagai bentuk lokal Tianhe yang memiliki ritual khusus.
- Sumber utama kelima entri adalah 中国非物质文化遗产网:
  - FT-356: https://www.ihchina.cn/project_details/14921.html
  - FT-357: https://www.ihchina.cn/project_details/14924.html
  - FT-358: https://www.ihchina.cn/project_details/14929/
  - FT-359: https://www.ihchina.cn/project_details/14934.html dan https://www.ihchina.cn/project_details/10215
  - FT-360: https://www.ihchina.cn/project_details/14941/
- Tanggal utama: FT-356 五月初五; FT-357 五月初五 (rangkaian dimulai 五月初四); FT-358 七月初七; FT-359 八月十五 (rangkaian lokal 八月十三–十五); FT-360 九月初九.
- Makanan hanya dicatat jika didukung sumber: FT-356=4, FT-359=3, FT-360=3. FT-357 dan FT-358 tetap kosong karena sumber utama yang diperiksa tidak mengaitkan hidangan tertentu secara jelas dengan ritual lokal tersebut. Tidak ada makanan yang ditebak. Isu ketidaksesuaian antara kewajiban prompt 2–5 makanan dan prinsip tidak mengarang makanan tetap dicatat sebagai kebijakan yang belum diputuskan.
- Validasi teknis setelah unggah: JSON berhasil diparse; ID FT-356–360 berurutan dan unik; masing-masing memiliki 3 contoh, 3 kata kunci, serta 5 kegiatan dengan daerah; semua asal_usul_legenda diawali "Versi populer:"; jumlah suku kata pinyin cocok dengan jumlah karakter Hanzi untuk semua contoh dan kata kunci; tema berada dalam daftar resmi (1–3 tema); tanggal lunar mengikuti hari utama festival.
- Commit pembuatan data: dd5133800368803526c2efe2130568fe77345ce6. Blob batch: 762f5457cbf6c7d0daf0ec1a7819e5cfabf1e5c9.
- Tidak ada perubahan pada prompt resmi, batch terdahulu, register historis, branch main, atau repo mandarin_app.
- Status: Batch 72 berhasil dibuat dan lolos validasi teknis dasar. Audit isi lanjutan hanya dilakukan bila ditemukan bukti baru atau isu faktual konkret.


## 2026-12-13 — Pembuatan Batch 73 (FT-361–FT-365)
- Setelah persetujuan pengguna, dibuat lima entri baru:
  - FT-361 普米族拈达则封山仪式 — Ninglang, Yunnan.
  - FT-362 矻扎扎节 — komunitas Hani di Yuanyang, Yunnan.
  - FT-363 三多节 — komunitas Naxi di Yulong, Lijiang, Yunnan.
  - FT-364 土族纳顿节 — kawasan Sanchuan, Minhe, Qinghai.
  - FT-365 大理三月街 — Dali, Yunnan.
- Kandidat 特懋克节 dikeluarkan sebelum produksi karena sudah tercatat sebagai duplikasi FT-037 dan FT-271. Lima kandidat final tidak ditemukan sebagai nama identik dalam register relasi FT-001–340 maupun batch FT-341–360.
- Sumber utama seluruh entri adalah dokumentasi proyek pada 中国非物质文化遗产网:
  - FT-361: https://www.ihchina.cn/art/detail/id/23615.html
  - FT-362: https://www.ihchina.cn/art/detail/id/23612.html
  - FT-363: https://www.ihchina.cn/project_details/23614/
  - FT-364: https://www.ihchina.cn/art/detail/id/14972.html
  - FT-365: https://www.ihchina.cn/art/detail/id/15246.html
- Penanggalan:
  - FT-361: tanggal ritual berada pada bulan lunar ketiga selama tiga hari, tetapi sumber tidak menetapkan tanggal-hari tetap; tanggal_lunar = null. Masa penutupan gunung berlanjut sampai 八月十五.
  - FT-362: bulan lunar keenam; tiap desa memilih hari baik menurut siklus padi dan kalender shio; tanggal_lunar = null.
  - FT-363: 二月初八.
  - FT-364: rangkaian regional dari 七月十二 sampai 九月十五, tetapi pelaksanaan bergilir menurut urutan panen desa; tanggal_lunar = null.
  - FT-365: 三月十五 sampai 三月二十一 (tujuh hari).
- makanan_khas dibiarkan kosong pada kelima entri. Sumber utama yang digunakan tidak menyebut hidangan spesifik yang dapat dipastikan sebagai makanan khas festival tersebut; penyebutan jamuan atau pasar makanan tanpa nama hidangan tidak dijadikan alasan untuk menebak.
- Pemeriksaan teknis pasca-unggah: JSON berhasil diparse; ID FT-361–FT-365 berurutan; masing-masing memiliki 3 contoh, 3 kata kunci, dan 5 kegiatan beserta daerah; jumlah karakter Hanzi cocok dengan jumlah suku kata pinyin pada nama entri, semua contoh, dan kata kunci; tema menggunakan 1–3 nilai. Tidak ditemukan mismatch pada pemeriksaan tersebut.
- File: FT/batch_73_hasil.json. Commit data: bd1df4ffff6bc03869e5600c208515d186b3b6ba.
- Blob file batch terverifikasi: f2c2ad925e270a5ac78b97a54cc48e1fbad96dd1.
- Tidak ada perubahan pada prompt resmi, batch terdahulu, register historis, branch main, atau repo mandarin_app.
- Status: Batch 73 telah dibuat dan lolos pemeriksaan teknis dasar; ini bukan klaim bahwa seluruh rincian budaya telah menjalani audit isi independen.


## 2026-12-13 — FT Batch 74 (FT-366–370)
- Setelah persetujuan pengguna, dibuat `FT/batch_74_hasil.json` dengan lima kandidat: 望果节 (FT-366), 壮族蚂拐节 (FT-367; sumber resmi menampilkan karakter langka 蚂虫另), 仫佬族依饭节 (FT-368), 毛南族肥套 (FT-369), dan 察干苏力德祭 (FT-370).
- Sumber utama seluruh entri berasal dari dokumentasi resmi 中国非物质文化遗产网. Untuk FT-368 ditambahkan kalender rakyat resmi sebagai pembanding konteks waktu.
- Penanggalan: FT-366 mengikuti kalender Tibet dan kematangan panen; FT-367 berlangsung sebagai rangkaian 正月初一 hingga 二月初二; FT-368 dipilih secara lokal sekitar 立冬 dalam siklus sepuluh tahunan; FT-369 adalah rumpun ritual, bukan festival bertanggal tunggal; FT-370 mencakup beberapa jenis ritual dengan jadwal masing-masing. Karena tidak ada satu tanggal lunar yang mewakili masing-masing rangkaian, `tanggal_lunar` diisi null.
- Makanan hanya diisi untuk FT-366 dengan 青稞酒 karena sumber menyebut penyajian minuman tersebut; entri lain dibiarkan kosong karena sumber utama tidak mendokumentasikan makanan khusus yang cukup kuat. Tidak ada makanan yang direka untuk memenuhi jumlah minimum prompt.
- FT-367 menggunakan bentuk belajar 蚂拐 agar pinyin mǎ guǎi dan jumlah suku kata konsisten; ejaan resmi dengan karakter langka 蚂虫另 dicatat dalam `catatan` dan `sumber_ref`.
- Validasi: JSON sah; 5 ID berurutan dan unik; 3 contoh serta 3 kata kunci per entri; 4 kegiatan per entri; tema sesuai daftar Bagian 3; jumlah Hanzi/pinyin pada contoh dan kata kunci cocok; sumber URL tersedia; seluruh tanggal lunar mengikuti aturan penetapan waktu. Tidak ada prompt, batch historis, register duplikasi, `main`, atau repo `mandarin_app` yang diubah.
- Commit data terakhir: `ec255a568e1c7bdf1be57ee3f5d8018c05844a51`.


## 2026-12-13 — Pembuatan FT Batch 75 (FT-371–FT-375)
- Setelah persetujuan pengguna atas lima kandidat, dibuat `FT/batch_75_hasil.json` berisi: 春节（行花街） (FT-371), 俄罗斯族巴斯克节 (FT-372), 诺茹孜节 (FT-373), 江孜达玛节 (FT-374), dan 塔塔尔族撒班节 (FT-375).
- Sumber utama seluruh entri adalah dokumentasi resmi 中国非物质文化遗产网. Kandidat dipilih setelah pemeriksaan nama terhadap register/batch terdahulu; pemeriksaan nama bukan klaim bahwa seluruh kemungkinan relasi semantik telah habis.
- Penanggalan mengikuti dasar tradisi: FT-371 腊月廿八 sebagai awal rentang hingga 除夕; FT-372 null karena mengikuti kalender Paskah Ortodoks; FT-373 null karena mengikuti kalender Kazakh dan ekuinoks musim semi; FT-374 null karena tanggalnya memakai kalender Tibet; FT-375 null karena jadwal bervariasi dan sumber mencatat bentuk regional yang berbeda.
- Makanan hanya dicatat bila sumber menyebut hidangan tertentu: FT-372 古里契; FT-373 诺茹孜饭、熏马肠、熏肉. Entri lain dibiarkan kosong karena sumber yang digunakan tidak mengidentifikasi hidangan festival tertentu secara memadai.
- Validasi teknis pasca-koreksi: JSON berhasil diparse; lima ID FT-371–FT-375 unik dan berurutan; tiap entri memiliki tiga contoh, tiga kata kunci, dan empat kegiatan dengan nama daerah; tema menggunakan 1–3 nilai resmi; jumlah karakter Hanzi cocok dengan jumlah suku kata pinyin pada contoh dan kata kunci; sumber URL tersedia.
- Commit pembuatan data: `8358767c76484c029e49dbface0383da6649d2fc`. Koreksi pinyin dan tema: `6c724c3e14e39e0d19d51b61f156b7f7e1cb3a83`. Blob batch terakhir: `ffbdebb48edfbb8c267dc729ede88f31cbd7506b`.
- Tidak ada prompt resmi, batch terdahulu, register historis, branch `main`, atau repo `mandarin_app` yang diubah.
- Status: Batch 75 telah dibuat dan lolos pemeriksaan teknis dasar. Pemeriksaan teknis tidak menggantikan verifikasi isi selektif terhadap klaim budaya.


## 2026-12-13 — Pembuatan FT Batch 76 (FT-376–FT-380)
- Setelah persetujuan pengguna, dibuat `FT/batch_76_hasil.json` dengan lima tradisi: 春节（六盘山区春官送福） (FT-376), 春节（娘子关跑马排春节习俗） (FT-377), 春节（怀仁旺火习俗） (FT-378), 元宵节（蔚县拜灯山习俗） (FT-379), dan 中元节（资源河灯节） (FT-380).
- Sumber utama seluruh entri adalah dokumentasi resmi 中国非物质文化遗产网:
  - FT-376: https://www.ihchina.cn/project_details/23861.html
  - FT-377: https://www.ihchina.cn/art/detail/id/23859.html
  - FT-378: https://www.ihchina.cn/project_details/14905.html
  - FT-379: https://www.ihchina.cn/project_details/15072.html
  - FT-380: https://www.ihchina.cn/Article/Index/detail?id=15278
- Kandidat diperiksa terhadap register relasi FT-001–340 dan batch 69–75. Nama serta identitas lokalnya tidak menunjukkan duplikasi langsung; tradisi 春节 dan 元宵节 tetap diperlakukan sebagai praktik lokal tersendiri, bukan festival induk yang sama.
- Penanggalan: FT-376 null karena sumber tidak menentukan hari lunar tunggal untuk pertunjukan 春官送福; FT-377 null karena rangkaian berlangsung dari 腊月二十三 hingga 二月初二; FT-378 null karena praktik tercatat sepanjang periode 春节 dan 元宵节 tanpa satu tanggal khusus; FT-379 正月十五; FT-380 七月十五.
- Makanan khas dibiarkan kosong pada kelima entri. Sumber resmi tidak memberikan bukti yang cukup untuk menetapkan hidangan khusus pada tradisi lokal tersebut. FT-380 粽子灯 adalah bentuk lampion dari damar pinus, bukan makanan zongzi; tidak dikategorikan sebagai makanan khas.
- Validasi pasca-unggah: JSON berhasil diparse; lima ID FT-376–FT-380 berurutan dan unik; setiap entri memiliki tiga contoh dan tiga kata kunci; empat hingga lima kegiatan dengan nama daerah; tema memakai 1–3 nilai yang diizinkan; jumlah karakter Hanzi sesuai jumlah suku kata pinyin pada nama, contoh, dan kata kunci; semua entri memiliki URL sumber.
- Commit data: `5d387ea5a9c17c423e931afeae58a2cf8301bcc2`. Blob file: `0d4d31a593b7a791175d3703f7aa9752456c992c`.
- Tidak ada prompt resmi, batch terdahulu, register historis, branch `main`, atau repo `mandarin_app` yang diubah.
- Status: Batch 76 dibuat dan lolos validasi teknis dasar. Validasi teknis tidak menggantikan verifikasi isi independen menyeluruh.


## 2026-12-13 — FT Batch 77 (FT-381–385) dibuat
- Setelah persetujuan pengguna atas daftar revisi, dibuat `FT/batch_77_hasil.json` pada branch `audit-bagian3-v1.6-penanggalan-festival`.
- Lima entri: FT-381 元宵节（辽西朱碌科黄河阵）; FT-382 元宵节（抡花）; FT-383 元宵节（上坂关公灯）; FT-384 元宵节（永昌县卍字灯俗）; FT-385 元宵节（闽台东石灯俗）.
- Dasar sumber utama adalah laman proyek resmi 中国非物质文化遗产网 untuk masing-masing tradisi. Uraian membedakan riwayat yang dicatat dari legenda populer, menyebut wilayah secara eksplisit, dan tidak mengarang makanan khas; `makanan_khas` dibiarkan kosong karena sumber primer yang digunakan tidak menetapkan makanan lokal khusus untuk kelima tradisi.
- Penanggalan: FT-381 dan FT-385 memakai `tanggal_lunar: null` karena rangkaian berlangsung beberapa hari; FT-382, FT-383, dan FT-384 menggunakan `正月十五` sesuai dokumentasi.
- Validasi teknis pasca-unggah: JSON berhasil diparse; tepat 5 entri dengan ID berurutan FT-381–FT-385; setiap entri memiliki 3 contoh, 3 kata kunci, 4–5 adat/kegiatan dengan daerah; pinyin entri, contoh, dan kata kunci cocok dengan jumlah karakter Hanzi; seluruh sumber tercantum. Satu tema FT-382 disesuaikan agar sesuai daftar tema resmi prompt v2.0.
- Commit data awal: `c33e9f8a2e9dbbf0c8c73d506777d35f74b1cb6f`; koreksi tema: `10f56e0531f5c212df3e143cab256ed5b9ece5ec`.
- Catatan mutu: validasi mesin bukan verifikasi independen atas setiap detail budaya. Batch ini belum menjalani evaluasi ahli eksternal. Tidak ada prompt resmi, batch lama, branch `main`, atau repo `mandarin_app` yang diubah.



## 2026-12-13 — FT Batch 78 (FT-386–390)
- Setelah persetujuan pengguna atas lima kandidat, dibuat `FT/batch_78_hasil.json` pada branch `audit-bagian3-v1.6-penanggalan-festival`:
  - FT-386 元宵节（泉州闹元宵习俗） — Quanzhou, Fujian.
  - FT-387 七夕节（郧西七夕） — Yunxi, Hubei.
  - FT-388 农历二十四节气（壮族霜降节） — komunitas Zhuang di Tiandeng dan wilayah Guangxi terkait.
  - FT-389 清明节（茅山会船） — Maoshan, Xinghua, Jiangsu.
  - FT-390 腊八节习俗 — tradisi Kuil Lingyin, Hangzhou, Zhejiang.
- Sumber primer yang dipakai adalah laman 中国非物质文化遗产网:
  - FT-386: https://www.ihchina.cn/project_details/15076.html
  - FT-387: https://www.ihchina.cn/project_details/14930.html
  - FT-388: https://www.ihchina.cn/project_details/15066.html
  - FT-389: https://www.ihchina.cn/project_details/14910/
  - FT-390: https://www.ihchina.cn/art/detail/id/23622.html
- Penanggalan mengikuti dasar tradisi: FT-386 正月十五; FT-387 七月初七; FT-388 null karena mengikuti istilah matahari 霜降 dan masa sembilan hari sesudahnya; FT-389 null karena 清明 ditentukan oleh istilah matahari (kisaran sekitar 4–6 April); FT-390 腊月初八.
- Makanan khas hanya diisi jika sumber primer mendukung hubungan hidangan dengan tradisi: FT-386 mencatat 元宵丸 dan 润饼菜; FT-390 mencatat 腊八粥. FT-387, FT-388, dan FT-389 dibiarkan kosong karena bukti yang diperiksa belum cukup untuk menyatakan hidangan tertentu sebagai makanan khas tradisi tersebut. Persembahan 麦饭 pada FT-389 tidak otomatis diperlakukan sebagai makanan khas.
- Pemeriksaan struktur pasca-unggah: JSON berhasil diparse; lima ID FT-386–FT-390 berurutan; tiap entri memiliki tiga contoh, tiga kata kunci, dan lima kegiatan yang masing-masing mencantumkan daerah; tema seluruhnya memakai 1–3 nilai dari daftar resmi 28 tema; jumlah karakter Hanzi cocok dengan jumlah suku kata pinyin pada nama, contoh, dan kata kunci; semua entri memiliki URL sumber.
- Satu nilai tema pada FT-390 yang tidak termasuk taksonomi resmi diperbaiki menjadi `moral` sebelum validasi akhir.
- Commit pembuatan file: `053750fbdd4739704ad2f2c9ed995b62c4a606f5`; commit koreksi tema: `9ded1d3b4d08a9205e68c4de5415c7b76fc347f2`. Blob batch final: `6dc9a9662f8f75b5253dcb3386d81dedd7f76ca8`.
- Tidak ada perubahan pada prompt resmi, batch sebelumnya, register historis, branch `main`, atau repo `mandarin_app`.
- Catatan mutu: validasi teknis tidak membuktikan secara independen seluruh rincian budaya; setiap entri tetap dapat diperbaiki bila ditemukan bukti primer baru.


## 2026-12-13 — FT Batch 79 (FT-391–395)
- Setelah pengguna menyetujui daftar kandidat hasil rekonstruksi dan pemeriksaan sumber, dibuat `FT/batch_79_hasil.json` pada branch `audit-bagian3-v1.6-penanggalan-festival`.
- Lima entri:
  - FT-391 端午节（罗店划龙船习俗） — Luodian, Distrik Baoshan, Shanghai.
  - FT-392 端午节（安海嗦啰嗹习俗） — Anhai, Jinjiang, Fujian.
  - FT-393 中秋节（朝鲜族秋夕节） — komunitas Korea di Tieling, Liaoning.
  - FT-394 侗族萨玛节 — komunitas Dong di Rongjiang, Liping, Congjiang, Guizhou.
  - FT-395 民间社火（南庄无根架火） — Desa Nanzhuang, Distrik Yuci, Jinzhong, Shanxi.
- Sumber primer setiap entri adalah laman proyek resmi 中国非物质文化遗产网:
  - FT-391: https://www.ihchina.cn/project_details/14917.html
  - FT-392: https://www.ihchina.cn/project_details/14919.html
  - FT-393: https://www.ihchina.cn/project_details/14937.html
  - FT-394: https://www.ihchina.cn/project_details/14968/
  - FT-395: https://www.ihchina.cn/project_details/15027/
- Pemeriksaan duplikasi dilakukan terhadap nama persis pada register FT-001–340 dan batch 69–78; tidak ditemukan kecocokan nama persis untuk lima kandidat. Ini adalah pemeriksaan exact-name, bukan jaminan bahwa tidak ada kemiripan identitas/variasi nama secara semantik. Kandidat 苗族鼓藏节 tidak dipakai karena telah tercatat di inventaris.
- Penanggalan: FT-391 dan FT-392 memakai 五月初五; FT-393 memakai 八月十五; FT-394 memakai null karena tanggal ritual dapat berubah menurut desa dan kebutuhan komunitas; FT-395 memakai 正月十五.
- Makanan hanya dimasukkan jika disebut sumber: FT-391 mencatat 粽子 sebagai makanan umum Duanwu dan tidak mengklaim sebagai makanan eksklusif Luodian; FT-392 mencatat 粽子 dan 煎饦 dalam konteks kegiatan lokal; FT-393 mencatat nasi baru, arak beras, 松糕, 蒸糕, dan 打糕. FT-394 dan FT-395 memiliki `makanan_khas: []` karena sumber primer tidak menetapkan makanan khusus.
- Validasi teknis pasca-unggah: JSON berhasil diparse; tepat lima ID berurutan dan unik; seluruh entri memenuhi skema batch; masing-masing memiliki tiga contoh, tiga kata kunci, dan 4–6 kegiatan dengan lokasi; seluruh tema berasal dari taksonomi resmi 28 tema; pemeriksaan jumlah karakter Hanzi terhadap suku kata pinyin pada nama, contoh, dan kata kunci tidak menemukan selisih; semua entri menyertakan URL sumber.
- Commit pembuatan file: `905a11af4f6c2487ee5ee9e31a40b5d8363fcb74`; commit koreksi teknis/taksonomi: `df6847e2bcabbda34f3e62811a71fe30d010aba1`. Blob final: `242bc741fa4b8e871b688b2960145cb80a2f83fb`.
- Tidak ada perubahan pada prompt resmi, batch terdahulu, register historis, branch `main`, atau repo `mandarin_app`.
- Catatan mutu: validasi teknis tidak menggantikan evaluasi ahli budaya independen. Keterangan asal-usul yang berupa cerita atau keyakinan telah diatribusikan sebagai narasi sumber/masyarakat, bukan dipastikan sebagai fakta sejarah.



## 2026-12-13 — FT Batch 80 (FT-396–400)
- Setelah pengguna menyetujui lima kandidat, dibuat `FT/batch_80_hasil.json` pada branch `audit-bagian3-v1.6-penanggalan-festival`:
  - FT-396 庙会（苏州轧神仙庙会） — kawasan 阊门 dan 福济观, Suzhou, Jiangsu.
  - FT-397 庙会（赶茶场） — kawasan 玉山, Pan'an, Zhejiang.
  - FT-398 庙会（佛山祖庙庙会） — Kuil Leluhur Foshan, Guangdong.
  - FT-399 庙会（武当山庙会） — kawasan Gunung Wudang, Shiyan, Hubei.
  - FT-400 庙会（当阳关陵庙会） — Kuil Guanling, Dangyang, Hubei.
- Sumber primer seluruh entri adalah laman proyek resmi 中国非物质文化遗产网:
  - FT-396: https://www.ihchina.cn/project_details/15138.html
  - FT-397: https://www.ihchina.cn/project_details/15123.html
  - FT-398: https://www.ihchina.cn/project_details/15127.html
  - FT-399: https://www.ihchina.cn/project_details/15125
  - FT-400: https://www.ihchina.cn/project_details/15135/
- Pemeriksaan kandidat dilakukan terhadap audit duplikasi/relasi FT-001–340 dan batch 69–79. Tidak ditemukan kecocokan nama persis pada bahan pemeriksaan tersebut; pemeriksaan ini tidak diklaim sebagai pembuktian menyeluruh bahwa tidak ada kemiripan identitas atau variasi nama secara semantik di seluruh korpus.
- Penanggalan mengikuti sumber: FT-396 四月十四; FT-398 三月初三. FT-397 memakai null karena mencakup dua tanggal tahunan, 春社 正月十五 dan 秋社 十月十五. FT-399 memakai null karena memiliki dua rentang penyelenggaraan, termasuk satu rentang lintas tahun; tanggal puncak 三月初三 dan 九月初九 dicatat di catatan. FT-400 memakai null karena sumber hanya menyebut musim semi atau musim gugur tanpa tanggal lunar tertentu.
- `makanan_khas` dikosongkan pada kelima entri. Sumber utama yang digunakan tidak menetapkan hidangan tertentu sebagai makanan khas dari masing-masing tradisi; penyebutan pasar atau makanan ringan tanpa nama hidangan tidak dijadikan dasar untuk mengarang daftar makanan.
- Validasi pasca-unggah: JSON berhasil diparse; tepat lima ID berurutan FT-396–FT-400; setiap entri memiliki tiga contoh, tiga kata kunci, dan lima kegiatan yang masing-masing mencantumkan daerah; tema menggunakan nilai dari taksonomi resmi 28 tema; jumlah karakter Hanzi sesuai jumlah suku kata pinyin pada nama, contoh, dan kata kunci; seluruh entri memiliki URL sumber.
- Commit pembuatan file: `f4202ef8aa27fe3536e9bd7601609ab5ded65cca`. Blob final: `e73e1647186f8c0dfc83034d165ec0c4148ee3a3`.
- Tidak ada perubahan pada prompt resmi, batch terdahulu, register historis, branch `main`, atau repo `mandarin_app`.
- Catatan mutu: validasi teknis tidak menggantikan verifikasi ahli budaya independen. Narasi legenda/kepercayaan dibedakan dari catatan sejarah; tanggal yang tidak memiliki satu hari baku tidak dipaksakan.


## 2026-12-13 — FT Batch 81 (FT-401–FT-405)
- Setelah persetujuan pengguna atas lima kandidat, dibuat `FT/batch_81_hasil.json` pada branch `audit-bagian3-v1.6-penanggalan-festival`:
  - FT-401 赫哲族乌日贡大会 — komunitas Hezhe di Tongjiang dan wilayah Heilongjiang; sekitar 五月十五, pertemuan modern empat tahunan sejak 1997.
  - FT-402 花儿（丹麻土族花儿会） — Kota Danma, Kabupaten Otonom Tu Huzhu, Qinghai; 六月十三, lima hari setiap tahun.
  - FT-403 锡伯族喜利妈妈信俗 — tradisi Xibe, dengan rincian ritual yang didokumentasikan pada keluarga Wu Jishan di Desa Bajiazi, Shenyang; 腊月十六, penghormatan juga pada 除夕, benda ritual ditampilkan sampai 二月初二.
  - FT-404 民间信俗（梅日更召信俗） — Meirigeng Zhao, Jiuyuan, Baotou; beberapa tanggal ritual sepanjang tahun sehingga `tanggal_lunar` null.
  - FT-405 民间信俗（汤和信俗） — Desa Ningcun, Longwan, Wenzhou; 七月十五, rangkaian lima hari pada Festival Zhongyuan.
- Sumber primer: 中国非物质文化遗产网 untuk kelima entri:
  - FT-401: https://www.ihchina.cn/project_details/23619/
  - FT-402: https://www.ihchina.cn/project_details/20074
  - FT-403: https://www.ihchina.cn/project_details/15154/
  - FT-404: https://www.ihchina.cn/project_details/15153.html
  - FT-405: https://www.ihchina.cn/project_details/15146
- Penanggalan: FT-401 五月十五 (sekitar tanggal tersebut menurut sumber); FT-402 六月十三; FT-403 腊月十六 sebagai hari lahir 喜利妈妈 dengan rangkaian ritual keluarga pada 除夕 dan penutupan/pengembalian benda ritual 二月初二; FT-404 null karena meliputi 正月十五、五月初五、七月十三、八月十五、腊月二十三; FT-405 七月十五.
- Makanan khas hanya diisi untuk FT-403 dengan 特赫勒 (makanan berbahan soba) karena disebut eksplisit oleh sumber pada 二月初二. FT-401 menyebut 塔尔卡 tetapi tidak memberi uraian memadai untuk mengidentifikasi hidangannya; entri lain tidak dipaksakan memiliki makanan khas.
- Pemeriksaan kandidat dilakukan terhadap register relasi FT-001–340 dan batch terdahulu 69–80. Tidak ditemukan kecocokan nama persis untuk kelima kandidat. Ini merupakan pemeriksaan exact-name dan bukan jaminan bahwa seluruh kemiripan semantik atau variasi nama telah dieliminasi. FT-402 diperlakukan sebagai tradisi lokal Danma, bukan seluruh rumpun Hua’er; FT-405 dibedakan dari kebiasaan Zhongyuan umum; FT-404 dibedakan sebagai rangkaian kuil lokal, bukan sekadar ritual ovoo.
- Validasi teknis setelah koreksi: JSON berhasil diparse; tepat lima ID berurutan FT-401–FT-405; setiap entri memiliki tiga contoh, tiga kata kunci, dan lima kegiatan berlokasi; tema memakai 1–3 nilai dari taksonomi resmi 28 tema; jumlah karakter Hanzi sesuai jumlah suku kata pinyin pada nama, contoh, dan kata kunci; tidak ada campuran bahasa Indonesia pada teks kegiatan berbahasa Mandarin; seluruh entri memiliki URL sumber.
- Commit pembuatan file: `291612d74ce12ba0a736d358d76d2e7830d7c81c`. Commit koreksi taksonomi dan teks kegiatan: `1615d21d1166e1cc39f9b16e8e3682591e6313b8`. Blob final: `3420948b0e6bcb3f64c33664e7a3955cad848b6b`.
- Tidak ada perubahan pada prompt resmi, batch terdahulu, register historis, branch `main`, atau repo `mandarin_app`.
- Catatan mutu: validasi teknis tidak menggantikan evaluasi ahli budaya independen. Khusus FT-403, rentang pewarisan sembilan generasi merujuk pada keluarga yang disebut sumber, bukan penanggalan pasti seluruh tradisi Xibe. Untuk FT-404, kronologi tokoh dan pendirian kuil tidak ditafsirkan melampaui keterangan sumber.

## 2026-12-13 — FT batch 82 (FT-406–FT-410)
- Dibuat `FT/batch_82_hasil.json` pada branch `audit-bagian3-v1.6-penanggalan-festival`, berisi lima entri: 苗族四月八姑娘节 (Suining), 藏历年 (Lhasa), 阔时节 (komunitas Lisu di Yunnan), 祭典（老子祭典） (Luyi), dan 景颇族目瑙纵歌 (Longchuan/Dehong).
- Semua entri ditelusuri ke halaman proyek resmi 中国非物质文化遗产网. Rincian tanggal, lokasi, ritual, dan makanan dibatasi pada keterangan sumber; tidak menambahkan makanan untuk Laozi祭典 atau 目瑙纵歌 karena sumber utama tidak mencantumkan hidangan khas.
- Catatan anti-duplikasi: 苗族四月八姑娘节 di sini dibatasi pada bentuk lokal Suining, terutama kepulangan perempuan yang telah menikah ke rumah orang tua, penghormatan leluhur perempuan, 黑饭, dan kegiatan lokal. Sumber mencantumkan proyek terkait 苗族四月八 di Jishou; kedua cakupan tidak digabungkan.
- Kalender: 藏历年 memakai kalender Tibet dan 阔时节 memiliki waktu yang berubah menurut kebiasaan/kalender lokal; keduanya ditulis dengan `tanggal_lunar: null`. 藏历年 dijelaskan sebagai 藏历正月初一至十五; 阔时节 dijelaskan dengan rentang umum 农历十二月初五至次年正月初十 dan penanda lokal. Tiga entri lainnya memakai tanggal lunar yang dinyatakan sumber.
- Validasi teknis setelah unggah: JSON berhasil diparse; lima ID berurutan FT-406–FT-410; masing-masing memiliki tiga contoh, tiga kata kunci, 4–6 kegiatan berlokasi, tema dari taksonomi 28 nilai, URL sumber, dan jumlah karakter Hanzi sesuai jumlah suku kata pinyin untuk nama, contoh, serta kata kunci. Pemeriksaan menemukan dan memperbaiki satu campuran bahasa pada uraian filosofis 藏历年.
- Sumber utama:
  - FT-406: https://www.ihchina.cn/project_details/15098/
  - FT-407: https://www.ihchina.cn/project_details/15289/
  - FT-408: https://www.ihchina.cn/art/detail/id/23616.html
  - FT-409: https://www.ihchina.cn/project_details/23617.html
  - FT-410: https://www.ihchina.cn/project_details/14949.html
- Tidak ada perubahan pada `main`, prompt resmi, batch sebelumnya, daftar induk relasi, atau repo `mandarin_app`.


## 2026-12-13 — FT Batch 83 (FT-411–FT-415)
- Setelah persetujuan pengguna atas lima kandidat, dibuat `FT/batch_83_hasil.json` pada branch `audit-bagian3-v1.6-penanggalan-festival`:
  - FT-411 歌会（四十八寨歌节） — 13 arena nyanyian di kawasan Sungai Qingshui, Tianzhu, Guizhou.
  - FT-412 歌会（瑞云四月八） — tradisi She Desa Ruiyun, Fuding, Fujian.
  - FT-413 花儿（瞿昙寺花儿会） — pertemuan nyanyian Hua’er dan pekan kuil Qutan, Ledu, Qinghai.
  - FT-414 祭祖习俗（太公祭） — penghormatan keluarga dan publik kepada Liu Ji/Liu Bowen di Nantian, Wencheng, Zhejiang.
  - FT-415 庙会（绍兴舜王庙会） — pekan kuil penghormatan kepada Shun di Kuil Shunwang Shuangjiangxi, Shaoxing, Zhejiang.
- Sumber primer seluruh entri adalah laman proyek resmi 中国非物质文化遗产网:
  - FT-411: https://www.ihchina.cn/project_details/15293/
  - FT-412: https://www.ihchina.cn/project_details/15292/
  - FT-413: https://www.ihchina.cn/project_details/12439.html
  - FT-414: https://www.ihchina.cn/project_details/15220.html
  - FT-415: https://www.ihchina.cn/project_details/23882.html
- Penanggalan mengikuti sumber: FT-411 null karena 13 arena masing-masing memiliki tanggal lokal berbeda dalam rentang bulan ketiga hingga kesembilan lunar; FT-412 四月初八; FT-413 六月十四至十六 (rentang tiga hari, sehingga tanggal_lunar null); FT-414 null karena memiliki ritual keluarga pada 正月初一 dan 六月十五 serta公祭 pada 六月十五; FT-415 null karena berlangsung 九月廿四至廿八.
- Makanan hanya dicatat bila sumber menyebut nama hidangan: FT-412 mencatat 牛角粽 dan 畲饭. FT-411, FT-413, FT-414, dan FT-415 memakai daftar makanan kosong karena sumber primer tidak menetapkan makanan khas khusus.
- Batas cakupan anti-duplikasi: FT-411 berfokus pada 13歌场 dan nyanyian berbahasa Dong di Tianzhu, bukan semua festival nyanyian etnis Dong; FT-412 dibatasi pada komunitas She Desa Ruiyun dan tidak digeneralisasi ke semua perayaan 四月八; FT-413 adalah bentuk lokal Hua’er yang terikat dengan pekan kuil Qutan dan tidak mengulang cakupan umum 花儿; FT-414 berpusat pada Liu Ji dan tradisi Nantian, bukan semua ritual leluhur; FT-415 berpusat pada Kuil Shunwang Shuangjiangxi dan jaringan desa Shaoxing, bukan semua祭舜.
- Validasi teknis pasca-unggah dan koreksi: JSON berhasil diparse; tepat lima ID berurutan FT-411–FT-415; setiap entri memiliki tiga contoh, tiga kata kunci, dan 4–5 kegiatan dengan lokasi; tema memakai 1–3 nilai dari taksonomi resmi prompt v2.0; jumlah karakter Hanzi sesuai jumlah suku kata pinyin pada nama, contoh, dan kata kunci; semua entri memiliki URL sumber. Pemeriksaan awal menemukan tema ekonomi yang tidak diizinkan pada FT-415; diperbaiki menjadi tema yang ada pada taksonomi resmi sebelum validasi akhir.
- Commit pembuatan data: ec9964f61493812548c4d54f08cf4ca11f915d82. Commit koreksi tema: 754543f301226f23f10a9ee112d8d4a6e9cb3bbd. Blob final batch: 497ee39fd69015369298b7b005a0ead991bcd46c.
- Tidak ada perubahan pada prompt resmi, batch sebelumnya, daftar induk relasi, branch `main`, atau repo `mandarin_app`.
- Catatan mutu: validasi teknis tidak menggantikan evaluasi ahli budaya independen. Narasi mengenai tokoh, tradisi dan kepercayaan dibatasi pada keterangan sumber resmi; pandangan tradisi setempat tidak disajikan sebagai fakta historis yang melampaui bukti.


## 2026-12-13 — FT Batch 84 (FT-416–FT-420)
- Setelah persetujuan pengguna, dibuat `FT/batch_84_hasil.json` pada branch `audit-bagian3-v1.6-penanggalan-festival`, berisi:
  - FT-416 庙会（丫髻山庙会） — Gunung Yaji, Liujiadian, Pinggu, Beijing.
  - FT-417 庙会（圣堂庙会） — Kuil Shengtang dan kawasan Danau Yangcheng, Xiangcheng, Suzhou, Jiangsu.
  - FT-418 民间信俗（六十棵榆树祭） — 榆树壕, Bayan Xili Gacha, Chengchuan, Otog Qian Banner, Ordos, Mongolia Dalam.
  - FT-419 民间信俗（小白龙信俗） — Lüxiang, Jinshan, Shanghai.
  - FT-420 庙会（上海龙华庙会） — Kuil Longhua, Xuhui, Shanghai.
- Sumber primer seluruh entri adalah laman proyek resmi 中国非物质文化遗产网:
  - FT-416: https://www.ihchina.cn/project_details/23879.html
  - FT-417: https://www.ihchina.cn/project_details/23881.html
  - FT-418: https://www.ihchina.cn/project_details/23888.html
  - FT-419: https://www.ihchina.cn/project_details/23889.html
  - FT-420: https://www.ihchina.cn/project_details/15122.html
- Penanggalan: FT-416 null karena sumber mencatat perubahan jadwal historis (Ming: 四月十八 sebagai hari utama; awal Qing: 四月初一至二十); FT-417 null karena puncak arak-arakan disebut 三月廿七至廿八 sedangkan keseluruhan会期 tiga hari; FT-418 五月初三; FT-419 三月初三; FT-420 null karena tanggal tradisional berubah dari 三月初三 menjadi 三月十五 pada masa Qing dan pelaksanaan modern umumnya 清明前后.
- Makanan hanya dicatat bila sumber resmi menyebut nama yang jelas: FT-418 mencatat 羊背子、奶食品、饼子 sebagai persembahan; FT-419 白龙糕; FT-420 龙华羊肉、龙华五香豆、龙华豆腐干、龙华素斋. FT-416 dan FT-417 memakai daftar makanan kosong karena sumber tidak menetapkan nama makanan khas tertentu.
- Batas cakupan anti-duplikasi: FT-416 berfokus pada Gunung Yaji dan信仰碧霞元君, tidak digabung dengan妙峰山庙会; FT-417 berpusat pada东岳大帝 dan jaringan desa Danau Yangcheng, berbeda dari FT-415 绍兴舜王庙会; FT-418 adalah ritual kelompok pohon elm 榆树壕, bukan ritual penghormatan alam secara umum; FT-419 dibatasi pada komunitas吕巷 dan legenda小白龙, bukan festival naga umum; FT-420 adalah tradisi perkotaan Kuil Longhua, dengan perpaduan upacara Buddha, perdagangan musim semi, kuliner, dan hiburan.
- Validasi pasca-unggah: JSON berhasil diparse; lima ID berurutan FT-416–FT-420; setiap entri memiliki tiga contoh, tiga kata kunci, 4–6 kegiatan dengan lokasi; jumlah karakter Hanzi sesuai jumlah suku kata pinyin pada nama, contoh, dan kata kunci; setiap makanan memiliki daerah; semua entri memiliki URL sumber resmi; jumlah tema per entri 1–3. Validasi teknis lulus.
- Commit pembuatan file: `6bddb11e8f35745e53002a5fa4148cc305f42d19`. Blob final: `28526a936c535eb5f11f0123b6b4836b4f59f7fd`.
- Tidak ada perubahan pada prompt resmi, batch sebelumnya, daftar induk relasi, branch `main`, atau repo `mandarin_app`.
- Catatan mutu: legenda pohon elm dan naga putih ditandai sebagai versi populer/tradisi lokal, bukan fakta sejarah yang telah dibuktikan. Untuk FT-416 dan FT-420, tanggal historis tidak dipaksakan menjadi satu tanggal lunar tetap.


## 2026-12-13 — FT Batch 85 (FT-421–FT-425)
- Setelah persetujuan pengguna, dibuat `FT/batch_85_hasil.json` pada branch `audit-bagian3-v1.6-penanggalan-festival`, berisi:
  - FT-421 庙会（方岩庙会） — 胡公祠, 方岩山, 永康市, 浙江省.
  - FT-422 庙会（金村庙会） — 永昌寺, 金村, 塘桥镇, 张家港市, 江苏省.
  - FT-423 端午节（泽林旱龙舟） — 泽林村, 鄂州市, 湖北省.
  - FT-424 端午节（道州龙船习俗） — 道县, 永州市, 湖南省.
  - FT-425 清明节（介休寒食清明习俗） — 介休市及晋中地区, 山西省.
- Sumber primer resmi 中国非物质文化遗产网:
  - FT-421: https://www.ihchina.cn/project_details/15130.html
  - FT-422: https://www.ihchina.cn/project_details/15139.html
  - FT-423: https://www.ihchina.cn/project_details/14925.html
  - FT-424: https://www.ihchina.cn/art/detail/id/23862.html
  - FT-425: https://www.ihchina.cn/project_details/14909/
- Penanggalan:
  - FT-421 tanggal_lunar null karena rentang berlangsung dari awal bulan kedelapan lunar hingga重阳节; dua puncak disebut sekitar八月十三 dan重阳节.
  - FT-422 tanggal_lunar 四月初八; rangkaian utama berlangsung sekitar tiga hari.
  - FT-423 tanggal_lunar null karena ritual utama berlangsung pada rentang五月十五至五月十八.
  - FT-424 tanggal_lunar null karena rangkaian dimulai sekitar satu bulan sebelum端午节 dan tidak memiliki satu hari mulai baku dalam sumber.
  - FT-425 tanggal_lunar null karena Qingming ditentukan oleh istilah matahari; perkiraan tanggal sipil ditulis sekitar 4–6 April.
- Makanan dicatat secara konservatif: FT-422 mencatat面条 dan汤圆 karena sumber secara eksplisit menyebut warga membuat dan membagikannya kepada peziarah; FT-425 hanya mencatat冷食 sebagai praktik makanan yang secara eksplisit didokumentasikan. FT-421, FT-423, dan FT-424 menggunakan daftar makanan kosong.
- Batas identitas dan anti-duplikasi:
  - FT-421 berfokus pada胡公祠 di方岩山 dan penghormatan kepada胡则; tidak digabung dengan庙会 lokal lain hanya karena berada dalam rumpun proyek nasional yang sama.
  - FT-422 berpusat pada永昌寺 dan penghormatan kepada金七, dengan浴佛 serta出会; identitasnya dibatasi pada金村.
  - FT-423 adalah旱龙舟 yang diarak di darat di泽林村, berbeda dari lomba perahu naga air dan dari ritual perahu naga Daozhou.
  - FT-424 adalah rangkaian ritual perahu naga berbasis desa dan marga di道县, dengan ragam kepala perahu dan ritual yang tidak sama dengan泽林旱龙舟.
  - FT-425 berfokus pada tradisi lokal介休寒食清明, bukan entri umum清明节. Kisah介子推 ditandai sebagai versi tradisi/legenda, bukan kepastian sejarah.
- Pemeriksaan duplikasi dilakukan terhadap daftar induk relasi FT-001–FT-340 dan batch 69–84. Tidak ditemukan kecocokan nama persis pada inventaris yang diperiksa. Batas pemeriksaan dicatat: daftar induk relasi berisi relasi/kelompok duplikasi, bukan inventaris teks penuh seluruh entri FT-001–FT-340; pemeriksaan nama persis tidak menjamin ketiadaan relasi semantik yang lebih luas.
- Validasi pasca-unggah: JSON berhasil diparse; tepat lima ID berurutan FT-421–FT-425; tiap entri memiliki tiga contoh, tiga kata kunci, 4–6 kegiatan dengan lokasi; tema 1–3 nilai dari taksonomi yang diizinkan; sumber resmi tersedia untuk semua entri; jumlah karakter Hanzi cocok dengan jumlah suku kata pinyin pada nama, contoh, dan kata kunci; setiap makanan memiliki daerah. Validasi teknis lulus.
- Commit pembuatan file: 3b798d24516dac5fe66817f44ed0764a3282e30a. Blob final batch: 9026c666a7f56c577665e23f692702f6015f8498.
- Tidak ada perubahan pada prompt resmi, batch sebelumnya, daftar induk relasi, branch `main`, atau repo `mandarin_app`.
- Catatan mutu: validasi struktur dan konsistensi bahasa tidak menggantikan evaluasi ahli budaya independen. Uraian ritual keagamaan dan kepercayaan ditulis secara deskriptif, tidak sebagai klaim khasiat atau fakta sejarah yang melampaui sumber.


## 2026-12-13 — FT Batch 86 (FT-426–FT-430)
- Setelah persetujuan pengguna, dibuat `FT/batch_86_hasil.json` pada branch `audit-bagian3-v1.6-penanggalan-festival`, berisi:
  - FT-426 祭祖习俗（徽州祠祭） — tradisi ritual leluhur Huizhou, dengan contoh praktik spesifik di Mashan dan Taoyuan, Qimen, Anhui.
  - FT-427 庙会（丰都庙会） — 名山, Fengdu, Chongqing.
  - FT-428 庙会（北山庙会） — Gunung Beishan, Kota Jilin, Jilin.
  - FT-429 庙会（西山万寿宫庙会） — Istana Wanshou, Xishan, Xinjian, Nanchang, Jiangxi.
  - FT-430 庙会（晋祠庙会） — Kompleks Jinci, Jinyuan, Taiyuan, Shanxi.
- Sumber primer resmi 中国非物质文化遗产网:
  - FT-426: https://www.ihchina.cn/art/detail/id/15225.html
  - FT-427: https://www.ihchina.cn/project_details/15142.html
  - FT-428: https://www.ihchina.cn/art/detail/id/15129.html
  - FT-429: https://www.ihchina.cn/project_details/15133/
  - FT-430: https://www.ihchina.cn/project_details/15120/
- Penanggalan: seluruh entri memakai `tanggal_lunar: null` karena FT-426 memiliki beberapa musim dan hari ritual lokal; FT-427 tidak menetapkan tanggal tetap dan diselenggarakan tahunan/dua tahunan; FT-428 memiliki empat tanggal perayaan berbeda (四月初八、四月十八、四月二十八、五月十三); FT-429 merupakan masa ziarah 七月二十至九月初一 dengan pembukaan 八月初一; FT-430 dimulai 七月初一 dan hari utama 七月初二. Semua rincian tanggal dicantumkan dalam catatan masing-masing.
- Makanan hanya dicatat jika sumber menyebut secara eksplisit: FT-426 mencatat米酒 di Mashan serta整羊 dan整猪 sebagai persembahan大祭 marga Chen di Taoyuan. FT-427–FT-430 menggunakan daftar makanan kosong.
- Batas identitas: FT-426 adalah ritual leluhur klan Huizhou dengan variasi lokal yang ditunjukkan; FT-427 berpusat pada名山香会 Fengdu; FT-428 khusus kompleks kuil Gunung Beishan di Kota Jilin; FT-429 khusus Istana Wanshou Xishan dan tradisi penghormatan许逊; FT-430 khusus penghormatan邑姜 di圣母殿 dan opera di水镜台. Nama-nama yang sudah tercatat dalam inventaris atau batch sebelumnya tidak dipakai ulang.
- Pemeriksaan anti-duplikasi dilakukan terhadap daftar induk relasi FT-001–FT-340 serta file batch 69–85. Pencocokan nama kandidat tidak menemukan kecocokan; batas pemeriksaan semantik tetap berlaku karena daftar induk merupakan indeks relasi, bukan pengganti audit budaya komparatif menyeluruh.
- Validasi pasca-unggah: JSON berhasil diparse; tepat lima ID berurutan FT-426–FT-430; setiap entri memiliki tiga contoh, tiga kata kunci, 4–6 kegiatan dengan lokasi, 1–3 tema, serta sumber primer. Pemeriksaan jumlah karakter Hanzi terhadap suku kata pinyin pada nama, contoh, dan kata kunci lulus untuk seluruh entri. Semua makanan memiliki daerah. Tidak ditemukan kesalahan struktur pada validasi ini.
- Commit pembuatan file: `fbe621ddda680b3afb7d47c814636fa8aee49218`. Blob batch terverifikasi: `fd37636b3f3276fefaec35642c155e3deaffbae0`.
- Tidak ada perubahan pada prompt resmi, batch sebelumnya, daftar induk relasi, branch `main`, atau repo `mandarin_app`.
- Catatan mutu: penanggalan dan praktik dibatasi pada sumber resmi; legenda Tao tentang许逊 ditandai sebagai kepercayaan, bukan fakta sejarah. Daftar makanan tidak ditambah berdasarkan dugaan.

## 2026-12-13 — FT Batch 87 (FT-431–FT-435)
- Setelah persetujuan pengguna, dibuat `FT/batch_87_hasil.json` pada branch `audit-bagian3-v1.6-penanggalan-festival`, berisi:
  - FT-431 庙会（武当山庙会） — kawasan Pegunungan Wudang, Shiyan, Hubei.
  - FT-432 庙会（佛山祖庙庙会） — Kuil Leluhur Foshan, Guangdong.
  - FT-433 庙会（当阳关陵庙会） — Kuil Guanling, Dangyang, Hubei.
  - FT-434 庙会（赶茶场） — 玉山古茶场, 马塘村, 玉山镇, Pan'an, Zhejiang.
  - FT-435 庙会（贵德六月庙会） — Guide, Prefektur Otonom Tibet Hainan, Qinghai; dilaksanakan bersama 周屯村 dan 刘屯村.
- Sumber primer resmi 中国非物质文化遗产网:
  - FT-431: https://www.ihchina.cn/project_details/15125
  - FT-432: https://www.ihchina.cn/project_details/15127.html
  - FT-433: https://www.ihchina.cn/project_details/15135/
  - FT-434: https://www.ihchina.cn/project_details/15123.html
  - FT-435: https://www.ihchina.cn/project_details/23886.html
- Penanggalan:
  - FT-431 memakai tanggal_lunar null karena memiliki dua periode会期: 腊月二十三至次年三月十六 dan 九月初一至初十; puncak disebut 三月初三 dan 九月初九.
  - FT-432 memakai 三月初三 sebagai hari utama北帝诞; rangkaian ritual lain dicatat terpisah dalam catatan.
  - FT-433 memakai tanggal_lunar null karena sumber hanya menyebut musim semi atau musim gugur tanpa tanggal tetap.
  - FT-434 memakai tanggal_lunar null karena春社 berlangsung 正月十五 dan秋社 十月十五.
  - FT-435 memakai tanggal_lunar null karena会期 merupakan rentang 六月十九至二十五.
- Makanan: kelima entri memakai `makanan_khas: []`. Sumber primer tidak menyebut makanan khas tertentu; perdagangan teh pada FT-434 tidak dianggap sebagai bukti hidangan.
- Batas identitas dan anti-duplikasi: FT-431 khusus kegiatan ziarah Wudang dengan dua periode tahunan; FT-432 khusus 北帝诞 di Kuil Leluhur Foshan; FT-433 khusus penghormatan Guan Yu di Guanling, Dangyang; FT-434 khusus pasar teh kuno Yushan dan penghormatan茶神; FT-435 khusus prosesi bersama dua desa di Guide. Pemeriksaan nama dilakukan terhadap daftar induk relasi FT-001–FT-340 serta batch sebelumnya. Tidak ditemukan kecocokan nama identik pada inventaris yang diperiksa. Pemeriksaan nama tidak menjamin ketiadaan hubungan tematik yang lebih luas.
- Validasi sebelum unggah: JSON berhasil diserialisasi; tepat lima ID berurutan FT-431–FT-435; tiap entri memiliki tiga contoh, tiga kata kunci, 5–6 kegiatan dengan lokasi, 1–3 tema dari taksonomi yang diizinkan, serta URL sumber primer. Pemeriksaan jumlah karakter Hanzi terhadap jumlah suku kata pinyin pada nama, contoh, dan kata kunci lulus untuk semua entri. Seluruh daftar makanan kosong karena tidak ada bukti makanan khas yang memenuhi standar sumber.
- Commit pembuatan file: 9c4ca43327a4c67a63001e488880b04c92ab639a.
- Tidak ada perubahan pada prompt resmi, batch sebelumnya, daftar induk relasi, branch `main`, atau repo `mandarin_app`.
- Catatan mutu: keterangan sejarah dan kepercayaan diatribusikan kepada sumber resmi; legenda yang tidak diperlukan tidak ditambahkan. Validasi struktur tidak menggantikan penilaian ahli budaya independen.



## 2026-12-13 — FT Batch 88 (FT-436–FT-440)
- Setelah persetujuan pengguna, dibuat `FT/batch_88_hasil.json` pada branch `audit-bagian3-v1.6-penanggalan-festival`, berisi:
  - FT-436 民间信俗（长洲太平清醮） — Pulau Cheung Chau, Hong Kong; tradisi Tai Ping Ching Jiu, 包山, 飘色巡游, dan 平安包.
  - FT-437 民间信俗（鱼行醉龙节） — komunitas pedagang ikan Makau; 醉龙, 舞醒狮, dan makan bersama 龙船头长寿饭.
  - FT-438 民间信俗（悦城龙母诞） — 悦城龙母祖庙, Yuecheng, Deqing, Guangdong; dua periode perayaan 龙母生辰诞 dan 龙母得道诞.
  - FT-439 民间信俗（孝子祭） — 太太殿/周王庙 dan desa-desa terkait di Fuyang, Zhejiang; penghormatan kepada 周雄 dan prosesi lintas desa.
  - FT-440 民间信俗（清水祖师信俗） — 清水岩, Anxi, Quanzhou, Fujian; 迎春绕境 dan 请三忠火.
- Sumber primer resmi 中国非物质文化遗产网:
  - FT-436: https://www.ihchina.cn/project_details/15160/
  - FT-437: https://www.ihchina.cn/project_details/15161.html
  - FT-438: https://www.ihchina.cn/project_details/15159/
  - FT-439: https://www.ihchina.cn/project_details/15162.html
  - FT-440: https://www.ihchina.cn/project_details/15156.html
- Penanggalan:
  - FT-436 memakai tanggal_lunar null karena sumber hanya menetapkan bulan keempat lunar, tanpa satu hari baku; perebutan包山 biasanya berlangsung pada malam terakhir.
  - FT-437 memakai 四月初八 sebagai hari utama; makan龙船头长寿饭 berlangsung pada malam sebelumnya, 四月初七.
  - FT-438 memakai tanggal_lunar null karena ada dua rentang: 五月初一至初八 dan 八月初一至初八.
  - FT-439 memakai tanggal_lunar null karena terdapat dua tanggal tahunan, 三月初三 dan 九月初九.
  - FT-440 memakai tanggal_lunar null karena sumber hanya menetapkan kegiatan selama Festival Musim Semi selama tiga hari tanpa tanggal lunar tetap.
- Makanan hanya dicatat bila disebut eksplisit oleh sumber primer: FT-436 mencatat莲蓉包（平安包）; FT-437 mencatat龙船头长寿饭. FT-438–FT-440 memakai daftar makanan kosong. Persembahan ritual seperti 三牲、五谷、果蔬 pada FT-439 tidak otomatis diklasifikasikan sebagai makanan khas; teh persembahan FT-440 juga tidak dianggap hidangan.
- Batas identitas dan anti-duplikasi: pencocokan nama kandidat dilakukan terhadap daftar induk relasi FT-001–FT-340 dan file batch 69–87; tidak ditemukan kecocokan nama persis. Daftar induk adalah indeks relasi, bukan salinan penuh seluruh entri FT-001–FT-340, sehingga pencocokan ini tidak membuktikan ketiadaan semua kemungkinan kemiripan semantik. Kelima entri dibatasi pada lokasi, komunitas, objek penghormatan, dan rangkaian kegiatan yang dinyatakan sumber primer.
- Validasi final setelah unggah: JSON berhasil diparse; tepat lima ID berurutan FT-436–FT-440; setiap entri memiliki tiga contoh dan tiga kata kunci; 5–6 kegiatan dengan lokasi; 1–3 tema dari taksonomi yang diizinkan; seluruh entri memiliki URL sumber primer. Jumlah karakter Hanzi sesuai jumlah suku kata pinyin pada nama, contoh, kata kunci, dan nama makanan. Aturan khusus bahwa tema `lainnya` hanya boleh digunakan sendirian juga diperiksa; tidak ada pelanggaran.
- Commit terakhir yang memperbarui batch agar sesuai taksonomi tema resmi: `e868c198ae9a6c11b2475beaa91fc08e0f9f5f01`. Blob final terverifikasi: `7f53d671fcc12c1106c5ae896dbf9d07c082f0c2`.
- Tidak ada perubahan pada prompt resmi, batch sebelumnya, daftar induk relasi, branch `main`, atau repo `mandarin_app`.
- Catatan mutu: narasi kepercayaan dan legenda ditandai sebagai keyakinan atau keterangan sumber, bukan fakta empiris yang diverifikasi terpisah. Tidak ada tanggal, makanan, atau detail ritual yang ditambahkan berdasarkan dugaan.


## 2026-12-13 — FT Batch 89 (FT-441–FT-445)
- Setelah persetujuan pengguna, dibuat `FT/batch_89_hasil.json` pada branch `audit-bagian3-v1.6-penanggalan-festival`, berisi:
  - FT-441 民间信俗（延平郡王信俗） — tradisi penghormatan Zheng Chenggong di Xiamen dan Shijing, Nan'an, Fujian.
  - FT-442 民间信俗（澳门土地信俗） — tradisi penghormatan Dewa Tanah di lingkungan permukiman Makau.
  - FT-443 民间信俗（岷县青苗会） — ritual 坐床、取水、坐庙 di sebagian desa Kecamatan Suolong, Minxian, Gansu.
  - FT-444 民间信俗（同心莲花山青苗水会） — ritual 取水、过关、献水 di Gunung Lianhua, Tongxin, Ningxia.
  - FT-445 民间信俗（澳门哪吒信俗） — tradisi Nezha yang berpusat pada dua kuil di Makau.
- Sumber primer resmi 中国非物质文化遗产网:
  - FT-441: https://www.ihchina.cn/project_details/23890.html
  - FT-442: https://www.ihchina.cn/project_details/23891.html
  - FT-443: https://www.ihchina.cn/project_details/15177.html
  - FT-444: https://www.ihchina.cn/project_details/15178.html
  - FT-445: https://www.ihchina.cn/project_details/15180.html
- Penanggalan:
  - FT-441 memakai tanggal_lunar null karena sumber tidak menetapkan satu tanggal lunar baku.
  - FT-442 memakai 二月初二 sebagai hari 土地诞.
  - FT-443 memakai tanggal_lunar null karena 坐床 berlangsung 六月初六至十二 dan kegiatan 取水 serta 坐庙 menyusul.
  - FT-444 memakai tanggal_lunar null karena rangkaian berlangsung 四月十三至十六, dengan 正会 selama tiga hari mulai 四月十五.
  - FT-445 memakai 五月十八 sebagai hari utama; kegiatan di kuil dekat 大三巴 dimulai 五月十六.
- Makanan: seluruh entri memakai `makanan_khas: []`. Sumber primer tidak menyebut nama hidangan yang dapat dipastikan sebagai makanan khas; 敬老宴 pada FT-442 disebut sebagai jamuan, tetapi menunya tidak dirinci.
- Batas identitas dan anti-duplikasi: pencocokan nama dilakukan terhadap daftar induk relasi FT-001–FT-340 serta batch 69–88. Tidak ditemukan kecocokan nama persis. FT-443 岷县青苗会 dan FT-444 同心莲花山青苗水会 sama-sama terkait harapan hujan dan air, tetapi dipertahankan sebagai identitas berbeda karena lokasi, figur/ruang ritual, kalender, dan urutan kegiatan berbeda. Pemeriksaan nama tidak menjamin ketiadaan seluruh kemungkinan relasi semantik.
- Validasi teknis: JSON berhasil diparse; tepat lima ID berurutan FT-441–FT-445; setiap entri memiliki tiga contoh, tiga kata kunci, dan 5–6 kegiatan dengan lokasi; tema memakai 1–3 nilai dari taksonomi yang disetujui; jumlah karakter Hanzi cocok dengan jumlah suku kata pinyin pada nama, contoh, dan kata kunci; seluruh entri memiliki sumber resmi. Daftar makanan kosong sesuai standar bukti. Validasi teknis akhir dilakukan setelah koreksi satu properti tambahan yang tidak termasuk skema.
- Commit pembuatan file: 273d387a755069a8fb07e042c3cb93ba3e5375b8. Commit koreksi skema: ed58036b915724c5b1a9ebd9ccf9caa96e2fa29e.
- Tidak ada perubahan pada prompt resmi, batch sebelumnya, daftar induk relasi, branch `main`, atau repo `mandarin_app`.
- Catatan mutu: legenda Nezha dan kisah dua娘娘 pada Minxian ditandai sebagai tradisi/legenda menurut sumber, bukan fakta sejarah terverifikasi. Klaim manfaat ritual air dicatat sebagai kepercayaan peserta, bukan fakta medis.


## 2026-12-13 — FT Batch 90 dibuat dan divalidasi
- Atas persetujuan pengguna, dibuat `FT/batch_90_hasil.json` berisi lima entri FT-446–FT-450: 瑶族祝著节, 朝鲜族百种节, 尖扎达顿宴, 放河灯（松花江放河灯）, dan 徐州伏羊食俗.
- Seluruh entri disusun berdasarkan halaman proyek resmi 中国非物质文化遗产网: https://www.ihchina.cn/project_details/23609.html; https://www.ihchina.cn/art/detail/id/23608.html; https://www.ihchina.cn/project_details/23629.html; https://www.ihchina.cn/project_details/23621/; https://www.ihchina.cn/project_details/23627/.
- Tanggal dicatat sesuai dasar penetapan sumber: FT-446 农历五月二十九; FT-447 农历七月十五; FT-448 tidak memiliki tanggal tetap karena jadwal musim dingin disepakati antardesa; FT-449 tanggal lunar null karena praktik masa kini berlangsung pada beberapa kesempatan, dengan 中元节 sebagai konteks historis; FT-450 tanggal lunar null karena sumber menyebut baik kebiasaan 农历六月初六 maupun dimulainya 初伏 yang mengikuti kalender surya.
- Makanan hanya dicatat pada FT-450 karena sumber resmi secara eksplisit menyebut 羊肉 dan 新麦馍馍. Entri lain memakai `makanan_khas: []` karena halaman sumber tidak menyebut hidangan tertentu.
- Pemeriksaan duplikasi nama dilakukan terhadap `FT/daftar_induk_relasi_001_340.json` dan batch 69–89. Tidak ditemukan duplikasi nama/identitas langsung. Kemiripan tema FT-449 dengan FT-380 河灯节 dipertahankan sebagai tradisi lokal berbeda; catatan perbedaan lokasi, asal-usul, dan praktik disertakan.
- Validasi pasca-unggah: JSON berhasil diparse; tepat lima entri; masing-masing tiga contoh dan tiga kata kunci; setiap entri memiliki 6 kegiatan dengan lokasi; jumlah karakter Hanzi cocok dengan jumlah suku kata pinyin pada nama, contoh, kata kunci, dan makanan; seluruh sumber merujuk domain resmi ihchina.cn. Hasil pemeriksaan otomatis: 0 kesalahan.
- Commit pembuatan batch: `91e5d7f1232e681cf7f8bb3ad529c666c2699a2e`; blob batch terverifikasi setelah fetch ulang: `8d6122fed583d8c44851f881fbf6d9accc20333d`.
- Tidak ada perubahan pada `main`, prompt resmi, inventaris relasi, batch terdahulu, atau repo `mandarin_app`.


## 2026-12-13 — FT Batch 91 dibuat dan diverifikasi
- Setelah persetujuan pengguna dan koreksi duplikasi, dibuat `FT/batch_91_hasil.json` berisi FT-451–FT-455:
  - FT-451 布依族查白歌节 — 查白村, 顶效镇, 兴义市, Guizhou.
  - FT-452 羌族瓦尔俄足节 — 西湖寨 dan 河西村, 曲谷乡, 茂县, Sichuan.
  - FT-453 中和节（云丘山中和节） — Gunung Yunqiu, Xiangning, Shanxi.
  - FT-454 锡伯族西迁节 — komunitas Xibe di Qapqal dan wilayah Ili, Xinjiang.
  - FT-455 独龙族卡雀哇节 — desa-desa Dulong di Lembah Dulong, Gongshan, Yunnan.
- Sumber primer resmi 中国非物质文化遗产网:
  - FT-451: https://www.ihchina.cn/project_details/14963/
  - FT-452: https://www.ihchina.cn/project_details/14959.html
  - FT-453: https://www.ihchina.cn/project_details/15280/
  - FT-454: https://www.ihchina.cn/project_details/14945/
  - FT-455: https://www.ihchina.cn/project_details/14965/
  - Sumber pendukung resmi untuk FT-452 mengenai tari/variasi siklus: https://www.ihchina.cn/project_details/8425/
  - Sumber pendukung resmi untuk FT-455 mengenai pemilihan tanggal tradisional oleh tetua desa: https://www.ihchina.cn/project_details/10130/
- Koreksi anti-duplikasi: kandidat 阔时节 yang sebelumnya telah disetujui untuk slot FT-452 ternyata sudah ada sebagai FT-408 pada Batch 82. Kandidat tersebut tidak dimasukkan. Sebagai gantinya, pengguna menyetujui 羌族瓦尔俄足节. Pemeriksaan nama pada batch 69–90 dan daftar induk relasi FT-001–FT-340 tidak menemukan kecocokan nama langsung untuk kelima entri final. Daftar induk relasi adalah indeks relasi, bukan salinan penuh seluruh entri; pemeriksaan ini tidak membuktikan ketiadaan semua kemiripan semantik.
- Penanggalan:
  - FT-451: 农历六月二十一.
  - FT-452: halaman proyek utama menyebut setiap tahun pada 农历五月初五; artikel pendukung resmi yang lebih lama menyebut siklus tiga tahunan dan rentang 五月初三至初五. Perbedaan antarhalaman dicatat secara eksplisit dan tanggal entri mengikuti halaman proyek utama.
  - FT-453: 农历二月十五.
  - FT-454: 农历四月十八.
  - FT-455: tanggal_lunar null karena tanggal tradisional dipilih lokal pada 腊月 atau awal 正月; tanggal sipil 10 Januari ditetapkan pemerintah daerah pada 1991 dan tidak disamakan dengan tanggal lunar tradisional.
- Makanan dicatat hanya bila sumber resmi menyebut secara eksplisit: FT-451 mencatat 狗肉汤锅、五色糯米饭 dan 冤枉坨; FT-453 mencatat 麻花、杏仁饼、干馍片 dan 枣花. FT-452, FT-454, dan FT-455 memakai daftar makanan kosong; bahan persembahan atau minuman ritual tidak otomatis diklasifikasikan sebagai makanan khas.
- Validasi pasca-unggah: JSON berhasil diparse; tepat lima ID berurutan FT-451–FT-455; setiap entri memiliki tiga contoh, tiga kata kunci, dan enam kegiatan dengan lokasi; tema 1–3 nilai dari taksonomi yang diizinkan; seluruh entri memiliki sumber resmi. Pemeriksaan Hanzi terhadap jumlah suku kata pinyin lulus pada judul, contoh, kata kunci, dan makanan. Tidak ditemukan kesalahan pada pemeriksaan ini.
- Commit pembuatan batch: 03d36eacd07a17e050221a856b79f8d0c2e5127d. Blob final terverifikasi setelah fetch ulang: 427d2d8e64a3c266f5c7a9fc7259c6e2c7aa81dc.
- Tidak ada perubahan pada `main`, prompt resmi, daftar induk relasi, batch sebelumnya, atau repo `mandarin_app`.
- Catatan mutu: narasi legenda dan kepercayaan diatribusikan kepada sumber; klaim sejarah dibatasi pada uraian sumber resmi. Validasi teknis tidak menggantikan penilaian ahli budaya independen.

## 2026-12-13 — FT Batch 92 dibuat dan diverifikasi
- Setelah pengguna menyetujui lima kandidat, dibuat `FT/batch_92_hasil.json` dengan ID FT-456–FT-460: 小榄菊花会, 蚂拐节 (nama proyek resmi: 壮族蚂虫另节), 苗族系列坡会群, 洛阳牡丹花会, dan 瑶族盘王节还盘王愿.
- Sumber utama seluruh entri berasal dari portal resmi 中国非物质文化遗产网. FT-460 memakai halaman khusus Zixing, Hunan, bukan uraian umum Festival Panwang dari daerah lain.
- Penanggalan konservatif: 小榄菊花会 tidak memiliki tanggal tetap; 蚂拐节 dan 苗族系列坡会群 memakai rentang hari lunar sehingga `tanggal_lunar:null`; 洛阳牡丹花会 mengikuti rentang 15–25 April sekitar 谷雨 sehingga `tanggal_lunar:null`; FT-460 memakai tanggal tetap 农历十月十六.
- Tidak ada makanan khas yang dimasukkan karena halaman sumber yang dipakai tidak secara eksplisit menetapkan makanan festival sebagai makanan khas. Semua lima entri memiliki enam kegiatan berlokasi, tiga contoh, dan tiga kata kunci.
- Validasi pasca-unggah: JSON berhasil diparse; tepat lima ID FT-456–FT-460; seluruh contoh/kata kunci berjumlah tiga; seluruh kegiatan berjumlah enam; jumlah karakter Hanzi dan suku kata pinyin cocok pada judul, contoh, dan kata kunci; tema diperiksa terhadap taksonomi yang disetujui.
- File dibuat pada commit `4f048f4a56a7a2e48064bef8c47cd51607c232a0`, kemudian tema diselaraskan pada commit `a8c7a6c1eaedd386b14c5f599ab18bb29959f380`.
- Tidak ada perubahan pada `main`, prompt resmi, daftar induk relasi, batch terdahulu, atau repo `mandarin_app`.
- Status: **Batch 92 selesai di cabang kerja dan menunggu pemeriksaan isi/evaluasi berikutnya.**


## 2026-12-13 — FT Batch 93 selesai
- Pengguna menyetujui lima kandidat FT-461–FT-465: 扎崇节, 若木纽节, 藏族春耕仪式, 四姑娘山朝山会, dan 合江开秧门习俗.
- File dibuat: `FT/batch_93_hasil.json`.
- Sumber utama berasal dari Balai Kebudayaan Kabupaten Aba, Pemerintah Prefektur Aba, Pemerintah Kabupaten Li dan Xiaojin, Kantor Sejarah Daerah Prefektur Aba, pengelola resmi Geopark Siguniang, serta sumber resmi warisan budaya takbenda Sichuan.
- Catatan kehati-hatian: tanggal 若木纽节 berbeda menurut dua musim dan desa; jadwal modern 扎崇节 tidak disamakan dengan kalender tradisional; rincian 嘉绒藏族春耕仪式 dibatasi sesuai wilayah yang didokumentasikan; legenda asal-usul朝山会 ditandai sebagai tradisi lisan; jadwal 开秧门 mengikuti musim pertanian, bukan tanggal lunar tetap.
- Pemeriksaan pasca-unggah: JSON valid; tepat lima entri; setiap entri memiliki tiga contoh, tiga kata kunci, dan 5–6 kegiatan dengan lokasi; seluruh kolom wajib tersedia; jumlah karakter Hanzi sesuai jumlah suku kata pinyin untuk judul, contoh, kata kunci, dan makanan; tema sesuai taksonomi yang disetujui.
- `makanan_khas` hanya diisi untuk 四姑娘山朝山会 karena sumber lokal menyebut青稞酒 dan糌粑 dalam konteks perayaan; entri lain dibiarkan kosong karena tidak ada makanan khas yang cukup terverifikasi.
- Tidak ada perubahan pada `main`, prompt resmi, daftar induk, batch terdahulu, atau repo `mandarin_app`.


## 2026-12-13 — FT batch 94 dibuat dan diverifikasi
- Membuat `FT/batch_94_hasil.json` dengan lima entri FT-466–FT-470: 武侯祠成都大庙会, 米易傈僳族敬树祈福习俗, 木雅婚俗, 川兴大蜡会, dan 成都茶馆习俗.
- Cakupan batch diperluas secara terkontrol: selain festival, batch ini mencakup adat perkawinan dan praktik sosial rumah teh yang tercatat sebagai tradisi budaya/warisan budaya takbenda.
- FT-467 米易傈僳族敬树祈福习俗 diberi tingkat keyakinan sedang. Daftar resmi mengonfirmasi nama proyek, tetapi uraian ritual rinci yang ditemukan masih bersumber sekunder; detail yang tidak terverifikasi sengaja tidak ditambahkan.
- FT-469 memakai bentuk nama 川兴大蜡会; bentuk 川兴大蛤会 diperlakukan sebagai salah baca/OCR. Tanggal tradisional dicatat 正月初八.
- Pemeriksaan pasca-unggah: JSON berhasil diparse; tepat lima ID FT-466–FT-470; seluruh kolom wajib tersedia tanpa kolom salah eja; tiga contoh dan tiga kata kunci per entri; 4–5 kegiatan per entri disertai lokasi; tema sesuai taksonomi; jumlah karakter Hanzi cocok dengan jumlah suku kata pinyin pada judul, contoh, dan kata kunci; tidak ada kesalahan validasi.
- File dibuat pada commit `401b6dac8cf66b4142235aa088c98bca48ad6fda` dan koreksi skema pada commit `f0b3cb67d65da619592e93769a805c8e88618e8e`. File kemudian diambil ulang dari branch dan diverifikasi; blob SHA `d67393b3ef3d42abef12177b55a2121c4a1a18c2`.
- Tidak mengubah `main`, prompt resmi, daftar induk relasi, batch sebelumnya, atau repo `mandarin_app`.


## 2026-12-13 — FT batch 95 dibuat dan diverifikasi
- Setelah pengguna menyetujui lima kandidat, dibuat `FT/batch_95_hasil.json` dengan ID FT-471–FT-475: 新津灯谜, 女状元黄崇嘏故事, 安丙丞相传说, 白马火圈舞, dan 克西格拉.
- Dasar pemilihan: kelima nama tercantum dalam daftar resmi proyek warisan budaya takbenda tingkat provinsi Sichuan gelombang ketujuh. Pemeriksaan nama persis terhadap daftar induk relasi 001–340 dan judul batch 69–94 tidak menemukan duplikasi judul. Pemeriksaan ini tidak diklaim sebagai pembuktian bahwa tidak ada kemiripan semantik dengan seluruh koleksi.
- Sumber rinci mencakup portal resmi 中国非物质文化遗产网, Pemerintah Kabupaten Jiuzhaigou, Pemerintah Kota Huaying, laporan Xinhua, dan bahan Pusat Perlindungan Warisan Budaya Takbenda Sichuan. FT-472 memisahkan tokoh/rujukan sejarah dari episode legenda; FT-473 menandai motif kuil, sumur naga, dan lonceng emas sebagai legenda; FT-475 menandai narasi Beimu Zhi sebagai tradisi lisan.
- Penanggalan konservatif: FT-471–FT-473 dan FT-475 tidak diberi tanggal tetap; FT-474 memakai `tanggal_lunar:null` karena sumber mendokumentasikan pergeseran periode dari malam tanggal 15 bulan lunar kesepuluh ke rentang tanggal 1–16 bulan lunar pertama. Tidak ada makanan khas yang dimasukkan karena sumber yang dipakai tidak secara eksplisit menetapkannya.
- Pemeriksaan pasca-unggah: file diambil ulang dari branch dan berhasil diparse sebagai JSON; tepat lima ID FT-471–FT-475; semua kolom wajib tersedia; setiap entri memiliki tiga contoh, tiga kata kunci, dan lima kegiatan yang masing-masing menyebut lokasi; jumlah karakter Hanzi cocok dengan jumlah suku kata pinyin pada judul, contoh, kata kunci, dan makanan (tidak ada makanan pada batch ini); tidak ditemukan kesalahan validasi teknis.
- File dibuat pada commit `e861820c011a32a92c5d3e7f8978c8a5e5706319`; blob SHA hasil pengambilan ulang `5a3a7777ea81f0881182fe19dda75ce9ed767d14`.
- Tidak ada perubahan pada `main`, prompt resmi, daftar induk relasi, batch terdahulu, atau repo `mandarin_app`.
- Status: **Batch 95 selesai dibuat dan diverifikasi di cabang kerja.**


## 2026-12-13 — FT Batch 96 dibuat dan diverifikasi
- Setelah persetujuan pengguna, dibuat `FT/batch_96_hasil.json` berisi FT-476–FT-480: 阿尼嘎萨, 青川小曲, 德勒布, 四渡赤水红军故事, dan 峨眉山民间传说.
- Kandidat disusun dari daftar resmi proyek warisan budaya takbenda tingkat provinsi Sichuan gelombang ketujuh dan sumber pendukung pemerintah/kebudayaan serta laporan lokal. Pemeriksaan nama terhadap daftar induk relasi dan batch terdahulu tidak menemukan duplikasi judul persis; pemeriksaan judul tidak dianggap sebagai bukti mutlak bahwa tidak ada tumpang tindih semantik.
- Catatan kehati-hatian: 阿尼嘎萨 dijelaskan sebagai tradisi penuturan/nyanyian epik Gesar di komunitas Qiang, bukan disederhanakan sebagai lagu penciptaan. Asal-usul 德勒布 yang dikaitkan dengan konflik abad ke-18 ditandai sebagai narasi tradisi, bukan fakta sejarah terverifikasi. 四渡赤水 memisahkan peristiwa sejarah dari memori lisan dan narasi edukasi. 峨眉山民间传说 diperlakukan sebagai kumpulan cerita, bukan satu legenda rekaan.
- Seluruh entri memiliki 3 contoh, 3 kata kunci, dan 5 kegiatan/adat dengan lokasi. Pemeriksaan pasca-unggah: JSON berhasil diparse; lima ID sesuai; seluruh field wajib tersedia; tema sesuai taksonomi; hitungan Hanzi dan suku kata pinyin untuk judul, contoh, dan kata kunci lolos; tidak ditemukan kesalahan validasi mesin.
- File diverifikasi ulang setelah koreksi nama field contoh. Blob SHA final: `2e07ef7f3221bdc5cb8edef1ed3fc9543b8be73c`; commit koreksi skema: `4e8584620e701ae23a9746a4d311a9446257b5b5`.
- Tidak ada perubahan pada `main`, prompt resmi, daftar induk relasi, batch sebelumnya, atau repo `mandarin_app`.


## 2026-12-17 — FT Batch 97 dibuat dan diverifikasi
- Setelah persetujuan pengguna, dibuat `FT/batch_97_hasil.json` berisi FT-481–FT-485: 赵珮却金故事, 汀州客家童谣, 漳州吟诵, 漳平畲族山歌, dan 新店腰鼓.
- Kandidat dipilih berdasarkan daftar resmi Pemerintah Provinsi Fujian untuk proyek warisan budaya takbenda provinsi gelombang kedelapan, dengan dukungan dokumentasi pemerintah daerah, pemerintah urusan etnis, Xinhua, dan laporan kebudayaan lokal. Pemeriksaan judul persis terhadap daftar induk FT-001–340 dan batch 61–96 tidak menemukan kecocokan; ini bukan klaim bahwa tidak ada tumpang tindih semantik.
- Catatan kehati-hatian: kisah 赵珮却金 diposisikan sebagai kisah teladan lokal dan tidak semua rincian anekdot diklaim sebagai fakta arsip yang diverifikasi. 汀州客家童谣 dijelaskan sebagai tradisi lisan yang beragam tanpa mengklaim asal-usul tunggal atau menyalin lirik panjang. 漳州吟诵 dibedakan dari pelafalan Mandarin karena praktiknya memakai pelafalan sastra Minnan Zhangzhou. 漳平畲族山歌 dibatasi pada dokumentasi Zhangping/Desa Shanyang, bukan digeneralisasi ke semua komunitas She. 新店腰鼓 dijelaskan sebagai tradisi modern yang berkembang pada masa awal Republik Rakyat Tiongkok, bukan tari kuno.
- Setiap entri memiliki seluruh field wajib, 3 contoh, 3 kata kunci, dan 5 kegiatan/adat dengan lokasi. Pemeriksaan pasca-unggah: JSON berhasil diparse; lima ID sesuai; tema sesuai taksonomi; hitungan karakter Hanzi dan suku kata pinyin pada judul, contoh, dan kata kunci lolos; tidak ditemukan kesalahan validasi mesin.
- File diverifikasi ulang setelah unggah. Blob SHA final: `8ebaf20f72e8f4752b341f72b4f567251fae4abf`; commit pembuatan file: `a312dc8e465566843c473d3017ea7dec814eb1e0`.
- Tidak ada perubahan pada `main`, prompt resmi, daftar induk relasi, batch sebelumnya, atau repo `mandarin_app`.
- Status: **Batch 97 selesai dibuat dan diverifikasi di cabang kerja.**


## 2026-12-17 — FT Batch 98 dibuat dan diverifikasi
- Setelah persetujuan pengguna, dibuat `FT/batch_98_hasil.json` berisi FT-486–FT-490: 太平鼓, 檀家拳, 福建老酒传统酿制技艺, 福州节气小吃习俗, dan 大田赛猪节.
- Kandidat dipilih berdasarkan daftar resmi Pemerintah Kota Fuzhou untuk proyek warisan budaya takbenda provinsi Fujian gelombang kedelapan serta dokumentasi pemerintah Cangshan, Yongtai, Fuzhou, Sanming, dan Datian. Pemeriksaan judul persis terhadap daftar induk relasi FT-001–340 dan batch 61–97 tidak menemukan kecocokan. Pemeriksaan judul tidak dianggap sebagai bukti mutlak bahwa tidak ada tumpang tindih semantik.
- Catatan kehati-hatian: sejarah 太平鼓 tentang genderang militer Min diatribusikan sebagai narasi sejarah lokal; 檀家拳 membedakan catatan pemerintah tentang pewarisan masa Ming dari silsilah yang lebih tua yang belum terverifikasi; rincian fermentasi 福建老酒 dibatasi pada produsen yang diwawancarai, bukan digeneralisasi ke semua huangjiu Fujian; 福州节气小吃习俗 menggunakan tanggal solar-term dan `tanggal_lunar:null`; 大田赛猪节 memakai tanggal lunar 正月十四 dan membatasi kisah 苏十万 pada narasi sejarah lokal yang terdokumentasi.
- Setiap entri memiliki seluruh field umum, 3 contoh, 3 kata kunci, dan 5 kegiatan/adat dengan lokasi. FT-489 memiliki 4 makanan khas dan FT-490 memiliki 4 sajian yang secara eksplisit disebut sumber lokal; entri lain tidak diberi makanan yang tidak didukung sumber.
- Pemeriksaan mesin sebelum unggah: JSON dibentuk dari struktur terkontrol; jumlah entri dan ID tepat; tema sesuai taksonomi; jumlah karakter Hanzi cocok dengan jumlah suku kata pinyin pada judul, contoh, kata kunci, dan nama makanan. Pemeriksaan pasca-unggah: file diambil ulang dari branch, berhasil diparse sebagai JSON, lima ID FT-486–FT-490 terkonfirmasi, dan jumlah contoh/kata kunci/kegiatan sesuai.
- Sumber utama: Pemerintah Kota Fuzhou (daftar provinsi Fujian gelombang kedelapan); Pemerintah Distrik Cangshan; Pemerintah Kota dan Kabupaten Yongtai; Fuzhou Daily/Fuzhou News; Pusat Penelitian Makanan Fermentasi Tradisional Universitas Jiangnan; Pemerintah Kota Sanming; Pemerintah Kabupaten Datian.
- File dibuat pada commit `d04ba996e92e62eeb9cd5e8002505d0cf3019b6a`; blob SHA setelah pengambilan ulang: `ac852842119b666af07a83aa429c7c910ce72f55`.
- Tidak ada perubahan pada `main`, prompt resmi, daftar induk relasi, batch sebelumnya, atau repo `mandarin_app`.
- Status: **Batch 98 selesai dibuat dan diverifikasi di cabang kerja.**


## 2026-12-17 — FT Batch 99 dibuat dan diverifikasi
- Setelah persetujuan pengguna, dibuat `FT/batch_99_hasil.json` berisi FT-491–FT-495: 五兽拳, 长乐黄酒酿造技艺, 泉州石花膏制作技艺, 福州温泉“洗汤”习俗, dan 沙县七夕蒙学式.
- Kelima kandidat tercantum dalam daftar resmi proyek warisan budaya takbenda provinsi Fujian gelombang kedelapan. Uraian tiap entri dilengkapi dokumentasi pemerintah daerah, basis data warisan budaya Quanzhou, standar lokal DB3505/T 24—2024, laporan Fuzhou News/Fujian Daily, dan sumber lokal yang relevan.
- Batas klaim dijaga: riwayat pendirian 五兽拳 dan simbolisme 沙县七夕蒙学式 diatribusikan sebagai narasi tradisi/wawancara; riwayat pemanfaatan air panas Fuzhou lebih dari 1.700 tahun tidak disamakan dengan usia setiap unsur layanan 洗汤; rincian fermentasi 长乐黄酒 dibatasi pada praktik pembuat yang diwawancarai; teknik 六晒六泡 dijelaskan khusus untuk 石花膏 Quanzhou.
- Penanggalan hanya diisi untuk 沙县七夕蒙学式 dengan 七月初七 karena mengikuti Qixi. Tradisi 五兽拳, pembuatan 黄酒 dan 石花膏, serta kebiasaan pemandian 洗汤 tidak diberi tanggal festival yang tidak relevan. Makanan khas hanya diisi untuk 石花膏 dan 糖塔 karena disebut eksplisit oleh sumber.
- Pemeriksaan mesin: JSON valid; lima ID berurutan FT-491–FT-495; setiap entri memiliki seluruh 24 field umum, tiga contoh, tiga kata kunci, dan lima kegiatan/adat dengan lokasi; tema sesuai taksonomi; jumlah Hanzi cocok dengan jumlah suku kata pinyin pada judul, contoh, kata kunci, dan makanan. Pemeriksaan ini tidak menggantikan evaluasi ahli atas seluruh klaim budaya.
- File dibuat dan kemudian dikoreksi untuk menyelaraskan judul resmi 福州温泉“洗汤”习俗 serta menghapus satu rujukan yang tidak relevan dari daftar sumber FT-493. Setelah pembaruan log, batch dan log diambil ulang dari branch; JSON berhasil diparse dan ID serta jumlah field/larik diperiksa ulang.
- Tidak ada perubahan pada `main`, prompt resmi, daftar induk relasi, batch sebelumnya, atau repo `mandarin_app`.
- Status: **Batch 99 selesai dibuat dan diverifikasi di branch kerja.**


## 2026-12-17 — FT Batch 100 dibuat dan diverifikasi
- Setelah persetujuan pengguna, dibuat `FT/batch_100_hasil.json` berisi FT-496–FT-500: 福州传统梳妆技艺（三条簪）, 同安封肉, 建宁“莲子宴”烹制技艺, 北苑御焙贡茶（龙团凤饼）制作技艺, dan 福船船帆制作技艺.
- Dasar pengakuan resmi: daftar Pemerintah Provinsi Fujian untuk proyek warisan budaya takbenda provinsi gelombang kedelapan mencantumkan kelima proyek tersebut beserta wilayah asalnya. Uraian dilengkapi sumber pemerintah kota/kabupaten, standar lokal, Xinhua, Fujian Daily, dan Xiamen Daily.
- Batas klaim dijaga: dua teori asal-usul 三条簪 ditulis sebagai teori yang belum dipastikan; cerita Wang Shenzhi dalam asal-usul 同安封肉 diperlakukan sebagai kisah tradisi; rincian menu 建宁“莲子宴” dibatasi pada sajian yang disebut sumber; perbedaan pengelompokan delapan tahap teknik 北苑贡茶 dicatat tanpa dipaksakan menjadi satu versi; 福船船帆制作技艺 dibedakan tegas dari pembuatan lambung kapal dan teknik sekat kedap air 福船.
- Semua lima entri diberi `tanggal_lunar:null` dan `tanggal_masehi_kira_kira:null` karena merupakan teknik, tradisi kuliner, atau tata rambut/kerajinan, bukan festival dengan tanggal tertentu. Makanan khas hanya diisi bila sumber secara eksplisit mendukung nama sajian atau bahan yang dicantumkan.
- Pemeriksaan sebelum unggah: JSON berhasil diparse; lima ID berurutan FT-496–FT-500; setiap entri memiliki 24 field umum; masing-masing memiliki tiga contoh, tiga kata kunci, dan lima kegiatan/adat dengan lokasi; jumlah karakter Hanzi cocok dengan jumlah suku kata pinyin pada judul, contoh, kata kunci, dan makanan khas. Tema memakai nilai taksonomi yang diizinkan. Pemeriksaan mesin tidak menggantikan evaluasi ahli budaya.
- Sumber utama: Pemerintah Provinsi Fujian; Pemerintah Kota Sanming; Platform Layanan Standar Nasional Tiongkok untuk DB3502/T 045.3—2019; Xinhua/Fuzhou News; Fujian Daily; Jian'ou News; Xiamen Daily/Xiamen News; Southeast Net.
- File batch dibuat pada commit `0489c1b931e5fde98c8ec8ead06c7a5afb3de8cc`. Log ini mencatat perubahan pada cabang kerja saja.
- Tidak ada perubahan pada `main`, prompt resmi, daftar induk relasi, batch sebelumnya, atau repo `mandarin_app`.
- Verifikasi pasca-unggah: file diambil ulang dari branch dan berhasil diparse sebagai JSON; lima ID FT-496–FT-500, 24 field per entri, tiga contoh, tiga kata kunci, dan lima kegiatan/adat per entri terkonfirmasi. Blob SHA final: `32d6a93b9ed8ef2b4e99c31f79e3c24b25bb3271`.
- Status: **Batch 100 selesai dibuat dan diverifikasi di cabang kerja.**

## 2026-12-17 — Batch 101 (FT-501–FT-505)
- Atas persetujuan pengguna, dibuat `FT/batch_101_hasil.json` pada branch `audit-bagian3-v1.6-penanggalan-festival`.
- Entri: FT-501 璧洲“二月二”游灯笼; FT-502 南阳元宵福; FT-503 行孝礼仪习俗（福鼎）; FT-504 元宵节（厦门海沧油炬走境习俗）; FT-505 闽东林公祈福习俗（周宁）。
- Sumber utama mencakup daftar resmi Pemerintah Provinsi Fujian, laporan pemerintah daerah, media resmi/arus utama, dan platform warisan budaya daerah. Klaim legenda dan asal-usul rakyat dibedakan dari fakta administratif atau sejarah yang dinyatakan sumber.
- FT-501: tanggal_lunar null karena prosesi berlangsung pada beberapa tanggal dari bulan pertama hingga awal bulan kedua lunar, bukan hanya tanggal 二月初二.
- FT-502 dan FT-504: tanggal_lunar 正月十五 sesuai penetapan Festival Lentera.
- FT-503: tanggal_lunar null; festival budaya Baiyang kerap berlangsung sekitar 重阳节, tetapi ritual行孝礼 tidak memiliki satu tanggal lunar baku yang terverifikasi.
- FT-505: tanggal_lunar null karena agenda doa besar yang terdokumentasi dijadwalkan menurut acara; tidak ditemukan tanggal lunar tahunan yang tetap.
- Pemeriksaan struktur, jumlah contoh/kata kunci/kegiatan, Hanzi-Pinyin, tema, tanggal, dan sumber dilakukan sebelum publikasi.
- Tidak ada perubahan pada `main`, prompt resmi, daftar induk relasi, batch sebelumnya, atau repo `mandarin_app`.


## 2026-12-17 — Batch 102 (FT-506–FT-510)
- Setelah persetujuan pengguna, dibuat `FT/batch_102_hasil.json` pada branch `audit-bagian3-v1.6-penanggalan-festival`.
- Entri: FT-506 莆田鱼饼蟹球制作技艺; FT-507 顺昌灌蛋制作工艺; FT-508 邵武和平游浆豆腐制作工艺; FT-509 福安穆阳线面制作技艺; FT-510 漳州老菜脯传统制作技艺.
- Kelima proyek tercantum dalam daftar resmi Pemerintah Provinsi Fujian gelombang kedelapan. Uraian dilengkapi sumber pemerintah provinsi/kabupaten, Fujian Daily, Minbei Daily, Meizhou Daily, dan media lokal.
- Batas klaim: FT-506 hanya menjelaskan tahap鱼饼 yang didokumentasikan; rincian蟹球 tidak direka. FT-507 membatasi teknik pada pengisian telur bebek tanpa memecahkan kuning telur. FT-508 mengatribusikan cerita sejarah keluarga dan kisah asal-usul浆 kepada sumber/wawancara, bukan fakta independen. FT-509 mencatat perbedaan penghitungan tahapan antarsumber. FT-510 membatasi rincian teknis pada praktik安厚老菜脯 di Pinghe, bukan seluruh Zhangzhou.
- Semua entri merupakan teknik kuliner, bukan festival bertanggal; `tanggal_lunar` dan `tanggal_masehi_kira_kira` bernilai null.
- Pemeriksaan awal sebelum unggah: lima ID berurutan FT-506–FT-510; 24 field per entri; tiga contoh; tiga kata kunci; lima kegiatan/adat dengan lokasi; tema sesuai taksonomi.
- Tidak ada perubahan pada `main`, prompt resmi, daftar induk relasi, batch sebelumnya, atau repo `mandarin_app`.
- Verifikasi pasca-unggah: batch dan log diambil ulang dari branch. JSON berhasil diparse; lima ID berurutan FT-506–FT-510; 24 field per entri; tiga contoh, tiga kata kunci, dan lima kegiatan/adat per entri; jumlah Hanzi dan suku kata pinyin pada judul, contoh, kata kunci, serta makanan cocok. Log memuat catatan Batch 102.
- Status: **Batch 102 selesai dibuat dan diverifikasi di branch kerja.**


## 2026-12-17 — FT Batch 103 (FT-511–FT-515)
- Setelah persetujuan pengguna, dibuat `FT/batch_103_hasil.json` pada branch `audit-bagian3-v1.6-penanggalan-festival`.
- Entri: FT-511 韶州客家刺绣; FT-512 九十九节长龙; FT-513 亚婆髻（云髻山）传说; FT-514 黎族传统纺染织绣技艺; FT-515 赫哲族伊玛堪.
- Sumber utama mencakup Pemerintah Kota Shaoguan, Nanfang+, China News Service, UNESCO, Kementerian Kebudayaan dan Pariwisata Tiongkok, Komisi Urusan Etnis Nasional, dan Departemen Kebudayaan dan Pariwisata Heilongjiang.
- Batas klaim: asal-usul 九十九节长龙 sejak masa Zhou ditandai sebagai tradisi lisan; untuk 亚婆髻 sumber resmi mengonfirmasi penjelasan nama berdasarkan bentuk puncak tetapi tidak memastikan versi legenda panjang; teknik tekstil Li dibatasi pada proses yang tercatat; perubahan status UNESCO 伊玛堪 pada 2025 dicatat sesuai keputusan terbaru.
- Pemeriksaan pasca-unggah: JSON berhasil diparse; lima ID berurutan FT-511–FT-515; 24 field per entri; tiga contoh; tiga kata kunci; lima atau enam kegiatan/adat dengan lokasi; tema sesuai taksonomi. Pemeriksaan Hanzi-Pinyin juga dicatat terpisah sebagai hasil pemeriksaan struktur, bukan evaluasi ahli budaya.
- Blob SHA batch: `eaf9ff7c55b6e5698429d481bd9762077a85b412`.
- Tidak ada perubahan pada `main`, prompt resmi, daftar induk relasi, batch sebelumnya, atau repo `mandarin_app`.
- Status: **Batch 103 selesai dibuat dan diverifikasi di branch kerja.**
## 2026-12-17 — Batch 104 (FT-516–FT-520) dibuat dan diverifikasi
- Atas persetujuan pengguna, disusun lima entri: FT-516 侗族大歌; FT-517 格萨尔史诗传统; FT-518 桦树皮制作技艺; FT-519 德格印经院藏族雕版印刷技艺; FT-520 龙泉青瓷传统烧制技艺.
- File: `FT/batch_104_hasil.json`. Rujukan utama mencakup Komisi Urusan Etnis Nasional Tiongkok, China Intangible Cultural Heritage, dan UNESCO.
- Validasi struktur: JSON sah; lima ID berurutan; setiap entri memiliki 24 field, tiga contoh, tiga kata kunci, dan lima kegiatan dengan lokasi.
- Validasi bahasa: jumlah karakter Hanzi dan suku kata Pinyin cocok untuk judul, semua contoh, dan semua kata kunci.
- Batas klaim dijaga: tradisi lisan tidak diperlakukan sebagai kronik sejarah; teknik Dege dibedakan dari cetak blok kayu Tibet secara umum; kerajinan kulit birch dan seladon Longquan dijelaskan dalam konteks daerahnya.
- Batch dibuat pada cabang `audit-bagian3-v1.6-penanggalan-festival`; tidak ada perubahan pada `main`, prompt resmi, master registry, batch sebelumnya, atau repo `mandarin_app`.

## 2026-12-17 — FT Batch 105 (FT-521–FT-525) dibuat dan diverifikasi
- Setelah persetujuan pengguna, dibuat `FT/batch_105_hasil.json` berisi FT-521 西安鼓乐; FT-522 南京云锦织造技艺; FT-523 宣纸传统制作技艺; FT-524 热贡艺术; dan FT-525 玛纳斯.
- Sumber utama: UNESCO Intangible Cultural Heritage untuk ansambel musik Xi’an, brokat Yunjin Nanjing, kertas Xuan, seni Regong, dan epos Manas; rujukan UNESCO mencatat kelima unsur pada 2009. Uraian kerajinan kulit birch tidak dipakai dalam batch ini.
- Batas klaim dijaga: FT-521 membedakan musik duduk dan musik berjalan; FT-522 menjelaskan kerja dua operator alat tenun serta tahapan yang disebut UNESCO; FT-523 membatasi kertas Xuan pada tradisi Jing County dan bahan yang didokumentasikan UNESCO; FT-524 menyebut komunitas Tibet dan Tu serta jenis seni yang dijelaskan UNESCO; FT-525 membatasi cakupan pada tradisi Kirgiz yang didokumentasikan di Xinjiang dan membedakan epos dari kronik sejarah.
- Kelima entri merupakan tradisi seni, kerajinan, atau epos, bukan festival bertanggal; `tanggal_lunar` dan `tanggal_masehi_kira_kira` diisi null. `makanan_khas` kosong karena sumber yang digunakan tidak menetapkan makanan khas khusus untuk unsur budaya tersebut.
- Validasi struktur pasca-pembuatan: JSON berhasil diparse; lima ID berurutan FT-521–FT-525; setiap entri memiliki tepat 24 field; masing-masing memiliki tiga contoh, tiga kata kunci, dan lima kegiatan/adat dengan lokasi; seluruh tema sesuai daftar 28 tema pada prompt Bagian 3.
- Validasi bahasa: jumlah karakter Hanzi cocok dengan jumlah suku kata Pinyin untuk judul, semua contoh, dan semua kata kunci. Tidak ada makanan yang dicantumkan sehingga pemeriksaan pinyin makanan tidak berlaku.
- File batch dibuat dan dikoreksi satu kali untuk memastikan FT-525 tetap memiliki tepat 24 field; kemudian diperiksa kembali dari branch aktif. Log pekerjaan diperbarui pada branch yang sama.
- Tidak ada perubahan pada `main`, prompt resmi, daftar induk relasi, batch sebelumnya, atau repo `mandarin_app`.
- Status: **Batch 105 selesai dibuat dan diverifikasi di branch kerja.**

## 2026-12-17 — FT Batch 106 (FT-526–FT-530) dibuat dan diverifikasi
- Setelah persetujuan pengguna, dibuat `FT/batch_106_hasil.json` berisi FT-526 藏戏; FT-527 中国皮影戏; FT-528 中国剪纸; FT-529 中国木活字印刷; dan FT-530 中国木拱桥传统营造技艺.
- Sumber utama: UNESCO Intangible Cultural Heritage dan China Intangible Cultural Heritage. Uraian dibatasi pada cakupan dan komunitas yang didokumentasikan sumber.
- Batas klaim: FT-526 tidak menyamaratakan ragam opera Tibet; FT-527 membedakan variasi bahan, figur, musik, dan gaya daerah; FT-528 diperlakukan sebagai kategori luas dengan ragam lokal; FT-529 secara khusus membahas tradisi huruf lepas kayu Rui’an dan membedakannya dari cetak blok Dege; FT-530 mencatat perpindahan status UNESCO dari daftar pelindungan mendesak ke Daftar Representatif pada 2024.
- Kelima entri merupakan tradisi seni, kerajinan, atau teknik konstruksi, bukan festival bertanggal; `tanggal_lunar` dan `tanggal_masehi_kira_kira` bernilai null. `makanan_khas` kosong karena sumber yang digunakan tidak menetapkan makanan khas khusus.
- Validasi pasca-unggah: JSON berhasil diparse; lima ID berurutan FT-526–FT-530; setiap entri memiliki tepat 24 field, tiga contoh, tiga kata kunci, dan lima kegiatan/adat dengan lokasi; tema menggunakan taksonomi yang disetujui.
- Validasi bahasa: jumlah karakter Hanzi cocok dengan jumlah suku kata Pinyin pada judul, seluruh contoh, dan seluruh kata kunci.
- Tidak ada perubahan pada `main`, prompt resmi, daftar induk relasi, batch sebelumnya, atau repo `mandarin_app`.
- Status: **Batch 106 selesai dibuat dan diverifikasi di branch kerja.**

## 2026-12-17 — FT Batch 107 (FT-531–FT-535) dibuat dan diverifikasi
- Setelah persetujuan pengguna, dibuat `FT/batch_107_hasil.json` berisi FT-531 南音; FT-532 太极拳; FT-533 中国书法; FT-534 中国篆刻; dan FT-535 呼麦.
- Sumber utama: UNESCO Intangible Cultural Heritage. Rujukan mencakup halaman unsur budaya dan keputusan pencantuman; uraian dibatasi pada komunitas, wilayah, dan praktik yang didokumentasikan.
- Batas klaim: FT-531 dibatasi pada tradisi musik Minnan dengan tiga komponen yang dijelaskan UNESCO; FT-532 mencatat asal yang dikaitkan UNESCO dengan Wenxian dan ragam alirannya; FT-533 membedakan lima gaya tulisan; FT-534 menjelaskan pengukiran terbalik pada batu; FT-535 dibatasi pada nominasi Khoomei Tiongkok tahun 2009 dan dibedakan dari tradisi Khöömei Mongolia yang didaftarkan terpisah pada 2010.
- Kelima entri adalah tradisi seni, praktik, atau keterampilan, bukan festival bertanggal; `tanggal_lunar` dan `tanggal_masehi_kira_kira` bernilai null. `makanan_khas` kosong karena sumber yang digunakan tidak menetapkan makanan khas khusus.
- Validasi pasca-unggah: JSON berhasil diparse; lima ID berurutan FT-531–FT-535; setiap entri memiliki tepat 24 field, tiga contoh, tiga kata kunci, dan lima kegiatan/adat dengan lokasi; tema sesuai daftar tema pada prompt Bagian 3.
- Validasi bahasa: jumlah karakter Hanzi cocok dengan jumlah suku kata Pinyin pada judul, seluruh contoh, dan seluruh kata kunci.
- Tidak ada perubahan pada `main`, prompt resmi, daftar induk relasi, batch sebelumnya, atau repo `mandarin_app`.
- Status: **Batch 107 selesai dibuat dan diverifikasi di branch kerja.**


## 2026-12-17 — FT Batch 108 (FT-536–FT-540) dibuat dan diverifikasi
- Setelah persetujuan pengguna, dibuat `FT/batch_108_hasil.json` berisi FT-536 京剧; FT-537 中国蚕桑丝织技艺; FT-538 中国传统木结构营造技艺; FT-539 中国水密隔舱福船制造技艺; dan FT-540 花儿.
- Sumber primer utama: UNESCO Intangible Cultural Heritage, termasuk halaman unsur dan keputusan pencantuman. FT-536 Peking opera (2010); FT-537 sericulture and silk craftsmanship (2009); FT-538 traditional timber-framed architectural craftsmanship (2009); FT-539 watertight-bulkhead technology of Chinese junks (2010, List of Intangible Cultural Heritage in Need of Urgent Safeguarding); FT-540 Hua’er (2009).
- Batas klaim: FT-536 menjelaskan konvensi pertunjukan dan pusat Beijing–Tianjin–Shanghai; FT-537 membahas seluruh rantai pemeliharaan ulat sutra hingga penenunan dan membatasi ritual pada komunitas yang disebut UNESCO; FT-538 berfokus pada kerangka bangunan kayu dan dibedakan dari teknik jembatan kayu FT-530; FT-539 berfokus pada sekat kedap air lambung kapal dan dibedakan dari teknik layar FT-500; FT-540 membahas nyanyian lintas sembilan kelompok etnis di Gansu/Qinghai dan tidak diperlakukan sebagai satu festival bertanggal.
- Kelima entri merupakan seni pertunjukan, tradisi kerajinan, atau teknik, bukan festival dengan satu tanggal tetap; `tanggal_lunar` dan `tanggal_masehi_kira_kira` bernilai null. `makanan_khas` kosong karena sumber primer yang digunakan tidak menetapkan makanan khas khusus.
- Validasi pasca-unggah: JSON berhasil diparse; lima ID berurutan FT-536–FT-540; setiap entri memiliki tepat 24 field, tiga contoh, tiga kata kunci, dan lima kegiatan/adat dengan lokasi; tema sesuai taksonomi 28 nilai pada prompt Bagian 3.
- Validasi bahasa: jumlah karakter Hanzi cocok dengan jumlah suku kata Pinyin untuk judul, seluruh contoh, dan kata kunci. Validasi struktur ini tidak menggantikan penilaian ahli atas seluruh klaim budaya.
- Tidak ada perubahan pada `main`, prompt resmi, daftar induk relasi, batch sebelumnya, atau repo `mandarin_app`.
- Status: **Batch 108 selesai dibuat dan diverifikasi di branch kerja.**


## 2026-12-17 — FT Batch 109 (FT-541–FT-545) dibuat dan diverifikasi
- Setelah persetujuan pengguna, dibuat `FT/batch_109_hasil.json` berisi FT-541 昆曲 (Kunqu); FT-542 古琴艺术 (tradisi guqin); FT-543 维吾尔木卡姆艺术 (Muqam Uyghur Xinjiang); FT-544 蒙古族长调民歌 (Urtiin Duu); dan FT-545 朝鲜族农乐舞 (tari dan musik petani komunitas etnis Korea di Tiongkok).
- Sumber primer utama: UNESCO Intangible Cultural Heritage. Kelima unsur dibedakan dari entri terdahulu: Kunqu bukan Peking opera; guqin bukan Nanyin; Muqam Uyghur memiliki bentuk regional yang berbeda; Urtiin Duu adalah tradisi bersama Tiongkok–Mongolia dan berbeda dari Khoomei; Farmers’ Dance dibatasi pada komunitas etnis Korea di Tiongkok.
- Batas klaim dijaga: tidak ditetapkan pencipta tunggal jika sumber tidak mendukung; tradisi lintas wilayah tidak dipersempit menjadi satu daerah; variasi regional disebutkan; seluruh entri merupakan tradisi seni/pertunjukan, bukan festival bertanggal, sehingga `tanggal_lunar` dan `tanggal_masehi_kira_kira` bernilai null. `makanan_khas` kosong karena sumber primer yang dipakai tidak menetapkan makanan khas khusus.
- Validasi pasca-pembuatan dan pengambilan ulang: JSON berhasil diparse; lima ID berurutan FT-541–FT-545; setiap entri memiliki tepat 24 field, tiga contoh, tiga kata kunci, dan lima kegiatan/adat dengan lokasi. Jumlah karakter Hanzi cocok dengan jumlah suku kata Pinyin pada judul, semua contoh, dan semua kata kunci; tema menggunakan taksonomi 28 nilai pada prompt Bagian 3.
- Tidak ada perubahan pada `main`, prompt resmi, daftar induk relasi, batch sebelumnya, atau repo `mandarin_app`.
- Status: **Batch 109 selesai dibuat dan diverifikasi di branch kerja.**


## 2026-12-17 — FT Batch 110 (FT-546–FT-550) dibuat dan diverifikasi
- Setelah persetujuan pengguna, dibuat FT/batch_110_hasil.json pada branch audit-bagian3-v1.6-penanggalan-festival berisi FT-546 珠算; FT-547 藏医药浴法; FT-548 送王船; FT-549 中国传统制茶技艺及习俗; dan FT-550 中医针灸.
- Sumber primer utama adalah UNESCO Intangible Cultural Heritage: 珠算 (2013), 藏医药浴法 (2018), 送王船 (2020), teknik pengolahan teh (2022), serta akupunktur dan moksibusi (2010). Setiap entri mencantumkan tautan sumber UNESCO yang sesuai.
- Batas klaim dijaga: FT-547 dan FT-550 dijelaskan sebagai warisan budaya/pengetahuan tradisional, bukan rekomendasi atau bukti khasiat klinis; FT-548 ditandai sebagai tradisi lintas Tiongkok–Malaysia yang berakar pada komunitas Minnan dan tanggal ritual tidak disamaratakan; FT-549 dibedakan dari FT-499 (贡茶 北苑) dan FT-470 (rumah teh Chengdu); FT-546 berfokus pada pengetahuan berhitung dengan sempoa.
- Kelima unsur bukan festival dengan satu tanggal lunar baku; tanggal_lunar dan tanggal_masehi_kira_kira diisi null. makanan_khas kosong karena sumber primer yang digunakan tidak menetapkan sajian khusus sebagai bagian wajib.
- Pemeriksaan struktur sebelum unggah: lima ID berurutan FT-546–FT-550; setiap entri memiliki tepat 24 field umum, tiga contoh, tiga kata kunci, dan lima kegiatan/adat dengan lokasi; tema dipilih dari taksonomi resmi Bagian 3.
- Tidak ada perubahan pada main, prompt resmi, daftar induk relasi, batch sebelumnya, atau repo mandarin_app.
- Status: file batch dibuat pada cabang kerja; verifikasi pasca-unggah dilakukan setelah log diperbarui.
- Verifikasi pasca-unggah: file batch diambil ulang dari branch dan berhasil diparse sebagai JSON; lima ID FT-546–FT-550, tepat 24 field per entri, tiga contoh, tiga kata kunci, lima kegiatan/adat per entri, serta kesesuaian jumlah Hanzi dengan jumlah suku kata pinyin pada judul, contoh, dan kata kunci telah diperiksa. Log juga diambil ulang dan catatan Batch 110 terkonfirmasi. Blob SHA batch: 33fe42831ccbf71462950e8f795b9d2d1a732fa9.
- Status: **Batch 110 selesai dibuat dan diverifikasi di branch kerja.**


## 2026-12-17 — FT Batch 111 (FT-551–FT-555) dibuat dan diverifikasi
- Setelah persetujuan pengguna, dibuat `FT/batch_111_hasil.json` pada branch `audit-bagian3-v1.6-penanggalan-festival` berisi FT-551 中餐; FT-552 苗绣; FT-553 赤水竹编; FT-554 英歌; dan FT-555 福建木偶戏.
- Sumber otoritatif: UNESCO dan Kementerian Kebudayaan dan Pariwisata Tiongkok untuk 中餐 (inskripsi UNESCO 2026); China Intangible Cultural Heritage Digital Museum dan pengumuman Dewan Negara untuk 苗绣; UNESCO International Centre for Creativity and Sustainable Development untuk status provinsi 赤水竹编; pengumuman Dewan Negara dan China Intangible Cultural Heritage Digital Museum untuk 英歌; UNESCO untuk strategi pelatihan generasi penerus 福建木偶戏 (Register of Good Safeguarding Practices, 2012).
- Batas klaim: 中餐 adalah sistem pengetahuan kuliner luas, bukan satu hidangan/teknik; 苗绣 dibatasi terutama pada tradisi Taijiang dan tidak dicampur dengan tenun Miao atau sulaman Hakka FT-511; 赤水竹编 dinyatakan sebagai warisan tingkat provinsi, bukan nasional/UNESCO; 英歌 dibatasi pada variasi Puning dan Chaoyang; FT-555 membedakan pengakuan UNESCO atas program pelestarian dari Representative List.
- Kelima entri bukan festival dengan satu tanggal lunar tetap; `tanggal_lunar` dan `tanggal_masehi_kira_kira` diisi null. FT-551 menyertakan empat hidangan regional sebagai contoh, bukan daftar wajib; entri lain tidak mencantumkan makanan khas khusus.
- Pemeriksaan sebelum unggah: lima ID berurutan FT-551–FT-555; setiap entri tepat 24 field, tiga contoh, tiga kata kunci, dan lima kegiatan/adat dengan lokasi; tema sesuai taksonomi resmi; jumlah Hanzi cocok dengan jumlah suku kata pinyin pada judul, contoh, kata kunci, dan makanan.
- Pemeriksaan duplikasi nama kandidat pada pencarian repo tidak menemukan hasil; ini bukan bukti seluruh file cabang terindeks. Kurasi juga mempertimbangkan inventaris batch terdahulu yang telah dipindai; tidak ada duplikasi tepat yang teridentifikasi.
- Tidak ada perubahan pada `main`, prompt resmi, daftar induk relasi, batch sebelumnya, atau repo `mandarin_app`.
- Status: file batch dibuat; verifikasi pasca-unggah menyusul.
- Verifikasi pasca-unggah: file batch diambil ulang dari branch dan berhasil diparse sebagai JSON; lima ID FT-551–FT-555, tepat 24 field per entri, tiga contoh, tiga kata kunci, lima kegiatan/adat per entri, serta kecocokan jumlah Hanzi dengan jumlah suku kata pinyin pada judul, contoh, kata kunci, dan makanan telah diperiksa. Log diambil ulang dan catatan Batch 111 terkonfirmasi. Blob SHA batch: 7651a07d1d70cf496fc8b09f3744638bd551824d.
- Status: **Batch 111 selesai dibuat dan diverifikasi di branch kerja.**

## 2026-12-17 — FT Batch 112 (FT-556–FT-560) dibuat dan diverifikasi
- Setelah persetujuan pengguna, dibuat `FT/batch_112_hasil.json` pada branch `audit-bagian3-v1.6-penanggalan-festival` berisi FT-556 景泰蓝制作技艺; FT-557 万安罗盘制作技艺; FT-558 明式家具制作技艺; FT-559 雕漆技艺; dan FT-560 平遥推光漆器髹饰技艺.
- Sumber utama berasal dari China Intangible Cultural Heritage Digital Museum, Pemerintah Kota Beijing, Museum Nasional Tiongkok, dan portal warisan budaya takbenda Suzhou. Kelima proyek tercantum dalam daftar nasional gelombang pertama 2006; uraian teknis dibatasi pada rincian yang tersedia di sumber masing-masing.
- Batas klaim: FT-556 difokuskan pada proyek Beijing dan dibedakan dari proyek perluasan 景泰蓝 di Hebei; FT-557 dibatasi pada pembuatan kompas manual Wanan di Xiuning; FT-558 membahas furnitur gaya Ming, bukan konstruksi bangunan kayu FT-538; FT-559 membahas ukiran pada lapisan lak tebal; FT-560 membahas pelapisan, dekorasi, dan pemolesan lak Pingyao. Dua tradisi lak tersebut tidak disamakan.
- Kelima entri merupakan teknik kerajinan, bukan festival dengan tanggal tertentu; `tanggal_lunar` dan `tanggal_masehi_kira_kira` bernilai null. `makanan_khas` kosong karena sumber yang digunakan tidak menetapkan makanan khas khusus bagi kelima teknik kerajinan.
- Validasi pasca-unggah: JSON berhasil diparse; lima ID berurutan FT-556–FT-560; setiap entri tepat 24 field, tiga contoh, tiga kata kunci, dan lima kegiatan/adat dengan lokasi; tema menggunakan taksonomi resmi. Jumlah karakter Hanzi cocok dengan jumlah suku kata pinyin pada judul, seluruh contoh, dan seluruh kata kunci.
- Tidak ada perubahan pada `main`, prompt resmi, daftar induk relasi, batch sebelumnya, atau repo `mandarin_app`.
- Status: **Batch 112 selesai dibuat dan diverifikasi di branch kerja.**


## 2026-12-17 — FT Batch 113 (FT-561–FT-565)
- Atas persetujuan pengguna, dibuat `FT/batch_113_hasil.json` pada branch `audit-bagian3-v1.6-penanggalan-festival`.
- Entri: FT-561 宜兴紫砂陶制作技艺; FT-562 景德镇手工制瓷技艺; FT-563 德化瓷烧制技艺; FT-564 磁州窑烧制技艺; FT-565 唐三彩烧制技艺.
- Kelima entri membedakan bahan, teknik pembentukan, glasir/dekorasi, wilayah, dan konteks sejarah. Hubungannya dengan FT-520 龙泉青瓷 adalah satu rumpun kerajinan keramik, tetapi bukan duplikasi: bahan/teknik dan pusat tradisi berbeda.
- Masing-masing entri memiliki 24 field, 3 contoh, 3 kata kunci, 5 kegiatan dengan lokasi, serta 3 makanan lokal dengan lokasi. Makanan dicatat sebagai kuliner daerah, bukan dipaksakan sebagai bagian ritual atau proses kerajinan.
- Sumber utama berasal dari 中国非物质文化遗产网; sumber pemerintah lokal digunakan untuk lokasi, teknik, atau daftar kuliner. Kedua field tanggal bernilai null karena entri ini adalah tradisi kerajinan, bukan festival bertanggal.
- Validasi setelah unggah: JSON berhasil diparse; 5 ID berurutan; jumlah field, contoh, kata kunci, kegiatan, makanan, serta kesesuaian jumlah karakter Hanzi dan suku kata Pinyin lulus pemeriksaan mesin.
- Commit file batch: `3d96a6cafeb3ad6e265f5889552a4f411b62c3a7`. Pemeriksaan mesin tidak menggantikan penilaian manual atas ketepatan nuansa bahasa, proses teknis, dan kecocokan setiap sumber.
- Tidak ada perubahan pada `main`, prompt resmi, batch terdahulu, register master, atau repo `mandarin_app`.


## 2026-12-17 — FT Batch 114 (FT-566–FT-570)
- Atas persetujuan pengguna, dibuat `FT/batch_114_hasil.json` pada branch `audit-bagian3-v1.6-penanggalan-festival`.
- Entri: FT-566 鲁派内画; FT-567 蓝印花布印染技艺; FT-568 竹编（东阳竹编）; FT-569 潮州木雕; FT-570 软木画.
- Cakupan: lukisan bagian dalam botol Zibo; pencelupan tahan warna kain biru Tongxiang; anyaman bambu tiga dimensi Dongyang; ukiran kayu kawasan Chaoshan; dan lanskap mini dari gabus Fuzhou.
- Nuansa wilayah penting: proyek nasional 潮州木雕 diajukan oleh Guangdong Jieyang, sementara tradisi historisnya mencakup kawasan Chaozhou–Shantou–Jieyang. Catatan entri menjelaskan perbedaan pengaju proyek dan cakupan tradisi.
- Masing-masing entri memiliki 24 field, 3 contoh, 3 kata kunci, 5 kegiatan dengan lokasi, serta 3 makanan lokal dengan lokasi. Makanan dijelaskan sebagai kuliner daerah, bukan dipaksakan sebagai bagian dari proses kerajinan.
- Sumber utama mencakup 中国非物质文化遗产网 dan instansi pemerintah daerah; tanggal festival tidak berlaku untuk tradisi kerajinan sehingga kedua field tanggal bernilai null.
- Validasi setelah unggah: JSON berhasil diparse; 5 ID berurutan; jumlah field, contoh, kata kunci, kegiatan, makanan, serta kesesuaian jumlah karakter Hanzi dan suku kata Pinyin lulus pemeriksaan mesin.
- Commit file batch: `71fe9dd64214c73c4b7390e623792dfba10a727a`. Pemeriksaan mesin tidak menggantikan penilaian manual atas ketepatan bahasa, teknik, dan kecocokan sumber.
- Tidak ada perubahan pada `main`, prompt resmi, batch terdahulu, register master, atau repo `mandarin_app`.


## 2026-12-17 — Batch 115 FT-571–FT-575 dibuat
- Dibuat `FT/batch_115_hasil.json` pada branch `audit-bagian3-v1.6-penanggalan-festival` setelah persetujuan pengguna.
- FT-571 赣南客家围屋营造技艺 — teknik pembangunan rumah kepung Hakka Gannan, terutama Longnan, Jiangxi.
- FT-572 永靖生铁冶铸技艺 — teknik pengecoran tradisional Yongjing, Gansu, dengan pasir Sungai Kuning untuk cetakan.
- FT-573 鹤庆银器锻制技艺 — teknik pengolahan dan penempaan perak Heqing, terutama Desa Xinhua, Yunnan.
- FT-574 小米醋酿造技艺 — teknik fermentasi cuka millet Xiangfen, Shanxi.
- FT-575 泽雅屏纸制作技艺 — teknik pembuatan kertas bambu Zeya, Wenzhou, Zhejiang.
- Setiap entri memiliki 24 field, 3 contoh, 3 kata kunci, 5 kegiatan berlokasi, dan 3 makanan khas daerah. Tanggal lunar dan tanggal Masehi diisi null karena entri merupakan tradisi kerajinan/teknik, bukan festival bertanggal.
- Sumber utama: 中国非物质文化遗产网 (ihchina.cn); sumber pemerintah daerah digunakan untuk konteks tambahan FT-571 dan FT-572.
- Tidak ada perubahan pada `main`, prompt resmi, batch sebelumnya, register master, atau repo `mandarin_app`.


## 2026-12-17 — Batch 116 FT-576–FT-580 dibuat
- Atas persetujuan pengguna, dibuat `FT/batch_116_hasil.json` pada branch `audit-bagian3-v1.6-penanggalan-festival`.
- FT-576 棠溪宝剑锻制技艺 — penempaan pedang Tangxi, berpusat di Xiping, Henan.
- FT-577 平阳麻笺制作技艺 — pembuatan kertas rami Pingyang, berpusat di Dengzhuang, Xiangfen, Shanxi.
- FT-578 稷山螺钿漆器髹饰技艺 — teknik lakir tatahan kerang Jishan, Shanxi.
- FT-579 松花石砚制作技艺 — pembuatan batu tinta Songhua, Benxi, Liaoning.
- FT-580 郯城木旋玩具 — mainan kayu bubut Tancheng, Shandong; klasifikasi resmi dipertahankan sebagai seni tradisional (传统美术), bukan teknik tradisional (传统技艺).
- Setiap entri memiliki 24 field, 3 contoh, 3 kata kunci, 5 kegiatan dengan lokasi, dan 2 makanan khas daerah dengan lokasi. Kedua field tanggal bernilai null karena entri merupakan tradisi kerajinan/seni rakyat, bukan festival bertanggal.
- Sumber utama kelima entri adalah 中国非物质文化遗产网 (ihchina.cn). Catatan membedakan tradisi Tangxi dari Longquan, kertas rami dari kertas bambu/kulit kayu, tatahan kerang Jishan dari teknik lakir lain, dan batu tinta Songhua dari jenis batu tinta daerah lain.
- Validasi setelah unggah: JSON berhasil diparse; lima ID berurutan; seluruh 24 field sesuai skema; jumlah contoh, kata kunci, kegiatan, makanan, serta jumlah karakter Hanzi dan suku kata Pinyin pada judul dan contoh lulus pemeriksaan mesin.
- Commit batch: `3477bd5edf76206cdd9786b74783a09017886e4b`. Pemeriksaan mesin tidak menggantikan kurasi manual atas nuansa bahasa, detail teknis, dan kecocokan setiap rincian tambahan.
- Tidak ada perubahan pada `main`, prompt resmi, batch terdahulu, register master, atau repo `mandarin_app`.


## 2026-12-17 — Batch 117 FT-581–FT-585 dibuat
- Atas persetujuan pengguna, dibuat `FT/batch_117_hasil.json` pada branch `audit-bagian3-v1.6-penanggalan-festival`.
- FT-581 古代钟表修复技艺 — restorasi jam mekanis kuno tradisi Museum Istana, Beijing.
- FT-582 传统香制作技艺（莞香制作技艺） — pengolahan gaharu dan pembuatan dupa Guanxiang, Dalingshan, Dongguan, Guangdong.
- FT-583 坎儿井开凿技艺 — penggalian sistem saluran air bawah tanah Karez, terutama Turpan dan Hami, Xinjiang.
- FT-584 传统造园技艺（扬州园林营造技艺） — pembangunan taman klasik Yangzhou, Jiangsu; cakupan tradisi regional dibedakan dari wilayah pusatnya.
- FT-585 铜器制作技艺（大同铜器制作技艺） — pembuatan benda tembaga tradisional Datong, Shanxi.
- Masing-masing entri memiliki 24 field, 3 contoh, 3 kata kunci, 5 kegiatan dengan lokasi, dan 2 makanan khas daerah dengan lokasi. Kedua field tanggal bernilai null karena kelima entri merupakan tradisi kerajinan/teknik, bukan festival bertanggal.
- Sumber utama kelima entri adalah 中国非物质文化遗产网 dan daftar penetapan nasional 2014; sumber pemerintah dan sumber standar digunakan untuk konteks kuliner. Catatan membedakan proyek resmi yang mencakup beberapa tradisi dupa, cakupan geografis Karez, serta sebaran teknik taman Yangzhou.
- Pemeriksaan mesin setelah unggah: JSON berhasil diparse; lima ID berurutan; seluruh entri memiliki tepat 24 field; jumlah contoh, kata kunci, kegiatan, makanan, serta jumlah karakter Hanzi dan suku kata Pinyin pada judul, contoh, kata kunci, dan makanan lulus pemeriksaan.
- Commit awal batch: `4aefe77b4b94a84d87174d5a64e9d17e0248879b`; revisi sumber dan catatan wilayah: `81c0f5580e3027aec8557519ac333a05924c4e67`. Pemeriksaan mesin tidak menggantikan kurasi manual atas nuansa bahasa dan rincian teknis.
- Tidak ada perubahan pada `main`, prompt resmi, batch terdahulu, register master, atau repo `mandarin_app`.


## 2026-12-17 — Batch 118 FT-586–FT-590 dibuat
- Dibuat `FT/batch_118_hasil.json` pada branch `audit-bagian3-v1.6-penanggalan-festival` setelah pengguna menyetujui kelima kandidat.
- FT-586 藏族矿植物颜料制作技艺 — pigmen mineral dan tumbuhan Tibet, Lhasa dan wilayah Tibet.
- FT-587 万安罗盘制作技艺 — pembuatan kompas tradisional Wan'an, Xiuning, Anhui.
- FT-588 蒙古族马具制作技艺 — perlengkapan berkuda Mongol, Horqin Left Rear Banner, Mongolia Dalam.
- FT-589 制扇技艺（王星记扇） — pembuatan kipas Wang Xingji, Hangzhou, Zhejiang.
- FT-590 剧装戏具制作技艺 — kostum dan perlengkapan panggung opera Beijing.
- Sumber utama kelima entri adalah halaman proyek dan daftar kerajinan resmi 中国非物质文化遗产网. Setiap entri memuat 24 field, tiga contoh, tiga kata kunci, lima kegiatan daerah, dan dua makanan khas wilayah sebagai konteks.
- Validasi struktur dan kesesuaian jumlah Hanzi/Pinyin dilakukan setelah unggah; hasil rinci dicatat setelah pemeriksaan selesai.


## 2026-12-17 — Batch 119 FT-591–FT-595 dibuat
- Dibuat `FT/batch_119_hasil.json` pada branch `audit-bagian3-v1.6-penanggalan-festival` setelah pengguna menyetujui kelima kandidat.
- FT-591 邢窑陶瓷烧制技艺 — teknik pembakaran keramik Xing, wilayah Xingtai, Hebei.
- FT-592 吉州窑陶瓷烧制技艺 — teknik pembakaran keramik Jizhou, Yonghe, Ji'an, Jiangxi.
- FT-593 一得阁墨汁制作技艺 — pembuatan tinta cair Yidege, Xicheng, Beijing.
- FT-594 传统制糖技艺（义乌红糖制作技艺） — pembuatan gula merah tradisional Yiwu, Zhejiang.
- FT-595 蒙自过桥米线制作技艺 — teknik pembuatan dan penyajian mi beras Guoqiao, Mengzi, Yunnan.
- Sumber utama adalah halaman proyek resmi 中国非物质文化遗产网. Legenda asal-usul Guoqiao Mixian dipisahkan secara eksplisit dari fakta sejarah.
- Validasi struktur: kelima entri memiliki 24 field, tiga contoh, tiga kata kunci, lima kegiatan dengan lokasi, dan dua makanan/konteks kuliner. Pemeriksaan jumlah Hanzi dan suku kata Pinyin pada judul, contoh, kata kunci, dan makanan lulus untuk seluruh entri.


## 2026-12-17 — FT Batch 120 (FT-596–FT-600) dibuat dan diverifikasi
- Setelah persetujuan pengguna, dibuat `FT/batch_120_hasil.json` pada branch `audit-bagian3-v1.6-penanggalan-festival`.
- FT-596 泥塑（天津泥人张） — seni patung tanah liat berwarna tradisi Tianjin Niren Zhang.
- FT-597 宣笔制作技艺 — teknik pembuatan kuas tulis Xuan, Xuancheng, Anhui.
- FT-598 徽墨制作技艺 — teknik pembuatan tinta batang Huizhou, terutama Shexian dan Jixi, Anhui; dibedakan dari tinta cair Yidege FT-593.
- FT-599 藏族造纸技艺 — teknik pembuatan kertas tradisional Tibet dengan bahan tumbuhan setempat.
- FT-600 苏绣 — tradisi sulaman Suzhou, Jiangsu; dibedakan dari sulaman Hakka FT-511 dan sulaman Miao FT-552.
- Sumber utama kelima entri adalah halaman proyek resmi 中国非物质文化遗产网. Sumber pemerintah daerah digunakan untuk konteks makanan dan lokasi. Kelima entri merupakan tradisi seni/kerajinan, bukan festival dengan tanggal tetap; kedua field tanggal bernilai null.
- Setiap entri memuat 24 field, 3 contoh, 3 kata kunci, 5 kegiatan dengan lokasi, dan 2 makanan daerah. Validasi jumlah karakter Hanzi dan suku kata Pinyin untuk judul, contoh, kata kunci, dan makanan dijalankan sebelum unggah.
- Tidak ada perubahan pada `main`, prompt resmi, batch sebelumnya, register master, atau repo `mandarin_app`.
- Status: file batch dibuat; verifikasi pasca-unggah menyusul.

- Koreksi validasi: dua nilai tema non-taksonomi “seni” pada FT-596 dan FT-600 diganti menjadi “budaya_tradisi” sesuai daftar tema resmi. Perubahan hanya pada file Batch 120.


## 2026-12-17 — FT Batch 121 (FT-601–FT-605) dibuat dan diverifikasi
- Setelah persetujuan pengguna, dibuat `FT/batch_121_hasil.json` pada branch `audit-bagian3-v1.6-penanggalan-festival`.
- FT-601 端砚制作技艺 — teknik pembuatan batu tinta Duan, Zhaoqing, Guangdong.
- FT-602 绍兴黄酒酿制技艺 — teknik fermentasi tradisional Shaoxing, Zhejiang; uraian bersifat dokumentasi warisan budaya dan bukan anjuran konsumsi alkohol.
- FT-603 茶艺（潮州工夫茶艺） — tradisi penyeduhan dan penyajian teh Gongfu Chaozhou; diklasifikasikan sebagai adat rakyat (民俗) sesuai sumber resmi.
- FT-604 竹刻（嘉定竹刻） — seni ukir bambu Jiading, Shanghai.
- FT-605 木版水印技艺 — teknik reproduksi lukisan/kaligrafi dengan cetak air blok kayu, dengan contoh pusat Duoyunxuan Shanghai.
- Kandidat 德化瓷烧制技艺 yang semula disetujui tidak dibuat ulang karena sudah ada sebagai FT-563. Diganti dengan 木版水印技艺 setelah pemeriksaan inventaris dan sumber resmi. Pencarian judul repositori tidak menemukan kecocokan judul untuk lima judul akhir; pencarian tersebut hanya penyaring awal, bukan jaminan tidak ada kemiripan konseptual.
- Sumber utama: 中国非物质文化遗产网; tiap entri mencantumkan halaman proyek resmi dan/atau materi resmi pendukung. Semua merupakan tradisi tanpa tanggal festival tunggal, sehingga field tanggal bernilai null.
- Setiap entri memiliki 24 field, 3 contoh, 3 kata kunci, 5 kegiatan dengan lokasi, dan 2 makanan daerah. Pemeriksaan tema menggunakan taksonomi resmi dan kecocokan jumlah Hanzi/Pinyin dijalankan sebelum unggah.
- Tidak ada perubahan pada `main`, prompt resmi, batch sebelumnya, register master, atau repo `mandarin_app`.
- Status: file batch dibuat; verifikasi pasca-unggah menyusul.


## 2026-12-17 — FT Batch 122 (FT-606–FT-610) dibuat dan diverifikasi
- Setelah persetujuan pengguna atas daftar kandidat yang telah dikoreksi untuk menghindari duplikasi, dibuat `FT/batch_122_hasil.json` pada branch `audit-bagian3-v1.6-penanggalan-festival`.
- FT-606 琉璃烧制技艺（曲阜琉璃瓦制作技艺） — teknik pembuatan genteng dan ornamen glasir arsitektur tradisional Qufu, Shandong.
- FT-607 陶器烧制技艺（德州黑陶烧制技艺） — teknik tembikar hitam Dezhou, Shandong, dengan pemolesan tanpa glasir dan pembakaran reduktif berkarbon.
- FT-608 醴陵釉下五彩瓷烧制技艺 — teknik porselen lima warna bawah glasir Liling, Hunan.
- FT-609 临清贡砖烧制技艺 — teknik produksi bata upeti Linqing, Shandong, yang secara historis memasok bahan bangunan untuk kompleks kerajaan.
- FT-610 钧瓷烧制技艺 — teknik pembakaran porselen Jun, Yuzhou, Henan, dengan ciri perubahan glasir selama pembakaran.
- Pemeriksaan kandidat menemukan tiga judul awal yang telah ada: 蓝印花布印染技艺 (FT-567), 永靖生铁冶铸技艺 (FT-572), dan 小米醋酿造技艺 (FT-574). Ketiganya tidak dibuat ulang dan diganti dengan kandidat yang berbeda.
- Sumber utama kelima entri adalah 中国非物质文化遗产网. Sumber Kementerian Kebudayaan dan Pariwisata serta pemerintah daerah digunakan untuk konteks kuliner dan wilayah. Makanan dicatat sebagai konteks kuliner daerah, bukan sebagai bagian dari proses kerajinan.
- Kelima entri merupakan tradisi kerajinan/teknik, bukan festival dengan tanggal tetap; `tanggal_lunar` dan `tanggal_masehi_kira_kira` diisi null.
- Pemeriksaan pra-unggah: lima ID berurutan, tepat 24 field per entri, tiga contoh, tiga kata kunci, lima kegiatan dengan lokasi, dua makanan dengan lokasi, tema dari taksonomi resmi, serta kecocokan jumlah karakter Hanzi dan suku kata Pinyin pada judul, contoh, kata kunci, dan makanan.
- Tidak ada perubahan pada `main`, prompt resmi, batch sebelumnya, register master, atau repo `mandarin_app`.
- Status: file batch dibuat; verifikasi pasca-unggah dilakukan setelah pengambilan ulang file.


## 2026-12-17 — FT Batch 123 (FT-611–FT-615) dibuat
- Setelah persetujuan pengguna, dibuat `FT/batch_123_hasil.json` pada branch `audit-bagian3-v1.6-penanggalan-festival`.
- FT-611 侗锦织造技艺 — tenun brokat Dong, terutama Kabupaten Otonom Dong Tongdao, Hunan.
- FT-612 芜湖铁画锻制技艺 — seni lukisan dari besi tempa Wuhu, Anhui.
- FT-613 定瓷烧制技艺 — teknik porselen Ding dari Quyang, Hebei.
- FT-614 唐三彩烧制技艺 — teknik tembikar glasir warna-warni Tang, dengan pusat tradisi modern di Luoyang dan Mengjin, Henan.
- FT-615 广彩瓷烧制技艺 — teknik dekorasi porselen lukis warna di atas glasir Guangzhou, Guangdong.
- Sumber utama kelima entri adalah 中国非物质文化遗产网. Sumber pemerintah daerah dan lembaga budaya digunakan untuk menguatkan lokasi, proses, dan konteks kuliner. Makanan dicatat sebagai konteks kuliner setempat, bukan sebagai bagian dari proses kerajinan.
- Batas pembedaan: FT-611 adalah tenun brokat, bukan sulaman; FT-612 adalah lukisan dari besi tempa, bukan lukisan tinta atau kerajinan tembaga; FT-613 dibedakan dari tradisi kiln Xing, Jizhou, Dehua, dan Jun melalui pusat Quyang serta teknik Ding; FT-614 adalah tembikar badan tanah dengan glasir suhu rendah dan pembakaran dua tahap; FT-615 adalah dekorasi lukis di atas glasir, berbeda dari porselen lima warna bawah glasir Liling dan genteng glasir arsitektur Qufu.
- Kelima entri merupakan tradisi kerajinan, bukan festival dengan tanggal tertentu; `tanggal_lunar` dan `tanggal_masehi_kira_kira` bernilai null.
- Pemeriksaan pra-unggah: lima ID berurutan FT-611–FT-615; setiap entri tepat 24 field, tiga contoh, tiga kata kunci, lima kegiatan dengan lokasi, dan dua makanan dengan lokasi; tema menggunakan taksonomi resmi; jumlah karakter Hanzi cocok dengan jumlah suku kata Pinyin pada judul, contoh, kata kunci, dan makanan.
- Tidak ada perubahan pada `main`, prompt resmi, batch sebelumnya, register master, atau repo `mandarin_app`.
- Status: file batch dibuat; verifikasi pasca-unggah dilakukan setelah pengambilan ulang file.


## 2026-12-17 — FT Batch 124 (FT-616–FT-620) dibuat dan diverifikasi
- Setelah persetujuan pengguna, dibuat `FT/batch_124_hasil.json` pada branch `audit-bagian3-v1.6-penanggalan-festival`.
- FT-616 风筝制作技艺（潍坊风筝） — teknik pembuatan layang-layang Weifang, Shandong; dibedakan melalui kerangka bambu, bentuk sayap keras/lunak, tabung, dan rangkaian panjang.
- FT-617 苏州缂丝织造技艺 — teknik tenun kesi Suzhou, Jiangsu; dibedakan dari sulaman dan brokat melalui teknik 通经断纬 (pakan berwarna yang disisipkan terputus menurut motif).
- FT-618 傣族慢轮制陶技艺 — teknik tembikar roda lambat masyarakat Dai di Xishuangbanna, Yunnan. Kandidat 宜兴紫砂陶制作技艺 yang semula disetujui tidak dibuat ulang karena sudah tercatat sebagai FT-561; diganti dengan tradisi tembikar Dai yang berbeda dari teknik porselen/tembikar kiln.
- FT-619 灯彩（泉州花灯） — tradisi pembuatan lentera hias Quanzhou, Fujian; mencakup rangka bambu, pelapisan, dekorasi, dan teknik tusuk jarum.
- FT-620 银饰锻制技艺（苗族银饰锻制技艺） — teknik penempaan perhiasan perak Miao di Jianhe, Guizhou; variasi Gedong, Nanzhai, dan Jiuyang dibedakan berdasarkan dokumentasi proyek.
- Sumber utama kelima entri berasal dari 中国非物质文化遗产网. Sumber pemerintah/daerah dan sumber budaya setempat digunakan untuk menguatkan konteks wilayah serta kuliner. Makanan dicatat sebagai konteks daerah, bukan bagian dari proses kerajinan.
- Kelima entri merupakan tradisi kerajinan, bukan festival dengan tanggal tetap; `tanggal_lunar` dan `tanggal_masehi_kira_kira` bernilai null.
- Validasi pasca-unggah: JSON berhasil diparse; lima ID berurutan FT-616–FT-620; setiap entri tepat 24 field, tiga contoh, tiga kata kunci, lima kegiatan dengan lokasi, dan dua makanan dengan lokasi; tema menggunakan taksonomi resmi; jumlah karakter Hanzi cocok dengan jumlah suku kata Pinyin pada judul, contoh, kata kunci, dan makanan.
- Tidak ada perubahan pada `main`, prompt resmi, batch sebelumnya, register master, atau repo `mandarin_app`.
- Status: **Batch 124 selesai dibuat dan diverifikasi di branch kerja.**



## 2026-12-19 — FT Batch 125 (FT-621–FT-625) dibuat dan diverifikasi
- Setelah persetujuan pengguna, dibuat `FT/batch_125_hasil.json` pada branch `audit-bagian3-v1.6-penanggalan-festival`.
- FT-621 武夷岩茶（大红袍）制作技艺 — teknik pengolahan teh batu Wuyi/Da Hong Pao, Wuyishan, Fujian; dibedakan dari tradisi teh upeti Beiyuan dan upacara teh Chaozhou.
- FT-622 镇江恒顺香醋酿制技艺 — fermentasi cuka aromatik Hengshun, Zhenjiang, Jiangsu; ciri utama fermentasi padat bertingkat dan pematangan dalam wadah keramik.
- FT-623 彩带编织技艺（畲族彩带编织技艺） — tenun pita tradisional masyarakat She di Jingning, Zhejiang; berbeda dari brokat dan sulaman.
- FT-624 赫哲族鱼皮制作技艺 — pengolahan kulit ikan masyarakat Hezhe di kawasan Tongjiang, Heilongjiang.
- FT-625 木活字印刷技术 — teknik cetak huruf lepas kayu di Dongyuan, Rui'an, Zhejiang; terutama digunakan untuk pencetakan silsilah keluarga dan dibedakan dari cetak blok kayu FT-605.
- Sumber utama kelima entri berasal dari 中国非物质文化遗产网. Sumber pemerintah dan lembaga resmi daerah digunakan untuk memeriksa kuliner lokal serta konteks wilayah. Makanan dicatat sebagai konteks daerah, bukan bagian dari proses kerajinan.
- Kelima entri merupakan tradisi kerajinan/teknik, bukan festival bertanggal; `tanggal_lunar` dan `tanggal_masehi_kira_kira` diisi null.
- Validasi pasca-unggah dilakukan dengan mengambil ulang JSON dari GitHub: lima ID berurutan FT-621–FT-625; setiap entri memiliki tepat 24 field, tiga contoh, tiga kata kunci, lima kegiatan berlokasi, dan dua makanan berlokasi; tema sesuai taksonomi resmi; jumlah Hanzi cocok dengan suku kata Pinyin pada judul, contoh, kata kunci, dan makanan.
- Tidak ada perubahan pada `main`, prompt resmi, batch sebelumnya, register master, atau repo `mandarin_app`.
- Status: **Batch 125 selesai dibuat dan diverifikasi di branch kerja.**


## 2026-12-19 — FT Batch 126 (FT-626–FT-630) dibuat dan diverifikasi
- Setelah persetujuan pengguna, dibuat `FT/batch_126_hasil.json` pada branch `audit-bagian3-v1.6-penanggalan-festival`.
- FT-626 香云纱染整技艺 — teknik penyempurnaan sutra Xiangyunsha di Shunde, Guangdong; dibedakan dari batik tahan-lilin karena menggunakan sari 薯莨 dan lumpur sungai.
- FT-627 潮州嵌瓷 — dekorasi arsitektur Chaozhou menggunakan pecahan porselen berwarna yang disusun menjadi ornamen timbul.
- FT-628 广州榄雕 — seni ukir mikro menggunakan biji 乌榄, terutama di kawasan Zengcheng/Guangzhou.
- FT-629 苗族蜡染技艺 — teknik tekstil tahan-lilin masyarakat Miao, dengan fokus wilayah Danzhai, Guizhou.
- FT-630 郎卡杰唐卡绘画技艺 — tradisi lukisan Thangka aliran Langkajie di Luhuo, Ganzi, Sichuan.
- Sumber utama yang dicantumkan adalah portal warisan budaya takbenda dan lembaga kebudayaan daerah; makanan dicatat sebagai konteks kuliner wilayah, bukan bagian dari proses kerajinan.
- Kelima entri merupakan teknik/tradisi kerajinan, bukan festival bertanggal; `tanggal_lunar` dan `tanggal_masehi_kira_kira` diisi null.
- Validasi pasca-unggah dilakukan dengan mengambil ulang JSON dari GitHub: lima ID FT-626–FT-630; setiap entri memiliki tepat 24 field, tiga contoh, tiga kata kunci, lima kegiatan berlokasi, dan dua makanan; tema sesuai taksonomi resmi; jumlah Hanzi cocok dengan jumlah suku kata Pinyin untuk judul, contoh, kata kunci, dan makanan.
- Tidak ada perubahan pada `main`, prompt resmi, batch sebelumnya, register master, atau repo `mandarin_app`.
- Status: **Batch 126 selesai dibuat dan diverifikasi di branch kerja.**

## 2026-12-19 — FT Batch 127 (FT-631–FT-635) dibuat
- Setelah persetujuan pengguna, dibuat `FT/batch_127_hasil.json` pada branch `audit-bagian3-v1.6-penanggalan-festival`.
- FT-631 南京云锦木机妆花手工织造技艺 — tenun brokat Yunjin Nanjing dengan alat tenun kayu besar.
- FT-632 宁波骨木镶嵌制作技艺 — tatahan tulang dan kayu tradisional Ningbo.
- FT-633 乡城白藏房营造技艺 — teknik pembangunan rumah Tibet putih Xiangcheng, Ganzi.
- FT-634 江油铁锅制作技艺 — teknik pengecoran wajan besi tradisional Jiangyou.
- FT-635 四川青铜器修复技艺 — konservasi dan restorasi artefak perunggu arkeologis Sichuan.
- Sumber utama meliputi portal warisan budaya takbenda Tiongkok, UNESCO, pemerintah Xiangcheng, media pemerintah daerah, dan lembaga arkeologi Sichuan. Makanan dicatat sebagai konteks kuliner wilayah, bukan bahan atau bagian dari proses kerajinan.
- Semua entri merupakan tradisi/keahlian kerajinan atau konservasi, bukan festival bertanggal; `tanggal_lunar` dan `tanggal_masehi_kira_kira` bernilai null.
- Pemeriksaan struktur pra-unggah: lima ID berurutan FT-631–FT-635; masing-masing 24 field, tiga contoh, tiga kata kunci, lima kegiatan berlokasi, dan dua makanan berlokasi. Pemeriksaan bahasa dan konsistensi rincian tetap memerlukan telaah manual.
- Tidak ada perubahan pada `main`, prompt resmi, batch sebelumnya, register master, atau repo `mandarin_app`.
- Status: file batch dibuat; verifikasi pasca-unggah dilakukan dengan mengambil ulang file.


## 2026-12-19 — Audit cakupan FT-001–635 dikonsolidasikan dan diperiksa konsistensinya
- Register pusat: `FT/REGISTER_AUDIT_CAKUPAN_FT_001_635.md`, versi **v1.7 — BELUM FINAL**, branch `audit-bagian3-v1.6-penanggalan-festival`.
- Cakupan register: seluruh 635 ID memiliki keputusan kategori FT. FT-001–213 dicatat dengan keputusan individual; FT-214–635 dicakup oleh keputusan rentang/kelompok, dengan tambahan keputusan individual untuk FT-249 dan FT-251–260 setelah pemeriksaan batch 50–52.
- Audit konsistensi FT-001–213: 213/213 baris individual, tidak ada ID hilang atau ganda. Komposisi: 182 PERTAHANKAN, 23 PERTAHANKAN bersyarat, 5 KELUARKAN sementara, 3 KELUARKAN.
- Audit konsistensi FT-214–635: seluruh 422 ID tercakup oleh baris keputusan; duplikasi pencatatan FT-253 dibersihkan. Status FT-235 diselaraskan menjadi KELUARKAN sementara di seluruh catatan.
- Sepuluh ID yang sebelumnya belum memiliki keputusan eksplisit (FT-249 dan FT-251–260) kini diputuskan pada §4.2A berdasarkan isi batch dan sumber_ref. Sebagian dipertahankan, sebagian dikeluarkan sementara; batas wilayah dan tingkat bukti dicatat.
- Audit relasi/duplikasi tidak diulang. Sepuluh kelompok duplikasi, REL-001, SEM-001–047, dan delapan kelompok festival induk/adat lokal tetap diperlakukan sebagai relasi, bukan alasan otomatis untuk mengubah kelayakan kategori.
- Batas epistemik: keputusan register adalah audit cakupan kategori FT; bukan verifikasi ulang seluruh fakta historis pada 635 entri dan bukan persetujuan untuk menghapus/memindahkan data.
- Batch historis, prompt resmi, master registry, repo `mandarin_app`, dan branch `main` tidak diubah.
- Commit register final audit: `061880d682f4e0c668b35adf4f1e8a7ebd5e052d`; content SHA `4efa2eceb344a68f59ac29a481ba3e24afc8ce02`.
- Status: **register cakupan lengkap dan audit konsistensi selesai; perubahan data menunggu rencana terpisah dan persetujuan.**


## 2026-12-19 — Draf usulan kurasi data FT-001–635 dibuat
- Dokumen baru: `FT/USULAN_KURASI_DATA_FT_001_635.md`.
- Acuan: register cakupan FT v1.7. Klasifikasi 635 ID diringkas menjadi 332 PERTAHANKAN, 31 PERTAHANKAN bersyarat, 41 PERTAHANKAN sementara, 58 KELUARKAN sementara, dan 173 KELUARKAN.
- Usulan memisahkan pengeluaran dari kategori FT dari penghapusan arsip: batch historis tetap utuh; tidak ada perpindahan otomatis ke kategori lain.
- Urutan penerapan, syarat perbaikan, verifikasi tertunda, validasi, dan gerbang persetujuan dicatat dalam dokumen.
- Dokumen berstatus **DRAF USULAN — BELUM DISETUJUI, BELUM DITERAPKAN**. Tidak ada batch JSON, prompt resmi, master registry, atau `main` yang diubah.
- Commit dokumen usulan: `96dda2574866eee52e8f2794fa2860be1eb5f8e8`; content SHA terverifikasi: `3f5c4c0b25262d97fa50034108200102cac06daf`.


## 2026-12-19 — Manifest draf kurasi FT per ID dibuat
- Dokumen baru: `FT/MANIFEST_KURASI_FT_001_635_DRAF.csv`, 635 baris data, satu baris untuk setiap ID FT-001–635.
- Kolom mencatat ID, batch sumber, keputusan register, tindakan yang diusulkan, dan status bahwa rekaman sumber belum ditinjau per ID.
- Pemetaan batch mengikuti lima entri per batch; spot-check batch 2, 3, 61, 69, 79, 96, dan 127 cocok dengan ID aktual.
- Jumlah keputusan sama dengan register v1.7: 332 PERTAHANKAN, 31 PERTAHANKAN bersyarat, 41 PERTAHANKAN sementara, 58 KELUARKAN sementara, dan 173 KELUARKAN.
- Manifest adalah alat pelacakan keputusan, bukan bukti verifikasi konten per entri. Rekaman batch belum diperiksa satu per satu; tidak ada batch JSON yang diubah.
- Commit manifest: `7c6a655006e7ff57f30a703e9a2bcb9f0e1fae39`.


## 2026-12-19 — Review rekaman batch untuk 31 entri FT bersyarat
- Dokumen baru: `FT/REVIEW_REKAMAN_BERSYARAT_FT_057_490.md`.
- Seluruh 31 entri PERTAHANKAN bersyarat dicocokkan dengan rekaman batch aktual dan syarat register.
- Triase editorial: 15 perlu koreksi cakupan sebelum rilis; 3 ditahan untuk bukti tambahan (FT-109, FT-206, FT-256); 1 perlu penentuan ulang identitas objek (FT-232); 12 memerlukan penajaman terbatas.
- Kolom review pada 31 baris terkait di manifest diperbarui menjadi `DITINJAU_REKAMAN_BATCH;SUMBER_PRIMER_BELUM_DIVERIFIKASI_ULANG`.
- Ini bukan verifikasi ulang sumber primer. Tidak ada batch historis atau data entri yang diubah.
- Commit review: `780f12273b3ecf839efbf9a1d9610c681c5c29f0`.


## 2026-12-19 — Pemeriksaan sumber terarah FT-109, FT-206, FT-256
- FT-109: portal Pemerintah Kota Huaihua mengonfirmasi tradisi tahunan lokal, tetapi uraian yang tersedia lebih berfokus pada kegiatan rumah tangga dan persembahan leluhur; bukti struktur komunal belum cukup. Tetap ditahan.
- FT-206: sumber resmi ICH nasional menjelaskan partisipasi komunal pada desa berbasis klan, termasuk upacara, pertunjukan, penghormatan lansia, dan jamuan. Status “tahan” diubah menjadi penajaman terbatas: pertahankan hanya dalam cakupan desa/klan yang terdokumentasi.
- FT-256: sumber yang tersedia belum cukup memastikan atribusi Gelao dan struktur komunal; uraian 春社 yang lebih rinci dalam sumber pembanding merujuk Mulao. Tetap ditahan sampai atribusi Gelao dapat dibuktikan.
- Triase 31 entri bersyarat diperbarui: 15 koreksi wajib, 13 penajaman terbatas, 2 ditahan (FT-109 dan FT-256), 1 identitas perlu ditentukan ulang (FT-232).
- Dokumen review dan kolom manifest diperbarui. Tidak ada batch historis yang diubah.


## 2026-12-19 — Pemeriksaan sumber tambahan FT-099, FT-114, FT-115
- FT-099: sumber resmi Ruoergai mengonfirmasi kegiatan komunal dan hiburan setelah ritual, sekaligus mencatat pembatasan partisipasi perempuan. Koreksi entri wajib mencatat batasan gender dan komunitas lokal.
- FT-114: sumber NEAC menyebut 祭山神 pada 三月初三 sebagai kegiatan seluruh desa di banyak komunitas Gelao, tetapi pesertanya laki-laki dan ada pengecualian wilayah. Koreksi entri wajib menyatakan batasan tersebut.
- FT-115: sumber yang ditemukan menggambarkan persembahan api pada tingkat rumah tangga/keluarga; belum ditemukan bukti struktur festival publik. Entri ditahan dari rilis FT sampai ada bukti komunal tambahan.
- Triase 31 entri bersyarat kini: 14 koreksi wajib, 13 penajaman terbatas, 3 ditahan (FT-109, FT-115, FT-256), dan 1 identitas perlu ditentukan ulang (FT-232).
- Dokumen review dan manifest diperbarui; tidak ada batch historis yang diubah.


## 2026-12-19 — Verifikasi sumber terarah sepuluh entri FT bersyarat
- Sumber pemerintah/ICH diperiksa untuk FT-092, FT-099, FT-114, FT-116, FT-137, FT-139, FT-181, FT-201, FT-307, dan FT-309.
- Hasil utama: FT-092 terbukti sebagai kegiatan kolektif desa yang menjadi inti 昂玛突节; FT-099 dan FT-114 harus menyebut pembatasan partisipasi laki-laki; FT-116 memiliki struktur tiga hari dan cakupan 凤凰山/粤东; FT-137 dan FT-139 didukung sebagai upacara publik dalam konteks festival budaya; FT-181 memiliki dua 庙会 komunal 春社/秋社; FT-201 adalah pertunjukan penyerta 元宵节; FT-307 dan FT-309 didukung sebagai kegiatan ziarah/庙会 dengan partisipasi luas.
- Dokumen review dan status sumber pada manifest diperbarui. Pemeriksaan sumber ini tidak mengubah batch historis.


## 2026-12-19 — Verifikasi sumber tambahan FT-120, FT-138, FT-163, FT-334, FT-490
- FT-120: sumber pemerintah/media membedakan ritual pohon keluarga pada 正月十四 dari perayaan kolektif kelompok klan di 祖宗树 pada 八月十五; keluaran FT harus fokus pada bagian kolektif.
- FT-138 dan FT-163: sumber ICH mengonfirmasi upacara Mazu di ruang publik dengan peziarah luas serta 庙会 宝顶架香 berskala besar.
- FT-334: sumber ICH dan provinsi mengonfirmasi beberapa tradisi迎城隍 di Xi'an; tanggal dan bentuk harus tetap dibatasi per komunitas.
- FT-490: sumber 2026 mengonfirmasi 内洋村 pada 正月十四 dan 美阳村 pada 农历十月廿三, dengan kegiatan komunal, pemilihan猪王, pengunjung, dan 全猪宴.
- Dokumen review dan manifest diperbarui. Tidak ada batch historis yang diubah.


## 2026-12-21 — Penyelesaian pemeriksaan sumber 31 entri FT bersyarat
- Pemeriksaan sumber terarah untuk 12 ID tersisa selesai: FT-057, FT-072, FT-086, FT-111, FT-132, FT-141, FT-172, FT-180, FT-211, FT-232, FT-252, FT-284.
- FT-086: sumber ICH secara eksplisit mendukung kegiatan komunal seluruh desa; pindah dari koreksi wajib ke penajaman terbatas.
- FT-132: sumber pemerintah mengonfirmasi perayaan komunitas, sementara ritual inti di hutan keramat memiliki pembatasan peserta; keluaran harus membedakan festival publik dan ritual sakral.
- FT-232: sumber ICH memastikan 立春 adalah 节气, bukan satu festival spesifik. Usulan editorial: keluarkan objek generik ini dari FT; 九华立春祭 atau 班春劝农 hanya dapat dipertimbangkan sebagai entri baru setelah pemeriksaan duplikasi dan persetujuan.
- FT-252: sumber pemerintah mendukung perayaan komunitas, tetapi uraian harus membedakan ritual keluarga tahunan, upacara besar berkala, dan acara publik kontemporer.
- Hasil akhir pemeriksaan bersyarat: 31/31 rekaman batch diperiksa; 31/31 mendapat pemeriksaan sumber terarah. Triase: 13 koreksi wajib, 14 penajaman terbatas, 3 ditahan (FT-109, FT-115, FT-256), 1 identitas dikeluarkan dari FT (FT-232).
- Dokumen review dan manifest diperbarui. Tidak ada batch historis yang diubah.
- Commit review: `7b38f55938318faebfc9b5f6e008d06f0a4e0d5d`; commit manifest: `70c98d58d25b7689360aff02fbabbdeb74fd325c`.

## 2026-12-21 — Review 41 entri FT “PERTAHANKAN sementara”
- Mengambil seluruh 41 ID dan nama file batch sumber langsung dari manifest, lalu memeriksa rekaman aktual pada 12 batch terkait. Tidak mengulang audit cakupan FT-001–635.
- Menyelesaikan review cakupan 41 entri: 38 dipertahankan sebagai festival/pertemuan/pekan kuil/perayaan komunitas; 3 dipertahankan sebagai tradisi atau pertunjukan penyerta festival induk (FT-376 春官送福, FT-382 抡花, FT-395 南庄无根架火).
- Sumber pemerintah/warisan budaya yang relevan mendukung keberadaan bentuk komunal untuk entri-entri tersebut. Cakupan lokal, variasi kalender, siklus penyelenggaraan, dan batas peserta dicatat pada laporan review.
- FT-267 dibatasi pada pertemuan komunitas Jiarong; FT-268 dibatasi pada masyarakat Lisu Xinshan. FT-376, FT-382, dan FT-395 tidak boleh ditampilkan sebagai festival mandiri.
- Rekomendasi cakupan: tidak ada dari 41 entri yang perlu dikeluarkan dari FT. Rekomendasi ini tidak mengesahkan otomatis semua detail historis/etnografis pada setiap kolom.
- Laporan: `FT/REVIEW_REKAMAN_PERTAHANKAN_SEMENTARA_FT_266_413.md`.
- Manifest diperbarui pada 41 baris yang benar-benar direview; total 72 dari 635 baris kini memiliki status pemeriksaan sumber (31 entri bersyarat sebelumnya + 41 entri tahap ini).
- Tidak ada batch historis, prompt resmi, register master, repo aplikasi, atau branch `main` yang diubah. Pekerjaan tetap pada `audit-bagian3-v1.6-penanggalan-festival`.
- Tahap berikutnya: review 58 entri `KELUARKAN sementara` terhadap rekaman aktual dan sumber terarah, untuk memastikan tidak ada festival komunal yang keliru dikeluarkan.

## 2026-12-21 — Review 58 entri FT “KELUARKAN sementara”
- Mengambil 58 ID dan nama batch sumber dari manifest, lalu membaca rekaman aktual pada batch terkait. Tidak mengulang audit cakupan FT-001–635.
- Review menghasilkan: 20 direkomendasikan kembali menjadi PERTAHANKAN (termasuk FT-338 sebagai tradisi penyerta China Fishing Festival); 29 tetap di luar FT; 8 rekaman merupakan duplikat/relasi sangat mirip yang tidak boleh dirilis terpisah; 1 ditahan untuk bukti tambahan (FT-254).
- Kasus penting yang terbukti memenuhi bentuk perayaan komunal antara lain FT-080 渔民开洋谢洋节, FT-142 炎帝陵祭典, FT-264 锡伯族鱼清明, FT-301 普米族拈达则封山仪式, FT-317 长洲太平清醮, FT-319 鱼行醉龙节, FT-320 孝子祭, FT-326 澳门土地信俗, FT-327 澳门哪吒信俗, FT-338 石浦-富岗如意信俗, FT-340 西王母信俗, FT-405 汤和信俗.
- FT-343 dan FT-344 dipertahankan dengan batas sebagai tradisi/pertunjukan penyerta observansi atau festival induk, bukan festival mandiri.
- FT-463 tetap di luar FT karena sumber pemerintah menggambarkannya sebagai tata ritual produksi pertanian per desa; FT-254 ditahan karena sumber etnografi yang tersedia belum cukup mengunci identitas dan cakupan entri spesifik.
- Laporan: `FT/REVIEW_REKAMAN_KELUARKAN_SEMENTARA_FT_080_463.md`.
- Manifest mencatat 58 entri ini telah ditinjau; bersama 31 entri bersyarat dan 41 entri pertahankan sementara, total 130/635 rekaman kini memiliki catatan pemeriksaan sumber/rekaman.
- Tidak ada batch historis, prompt resmi, register master, repo aplikasi, atau branch `main` yang diubah. Tidak ada usulan kurasi yang diterapkan.
- Tahap berikutnya: konsolidasikan rekomendasi hasil review untuk ditinjau pengguna; jangan membuat keluaran kurasi final atau mengubah status data sebelum persetujuan eksplisit.



## 2026-12-21 — Rekonsiliasi review 58 entri FT
- Menyelaraskan laporan review 58 entri dan usulan kurasi. Koreksi inkonsistensi judul bagian duplikat: terdapat 8 ID, bukan 7.
- Rekomendasi hasil review: 20 kembali menjadi kandidat PERTAHANKAN; 29 tetap di luar FT; 8 tidak dirilis terpisah karena duplikasi/relasi sangat mirip; FT-254 ditahan untuk bukti tambahan.
- Manifest mempertahankan kolom keputusan awal register sebagai jejak audit dan mencatat hasil review pada proposed_action serta source_record_review; tidak mengganti klasifikasi historis register.
- Tidak ada batch historis, prompt resmi, master registry, atau branch main yang diubah. Tidak ada keluaran data kurasi yang diterapkan.


## 2026-12-21 — Penyusunan usulan patch kurasi 92 entri FT
- Membuat `FT/USULAN_PATCH_KURASI_FT_92_ENTRI.md` sebagai dokumen usulan editorial untuk 31 entri PERTAHANKAN bersyarat, 20 entri yang dikembalikan ke PERTAHANKAN, dan 41 entri PERTAHANKAN sementara.
- Dokumen memuat instruksi per ID, pembatasan wilayah/komunitas, konteks festival induk, tiga entri bersyarat yang tetap ditahan (FT-109, FT-115, FT-256), serta FT-232 yang tidak sesuai sebagai objek festival generik.
- Addendum menjelaskan FT-254 tetap ditahan dari review 58 entri, di luar 92 entri utama; 29 entri tetap di luar FT dan 8 tidak dirilis terpisah karena duplikasi/relasi.
- Proposal hanya untuk keluaran kurasi baru. Tidak ada batch historis, manifest, prompt resmi, master registry, repo aplikasi, atau branch `main` yang diubah. Belum ada data kurasi yang diterapkan.
- Langkah berikutnya: minta persetujuan pengguna atas usulan editorial ini; setelah disetujui, siapkan keluaran kurasi terpisah dan diff untuk pemeriksaan, bukan menimpa batch historis.


## 2026-12-21 — Baseline kandidat data kurasi FT v1
- Setelah persetujuan pengguna atas usulan patch 92 entri, dibuat direktori `FT/kurasi_v1/` sebagai keluaran kandidat terpisah; delapan file JSON memuat 420 rekaman kandidat, dan manifest memetakan seluruh 635 ID.
- Seleksi kandidat: 332 entri dari keputusan register awal PERTAHANKAN (belum ditinjau per ID), 27 entri bersyarat yang dapat dipertahankan setelah koreksi editorial, 20 entri hasil review yang dikembalikan ke PERTAHANKAN, dan 41 entri hasil review yang dipertahankan dengan batasan cakupan.
- Tidak masuk kandidat: 173 entri yang keputusan cakupannya belum diverifikasi satu per satu, 29 entri tetap di luar FT, 8 duplikat/relasi tidak dirilis terpisah, 4 entri ditahan (FT-109, FT-115, FT-256, FT-254), serta FT-232 yang bukan festival generik.
- Validasi: 635 baris manifest; 420 rekaman kandidat; 420 ID unik; tidak ada ID kandidat yang hilang/berlebih dibanding manifest; seluruh rekaman memiliki field hanzi. Delapan bagian berisi 70, 62, 70, 55, 56, 62, 38, dan 7 rekaman.
- Batas: teks asli dari batch sumber belum diedit di JSON kandidat. Patch editorial per ID tetap menjadi instruksi terpisah pada `FT/USULAN_PATCH_KURASI_FT_92_ENTRI.md`; dataset belum siap produksi dan bukan rilis aplikasi.
- Batch historis, manifest awal, prompt resmi, master registry, repo aplikasi, dan branch `main` tidak diubah.

## 2026-12-21 — Penerapan catatan editorial 88 kandidat FT
- Setelah persetujuan pengguna atas arah patch, menerapkan catatan batas editorial pada field `catatan` untuk 88 rekaman kandidat: 27 entri bersyarat, 20 entri yang dikembalikan, dan 41 entri yang dipertahankan dengan pembatasan.
- Catatan mencakup pembatasan lokasi/komunitas, struktur kegiatan komunal, variasi kalender/tanggal, dan keterkaitan dengan festival induk. FT-376, FT-382, dan FT-395 ditandai eksplisit sebagai unsur festival, bukan festival mandiri.
- Validasi ulang: delapan JSON tetap berisi 420 rekaman dan 420 ID unik; tidak ada ID ganda; himpunan ID cocok persis dengan 420 status kandidat pada manifest 635 baris; seluruh 88 ID sasaran memiliki catatan editorial; FT-109, FT-115, FT-256, FT-254, dan FT-232 tetap tidak masuk kandidat.
- Ditemukan anomali lama pada FT-413: field `conto例` ada berdampingan dengan `contoh`. Tidak dinormalisasi pada tahap ini karena perubahan skema perlu pemeriksaan tersendiri.
- Batas: yang diterapkan adalah catatan pembatasan editorial di field `catatan`, bukan penulisan ulang menyeluruh field makna/asal-usul/kegiatan. 332 entri awal PERTAHANKAN belum ditinjau satu per satu; dataset tetap kandidat kerja, bukan rilis produksi.
- Batch historis, prompt resmi, master registry, manifest audit awal, repo aplikasi, dan branch `main` tidak diubah.

## 2026-12-21 — Penyelarasan deskripsi utama 88 kandidat FT
- Meringkas catatan batas editorial yang sudah disetujui ke field `makna` pada 88 rekaman yang sama (27 bersyarat, 20 dikembalikan, 41 dengan batasan). Ringkasan diambil dari catatan per ID yang telah diterapkan; tidak menambahkan klaim sejarah baru.
- Tujuan perubahan: batas lokasi/komunitas, bentuk komunal, variasi kalender, dan hubungan dengan festival induk tampak langsung pada deskripsi utama, bukan hanya di field catatan.
- Validasi: 420 rekaman/420 ID unik; cocok persis dengan manifest 635 baris dan 420 status kandidat; 88/88 rekaman sasaran memiliki ringkasan editorial di makna; lima ID yang ditahan/dikeluarkan tetap tidak masuk; FT-376/382/395 tetap ditandai sebagai unsur festival.
- Batas: belum dilakukan penulisan ulang menyeluruh field asal_usul, adat_dan_kegiatan, makanan_khas, dan variasi_daerah. Sebanyak 332 entri awal PERTAHANKAN belum diverifikasi satu per satu. Dataset tetap kandidat kerja, bukan rilis produksi.
- Anomali FT-413 (`conto例` berdampingan dengan `contoh`) tetap dicatat dan belum dinormalisasi.
- Batch historis, prompt resmi, master registry, dan branch `main` tidak diubah.

## 2026-12-21 — Koreksi kegiatan dan variasi lokal kandidat FT
- Koreksi terarah pada `adat_dan_kegiatan` dan `variasi_daerah` untuk 15 rekaman: FT-099, FT-114, FT-120, FT-132, FT-181, FT-201, FT-252, FT-264, FT-266, FT-267, FT-268, FT-376, FT-382, FT-395, FT-490.
- Fokus: pembatasan peserta ritual inti (FT-099/114/132), pemisahan praktik rumah tangga dari observansi klan (FT-120), pemisahan dua pertemuan 春社/秋社 (FT-181), penegasan pertunjukan unsur 春节/元宵节 bukan festival mandiri (FT-201/376/382/395), pemisahan ritual keluarga tahunan dan 大祭 berkala (FT-252), serta pemisahan tanggal/komunitas Neiyang dan Meiyang (FT-490).
- Struktur kegiatan FT-252, FT-264, FT-266, FT-267, dan FT-268 diseragamkan menjadi objek `kegiatan` dan `daerah` setelah ditemukan format daftar string lama.
- Validasi dataset: 420 rekaman, 420 ID unik, tanpa duplikasi; 635 baris manifest; 420 kandidat; lima ID ditahan/dikeluarkan tetap tidak masuk. Seluruh 15 rekaman sasaran memiliki daftar kegiatan dan variasi daerah.
- Batas: 26 rekaman lain pada kelompok FT-226–FT-270 masih memakai daftar string pada `adat_dan_kegiatan`, dan FT-413 masih memiliki field typo `conto例` berdampingan dengan `contoh`. Tidak diperbaiki karena di luar patch saat ini. 332 kandidat awal belum diverifikasi satu per satu; dataset belum siap produksi.
- Batch historis, prompt resmi, master registry, dan branch `main` tidak diubah.

## 2026-12-21 — Koreksi terarah 14 rekaman FT berikutnya
- Diselaraskan field `adat_dan_kegiatan` dan `variasi_daerah` untuk FT-092, FT-116, FT-137, FT-138, FT-139, FT-163, FT-172, FT-180, FT-206, FT-211, FT-284, FT-307, FT-309, dan FT-334.
- Fokus koreksi: FT-092 sebagai bagian 昂玛突节, bukan festival mandiri; pembatasan komunitas dan siklus FT-116; pembedaan upacara publik Qufu/Meizhou/Tianshui; struktur pekan ziarah FT-163/172/180; cakupan desa/klan FT-206; variasi dan pemudaran praktik FT-211; cakupan komunitas Axi FT-284; durasi/partisipasi FT-307 dan cakupan sepuluh desa FT-309; variasi lokal Wangqu dan 都城隍庙 pada FT-334.
- Validasi: 420 rekaman, 420 ID unik, tanpa duplikasi; manifest 635 baris dan 420 kandidat; tidak ada ID yang ditahan/dikeluarkan masuk ke kandidat. Seluruh 14 target memiliki daftar kegiatan berbentuk objek `kegiatan`/`daerah` dan variasi daerah.
- Batas: koreksi ini bersifat editorial terarah berdasarkan hasil review yang sudah ada, bukan verifikasi menyeluruh seluruh klaim sejarah/etnografi. Dataset tetap belum siap produksi; 332 kandidat awal belum diperiksa per ID.



### Koreksi terarah — 2026-12-21
- FT-142: kegiatan dan variasi daerah diperjelas untuk membedakan 公祭/告祭 sebagai penghormatan publik resmi yang jadwalnya mengikuti penyelenggara, dari 民祭 sebagai praktik masyarakat. Tidak lagi memberi kesan siklus resmi selalu tahunan.
- FT-301: kegiatan dan variasi daerah diperjelas untuk memisahkan 拈达则三日节祭 pada bulan ketiga lunar dari periode 封山 yang lebih panjang hingga sekitar tanggal 15 bulan kedelapan lunar; larangan yang disebut dibatasi pada penebangan pohon besar dan perburuan sesuai catatan rekaman.
- Koreksi hanya menyelaraskan kegiatan/variasi dengan hasil review rekaman dan batas yang sudah tercantum; bukan verifikasi menyeluruh semua klaim sejarah atau etnografi.



### Koreksi terarah — 2026-12-21 (FT-337–344)
- FT-337: kegiatan dibedakan antara festival utama yang hanya berlangsung pada tahun 甲子 dan祭祀 biasa pada tahun-tahun lain; legenda Xu Fu tetap dipisahkan dari fakta sejarah.
- FT-338: ditegaskan sebagai tradisi hubungan ritual lintas komunitas Shipu–Fugang yang terkait dengan sebagian kegiatan 中国开渔节, bukan festival mandiri; kegiatan dan variasi dibatasi pada hubungan 省亲/迎亲 lintas selat.
- FT-339: kegiatan diselaraskan ke urutan 诞辰祭典 di 白礁慈济宫 pada 三月十五; praktik Qingjiao dan komunitas lain tidak dicampur sebagai satu rangkaian yang sama.
- FT-340: kegiatan difokuskan pada perayaan 三月二十 di 回山王母宫, Jingchuan, termasuk kehadiran peziarah lintas provinsi; doa/permohonan dijelaskan sebagai keyakinan peserta.
- FT-343: status kurasi diperjelas sebagai unsur pertunjukan/ritual penyerta perayaan lokal sekitar 重阳节 atau hari kelahiran Hu Gong, bukan festival mandiri.
- FT-344: cakupan FT dibatasi pada penggunaan 会鼓 sebagai unsur 春节; penggunaan pada pernikahan, kelahiran, panen dan pindah rumah dicatat sebagai konteks lebih luas, bukan festival yang dikurasi.
- FT-335 ditinjau ulang dan tidak diubah karena makna, kegiatan, lokasi, dan pengelolaan bergilir desa sudah selaras dengan uraian resmi ICH.
- Perubahan merupakan penyelarasan editorial berdasarkan rekaman dan sumber resmi yang ditinjau; bukan verifikasi menyeluruh semua klaim sejarah/etnografi.

## 2026-12-21 — Normalisasi anomali skema FT-413
- Dihapus field typo `conto例` yang kosong dari rekaman FT-413; field baku `contoh` tetap utuh.
- Pemeriksaan kelompok FT-348–350 dan FT-371–412: tidak dilakukan perubahan karena batas cakupan, kegiatan, dan variasi lokal yang relevan sudah tercermin dalam rekaman kandidat; menghindari perubahan kosmetik tanpa dasar.
- Perubahan hanya pada satu field kosong yang salah nama. Tidak mengubah batch historis, manifest, prompt resmi, master registry, atau branch `main`.

## 2026-12-21 — Review sumber terarah FT-001–005
- FT-001: dipertahankan; klaim 年兽 tidak diperlakukan sebagai asal-usul historis yang terbukti, dan variasi makanan regional sudah dibatasi.
- FT-002: dipertahankan; dibedakan status 清明 sebagai 节气 dan festival, serta legenda Jie Zitui terutama dalam hubungan dengan 寒食.
- FT-003: dipertahankan; sumber ICH mengonfirmasi tanggal lunar dan banyak lapisan/teori asal-usul, sehingga Qu Yuan tidak dijadikan satu-satunya asal.
- FT-004: dipertahankan; asal-usul bertahap dan contoh makanan regional tidak digeneralisasi.
- FT-005: dipertahankan; tradisi 乞巧/pemujaan bintang dipisahkan dari citra romantis modern.
- Manifest diperbarui untuk lima ID menjadi `MASUK_KANDIDAT_SETELAH_REVIEW`; tidak ada perubahan isi rekaman JSON karena tidak ditemukan kebutuhan koreksi yang cukup kuat.
- Batas: pemeriksaan terarah terhadap klaim utama, bukan verifikasi menyeluruh seluruh detail sejarah atau seluruh referensi.


- Review terarah FT-006–FT-010 pada kandidat FT: FT-006 元宵节, FT-007 重阳节, FT-009 冬至, dan FT-010 中元节 dipertahankan tanpa patch substantif. FT-008 腊八节 diperbaiki pada ketepatan wilayah: 腊八豆腐 dibatasi ke 黟县, Anhui, dan 腊八面 dicatat untuk 澄城, Shaanxi. Manifest diperbarui. Review ini tidak berarti seluruh klaim sejarah dan variasi sudah diverifikasi menyeluruh.

- Review terarah FT-011–FT-015 pada kandidat FT selesai. FT-011 泼水节, FT-013 那达慕, dan FT-014 三月三 dipertahankan tanpa patch substansi. FT-012 火把节 diperjelas: tanggal 24–26 bulan keenam lunar merujuk pada praktik Chuxiong, Yunnan, dan tidak digeneralisasi ke semua komunitas Yi. FT-015 雪顿节 diperjelas: kalender Tibet 七月初一 dikonversi secara berbeda setiap tahun dan rentang Masehi ditulis sekitar Juli–Agustus. Manifest diperbarui. Review ini bersifat terarah, bukan verifikasi menyeluruh seluruh klaim.

## 2026-12-21 — Review sumber FT-016–FT-020

Melakukan pemeriksaan terarah terhadap rekaman asli `FT/batch_04_hasil.json`, kandidat, dan sumber resmi untuk FT-016–FT-020. FT-016 三月街: sumber NEAC mendukung awal 三月十五, pasar dan kegiatan budaya/olahraga; masa pasar tradisional sekitar 7–10 hari ditambahkan. FT-017 目瑙纵歌节: sumber ICH nasional mendukung festival Jingpo di Dehong, tarian massal dan tanggal 正月十五–十六; tidak ada patch substantif. FT-018 盘王节: NEAC mendukung penetapan tanggal bersama 十月十六 sejak 1984 serta variasi lokal; tidak ada patch substantif. FT-019 望果节: ICH nasional mendukung festival agraris komunal, pelaksanaan 1–3 hari, dan waktu yang ditentukan warga desa menurut kematangan tanaman; uraian kandidat diperjelas. FT-020 阿露窝罗节: sumber resmi mengonfirmasi penyatuan 窝罗节 Lianghe dan 阿露节 Husa pada 1993 serta tanggal tradisional sekitar 20–21 Maret; catatan membedakan tanggal tradisional dari penjadwalan acara publik tahunan yang dapat bergeser.

Perubahan hanya pada kandidat FT-016, FT-019, FT-020 dan status review manifest FT-016–FT-020. Jumlah kandidat tetap 420. Pemeriksaan ini terarah dan bukan verifikasi menyeluruh seluruh klaim sejarah/etnografi.


## 2026-12-21 — Review sumber FT-021–FT-025

Pemeriksaan terarah terhadap rekaman asli `FT/batch_05_hasil.json`, kandidat, dan sumber resmi. FT-021 姊妹节: ICH nasional mengonfirmasi lokasi Taijiang/Laotun/Shidong, tanggal lunar 3/15–17, 姊妹饭,歌舞,服饰,游方 dan pertukaran tanda kasih; tidak perlu patch. FT-022 水族端节: ICH nasional mengonfirmasi akhir/awal tahun 水历 saat padi matang, lunar 8–10, penentuan menurut 亥日, tujuh giliran masa kini dan rentang sekitar 50 hari; kandidat diperjelas. FT-023 侗年: pemerintah Huaihua mengonfirmasi kesepakatan tanggal bersama lunar 11/1 pada 1984, sementara 过冬 lokal bergilir menurut marga/desa dan dapat berlangsung lunar 10/26–11/8; kandidat diperjelas. FT-024 羌年: ICH nasional mengonfirmasi lunar 10/1, durasi 3–5 hari, dan menyatakan asal-usul tidak dapat dipastikan; uraian diperjelas agar narasi pra-Qin tidak diperlakukan sebagai fakta. FT-025 查白歌节: ICH nasional mengonfirmasi tanggal utama lunar 6/21 di Desa Chabai dan legenda lokal. Pengucapan 查 adalah zhā, sehingga pinyin judul dan 查郎 dikoreksi; sumber budaya lain menyebut rangkaian hingga lunar 6/23, sehingga durasi dibatasi sebagai variasi sumber.

Perubahan kandidat pada FT-022, FT-023, FT-024, FT-025; FT-021 tidak diubah. Manifest mencatat kelima ID sebagai telah direview. Pemeriksaan ini terarah, bukan verifikasi menyeluruh seluruh klaim.


## 2026-12-21 — Review sumber FT-026–FT-030

Pemeriksaan terarah terhadap rekaman asli `FT/batch_06_hasil.json`, kandidat, dan sumber resmi/kelembagaan. FT-026 刀杆节: NEAC dan pemerintah Diantan sama-sama mendokumentasikan tradisi Lisu, tetapi pencatatan tanggal berbeda (NEAC 二月十七; Diantan 二月初七至初八); kandidat diperjelas agar 二月初八 hanya menjadi rujukan lokal Diantan. FT-027 舍巴节: sumber resmi Hunan mendukung ritual leluhur Tujia, jadwal umumnya 戊日 kelima setelah 立春, prosesi, dan 摆手舞; variasi lokal dipertahankan tanpa patch substantif. FT-028 牛王节: sumber pusat bahasa universitas dan China Civilization mendukung tanggal 十月初一 serta praktik penghormatan sapi; cakupan kegiatan dipersempit pada komunitas Gelao yang terdokumentasi di Renhuai/Zunyi. FT-029 开斋节: sumber urusan etnis dan gazetteer mendukung praktik komunitas Hui di Tiongkok; tanggal mengikuti 1 Syawal kalender Hijriah, bukan kalender lunar Tiongkok; tidak perlu patch. FT-030 卡雀哇节: ICH nasional dan Kementerian Kebudayaan mengonfirmasi tanggal resmi 10 Januari sejak 1991, durasi 3–9 hari, dan perayaan antardesa bergiliran di Lembah Dulong; keterangan durasi kandidat dikoreksi dari 2–5 menjadi 3–9 hari.

Perubahan kandidat hanya pada FT-026, FT-028, dan FT-030; FT-027 dan FT-029 tidak memerlukan patch. Manifest mencatat kelima ID selesai direview. Pemeriksaan ini terarah, bukan verifikasi menyeluruh seluruh klaim sejarah/etnografi.


## 2026-12-21 — Review sumber FT-031–FT-035

Pemeriksaan terarah terhadap batch asli `FT/batch_07_hasil.json`, kandidat, dan sumber kelembagaan. FT-031 三朵节: NEAC mendukung 二月初八 sebagai festival utama Naxi di Lijiang; hari penghormatan Sanduo lain dibedakan, tanpa patch. FT-032 矻扎扎节: sumber ICH nasional dan pemerintah Yuanyang/Yuanjiang mendukung festival agraris Hani; durasi tiga hari di Yuanyang dan jadwal lokal Nuobi Yuanjiang (hari 申 pertama bulan kelima, 3–5 hari) ditambahkan untuk membatasi generalisasi. FT-033 佤族新米节: NEAC, Kementerian Pertanian, dan kalender ICH mencatat jadwal berbeda untuk Pu'er (8/13–15), Cangyuan (8/14), serta tradisi desa yang mengikuti kematangan padi; catatan dan variasi diperjelas. FT-034 葫芦节: sumber kelembagaan mengonfirmasi 阿朋阿龙尼 ditetapkan di Lancang pada 1992 dan jadwal resmi berubah menjadi 8–10 April pada 2006; kandidat diperjelas sebagai festival resmi Lancang, bukan kalender universal Lahu. FT-035 大十五节: NEAC dan pusat bahasa universitas mengonfirmasi lokasi Ninglang serta urutan malam lunar 腊月十四 hingga tanggal 15; tidak perlu patch.

Perubahan kandidat hanya pada FT-032, FT-033, FT-034; FT-031 dan FT-035 tidak memerlukan patch. Lima ID telah dicatat selesai direview di manifest. Pemeriksaan ini terarah, bukan verifikasi menyeluruh seluruh klaim sejarah/etnografi.


## 2026-12-21 — Review sumber FT-036–FT-040

Pemeriksaan terarah terhadap batch asli `FT/batch_08_hasil.json`, kandidat, dan sumber ICH/pemerintah. FT-036 怒族仙女节: sumber nasional dan NEAC mengonfirmasi perayaan komunitas Nu di 丙中洛乡, dimulai lunar 三月十五 selama tiga hari; tidak perlu patch. FT-037 特懋克节: ICH nasional dan ICH Yunnan mengonfirmasi struktur festival Jino serta perbedaan waktu tradisional antardesa dan jadwal modern 6–8 Februari; tidak perlu patch. FT-038 仫佬族依饭节: sumber pemerintah Guangxi dan ICH nasional berbeda dalam menyebut siklus (umumnya tiga tahunan versus tiga kali dalam sepuluh tahun); kandidat diperjelas untuk mencatat perbedaan dan menghindari generalisasi. FT-039 瑶族祝著节: tanggal lunar 五月二十九 dan cakupan komunitas Yao di kawasan Hongshui dikonfirmasi; tidak perlu patch. FT-040 毛南族分龙节: kalender 下南 (辰日 pertama setelah 夏至) dan 上南/中南 (亥日 lima hari sebelumnya) dikonfirmasi; tidak perlu patch.

Perubahan kandidat hanya pada FT-038. Lima ID ditandai selesai direview di manifest. Review terarah, bukan verifikasi menyeluruh seluruh klaim sejarah/etnografi.


## 2026-12-21 — Review sumber FT-041–FT-045

Pemeriksaan terarah terhadap batch asli `FT/batch_09_hasil.json`, kandidat, dan sumber ICH/pemerintah/kelembagaan. FT-041 吃新节: tanggal Anshun/Pingba/Puding (hari 辰 atau 戌 bulan ketujuh) dibedakan dari Longlin (bulan kedelapan tanggal lima belas); kandidat diperjelas. FT-042 古伦木沓节: sumber ICH menyebut musim semi, sedangkan NEAC/pemerintah Heilongjiang menyebut awal Juni untuk perayaan kontemporer; kandidat diperjelas agar kedua konteks tidak disatukan. FT-043 颁金节: maklumat 1635 terjadi pada lunar 十月十三; penetapan 3 Desember sebagai peringatan modern dilakukan pada 1989. Asal-usul kandidat dikoreksi agar kronologi tepat. FT-044 瑟宾节: ICH mendukung pemilihan hari pada pertengahan–akhir bulan lunar kelima dan kegiatan komunal di Nehe; tidak perlu patch. FT-045 乌日贡节: tanggal festival sekitar lunar 五月十五 dibedakan dari大会 modern empat tahunan sejak 1997; tidak perlu patch.

Perubahan kandidat pada FT-041, FT-042, dan koreksi kronologi FT-043. Lima ID ditandai selesai direview di manifest. Review terarah, bukan verifikasi menyeluruh seluruh klaim sejarah/etnografi.


## 2026-12-21 — Review sumber FT-046–FT-050

Pemeriksaan terarah terhadap batch asli `FT/batch_10_hasil.json`, kandidat, dan sumber ICH/pemerintah/kelembagaan. FT-046 京族哈节: ICH nasional mengonfirmasi festival komunal dan tanggal berbeda menurut desa (六月初十、八月初十 atau 正月十五). FT-047 俄罗斯族巴斯克节: ICH nasional mengonfirmasi Paskah Ortodoks komunitas Ergun, umumnya akhir April–awal Mei dengan rangkaian sekitar satu minggu; kandidat diperjelas pada durasi. FT-048 土族纳顿节: ICH nasional mengonfirmasi rangkaian 63 hari dari 七月十二 sampai 九月十五, bergiliran di lebih dari 70 desa San Chuan. FT-049 达斡尔族库木勒节: pemerintah Heilongjiang mengonfirmasi 柳蒿芽 sebagai unsur utama dan jadwal satu hari Minggu akhir Mei/awal Juni. FT-050 裕固族东迁节: Kementerian Kebudayaan dan Pariwisata serta pemerintah Gansu mengonfirmasi pemulihan 2017 dan penyelenggaraan minggu kedua Juni di Minghua, Sunan.

Perubahan kandidat hanya pada FT-047 untuk menambahkan durasi sekitar satu minggu. Kelima ID ditandai selesai direview pada manifest. Pemeriksaan bersifat terarah, bukan verifikasi menyeluruh seluruh klaim sejarah/etnografi.


## 2026-12-21 — Review sumber FT-051–FT-055

Pemeriksaan terarah terhadap batch asli `FT/batch_11_hasil.json`, kandidat, dan sumber ICH nasional/proyek perluasan. FT-051 壮族侬峒节: perayaan komunal berbasis 峒, terutama musim semi dan gugur, paling umum lunar Januari–April; tanggal berbeda antarkomunitas. FT-052 秀山苗族羊马节: terbatas pada komunitas Miao setempat di Xiushan; 报菜节 lunar 四月二十六, lalu 羊马节 pada hari 午 atau 未 berikutnya; legenda diperlakukan sebagai tradisi lisan. FT-053 德昂族浇花节: mulai hari ketujuh setelah Qingming, berlangsung tiga hari dengan ritual air/bunga dan kegiatan komunal. FT-054 塔塔尔族撒班节: sumber ICH nasional dan sumber perluasan Qitai memberi penjelasan asal-usul istilah 撒班 yang berbeda; kandidat diperjelas agar perbedaan sumber dinyatakan, tidak dipaksakan menjadi satu etimologi. FT-055 江孜达玛节: khusus Gyantse, 藏历四月十日至二十八日, dengan kegiatan ritual, olahraga, seni dan perdagangan.

Hanya FT-054 menerima koreksi. Kelima ID ditandai selesai direview di manifest. Pemeriksaan bersifat terarah, bukan verifikasi menyeluruh seluruh klaim sejarah/etnografi.


## 2026-12-21 — Review sumber FT-056–FT-060

FT-056 侗族萨玛节: ICH nasional mengonfirmasi lokasi Rongjiang, Liping, Congjiang; waktu umumnya lunar bulan 1–2 namun dapat digeser, dan partisipasi berbeda antardesa (Sanbao didominasi perempuan menikah). Kandidat sudah mencerminkan variasi. FT-057 苗族鼓藏节: pemeriksaan status patch terdahulu; siklus 13 tahun/≥7 hari tetap dibatasi pada komunitas Dongliujiang, duplikasi batas cakupan di makna/catatan dihapus. FT-058 畲族三月三: ICH nasional menetapkan proyek Jingning, Zhejiang, tanggal 三月初三, leluhur, 乌饭, nyanyian dan olahraga; rincian kegiatan Fujian yang tidak didukung sumber proyek dihapus. FT-059 白族绕三灵: ICH nasional mengonfirmasi tanggal 四月二十三至二十五 dan rute Dali dari 城隍庙 melalui 崇圣寺、朝阳村、庆洞村 hingga 马久邑村; cakupan kegiatan dipersempit ke rute terdokumentasi. FT-060 傈僳族阔时节: ICH nasional/NEAC mengonfirmasi rentang tradisional lunar 12/5 hingga tahun berikutnya 1/10, penanda hari 属龙 atau bunga sakura, dan kegiatan ritual bertahap; dibedakan dari tanggal publik Nujiang 20–22 Desember.

Kelima ID ditandai selesai direview. Pemeriksaan terarah, bukan verifikasi menyeluruh seluruh klaim sejarah/etnografi.


## 2026-12-21 — Review sumber FT-061–FT-065

FT-061 锡伯族西迁节: ICH nasional mengonfirmasi keberangkatan lebih dari 4.000 prajurit Xibe beserta keluarga dari Shengjing ke Ili pada lunar 四月十八 tahun 1764, serta jamuan, panahan, nyanyian, tarian dan 西迁之歌; kandidat sesuai. FT-062 苗族四月八姑娘节: proyek ICH Suining mengonfirmasi lunar 四月初八, kepulangan anak perempuan menikah, 祭女祖, 祭狗祭牛, 黑饭, 糍粑, nyanyian dan tarian; rincian kegiatan diperjelas. FT-063 苗族独木龙舟节: ICH mengonfirmasi lunar 五月二十四至二十七, lomba tiga hari di Shidong dan badan perahu dari tiga batang pohon besar; deskripsi dibuat eksplisit. FT-064 苗族花山节: ICH mengonfirmasi Pingbian lunar 正月初三至初七, tiang bunga disiapkan lunar 腊月十六至二十八 dan menghadap timur, empat tahap 立杆/祭杆/闹杆/收杆; kegiatan dirinci. FT-065 苗族跳花节: ICH mengonfirmasi Wayaocun lunar 正月初七至初九, persiapan mulai hari keenam, dan pada penutupan pasangan lama menikah tanpa anak membawa花树 untuk dipuja; rincian kegiatan diperbaiki.

Kelima ID ditandai selesai direview. Pemeriksaan terarah, bukan verifikasi menyeluruh seluruh klaim sejarah/etnografi.


## 2026-12-21 — Review sumber FT-066–FT-070

FT-066 彝族年: ICH nasional mengonfirmasi 库史, festival penghormatan leluhur dan perayaan masyarakat Yi; di Liangshan dipilih hari baik setelah panen, sekitar 20 November, tanpa tanggal tetap. Kandidat sesuai. FT-067 哈尼族十月年: sumber pemerintah Yuanyang mencatat dari 辰 pertama sampai 午; sumber pemerintah Yuanjiang mencatat dari 辰 pertama sampai 申, tradisional 5–6 hari dan kini di sejumlah tempat diseragamkan tiga hari. Catatan dan variasi diperjelas. FT-068 侗族花炮节: ICH nasional mengonfirmasi Fulu, Sanjiang sebagai perayaan representatif pada 三月初三 dengan抢花炮, regu antardesa, pasar dan pertunjukan; deskripsi diperinci. FT-069 鄂温克族米阔鲁节: pusat sumber bahasa etnis dan sumber pemerintah mengonfirmasi perayaan Ewenki Morgele pada Mei, terkait pertambahan ternak dan kegiatan peternakan; kandidat sesuai. FT-070 水族卯节: sumber etnografi nasional dan kalender ICH mengonfirmasi kalender Shui, hari 卯, dan beberapa giliran; entri diperjelas menjadi empat giliran beserta lokasi yang terdokumentasi.

Kelima ID ditandai selesai direview. Pemeriksaan terarah, bukan verifikasi menyeluruh seluruh klaim sejarah/etnografi.

## 2026-12-21 — Review sumber FT-071–FT-075

FT-071 恩施土家女儿会: ICH nasional dan penelitian mendukung akar tradisi赶场、相亲、对歌 serta tanggal tradisional lunar 七月十二; kandidat diperjelas pada tanggal dan membedakan praktik lokal dari festival modern. FT-072 祭敖包: review terdahulu direkonsiliasi; cakupan dan variasi waktu Xilingol tetap, tanpa patch baru. FT-073 沃其贝节: ICH nasional menyebut lunar 六月初八, sementara laman pemerintah Tacheng lama menyebut 8 Juni Masehi; konflik dicatat dan tanggal tidak diseragamkan. FT-074 老爷山花儿会: ICH nasional mendukung lunar 六月初六 dan sifatnya sebagai pertemuan nyanyian lintas etnis; tidak perlu patch. FT-075 莲花山花儿会: rentang utama lunar 六月初一至初六 dikonfirmasi; perbedaan penyebutan empat hari empat malam, enam hari, dan rangkaian di beberapa lokasi diperjelas.

Perubahan kandidat hanya pada FT-071 dan FT-075. FT-072–074 tidak menerima perubahan JSON baru. Kelima ID ditandai selesai direview di manifest. Pemeriksaan terarah, bukan verifikasi menyeluruh seluruh klaim sejarah/etnografi.

## 2026-12-21 — Review sumber FT-076–FT-080

Review sumber FT-076–FT-080 — 2026-12-21

FT-076 禾丰布依族六月六歌节: pemerintah Kaiyang mengonfirmasi tanggal lunar 六月初六 dan kegiatan祭神祭祖 serta doa agar tanaman terhindar dari kekeringan/banjir; contoh kalimat yang menyebut 'merayakan panen' diperbaiki menjadi doa agar panen melimpah. FT-077 苗族赶秋节: ICH nasional dan pemerintah Hunan mengonfirmasi perayaan pada 立秋, dengan 祭祖、迎宾、八人秋、苗鼓、山歌 dan kegiatan budaya; cakupan Xiangxi tetap dibatasi. FT-078 壮族蚂虫另节: ICH nasional mengonfirmasi tradisi katak di aliran Hongshui dan rangkaian ritual 正月初一–二月初二; karakter khusus 虫另 dibaca guǎi, sehingga pinyin yang salah dikoreksi dari mǎ chóng lìng menjadi mǎ guǎi pada judul dan kata kunci. FT-079 宾阳炮龙节: ICH nasional dan sumber pemerintah mengonfirmasi hari utama 正月十一 serta struktur游彩架、灯酒会、舞炮龙; kisah Di Qing dipertahankan sebagai legenda, bukan fakta sejarah. FT-080 渔民开洋谢洋节: ICH nasional mengonfirmasi dua bagian tradisi dan persebaran multi-lokasi; jadwal Xiangshan (开洋 三月十五–二十三; 谢洋 六月二十–二十三) dibedakan dari Daishan dan tradisi 谷雨 di Shandong. Nama lokasi 院夼村 diperbaiki, dan duplikasi batas cakupan dibersihkan.

Perubahan kandidat diterapkan pada FT-076, FT-078, dan FT-080. FT-077 dan FT-079 tidak memerlukan patch baru. Kelima ID ditandai selesai direview pada manifest. Pemeriksaan terarah, bukan verifikasi menyeluruh seluruh klaim sejarah/etnografi.

## 2026-12-21 — Review sumber FT-081–FT-085

### Review sumber FT-081–FT-085 — 2026-12-21

FT-081 羌族瓦尔俄足节: ICH nasional dan pemerintah Maoxian mengonfirmasi tradisi Qiang di Xihu寨 dan Hexi村, Qugu, Maoxian, dengan tanggal inti lunar 五月初五. Perempuan menjadi tokoh utama; paman dari pihak ibu memimpin tahapan ritual dan laki-laki membantu jamuan. Kandidat telah mencakup batas ini dengan tepat. FT-082 壮族霜降节: ICH nasional mengonfirmasi pelaksanaan dalam sembilan hari setelah istilah matahari 霜降, terutama di Tiandeng, Daxin, Debao, Jingxi, dan Napo; isi panen padi, penghormatan Wa Shi, pasar dan pertunjukan didukung sumber. FT-083 仫佬族走坡节: pemerintah Guangxi mengonfirmasi penetapan tanggal lunar 八月十五 sejak 1983 di Luocheng; sebelumnya kegiatan berlangsung pada bulan pertama dan kedelapan. Pusat sumber bahasa mencatat variasi di Guizhou; batas kandidat sudah sesuai. FT-084 土家年: ICH nasional dan pemerintah Hunan mengonfirmasi perayaan sehari sebelum Tahun Baru Han, yaitu 腊月廿九 pada bulan besar atau 廿八 pada bulan kecil; kegiatan 摆手 berbeda antardesa. Legenda keberangkatan perang tidak diperlakukan sebagai fakta sejarah. Keempat kandidat ini tidak memerlukan perubahan JSON.

FT-085 仡佬族吃虫节: pemeriksaan tambahan menemukan atribusi yang lebih kompleks daripada kesimpulan lama. 中国民族文化资源库 mengaitkan 吃虫节 dengan Gelao pada lunar 六月初二; Minzu University Language Resources Center mengaitkan 驱虫保苗节/吃虫节, juga pada 六月初二 dan dengan 甲娘/吃虫庙, dengan Mulao; Southwest University mencatat 捉虫节 dalam daftar Gelao tetapi tidak menjelaskan kesamaan identitas tradisi. Karena lokasi dan relasi kedua bentuk belum dibuktikan secara memadai, FT-085 tetap di luar kandidat dan statusnya diubah menjadi DITAHAN_BUKTI_TAMBAHAN untuk klarifikasi, bukan dikeluarkan final. Kesimpulan lama bahwa atribusi Gelao pasti salah ditarik kembali.

FT-081–084 ditandai selesai direview dan dipertahankan tanpa patch JSON. FT-085 direview tetapi ditahan di luar kandidat. Pemeriksaan bersifat terarah, bukan verifikasi menyeluruh seluruh klaim sejarah/etnografi.

## 2026-12-21 — Review sumber FT-086–FT-090

### Review sumber FT-086–FT-090 — 2026-12-21

FT-086 塔吉克族引水节和播种节: review sebelumnya atas ICH nasional mengonfirmasi pertemuan seluruh desa untuk membuka air, pengumpulan benih, penaburan simbolis oleh tetua, dan gotong royong. Patch editorial sebelumnya sudah memisahkan unsur perayaan komunal dari pekerjaan pertanian rutin; tidak ada patch JSON tambahan. FT-087 热贡六月会: ICH nasional mengonfirmasi periode lunar 六月十七至二十五 dan penyelenggaraan di lebih dari 50 desa Tongren. Sumber juga menyebut peserta resmi ritual adalah laki-laki dan perempuan muda yang belum menikah, sedangkan warga lain menjadi penonton; batas ini ditambahkan ke catatan dan variasi. FT-088 瑶族耍歌堂: ICH nasional mengonfirmasi tanggal 十月十六 serta dua bentuk yang berbeda: 大歌堂 tiga hari setiap tiga atau lima tahun, 小歌堂 satu hari setiap dua atau tiga tahun; perbedaan ini ditambahkan ke catatan dan variasi. FT-089 苗族系列坡会群: ICH nasional mengonfirmasi rangkaian pertemuan desa Rongshui dari 正月初三至十七, dengan坡会 bergiliran; kandidat sudah akurat dan tidak diubah. FT-090 黎族三月三节: ICH nasional mengonfirmasi tanggal 三月初三 dan kegiatan penghormatan leluhur, nyanyian, tarian serta pertemuan. Sumber yang menguraikan persebaran menyebut 昌江黎族自治县 dan 东方市 sebagai wilayah paling menonjol, sementara proyek ICH tercatat diajukan/dilindungi melalui Wuzhishan. Kandidat diperjelas untuk membedakan pusat tradisi terdokumentasi dari lokasi proyek/panggung modern.

Perubahan JSON kandidat diterapkan pada FT-087, FT-088, dan FT-090. FT-086 hanya direkonsiliasi dengan patch sebelumnya; FT-089 tidak memerlukan perubahan. Kelima ID ditandai selesai direview. Pemeriksaan bersifat terarah, bukan verifikasi menyeluruh seluruh klaim sejarah/etnografi.


### Review sumber FT-091–FT-095 — 2026-12-21

FT-091 诺茹孜节: ICH nasional mengonfirmasi awal tahun pada 21/22 Maret saat ekuinoks, tata cara tradisional sekitar dua minggu, hidangan tujuh bahan, kunjungan antarkampung, doa 巴塔, dan kegiatan komunitas. Kandidat diperjelas tentang durasi tradisional. FT-092 祭寨神林: rekonsiliasi review terdahulu; tetap sebagai komponen 昂玛突节, bukan festival mandiri, dengan variasi desa dan praktik Habo dibatasi. FT-093 仡佬毛龙节: keputusan register KELUARKAN dikoreksi setelah pemeriksaan ICH nasional dan sumber pemerintah Tongren. ICH mencatat proyek ini sebagai tradisi 民俗 Gelao Shiqian yang aktif pada 元宵节; pemerintah Tongren juga mendokumentasikan acara publik kabupaten tahunan 正月十一 dengan parade kelompok dari berbagai desa. Entri dikembalikan ke kandidat sebagai festival lokal Shiqian, dengan tanggal praktik desa dibedakan dari acara kabupaten modern. FT-094 侗族月也: ICH nasional mengonfirmasi kunjungan kolektif antardesa Dong, umumnya pada bulan lunar pertama dan kedelapan, durasi tiga sampai lima hari; tidak perlu patch. FT-095 成吉思汗祭典: ICH nasional mengonfirmasi ritual mausoleum harian dan lebih dari 60 upacara khusus setahun; tetap di luar FT karena bukan satu festival komunal tahunan. Perubahan JSON kandidat: FT-091 diperjelas tentang durasi tradisional dua minggu; FT-093 dikembalikan sebagai kandidat dengan batas cakupan dan pemisahan jadwal desa/kabupaten. FT-092/094 tidak memerlukan patch tambahan; FT-095 tetap di luar kandidat. Pemeriksaan bersifat terarah, bukan verifikasi menyeluruh seluruh klaim sejarah/etnografi.


## 2026-12-21 — Review sumber FT-096–100
- FT-096 普米族转山会: dipertahankan. Kalender adat ICH nasional mengonfirmasi tanggal 15 bulan ketujuh lunar dan membedakan praktik Lanping (doa/ziarah leluhur di rumah) dari perayaan Ninglang di Gunung Shizi untuk menghormati Gamu, disertai kegiatan sosial dan olahraga. Kandidat telah membedakan variasi wilayah; tidak perlu patch.
- FT-097 羌族夬儒节: dipertahankan dengan cakupan lokal Puxi, Li County. Pemerintah Li County dan Prefektur Aba mengonfirmasi tanggal 2 bulan kedua lunar, ritual kolektif dan partisipasi beberapa desa, serta kegiatan budaya/komunal. Kandidat sudah membatasi cakupan; tidak perlu patch.
- FT-098 藏族雅敦节: dipertahankan. Pemerintah Ruoergai mendukungnya sebagai perayaan musim panas komunal; waktu agraris dan pastoral mengikuti bulan kelima dan pertengahan bulan keenam kalender Tibet, dengan durasi sekitar 5–7 hari. Kandidat sudah membedakan kalender Tibet dari kalender lunar Tiongkok; tidak perlu patch.
- FT-099 藏族桑祭插箭节: status review bersyarat terdahulu dipertahankan; tidak dilakukan audit ulang. Pembatasan partisipasi perempuan pada ritual inti tetap harus tercermin dalam uraian.
- FT-100 毛南族肥套: tetap di luar FT setelah review. China ICH mendefinisikannya sebagai sebutan umum kegiatan membayar nazar dan ritual Maonan yang memadukan seni Nuo, bukan satu festival mandiri dengan struktur perayaan komunal yang jelas. Arsip historis tidak dihapus.
- Manifest diperbarui untuk FT-096, FT-097, FT-098, dan FT-100. FT-099 tidak diubah.
- Pemeriksaan ini bersifat terarah terhadap rekaman sumber dan rujukan resmi, bukan verifikasi menyeluruh semua klaim historis.


## 2026-12-21 — Review sumber FT-101–105
- FT-101 佤族木鼓节: dipertahankan dan diperjelas. Kalender ICH menyebut 格瑞月 sekitar Desember; sumber lokal Kabupaten Mojiang menyebut 拉木鼓节 pada 瑞月 sekitar pertengahan Desember, berlangsung 3–5 hari. Rangkaian lokal meliputi pemulangan genderang ke desa, ritual 剽牛, nyanyian 司岗里, tarian dan jamuan. Perbedaan istilah bulan dicatat, dan contoh Mojiang tidak digeneralisasi ke seluruh Wa.
- FT-102 珞巴族旭独龙节: dipertahankan. Kalender ICH membedakan perayaan Luoyu barat pada bulan kedua kalender Tibet dari 洞更谷乳木 di Ximeng timur pada tanggal 15 bulan kedua belas kalender Tibet. Kandidat sudah membedakan keduanya.
- FT-103 畲族会亲节: dipertahankan. Kalender ICH dan Museum Adat Rakyat Fujian mendukung pertemuan kerabat komunitas She di Zhejiang selatan/Fujian timur pada tanggal 2 bulan kedua lunar. Bentuk kegiatan dapat berbeda antardesa.
- FT-104 阿昌族会街节: dipertahankan. Kalender ICH mencatat perayaan pasar Dehong selama lima hari mulai tanggal 10 bulan kesembilan lunar, termasuk pertukaran barang, interaksi sosial, serta hiburan 青龙 dan 白象.
- FT-105 拉祜族扩塔节: dipertahankan dan diberi klarifikasi. Kalender ICH mencatat 大年 pada 正月初一 dan 小年 pada 正月十五; sumber Southwest University mencatat jadwal lokal berbeda menurut kalender Lahu. Uraian kini menegaskan variasi dan tidak menyatakan satu jadwal universal.
- Kandidat JSON bagian 02 diperbarui pada FT-101 dan FT-105; manifest review FT-101–105 dicatat. Pemeriksaan ini terarah dan tidak mengklaim verifikasi menyeluruh semua klaim sejarah.


## 2026-12-21 — Review sumber FT-106–110
- FT-106 藏族沐浴节: dipertahankan dan diperjelas. ICH nasional mencatat 藏历七月初六至十二, sementara Pemerintah Zogong mengaitkan masa mandi sekitar satu minggu dengan kemunculan启明星 pada awal bulan ketujuh kalender Tibet. Kedua keterangan dicatat tanpa mengubahnya menjadi tanggal lunar Tiongkok.
- FT-107 侗族扶罗尝新节: dipertahankan. Pemerintah Xinhuang mengonfirmasi tradisi Fuluo pada hari Mao pertama bulan keenam lunar, dengan祭神农, hasil panen baru, pertemuan antardesa, perlombaan dan jamuan. Cakupan lokal telah dinyatakan jelas.
- FT-108 瑶族敬鸟节: dipertahankan dan diperjelas berdasarkan sumber Pemerintah Yongzhou: persembahan makanan kepada burung/dewa burung, pantangan tidak menyakiti burung, serta喂鸟、比鸟、歌鸟. Sumber lokal mencatat variasi赶鸟会; uraian dibatasi pada komunitas yang terdokumentasi.
- FT-109 瑶乡老鼠年: tetap ditahan. Review terdahulu belum menemukan bukti struktur perayaan komunal yang memadai; praktik keluarga dan penghormatan leluhur saja belum cukup untuk melepas status tahan.
- FT-110 藏族央勒节: dipertahankan dan diperjelas. Pemerintah Zogong membedakan masa pembacaan kitab biara (pertengahan bulan kelima hingga akhir bulan keenam kalender Tibet) dari kegiatan setelah para biksu turun ke desa pada tanggal satu bulan ketujuh, yang berkembang menjadi perayaan rakyat dengan pertunjukan, pertemuan dan pasar.
- Kandidat JSON bagian 02 dan manifest diperbarui untuk FT-106, FT-107, FT-108, FT-110. FT-109 tetap ditahan. Pemeriksaan ini terarah, bukan verifikasi menyeluruh seluruh klaim historis.


## 2026-12-21 — Review FT-111–115
- FT-111 水族苏宁喜节: hasil review terdahulu direkonsiliasi; pembatasan pada komunitas Ban Kong/Jiyong di Sandu dan Huozhai di Dushan serta bentuk kunjungan antarrumah/kunjungan kelompok anak telah diterapkan dalam kandidat.
- FT-112 水族铜鼓节: ditinjau berdasarkan sumber pendidikan Universitas Normal Shaanxi dan sumber etnis. Dikonfirmasi sebagai pertemuan festival tahunan komunitas Shui Jichang dan Yanghe di Chenmengpo Yakouzhai pada hari Mao pertama setelah Qingming. Kandidat diperjelas; legenda asal-usul ditandai sebagai legenda.
- FT-113 水族洗澡节: tetap di luar FT sesuai review terdahulu; kegiatan mandi di sumber air panas belum menunjukkan struktur festival komunal yang cukup.
- FT-114 仡佬族祭山节: hasil review terdahulu direkonsiliasi; batas peserta ritual inti laki-laki serta pengecualian dan variasi wilayah tetap dinyatakan.
- FT-115 鄂温克族火神节: tetap ditahan. Review terdahulu hanya menemukan praktik persembahan api pada tingkat rumah tangga; bukti struktur festival komunal belum memadai. Tidak dilakukan pengulangan pencarian untuk menghindari audit berulang.
- Kandidat JSON bagian 02 dan manifest diperbarui untuk FT-112 serta rekonsiliasi status FT-111 dan FT-114. FT-113 dan FT-115 tidak berubah.
- Pemeriksaan ini merupakan pemeriksaan sumber terarah, bukan verifikasi menyeluruh semua klaim historis.


## Review sumber per ID — pembaruan 2026-12-21 (FT-116–120)
- FT-116 畲族招兵节: hasil review bersyarat terdahulu direkonsiliasi. Siklus sekitar tiga sampai lima tahun dan rangkaian tiga hari dibatasi pada komunitas She 凤凰山/粤东 yang terdokumentasi; kandidat telah memuat pembatasan ini.
- FT-117 仡佬族灯杆节: kalender ICH nasional mendukung dua tanggal, 正月初一 dan 正月十五, serta kegiatan memasang lentera pada tiang, berkumpul, dan permainan tradisional. Dipertahankan tanpa patch isi.
- FT-118 门巴族十二月新年: NEAC mendukung perayaan Mêdog mulai bulan kedua belas kalender Tibet selama sekitar 10–15 hari; kalender ICH membedakannya dari tahun baru Monpa Menyu. Kandidat sudah membedakan lokasi dan kalender; tidak perlu patch.
- FT-119 侗族斗牛节: sumber budaya mendukung tradisi pertandingan antardesa pada hari 亥 bulan kedua dan kedelapan di sejumlah wilayah Dong Guizhou. Dipertahankan sebagai dokumentasi tradisi, dengan catatan netral kesejahteraan hewan.
- FT-120 仡佬族拜树节: hasil review bersyarat terdahulu direkonsiliasi. 正月十四 merupakan penghormatan tingkat rumah tangga; 八月十五 merupakan pertemuan klan di 祖宗树. Kandidat membatasi cakupan FT pada bentuk komunal/klan dan tidak menggabungkan keduanya sebagai satu ritual seragam.
- Tidak ada perubahan pada JSON kandidat dalam tahap ini karena koreksi FT-116 dan FT-120 sudah tercermin dan FT-117–119 tidak memerlukan patch editorial. Manifest, README, LOG, dan STATUS diperbarui. Total kandidat aktif tetap 421.
- Pemeriksaan sumber bersifat terarah, bukan verifikasi menyeluruh seluruh klaim sejarah/etnografi.


## Review sumber per ID — pembaruan 2026-12-21 (FT-121–125)
- FT-121 佤族新火节: dipertahankan. NEAC mendokumentasikan kegiatan komunal pembaruan api, pengambilan api dari gunung keramat, dan pembagian api ke rumah tangga. Rentang waktu bulan kedua belas kalender lunar atau bulan pertama tahun berikutnya dipertahankan tanpa dipaksakan menjadi satu tanggal.
- FT-122 佤族播种节: dipertahankan. NEAC mendukung waktu sekitar农历三月十五, pemilihan hari tanam oleh tetua, persembahan kepada谷魂, dimulainya penanaman, serta pertemuan warga pada malam hari.
- FT-123 纳西族祭天节: tetap di luar FT sesuai hasil review sebelumnya. Bentuk yang ditinjau merupakan upacara Dongba/kelompok ritual desa, bukan satu festival publik yang dapat digeneralisasi; status di luar kandidat tidak berubah.
- FT-124 纳西族棒棒会: dipertahankan. NEAC dan Dinas Kebudayaan dan Pariwisata Yunnan mendukung tanggal 正月十五, pasar alat pertanian/bibit/bunga, serta perkembangan lokasi dan bentuk pasar. Asal-usul memiliki beberapa versi lokal sehingga tidak dinyatakan sebagai satu kronologi pasti.
- FT-125 彝族插花节: dipertahankan dengan cakupan dipersempit ke masyarakat Yi Tanhua, Dayao, pada农历二月初八. Sumber Pusat Perlindungan Warisan Budaya Takbenda Yunnan mendukung upacara dewa bunga, Bimo, pertemuan, musik dan tarian. Festival 马缨花节 di Bendantshan, Chuxiong, dibedakan sebagai penyelenggaraan lokal di lokasi lain.
- JSON kandidat diperbarui pada FT-124 dan FT-125. Manifest, README, LOG, dan STATUS diperbarui. FT-121 dan FT-122 tidak memerlukan patch isi; FT-123 tetap di luar kandidat. Total kandidat aktif tetap 421.
- Pemeriksaan bersifat terarah terhadap sumber dan cakupan, bukan verifikasi menyeluruh seluruh klaim sejarah/etnografi.


## Review sumber per ID — pembaruan 2026-12-21 (FT-126–130)
- FT-126 傣族关门节: dipertahankan. Sumber mendukung tanggal傣历九月十五日 dan dimulainya masa雨安居 sekitar tiga bulan. Hari pembuka dan keseluruhan masa observansi dibedakan; praktik sosial tidak digeneralisasi ke semua Dai.
- FT-127 傣族开门节: dipertahankan. Sumber China Civilization Network mendukung傣历十二月十五日 sebagai akhir masa雨安居. Sumber NEAC untuk komunitas Deang mencatat bentuk lokal出洼 dan durasi tiga hari; rincian kelompok tersebut tidak digeneralisasi ke Dai.
- FT-128 蒙古族珠拉格乃日（马奶节）: dipertahankan. Nama diperjelas sesuai nama ICH. Kalender dan kegiatan dibatasi pada dokumentasi Hanggin Banner, Ordos; klaim sejarah lebih dari 400 tahun diatribusikan kepada pewaris tradisi.
- FT-129 藏族甘丹安曲节: dipertahankan. China Tibetology Research Center mendukung藏历十月二十五日, penghormatan kepada Tsongkhapa, serta lampu mentega di rumah dan biara dalam tradisi Gelug.
- FT-130 藏族萨嘎达瓦节: dipertahankan. Pemerintah Kebudayaan dan Pariwisata Changdu mendokumentasikan kegiatan tanggal 1–15 bulan keempat kalender Tibet, dengan ziarah, doa, persembahan, dana, dan kegiatan sosial; hari ke-15 menjadi puncak di banyak komunitas.
- JSON kandidat diperbarui pada FT-128 untuk memakai nama proyek ICH yang lebih tepat dan membatasi klaim kronologi. Manifest, README, LOG, dan STATUS diperbarui. Total kandidat aktif tetap 421.
- Pemeriksaan bersifat terarah terhadap sumber dan cakupan, bukan verifikasi menyeluruh seluruh klaim sejarah/etnografi.


## Review sumber per ID — pembaruan 2026-12-21 (FT-131–135)
- FT-131 彝族赛装节: dipertahankan; ICH Yunnan dan pemerintah Yongren mendukung tradisi komunal di直苴村 pada正月十五 dengan peragaan busana, sulaman, nyanyian, tarian, olahraga, dan pertemuan antardesa. Kisah asal-usul dibatasi sebagai tradisi lokal.
- FT-132 彝族密枝节: status review lama direkonsiliasi. Festival publik desa Sani di Xianrendong dibedakan dari ritual inti di密枝林 yang memiliki pembatasan peserta. Tidak ada pengulangan audit isi; koreksi lama tetap berlaku.
- FT-133 朝鲜族百种节: dipertahankan; ICH nasional secara eksplisit menyebut 百种节 juga dikenal sebagai农夫节, tanggal农历七月十五, dengan Yanbian sebagai kawasan utama. Kedua nama tidak dianggap dua festival berbeda.
- FT-134 布朗族桑衎新年（桑衎比迈）: nama kandidat dikoreksi dari 桑康节 mengikuti sumber kebudayaan nasional/Yunnan. Waktu umumnya pertengahan bulan keenam kalender Dai (sekitar pertengahan April); Xishuangbanna dan Lincang memiliki bentuk perayaan berbeda.
- FT-135 彝族花脸节: dipertahankan; sumber lokal mendukung tradisi Yi Qiu bei pada hari pertama bershio Ular atau Babi dalam bulan keenam kalender lunar, dengan jelaga wajah, jamuan, gulat, nyanyian, dan弦子舞.
- Dataset kandidat, manifest, README, LOG, dan STATUS diperbarui. Total kandidat aktif tetap 421.
- Pemeriksaan ini bersifat terarah terhadap sumber dan cakupan, bukan verifikasi menyeluruh seluruh klaim sejarah/etnografi.


## 2026-12-21 — Review sumber kandidat FT-136–140
- FT-136–140 diperiksa terhadap rekaman batch 28 dan sumber ICH nasional/pemerintah.
- FT-136 dipertahankan tanpa patch substantif; 清明 dijelaskan sebagai istilah matahari dan jadwal bukan tanggal lunar tetap.
- FT-137 diperjelas untuk membedakan tanggal kelahiran tradisional lunar 8/27 dari rentang acara modern 26 September–10 Oktober; fokus hanya 公祭孔子大典 di Qufu.
- FT-138 dipertahankan dengan fokus upacara publik di Meizhou pada lunar 3/23; praktik kuil Mazu daerah lain tidak digeneralisasi.
- FT-139 dikoreksi secara substantif: 公祭 resmi tahunan Tianshui (22 Juni sejak 2007) dipisahkan dari 民祭/庙会 musim semi pada bulan pertama lunar. Tanggal sebelumnya 正月十五至十七 tidak lagi dipakai untuk 公祭 resmi.
- FT-140 sumber ICH diperbarui ke entri resmi Shexian;庙会 berlangsung lunar 3/1–18 dan 3/18 sebagai hari lahir Nüwa dinyatakan sebagai kepercayaan lokal.
- Manifest mencatat status review FT-136–140 tanpa mengubah register_decision. Dataset historis batch tidak diubah.
- Pemeriksaan ini terarah, bukan verifikasi menyeluruh semua klaim sejarah/etnografi.


## 2026-12-21 — Review sumber kandidat FT-141–145
- FT-141 黄帝陵祭典: peraturan Provinsi Shaanxi 2025 Pasal 20 menetapkan 公祭 resmi tahunan pada Qingming; 民祭 dibedakan dan waktunya bervariasi menurut komunitas. Tanggal Gregorian mengikuti istilah matahari, bukan kalender lunar.
- FT-142 炎帝陵祭典: koreksi frekuensi berdasarkan jawaban resmi Hunan 2023. Sejak 1993 公祭 diselenggarakan 11 kali; penyelenggaraan tahunan memerlukan persetujuan tersendiri. Kandidat membedakan 公祭/告祭 dari 民祭.
- FT-143 东岳庙庙会: ICH nasional mencatat periode historis 春节 dan lunar 3/15–28; praktik modern terutama saat Tahun Baru Imlek.
- FT-144 妙峰山庙会: dua periode 春香 (lunar 4/1–15) dan 秋香 (lunar 7/25–8/1) dikonfirmasi sumber ICH dan pemerintah Beijing.
- FT-145 丫髻山庙会: catatan historis Ming/Qing dipisahkan dari jadwal kontemporer. Sumber pemerintah 2026 mencatat pelaksanaan lunar 4/1–18.
- Kandidat part03 dan manifest diperbarui; status FT-141–145 dicatat setelah review. Register_decision serta batch historis tidak diubah.
- Pemeriksaan ini terarah, bukan verifikasi menyeluruh semua klaim sejarah/etnografi.


## 2026-12-21 — Review sumber kandidat FT-146–150
- FT-146 晋祠庙会: ICH nasional mengonfirmasi kegiatan mulai lunar 7/1, hari utama penghormatan 7/2, dan opera di 水镜台 selama lima hari sejak hari utama.
- FT-147 上海龙华庙会: diperjelas pergeseran historis hari utama dari lunar 3/3 ke 3/15 pada masa Qing, terkait musim bunga persik; pelaksanaan umumnya sekitar Qingming.
- FT-148 武当山庙会: dicatat perbedaan frekuensi antara ICH nasional (dua periode setiap tahun lunar) dan ICH Provinsi Hubei 2017 (dua periode setiap dua tahun). Kandidat tidak memutuskan salah satu tanpa bukti tambahan.
- FT-149 秦淮灯会: periode tradisi春节至元宵节 dikonfirmasi; edisi 2026 berlangsung lunar 1/1–1/18 dan diperpanjang sampai 31 Maret.
- FT-150 豫园灯会: pola tradisional lunar 1/1–1/18, 上灯日 1/13 dan 落灯日 1/18 dikonfirmasi; edisi 2026 berlangsung 36 hari dan mencakup enam zona.
- Kandidat bagian 03 dan manifest diperbarui; register_decision serta batch historis tidak diubah. FT-146–150 dicatat telah ditinjau.
- Pemeriksaan ini terarah, bukan verifikasi menyeluruh seluruh klaim sejarah/etnografi.


## 2026-12-21 — Review sumber kandidat FT-151–155
- FT-151 青羊宫花会: dikonfirmasi tanggal tradisional lunar 2/15 dan lokasi 青羊宫/二仙庵; perkembangan dari pasar bunga ke pameran perdagangan diperjelas memakai sumber museum dan dokumentasi Sichuan.
- FT-152 泰山东岳庙会: hari tradisional lunar 3/28 sejak Song; rentang 6–12 Mei dipastikan hanya merujuk pemulihan edisi 1986, bukan tanggal tahunan tetap.
- FT-153 金村庙会: urutan asal浴佛 lalu penghormatan kepada Jin Qi pada lunar 4/8 diperjelas; perayaan tiga hari dan peran organisasi warga desa didukung ICH nasional.
- FT-154 苏州轧神仙庙会: tanggal lunar 4/14 dan durasi tiga hari; narasi penyembuhan Lü Dongbin dinyatakan sebagai kepercayaan/cerita lokal.
- FT-155 浚县正月古庙会: rentang tradisional lunar 1/1–2/2 dan puncak社火朝顶 1/9 serta 1/15–16 diperjelas.
- Kandidat bagian 03 dan manifest diperbarui; register_decision serta batch historis tidak diubah. FT-151–155 dicatat telah ditinjau.
- Pemeriksaan ini terarah, bukan verifikasi menyeluruh seluruh klaim sejarah/etnografi.


## 2026-12-21 — Review sumber kandidat FT-156–160
- FT-156 洛阳牡丹文化节: jadwal edisi 2025 (1–15 April) dibedakan dari masa赏花 hingga 30 April; ditambahkan persetujuan resmi edisi ke-43 pada 1–30 April 2026. Tanggal lunar tetap tidak digunakan.
- FT-157 潍坊国际风筝会: edisi internasional pertama pada 1984 dan pendirian International Kite Federation di Weifang pada 1989 dikonfirmasi Kementerian Kebudayaan dan Pariwisata.
- FT-158 哈尔滨冰雪节: urutan 1963灯会, 1985首届冰雪节, dan 1999冰雪大世界 dikonfirmasi sumber pemerintah Heilongjiang.
- FT-159 莫愁湖海棠花会: Pemerintah Distrik Jianye mengonfirmasi pembukaan edisi ke-43 pada 20 Maret 2026; tanggal mengikuti musim mekar.
- FT-160 白云观庙会: rentang tradisional正月初一至十九 dan tradisi庙会 dikonfirmasi; narasi pemulihan 1987 diperhalus berdasarkan kajian akademik yang membedakan pembukaan kembali庙会 dari kegiatan会神仙/燕九.
- Lima entri tetap dipertahankan. Kandidat bagian 03, manifest, README, dan catatan proyek diperbarui; batch historis tidak diubah.
- Pemeriksaan bersifat terarah, bukan verifikasi menyeluruh semua klaim sejarah/etnografi.


## 2026-12-21 — Review sumber kandidat FT-161–165
- FT-161 蒲县朝山会: ICH nasional mengonfirmasi ziarah tahunan pada lunar 3/28, catatan prasasti 1504, empat kelompok祭醮, dan organisasi warga; tidak diperlukan patch substantif.
- FT-162 泰伯庙会: ICH nasional dan Arsip/Sejarah Wuxi mengonfirmasi tanggal lunar 1/9, kuil sejak 154 M, serta perpaduan upacara dan pasar; tidak diperlukan patch substantif.
- FT-163 宝顶架香庙会: direkonsiliasi dengan review bersyarat terdahulu; masa tradisional 40–50 hari di sekitar lunar 2/19 dibedakan dari kegiatan modern yang umumnya 3–7 hari. Tetap dipertahankan sebagai pekan ziarah publik.
- FT-164 丰都庙会: ICH nasional mengonfirmasi pemulihan pada Maret 1988 dan pola penyelenggaraan satu atau dua tahun sekali; kandidat tidak mengasumsikan tanggal lunar tetap.
- FT-165 千军台庄户幡会: diperbaiki urutan lokasi utama prosesi; sumber pemerintah daerah 2026 menyebut Qianjuntai pada lunar 1/15 dan Zhuanghu pada lunar 1/16.
- Manifest, kandidat bagian 03, README, dan catatan proyek diperbarui; batch historis tidak diubah.
- Pemeriksaan bersifat terarah, bukan verifikasi menyeluruh semua klaim sejarah/etnografi.


## 2026-12-21 — Review sumber kandidat FT-166–170
- FT-166 贵德六月庙会: tanggal lunar 19–25 bulan keenam dikonfirmasi dan dicatat eksplisit sebagai rentang.
- FT-167 茶园游会: tanggal lunar 25–28 bulan ketiga dan struktur prosesi komunal dikonfirmasi.
- FT-168 圣堂庙会: rentang keseluruhan tradisional dikoreksi menjadi lunar 3/26–28; puncak prosesi 3/27–28 dibedakan.
- FT-169 天成观庙会: asal penghormatan kepada孙思邈 dan perubahan jadwal historis ke lunar 1/15 dikonfirmasi.
- FT-170 厂甸庙会: kronologi penghentian, pembukaan kembali 1963, dan pemulihan 2001 diperjelas.
- Kandidat bagian 03, manifest, README, dan catatan proyek diperbarui; batch historis tidak diubah.
- Pemeriksaan bersifat terarah, bukan verifikasi menyeluruh semua klaim sejarah/etnografi.


## 2026-12-21 — Review sumber kandidat FT-171–175
- FT-171 当阳关陵庙会: sumber ICH nasional mengonfirmasi kegiatan pada musim semi atau gugur dan rangkaian祭祀、关戏、hiburan, nazar, serta庙市.
- FT-172 汉阳归元庙会: review bersyarat terdahulu direkonsiliasi; tahun pendirian Guiyuan Temple dikoreksi dari 1658 menjadi 1685 sesuai ICH nasional. Puncak kunjungan 正月初九 dibedakan dari rentang kunjungan Tahun Baru.
- FT-173 西山万寿宫庙会: rentang 香期 lunar 7/20 hingga 9/1 dan pembukaan utama 8/1 dikonfirmasi.
- FT-174 张山寨七七会: tanggal Qixi/lunar 7/7, prosesi dan tata kelola antardesa dikonfirmasi.
- FT-175 方岩庙会: masa lebih dari 50 hari dari awal bulan kedelapan hingga Chongyang dan dua puncak dikonfirmasi.
- Kandidat bagian 03, manifest, README, dan catatan proyek diperbarui; batch historis tidak diubah.
- Pemeriksaan bersifat terarah, bukan verifikasi menyeluruh semua klaim sejarah/etnografi.


## 2026-12-21 — Review sumber kandidat FT-176–180
- FT-176 绍兴舜王庙会: tanggal keseluruhan dikoreksi menjadi lunar 9/24–28; tanggal 9/27 adalah hari kelahiran Shun.
- FT-177 商丘火神台庙会: tiga pertemuan tahunan lunar 1/7, 4/4, dan 6/23 dikonfirmasi; 1/7 merupakan pertemuan terbesar.
- FT-178 南岳庙会: tiga rangkaian dan kalender masing-masing dikonfirmasi; tanggal tidak diringkas menjadi satu hari.
- FT-179 佛山祖庙庙会: puncak 北帝诞 pada lunar 3/3 dan rangkaian terkait dikonfirmasi; referensi ICH nasional langsung ditambahkan.
- FT-180 药王山庙会: durasi tradisional diperjelas menjadi sepuluh hari lunar 2/2–2/11, dengan pertunjukan opera mulai 2/6; jadwal kontemporer dibedakan.
- Kandidat bagian 03, manifest, README, dan catatan proyek diperbarui; batch historis tidak diubah.
- Pemeriksaan bersifat terarah, bukan verifikasi menyeluruh semua klaim sejarah/etnografi.


## 2026-12-22 — Review sumber kandidat FT-181–185
- FT-181 赶茶场: tanggal kedua pertemuan dikonsolidasikan sesuai dua sumber ICH nasional: 春社 1/15 dan 秋社 bulan 10 tanggal 15. Klaim 10/16 dari kandidat lama dihapus karena tidak mendapat dukungan setara dalam pemeriksaan ini.
- FT-182 前童元宵行会: jadwal 1/10, 1/14, dan malam 1/14–15 diperjelas sesuai ICH nasional dan sumber Ningbo.
- FT-183 柳林盘子会: alias, cakupan Liulin/Mucun, rentang 1/13–26, dan puncak 1/15 diverifikasi.
- FT-184 石城灯会: periode 1/1 sampai谢灯 pada元宵节 dan variasi灯彩 dikonfirmasi.
- FT-185 渔灯节: lebih dari sepuluh desa nelayan dan urutan ritual diverifikasi; tanggal tradisional berbeda menurut desa. Acara kontemporer dibedakan dari urutan ritual lama.
- Kandidat Bagian 03, manifest, README, log, dan status proyek diperbarui. Batch historis tidak diubah.
- Pemeriksaan bersifat terarah, bukan verifikasi menyeluruh seluruh klaim sejarah/etnografi.


## 2026-12-22 — Review sumber FT-186–190
- FT-186 九华山庙会: empat hari/pertemuan utama (四月初八、七月十五、七月三十、十月十五) diverifikasi pada ICH nasional; tautan sumber kandidat diperbarui.
- FT-187 北山庙会: kalender utama menurut ICH nasional dikonfirmasi; variasi tanggal Guandi pada catatan sejarah lokal dicatat agar daftar tanggal tidak dianggap eksklusif.
- FT-188 敛巧饭习俗: tanggal 正月十六, pengumpulan bahan pangan, 百家饭/百家菜, dan 扬饭喂鸟 dikonfirmasi pemerintah Beijing/Huairou; nama desa dinormalisasi sebagai 杨树下村.
- FT-189 瑷珲上元节: kegiatan lintas etnis dan rangkaian闹秧歌 mulai 正月初三 hingga puncak malam 元宵节 dikonfirmasi ICH nasional.
- FT-190 赣南客家唱船习俗: jadwal腊月廿七/廿八至正月十六 dan tahapan扎船、迎船、唱船、送船 dikonfirmasi ICH nasional dan pemerintah Nan Kang.
- Semua lima rekaman dipertahankan. Pembaruan hanya menyentuh dataset kandidat, manifest, dokumentasi kurasi, log, dan status; batch sumber historis serta main tidak diubah.


## 2026-12-22 — Review sumber FT-191–195
- FT-191 火宫殿庙会: sumber ICH nasional tidak mendukung tanggal baku 六月廿三; tanggal tersebut dihapus. Kalender tradisional dicatat sebagai祭祀 pada bulan tengah musim semi dan musim gugur; pertunjukan 湘剧 tiga hari setelah ritual dikonfirmasi.
- FT-192 河上龙灯胜会: durasi lima hari dan pembukaan开光大典 pada 正月初五 dikonfirmasi.
- FT-193 淄博花灯会: periode 正月十四–十六, puncak 正月十五, dan persiapan lampion/rombongan dikonfirmasi.
- FT-194 彬县灯山会: pelaksanaan 正月十五, partisipasi seluruh desa dan organisasi bergilir dikonfirmasi; kronologi sejarah dibatasi sesuai arsip ICH.
- FT-195 茅山会船: ritual 清明, persiapan sepuluh hari sebelumnya, beberapa lapisan ingatan sejarah, dan perkembangan kontemporer sebagai pertemuan perahu diperjelas.
- Semua lima entri dipertahankan. Batch sumber historis dan main tidak diubah.


## 2026-12-22 — Review sumber FT-196–200
- FT-196 嵩山百节龙: usia tradisi diselaraskan dengan ICH nasional (>390 tahun); 101 ruas, panjang >400 m, dan lokasi inti 严家畈湾/燕矶镇 dikonfirmasi. Kesalahan transliterasi lokasi “Kota Yanji” diperbaiki.
- FT-197 德江炸龙习俗: urutan tahap dan tanggal起水(初九)、出龙(十二)、游龙/炸龙(十四至十五)、烧龙(十六) diverifikasi.
- FT-198 苗族舞龙嘘花习俗: 156 desa, tanggal 初五至十七, puncak 初十四至十五, dan 化龙 pada 十七 dikonfirmasi.
- FT-199 东山转灯: koreksi substantif atas pola penyelenggaraan 五年三度 (tiga tahun aktif, dua tahun jeda); jadwal ini menggantikan implikasi penyelenggaraan tahunan. Lokasi inti dan rangkaian kegiatan disesuaikan dengan ICH.
- FT-200 潜江灯会: urutan 上灯日、正月十五游灯日、正月十六燃灯日 dan empat kategori kegiatan tradisional dikonfirmasi; nama lokasi 园林城区 ditulis sebagai kawasan perkotaan, bukan kota tersendiri.
- Semua lima entri dipertahankan. Batch sumber historis dan main tidak diubah.


## 2026-12-22 — Review sumber FT-201–205
- FT-201 苇子灯阵: angka 24 lampion besar, 9 lampion kecil, dan 32 penampil diperjelas dari ICH nasional; dipastikan hanya sebagai komponen pertunjukan 春节/灯会, bukan festival mandiri.
- FT-202 南安英都拔拔灯: tanggal 正月初九, keterkaitan dengan kerja纤夫, urutan年俗 Yingdu, dan tradisi >700 tahun (menurut arsip ICH) diselaraskan.
- FT-203 泮村灯会: perbedaan sumber dicatat—ICH nasional menyebut tradisi tahunan, pemerintah lokal mencatat edisi besar tiga tahunan sejak 2005.
- FT-204 胜芳灯会: cakupan dikoreksi agar memuat tiga komponen, termasuk中元灯会 pada 七月十五; kalender tradisional dipisahkan dari program 2026.
- FT-205 河曲河灯会: tanggal, durasi tiga hari,祭禹, persembahan, dan partisipasi lintas晋陕蒙 dikonfirmasi.
- Kelima rekaman ditinjau dan dipertahankan; FT-201 tetap hanya komponen festival. Batch historis dan main tidak diubah.


## Review sumber FT-206–210 — selesai 2026-12-22

- FT-206 三门祭冬: menindaklanjuti review bersyarat terdahulu. ICH nasional mengonfirmasi ritual 冬至 di desa-desa berbasis marga, terutama Yangjia, Shang keng, dan Xiaopu; cakupan dibatasi pada komunitas pewaris, bukan kebiasaan seluruh Zhejiang.
- FT-207 安仁赶分社: ICH nasional mengonfirmasi festival pasar dan ritual春分社日; inti sekitar tiga hari sebelum/sesudah 春分 dan keseluruhan kegiatan sekitar setengah bulan. Kegiatan 神农/祈谷, pasar, pertunjukan, dan开耕 didokumentasikan.
- FT-208 泽林旱龙舟: Pemerintah Ezhou mengonfirmasi 大端午 pada 五月十五至十八, rangkaian 太平船会 dan饯舟 pada tanggal 18. Sumber yang tidak terkait langsung dengan festival dihapus dari daftar rujukan.
- FT-209 吉安中秋烧塔习俗: ICH nasional mengonfirmasi lokasi penting di Anfu, terutama enam wilayah aliran Chenshan, tahapan 垒塔、烧塔、封塔, dan tanggal 八月十五. Klaim asal-usul disajikan secara hati-hati.
- FT-210 大坑舞火龙: ICH nasional dan Pemerintah Hong Kong mengonfirmasi ritual komunitas Hakka Tai Hang selama tiga malam sekitar Mid-Autumn, pembukaan pada 八月十四 dan 龙归天 pada 八月十六.
- Kelima entri dipertahankan. FT-206 tetap memiliki batasan cakupan bersyarat; jumlah kandidat tidak berubah.


## Review sumber FT-211–215 — selesai 2026-12-22

- FT-211 下元节: sudah ditinjau sebelumnya dalam review entri bersyarat. Status dipertahankan; ICH nasional mengonfirmasi 农历十月十五, kaitan 三官/水官, praktik kuil dan keluarga, serta kenyataan bahwa tradisi telah memudar di banyak tempat. Tidak dilakukan audit ulang.
- FT-212 云丘山中和节: dipertahankan. ICH nasional menetapkan hari utama 农历二月十五 dan mendokumentasikan会儿 desa, 朝顶, genderang/秧歌, persembahan, dan variasi晋南. Asal-usul kuno tidak dinyatakan sebagai fakta pasti.
- FT-213 土族鸡蛋会节: dipertahankan. ICH nasional mencatat komunitas Tu di Huzhu dan Datong, tanggal berbeda (三月初三、初八、十八), persembahan kuil, 酬神舞, serta permainan telur. Cakupan dan tanggal dibatasi menurut lokasi.
- FT-214 河东劝耕节: tetap di luar keluaran FT. Sumber ICH mencatat praktik historis pejabat daerah memegang bajak pada 农历二月初二, tetapi tidak memberi bukti cukup tentang festival komunal tersendiri yang masih berlangsung; rekaman sumber tidak dihapus.
- FT-215 小年祭灶节: dipertahankan. Sumber ICH mengonfirmasi 小年/祭灶 sebagai rangkaian perayaan pra-Tahun Baru, dengan tanggal dan isi berbeda menurut daerah; hindari generalisasi sederhana utara–selatan.
- Jumlah kandidat tidak berubah. FT-212, FT-213, dan FT-215 sudah ada dalam dataset dan kini berstatus selesai direview; FT-214 tetap di luar dataset kandidat. FT-211 telah direkonsiliasi ke status selesai direview.


## Review sumber FT-216–220 — selesai 2026-12-22

- FT-216 侗年: dipertahankan. ICH nasional mengonfirmasi praktik bergiliran di komunitas Rongjiang barat laut dan ritual 斗莎. Kalender ICH menjelaskan bahwa tanggal lunar 十一月初一 merupakan tanggal yang disepakati pada awal 1980-an di sejumlah wilayah; riwayat 杨节 sebelumnya berbeda antardaerah.
- FT-217 苗年: dipertahankan. ICH nasional menegaskan perayaan mengikuti 苗历, bukan satu tanggal lunar Han yang seragam, berlangsung setelah panen dan diatur bergiliran antardesa. Cakupan dipersempit pada komunitas Danzhai/Leishan yang didokumentasikan; narasi 蚩尤 diperlakukan sebagai ingatan/kepercayaan tradisional, bukan fakta sejarah terverifikasi.
- FT-218 彝族年: dipertahankan. ICH nasional mengonfirmasi nama 库史, perayaan di Liangshan sekitar 20 November pada hari baik setelah panen, tanpa tanggal tetap. Catatan Tang/Nanzhao tidak disamakan dengan bukti bahwa bentuk modern tidak berubah sejak masa itu.
- FT-219 羌年: dipertahankan. ICH nasional mengonfirmasi tanggal umum 农历十月初一 dan durasi tiga sampai lima hari, dengan variasi antardesa serta sejarah gangguan dan upaya pemulihan pewarisan. Asal-usul awal dinyatakan tidak dapat dipastikan.
- FT-220 畲族三月三: dipertahankan. ICH nasional mengonfirmasi tanggal 农历三月初三 dan tradisi Jingning, termasuk penghormatan leluhur, 乌饭, dan歌会. Legenda 乌稔 dicatat sebagai legenda komunitas; tidak dicampur dengan 三月三 milik kelompok etnis lain.
- Kelima entri memenuhi ruang lingkup FT sebagai perayaan tradisional dengan praktik komunal. Tidak ada perubahan jumlah kandidat.


## Review sumber FT-221–225 — selesai 2026-12-22

- FT-221 上巳节: dipertahankan sebagai festival historis. ICH nasional dan museum menjelaskan perkembangan tanggal dari hari 巳 pertama bulan ketiga menjadi 三月初三 sejak Wei-Jin; tradisi klasik kemudian memudar setelah Song. Praktik masa kini seperti kegiatan budaya Fuzhou Xihu adalah pelestarian lokal, bukan bukti perayaan seragam secara nasional.
- FT-222 寒食节: dikeluarkan dari keluaran kandidat mandiri, tetapi rekaman sumber tidak dihapus. ICH nasional mencatat tradisi Jiexiu sebagai 清明节（介休寒食清明习俗）, yang telah memadukan kebiasaan Hanshi, Shangsi, dan Qingming. Mengeluarkan entri terpisah menghindari tumpang tindih dengan FT-002 Qingming.
- FT-223 春社日: dipertahankan sebagai tradisi社日 musiman historis yang memiliki persembahan komunitas dan pertemuan warga. Sumber pemerintah menjelaskan penentuan hari melalui 戊日 kelima setelah 立春; praktik masa kini tidak boleh digeneralisasi.
- FT-224 秋社日: dipertahankan sebagai pasangan musiman 春社, berfokus pada ungkapan syukur setelah panen. Sumber pemerintah menjelaskan penentuan hari melalui 戊日 kelima setelah 立秋; praktik dan keberlangsungannya berbeda menurut daerah.
- FT-225 天穿节: dikeluarkan dari keluaran kandidat, rekaman sumber tetap diarsipkan. Kajian Beijing Normal University menyimpulkan kegiatan utamanya dilakukan masing-masing rumah tangga, berskala kecil, dan umumnya tidak melibatkan kegiatan komunal lintas komunitas; tidak memenuhi batas FT untuk entri festival komunal mandiri.
- Jumlah kandidat aktif berkurang dari 421 menjadi 419. FT-222 dan FT-225 tetap tercatat dalam manifest sebagai keputusan review, bukan dihapus dari arsip sumber.


## Review sumber FT-226–230 — selesai 2026-12-22

- FT-226 花朝节: dipertahankan. Kalender ICH nasional mencatat tanggal tradisional berbeda: umumnya 二月十五 di utara dan 二月十二 di selatan. Kegiatan yang didokumentasikan meliputi 踏青赏花 dan 赏红. Kegiatan pelestarian kontemporer setempat tidak dianggap sebagai bukti perayaan seragam nasional.
- FT-227 浴佛节: dipertahankan. Museum Istana mengonfirmasi tanggal tradisional Han Tiongkok 四月初八 serta praktik浴佛, 放生, dan吃乌饭, termasuk ritual istana Qing. Catatan diperjelas bahwa tanggal dan bentuk ritual tidak universal untuk semua tradisi Buddhis dunia.
- FT-228 寒衣节: dipertahankan dengan pembatasan wilayah. Kalender ICH nasional mengonfirmasi 十月初一. Arsip sejarah Shandong mencatat praktik komunal berbasis klan di beberapa wilayah, termasuk祭祠堂 dan庙会 tiga hari pada sebagian komunitas; ini bukan bentuk seragam di seluruh Tiongkok.
- FT-229 填仓节: dipertahankan dengan cakupan khusus Lüliang, Shanxi. Sumber lokal membedakan 小填仓 pada正月二十 dan老填仓 pada正月二十五; sejumlah desa juga memiliki pertemuan komunal, persembahan,锣鼓 dan秧歌. Kisah仓官 tetap ditandai sebagai legenda.
- FT-230 送穷节: dikeluarkan dari keluaran kandidat tanpa menghapus arsip. Sumber ICH dan pemerintah yang diperiksa terutama menggambarkan pembersihan rumah/pembuangan sampah dan ritual keluarga pada tanggal yang bervariasi (初五、初六, bahkan 晦日). Bukti struktur festival komunal mandiri tidak memadai.
- Jumlah kandidat aktif berkurang dari 419 menjadi 418. FT-230 tetap tercatat dalam manifest sebagai hasil review.


## Review sumber FT-231–235 — selesai 2026-12-22

- FT-231 人日节: dipertahankan. Sumber ICH nasional mencatat tanggal 正月初七, asal-usul penanggalan 人日, hiasan 人胜, kegiatan登高踏青/吟诗 dan makanan 七宝羹; 捞鱼生 dibatasi sebagai kebiasaan sebagian komunitas selatan.
- FT-232 立春: tidak diproses ulang. Keputusan sebelumnya tetap berlaku: dikeluarkan karena 立春 generik adalah salah satu dari 24 节气, bukan festival mandiri. Tradisi spesifik seperti 九华立春祭 perlu diperlakukan sebagai entri tersendiri bila lolos pemeriksaan duplikasi.
- FT-233 二月二龙抬头: dipertahankan. Sumber ICH nasional mendokumentasikan tanggal 二月初二, tradisi musim pertanian, pengharapan hujan, pengusiran serangga, serta variasi utara-selatan. Hubungan sejarahnya dengan 中和节、春社 dan 挑菜节 dijelaskan sebagai percampuran tradisi, bukan identitas yang sepenuhnya sama.
- FT-234 腊日: dikeluarkan dari keluaran kandidat tanpa menghapus arsip. Sumber ICH menjelaskan ritual 腊祭 dan penanggalan kuno (pada masa Han ditetapkan berdasarkan 戌日 setelah冬至), serta evolusi historis menuju腊八节. Bukti yang diperiksa tidak menunjukkan festival komunal mandiri kontemporer sebagai entri FT tersendiri.
- FT-235 观音诞: tidak diproses ulang. Keputusan sebelumnya tetap berlaku: tetap di luar FT karena sumber Huadu yang diperiksa tidak membuktikan adanya struktur perayaan publik komunal yang memadai.
- Jumlah kandidat aktif tetap **418**: dua entri dipertahankan (FT-231, FT-233), satu dikeluarkan dari keluaran kandidat (FT-234), dan dua keputusan lama dipertahankan (FT-232, FT-235).


## 2026-12-22 — Review sumber FT-236–240
- FT-236 天贶节 dipertahankan. Tahun klaim 天书 pada 1008 dibedakan dari dekret penetapan 天贶节 pada 1011 menurut 《宋史·真宗本纪》; kisah Xuanzang tetap diperlakukan sebagai legenda.
- FT-237 土家族六月六晒龙袍节 dipertahankan dengan cakupan komunitas Tujia tertentu di Xiangxi/Zhangjiajie. Variasi penulisan nama tokoh dalam legenda dicatat, tanpa menetapkan satu ejaan sebagai fakta historis.
- FT-238 满族虫王节 dipertahankan sebagai perayaan komunal historis di 岫岩 dan 凤城. 《民国岫岩县志》 mencatat pertemuan petani di 财神庙, iuran, jamuan, dan 虫王会 di kuil desa; sumber universitas menyebut ritualnya kemudian memudar.
- FT-239 满族开山节 dipertahankan sebagai tradisi musiman komunitas Manchu dengan doa syukur terkait pengumpulan hasil hutan; waktu tidak tetap dan cakupan tidak digeneralisasi.
- FT-240 满族吃肉节 dipertahankan secara terbatas pada konteks keluarga/kerabat dan istana Qing; tidak digeneralisasi sebagai festival universal seluruh masyarakat Manchu.
- Kelima entri tetap berada dalam kandidat; manifest diperbarui menjadi MASUK_KANDIDAT_SETELAH_REVIEW. Jumlah kandidat tetap 418.
- Metadata total kandidat pada delapan berkas JSON diselaraskan menjadi 418. Pemeriksaan ini merupakan review terarah terhadap sumber dan batas klaim, bukan verifikasi menyeluruh seluruh fakta sejarah.


## 2026-12-22 — Review sumber FT-241–245
- FT-241 畲族分龙节 dipertahankan. Sumber pemerintah Fujian membedakan waktu umum hari 辰 setelah 夏至 dan praktik lokal Xiapu pada 五月二十四 (立秋分龙); tanggal tidak diseragamkan.
- FT-242 畲族元帅节 dipertahankan dengan batasan skala keluarga/komunitas She di Fujian timur yang menghormati 田公元帅. Bukti yang tersedia tidak menunjukkan festival publik besar.
- FT-243 水族额节 dipertahankan. Sumber kontemporer mendokumentasikan perayaan tahunan di 太吉村, 黎明关水族乡, menurut 水历正月的酉亥日, dengan kegiatan publik, syukuran panen, penghormatan leluhur, dan pertemuan warga.
- FT-244 水族敬霞节 dikaji ulang terhadap sumber etnografis: praktik dilakukan bersama oleh kelompok keluarga/klan dan desa, dengan siklus 2/6/12 tahun. Keputusan register awal KELUARKAN sementara direvisi menjadi PERTAHANKAN_DI_FT; cakupan dibatasi sebagai ritual komunal berkala, bukan festival tahunan.
- FT-245 畲族打尘日 dikeluarkan dari keluaran kandidat karena terutama merupakan kegiatan bersih-bersih rumah tangga. 谢神日 Guangdong timur dibedakan sebagai praktik kuil terpisah, bukan digabungkan ke entri ini.
- Kandidat bersih menjadi 418 setelah FT-244 dipulihkan dan FT-245 dikeluarkan; manifest dan metadata akan diselaraskan pada pemeriksaan akhir batch.
- Review ini bersifat terarah dan tidak mengklaim verifikasi menyeluruh seluruh fakta sejarah.


### Review sumber FT-246–250 — 2026-12-22
- FT-246 tetap di luar FT: ICH nasional mengategorikan查干淖尔冬捕 sebagai adat penangkapan ikan musim dingin; festival wisata tahunan dibedakan dari adat penangkapan itu sendiri.
- FT-247 dipertahankan dengan pembatasan: 芦笙节 adalah kelompok perayaan lokal. Contoh舟溪甘囊香芦笙节 dan谷陇“九·二七”芦笙会 dicatat dengan kalender masing-masing, bukan digeneralisasi ke semua komunitas Miao.
- FT-248 dipertahankan; redaksi dikoreksi agar waktu perayaan dikaitkan dengan padi musim panas dan kematangan padi awal, umumnya sekitar小暑至大暑, dengan tanggal pilihan tiap desa.
- FT-249 dipertahankan; kalender登埂澡塘会 diperjelas sebagai春浴 saat musim kapuk sekitar Desember–Maret, juga terkait阔时节/春节 pada sejumlah sumber.
- FT-250 dipertahankan; bulan lunar 9–10 dan kegiatan komunal saat panen didukung sumber Pusat Bahasa Etnis Universitas Minzu.
- Manifest diperbarui untuk FT-247–250; dataset kandidat tetap 418. Tidak ada batch sumber historis yang diubah.


### Review sumber FT-251–255 — 2026-12-22
- FT-251 dipertahankan dan diperjelas:洗泥节 merupakan perayaan agraris平地瑶 pada lunar五月十三 setelah春耕; sumber pemerintah menyebut sebaran historis lebih dari 100 desa di perbatasan湘桂粤, sementara pelestarian paling utuh kini terutama di勾蓝瑶寨.
- FT-252: status dan patch terdahulu direkonsiliasi, tanpa mengulang audit sumber.
- FT-253 tetap di luar FT sebagai ritual leluhur desa di老人房, bukan festival mandiri.
- FT-254 tetap ditahan; sumber Gelao 三月三祭婆王 ada, tetapi perlu klarifikasi etnografis lokal agar tidak tercampur dengan Mulao 花婆/婆王节.
- FT-255 tetap di luar FT karena sumber menggambarkan terutama praktik keluarga dalam menghormati sapi, tanpa struktur festival komunal mandiri yang cukup.
- Manifest dan kandidat diselaraskan; jumlah kandidat aktif tetap 418.


### Review sumber FT-256–260 — 2026-12-22
- FT-256 tetap ditahan. Sumber China Ethnic Culture Resource Database secara eksplisit mencatat 二月春社日 pada tradisi Gelao, dan tabel artikel jurnal 2016 mencatat lunar 二月初二; tetapi komunitas/lokasi spesifik dan dokumentasi lapangan belum cukup jelas untuk menyatakan cakupan serta skala komunal secara aman.
- FT-257 dan FT-258 tetap di luar FT: bukti yang tersedia hanya menunjukkan ritual agraria persembahan/ perlindungan tanaman tanpa struktur festival komunal mandiri.
- FT-259 tetap di luar FT: NEAC/MUC mencatat ritual persembahan kepada秧苗土地 pada lunar六月初六 di wilayah tertentu, tetapi bukan festival komunal mandiri yang jelas.
- FT-260 仡佬年 dipertahankan setelah review. Pusat Bahasa Etnis Universitas Minzu mendukung praktik Tahun Baru Gelao dan variasi lokal; tabel jurnal 2016 memberi rincian除夕至正月十五 serta kegiatan tradisional. Klaim kalender lama bulan kesepuluh tetap dikualifikasi.
- Manifest dan metadata kandidat disinkronkan; jumlah kandidat aktif tetap 418.


### Review sumber FT-261–265 — selesai 2026-12-22
- FT-261 五大连池药泉会: dipertahankan. ICH nasional dan pemerintah provinsi mengonfirmasi festival Duanwu lintas komunitas Daur, Oroqen, Mongol, Manchu, dan Han, dengan rangkaian kegiatan ritual, seni, sosial, dan rekreasi selama tiga hari pada lunar 五月初四–初六. Koreksi penting: entri kandidat sebelumnya menyebut Ewenki; sumber ICH nasional menyebut Oroqen (鄂伦春族), sehingga kandidat diperbaiki.
- FT-262 朝鲜族流头节: dipertahankan. Pemerintah Heilongjiang mengonfirmasi lunar 六月十五 dan rangkaian荐新, penghormatan dewa pertanian/leluhur, mandi di air mengalir ke timur, 流头面 dan jamuan. Sumber pemerintah 2026 di Ning'an juga mencatat festival tahunan di 江西村.
- FT-263 达斡尔族抹黑节: dipertahankan. Pemerintah provinsi mengonfirmasi tradisi Meilisi pada 正月十六; laporan 2026 yang bersumber dari Departemen Propaganda Qiqihar mendokumentasikan perayaan komunal di莽格吐乡. Cerita asal-usul Khitan/惊鬼 tetap diperlakukan sebagai legenda.
- FT-264 锡伯族鱼清明: tidak diaudit ulang karena sudah direview sebelumnya dan dikembalikan ke PERTAHANKAN; sumber pemerintah provinsi mendukung rangkaian komunal捕鱼、鱼宴、赛马、射箭、摔跤、音乐、歌舞 dan pertemuan哈拉.
- FT-265 多克多尔山祭祀: tetap di luar FT; sumber menggambarkan ritual penghormatan gunung dengan tata persembahan khusus, tanpa bukti rangkaian festival publik mandiri.
- Jumlah kandidat aktif tetap 418; batch sumber historis tidak diubah.


### Review sumber FT-266–270 — selesai 2026-12-22
- FT-266 扎崇节: dipertahankan sebagai festival pasar/perdagangan publik. Pemerintah Kabupaten Aba mengonfirmasi pasar perdagangan tembikar dan pertemuan lintas wilayah Sichuan–Gansu–Qinghai. Klaim pemulihan 1985 dan tanggal modern 15–17 Juni hanya didukung profil daerah sekunder; kandidat kini menyatakan batas kekuatan sumber itu secara eksplisit.
- FT-267 若木纽节: tidak diaudit ulang karena telah ditinjau sebelumnya dan dipertahankan dengan batasan komunitas Jiarong serta variasi 仁古若木纽/党日若木纽. Sumber pemerintah daerah menjelaskan dua pertemuan, kalender, durasi, kegiatan, dan partisipasi antardesa.
- FT-268 新山傈僳族约德节: tidak diaudit ulang karena telah ditinjau sebelumnya dan dipertahankan khusus untuk komunitas Lisu Xinshan, Miyi.
- FT-269 合江开秧门习俗: tetap di luar FT. Ini adalah adat pembukaan musim tanam dan ritual agraris; lomba serta demonstrasi pertanian modern tidak menjadikannya festival mandiri.
- FT-270 川兴大蜡会: dipertahankan dengan batasan. 《四川省志·民俗志》 mencatat prosesi historis pada 正月初八; 西昌市文化馆 mencatat巡游 pada 2023, dan sumber pers daerah Sichuan mendokumentasikan prosesi publik pada 2026. Kandidat kini menyebut pelestarian/penghidupan kembali, bukan mengklaim kesinambungan tanpa putus.
- Jumlah kandidat aktif tetap 418; batch sumber historis tidak diubah.


### Review sumber dan deduplikasi FT-271–275 — 2026-12-22
- FT-271 特懋克节: duplikat FT-037 特懋克节; FT-037 dipertahankan sebagai rekaman kanonis.
- FT-272 泮村灯会: duplikat FT-203 泮村灯会; FT-203 dipertahankan.
- FT-273 三门祭冬: duplikat FT-206 三门祭冬; FT-206 dipertahankan.
- FT-274 佤族木鼓节: duplikat FT-101 佤族木鼓节; FT-101 dipertahankan.
- FT-275 米阔勒节: duplikat FT-069 鄂温克族米阔鲁节; FT-069 dipertahankan sebagai entri lebih awal yang sudah memuat atribusi etnis dan cakupan lebih jelas.
- Kelima entri dikeluarkan dari keluaran kandidat aktif, tetapi rekaman batch sumber dan register_decision awal tidak dihapus/diubah. Ini adalah deduplikasi berdasarkan identitas festival, bukan penilaian bahwa tradisinya tidak layak sebagai FT.
- Jumlah kandidat aktif berkurang dari 418 menjadi 413.


### Review sumber FT-276–280 dan deduplikasi — 2026-12-22
- FT-276 西和乞巧节: dipertahankan sebagai varian regional 乞巧 yang tercatat dalam proyek warisan budaya nasional. Tanggal diperjelas: mulai malam 六月三十, atau 六月二十九 pada bulan kecil, sampai malam 七月初七; cakupan mencakup Xihe dan wilayah terkait di Lixian.
- FT-277 瑶族耍望节: dikeluarkan sebagai duplikat FT-088 瑶族耍歌堂. Sumber Minzu University menjelaskan 耍望节 sebagai nama lain dari 耍歌堂, sehingga tidak layak dihitung sebagai festival tersendiri.
- FT-278 朝鲜族秋夕节: dipertahankan sebagai ID kanonis lebih awal. Konten diperkaya dengan sumber resmi warisan budaya yang lebih rinci; FT-393 (judul/identitas tradisi sama) dikeluarkan dari keluaran aktif.
- FT-279 延边朝鲜族老年节: dipertahankan sebagai perayaan komunitas modern khusus Yanbian. Kronologi diperjelas: usulan pada 1983 dan keputusan pemerintah prefektur pada April 1984; tanggal perayaan 15 Agustus Masehi.
- FT-280 赫哲族开江节: dipertahankan dengan batasan komunitas Siping, Raohe. Sumber pemerintah mengonfirmasi kegiatan tahunan awal Mei dengan祭江、醒网 dan祈福; unsur wisata kontemporer dipisahkan dari inti tradisi.
- FT-277 dan FT-393 diarsipkan di luar keluaran aktif; rekaman sumber dan register awal tetap dipertahankan.


### Review sumber FT-281–285 — 2026-12-22
- FT-281 牟定三月会: dipertahankan sebagai pertemuan publik tahunan Mouding dengan 左脚舞, pertunjukan dan pasar. Jadwal edisi modern berubah; 2026 berlangsung 13–15 Mei.
- FT-282 陇端节: dipertahankan sebagai festival komunal Zhuang di Funing. Sumber ICH Yunnan mencatat undangan antardesa, opera 壮戏, 对歌, permainan, pasar, dan 长街宴; rentang jadwal lunar ditentukan desa tuan rumah.
- FT-283 双柏彝族虎文化节: dipertahankan dengan batasan sebagai festival budaya kabupaten modern sejak 2007, umumnya sekitar 二月初八. Edisi 2025 berlangsung 7–10 Maret (农历二月初八至十一). Dibedakan dari 虎节 tradisional Xiaomaidi pada 正月初八至十五.
- FT-284 彝族阿细祭火: syarat review sebelumnya diselesaikan. Uraian dibatasi pada perayaan komunal Hongwan, Xiyi, Maitreya pada 二月初三; program 2026 mencatat迎宾、敬献神龙树、松毛宴、钻木取火、送旧火迎新火 dan祭火狂欢.
- FT-285 石宝山歌会: dipertahankan. ICH nasional mengonfirmasi pertemuan Bai di Shibao Mountain pada 七月二十七至八月初一, dengan peserta lintas wilayah dan nyanyian berbalasan sebagai inti.
- Penelusuran duplikasi tidak menemukan duplikat langsung untuk lima identitas tersebut dalam dataset aktif. FT-283 dibedakan dari 虎节 tradisional; kemiripan tema tidak menjadikannya satu acara yang sama.


## 2026-12-28 — Checkpoint serah-terima FT-281–285
- Serah-terima dilakukan tanpa memulai batch/unit/kategori/fitur baru. Titik kerja review sumber terakhir yang selesai adalah FT-281–285; FT-286–290 belum dimulai.
- FT-281 牟定三月会, FT-282 陇端节, FT-283 双柏彝族虎文化节, FT-284 彝族阿细祭火, dan FT-285 石宝山歌会 dipertahankan. FT-283 dan FT-284 diberi batasan cakupan/jenis perayaan sebagaimana dicatat pada kandidat; tidak ditemukan duplikat langsung untuk lima identitas ini.
- Kandidat aktif tetap 411/635; delapan JSON berisi [70, 63, 70, 46, 56, 61, 38, 7] rekaman. Manifest memiliki 635 baris/635 ID unik; 411 ID aktif cocok persis dengan himpunan ID JSON.
- Metadata semua delapan JSON cocok dengan total kandidat 411 dan SHA manifest `bfe04564d90c7290a21417fdd71a49c38a42f4d4`. Validasi struktur/ID/metadata berhasil; ini bukan verifikasi menyeluruh semua fakta sejarah/etnografi.
- README `FT/kurasi_v1/README.md` diselaraskan dari hitungan lama menjadi 411 dan mencatat komposisi status manifest, batasan, serta titik lanjut.
- STATUS_PROYEK dan dokumen checkpoint diperbarui untuk serah-terima. Tidak ada prompt resmi, skema, master registry, batch historis, branch main, atau repo mandarin_app yang diubah.
- Belum selesai: 99 kandidat belum direview per ID; 5 kandidat perlu patch editorial; variasi field lama belum dinormalisasi penuh; metadata judul nomor bagian JSON belum konsisten; FT-286–290 belum dimulai.
- Perubahan lokal pengguna tidak dapat diperiksa melalui akses GitHub ini. Semua hasil review FT-281–285 yang menjadi lingkup checkpoint sudah berada di repo; tidak ada hasil review batch tersebut yang sengaja ditinggalkan di luar repo.
