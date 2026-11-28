# PANDUAN KELANJUTAN ANTAR-PERCAKAPAN

Dokumen ini menjadi prosedur baku agar proyek Perpustakaan Budaya Mandarin dapat dilanjutkan di percakapan baru tanpa mengandalkan ingatan percakapan sebelumnya.

## Prinsip utama

**Repo adalah sumber kebenaran; percakapan hanya ruang kerja sementara.**

Jika konteks percakapan hilang atau batas token hampir tercapai, pekerjaan tidak boleh diteruskan dengan menebak. Baca kembali dokumen status dan file terakhir di GitHub.

## Berkas kendali proyek

- `docs/STATUS_PROYEK.md`: posisi proyek saat ini dan pekerjaan berikutnya.
- `docs/PANDUAN_KELANJUTAN_ANTAR_PERCAKAPAN.md`: prosedur serah-terima.
- `docs/LOG_PEKERJAAN.md`: kronologi ringkas perubahan per sesi.
- Prompt kategori: sumber instruksi utama yang tidak boleh diubah sepihak.
- `bahan_budaya/<KODE>/`: hasil batch per kategori.

## Prosedur sebelum memulai percakapan baru

1. Baca dokumen ini.
2. Baca `docs/STATUS_PROYEK.md`.
3. Baca entri terbaru di `docs/LOG_PEKERJAAN.md`.
4. Baca prompt kategori yang sedang dikerjakan.
5. Periksa file batch terakhir dan daftar Hanzi yang sudah digunakan.
6. Verifikasi branch dan commit terbaru repo `budaya`.
7. Pastikan repo `mandarin_app` tetap hanya dibaca.

## Prosedur saat bekerja

- Kerjakan satu batch dalam satu percakapan, maksimal 10 entri sesuai prompt.
- Jangan mulai batch berikutnya sebelum hasil batch saat ini tersimpan dan status diperbarui.
- Simpan JSON sebagai file tersendiri, jangan menimpa batch lama.
- Gunakan nomor batch berurutan: `batch_01_hasil.json`, `batch_02_hasil.json`, dan seterusnya.
- Catat daftar Hanzi lengkap untuk mencegah pengulangan.
- Jika hasil berhenti karena panjang jawaban, hanya entri yang lengkap yang boleh disimpan. Tandai `selesai: false` bila format prompt mengharuskannya.
- Jangan mengklaim data telah diuji jika pemeriksaan belum benar-benar dilakukan.

## Prosedur ketika mendekati batas token atau percakapan

Hentikan pekerjaan pada batas aman, jangan menunggu sampai jawaban terpotong.

Sebelum berhenti:
1. Simpan setiap hasil yang sudah lengkap ke repo.
2. Pastikan JSON dapat dibaca dan tidak terpotong.
3. Catat entri terakhir yang lengkap.
4. Catat Hanzi yang sudah dipakai pada batch dan seluruh kategori terkait.
5. Catat apa yang sudah diperiksa dan apa yang belum.
6. Perbarui `docs/STATUS_PROYEK.md`.
7. Tambahkan catatan ke `docs/LOG_PEKERJAAN.md`.
8. Tulis langkah berikutnya dalam bentuk tindakan konkret, bukan kalimat umum seperti "lanjutkan proyek".

Jika tidak sempat menyelesaikan batch, jangan menyamarkan statusnya sebagai selesai. Tandai sebagai tertunda dan jelaskan apakah ada entri yang perlu diulang atau dilanjutkan.

## Format pesan pemicu untuk percakapan baru

Gunakan pesan berikut:

> Lanjutkan proyek Perpustakaan Budaya Mandarin dari repo https://github.com/RuslanAlimuddin/budaya. Baca terlebih dahulu docs/PANDUAN_KELANJUTAN_ANTAR_PERCAKAPAN.md, docs/STATUS_PROYEK.md, dan docs/LOG_PEKERJAAN.md. Verifikasi kondisi repo dan prompt kategori yang sedang dikerjakan. Repo https://github.com/RuslanAlimuddin/mandarin_app hanya boleh dibaca sebagai referensi dan tidak boleh diubah. Lanjutkan tepat dari langkah berikutnya yang tercatat; jangan mengulang batch atau mengarang konteks yang tidak tercatat.

## Format catatan serah-terima per batch

- Tanggal:
- Kategori / kode:
- Nomor batch:
- Mode: ISI / BUAT
- Prompt yang digunakan:
- Jumlah entri lengkap:
- Hanzi entri pertama:
- Hanzi entri terakhir:
- Daftar Hanzi yang telah dipakai:
- File keluaran:
- Commit:
- Validasi otomatis:
- Pemeriksaan manual:
- Hal yang belum pasti:
- Status: selesai / tertunda / perlu revisi
- Langkah berikutnya:

## Aturan keselamatan data

- Jangan hapus batch terdahulu setelah koreksi; buat revisi bernomor atau catatan koreksi.
- Jangan mengganti file prompt tanpa persetujuan.
- Jangan menyimpan kata kunci yang tidak cocok ke kamus aplikasi sebagai entri baru secara otomatis; catat terpisah untuk ditinjau.
- Jangan menyalin lirik lagu modern atau kutipan panjang berhak cipta.
- Jangan memasukkan materi dengan atribusi palsu hanya untuk melengkapi kolom.
