# Kandidat data kurasi FT v1

**Status: kandidat kerja, bukan rilis produksi.**  
**Rentang sumber:** FT-001–635.  
**Branch kerja:** `audit-bagian3-v1.6-penanggalan-festival`.

## Isi dan jumlah terkini

- Delapan berkas JSON bagian 01–08 berisi **411 rekaman kandidat aktif**.
- `MANIFEST_KANDIDAT_FT_V1.csv` mencakup seluruh **635 ID**, termasuk rekaman yang ditahan, dikeluarkan dari keluaran, atau belum ditinjau per ID.
- Jumlah kandidat aktif per bagian: 70, 63, 70, 46, 56, 61, 38, dan 7.
- Komposisi status kandidat pada manifest:
  - 264 `MASUK_KANDIDAT_SETELAH_REVIEW`
  - 43 `MASUK_KANDIDAT_SETELAH_REVIEW_DENGAN_BATASAN`
  - 5 `MASUK_KANDIDAT_PERLU_PATCH_EDITORIAL`
  - 99 `MASUK_KANDIDAT_BELUM_REVIEW_PER_ID`

## Tidak masuk keluaran kandidat

224 ID tidak berada dalam delapan JSON aktif. Manifest membedakan:
- 168 belum ditinjau per ID dan tetap di luar keluaran berdasarkan keputusan cakupan;
- 27 tetap di luar FT setelah review;
- 15 di luar kandidat setelah review;
- 8 duplikat/relasi yang tidak dirilis terpisah;
- 5 ditahan untuk bukti tambahan;
- 1 objek yang identitasnya tidak tepat untuk FT.

Keputusan awal register tetap dipertahankan pada kolom `register_decision`. Hasil review dan tindakan kurasi dicatat terpisah pada kolom manifest lainnya.

## Batas penerapan editorial

Catatan batas editorial telah diterapkan pada field `catatan` dan diringkas kembali pada field `makna` untuk 88 rekaman kelompok awal (27 + 20 + 41). FT-376, FT-382, dan FT-395 ditandai sebagai unsur festival induk, bukan festival mandiri.

Koreksi terarah tambahan dilakukan pada sejumlah rekaman setelah pemeriksaan sumber, termasuk FT-001–285 secara berurutan sampai checkpoint terakhir FT-281–285. Koreksi tersebut tidak berarti seluruh field pada semua 411 kandidat telah diverifikasi atau disunting penuh. Sebanyak 99 kandidat belum ditinjau per ID dan 5 kandidat masih memerlukan patch editorial.

## Validasi checkpoint 2026-12-28

- Manifest: 635 baris data dan 635 ID unik.
- Dataset JSON: 411 rekaman dan 411 ID unik.
- Seluruh 411 ID kandidat cocok persis dengan baris manifest yang berstatus aktif; tidak ada selisih atau ID ganda.
- Jumlah rekaman per bagian: `[70, 63, 70, 46, 56, 61, 38, 7]`.
- Metadata delapan JSON menyatakan `total_candidate_records=411` dan `source_manifest_sha=bfe04564d90c7290a21417fdd71a49c38a42f4d4`, sama dengan blob manifest saat validasi.
- FT-281–285 tercatat dalam kandidat dan manifest dengan status review yang sesuai.
- Validasi di atas memeriksa konsistensi struktur/ID/metadata; bukan audit menyeluruh semua fakta sejarah dan etnografi.

## Batasan yang belum ditutup

- Dataset masih kandidat kerja, bukan data produksi.
- Sebanyak 99 kandidat belum ditinjau satu per satu.
- Lima kandidat masih berstatus perlu patch editorial.
- Sebagian rekaman lama masih memiliki variasi struktur field yang telah dicatat sebelumnya; normalisasi skema penuh belum dilakukan.
- Metadata judul bagian pada beberapa JSON masih tidak konsisten dalam penyebutan nomor bagian (mis. bagian x/8 dan x/9); ini belum dinormalisasi karena bukan bagian dari checkpoint review.
- Batch historis, prompt resmi, master registry, dan branch `main` tidak diubah dalam checkpoint ini.
- Repo `mandarin_app` tetap baca-saja.

## Titik lanjut aman

Review sumber dan rekonsiliasi kandidat terakhir yang selesai adalah **FT-281–285**. Pekerjaan berikutnya yang direncanakan dalam alur review ini adalah FT-286–290, tetapi **belum dimulai**. Jangan memulainya sebelum ada instruksi lanjutan setelah serah-terima.
