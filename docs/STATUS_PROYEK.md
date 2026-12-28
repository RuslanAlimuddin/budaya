# STATUS PROYEK — PERPUSTAKAAN BUDAYA MANDARIN

Terakhir diperbarui: 2026-12-28

## CHECKPOINT SERAH-TERIMA — 2026-12-28

- Branch aktif: `audit-bagian3-v1.6-penanggalan-festival`. HEAD sebelum commit checkpoint: `26f1ee48f574f7c5fa5a38852ce5e12e12c5690b` (status/log FT-281–285).
- Titik kerja review kandidat FT yang terakhir selesai: **FT-281–285**. FT-286–290 belum dimulai; tidak ada batch, unit, kategori, atau fitur baru yang dimulai untuk serah-terima ini.
- Kandidat FT: 411 rekaman aktif dari 635 ID; delapan JSON bagian dengan jumlah `[70,63,70,46,56,61,38,7]`. Manifest 635/635 ID unik; 411 ID aktif cocok persis dengan dataset; metadata semua bagian cocok dengan SHA manifest dan total 411.
- Status manifest kandidat: 264 setelah review; 43 setelah review dengan batasan; 5 perlu patch editorial; 99 belum ditinjau per ID. Di luar keluaran aktif: 224 ID dalam status ditahan/di luar FT/duplikat/objek tidak tepat, dengan rincian pada README dan manifest.
- FT-281–285: kelima rekaman telah ditinjau terhadap sumber pemerintah/ICH; seluruhnya dipertahankan, FT-283 dan FT-284 dengan batasan cakupan. Tidak ditemukan duplikat langsung untuk lima identitas tersebut pada penelusuran saat review.
- Keputusan penting yang tetap berlaku: empat ID yang sebelumnya ditahan (FT-109, FT-115, FT-256, FT-254) tidak boleh otomatis dimasukkan; FT-232 tetap di luar FT sebagai 节气 generik; FT-376/382/395 hanya unsur festival induk; duplikat historis tidak dirilis dua kali. Manifest mempertahankan keputusan register awal untuk jejak audit.
- Batas mutu: review ini terarah, bukan verifikasi historis/etnografis menyeluruh seluruh 635 rekaman. Dataset bukan rilis produksi. Prompt resmi, skema, master registry, batch historis, branch `main`, dan repo `mandarin_app` tidak diubah.
- Dokumen sumber status/log sebelumnya memiliki bagian historis yang belum sepenuhnya diselaraskan; checkpoint ini menjadi titik rujukan terbaru. README kandidat diperbarui agar tidak lagi menyebut hitungan lama 418/419.
- Validasi teknis dilakukan pada manifest dan delapan JSON: parse JSON berhasil; 635 baris/ID unik; 411 kandidat/ID unik; himpunan ID aktif cocok persis; metadata total dan SHA manifest cocok. Tidak ada hasil CI yang dijalankan sebagai bagian checkpoint ini.
- Pekerjaan yang belum selesai: 99 kandidat belum direview per ID; 5 kandidat masih perlu patch editorial; normalisasi penuh variasi field lama belum dilakukan; judul metadata nomor bagian JSON masih tidak konsisten; FT-286–290 belum dimulai.
- Langkah berikutnya yang paling konkret setelah instruksi pengguna: lanjutkan review sumber FT-286–290 dengan alur yang sama, tanpa menyentuh prompt resmi/skema/batch historis dan tanpa mengulang FT-001–285.
- Perubahan lokal: akses yang tersedia hanya menunjukkan isi branch GitHub; working tree lokal pengguna tidak dapat diperiksa. Tidak ada hasil percakapan review FT-281–285 yang tertinggal dari repo; semuanya telah tersimpan pada kandidat, manifest, README, dan log. Catatan serah-terima ini sedang ditambahkan dalam commit checkpoint.

## STATUS TERKINI — SUMBER KEBENARAN
- Blueprint induk: `docs/BLUEPRINT_INDUK.md` (arah jangka panjang, tahap, gerbang mutu, dan urutan prioritas).
- Branch kerja aktif: `audit-bagian3-v1.6-penanggalan-festival`.
- Repo kerja: `RuslanAlimuddin/budaya`.
- Repo `RuslanAlimuddin/mandarin_app` tetap hanya referensi baca-saja.
- Claude tidak lagi menjadi anggota alur kerja aktif. ChatGPT melanjutkan pekerjaan secara mandiri; hasil evaluasi Claude yang lama tetap dicatat sebagai riwayat.
- Prompt resmi tidak diubah tanpa persetujuan. Batch historis dipertahankan. Tidak ada merge ke `main` tanpa instruksi eksplisit.
- Prinsip efisiensi: tidak mengulang audit/batch yang sudah selesai kecuali ada temuan baru yang relevan.

### Review 58 entri KELUARKAN sementara — selesai 2026-12-21
- Laporan: `FT/REVIEW_REKAMAN_KELUARKAN_SEMENTARA_FT_080_463.md`.
- Hasil: 20 kembali ke PERTAHANKAN; 29 tetap di luar FT; 8 duplikat/relasi sangat mirip tidak dirilis terpisah; 1 ditahan untuk bukti tambahan (FT-254).
- FT-338 dikembalikan sebagai tradisi lintas komunitas yang terkait dengan China Fishing Festival. FT-463 tetap di luar FT sebagai ritual agraris; FT-254 menunggu bukti lokal yang lebih kuat.
- Total 130/635 rekaman telah memiliki catatan review sumber/rekaman: 31 bersyarat + 41 pertahankan sementara + 58 keluarkan sementara. Ini bukan verifikasi penuh semua 635 entri.
- Tidak ada batch historis atau prompt resmi diubah; belum ada perubahan data kurasi yang diterapkan.
- Usulan kurasi dan laporan review telah diselaraskan; manifest mempertahankan keputusan awal register serta mencatat rekomendasi hasil review. Tahap berikutnya adalah pemeriksaan konsistensi lintas dokumen/ID sebelum menyusun diff keluaran kurasi baru. Belum ada penerapan data.

### Review 41 entri PERTAHANKAN sementara — selesai 2026-12-21
- Laporan: `FT/REVIEW_REKAMAN_PERTAHANKAN_SEMENTARA_FT_266_413.md`.
- Seluruh 41 rekaman batch telah diperiksa dan sumber terarah dicatat. Hasil: 38 dipertahankan sebagai perayaan/pertemuan/pekan kuil komunal; 3 dipertahankan sebagai unsur penyerta festival induk (FT-376, FT-382, FT-395).
- Tidak ada rekomendasi pengeluaran dari 41 entri ini. Batas lokasi, kalender, siklus, dan peserta tercantum di laporan.
- Manifest kini mencatat 72/635 rekaman telah ditinjau sumbernya (31 bersyarat + 41 sementara dipertahankan). Ini belum berarti seluruh 635 entri diverifikasi penuh secara historis.
- Tahap berikutnya: tinjau 58 entri `KELUARKAN sementara` untuk menguji risiko salah keluarkan.

### Audit cakupan kategori FT — selesai 2026-12-19
- Register pusat: `FT/REGISTER_AUDIT_CAKUPAN_FT_001_635.md`, versi **v1.7 — BELUM FINAL**.
- Seluruh FT-001–635 kini memiliki keputusan cakupan: FT-001–213 dicatat individual; FT-214–635 dicatat melalui baris rentang/kelompok, dengan keputusan individual tambahan FT-249 dan FT-251–260.
- Konsistensi diperiksa: tidak ada ID terlewat. FT-001–213 memiliki 213 keputusan individual tanpa duplikasi. FT-214–635 mencakup 422 ID; satu baris duplikat FT-253 telah dibersihkan.
- FT-001–213: 182 PERTAHANKAN, 23 PERTAHANKAN bersyarat, 5 KELUARKAN sementara, 3 KELUARKAN.
- Enam kasus verifikasi khusus FT-085, FT-099, FT-116, FT-123, FT-137, dan FT-235 telah diputuskan dan diselaraskan dengan catatan relasi.
- Batas penting: register ini menyelesaikan klasifikasi kesesuaian kategori FT, bukan validasi ulang seluruh klaim historis/sumber primer untuk semua 635 entri. Tidak ada batch historis yang dihapus, dipindahkan, atau diubah.
- Langkah berikutnya: susun usulan perubahan data terpisah berdasarkan keputusan register; jangan menerapkan penghapusan/pemindahan sebelum rencana diperiksa dan disetujui.

### Posisi kategori
- Bagian 1 (CY/YY/GY/GE): dinyatakan memenuhi standar berdasarkan hasil evaluasi historis. Tidak perlu retest penuh.
- Bagian 2 (YU/ER/XH/MG): dinyatakan memenuhi standar; batch 01b memperoleh 22 DITERIMA, 3 PERLU PERBAIKAN, 0 DITOLAK. Tiga catatan minor dilaporkan ditangani saat kurasi; retest penuh tidak diperlukan.
- Bagian 3 (TK/FL/SM/FT): prompt v2.0 tersedia. Pekerjaan lanjutan telah berlangsung pada branch aktif; gunakan batch dan checkpoint terbaru sebagai titik lanjut, bukan langkah berikutnya yang tertulis dalam catatan 10 Desember.
- Audit relasi/duplikasi FT-001–340: 340 ID unik, 10 kelompok duplikasi/varian berkeyakinan tinggi, 1 relasi identitas yang sama dengan cakupan lokal, 47 relasi semantik, dan 8 kelompok relasi induk/lokal. Ini adalah audit relasi, bukan verifikasi ulang seluruh fakta sumber primer.
- Bagian 4 (kategori 13–16): belum dikembangkan dalam struktur kategori yang telah dikonfirmasi; direncanakan setelah Bagian 3 ditutup.

