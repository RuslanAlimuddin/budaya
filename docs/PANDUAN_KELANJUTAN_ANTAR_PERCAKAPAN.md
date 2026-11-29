# PANDUAN KELANJUTAN ANTAR-PERCAKAPAN

Repo adalah sumber kebenaran; percakapan hanya ruang kerja sementara. Sebelum melanjutkan, baca dokumen status, log, dan prompt kategori terkait.

## Repo dan batasan
- Wilayah kerja: https://github.com/RuslanAlimuddin/budaya
- Referensi baca-saja: https://github.com/RuslanAlimuddin/mandarin_app
- Jangan pernah mengubah repo aplikasi.
- Jangan mengubah prompt resmi tanpa persetujuan pengguna.

## Dokumen yang wajib dibaca setiap percakapan baru
1. `docs/PANDUAN_KELANJUTAN_ANTAR_PERCAKAPAN.md`
2. `docs/STATUS_PROYEK.md`
3. `docs/LOG_PEKERJAAN.md`
4. Prompt resmi kategori yang sedang dikerjakan.
5. File batch terakhir dan catatan evaluasinya.

## Prosedur setiap satu putaran umpan balik pengguna
Setiap kali pengguna mengirim satu pertanyaan/perintah/umpan balik dan GPT merespons, catat dampak pentingnya ke dokumen ini:
- Perbarui `docs/STATUS_PROYEK.md` jika posisi, keputusan, atau langkah berikutnya berubah.
- Tambahkan catatan bertanggal ke `docs/LOG_PEKERJAAN.md`.
- Jika ada aturan kerja permanen atau instruksi serah-terima baru, perbarui panduan ini.
- Jangan mencatat basa-basi; catat keputusan, batasan, hasil, status, dan tindakan berikutnya.
- Setelah mengubah dokumen, verifikasi commit dan cantumkan lokasi file kepada pengguna.

## Versi prompt yang berlaku
- Selalu periksa folder `prompt/` di repo kerja dan gunakan versi prompt terbaru yang secara eksplisit ditetapkan pengguna/evaluator.
- Untuk Bagian 1, `prompt/PROMPT_BUDAYA_Bagian1_v1.1.md` menggantikan versi 1.0 dan menjadi acuan produksi. Jangan memakai prompt lama `PROMPT_BUDAYA_Bagian1_Umum_dan_Kategori_1-4.md` untuk menghasilkan batch baru selama v1.1 berlaku.
- Jangan menganggap prompt Bagian 2–4 tersedia hanya karena disebut di dalam prompt Bagian 1; tunggu berkas resmi dan instruksi pengguna.

## Prosedur batch
- Satu batch maksimal 10 entri sesuai prompt dan dikerjakan dalam percakapan tersendiri.
- Simpan keluaran JSON asli secara utuh; jangan diringkas atau ditulis ulang saat dipindahkan ke file.
- Jangan mulai batch selanjutnya sebelum hasil saat ini tersimpan dan statusnya diperbarui.
- Catat daftar seluruh Hanzi yang telah dipakai agar tidak duplikat.
- Tandai dengan jujur apakah validasi otomatis dan pemeriksaan isi sudah dilakukan.
- Evaluasi eksternal per entri memakai keputusan DITERIMA / PERLU PERBAIKAN / DITOLAK beserta alasan.
- Jika batch belum memenuhi standar, lakukan uji ulang sesuai instruksi evaluator; jangan membuka batch/kategori baru. Untuk uji ulang batch CY 01, gunakan nama `CY/batch_01b_hasil.json` dan 10 Hanzi yang sama.
- Pola kesalahan yang berulang harus dimasukkan ke revisi BLOK UMUM atau BLOK KATEGORI; jangan mengandalkan ingatan percakapan.
- CY batch 01b telah lulus evaluasi Claude (10/10 DITERIMA). Batch uji berikutnya adalah YY/GY/GE, masing-masing 5 entri, dan harus dievaluasi sebelum melanjutkan.
- Usulan perubahan prompt (misalnya pendalaman asal-usul dengan nama tokoh dan pihak yang berbicara) dicatat sebagai usulan saja; jangan mengubah prompt resmi tanpa persetujuan.

## Saat mendekati batas percakapan
1. Hentikan pekerjaan pada batas aman.
2. Simpan semua hasil lengkap ke repo.
3. Periksa JSON agar tidak terpotong.
4. Perbarui status, log, daftar Hanzi, dan langkah berikutnya.
5. Cantumkan commit terakhir dan file yang berubah.
6. Jangan menandai pekerjaan selesai bila belum tersimpan atau belum tervalidasi.

## Pesan pemicu percakapan baru
> Lanjutkan proyek Perpustakaan Budaya Mandarin dari repo https://github.com/RuslanAlimuddin/budaya. Baca docs/PANDUAN_KELANJUTAN_ANTAR_PERCAKAPAN.md, docs/STATUS_PROYEK.md, dan docs/LOG_PEKERJAAN.md. Verifikasi branch, commit, prompt kategori, dan file batch terakhir. Repo https://github.com/RuslanAlimuddin/mandarin_app hanya boleh dibaca sebagai referensi dan tidak boleh diubah. Lanjutkan dari tindakan konkret yang tercatat; jangan mengulang batch atau mengarang konteks.

## Format serah-terima batch
- Tanggal:
- Kategori/kode:
- Batch/mode:
- Prompt:
- Jumlah entri lengkap:
- Daftar Hanzi:
- File keluaran dan commit:
- Validasi mesin:
- Evaluasi per entri:
- Pola kesalahan/revisi prompt:
- Hal belum pasti:
- Status:
- Langkah berikutnya:
