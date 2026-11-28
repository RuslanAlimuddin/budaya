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
