# USULAN KURASI DATA FT-001–635

**Status: DRAF USULAN — BELUM DISETUJUI, BELUM DITERAPKAN**  
**Acuan keputusan:** `FT/REGISTER_AUDIT_CAKUPAN_FT_001_635.md` v1.7  
**Branch:** `audit-bagian3-v1.6-penanggalan-festival`

## 1. Tujuan dan batas

Dokumen ini menerjemahkan keputusan cakupan pada register menjadi rencana kurasi data. Dokumen ini **bukan** perubahan data dan tidak memberi izin untuk menghapus, memindahkan, atau menimpa batch historis.

Prinsip pelaksanaan yang diusulkan:
1. Batch `batch_01_hasil.json` sampai `batch_127_hasil.json` tetap menjadi arsip historis dan tidak diubah.
2. Tidak ada entri yang otomatis dipindahkan ke GE, FL, SM, TK, atau kategori lain. Tujuan kategori lain hanya boleh ditentukan melalui audit terpisah sesuai definisi kategorinya.
3. Entri yang keluar dari FT tetap dipertahankan dalam arsip sumber; “keluarkan” berarti tidak dimasukkan ke himpunan data FT hasil kurasi, bukan menghapus sejarah atau nilai budayanya.
4. Entri bersyarat harus diperbaiki pada uraian/cakupan sebelum masuk data FT hasil kurasi.
5. Entri sementara ditahan dari rilis FT sampai bukti atau batasan yang diperlukan diselesaikan.
6. Setiap perubahan kelak dibuat sebagai keluaran kurasi baru dengan jejak asal `id`, batch sumber, dan keputusan register. Jangan menimpa batch historis.

## 2. Ringkasan hasil register

| Keputusan register | Jumlah | Perlakuan yang diusulkan |
|---|---:|---|
| PERTAHANKAN | 332 | Masuk daftar kandidat FT hasil kurasi tanpa perubahan kategori; pemeriksaan struktur tetap mengikuti prompt. |
| PERTAHANKAN bersyarat | 31 | Masuk setelah batas wilayah, konteks festival, variasi lokal, atau sifat komunal diperjelas. |
| PERTAHANKAN sementara | 41 | Ditahan sebagai kandidat; perlu pemeriksaan tambahan sebelum masuk rilis FT. |
| KELUARKAN sementara (status awal register) | 58 | Setelah review rekaman: 20 kembali dipertahankan, 29 tetap di luar FT, 8 tidak dirilis terpisah karena duplikasi/relasi, dan 1 ditahan. |
| KELUARKAN | 173 | Tidak dimasukkan ke rilis FT; arsip sumber tetap disimpan. |
| **Total** | **635** | Seluruh ID terpetakan tepat satu kali. |

Catatan hitung: 173 entri KELUARKAN terdiri dari 93 keputusan KELUARKAN yang terbaca pada baris tabel individual/rentang dan 80 ID tambahan dalam rentang FT-471–489, FT-554, serta FT-576–635. Dalam daftar rentang gabungan, kelompok tersebut diringkas menjadi FT-467–489 dan FT-549–635 karena ID yang bersebelahan juga berstatus KELUARKAN.

## 3. Peta keputusan lengkap

### 3.1 PERTAHANKAN — 332 ID

FT-1–56, FT-58–71, FT-73–79, FT-81–84, FT-87–91, FT-94, FT-96–98, FT-101–108, FT-110, FT-112, FT-117–119, FT-121–122, FT-124–131, FT-133–136, FT-140, FT-143–162, FT-164–171, FT-173–179, FT-182–200, FT-202–205, FT-207–210, FT-212–213, FT-215–231, FT-233, FT-236–243, FT-245, FT-247–251, FT-260–263, FT-270–283, FT-285–300, FT-303–306, FT-310–313, FT-325, FT-329, FT-342, FT-346, FT-351–368, FT-406–408, FT-410–412, FT-415–417, FT-420–425, FT-427–438, FT-443–444, FT-446–449, FT-451–462, FT-464, FT-466, FT-495, FT-501–502, FT-504–505, FT-512, FT-548.

Perlakuan: kandidat tetap berada di kategori FT. Status ini tidak berarti seluruh fakta pada setiap field telah diverifikasi ulang terhadap sumber primer; pemeriksaan isi tetap mengikuti gerbang mutu prompt saat kurasi/rilis.

### 3.2 PERTAHANKAN bersyarat — 31 ID

