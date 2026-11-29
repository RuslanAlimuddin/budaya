# LOG PEKERJAAN — PERPUSTAKAAN BUDAYA MANDARIN

## 2026-11-29 — Uji coba CY ISI dan instruksi evaluasi

- Pengguna menetapkan Claude sebagai evaluator untuk hasil percobaan awal.
- Evaluasi dilakukan per entri dengan keputusan DITERIMA, PERLU PERBAIKAN, atau DITOLAK disertai alasan.
- Pemeriksaan mesin dilakukan terlebih dahulu: JSON sah, kesesuaian jumlah suku kata pinyin dengan jumlah karakter, duplikasi, dan kecocokan kata kunci dengan kamus.
- Penilaian isi mencakup enam aspek: ketepatan bahasa, ketepatan budaya, konteks pemakaian, kualitas bahasa Indonesia, kesesuaian struktur, dan keunikan.
- Batas kepastian evaluator: fakta budaya yang dikenal dapat dinilai; sumber/tokoh/kitab yang kurang dikenal harus ditandai perlu verifikasi, bukan diterima tanpa dasar.
- Catatan pola kesalahan harus dimasukkan ke revisi BLOK UMUM atau BLOK KATEGORI agar berlaku pada percakapan baru.
- GPT menghasilkan draf CY mode ISI untuk 10 Hanzi: 一举两得、半途而废、画蛇添足、守株待兔、掩耳盗铃、亡羊补牢、井底之蛙、一心一意、三心二意、马马虎虎.
- Berkas batch 01 tersimpan di `CY/batch_01_hasil.json`; evaluasi Claude menyatakan 5 diterima dan 5 perlu perbaikan.
- Tidak ada perubahan pada repo `mandarin_app`.

## 2026-11-29 — Evaluasi Claude batch 01 dan penerapan prompt v1.1

- Pengguna memberikan tautan folder prompt dan hasil batch yang sudah tersimpan di repo.
- Diverifikasi `CY/batch_01_hasil.json`: JSON sah, kategori CY, mode ISI, 10 entri lengkap, `selesai=true`; Hanzi sesuai daftar uji.
- Claude memutuskan 5 entri DITERIMA (CY-003, CY-004, CY-006, CY-007, CY-010), 5 PERLU PERBAIKAN (CY-001, CY-002, CY-005, CY-008, CY-009), dan tidak ada DITOLAK. Batch 01 belum memenuhi standar.
- Tujuh pola kesalahan dan alasan per entri dicatat lengkap dalam `CY/evaluasi_batch_01_claude.md`.
- Prompt `prompt/PROMPT_BUDAYA_Bagian1_v1.1.md` diverifikasi sebagai acuan terbaru dan menggantikan versi 1.0.
- Claude meminta batch 01b memakai BLOK UMUM + BLOK C1 dari v1.1 dan 10 Hanzi yang sama.
- Bagian 2–4 tetap ditahan sampai batch uji ulang memenuhi standar.
- Tidak ada perubahan pada repo `mandarin_app`.

## 2026-11-29 — Pembuatan dan verifikasi CY batch 01b

- Pengguna secara eksplisit meminta percakapan ini diperlakukan sebagai percakapan baru agar konteks tidak hilang; instruksi ini menjadi pengecualian khusus untuk uji ulang batch 01b.
- Repo kerja diverifikasi: `RuslanAlimuddin/budaya`, branch default `main`, izin push tersedia. Repo referensi `mandarin_app` tidak disentuh.
- Prompt resmi v1.1, panduan, status, log, batch 01, dan evaluasi Claude dibaca sebelum bekerja.
- Dibuat `CY/batch_01b_hasil.json` dalam MODE ISI, menggunakan 10 Hanzi yang sama persis dengan batch 01.
- File berhasil dibuat pada commit `a36b07a5b0b2a18ed05534e323483ffa94787f43`; setelah itu diambil ulang dari GitHub dan blob SHA cocok dengan hasil unggahan: `0ac7ac9096e443a54ad216ae3627ae08004d8ab5`.
- Pemeriksaan otomatis setelah unggah: JSON sah; 10 entri; jumlah karakter dan pinyin pada semua entri cocok; semua 30 contoh memuat idiom utuh dan jumlah suku kata pinyinnya cocok dengan jumlah karakter; tidak ada nilai tema di luar daftar; `catatan_bunyi` seluruhnya null; struktur berupa pola singkat; nilai sumber sesuai MODE ISI; tidak ditemukan bentuk pinyin terlarang.
- Pemeriksaan otomatis tidak dapat memastikan seluruh kebenaran makna, kewajaran contoh, kesepadanan sinonim/antonim, atau ketepatan sumber klasik. Bagian tersebut menunggu evaluasi manusia/Claude.
- Status batch 01b: TERSIMPAN dan LOLOS PEMERIKSAAN MESIN AWAL; BELUM DINYATAKAN LOLOS STANDAR sampai evaluasi Claude diterima.
- Tidak ada perubahan pada prompt resmi dan tidak ada perubahan pada repo `mandarin_app`.

### Langkah berikutnya
Kirim file `CY/batch_01b_hasil.json` ke Claude. Simpan evaluasi per entri; jangan mulai batch atau kategori berikutnya sebelum hasil ini memenuhi standar.
