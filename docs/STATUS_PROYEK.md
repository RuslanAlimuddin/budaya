# STATUS PROYEK — PERPUSTAKAAN BUDAYA MANDARIN

Terakhir diperbarui: 2026-11-29

## 1. Tujuan

Repo ini adalah wilayah kerja penambangan, pendalaman, kurasi, dan penyimpanan materi budaya Mandarin. Hasil akhirnya akan menjadi sumber materi untuk aplikasi Mandarin Interaktif.

- Repo kerja: https://github.com/RuslanAlimuddin/budaya
- Repo aplikasi referensi (HANYA BACA): https://github.com/RuslanAlimuddin/mandarin_app
- Branch kerja yang diperiksa: `main`

## 2. Batasan yang tidak boleh dilanggar

1. Jangan mengubah repo `RuslanAlimuddin/mandarin_app` dalam bentuk apa pun.
2. Semua penambahan materi, dokumen kerja, alat validasi, dan catatan proyek dilakukan hanya di repo `budaya`.
3. Jangan mengubah prompt instruksi pengguna tanpa persetujuan.
4. Ikuti prompt kategori yang sesuai secara utuh; jangan mengganti format keluaran dengan skema buatan sendiri.
5. Jangan mengarang sumber, asal-usul, tokoh, zaman, atribusi, atau arti.
6. Pisahkan fakta yang terverifikasi dari hal yang masih perlu diperiksa.
7. Pertahankan hasil mentah; koreksi dan kurasi dilakukan dengan jejak perubahan yang jelas.
8. Jangan menganggap materi siap dipakai aplikasi sebelum lolos pemeriksaan struktur dan isi.

## 3. Instruksi yang sudah dibaca

- `PROMPT_BUDAYA_Bagian1_Umum_dan_Kategori_1-4.md`
  - BLOK UMUM
  - CY — Chengyu (成语)
  - YY — Pepatah rakyat (谚语)
  - GY — Ungkapan sehari-hari (惯用语)
  - GE — Kata-kata bijak (格言、名言)

Aturan operasional yang terkonfirmasi dari prompt:
- 10 entri per batch.
- Satu percakapan baru untuk setiap batch.
- Mode ISI atau BUAT.
- Keluaran satu blok JSON valid.
- Pinyin per suku kata dengan diakritik, nada dasar, jumlah suku kata sesuai karakter Hanzi.
- Minimal 3 contoh per entri.
- 2–5 kata kunci.
- Tema hanya boleh dari daftar tetap pada prompt.
- Ketidakpastian wajib dinyatakan; dilarang mengarang.
- Hanya materi domain publik/tradisional dan kutipan modern singkat dengan atribusi pasti.

## 4. Kondisi awal yang diperiksa

Pada pemeriksaan 2026-11-29:
- Riwayat commit repo `budaya` yang terlihat berisi dua commit awal: inisialisasi repo dan unggahan prompt Bagian 1.
- Prompt Bagian 1 tersedia.
- File prompt Bagian 2–4 belum ditemukan pada nama/path yang diperiksa; jangan menyusun kategori 5–16 sebelum instruksi resminya tersedia.
- Belum ada hasil batch kategori 1–4 yang berhasil diverifikasi dalam pemeriksaan awal.
- Repo `mandarin_app` diperiksa secara baca-saja. Aplikasi menggunakan HTML/CSS/JavaScript tanpa framework, memuat data kamus dari berkas JSON di folder `data/`; pola pemuatan utama terlihat pada `kamus/kamus-data.js`. Tidak ada file aplikasi yang diubah.

Catatan: kondisi ini adalah titik awal pemeriksaan, bukan klaim bahwa seluruh isi repo telah terinventarisasi. Perbarui bagian ini setelah pemeriksaan struktur lengkap.

## 5. Status pengerjaan

| Bagian | Status | Catatan |
|---|---|---|
| Aturan umum | Dibaca | Mengacu prompt Bagian 1 |
| Kategori CY | Belum dimulai | Tunggu penentuan batch dan mode |
| Kategori YY | Belum dimulai | Tunggu penentuan batch dan mode |
| Kategori GY | Belum dimulai | Tunggu penentuan batch dan mode |
| Kategori GE | Belum dimulai | Tunggu penentuan batch dan mode |
| Kategori 5–16 | Menunggu prompt | Jangan mengarang spesifikasi kategori |
| Audit struktur repo | Awal | Perlu inventarisasi file/folder lebih lengkap |
| Integrasi aplikasi | Belum dimulai | Repo aplikasi tetap hanya-baca |

## 6. Titik lanjut berikutnya

1. Inventarisasi seluruh file/folder repo `budaya` dan catat hasilnya.
2. Pastikan apakah prompt Bagian 2–4 akan diunggah atau memang belum dibuat.
3. Tetapkan kategori pertama, mode ISI/BUAT, dan daftar 10 Hanzi (untuk mode ISI) atau daftar Hanzi yang sudah ada (untuk mode BUAT).
4. Kerjakan satu batch maksimal 10 entri sesuai prompt.
5. Simpan keluaran sebagai `bahan_budaya/<KODE>/batch_NN_hasil.json`.
6. Validasi JSON, struktur, pinyin, tema, duplikasi, dan kelengkapan; tandai hal yang memerlukan pemeriksaan manusia.
7. Perbarui status ini sebelum mengakhiri sesi.

## 7. Aturan pembaruan status

Setiap kali satu unit kerja selesai, catat:
- kategori dan kode;
- nomor batch dan mode;
- jumlah entri lengkap;
- Hanzi pertama dan terakhir;
- daftar seluruh Hanzi yang sudah dipakai untuk mencegah duplikasi;
- nama file keluaran dan commit;
- hasil validasi otomatis;
- catatan yang belum terselesaikan;
- langkah berikutnya yang spesifik.

Jangan menandai batch selesai jika JSON terpotong, entri belum lengkap, atau jumlah entri tidak sesuai tanpa penjelasan.
