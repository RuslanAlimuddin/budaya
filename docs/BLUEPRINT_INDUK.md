# BLUEPRINT INDUK — PERPUSTAKAAN BUDAYA MANDARIN

Versi: 1.0  
Tanggal konsolidasi: 2026-12-13  
Repo kerja: `RuslanAlimuddin/budaya`  
Branch kerja: `audit-bagian3-v1.6-penanggalan-festival`

## 1. Arah dan tujuan akhir

Membangun perpustakaan budaya Mandarin yang luas, mendalam, dapat ditelusuri sumbernya, akurat secara bahasa dan budaya, serta siap digunakan sebagai sumber konten untuk aplikasi pembelajaran Mandarin offline.

Perpustakaan ini bukan sekadar kumpulan definisi atau JSON yang berdiri sendiri. Setiap entri harus membantu pembaca memahami:
- apa bentuk budaya/ungkapan tersebut;
- bagaimana makna dan penggunaannya;
- siapa atau komunitas mana yang mempraktikkannya;
- di mana dan kapan ia berkembang atau dilakukan;
- bagaimana sejarah, variasi regional, dan perubahan maknanya;
- sumber apa yang mendukung keterangan tersebut;
- bagaimana entri itu berhubungan dengan entri budaya lain.

Tujuan akhirnya adalah membentuk **basis pengetahuan budaya Mandarin yang terstruktur dan saling terhubung**, bukan mengejar jumlah entri sebanyak-banyaknya.

## 2. Cakupan kategori

Enam belas kategori yang menjadi cakupan proyek:

| No. | Kode | Kategori | Fokus |
|---:|---|---|---|
| 1 | CY | 成语 | Idiom empat karakter dan ungkapan mapan |
| 2 | YY | 谚语 | Pepatah dan peribahasa |
| 3 | GY | 惯用语 | Ungkapan idiomatis sehari-hari |
| 4 | GE | 格言/名言 | Maksim dan kutipan |
| 5 | YU | 寓言 | Fabel dan cerita bermuatan moral |
| 6 | ER | 儿歌/童谣 | Lagu dan rima anak |
| 7 | XH | 歇后语 | Ungkapan dua bagian |
| 8 | MG | 民歌 | Lagu rakyat |
| 9 | TK | 谜语/文字游戏 | Teka-teki dan permainan bahasa |
| 10 | FL | 哲学 | Filsafat Tiongkok |
| 11 | SM | 吉祥文化 | Simbol dan kepercayaan keberuntungan |
| 12 | FT | 节日 | Festival dan tradisi |
| 13 | SF | 书法 | Kaligrafi |
| 14 | LM | 励志语录 | Kutipan motivasi |
| 15 | TG | 传统游戏 | Permainan tradisional |
| 16 | YX | 演讲/修辞 | Pidato dan retorika |

Kode untuk kategori 13–16 di atas adalah label kerja sementara sampai nama folder dan kode resminya ditetapkan dalam struktur repository. Jangan membuat folder atau mengganti kode secara sepihak bila repository sudah menetapkan nomenklatur berbeda.

## 3. Prinsip kerja yang tidak boleh dilanggar

