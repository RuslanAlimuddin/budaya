# EVALUASI CLAUDE — CY BATCH 01

Tanggal evaluasi: 2026-11-29  
Berkas yang dievaluasi: `CY/batch_01_hasil.json`  
Kategori/mode: CY — ISI  
Jumlah: 10 entri  
Prompt yang digunakan saat menghasilkan batch: versi sebelum v1.1

## Ringkasan keputusan

- **DITERIMA (5):** CY-003 画蛇添足, CY-004 守株待兔, CY-006 亡羊补牢, CY-007 井底之蛙, CY-010 马马虎虎.
- **PERLU PERBAIKAN (5):** CY-001 一举两得, CY-002 半途而废, CY-005 掩耳盗铃, CY-008 一心一意, CY-009 三心二意.
- **DITOLAK:** tidak ada.

Lima entri yang diterima tetap memerlukan perbaikan kecil yang menurut evaluator dapat ditangani dengan skrip. Lima entri lainnya perlu diperbaiki sesuai alasan di bawah. Status batch secara keseluruhan: **BELUM MEMENUHI STANDAR** dan harus diuji ulang.

## Pemeriksaan mesin menurut Claude

Claude melaporkan:
- JSON dapat diperiksa dengan skrip.
- Semua 10 entri memiliki jumlah suku kata pinyin yang sama dengan jumlah Hanzi.
- Semua tema termasuk dalam daftar 22 nilai.
- Semua contoh kalimat memuat chengyu secara utuh.
- Struktur kolom sesuai prompt yang digunakan, tanpa kolom tambahan buatan.

Catatan: hasil pemeriksaan ini adalah laporan evaluator Claude. Pemeriksaan independen tambahan oleh GPT belum dilakukan.

## Ketepatan budaya dan sumber klasik

Claude menyatakan sumber-sumber berikut cocok dengan pengetahuannya, tetapi pencocokan dilakukan dari ingatan dan belum melalui pemeriksaan langsung ke teks kitab:
| Chengyu | Sumber yang disebut |
|---|---|
| 画蛇添足 | 战国策·齐策二 |
| 守株待兔 | 韩非子·五蠹 |
| 掩耳盗铃 | 吕氏春秋·自知 |
| 亡羊补牢 | 战国策·楚策四 |
| 井底之蛙 | 庄子·秋水 |

Asal-usul untuk 一举两得, 一心一意, 三心二意, dan 马马虎虎 dibiarkan kosong; Claude menilai keputusan itu tepat. Untuk CY-007 井底之蛙, catatan perlu menyebut bentuk dalam 庄子·秋水 adalah **坎井之蛙**, sedangkan **井底之蛙** merupakan bentuk ringkas yang muncul kemudian.

## Keputusan per entri dan alasan

| ID | Hanzi | Keputusan | Alasan |
|---|---|---|---|
| CY-001 | 一举两得 | PERLU PERBAIKAN | Kalimat terjemahan penutup diulang persis tiga kali. |
| CY-002 | 半途而废 | PERLU PERBAIKAN | Kolom struktur salah; 半途 + 而废 adalah pola 2+2, bukan 1+3. |
| CY-003 | 画蛇添足 | DITERIMA | Hanya memerlukan perbaikan kecil yang dapat ditangani dengan skrip. |
| CY-004 | 守株待兔 | DITERIMA | Hanya memerlukan perbaikan kecil yang dapat ditangani dengan skrip. Padanan “mengharapkan durian runtuh” hanya mirip sebagian dan akan dikosongkan. |
| CY-005 | 掩耳盗铃 | PERLU PERBAIKAN | Pinyin 不 pada contoh ditulis bú, padahal aturan yang diminta adalah bù. |
| CY-006 | 亡羊补牢 | DITERIMA | Hanya memerlukan perbaikan kecil yang dapat ditangani dengan skrip. |
| CY-007 | 井底之蛙 | DITERIMA | Hanya memerlukan perbaikan kecil yang dapat ditangani dengan skrip; asal bentuk klasik perlu diperjelas sebagai 坎井之蛙. |
| CY-008 | 一心一意 | PERLU PERBAIKAN | Padanan “sepenuh hati” adalah frasa biasa, bukan peribahasa Indonesia baku. |
| CY-009 | 三心二意 | PERLU PERBAIKAN | Pinyin 不 ditulis bú pada contoh; padanan “bercabang pikiran” bukan peribahasa baku. |
| CY-010 | 马马虎虎 | DITERIMA | Hanya memerlukan perbaikan kecil yang dapat ditangani dengan skrip. |

