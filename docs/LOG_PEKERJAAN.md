# LOG PEKERJAAN — PERPUSTAKAAN BUDAYA MANDARIN

## 2026-11-29 — Uji coba CY ISI dan instruksi evaluasi
- Pengguna menetapkan Claude sebagai evaluator dengan keputusan per entri: DITERIMA, PERLU PERBAIKAN, atau DITOLAK.
- Pemeriksaan mesin mencakup JSON, kesesuaian jumlah suku kata pinyin dengan karakter, duplikasi, tema, dan kecocokan kata kunci.
- Penilaian isi mencakup ketepatan bahasa/budaya, konteks pemakaian, kualitas bahasa Indonesia, struktur, dan keunikan.
- Batch CY 01 pertama menghasilkan 5 diterima dan 5 perlu perbaikan. Evaluasi rinci tersimpan di `CY/evaluasi_batch_01_claude.md`.
- Prompt v1.1 ditetapkan sebagai acuan terbaru. Repo `mandarin_app` tidak diubah.

## 2026-11-29 — CY batch 01b lulus
- Pengguna menyampaikan hasil evaluasi Claude: 10 dari 10 entri CY batch 01b DITERIMA.
- Ketujuh pola kesalahan batch 01 dinyatakan sudah hilang.
- Claude melaporkan struktur kolom benar, pinyin sesuai, tema valid, contoh memuat idiom, seluruh 38 kemunculan 不/一 benar sebagai bù/yī, catatan_bunyi null, dan sumber MODE ISI benar.
- Peringatan awal terhadap yì pada karakter 意 dikoreksi sebagai false positive; yì pada 意 memang benar.
- BLOK UMUM dan C1 (CY) dinyatakan memenuhi standar.
- Usulan menambah instruksi tentang tokoh dan pihak yang berbicara dalam asal-usul dicatat, tetapi prompt v1.1 tidak diubah tanpa persetujuan. Tema CY-003 ditunda untuk kurasi Claude; asal-usul 半途而废 tetap kosong sampai diverifikasi.

## 2026-11-29 — Pembuatan batch uji YY, GY, GE
- Atas usulan evaluator, dibuat tiga batch kecil, masing-masing lima entri, dengan BLOK UMUM + blok kategori C2/C3/C4 dari prompt v1.1 dan MODE ISI.
- YY: `YY/batch_01_hasil.json`, lima pepatah: 三个臭皮匠，顶个诸葛亮 / 一寸光阴一寸金 / 一分耕耘，一分收获 / 种瓜得瓜，种豆得豆 / 车到山前必有路.
- GY: `GY/batch_01_hasil.json`, lima ungkapan: 吃醋 / 拍马屁 / 走后门 / 开夜车 / 炒鱿鱼.
- GE: `GE/batch_01_hasil.json`, lima kutipan: 学而时习之，不亦说乎 / 三人行，必有我师焉 / 己所不欲，勿施于人 / 知之为知之，不知为不知，是知也 / 上善若水.
- Semua file diunggah ke repo `budaya`. GE diperbarui lagi agar setiap entri memiliki minimal tiga contoh sesuai prompt.
- Validasi pasca-unggah memeriksa parse JSON, jumlah entri, pinyin entri/contoh, dialog mini GY, tema, dan sumber MODE ISI. Ketiga file masih memerlukan evaluasi isi oleh Claude.
- Commit awal YY: `8c466dbc8fee6e9468431a5ae7df4ddcf223764c`; GY: `b08574c437cb1dd5571896384969c2b4beb77eef`; GE diperbarui pada commit `42cc947d83932ee258319e1efeed14fe9672ae94`.
- Tidak ada perubahan pada repo referensi `mandarin_app`.

### Langkah berikutnya
Kirim ketiga tautan batch YY, GY, dan GE kepada Claude untuk evaluasi per entri. Jangan mulai batch kategori lain atau Bagian 2–4 sebelum hasil uji ini dinilai.


## 2026-11-29 — Uji ulang YY, GY, GE batch 01b dengan prompt v1.2
- Mengikuti temuan evaluasi Claude atas 15 entri batch 01, dibuat ulang tiga batch kecil memakai prompt resmi `prompt/PROMPT_BUDAYA_Bagian1_v1.2.md`.
- YY: `YY/batch_01b_hasil.json`; Hanzi sama dengan batch 01. Diperbaiki bentuk alternatif/pasangan pepatah, struktur pola kalimat, nuansa padanan, pesan moral, dan sumber kata kunci.
- GY: `GY/batch_01b_hasil.json`; Hanzi sama dengan batch 01. Asal-usul yang tidak pasti tidak dipaksakan, pemisahan diuji ulang, contoh pemisahan diperbaiki atau dikosongkan, tanda baca dialog diperbaiki, dan kata kunci yang bukan bagian ungkapan dikosongkan.
- GE: `GE/batch_01b_hasil.json`; Hanzi sama dengan batch 01. Semua contoh menjadi kalimat pemakaian modern, konteks dibedakan dari asal-usul, dan catatan klasik diperbaiki (termasuk 说 yuè, 知 zhì = 智, serta 子路 sebagai lawan bicara pada kutipan yang relevan).
- Pemeriksaan otomatis: ketiga file valid JSON, masing-masing 5 entri, kolom kategori tersedia, pinyin entri/contoh/dialog GY sesuai jumlah karakter Hanzi, tidak ada contoh GE yang hanya mengulang kutipan.
- File berhasil diunggah ke repo. Commit terakhir per file: YY `6e1ddfd57ecc4d6da914b20c4fbe16a52cac1858`; GY `cdce1847971e0572819ca6cc45c6cc34b1be5292`; GE `b93ce252cb8155e66e6e99c11b32e63098bfd8b7`.
- Status: **MENUNGGU EVALUASI CLAUDE**. Belum memulai kategori baru atau Bagian 2.
