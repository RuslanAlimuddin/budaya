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
- Untuk Bagian 1, acuan final adalah prompt/PROMPT_BUDAYA_Bagian1_v1.3.md; v1.3 menggantikan v1.2.
- Untuk Bagian 2, prompt v2.1 + BLOK UMUM v1.3 dipakai untuk batch 01b. Claude menyatakan Bagian 2 memenuhi standar (22/25 diterima); aturan tambahan v2.2 tersedia di `prompt/PROMPT_BUDAYA_v2_2_tambahan.md`.
- Bagian 2 dinyatakan memenuhi standar oleh Claude pada 2026-12-09 (22 DITERIMA, 3 PERLU PERBAIKAN, 0 DITOLAK). Prompt Bagian 3 `prompt/PROMPT_BUDAYA_Bagian3_v1_0.md` kini tersedia, tetapi batch belum boleh dimulai sebelum klarifikasi temuan audit 2026-12-10.

## Prosedur batch
- Satu batch maksimal 10 entri sesuai prompt dan dikerjakan dalam percakapan tersendiri.
- Simpan keluaran JSON asli secara utuh; jangan diringkas atau ditulis ulang saat dipindahkan ke file.
- Jangan mulai batch selanjutnya sebelum hasil saat ini tersimpan dan statusnya diperbarui.
- Catat daftar seluruh Hanzi yang telah dipakai agar tidak duplikat.
- Tandai dengan jujur apakah validasi otomatis dan pemeriksaan isi sudah dilakukan.
- Evaluasi eksternal per entri memakai keputusan DITERIMA / PERLU PERBAIKAN / DITOLAK beserta alasan.
- Jika batch belum memenuhi standar, lakukan uji ulang sesuai instruksi evaluator; jangan membuka batch/kategori baru. Pertahankan Hanzi yang sama dan gunakan akhiran `01b`, `01c`, dan seterusnya untuk uji ulang berikutnya.
- Hak cipta Bagian 2: bila status lirik/naskah tidak pasti atau kemungkinan masih dilindungi, isi status sesuai prompt dan kosongkan baris/bait_utama; jangan menebak atau menyalin lirik.
- Pola kesalahan yang berulang harus dimasukkan ke revisi BLOK UMUM atau BLOK KATEGORI; jangan mengandalkan ingatan percakapan.
- CY batch 01b lulus (10/10 DITERIMA). Bagian 1 dinyatakan lulus oleh Claude setelah YY/GY/GE 01b (13 DITERIMA, 2 PERLU PERBAIKAN, 0 DITOLAK); koreksi GY-004, GY-005, dan kata_kunci GY ditangani Claude saat kurasi. Bagian 2 batch uji YU/ER/XH/MG 01 sudah terunggah dan menunggu evaluasi Claude. Jangan mulai Bagian 3 sebelum evaluasi selesai.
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


## Status per 2026-11-30
- Bagian 1 lulus evaluasi Claude: 13 DITERIMA, 2 PERLU PERBAIKAN, 0 DITOLAK; dua koreksi GY ditangani Claude saat kurasi.
- Bagian 2 batch uji 01 sudah ada di YU/batch_01_hasil.json, ER/batch_01_hasil.json, XH/batch_01_hasil.json, dan MG/batch_01_hasil.json; semua menunggu evaluasi Claude.
- Untuk ER/MG, teks lirik tidak dicantumkan jika hak cipta atau versi belum dapat dipastikan.


## Pembaruan serah-terima — 2026-11-30 (Bagian 2 batch 01b)
- Prompt Bagian 2 yang berlaku: `prompt/PROMPT_BUDAYA_Bagian2_v2.1.md` + BLOK UMUM v1.3.
- Evaluasi batch 01: YU 4 diterima/1 revisi; ER 5 diterima; XH 10 revisi; MG 5 revisi. Total 9 diterima, 16 perlu perbaikan, 0 ditolak.
- Empat berkas retest sudah tersedia: `YU/batch_01b_hasil.json`, `ER/batch_01b_hasil.json`, `XH/batch_01b_hasil.json`, `MG/batch_01b_hasil.json`. Batch 01 asli tetap disimpan.
- Validasi mesin dasar telah dilakukan. Evaluasi Claude masih diperlukan untuk kebenaran isi, sumber, budaya, dan hak cipta.
- Tindakan berikutnya: serahkan keempat berkas 01b kepada Claude; jangan membuat batch baru dan jangan memulai Bagian 3–4 sampai hasil evaluasi menyatakan Bagian 2 memenuhi standar.
- Commit dokumen status: `cc985f3ea2a7ba84d3e75435c14e377ade907622`; log: `05941b07e16c8bda45b63ac080720b6970ea4801`.