### Prioritas langsung
1. Tinjau draf `FT/USULAN_KURASI_DATA_FT_001_635.md` dan manifest `FT/MANIFEST_KURASI_FT_001_635_DRAF.csv`. Untuk 31 entri PERTAHANKAN bersyarat, rekaman batch dan sumber terarah kini sudah diperiksa seluruhnya. Lihat `FT/REVIEW_REKAMAN_BERSYARAT_FT_057_490.md`: 13 perlu koreksi wajib, 14 penajaman terbatas, 3 ditahan (FT-109, FT-115, FT-256), dan FT-232 perlu dikeluarkan sebagai objek generik 立春 (bukan festival spesifik). Setelah persetujuan, siapkan keluaran kurasi baru; jangan mengubah batch historis. Lihat `FT/REVIEW_REKAMAN_BERSYARAT_FT_057_490.md`. Setelah persetujuan, periksa hanya entri yang akan diubah/ditahan sebelum menyiapkan diff keluaran kurasi. Jangan mengubah batch historis.
2. Lanjutkan temuan Bagian 3 yang masih terbuka pada kategori TK/FL/SM; jangan mengulang audit relasi FT-001–FT-340 atau audit cakupan FT-001–635 tanpa temuan baru.
3. Setelah Bagian 3 benar-benar ditutup, rancang prompt dan uji kategori 13–16.
4. Jaga konsistensi blueprint, status, log, dan panduan serah-terima.
5. Siapkan rancangan indeks lintas kategori dan spesifikasi ekspor untuk aplikasi; repo mandarin_app tetap baca-saja.

---

# STATUS PROYEK — PERPUSTAKAAN BUDAYA MANDARIN

Terakhir diperbarui: 2026-12-10

## Tujuan dan batas repo
- Repo kerja: https://github.com/RuslanAlimuddin/budaya
- Repo aplikasi https://github.com/RuslanAlimuddin/mandarin_app hanya referensi baca-saja; tidak boleh diubah.
- Ikuti prompt kategori secara persis; jangan mengarang skema, sumber, asal-usul, atau atribusi.

## Prompt yang berlaku
- Acuan final Bagian 1: `prompt/PROMPT_BUDAYA_Bagian1_v1.3.md`; v1.3 menggantikan v1.2.
- Prompt Bagian 2 yang dipakai untuk batch 01b: `prompt/PROMPT_BUDAYA_Bagian2_v2.1.md` + BLOK UMUM v1.3. Aturan tambahan v2.2 kini tersedia di `prompt/PROMPT_BUDAYA_v2_2_tambahan.md`; Bagian 2 tetap lulus tanpa uji ulang penuh.
- Bagian 1 (CY, YY, GY, GE) dinyatakan lulus oleh Claude pada 2026-11-30: 13 DITERIMA, 2 PERLU PERBAIKAN, 0 DITOLAK. Dua koreksi GY dan penyesuaian kata_kunci GY dikerjakan Claude saat kurasi, tanpa mengulang batch.
- Bagian 2 (YU, ER, XH, MG): batch 01b dievaluasi Claude pada 2026-12-09: **22 DITERIMA, 3 PERLU PERBAIKAN, 0 DITOLAK**. Claude menyatakan Bagian 2 memenuhi standar; tiga koreksi minor ditangani Claude saat kurasi.

## CY — batch 01 dan 01b
- `CY/batch_01_hasil.json`: evaluasi Claude pertama menghasilkan 5 DITERIMA dan 5 PERLU PERBAIKAN; batch pertama belum lolos.
- `CY/batch_01b_hasil.json`: memakai 10 Hanzi yang sama.
- Evaluasi Claude terbaru: **10/10 DITERIMA**. Ketujuh pola kesalahan batch pertama dinyatakan hilang.
- Pemeriksaan Claude: struktur kolom sesuai prompt; jumlah pinyin sesuai Hanzi; tema valid; contoh memuat idiom; 38 kemunculan 不 dan 一 benar (bù/yī); catatan_bunyi null; sumber sesuai MODE ISI.
- Koreksi pemeriksaan pinyin yang sempat salah: suku kata yì pada karakter 意 bukan pelanggaran aturan 一.
- Catatan kurasi yang belum diterapkan: tema CY-003 (画蛇添足) akan ditangani Claude; asal-usul 半途而废 tetap kosong sampai sumbernya terverifikasi.
- Status CY: **BLOK UMUM dan C1 dinyatakan memenuhi standar**.

## Batch uji kategori lain — 5 entri per kategori
Batch awal dibuat dengan prompt v1.1 MODE ISI, masing-masing lima entri dari daftar pengguna:
- YY: `YY/batch_01_hasil.json` — 三个臭皮匠，顶个诸葛亮 / 一寸光阴一寸金 / 一分耕耘，一分收获 / 种瓜得瓜，种豆得豆 / 车到山前必有路.
- GY: `GY/batch_01_hasil.json` — 吃醋 / 拍马屁 / 走后门 / 开夜车 / 炒鱿鱼.
- GE: `GE/batch_01_hasil.json` — 学而时习之，不亦说乎 / 三人行，必有我师焉 / 己所不欲，勿施于人 / 知之为知之，不知为不知，是知也 / 上善若水.

### Pemeriksaan mesin setelah unggah
- Ketiga file berhasil diparse sebagai JSON dan masing-masing memiliki 5 entri dengan kategori/mode yang benar.
- Pinyin entri dan contoh diperiksa terhadap jumlah karakter Hanzi; dialog mini GY juga diperiksa.
- GE diperiksa ulang dan dilengkapi menjadi 3 contoh per entri sesuai minimum prompt.
- Tema menggunakan nilai dari daftar resmi; `catatan_bunyi` null; sumber sesuai MODE ISI.
- Pemeriksaan mesin bukan penilaian akhir atas kebenaran makna, kealamian, tata bahasa, asal-usul, atribusi, dan kualitas budaya.
- Status batch awal: **TERUNGGAH, MENUNGGU EVALUASI CLAUDE**.

### Uji ulang batch 01b dengan prompt v1.2
- `YY/batch_01b_hasil.json`, `GY/batch_01b_hasil.json`, dan `GE/batch_01b_hasil.json` dibuat dari lima Hanzi yang sama pada batch 01 masing-masing; tidak ada kategori atau Hanzi baru.
- YY memperbaiki padanan peribahasa yang tidak benar-benar sepadan, menambahkan pasangan/bentuk lengkap yang dikenal pada `versi_lain`, mengubah `pola_kalimat` menjadi struktur tata bahasa, dan membedakan pesan moral serta batas pemakaian.
- GY menghapus asal-usul yang tidak terverifikasi sebagai fakta, menguji pemisahan verba-objek, memperbaiki contoh pemisahan dan tanda baca dialog, serta mengosongkan `kata_kunci` yang tidak berasal dari ungkapan.
- GE mengganti contoh yang hanya mengulang kutipan dengan kalimat pemakaian modern, membedakan `makna`/`makna_lengkap`/`konteks`, dan memperbaiki catatan klasik termasuk bacaan 知 zhì = 智 serta konteks 子路.
- Pemeriksaan mesin pasca-unggah: ketiga JSON berhasil diparse; masing-masing 5 entri; seluruh kolom kategori ada; jumlah suku kata pinyin sesuai jumlah karakter Hanzi pada entri, contoh, dan dialog GY; tidak ada contoh yang hanya mengulang kutipan; semua contoh GE memuat ungkapan target.
- Pemeriksaan mesin belum menggantikan penilaian ahli atas kewajaran bahasa, ketepatan sejarah, dan tata bahasa pemisahan. **Status 01b: TERUNGGAH, MENUNGGU EVALUASI CLAUDE.**

## Status ringkas
| Kategori | Status |
|---|---|
| CY — batch 01 | Dievaluasi; belum lolos |
| CY — batch 01b | **10/10 DITERIMA; lulus standar** |
| YY — batch 01 | Tersimpan; menunggu evaluasi Claude |
| YY — batch 01b | **5/5 DITERIMA** |
| GY — batch 01 | Tersimpan; menunggu evaluasi Claude |
| GY — batch 01b | **3 DITERIMA; 2 PERLU PERBAIKAN saat kurasi Claude** |
| GE — batch 01 | Tersimpan; menunggu evaluasi Claude |
| GE — batch 01b | **5/5 DITERIMA** |
| YU — batch 01 | Evaluasi Claude: 4 DITERIMA, 1 PERLU PERBAIKAN |
| YU — batch 01b | **5/5 DITERIMA** |
| ER — batch 01 | Evaluasi Claude: 5 DITERIMA |
| ER — batch 01b | 4 DITERIMA, 1 PERLU PERBAIKAN (ER-001) |
| XH — batch 01 | Evaluasi Claude: 0 DITERIMA, 10 PERLU PERBAIKAN |
| XH — batch 01b | 9 DITERIMA, 1 PERLU PERBAIKAN (XH-002) |
| MG — batch 01 | Evaluasi Claude: 0 DITERIMA, 5 PERLU PERBAIKAN |
| MG — batch 01b | 4 DITERIMA, 1 PERLU PERBAIKAN (MG-002) |
| Kategori 9–12 | Prompt resmi tersedia; audit awal selesai, menunggu klarifikasi beberapa temuan sebelum batch uji |