FT-57, FT-72, FT-86, FT-92, FT-99, FT-109, FT-111, FT-114–116, FT-120, FT-132, FT-137–139, FT-141, FT-163, FT-172, FT-180–181, FT-201, FT-206, FT-211, FT-232, FT-252, FT-256, FT-284, FT-307, FT-309, FT-334, FT-490.

Syarat yang harus diterapkan sesuai register:
- Tegaskan lokasi, komunitas, kalender, dan variasi daerah; jangan menggeneralisasi tradisi lokal kepada seluruh kelompok etnis atau seluruh Tiongkok.
- Jika entri adalah bagian dari festival induk, tulis hubungan itu secara eksplisit dan jangan menyebut adat penyerta sebagai festival mandiri.
- Untuk ritual yang hanya memenuhi kategori karena kegiatan publik/komunal, uraian harus membuktikan dan menonjolkan dimensi komunal tersebut, bukan hanya tata persembahan.
- FT-490 wajib membedakan pelaksanaan di 内洋村 dan 美阳村 beserta tanggal masing-masing.
- FT-252 dan FT-256 wajib membatasi klaim pada komunitas Gelao yang terdokumentasi dan tidak menambah kegiatan yang tidak didukung sumber.

### 3.3 PERTAHANKAN sementara — 41 ID

FT-266–268, FT-335, FT-337, FT-348–350, FT-371–402, FT-413.

Perlakuan: tahan sebagai kandidat sementara. Sebelum masuk rilis, lakukan pemeriksaan terarah atas identitas lokal, kegiatan komunal yang benar-benar berlangsung, keterikatan pada festival induk, serta kemungkinan duplikasi/relasi yang sudah dicatat. Jangan menganggap status sementara sebagai keputusan final.

### 3.4 Rekonsiliasi 58 entri KELUARKAN sementara — hasil review rekaman

Status **KELUARKAN sementara** di register tetap dipertahankan sebagai jejak keputusan awal. Untuk rencana keluaran kurasi, gunakan rekomendasi hasil review berikut:

**A. Kembalikan ke PERTAHANKAN — 20 ID**

FT-80, FT-142, FT-264, FT-301, FT-315–317, FT-319–321, FT-323, FT-326–327, FT-331, FT-338–340, FT-343–344, FT-405.

Perlakuan: kandidat masuk kembali ke FT, tetapi batas lokal/komunal dan kaitan dengan festival induk pada laporan review wajib dipertahankan. FT-343 dan FT-344 adalah tradisi penyerta perayaan, bukan festival mandiri; FT-338 terkait China Fishing Festival dan tidak boleh digeneralisasi sebagai festival terpisah.

**B. Tetap di luar FT — 29 ID**

FT-85, FT-113, FT-123, FT-235, FT-244, FT-246, FT-253, FT-255, FT-257–259, FT-265, FT-269, FT-302, FT-308, FT-314, FT-318, FT-322, FT-324, FT-328, FT-330, FT-332–333, FT-336, FT-345, FT-370, FT-403–404, FT-463.

Perlakuan: tidak dimasukkan ke keluaran FT. Ini bukan penghapusan dari arsip dan bukan penetapan kategori pengganti. Perhatian khusus: FT-85 memiliki masalah atribusi etnis; FT-235 belum memiliki bukti festival publik spesifik di Huadu; FT-463 adalah ritual agraris yang melekat pada proses produksi.

**C. Duplikat/relasi sangat mirip — 8 ID tidak dirilis terpisah**

| ID | Pembanding | Perlakuan |
|---|---|---|
| FT-341 | FT-302 | Jangan rilis terpisah; relasi/identitas perlu ditinjau saat penataan arsip. |
| FT-418 | FT-332 | Jangan rilis terpisah; inti tradisi sama. |
| FT-419 | FT-331 | Jangan rilis terpisah; inti tradisi sama. |
| FT-439 | FT-320 | Jangan rilis terpisah; inti tradisi sama. |
| FT-440 | FT-323 | Jangan rilis terpisah; inti tradisi sama. |
| FT-441 | FT-324 | Jangan rilis terpisah; inti tradisi sama. |
| FT-442 | FT-326 | Jangan rilis terpisah; inti tradisi sama. |
| FT-445 | FT-327 | Jangan rilis terpisah; inti tradisi sama. |

**D. Ditahan untuk bukti tambahan — 1 ID**

