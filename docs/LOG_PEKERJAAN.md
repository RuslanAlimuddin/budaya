# LOG PEKERJAAN — PERPUSTAKAAN BUDAYA MANDARIN

## 2026-11-29 — Uji coba CY ISI dan instruksi evaluasi

- Pengguna menetapkan Claude sebagai evaluator untuk hasil percobaan awal.
- Evaluasi dilakukan per entri dengan keputusan DITERIMA, PERLU PERBAIKAN, atau DITOLAK disertai alasan.
- Pemeriksaan mesin dilakukan terlebih dahulu: JSON sah, kesesuaian jumlah suku kata pinyin dengan jumlah karakter, duplikasi, dan kecocokan kata kunci dengan kamus.
- Penilaian isi mencakup enam aspek: ketepatan bahasa, ketepatan budaya, konteks pemakaian, kualitas bahasa Indonesia, kesesuaian struktur, dan keunikan.
- Batas kepastian evaluator: fakta budaya yang dikenal dapat dinilai; sumber/tokoh/kitab yang kurang dikenal harus ditandai perlu verifikasi, bukan diterima tanpa dasar.
- Catatan pola kesalahan harus dimasukkan ke revisi BLOK UMUM atau BLOK KATEGORI agar berlaku pada percakapan baru.
- GPT menghasilkan draf CY mode ISI untuk 10 Hanzi: 一举两得、半途而废、画蛇添足、守株待兔、掩耳盗铃、亡羊补牢、井底之蛙、一心一意、三心二意、马马虎虎.
- **Status penyimpanan:** keluaran JSON masih berada pada jawaban percakapan dan belum disalin utuh ke file repo. Jangan menganggap batch sudah tersimpan atau sudah lolos evaluasi.
- Tidak ada perubahan pada repo `mandarin_app`.

### Langkah berikutnya
Simpan keluaran JSON asli tanpa perubahan sebagai `bahan_budaya/CY/batch_01_hasil.json`, lalu pengguna mengirimkan teks yang sama ke Claude. Tunggu evaluasi sebelum membuat batch baru.


## 2026-11-29 — Evaluasi Claude batch 01 dan penerapan prompt v1.1

- Pengguna memberikan tautan folder prompt dan hasil batch yang sudah tersimpan di repo.
- Diverifikasi `CY/batch_01_hasil.json`: JSON sah, kategori CY, mode ISI, 10 entri lengkap, `selesai=true`; Hanzi sesuai daftar uji.
- Claude memutuskan 5 entri DITERIMA (CY-003, CY-004, CY-006, CY-007, CY-010), 5 PERLU PERBAIKAN (CY-001, CY-002, CY-005, CY-008, CY-009), dan tidak ada DITOLAK. Batch 01 belum memenuhi standar.
- Hasil pemeriksaan mesin yang dilaporkan Claude: jumlah suku kata pinyin sesuai jumlah Hanzi; tema valid; contoh memuat chengyu; skema sesuai prompt.
- Tujuh pola kesalahan dan alasan per entri dicatat lengkap dalam `CY/evaluasi_batch_01_claude.md`.
- Prompt `prompt/PROMPT_BUDAYA_Bagian1_v1.1.md` diverifikasi sebagai acuan terbaru. Prompt ini menggantikan versi 1.0; prompt lama tidak digunakan untuk produksi berikutnya.
- Instruksi uji ulang: percakapan ChatGPT baru, gunakan BLOK UMUM + BLOK C1 dari v1.1 dan 10 Hanzi yang sama, simpan hasil sebagai `CY/batch_01b_hasil.json`, lalu evaluasi Claude.
- Bagian 2–4 tetap ditahan sampai batch uji ulang memenuhi standar.
- Tidak ada perubahan pada repo `mandarin_app`.

### Langkah berikutnya
Buat batch 01b sesuai prompt v1.1 dalam percakapan baru; validasi dan simpan ke repo; kemudian minta Claude mengevaluasi. Jangan lanjut kategori/batch lain sebelum hasilnya memenuhi standar.