## Langkah berikutnya
1. Minta klarifikasi/revisi prompt Bagian 3 atas temuan audit: jenis teka-teki angka TK dan jawaban `9999`; konsep `法治` klasik vs modern; serta konsistensi beberapa skema kolom.
2. Setelah prompt disepakati, jalankan batch uji 5 entri per kategori (TK, FL, SM, FT) sesuai instruksi resmi.
3. Jangan mengubah prompt resmi secara sepihak; jangan membuat batch sebelum klarifikasi teka-teki dan istilah filsafat selesai.
4. Bagian 2 dinyatakan memenuhi standar; tidak perlu uji ulang penuh.


## Bagian 1 — keputusan akhir Claude (2026-11-30)
- YY/GY/GE batch 01b: 13 DITERIMA, 2 PERLU PERBAIKAN, 0 DITOLAK. Claude menyatakan Bagian 1 memenuhi standar.
- YY: 5/5 diterima. Catatan YY-005: frasa tentang perahu perlu dimaknai sebagai perahu akan lurus dengan sendirinya.
- GE: 5/5 diterima.
- GY-001 s.d. GY-003 diterima. GY-004 开夜车 dan GY-005 炒鱿鱼 perlu koreksi saat kurasi. Claude juga akan mengisi kata_kunci GY yang sesuai.
- Tidak mengulang batch Bagian 1. Koreksi GY tersebut menjadi pekerjaan kurasi Claude.

## Bagian 2 — batch uji 01
- Prompt yang dipakai: BLOK UMUM v1.3 dari prompt/PROMPT_BUDAYA_Bagian1_v1.3.md, ditambah aturan dan blok kategori dari prompt/PROMPT_BUDAYA_Bagian2_Kategori_5-8.md.
- YU/batch_01_hasil.json: 5 fabel/cerita moral.
- ER/batch_01_hasil.json: 5 lagu/rima anak. Semua teks lagu dikosongkan karena versi teks atau status hak cipta belum dipastikan.
- XH/batch_01_hasil.json: 10 xiehouyu; dua jenis 谐音 mencantumkan pasangan bunyi, delapan lainnya menjelaskan perumpamaan.
- MG/batch_01_hasil.json: 5 lagu rakyat. Semua bait dikosongkan; status hak cipta ditandai hati-hati sesuai riwayat versi modern atau ketidakpastian versi populer.
- Pemeriksaan otomatis: 4 file valid JSON; jumlah entri tepat (YU 5, ER 5, XH 10, MG 5); contoh minimal 3 per entri; pinyin sesuai jumlah Hanzi; 不 dan 一 diperiksa; YU versi sederhana 5–8 kalimat; teks lagu kosong bila status bukan domain publik; kata_kunci minimal 2; tanda baca Indonesia diperiksa.
- Pemeriksaan mesin bukan validasi ahli. Kebenaran sumber, kewajaran kalimat, ketepatan cerita, permainan bunyi XH, dan status hak cipta tetap perlu ditinjau Claude.
- Status: TERUNGGAH, MENUNGGU EVALUASI CLAUDE.


## Bagian 2 — uji ulang batch 01b dengan prompt v2.1 (2026-11-30)
- Evaluasi Claude batch 01: 9 DITERIMA, 16 PERLU PERBAIKAN, 0 DITOLAK. Rincian: YU 4/1; ER 5/0; XH 0/10; MG 0/5.
- Prompt terbaru: `prompt/PROMPT_BUDAYA_Bagian2_v2.1.md`, dipakai bersama BLOK UMUM v1.3. Prompt v2.1 menggantikan prompt Bagian 2 versi sebelumnya.
- Dibuat berkas uji ulang dengan daftar Hanzi yang sama dan akhiran 01b; berkas batch 01 tidak ditimpa.
- YU: kutipan klasik diganti dengan baris naskah, penanggalan 《列子》 diberi catatan diperdebatkan, kata_sulit_klasik diisi 2–3 istilah, 叶公好龙 diklasifikasikan cerita_manusia.
- ER: tiga rima anonim tradisional diberi teks versi umum (maksimal 8 baris), pola bunyi dan gerak dibuat konkret; dua lagu modern/adaptasi tetap tanpa lirik.
- XH: arti harfiah dan terjemahan dua bagian diperbaiki; ketiga pasangan bunyi 谐音 dianalisis (舅/旧, 书/输, 青/清); contoh dan dialog diganti agar alami dan berbeda per entri.
- MG: makna dipisahkan dari status hak cipta; nama pengumpul/penggubah, tema, sejarah, ciri musik, dan penggunaan budaya ditata ulang; semua bait tetap null karena versi populer/aransemen tidak dipastikan bebas hak cipta.
- Pemeriksaan mesin pasca-unggah: JSON valid; jumlah entri tepat (YU 5, ER 5, XH 10, MG 5); minimal 3 contoh per entri; pinyin cocok dengan jumlah Hanzi pada bidang bertingkat yang diperiksa (pemisah —— tidak dihitung sebagai suku kata); YU versi sederhana 5–8 kalimat; ER maksimal 8 baris; tema berasal dari enum prompt; tidak ada bait MG dengan status hak cipta meragukan.
- Pemeriksaan otomatis tidak membuktikan kebenaran sumber, kelaziman versi lisan, analisis homofon, fakta musik, atau status hak cipta. Seluruh 25 entri menunggu evaluasi Claude.
- File: `YU/batch_01b_hasil.json`, `ER/batch_01b_hasil.json`, `XH/batch_01b_hasil.json`, `MG/batch_01b_hasil.json`.
- Commit berkas: YU `0748a84afa7b29687222cb950ca8b3eeb08b42d2`; ER `4be82f6deb50f91197d0ee3d66b146c3bfc4b2fa`; XH `19bb4e4ce5f7f596af88063692cf202344035659`; MG `1cec2691c936d2de03756a462470d9ffd7ac1af1`.
- Status: **TERUNGGAH, MENUNGGU EVALUASI CLAUDE**.


## Bagian 2 — keputusan evaluasi batch 01b (2026-12-09)
- Hasil Claude: **22 DITERIMA, 3 PERLU PERBAIKAN, 0 DITOLAK** dari 25 entri. Perbandingan batch 01: 9 diterima, 16 perlu perbaikan. Kategori: YU 5/5 diterima; ER 4 diterima + ER-001 revisi; XH 9 diterima + XH-002 revisi; MG 4 diterima + MG-002 revisi.
- Claude menyatakan **Bagian 2 memenuhi standar**. Tiga koreksi minor akan ditangani Claude saat kurasi, tidak perlu uji ulang penuh.
- Koreksi: ER-001 ringkasan tidak boleh menyebut kucing karena empat baris versi yang digunakan tidak memuatnya; XH-002 transliterasi Kong Fuzi/Konfusius dan contoh ketiga harus diperbaiki; MG-002 atribusi 王洛宾 diragukan dan perlu null kecuali terverifikasi.
- Pola kecil untuk prompt v2.2: cegah boilerplate/komentar meta dan salinan catatan antar-entri; atribusi tokoh hanya jika yakin; transliterasi nama diperiksa; aturan chengyu_terkait untuk YU dan kata_kunci agar tidak diisi kata dasar HSK 1–3; pastikan kolom Indonesia tidak berisi Mandarin; contoh harus berupa pemakaian alami, bukan definisi.
- Catatan evaluasi lain: makna XH-001 dan XH-002 masih perlu Indonesia; beberapa contoh XH-003 dan MG-002 bernada definisi. Ini dicatat untuk kurasi minor.
- Keputusan copyright: tidak ada lirik/bait yang berstatus berhak cipta yang disalin; 两只老虎, 数鸭子, 敖包相会, 在那遥远的地方 tidak dikutip.
- Tahap berikutnya: tunggu prompt Bagian 2 v2.2 dan prompt Bagian 3 kategori 9–12 dari Claude. Kategori Bagian 3: 谜语, 中国哲学, 吉祥文化, 传统节日. Sebelum batch, audit aturan verifikasi teka-teki, atribusi filsafat, dan tanggal festival. Jangan mulai batch Bagian 3 tanpa prompt resmi.
- Batch 01b tetap menjadi hasil uji yang dinilai: YU/batch_01b_hasil.json, ER/batch_01b_hasil.json, XH/batch_01b_hasil.json, MG/batch_01b_hasil.json.


## Audit prompt Bagian 3 dan aturan v2.2 — 2026-12-10
- Dua artefak diterima di branch `main`: `prompt/PROMPT_BUDAYA_v2_2_tambahan.md` (blob `a1ababfda339e5c0b37499c072e6c57f45f815bd`) dan `prompt/PROMPT_BUDAYA_Bagian3_v1_0.md` (blob `6087ba5e589ffac81d7721769edc636c6b9ec8b3`). Keduanya dibaca penuh; BLOK UMUM v1.3 juga diperiksa sebagai dependensi.
- Aturan v2.2 poin 11–18 dinilai konsisten dan layak diterapkan. Bagian 2 tetap lulus tanpa uji ulang penuh; aturan ini menjadi pedoman kurasi dan wajib diterapkan pada Bagian 3/4.
- Struktur Bagian 3 secara umum kuat: empat kategori TK/FL/SM/FT, lima entri per batch, tema 28 nilai, dan aturan verifikasi khusus. Namun batch belum boleh dibuat sebelum beberapa isu diklarifikasi.
- Temuan TK: daftar enam jenis belum mencakup 数字谜 (teka-teki angka), padahal daftar uji memakai `9999`. Jawaban acuan `久而久之` tidak dibuktikan oleh prompt. Sumber teka-teki angka yang ditemukan mencatat `9999` sebagai `万无一失` dalam konteks `10000-1=9999`; ini menunjukkan jawaban perlu sumber dan logika eksplisit, bukan dipaksakan. Pertimbangkan menambah 数字谜 sebagai jenis atau mengganti soal dengan 谐音谜 yang benar-benar homofonik.
- Temuan FL: `法治（法家）` harus membedakan konsep klasik 法家 dari pengertian modern rule of law; jangan menyamakan keduanya tanpa penjelasan historis.
- Temuan skema: `kitab_sumber` FL sebaiknya mengizinkan null bila sumber tidak diketahui; status `tidak_pasti` tidak seharusnya memaksa objek kosong yang tampak seperti atribusi. `jawaban` TK perlu aturan tipe eksplisit (objek untuk jenis berjawaban, null untuk 绕口令/对联). `tanggal_lunar` FT perlu contoh/validasi format yang tidak ambigu.
- Temuan hak cipta/epistemik: kutipan teks klasik dapat domain publik, tetapi terjemahan modern tetap dapat dilindungi; terjemahan harus orisinal. Legenda dan kepercayaan populer perlu tetap ditandai sebagai versi/kepercayaan, bukan fakta universal.
- Keputusan: audit awal selesai, prompt resmi tidak diubah. Minta klarifikasi sebelum batch uji Bagian 3. Repo `mandarin_app` tetap baca-saja.