1. **Sumber lebih penting daripada jumlah.** Jangan mengisi detail yang tidak diketahui dengan dugaan.
2. **Pisahkan fakta, versi populer, kepercayaan, interpretasi, dan ketidakpastian.**
3. **Pertahankan variasi daerah dan komunitas.** Jangan mengubah satu praktik lokal menjadi seolah-olah berlaku di seluruh Tiongkok.
4. **Jangan memaksakan asal-usul atau atribusi tokoh.** Gunakan null bila bukti tidak cukup.
5. **Jaga hak cipta.** Jangan menyalin lirik atau terjemahan modern yang masih dilindungi; buat terjemahan sendiri bila diperbolehkan.
6. **Jangan mengulang pekerjaan yang sudah lulus tanpa alasan konkret.** Periksa hanya bagian yang terkena dampak temuan baru.
7. **Jangan menyatukan entri hanya karena tema, tanggal, atau fungsi mirip.** Deduplikasi harus berdasarkan identitas yang didukung bukti.
8. **Jangan menghapus sejarah data.** Koreksi dilakukan secara terkendali; batch historis dipertahankan kecuali pengguna menyetujui perubahan spesifik.
9. **Prompt resmi tidak diubah tanpa persetujuan pengguna.**
10. **Repo mandarin_app hanya referensi baca-saja.** Tidak ada perubahan ke repo tersebut dalam proyek ini.
11. **Semua pekerjaan dilakukan mandiri oleh ChatGPT.** Claude tidak lagi menjadi anggota alur kerja aktif; catatan evaluasi lama dari Claude tetap menjadi bukti historis, bukan instruksi untuk menunggu Claude.
12. **Efisiensi.** Satu pemeriksaan harus menjawab pertanyaan yang jelas; jangan melakukan pemeriksaan berulang yang tidak mengubah keputusan.

## 4. Tahapan jangka panjang

### Tahap 0 — Tata kelola dan kendali proyek
- Tetapkan repo/branch kerja, aturan persetujuan, struktur dokumen, dan prosedur checkpoint.
- Jadikan repository sumber kebenaran, bukan percakapan.
- Catat status aktual dan langkah berikutnya setelah perubahan bermakna.

**Kriteria selesai:** batas repo, branch, prompt, aturan persetujuan, dan sistem serah-terima terdokumentasi.

### Tahap 1 — Standar dan skema data
- Konsolidasikan blok umum, aturan kategori, skema JSON, sumber, hak cipta, pinyin, dan aturan ketidakpastian.
- Uji prompt dengan batch kecil sesuai ukuran yang ditetapkan prompt.
- Perbaiki aturan hanya berdasarkan kegagalan yang benar-benar ditemukan.

**Kriteria selesai:** setiap kategori memiliki prompt dan skema yang jelas; validasi mesin dan pemeriksaan isi memiliki batas tanggung jawab yang tegas.

### Tahap 2 — Penambangan dan pengayaan konten
- Kerjakan kategori sesuai urutan dan prioritas yang disepakati.
- Gunakan sumber primer/resmi bila tersedia, lalu sumber akademik atau referensi tepercaya.
- Catat variasi nama, komunitas, lokasi, periode, konteks, dan sumber.
- Simpan batch asli; uji ulang memakai akhiran versi tanpa menimpa batch sebelumnya.

**Kriteria selesai per batch:** JSON lengkap dan valid, pemeriksaan struktur lulus, sumber dapat ditelusuri, dan penilaian isi selesai.

### Tahap 3 — Kurasi dan koreksi
- Pisahkan kesalahan format, bahasa, fakta, sejarah, atribusi, budaya, hak cipta, dan kualitas contoh.
- Koreksi hanya entri yang memiliki temuan.
- Jangan mengulang seluruh batch bila temuan hanya menyangkut sebagian entri.
- Simpan alasan koreksi dan status sebelum/sesudah.

**Kriteria selesai:** semua temuan yang wajib diperbaiki ditangani atau diberi status terbuka dengan alasan yang jelas.

### Tahap 4 — Jaringan pengetahuan dan deduplikasi
- Buat relasi identitas sama, alias, varian lokal, festival induk-adat lokal, hubungan kalender, hubungan historis, pasangan komplementer, dan hubungan tematik.
- Bedakan relasi kuat dari kemiripan umum.
- Jangan menghapus ID historis; konsolidasi inventaris aktif dilakukan melalui register.
- Periksa kandidat baru terhadap register agar duplikasi tidak bertambah.

**Kriteria selesai:** register relasi terpelihara, setiap relasi punya alasan dan tingkat keyakinan, dan cakupan audit dinyatakan dengan jujur.