FT-254 仡佬族祭婆王节. Jangan masukkan ke keluaran FT sebelum atribusi komunitas dan struktur perayaannya didukung sumber lokal/etnografis yang mengidentifikasi tradisi spesifik ini.

Rekonsiliasi ini tepat berjumlah 58: 20 kembali dipertahankan + 29 di luar FT + 8 tidak dirilis terpisah + 1 ditahan. Rincian alasan dan batas bukti ada di FT/REVIEW_REKAMAN_KELUARKAN_SEMENTARA_FT_080_463.md.

### 3.5 KELUARKAN — 173 ID

FT-93, FT-95, FT-100, FT-214, FT-234, FT-347, FT-369, FT-409, FT-414, FT-426, FT-450, FT-465, FT-467–489, FT-491–494, FT-496–500, FT-503, FT-506–511, FT-513–547, FT-549–635.

Perlakuan: keluarkan dari himpunan FT hasil kurasi. Jangan otomatis menghapus data sumber atau menetapkan kategori pengganti. Sebagian entri adalah ritual/pemujaan mandiri, sebagian seni pertunjukan atau adat nonfestival, dan sebagian besar FT-576–635 adalah kerajinan, teknik produksi, seni terapan, atau pengetahuan teknis. Jika kelak diperlukan, tujuan kategori lain harus diputuskan melalui pemeriksaan definisi dan struktur kategori tersebut.

## 4. Urutan pelaksanaan yang diusulkan

1. **Bekukan sumber historis.** Pastikan batch 01–127 tetap tidak berubah dan gunakan sebagai sumber pembanding.
2. **Buat manifest kurasi.** Bentuk satu daftar terstruktur per ID berisi: `id`, `source_batch`, `decision`, `action`, `condition`, `evidence_note`, dan `review_status`. Manifest harus mempertahankan tautan balik ke batch asal.
3. **Tangani 173 entri KELUARKAN.** Keluarkan hanya dari keluaran FT hasil kurasi; jangan hapus atau pindahkan otomatis ke kategori lain.
4. **Terapkan rekomendasi review 58 entri.** Kembalikan 20 sebagai kandidat PERTAHANKAN dengan batasan laporan; tetap keluarkan 29; jangan rilis 8 duplikat/relasi sebagai entri terpisah; tahan FT-254 sampai bukti tambahan tersedia. Register awal tetap menjadi jejak audit.
5. **Perbaiki 31 entri bersyarat.** Revisi makna, cakupan, tanggal, variasi, dan/atau hubungan festival sesuai syarat register. Jangan menambah fakta tanpa sumber.
6. **Verifikasi 41 entri PERTAHANKAN sementara.** Ubah menjadi PERTAHANKAN atau KELUARKAN hanya setelah pemeriksaan terarah.
7. **Validasi keluaran.** Periksa ID unik, tidak ada entri yatim, jumlah per status, kesesuaian schema prompt, pinyin, contoh, sumber, tanggal, serta hubungan induk/adat penyerta.
8. **Minta persetujuan sebelum penerapan.** Setelah manifest dan hasil kurasi siap, tampilkan diff/ringkasan perubahan untuk disetujui. Jangan merge ke `main`.

## 5. Gerbang persetujuan

Persetujuan atas dokumen ini, jika diberikan, hanya berarti persetujuan terhadap **rencana dan klasifikasi tindakan**. Persetujuan tersebut tidak boleh ditafsirkan sebagai izin otomatis untuk:
- mengubah atau menghapus batch historis;
- mengubah prompt resmi atau master registry;
- memindahkan entri ke kategori lain;
- menggabungkan entri yang berelasi/duplikat tanpa keputusan identitas tersendiri;
- mengubah branch `main`.

Penerapan data harus diajukan sebagai tahap terpisah dengan daftar file, ID, perubahan field, dan diff yang dapat diperiksa.

## 6. Batas bukti

Register v1.7 adalah audit cakupan kategori FT, bukan verifikasi ulang semua klaim sejarah, asal-usul, tanggal, atau rincian adat pada 635 entri. Status PERTAHANKAN tidak boleh dibaca sebagai sertifikasi bahwa setiap field sudah benar. Pemeriksaan fakta primer harus dilakukan saat perbaikan konten atau validasi entri yang memang memerlukannya.

---
**Kesimpulan:** usulan ini mempertahankan arsip historis, memisahkan keputusan kategori dari penempatan kategori pengganti, dan menjadikan data FT hasil kurasi sebagai keluaran baru yang dapat diaudit. Belum ada perubahan pada data batch.