### Rekonsiliasi dokumen kurasi FT — 2026-12-21
- Laporan 58 entri dan usulan kurasi diselaraskan. Bagian duplikat diperbaiki menjadi 8 ID (bukan 7).
- Perlakuan hasil review: 20 kembali ke PERTAHANKAN; 29 tetap di luar FT; 8 duplikat/relasi tidak dirilis terpisah; FT-254 ditahan.
- Manifest tetap menyimpan status keputusan awal register KELUARKAN sementara untuk jejak audit, sedangkan proposed_action dan source_record_review merekam hasil pemeriksaan aktual.
- Tidak ada batch historis, prompt resmi, master registry, atau branch main diubah. Belum ada keluaran kurasi baru yang dibuat.


### Usulan patch editorial FT — 2026-12-21
- Dokumen baru: `FT/USULAN_PATCH_KURASI_FT_92_ENTRI.md`, berisi instruksi editorial per ID untuk 92 entri yang sudah melalui review (31 bersyarat, 20 dikembalikan, 41 sementara).
- Tiga entri dari kelompok bersyarat tetap ditahan (FT-109, FT-115, FT-256); FT-254 juga tetap ditahan dari rekonsiliasi 58 entri, di luar cakupan 92. FT-232 tidak dirilis sebagai festival generik. FT-376, FT-382, FT-395 hanya dipertahankan sebagai unsur festival induk.
- Proposal belum diterapkan. Batch historis tetap arsip, 29 entri tetap di luar FT, 8 relasi/duplikat tidak dirilis terpisah. Belum ada keluaran data kurasi final.
- Tahap berikutnya menunggu persetujuan pengguna terhadap arah patch editorial; setelah itu baru disusun keluaran kurasi baru beserta diff dan validasi.


### Baseline kandidat kurasi FT v1 — 2026-12-21
- Keluaran kandidat baru berada di `FT/kurasi_v1/`: 8 JSON bagian (total 420 rekaman) dan `MANIFEST_KANDIDAT_FT_V1.csv` (635 ID).
- 420 kandidat terdiri dari 332 entri status PERTAHANKAN awal yang belum ditinjau per ID, 27 hasil review bersyarat yang masih perlu patch editorial, 20 entri yang dikembalikan ke PERTAHANKAN, dan 41 entri yang dipertahankan dengan batasan.
- 215 ID tidak masuk kandidat: 173 belum ditinjau per ID dan tetap dikecualikan sementara dari keluaran; 29 tetap di luar FT; 8 duplikat/relasi; 4 ditahan; 1 objek generik 立春 dikeluarkan dari FT.
- Validasi ID: 420/420 cocok dengan manifest kandidat, tanpa duplikat atau selisih; manifest mencakup 635 ID.
- Teks rekaman belum diedit. Status ini hanya baseline kandidat untuk pemeriksaan; jangan dipakai sebagai data produksi sebelum patch editorial diterapkan dan divalidasi.
- Batch historis, prompt resmi, master registry, dan branch `main` tetap tidak disentuh.

### Penerapan catatan editorial kandidat FT — 2026-12-21
- Catatan pembatasan editorial diterapkan pada 88 rekaman di `FT/kurasi_v1/`: 27 bersyarat, 20 dikembalikan, dan 41 dengan batas cakupan.
- Validasi: 420 rekaman, 420 ID unik, cocok persis dengan manifest kandidat; 88/88 ID sasaran memiliki catatan; empat ID ditahan dan FT-232 tetap di luar dataset.
- FT-376, FT-382, FT-395 diberi penanda unsur festival, bukan festival mandiri.
- Ini belum merupakan penulisan ulang penuh semua field isi; 332 kandidat awal belum ditinjau per ID. Dataset tetap kandidat kerja, bukan data produksi.
- Anomali field `conto例` pada FT-413 terdeteksi dan sengaja belum dinormalisasi.
- Batch historis, prompt resmi, master registry, dan branch `main` tidak diubah.

### Penyelarasan deskripsi utama 88 kandidat FT — 2026-12-21
- Ringkasan batas editorial dari field `catatan` diselaraskan ke field `makna` pada 88 rekaman (27 + 20 + 41), tanpa menambah klaim baru.
- Validasi: total 420, ID unik, sesuai manifest; 88/88 memiliki ringkasan batas; FT-109, FT-115, FT-256, FT-254, FT-232 tetap di luar kandidat.
- FT-376, FT-382, FT-395 tetap secara eksplisit ditandai sebagai unsur festival, bukan festival mandiri.
- Belum dilakukan penyuntingan penuh field asal-usul, adat dan kegiatan, makanan khas, dan variasi daerah; 332 kandidat awal belum ditinjau satu per satu. Dataset tetap kandidat, bukan produksi.
- Anomali `conto例` pada FT-413 belum dinormalisasi. Batch historis, prompt resmi, master registry, dan branch `main` tidak diubah.

### Koreksi kegiatan dan variasi lokal kandidat FT — 2026-12-21
- Koreksi terarah pada 15 rekaman kandidat, terutama batas peserta ritual, perbedaan praktik rumah tangga/klan, dua periode festival lokal, dan status tradisi sebagai unsur festival.
- Lima rekaman (FT-252, FT-264, FT-266, FT-267, FT-268) diselaraskan ke struktur objek `kegiatan`/ `daerah`.
- Validasi dataset: 420 rekaman unik, cocok dengan 420 kandidat manifest; ID yang ditahan/dikeluarkan tetap tidak masuk.
- Masih ada 26 rekaman lama FT-226–FT-270 dengan struktur kegiatan berupa string dan typo `conto例` pada FT-413. Belum dinormalisasi pada tahap ini. 332 kandidat awal belum diverifikasi per ID; dataset belum siap produksi.

### Koreksi terarah lanjutan — 2026-12-21
- 14 rekaman tambahan telah diselaraskan pada kegiatan dan variasi daerah: FT-092, FT-116, FT-137, FT-138, FT-139, FT-163, FT-172, FT-180, FT-206, FT-211, FT-284, FT-307, FT-309, FT-334.
- Validasi dataset: 420 rekaman unik; 420 kandidat sesuai manifest; tidak ada duplikasi atau ID yang ditahan/dikeluarkan dalam kandidat.
- Pekerjaan masih berupa koreksi terarah, bukan verifikasi menyeluruh seluruh klaim. Sebanyak 332 kandidat awal belum diverifikasi per ID; dataset belum siap produksi.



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

### Normalisasi anomali skema FT-413 — 2026-12-21
- Field typo `conto例` yang kosong dihapus; field standar `contoh` tetap dipertahankan.
- Pemeriksaan lanjutan FT-348–350 dan FT-371–412 tidak menghasilkan koreksi tambahan yang perlu diterapkan; data yang ada sudah memuat pembatasan cakupan yang diperlukan.
- Perubahan terbatas pada satu field kosong; dataset tetap kandidat kerja, bukan rilis produksi.

### Review sumber terarah FT-001–005 — 2026-12-21
- Lima kandidat awal telah diperiksa terhadap rekaman batch dan sumber pemerintah/ICH/akademis yang relevan.
- Hasil: kelimanya tetap dipertahankan tanpa patch editorial; batas penting tentang legenda, asal-usul multi-teori, kalender, dan variasi lokal sudah tercermin dalam data.
- Manifest menandai lima ID sebagai `MASUK_KANDIDAT_SETELAH_REVIEW`.
- Review ini terarah dan tidak sama dengan verifikasi menyeluruh seluruh klaim sejarah atau seluruh referensi.


### Review sumber FT-026–FT-030 — 2026-12-21
- FT-026: perbedaan tanggal antar-sumber 刀杆节 diperjelas; tanggal Diantan tidak digeneralisasi.
- FT-027: diverifikasi secara terarah; tidak perlu patch substantif.
- FT-028: cakupan 牛王节 dipersempit pada komunitas Gelao terdokumentasi di Renhuai/Zunyi.
- FT-029: diverifikasi; kalender Hijriah 1 Syawal dibedakan dari kalender lunar Tiongkok.
- FT-030: durasi dikoreksi menjadi 3–9 hari dan urutan perayaan antardesa dicatat sesuai ICH nasional.
- Lima ID telah ditandai selesai direview di manifest. Dataset kandidat tetap 420 entri dan bukan rilis produksi.