### Tahap 5 — Kelengkapan lintas kategori
- Tinjau kesenjangan cakupan: wilayah, kelompok etnis, periode sejarah, jenis praktik, aliran pemikiran, dan bentuk budaya.
- Tambahkan kategori 13–16 setelah prompt, skema, dan uji kecilnya siap.
- Hindari penambahan entri yang hanya mengulang informasi kategori lain.
- Hubungkan entri lintas kategori bila hubungan substantif didukung bukti.

**Kriteria selesai:** keenam belas kategori memiliki struktur, standar, dan rencana cakupan; kesenjangan besar diketahui dan diprioritaskan.

### Tahap 6 — Persiapan integrasi aplikasi
- Rancang pemetaan data budaya ke format konsumsi aplikasi tanpa mengubah repo aplikasi.
- Tentukan ID stabil, kategori, tag, pinyin, tingkat bahasa, relasi, sumber, dan hak cipta.
- Tentukan subset konten yang cocok untuk pembelajaran, pencarian, penjelasan budaya, dan latihan Mandarin.
- Uji ekspor pada salinan/artefak terpisah.

**Kriteria selesai:** spesifikasi integrasi dan contoh ekspor dapat diuji tanpa mengubah aplikasi produksi.

### Tahap 7 — Validasi akhir dan rilis
- Jalankan pemeriksaan integritas seluruh dataset: JSON, ID, referensi silang, duplikasi, sumber, lisensi, dan konsistensi skema.
- Audit sampel berbasis risiko, bukan mengulang semua pemeriksaan tanpa tujuan.
- Dokumentasikan keterbatasan dan tanggal verifikasi.
- Siapkan versi rilis, changelog, dan prosedur pembaruan.

**Kriteria selesai:** dataset memiliki versi, dokumentasi, validasi yang dapat diulang, serta catatan keterbatasan yang transparan.

## 5. Gerbang mutu untuk setiap entri

Setiap entri melewati gerbang berikut sesuai relevansinya:

1. **Struktur:** JSON dapat diparse, field sesuai skema, tipe data benar, ID unik.
2. **Bahasa:** Hanzi, pinyin, nada, terjemahan, contoh, dan istilah teknis tepat.
3. **Makna/pemakaian:** makna tidak menyimpang; contoh alami dan benar-benar menunjukkan pemakaian.
4. **Budaya/sejarah:** komunitas, wilayah, waktu, tokoh, asal-usul, dan variasi tidak digeneralisasi.
5. **Sumber:** klaim penting memiliki rujukan yang dapat ditelusuri; sumber tidak dipalsukan.
6. **Hak cipta:** lirik, kutipan, dan terjemahan diperlakukan sesuai status haknya.
7. **Keterhubungan:** kandidat duplikasi dan relasi diperiksa terhadap register yang ada.
8. **Status:** DITERIMA / PERLU PERBAIKAN / DITOLAK atau status kerja lain yang ditentukan prompt, dengan alasan yang dapat diaudit.

Lulus validasi JSON tidak sama dengan lulus validasi fakta. Keduanya harus dilaporkan terpisah.

## 6. Peta posisi proyek saat konsolidasi

| Bagian | Posisi yang diketahui | Perlakuan berikutnya |
|---|---|---|
| Bagian 1 — CY/YY/GY/GE | Dinyatakan memenuhi standar berdasarkan hasil uji dan evaluasi historis | Pertahankan; koreksi hanya jika ada temuan spesifik |
| Bagian 2 — YU/ER/XH/MG | Dinyatakan memenuhi standar; 22/25 diterima pada uji 01b, tiga catatan minor ditangani saat kurasi | Tidak perlu retest penuh |
| Bagian 3 — TK/FL/SM/FT | Prompt v2.0 tersedia; pekerjaan batch dan audit lanjutan telah berjalan pada branch kerja | Lanjutkan dari status batch/temuan terakhir, bukan dari catatan lama 10 Desember |
| FT-001–FT-340 | 68 batch; register relasi mencakup 340 ID, 11 kelompok duplikasi, 47 relasi semantik, 8 kelompok induk/lokal | Jangan mengulang pemeriksaan relasi yang sudah selesai; tangani koreksi spesifik dan metadata |
| Bagian 4 — kategori 13–16 | Belum menjadi bagian dari struktur kategori yang telah terkonfirmasi | Siapkan setelah konsolidasi Bagian 3 dan desain prompt |

