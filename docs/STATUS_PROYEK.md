# STATUS PROYEK — PERPUSTAKAAN BUDAYA MANDARIN

Terakhir diperbarui: 2026-11-29

## Tujuan dan batas repo
- Repo kerja tunggal: https://github.com/RuslanAlimuddin/budaya
- Repo aplikasi https://github.com/RuslanAlimuddin/mandarin_app hanya referensi baca-saja. Tidak boleh mengubah file atau folder di sana.
- Semua hasil budaya, dokumen pengendali, dan alat bantu disimpan di repo `budaya`.
- Ikuti prompt kategori secara persis; jangan mengarang skema, sumber, asal-usul, atau atribusi.

## Prompt yang berlaku
- Prompt produksi terbaru: `prompt/PROMPT_BUDAYA_Bagian1_v1.1.md`.
- v1.1 menggantikan prompt versi 1.0. Gunakan v1.1 untuk semua pekerjaan berikutnya pada Bagian 1.
- `prompt/PROMPT_BUDAYA_Bagian1_Umum_dan_Kategori_1-4.md` adalah versi lama dan bukan acuan produksi selama v1.1 berlaku.
- Bagian 1 mencakup CY, YY, GY, GE. Prompt Bagian 2–4 (kategori 5–16) belum tersedia/diotorisasi; jangan mengarang atau mengerjakannya.

## Hasil batch CY 01 — evaluasi pertama
Berkas: `CY/batch_01_hasil.json`  
Pemeriksaan independen GPT: JSON sah, 10 entri, kategori CY, mode ISI, selesai=true.  
Daftar Hanzi: 一举两得、半途而废、画蛇添足、守株待兔、掩耳盗铃、亡羊补牢、井底之蛙、一心一意、三心二意、马马虎虎.

Hasil evaluasi Claude:
- DITERIMA: CY-003 画蛇添足, CY-004 守株待兔, CY-006 亡羊补牢, CY-007 井底之蛙, CY-010 马马虎虎.
- PERLU PERBAIKAN: CY-001 一举两得, CY-002 半途而废, CY-005 掩耳盗铃, CY-008 一心一意, CY-009 三心二意.
- DITOLAK: tidak ada.
- Kesimpulan: batch 01 **belum memenuhi standar**.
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
| CY — batch 01b | Tersimpan dan lolos pemeriksaan mesin awal; MENUNGGU EVALUASI CLAUDE |
| YY | Belum dimulai |
| GY | Belum dimulai |
| GE | Belum dimulai |
| Kategori 5–16 | Menunggu prompt resmi |

## Hasil uji ulang CY batch 01b
- Berkas: `CY/batch_01b_hasil.json`.
- Prompt: `prompt/PROMPT_BUDAYA_Bagian1_v1.1.md`, MODE ISI.
- Sepuluh Hanzi sama dengan batch 01; tidak ada penambahan kategori atau perubahan pada repo referensi.
- Pemeriksaan setelah unggah: JSON berhasil diparse; 10 entri lengkap; seluruh ID, kategori, nilai sumber, tema, tingkat, nuansa, register, dan jumlah karakter diperiksa.
- Pinyin entri dan semua contoh: jumlah suku kata sama dengan jumlah karakter Hanzi; setiap contoh memuat chengyu terkait.
- `catatan_bunyi` null pada seluruh entri; struktur hanya pola singkat; tidak ditemukan bentuk pinyin terlarang `bú`, `yí`, atau penggunaan `yì` untuk karakter 一.
- Hasil pemeriksaan mesin **bukan** pengganti evaluasi makna, kewajaran bahasa, dan ketepatan budaya oleh Claude.
- Commit penyimpanan batch 01b: `a36b07a5b0b2a18ed05534e323483ffa94787f43`.
- Blob SHA terverifikasi: `0ac7ac9096e443a54ad216ae3627ae08004d8ab5`.

## Langkah berikutnya
1. Kirim `CY/batch_01b_hasil.json` ke Claude untuk evaluasi per entri.
2. Catat keputusan DITERIMA / PERLU PERBAIKAN / DITOLAK dan alasan Claude.
3. Jika belum lolos, perbaiki hanya sesuai hasil evaluasi lalu lakukan pemeriksaan ulang.
4. Jangan mulai batch CY berikutnya, kategori YY/GY/GE, atau meminta Bagian 2–4 sebelum batch 01b dinyatakan memenuhi standar.

## Dokumen pengendali
- `docs/STATUS_PROYEK.md`
- `docs/PANDUAN_KELANJUTAN_ANTAR_PERCAKAPAN.md`
- `docs/LOG_PEKERJAAN.md`
- `CY/evaluasi_batch_01_claude.md`