### Review sumber FT-031–FT-035 — 2026-12-21
- FT-031: 三朵节 pada lunar 二月初八 dikonfirmasi; praktik penghormatan Sanduo pada waktu lain dibedakan.
- FT-032: cakupan waktu dan durasi 矻扎扎节 diperjelas menurut Yuanyang dan kelompok Nuobi Yuanjiang.
- FT-033: jadwal Pu'er, tanggal Cangyuan, dan tradisi desa yang mengikuti panen dibedakan.
- FT-034: 葫芦节 diperjelas sebagai festival resmi Lancang yang ditetapkan 1992 dan dijadwalkan 8–10 April sejak 2006.
- FT-035: praktik 大十五节 khusus Pumi Ninglang dan urutan tanggal lunar dikonfirmasi.
- Kelima ID telah ditandai selesai direview di manifest. Dataset kandidat tetap 420 entri dan bukan rilis produksi.


### Review sumber FT-036–FT-040 — 2026-12-21
- FT-036: tanggal, durasi, kegiatan komunal, dan cakupan komunitas Nu 丙中洛乡 dikonfirmasi.
- FT-037: struktur festival Jino dan perbedaan jadwal tradisional antardesa dengan jadwal modern 6–8 Februari dikonfirmasi.
- FT-038: perbedaan sumber tentang frekuensi pelaksanaan (umumnya tiga tahunan vs tiga kali dalam sepuluh tahun) dicatat di kandidat; tidak diseragamkan.
- FT-039: tanggal lunar 五月二十九 dan wilayah inti komunitas Yao kawasan Hongshui dikonfirmasi.
- FT-040: perbedaan kalender lokal 下南 (辰日) dan 上南/中南 (亥日) dikonfirmasi.
- Hanya FT-038 menerima koreksi editorial. Kelima ID selesai direview; dataset kandidat tetap 420 entri dan bukan rilis produksi.
- Pemeriksaan bersifat terarah, bukan verifikasi menyeluruh seluruh klaim sejarah/etnografi.


### Review sumber FT-041–FT-045 — 2026-12-21
- FT-041: variasi tanggal 吃新节 di Anshun/Pingba/Puding dan Longlin diperjelas.
- FT-042: perbedaan sumber tentang musim semi dan awal Juni dibedakan sebagai konteks tradisional dan kontemporer.
- FT-043: maklumat 1635 pada lunar 十月十三 dibedakan dari penetapan 3 Desember sebagai peringatan modern pada 1989; asal-usul kandidat dikoreksi.
- FT-044: tanggal pilihan pertengahan–akhir bulan lunar kelima dan cakupan Nehe dikonfirmasi.
- FT-045: hari festival sekitar lunar 五月十五 dibedakan dari 乌日贡大会 modern yang berlangsung bergilir empat tahunan.
- Hanya FT-041 dan FT-042 menerima koreksi editorial. Kelima ID selesai direview; dataset kandidat tetap 420 entri dan bukan rilis produksi.
- Pemeriksaan bersifat terarah, bukan verifikasi menyeluruh seluruh klaim sejarah/etnografi.


### Review sumber FT-046–FT-050 — 2026-12-21
- FT-046: tanggal 哈节 berbeda menurut desa; tidak diseragamkan.
- FT-047: kalender Paskah Ortodoks dan durasi sekitar satu minggu diperjelas.
- FT-048: rangkaian 纳顿节 63 hari dan pergiliran lebih dari 70 desa dikonfirmasi.
- FT-049: identitas 柳蒿芽 dan jadwal satu hari Minggu akhir Mei/awal Juni dikonfirmasi.
- FT-050: pemulihan 2017 dan jadwal minggu kedua Juni di Minghua, Sunan dikonfirmasi.
- Hanya FT-047 menerima koreksi editorial; seluruh lima ID selesai direview.
- Pemeriksaan sumber terarah, bukan verifikasi menyeluruh seluruh klaim sejarah/etnografi.


### Review sumber FT-051–FT-055 — 2026-12-21
- FT-051: cakupan 侬峒节 berbasis 峒, musim semi/gugur, dan variasi jadwal dikonfirmasi.
- FT-052: cakupan komunitas Miao Xiushan serta aturan 羊马节 pada hari 午/未 setelah 报菜节 dikonfirmasi.
- FT-053: awal hari ketujuh setelah Qingming dan durasi tiga hari dikonfirmasi.
- FT-054: perbedaan penjelasan asal-usul 撒班 pada sumber nasional dan dokumen perluasan Qitai dinyatakan secara eksplisit; kandidat dikoreksi.
- FT-055: lokasi Gyantse dan periode 藏历四月十日至二十八日 dikonfirmasi.
- Hanya FT-054 menerima koreksi editorial; seluruh lima ID selesai direview.
- Pemeriksaan sumber terarah, bukan verifikasi menyeluruh seluruh klaim sejarah/etnografi.


### Review sumber FT-056–FT-060 — 2026-12-21
- FT-056: variasi jadwal, skala desa, dan partisipasi 萨玛节 dikonfirmasi.
- FT-057: patch sebelumnya diperiksa; duplikasi catatan batas cakupan dibersihkan.
- FT-058: cakupan proyek ICH dibatasi pada Jingning, Zhejiang; klaim rincian Fujian yang belum didukung sumber proyek dihapus.
- FT-059: tanggal 23–25 bulan lunar keempat dan rute utama di Dali diperjelas.
- FT-060: urutan kegiatan tradisional dan rentang tanggal tradisional dibedakan dari festival publik Nujiang 20–22 Desember.
- Kelima ID selesai direview. Pemeriksaan terarah, bukan verifikasi menyeluruh seluruh klaim sejarah/etnografi.


### Review sumber FT-061–FT-065 — 2026-12-21
- FT-061: perpindahan Xibe tahun 1764, tanggal lunar 四月十八, dan kegiatan peringatan dikonfirmasi.
- FT-062: cakupan Suining, kepulangan perempuan menikah, 祭女祖, 祭狗祭牛, 黑饭 dan 糍粑 dikonfirmasi; rincian kegiatan diselaraskan.
- FT-063: jadwal lunar, lomba tiga hari, dan konstruksi perahu dari tiga batang pohon besar dikonfirmasi.
- FT-064: jadwal Pingbian, persiapan tiang, orientasi timur, dan empat tahap ritual diperjelas.
- FT-065: jadwal Wayaocun dan praktik penutupan khusus pasangan lama menikah yang belum memiliki anak diperjelas.
- Kelima ID selesai direview. Pemeriksaan terarah, bukan verifikasi menyeluruh seluruh klaim sejarah/etnografi.


### Review sumber FT-066–FT-070 — 2026-12-21
- FT-066: 库史 sebagai perayaan leluhur masyarakat Yi dan pemilihan hari baik sekitar November dikonfirmasi.
- FT-067: perbedaan kalender Yuanyang dan Yuanjiang serta variasi durasi 十月年 diperjelas.
- FT-068: cakupan Fulu, Sanjiang, 三月初三 dan struktur pertandingan抢花炮 diperinci.
- FT-069: 米阔勒 di Morgele pada Mei serta rangkaian kerja peternakan dikonfirmasi.
- FT-070: 卯节 sebagai perayaan empat giliran menurut kalender Shui dan hari 卯 diperjelas.
- Kelima ID selesai direview. Pemeriksaan terarah, bukan verifikasi menyeluruh seluruh klaim sejarah/etnografi.

### Review sumber FT-071–FT-075 — 2026-12-21
- FT-071: tanggal tradisional 女儿会 diperjelas menjadi lunar 七月十二; praktik perjodohan lokal dibedakan dari acara modern.
- FT-072: review terdahulu direkonsiliasi; tidak ada patch baru.
- FT-073: konflik sumber antara lunar 六月初八 dan 8 Juni Masehi dicatat; tanggal tidak diseragamkan.
- FT-074: lunar 六月初六 dan pertemuan nyanyian lintas etnis dikonfirmasi; tidak perlu patch.
- FT-075: rentang 六月初一至初六 dikonfirmasi; perbedaan cara menghitung durasi rangkaian dijelaskan.
- Perubahan JSON kandidat hanya pada FT-071 dan FT-075. Kelima ID selesai direview; dataset kandidat tetap 420 entri.
- Pemeriksaan bersifat terarah, bukan verifikasi menyeluruh seluruh klaim sejarah/etnografi.

### Review sumber FT-076–FT-080 — 2026-12-21
- FT-076: contoh 'merayakan panen' diperbaiki menjadi doa agar panen melimpah; tanggal dan kegiatan lokal Hefeng dikonfirmasi.
- FT-077: 立秋 sebagai penanda waktu dan kegiatan komunal Miao Xiangxi dikonfirmasi; tidak perlu patch.
- FT-078: pinyin nama 蚂虫另 dikoreksi menjadi mǎ guǎi; sumber ICH menjelaskan karakter khusus 虫另 dibaca guǎi.
- FT-079: hari utama 正月十一 dan tiga kelompok kegiatan festival dikonfirmasi; kisah asal-usul tetap diperlakukan sebagai legenda.
- FT-080: tanggal Xiangshan diperinci per bagian 开洋/谢洋, variasi lokasi dibedakan, nama 院夼村 diperbaiki, dan duplikasi catatan dihapus.
- Perubahan JSON kandidat hanya pada FT-076, FT-078, dan FT-080. Kelima ID selesai direview; dataset kandidat tetap 420 entri.
- Pemeriksaan bersifat terarah, bukan verifikasi menyeluruh seluruh klaim sejarah/etnografi.