## Pembaruan serah-terima — 2026-12-09 (Bagian 2 lulus)
- Evaluasi Claude untuk batch 01b: 22 DITERIMA, 3 PERLU PERBAIKAN, 0 DITOLAK. Rincian YU 5/5; ER 4/5 (ER-001 revisi); XH 9/10 (XH-002 revisi); MG 4/5 (MG-002 revisi).
- Claude menyatakan Bagian 2 memenuhi standar. Koreksi tiga entri ditangani Claude pada tahap kurasi; jangan membuat batch 01c atau mengulang 25 entri.
- Catatan koreksi: ER-001 ringkasan jangan menambahkan kucing yang tidak ada dalam teks; XH-002 gunakan transliterasi Kong Fuzi/Konfusius dan contoh idiomatis; MG-002 atribusi 王洛宾 dikosongkan kecuali diverifikasi.
- Catatan prompt v2.2: anti-boilerplate/meta, tidak menyalin catatan antar-entri, atribusi hanya bila yakin, transliterasi nama, chengyu_terkait untuk YU, dan kata_kunci bukan kata HSK dasar.
- Tahap berikutnya menunggu dua artefak Claude: prompt Bagian 2 v2.2 dan prompt Bagian 3 kategori 9–12 (谜语, 中国哲学, 吉祥文化, 传统节日). Setelah tersedia, audit aturan verifikasi jawaban teka-teki, atribusi filsafat, dan tanggal festival. Jangan membuat batch sebelum audit.
- Data batch 01b tetap arsip hasil uji. Repo mandarin_app tidak boleh diubah.


## Pembaruan serah-terima — 2026-12-10 (audit prompt Bagian 3)
- Prompt resmi yang diterima: `prompt/PROMPT_BUDAYA_v2_2_tambahan.md` dan `prompt/PROMPT_BUDAYA_Bagian3_v1_0.md`; keduanya dibaca penuh bersama BLOK UMUM v1.3.
- Aturan v2.2 poin 11–18 layak diterapkan. Bagian 2 tetap lulus tanpa retest.
- Audit awal Bagian 3 menemukan isu TK: daftar jenis belum mencakup 数字谜, sedangkan `9999` adalah teka-teki angka dan diklasifikasikan sebagai 谐音谜; jawaban `久而久之` belum terbukti. Perlu verifikasi atau ganti soal/jenis.
- FL: jelaskan perbedaan 法家 klasik dengan pengertian modern 法治/rule of law.
- Perjelas tipe `jawaban` (objek/null), izinkan `kitab_sumber` null bila tidak diketahui, dan buat format `tanggal_lunar` FT lebih tegas.
- Tidak ada batch dibuat dan tidak ada prompt resmi diubah. Minta penyusun memperbaiki/menjelaskan temuan sebelum batch uji 5 entri per kategori. `mandarin_app` tetap hanya baca-saja.


## Pembaruan kendali proyek — 2026-12-13
- Blueprint induk resmi: `docs/BLUEPRINT_INDUK.md`. Baca dokumen ini untuk tujuan akhir, tahap jangka panjang, gerbang mutu, dan prioritas.
- Sumber status terkini: bagian paling atas `docs/STATUS_PROYEK.md`; riwayat pekerjaan: `docs/LOG_PEKERJAAN.md`.
- Alur kerja sekarang dijalankan ChatGPT secara mandiri. Claude tidak lagi menjadi pihak yang harus ditunggu untuk evaluasi atau keputusan.
- Branch aktif yang digunakan: `audit-bagian3-v1.6-penanggalan-festival`. Jangan pindah ke `main`, merge, atau mengubah repo `mandarin_app` tanpa instruksi eksplisit.
- Jangan mengulang pemeriksaan relasi/duplikasi FT-001–FT-340 yang sudah mencakup 340 ID. Cakupan itu bukan verifikasi faktual menyeluruh terhadap sumber primer.
- Saat melanjutkan, identifikasi batch/ID terakhir yang benar-benar disentuh di branch dan lanjutkan dari sana. Jangan mengikuti langkah lama yang sudah kedaluwarsa pada catatan historis.
- Efisiensi adalah aturan kerja: lakukan pemeriksaan terarah hanya jika hasilnya dapat mengubah keputusan atau memperbaiki artefak.