Catatan: hasil evaluasi historis tidak otomatis membuktikan setiap koreksi minor telah diterapkan pada seluruh berkas aktif. Verifikasi hanya bila pekerjaan berikutnya bergantung pada status koreksi tersebut.

## 7. Rencana jangka pendek — urutan kerja konkret

### P0 — Rapikan sumber kebenaran proyek
- Tetapkan blueprint ini sebagai peta jangka panjang.
- Perbarui STATUS_PROYEK, LOG_PEKERJAAN, dan panduan serah-terima agar tidak bertentangan.
- Perbaiki catatan cakupan register FT yang masih menyebut 262/78, karena daftar reviewed_ids dan hitungannya menunjukkan 340/340 untuk pemeriksaan relasi/duplikasi.
- Tegaskan bahwa pemeriksaan relasi/duplikasi bukan verifikasi fakta primer menyeluruh.

### P1 — Selesaikan pekerjaan Bagian 3 yang sedang berjalan
- Lanjutkan dari batch/ID terakhir yang benar-benar sedang ditinjau.
- Untuk FT, ikuti urutan koreksi yang telah disepakati; jangan membuka kembali relasi 001–340 tanpa pemicu baru.
- Catat hanya koreksi, temuan baru, atau keputusan yang mengubah status.

### P2 — Penutupan Bagian 3
- Pastikan TK, FL, SM, dan FT memiliki status batch, koreksi, serta validasi yang jelas.
- Tutup hanya temuan terbuka; jangan mengulang bagian yang sudah memenuhi standar.
- Susun ringkasan kelulusan dan batasan kualitas Bagian 3.

### P3 — Rancang Bagian 4
- Audit kebutuhan cakupan untuk 书法, 励志语录, 传统游戏, 演讲/修辞.
- Susun prompt dan skema kategori yang tidak tumpang tindih.
- Uji batch kecil sebelum produksi.

### P4 — Bangun indeks lintas kategori dan spesifikasi integrasi
- Gunakan register relasi dan ID stabil.
- Rancang struktur ekspor yang dapat dikonsumsi aplikasi.
- Jangan mengubah mandarin_app.

## 8. Aturan memilih pekerjaan berikutnya

Sebelum memulai pekerjaan baru, jawab tiga pertanyaan:
1. Temuan atau kebutuhan apa yang membuat pekerjaan ini perlu dilakukan sekarang?
2. Artefak/keputusan mana yang akan berubah setelah pekerjaan selesai?
3. Bagaimana hasilnya membuktikan bahwa proyek semakin dekat ke tujuan akhir?

Jika tidak ada jawaban konkret, pekerjaan tersebut ditunda. Jangan melakukan audit, pencarian, atau penambahan konten hanya agar terlihat sibuk.

## 9. Format checkpoint wajib

Setiap checkpoint yang bermakna mencatat:
- tanggal;
- branch dan commit;
- kategori/ID/batch yang disentuh;
- file yang berubah;
- tindakan dan alasan;
- hasil validasi;
- keputusan yang sudah disetujui;
- temuan yang masih terbuka;
- langkah berikutnya yang paling kecil dan relevan.

**Status dokumen:** blueprint induk proyek. Dokumen status dan log tetap menjadi catatan keadaan aktual; blueprint ini menjelaskan arah, urutan, gerbang mutu, dan kriteria selesai.