### Review sumber FT-081–FT-085 — 2026-12-21
- FT-081: tradisi Qiang di Xihu/Hexi, tanggal inti 五月初五, peran perempuan dan paman ibu dikonfirmasi; tidak perlu patch JSON.
- FT-082: rentang sembilan hari setelah 霜降 dan cakupan lima kabupaten Guangxi dikonfirmasi; tidak perlu patch JSON.
- FT-083: tanggal standar Luocheng 八月十五 sejak 1983 dan variasi historis/regional dikonfirmasi; tidak perlu patch JSON.
- FT-084: Tujia Nian sehari sebelum Tahun Baru Han; 腊月廿九/廿八 mengikuti panjang bulan, dan skala 摆手 berbeda antardesa; tidak perlu patch JSON.
- FT-085: bukti Gelao dan Mulao sama-sama ditemukan; hubungan tradisi serta lokasi Gelao belum cukup jelas. Status diubah menjadi DITAHAN_BUKTI_TAMBAHAN dan tetap tidak masuk kandidat. Kesimpulan lama bahwa atribusi Gelao pasti salah ditarik kembali.
- Tidak ada perubahan JSON kandidat; jumlah kandidat tetap 420. Pemeriksaan bersifat terarah.

### Review sumber FT-086–FT-090 — 2026-12-21
- FT-086: patch cakupan terdahulu direkonsiliasi; perayaan komunal dibedakan dari kerja pertanian rutin.
- FT-087: rentang 六月十七至二十五 dikonfirmasi; batas peserta ritual inti (laki-laki dan perempuan muda belum menikah) ditambahkan.
- FT-088: tanggal 十月十六 dikonfirmasi; 大歌堂 (3 hari, tiap 3/5 tahun) dibedakan dari 小歌堂 (1 hari, tiap 2/3 tahun).
- FT-089: rangkaian 坡会 Rongshui 正月初三至十七 dikonfirmasi; tidak perlu patch.
- FT-090: 三月初三 dikonfirmasi; pusat tradisi di Changjiang/Dongfang dibedakan dari lokasi proyek ICH Wuzhishan.
- Perubahan JSON pada FT-087, FT-088, FT-090; dataset tetap 420 kandidat. Pemeriksaan terarah.

### Review sumber FT-091–FT-095 — 2026-12-21

FT-091 诺茹孜节: ICH nasional mengonfirmasi awal tahun pada 21/22 Maret saat ekuinoks, tata cara tradisional sekitar dua minggu, hidangan tujuh bahan, kunjungan antarkampung, doa 巴塔, dan kegiatan komunitas. Kandidat diperjelas tentang durasi tradisional. FT-092 祭寨神林: rekonsiliasi review terdahulu; tetap sebagai komponen 昂玛突节, bukan festival mandiri, dengan variasi desa dan praktik Habo dibatasi. FT-093 仡佬毛龙节: keputusan register KELUARKAN dikoreksi setelah pemeriksaan ICH nasional dan sumber pemerintah Tongren. ICH mencatat proyek ini sebagai tradisi 民俗 Gelao Shiqian yang aktif pada 元宵节; pemerintah Tongren juga mendokumentasikan acara publik kabupaten tahunan 正月十一 dengan parade kelompok dari berbagai desa. Entri dikembalikan ke kandidat sebagai festival lokal Shiqian, dengan tanggal praktik desa dibedakan dari acara kabupaten modern. FT-094 侗族月也: ICH nasional mengonfirmasi kunjungan kolektif antardesa Dong, umumnya pada bulan lunar pertama dan kedelapan, durasi tiga sampai lima hari; tidak perlu patch. FT-095 成吉思汗祭典: ICH nasional mengonfirmasi ritual mausoleum harian dan lebih dari 60 upacara khusus setahun; tetap di luar FT karena bukan satu festival komunal tahunan. Perubahan JSON kandidat: FT-091 diperjelas tentang durasi tradisional dua minggu; FT-093 dikembalikan sebagai kandidat dengan batas cakupan dan pemisahan jadwal desa/kabupaten. FT-092/094 tidak memerlukan patch tambahan; FT-095 tetap di luar kandidat. Pemeriksaan bersifat terarah, bukan verifikasi menyeluruh seluruh klaim sejarah/etnografi.


## Review sumber FT-096–100 — 2026-12-21
- Selesai: FT-096–FT-100 diperiksa terhadap batch sumber dan rujukan resmi.
- Hasil: FT-096, FT-097, FT-098 dipertahankan; FT-099 tetap pada hasil review bersyarat sebelumnya; FT-100 tetap di luar FT setelah review individual.
- Tidak ada perubahan pada kandidat JSON bagian 02 dalam tahap ini; empat baris manifest diperbarui (FT-096, FT-097, FT-098, FT-100).
- Total kandidat tetap 421; review FT-001–100 selesai secara terarah, bukan verifikasi menyeluruh seluruh fakta historis.


## Review sumber FT-101–105 — 2026-12-21
- Selesai: FT-101–FT-105 diperiksa terhadap rekaman batch dan rujukan ICH/pemerintah/akademis yang tersedia.
- Hasil: kelima entri dipertahankan. FT-101 diperjelas berdasarkan sumber lokal Mojiang tentang pemulangan genderang, ritual dan durasi 3–5 hari; FT-105 diperjelas untuk membedakan kalender ICH dari variasi kalender Lahu setempat. FT-102–104 tidak memerlukan patch isi.
- Kandidat JSON bagian 02 dan manifest diperbarui; README dan catatan proyek ikut diperbarui. Jumlah kandidat tidak berubah.


## Review sumber FT-106–110 — 2026-12-21
- Selesai: pemeriksaan sumber FT-106–110.
- Hasil: FT-106, FT-107, FT-108, FT-110 dipertahankan; FT-109 tetap ditahan pending bukti tambahan.
- Patch isi: FT-106 diperjelas pada tanggal kalender Tibet; FT-108 ditambah detail persembahan dan pertemuan burung; FT-110 membedakan masa retret biara dari festival rakyat. FT-107 tidak memerlukan patch isi.
- Manifest mencatat empat review selesai; status tahan FT-109 tidak diubah. Jumlah kandidat aktif tetap 421.


## Review FT-111–115 — 2026-12-21
- FT-111 dan FT-114: hasil review bersyarat terdahulu telah direkonsiliasi dengan isi kandidat yang sudah diperbaiki.
- FT-112: diperiksa dan dipertahankan; lokasi pertemuan, kalender, dan legenda asal-usul diperjelas.
- FT-113: tetap di luar FT.
- FT-115: tetap ditahan karena belum ada bukti struktur festival komunal.
- Jumlah kandidat aktif tidak berubah: 421.


### Review sumber FT-116–120 — 2026-12-21
- Selesai: FT-116–FT-120 diperiksa atau direkonsiliasi terhadap review terdahulu.
- FT-116 dan FT-120: hasil review bersyarat sebelumnya telah diterapkan pada isi kandidat.
- FT-117–119: dipertahankan setelah pemeriksaan kalender ICH, sumber NEAC, dan sumber budaya; tidak diperlukan patch isi.
- Manifest dan catatan kerja diperbarui; total kandidat aktif tetap 421.


### Review sumber FT-121–125 — 2026-12-21
- Selesai: pemeriksaan sumber FT-121–125.
- FT-121 dan FT-122 dipertahankan berdasarkan NEAC tanpa perubahan isi.
- FT-123 tetap di luar FT; hasil review cakupan sebelumnya tidak berubah.
- FT-124 diperjelas mengenai beberapa versi asal-usul dan perkembangan lokasi pasar.
- FT-125 dipersempit ke komunitas Tanhua, Dayao; festival lokal di Bendantshan tidak disamakan tanpa bukti.
- Total kandidat aktif tetap 421.


### Review sumber FT-126–130 — 2026-12-21
- Selesai: pemeriksaan sumber FT-126–130.
- FT-126–127: tanggal serta masa雨安居 dibedakan; rincian Deang tidak digeneralisasi ke Dai.
- FT-128: nama diselaraskan menjadi珠拉格乃日（马奶节） dan ruang lingkup kalender dibatasi ke Hanggin Banner.
- FT-129–130: tanggal kalender Tibet dan praktik komunal didukung sumber budaya/pemerintah.
- Total kandidat aktif tetap 421.


### Review sumber FT-131–135 — 2026-12-21
- Selesai: pemeriksaan FT-131–135.
- FT-131: ruang lingkup tradisi赛装节 dibatasi pada直苴村, Yongren.
- FT-132: review lama direkonsiliasi; ritual sakral密枝林 tetap dibedakan dari festival publik desa.
- FT-133: 百种节 dan农夫节 diperlakukan sebagai dua nama untuk tradisi yang sama.
- FT-134: nama dikoreksi menjadi桑衎新年（桑衎比迈） dan variasi regional/tanggal diperjelas.
- FT-135: tanggal dan praktik dibatasi pada komunitas Yi Qiu bei.
- Total kandidat aktif tetap 421.


## Pembaruan 2026-12-21 — Review kandidat FT-136–140
Review sumber terarah FT-136–140 selesai. FT-136, FT-138, dan FT-140 dipertahankan dengan batas kalender/lokasi yang dijelaskan. FT-137 diperjelas pada perbedaan tanggal tradisional dan rentang penyelenggaraan modern. FT-139 menerima koreksi kalender penting: 公祭 resmi Tianshui pada 22 Juni dipisahkan dari 民祭/庙会 musim semi pada bulan pertama lunar. Manifest dan log diperbarui; batch historis tetap tidak diubah. Dataset masih kandidat kerja, bukan rilis produksi.


