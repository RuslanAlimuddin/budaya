# STATUS PROYEK — PERPUSTAKAAN BUDAYA MANDARIN

Terakhir diperbarui: 2026-11-29

## Tujuan dan batas repo
- Repo kerja tunggal: https://github.com/RuslanAlimuddin/budaya
- Repo aplikasi https://github.com/RuslanAlimuddin/mandarin_app hanya referensi baca-saja. Tidak boleh mengubah file atau folder di sana.
- Semua hasil budaya, dokumen pengendali, dan alat bantu disimpan di repo `budaya`.
- Ikuti prompt kategori secara persis; jangan mengarang skema, sumber, asal-usul, atau atribusi.

## Prompt yang berlaku
- Prompt produksi terbaru: `prompt/PROMPT_BUDAYA_Bagian1_v1.1.md` (295 baris menurut informasi Claude; isi sudah dibaca dari repo).
- v1.1 menggantikan prompt versi 1.0. Gunakan v1.1 untuk semua pekerjaan berikutnya pada Bagian 1.
- `prompt/PROMPT_BUDAYA_Bagian1_Umum_dan_Kategori_1-4.md` adalah versi lama dan bukan acuan produksi selama v1.1 berlaku.
- Bagian 1 mencakup CY, YY, GY, GE. Prompt Bagian 2–4 (kategori 5–16) belum tersedia/diotorisasi; jangan mengarang atau mengerjakannya.

## Hasil batch CY 01 — evaluasi pertama
Berkas asli: `CY/batch_01_hasil.json`  
Pemeriksaan independen GPT: JSON sah, 10 entri, kategori CY, mode ISI, selesai=true.  
Daftar Hanzi: 一举两得、半途而废、画蛇添足、守株待兔、掩耳盗铃、亡羊补牢、井底之蛙、一心一意、三心二意、马马虎虎.

Hasil evaluasi Claude:
- DITERIMA: CY-003 画蛇添足, CY-004 守株待兔, CY-006 亡羊补牢, CY-007 井底之蛙, CY-010 马马虎虎.
- PERLU PERBAIKAN: CY-001 一举两得, CY-002 半途而废, CY-005 掩耳盗铃, CY-008 一心一意, CY-009 三心二意.
- DITOLAK: tidak ada.
- Kesimpulan: batch 01 **belum memenuhi standar** dan harus diuji ulang.
- Evaluasi rinci dan tujuh pola kesalahan tersimpan di `CY/evaluasi_batch_01_claude.md`.

## Tujuh perbaikan prompt yang sudah masuk v1.1
1. `catatan_bunyi` null kecuali bacaan khusus.
2. 不 selalu `bù`, 一 selalu `yī`, termasuk seluruh contoh; cek ulang.
3. Padanan Indonesia hanya peribahasa baku yang setara; selain itu null.
4. Sinonim/antonim hanya chengyu atau ungkapan baku yang benar-benar sepadan.
5. `struktur` hanya pola singkat; uraian di `catatan`.
6. Nilai `sumber` dibedakan untuk daftar pengguna + GPT, buatan GPT, dan salinan sumber internet.
7. Kata kunci hanya kata sulit; tema lebih selektif; terjemahan contoh tidak monoton.

## Status kategori
| Kategori | Status |
|---|---|
| CY — batch 01 | Tersimpan dan dievaluasi; BELUM MEMENUHI STANDAR |
| CY — batch 01b | Menunggu pembuatan ulang memakai prompt v1.1 dalam percakapan baru |
| YY | Belum dimulai |
| GY | Belum dimulai |
| GE | Belum dimulai |
| Kategori 5–16 | Menunggu prompt resmi |

## Langkah berikutnya
1. Buka percakapan ChatGPT baru.
2. Gunakan v1.1: BLOK UMUM (B), BLOK C1 (CY), lalu MODE ISI dengan 10 Hanzi yang sama seperti batch 01.
3. Simpan hasil sebagai `CY/batch_01b_hasil.json`; validasi JSON dan seluruh aturan v1.1.
4. Kirim batch 01b ke Claude untuk evaluasi per entri.
5. Jangan mulai batch baru atau meminta Bagian 2–4 sebelum uji ulang memenuhi standar.

## Dokumen pengendali
- `docs/STATUS_PROYEK.md`
- `docs/PANDUAN_KELANJUTAN_ANTAR_PERCAKAPAN.md`
- `docs/LOG_PEKERJAAN.md`
- `CY/evaluasi_batch_01_claude.md`
