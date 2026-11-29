# STATUS PROYEK — PERPUSTAKAAN BUDAYA MANDARIN

Terakhir diperbarui: 2026-11-29

## Tujuan dan batas repo
- Repo kerja: https://github.com/RuslanAlimuddin/budaya
- Repo aplikasi https://github.com/RuslanAlimuddin/mandarin_app hanya referensi baca-saja; tidak boleh diubah.
- Ikuti prompt kategori secara persis; jangan mengarang skema, sumber, asal-usul, atau atribusi.

## Prompt yang berlaku
- Acuan Bagian 1: `prompt/PROMPT_BUDAYA_Bagian1_v1.1.md`.
- v1.1 menggantikan versi 1.0. Prompt lama bukan acuan produksi.
- Bagian 1: CY, YY, GY, GE. Prompt Bagian 2–4 belum tersedia/diotorisasi; jangan mengarang atau mengerjakannya.
- Ada usulan untuk memperjelas asal-usul dengan menyebut tokoh dan pihak yang berbicara bila diketahui. Usulan ini belum diterapkan ke prompt; tunggu keputusan pengguna/evaluator.

## CY — batch 01 dan 01b
- `CY/batch_01_hasil.json`: evaluasi Claude pertama menghasilkan 5 DITERIMA dan 5 PERLU PERBAIKAN; batch pertama belum lolos.
- `CY/batch_01b_hasil.json`: memakai 10 Hanzi yang sama.
- Evaluasi Claude terbaru: **10/10 DITERIMA**. Ketujuh pola kesalahan batch pertama dinyatakan hilang.
- Pemeriksaan Claude: struktur kolom sesuai prompt; jumlah pinyin sesuai Hanzi; tema valid; contoh memuat idiom; 38 kemunculan 不 dan 一 benar (bù/yī); catatan_bunyi null; sumber sesuai MODE ISI.
- Koreksi pemeriksaan pinyin yang sempat salah: suku kata yì pada karakter 意 bukan pelanggaran aturan 一.
- Catatan kurasi yang belum diterapkan: tema CY-003 (画蛇添足) akan ditangani Claude; asal-usul 半途而废 tetap kosong sampai sumbernya terverifikasi.
- Status CY: **BLOK UMUM dan C1 dinyatakan memenuhi standar**.

## Batch uji kategori lain — 5 entri per kategori
Ketiga file dibuat dengan prompt v1.1 MODE ISI, masing-masing lima entri dari daftar pengguna:
- YY: `YY/batch_01_hasil.json` — 三个臭皮匠，顶个诸葛亮 / 一寸光阴一寸金 / 一分耕耘，一分收获 / 种瓜得瓜，种豆得豆 / 车到山前必有路.
- GY: `GY/batch_01_hasil.json` — 吃醋 / 拍马屁 / 走后门 / 开夜车 / 炒鱿鱼.
- GE: `GE/batch_01_hasil.json` — 学而时习之，不亦说乎 / 三人行，必有我师焉 / 己所不欲，勿施于人 / 知之为知之，不知为不知，是知也 / 上善若水.

### Pemeriksaan mesin setelah unggah
- Ketiga file berhasil diparse sebagai JSON dan masing-masing memiliki 5 entri dengan kategori/mode yang benar.
- Pinyin entri dan contoh diperiksa terhadap jumlah karakter Hanzi; dialog mini GY juga diperiksa.
- GE diperiksa ulang dan dilengkapi menjadi 3 contoh per entri sesuai minimum prompt.
- Tema menggunakan nilai dari daftar resmi; `catatan_bunyi` null; sumber sesuai MODE ISI.
- Pemeriksaan mesin bukan penilaian akhir atas kebenaran makna, kealamian, tata bahasa, asal-usul, atribusi, dan kualitas budaya.
- Status ketiga batch: **TERUNGGAH, MENUNGGU EVALUASI CLAUDE**.

## Status ringkas
| Kategori | Status |
|---|---|
| CY — batch 01 | Dievaluasi; belum lolos |
| CY — batch 01b | **10/10 DITERIMA; lulus standar** |
| YY — batch 01 | Tersimpan; menunggu evaluasi Claude |
| GY — batch 01 | Tersimpan; menunggu evaluasi Claude |
| GE — batch 01 | Tersimpan; menunggu evaluasi Claude |
| Kategori 5–16 | Menunggu prompt resmi dan persetujuan |

## Langkah berikutnya
1. Kirim YY, GY, dan GE batch 01 kepada Claude untuk evaluasi per entri.
2. Catat keputusan DITERIMA / PERLU PERBAIKAN / DITOLAK beserta alasannya.
3. Perbaiki hanya berdasarkan temuan evaluasi, lalu validasi ulang.
4. Jangan mulai batch berikutnya atau meminta Bagian 2–4 sampai tiga kategori uji ini memenuhi standar.