## Pembaruan 2026-12-21 — Review kandidat FT-141–145
Review sumber terarah FT-141–145 selesai. FT-141–145 dipertahankan sebagai kandidat; koreksi utama adalah frekuensi公祭炎帝陵 yang tidak boleh diasumsikan tahunan dan pemisahan jadwal historis/kontemporer pada丫髻山庙会. Periode春香/秋香妙峰山 dan perbedaan公祭/民祭黄帝陵 juga diperjelas. Manifest, README, dan log diperbarui; batch historis tetap tidak diubah. Dataset masih kandidat kerja, bukan rilis produksi.


## Pembaruan 2026-12-21 — Review kandidat FT-146–150
Review sumber terarah FT-146–150 selesai. Kelima entri dipertahankan sebagai kandidat. Koreksi penting: frekuensi武当山庙会 masih memiliki perbedaan redaksi antara sumber ICH nasional dan Provinsi Hubei, sehingga belum dipastikan; jadwal historis龙华庙会 dan秦淮灯会 dibedakan dari penyelenggaraan modern; jadwal tradisional豫园灯会 dibedakan dari perluasan edisi 2026. Manifest, README, dan log diperbarui; batch historis tetap tidak diubah. Dataset masih kandidat kerja, bukan rilis produksi.


## Pembaruan 2026-12-21 — Review kandidat FT-151–155
Review sumber terarah FT-151–155 selesai. Kelima entri dipertahankan sebagai kandidat. Perbaikan utama: sejarah dan tanggal tradisional青羊宫花会; pembedaan tanggal lunar泰山东岳庙会 dari jadwal pemulihan 1986; urutan asal浴佛 dan penghormatan Jin Qi pada金村庙会; atribusi cerita kepercayaan lokal pada苏州轧神仙庙会; serta rentang dan puncak社火浚县正月古庙会. Manifest, README, dan log diperbarui; batch historis tetap tidak diubah. Dataset masih kandidat kerja, bukan rilis produksi.


## Pembaruan 2026-12-21 — Review kandidat FT-156–160
Review sumber terarah FT-156–160 selesai. Kelima entri dipertahankan. Pembaruan penting: jadwal festival peony Luoyang dibedakan dari masa mekarnya bunga dan ditambahkan jadwal resmi edisi 2026; kronologi Weifang dan Harbin dikonfirmasi sumber pemerintah; jadwal edisi ke-43 festival begonia Mochou Lake dikonfirmasi; serta sejarah pemulihan Baiyun Temple Fair pada 1987 diperhalus agar tidak menyatakan seluruh bentuk lama pulih sekaligus. Manifest dan dokumentasi diperbarui; batch historis tidak diubah. Dataset tetap kandidat kerja, bukan rilis produksi.


### Review sumber FT-161–165 — 2026-12-21
- Selesai: FT-161–165 diperiksa terhadap batch 33 dan sumber ICH/pemerintah.
- FT-161–162 dipertahankan tanpa patch substantif; tanggal dan bentuk komunal didukung sumber.
- FT-163 direkonsiliasi dengan review bersyarat sebelumnya; perbedaan durasi tradisional dan modern dipertahankan secara jelas.
- FT-164 dipertahankan dengan pola satu atau dua tahun sekali, tanpa tanggal lunar tetap.
- FT-165 diperbaiki pada urutan lokasi utama: Qianjuntai tanggal 15, Zhuanghu tanggal 16 bulan pertama lunar.
- Total kandidat aktif tetap 421; batch historis tidak diubah.


### Review sumber FT-166–170 — 2026-12-21
- Kelima entri diperiksa terhadap batch 34 dan sumber ICH/pemerintah; semuanya tetap dipertahankan sebagai kandidat FT.
- Koreksi isi: rentang lunar FT-166 dibuat eksplisit; FT-168 diperluas ke rentang tradisional 3/26–28 dengan puncak prosesi dibedakan; kronologi FT-170 diperjelas.
- FT-167 dan FT-169 tidak memerlukan koreksi substantif selain pencatatan hasil review.
- Total kandidat aktif tetap 421; batch historis tidak diubah. Dataset tetap kandidat kerja, bukan rilis produksi.


### Review sumber FT-171–175 — 2026-12-21
- Selesai memeriksa FT-171–175 terhadap batch 35 dan sumber ICH nasional.
- FT-171, FT-173, FT-174, dan FT-175 dipertahankan; jadwal musiman/rentang panjang dibedakan dari tanggal puncak.
- FT-172 direkonsiliasi dengan review bersyarat sebelumnya dan dikoreksi: tahun pendirian Guiyuan Temple 1685, bukan 1658.
- Total kandidat aktif tetap 421; batch historis tidak diubah. Dataset tetap kandidat kerja, bukan rilis produksi.


### Review sumber FT-176–180 — 2026-12-21
- Kelima entri diperiksa terhadap batch 36 dan sumber ICH/pemerintah; semuanya tetap dipertahankan sebagai kandidat FT.
- FT-176: rentang perayaan dikoreksi menjadi lunar 9/24–28 (hari Shun 9/27).
- FT-177 dan FT-178: beberapa tanggal/rangkaian tahunan diverifikasi dan dipertahankan terpisah.
- FT-179: puncak 北帝诞 lunar 3/3 diverifikasi; rujukan ICH nasional langsung ditambahkan.
- FT-180: durasi tradisional sepuluh hari lunar 2/2–2/11 dicatat, dibedakan dari jadwal edisi kontemporer.
- Total kandidat aktif tetap 421; batch historis tidak diubah. Dataset tetap kandidat kerja, bukan rilis produksi.


### Review sumber FT-181–185 — 2026-12-22
- Lima entri diperiksa terhadap batch 37, sumber ICH nasional, dan sumber pemerintah daerah; semuanya tetap dipertahankan sebagai kandidat FT.
- FT-181: 春社 1/15 dan 秋社 10/15; klaim 10/16 dihapus karena tidak didukung sumber pembanding yang sebanding.
- FT-182–184: urutan prosesi, alias, periode dan puncak perayaan diperjelas.
- FT-185: cakupan lebih dari sepuluh desa dan perbedaan jadwal antardesa dicatat.
- Jumlah kandidat kerja tetap 421; batch historis tidak diubah.


### Review sumber FT-186–190 — selesai 2026-12-22
- Kelima entri diperiksa terhadap batch sumber dan rujukan ICH/pemerintah.
- FT-186–187: kalender dan variasi historis pekan kuil diperjelas.
- FT-188: tradisi komunal Yangshuxia pada 正月十六 dan nama lokasi dinormalisasi.
- FT-189: urutan kegiatan dari 正月初三 hingga puncak 元宵节 diperjelas.
- FT-190: urutan kegiatan dan rentang sekitar 20 hari diselaraskan dengan ICH nasional serta sumber pemerintah Nan Kang.
- Seluruh FT-186–190 dipertahankan sebagai kandidat; jumlah kandidat tidak berubah.


### Review sumber FT-191–195 — selesai 2026-12-22
- FT-191: tanggal lunar baku yang tidak didukung sumber ICH dihapus; kalender musim semi/gugur dan bentuk pekan kuil diperjelas.
- FT-192–193: rentang hari, pembukaan, puncak, dan persiapan festival dikonfirmasi.
- FT-194: cakupan desa, peran warga, dan batas kronologi sejarah diperjelas.
- FT-195: kalender Qingming, persiapan, ritual penghormatan, serta lapisan sejarah yang berbeda dicatat.
- Kelima entri tetap dipertahankan; jumlah kandidat tetap.


### Review sumber FT-196–200 — selesai 2026-12-22
- FT-196: koreksi usia tradisi menjadi >390 tahun dan normalisasi lokasi inti.
- FT-197–198: kalender serta urutan ritual dikonfirmasi terhadap ICH nasional.
- FT-199: siklus 五年三度 (tiga tahun pelaksanaan, dua tahun jeda) diperbaiki; bukan jadwal tahunan terus-menerus.
- FT-200: urutan hari tradisional dan nama kawasan 园林城区 diperjelas.
- Kelima entri tetap dipertahankan sebagai kandidat; jumlah kandidat tetap.


### Review sumber FT-201–205 — selesai 2026-12-22
- FT-201: dipertahankan hanya sebagai komponen pertunjukan festival, bukan festival mandiri.
- FT-202: prosesi dan tanggal 正月初九 diperjelas.
- FT-203: perbedaan deskripsi tahunan dalam arsip ICH dan frekuensi edisi besar tiga tahunan dalam sumber pemerintah lokal dicatat.
- FT-204: tiga komponen 胜芳灯会 dan dua musim kalender dibedakan; program 2026 tidak disamakan dengan kalender tradisional.
- FT-205: jadwal 七月十五 dan durasi tiga hari dikonfirmasi.
- Lima rekaman tetap terwakili dalam dataset; jumlah kandidat tidak berubah.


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

Status dataset setelah review FT-221–225: **419 kandidat aktif**. Delapan file JSON tetap valid; jumlah manifest tetap 635 ID unik. FT-222 dan FT-225 berada di luar keluaran kandidat tanpa penghapusan rekaman sumber.


## Review sumber FT-226–230 — selesai 2026-12-22