## Tujuh pola kesalahan dan perubahan prompt

1. **Kolom `catatan_bunyi` berisi komentar instruksi.** Terjadi pada 10/10 entri. Isi `null` kecuali ada bacaan khusus/ganda yang relevan; jangan menyebut prompt, aturan, nada dasar, sandhi, atau jumlah suku kata.
2. **Pinyin 不 dan 一 tidak konsisten.** 不 harus ditulis `bù`, 一 harus ditulis `yī`, termasuk di contoh. Larang `bú`, `yí`, dan `yì` untuk kedua karakter tersebut dan lakukan pemeriksaan akhir.
3. **Padanan peribahasa Indonesia bukan peribahasa baku.** Hanya isi bila benar-benar ada peribahasa yang dikenal luas dan setara; selain itu `null`.
4. **Sinonim/antonim bukan chengyu atau ungkapan baku yang tepat.** Hanya masukkan bentuk baku yang benar-benar sepadan; jika ragu, gunakan array kosong.
5. **Kolom struktur memuat penjelasan.** Isi pola singkat saja, misalnya `2+2`, `paralel`, atau `AABB`; pindahkan uraian ke `catatan`.
6. **Nilai kolom sumber tidak mencerminkan asal penyusunan.** Gunakan tiga nilai yang didefinisikan jelas: `daftar_pengguna_dilengkapi_gpt` untuk MODE ISI, `buatan_gpt` untuk MODE BUAT, dan `data_internet` hanya bila teks benar-benar disalin dari sumber daring yang dapat disebut.
7. **Kata kunci, tema, dan terjemahan contoh perlu lebih selektif.** Kata kunci harus sulit (HSK 4 ke atas atau klasik); `lainnya` hanya boleh menjadi tema tunggal; jangan gunakan tema umum sebagai pilihan serba-guna; variasikan terjemahan contoh.

## Prompt revisi

Claude menyatakan berkas `prompt/PROMPT_BUDAYA_Bagian1_v1.1.md` telah memuat tujuh perbaikan tersebut pada BLOK UMUM dan BLOK C1. Berkas ini menjadi pengganti versi 1.0 untuk pekerjaan berikutnya. Prompt lama `PROMPT_BUDAYA_Bagian1_Umum_dan_Kategori_1-4.md` tidak dipakai sebagai acuan produksi selama v1.1 berlaku.

## Instruksi uji ulang batch 01b

1. Buka percakapan ChatGPT baru.
2. Tempel berurutan: BLOK UMUM (bagian B) dari v1.1, BLOK C1 (CY) dari v1.1, lalu MODE ISI.
3. Gunakan 10 Hanzi yang sama: 一举两得、半途而废、画蛇添足、守株待兔、掩耳盗铃、亡羊补牢、井底之蛙、一心一意、三心二意、马马虎虎.
4. Simpan hasil sebagai `CY/batch_01b_hasil.json` di repo `budaya`, lalu unggah dan kirim tautannya kepada Claude.
5. Jangan meminta atau membuat prompt Bagian 2–4 dan jangan memulai batch kategori lain sebelum batch 01b memenuhi standar.

## Batas kepastian

Evaluasi sumber klasik di atas merupakan pencocokan berdasarkan ingatan Claude, bukan verifikasi langsung terhadap naskah primer. Jika kelak diperlukan kepastian akademis, periksa teks kitab/bab yang dirujuk. Jangan mengubah catatan ini menjadi klaim bahwa sumber telah diverifikasi langsung.