- FT-226 花朝节: dipertahankan. Kalender ICH nasional mencatat tanggal tradisional berbeda: umumnya 二月十五 di utara dan 二月十二 di selatan. Kegiatan yang didokumentasikan meliputi 踏青赏花 dan 赏红. Kegiatan pelestarian kontemporer setempat tidak dianggap sebagai bukti perayaan seragam nasional.
- FT-227 浴佛节: dipertahankan. Museum Istana mengonfirmasi tanggal tradisional Han Tiongkok 四月初八 serta praktik浴佛, 放生, dan吃乌饭, termasuk ritual istana Qing. Catatan diperjelas bahwa tanggal dan bentuk ritual tidak universal untuk semua tradisi Buddhis dunia.
- FT-228 寒衣节: dipertahankan dengan pembatasan wilayah. Kalender ICH nasional mengonfirmasi 十月初一. Arsip sejarah Shandong mencatat praktik komunal berbasis klan di beberapa wilayah, termasuk祭祠堂 dan庙会 tiga hari pada sebagian komunitas; ini bukan bentuk seragam di seluruh Tiongkok.
- FT-229 填仓节: dipertahankan dengan cakupan khusus Lüliang, Shanxi. Sumber lokal membedakan 小填仓 pada正月二十 dan老填仓 pada正月二十五; sejumlah desa juga memiliki pertemuan komunal, persembahan,锣鼓 dan秧歌. Kisah仓官 tetap ditandai sebagai legenda.
- FT-230 送穷节: dikeluarkan dari keluaran kandidat tanpa menghapus arsip. Sumber ICH dan pemerintah yang diperiksa terutama menggambarkan pembersihan rumah/pembuangan sampah dan ritual keluarga pada tanggal yang bervariasi (初五、初六, bahkan 晦日). Bukti struktur festival komunal mandiri tidak memadai.
- Jumlah kandidat aktif berkurang dari 419 menjadi 418. FT-230 tetap tercatat dalam manifest sebagai hasil review.

Status dataset setelah review FT-226–230: **418 kandidat aktif**. Delapan JSON tetap valid; manifest berisi 635 ID unik. FT-230 di luar keluaran kandidat, rekaman sumber tetap diarsipkan.


## Review sumber FT-231–235 — selesai 2026-12-22

- FT-231 人日节: dipertahankan. Sumber ICH nasional mencatat tanggal 正月初七, asal-usul penanggalan 人日, hiasan 人胜, kegiatan登高踏青/吟诗 dan makanan 七宝羹; 捞鱼生 dibatasi sebagai kebiasaan sebagian komunitas selatan.
- FT-232 立春: tidak diproses ulang. Keputusan sebelumnya tetap berlaku: dikeluarkan karena 立春 generik adalah salah satu dari 24 节气, bukan festival mandiri. Tradisi spesifik seperti 九华立春祭 perlu diperlakukan sebagai entri tersendiri bila lolos pemeriksaan duplikasi.
- FT-233 二月二龙抬头: dipertahankan. Sumber ICH nasional mendokumentasikan tanggal 二月初二, tradisi musim pertanian, pengharapan hujan, pengusiran serangga, serta variasi utara-selatan. Hubungan sejarahnya dengan 中和节、春社 dan 挑菜节 dijelaskan sebagai percampuran tradisi, bukan identitas yang sepenuhnya sama.
- FT-234 腊日: dikeluarkan dari keluaran kandidat tanpa menghapus arsip. Sumber ICH menjelaskan ritual 腊祭 dan penanggalan kuno (pada masa Han ditetapkan berdasarkan 戌日 setelah冬至), serta evolusi historis menuju腊八节. Bukti yang diperiksa tidak menunjukkan festival komunal mandiri kontemporer sebagai entri FT tersendiri.
- FT-235 观音诞: tidak diproses ulang. Keputusan sebelumnya tetap berlaku: tetap di luar FT karena sumber Huadu yang diperiksa tidak membuktikan adanya struktur perayaan publik komunal yang memadai.
- Jumlah kandidat aktif tetap **418**: dua entri dipertahankan (FT-231, FT-233), satu dikeluarkan dari keluaran kandidat (FT-234), dan dua keputusan lama dipertahankan (FT-232, FT-235).

Status dataset setelah review FT-231–235: **418 kandidat aktif**. FT-232 dan FT-235 tetap di luar kandidat sesuai hasil review sebelumnya; FT-234 juga dikeluarkan dari keluaran kandidat dan tetap diarsipkan.


### Review sumber FT-236–240 — selesai 2026-12-22
- Kelima entri dipertahankan dalam kandidat setelah review sumber terarah.
- Koreksi utama: FT-236 membedakan klaim 天书 tahun 1008 dari penetapan festival pada 1011; FT-237 mencatat variasi penulisan nama dalam legenda; FT-238 diperkuat dengan bukti arsip kabupaten tentang 虫王圣会 komunal dan dibatasi sebagai praktik historis; FT-239 mempertahankan waktu musiman yang tidak tetap; FT-240 dibatasi pada konteks keluarga/kerabat dan istana Qing.
- Manifest mencatat FT-236–240 sebagai MASUK_KANDIDAT_SETELAH_REVIEW. Jumlah kandidat tetap 418; metadata jumlah pada delapan berkas kandidat diselaraskan menjadi 418.
- Pemeriksaan ini adalah review terarah terhadap rekaman dan sumber relevan, bukan verifikasi menyeluruh semua klaim sejarah.


### Review sumber FT-241–245 — selesai 2026-12-22
- FT-241–244 dipertahankan setelah review sumber; FT-244 direklasifikasi dari keputusan awal KELUARKAN sementara karena sumber etnografis mendokumentasikan pelaksanaan komunal antarkelompok keluarga/klan dan desa secara berkala.
- FT-245 dikeluarkan dari keluaran FT karena 打尘日 terutama merupakan praktik pembersihan rumah tangga; 谢神日 di Guangdong timur dicatat sebagai tradisi terpisah.
- Jumlah kandidat bersih tetap 418 (FT-244 dipulihkan; FT-245 dikeluarkan). Review sumber terarah, bukan verifikasi menyeluruh semua klaim.


### Review kandidat FT-246–250 — selesai 2026-12-22
- FT-246 tetap di luar keluaran kandidat; FT-247–250 dipertahankan setelah review sumber terarah.
- Koreksi editorial diterapkan pada FT-247 (pembatasan contoh festival lokal), FT-248 (waktu festival dikaitkan dengan padi musim panas dan padi awal matang), serta FT-249 (musim 登埂澡塘会 dan variasi waktu lokal). FT-250 diverifikasi tanpa patch substantif.
- Jumlah kandidat aktif tetap 418; manifest tetap mencakup 635 ID unik. Dataset masih kandidat kerja, bukan rilis produksi.


### Review kandidat FT-251–255 — selesai 2026-12-22
- FT-251 dipertahankan dan diperjelas dengan pembatasan cakupan平地瑶 serta勾蓝瑶寨 sebagai contoh pelestarian paling utuh.
- FT-252 direkonsiliasi dengan hasil review sebelumnya; FT-253 dan FT-255 tetap di luar FT; FT-254 tetap ditahan untuk bukti lokal tambahan.
- Kandidat aktif tetap 418 entri; manifest mencakup 635 ID unik. Tidak ada batch sumber historis yang diubah.


### Review kandidat FT-256–260 — selesai 2026-12-22
- FT-256 tetap ditahan untuk bukti komunitas/lokasi spesifik; FT-257–259 tetap di luar FT; FT-260 仡佬年 dipertahankan setelah review sumber.
- Dataset kandidat aktif tetap 418 entri; manifest tetap mencakup 635 ID unik. Batch sumber historis tidak diubah.


### Review kandidat FT-261–265 — selesai 2026-12-22
- FT-261–263 ditinjau dan dipertahankan; FT-261 dikoreksi dari Ewenki menjadi Oroqen sesuai sumber ICH nasional.
- FT-264 tetap dipertahankan berdasarkan review sebelumnya; FT-265 tetap di luar FT.
- Jumlah kandidat aktif tetap 418 entri.


### Review kandidat FT-266–270 — selesai 2026-12-22
- FT-266 dan FT-270 ditinjau per sumber; keduanya dipertahankan dengan kualifikasi cakupan dan riwayat.
- FT-267 dan FT-268 sudah ditinjau pada tahap sebelumnya dan tetap dipertahankan dengan batasan komunitas; FT-269 tetap di luar FT.
- Jumlah kandidat aktif tetap 418.


### Deduplikasi kandidat FT-271–275 — 2026-12-22
- Lima ID baru ternyata merupakan duplikat festival yang sudah terwakili oleh FT-037, FT-203, FT-206, FT-101, dan FT-069. Entri lebih awal dipertahankan; FT-271–275 diarsipkan di luar keluaran aktif.
- Kandidat aktif menjadi 413 entri; sumber batch dan keputusan register awal tetap dipertahankan.


### Review FT-276–280 — 2026-12-22
- Empat entri dipertahankan (FT-276, FT-278, FT-279, FT-280) setelah koreksi cakupan/tanggal/kronologi dan penambahan rujukan.
- Dua duplikat dikeluarkan dari dataset aktif: FT-277 (duplikat FT-088) dan FT-393 (duplikat FT-278). ID kanonis yang lebih awal dipertahankan.
- Jumlah kandidat aktif setelah deduplikasi: 411. Batch sumber dan keputusan register awal tetap dipertahankan.


### Review FT-281–285 — 2026-12-22
- Lima entri diperiksa terhadap sumber pemerintah/ICH dan dibandingkan dengan dataset aktif; tidak ditemukan duplikat langsung.
- FT-281, FT-282, FT-285 dipertahankan setelah penguatan sumber/cakupan.
- FT-283 dipertahankan dengan batasan kalender dan pemisahan dari 虎节 tradisional.
- FT-284 syarat editorial sebelumnya diselesaikan dengan pembatasan pada perayaan komunal Hongwan, Maitreya.
- Jumlah kandidat aktif tetap 411; tidak ada ID baru dikeluarkan atau ditambahkan.
