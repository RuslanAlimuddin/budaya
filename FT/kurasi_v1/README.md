# Kandidat data kurasi FT v1

**Status: kandidat kerja, bukan rilis produksi.**  
**Sumber:** batch FT historis 001–127 dan manifest kurasi yang dibekukan pada blob SHA `29b8e4cdc98af54e6e693a911a9bb061c0b562d9`.  
**Branch kerja:** `audit-bagian3-v1.6-penanggalan-festival`.

## Isi

- `FT_KANDIDAT_001_635_BAGIAN_01.json` sampai `BAGIAN_08.json`: 420 rekaman kandidat yang dipertahankan, dipisahkan agar mudah diperiksa.
- `MANIFEST_KANDIDAT_FT_V1.csv`: seluruh 635 ID, asal batch, keputusan register, hasil review, dan status kandidat.

## Komposisi

- 332 entri dari keputusan awal PERTAHANKAN; belum diverifikasi satu per satu.
- 27 entri hasil review bersyarat yang dipertahankan setelah catatan editorial cakupan diterapkan.
- 20 entri yang dikembalikan ke PERTAHANKAN setelah review, dengan catatan editorial.
- 41 entri hasil review yang dipertahankan dengan pembatasan cakupan.
- Total kandidat: **420 rekaman**.

Tidak masuk kandidat:
- 173 entri dengan keputusan register KELUARKAN yang belum ditinjau per ID.
- 29 entri yang tetap di luar FT setelah review.
- 8 entri duplikat/relasi yang tidak dirilis terpisah.
- 4 entri ditahan: FT-109, FT-115, FT-256, FT-254.
- FT-232 dikeluarkan karena objek generiknya adalah 节气, bukan festival.

## Status penerapan editorial

Catatan batas editorial dari usulan patch telah diterapkan ke field `catatan` pada seluruh **88 rekaman** yang termasuk kelompok 27 + 20 + 41. Catatan tersebut menjaga batas lokasi/komunitas, struktur kegiatan, variasi tanggal, dan hubungan dengan festival induk. FT-376, FT-382, dan FT-395 secara eksplisit ditandai sebagai unsur festival, bukan festival mandiri.

**Penting:** tahap ini menerapkan catatan pembatasan/editorial, bukan penulisan ulang menyeluruh semua field `makna`, `asal_usul`, `adat_dan_kegiatan`, dan `variasi_daerah`. Karena itu, 88 rekaman masih memerlukan penyuntingan isi utama dan pemeriksaan konsistensi sebelum produksi. Sebanyak 332 rekaman awal PERTAHANKAN juga belum diverifikasi satu per satu.

## Validasi terakhir

- 8 JSON berisi 420 rekaman.
- 420 ID unik; tidak ada ID ganda.
- Set ID JSON sama persis dengan 420 baris kandidat pada manifest.
- Seluruh 88 ID sasaran memiliki catatan editorial.
- FT-109, FT-115, FT-256, FT-254, dan FT-232 tidak muncul dalam dataset kandidat.
- FT-376, FT-382, dan FT-395 memiliki penanda unsur festival.
- Ada anomali lama pada rekaman FT-413: field `conto例` hadir berdampingan dengan `contoh`. Belum dinormalisasi agar tidak mengubah skema tanpa pemeriksaan terpisah.

Batch historis, prompt resmi, master registry, manifest audit awal, dan branch `main` tidak diubah. Dataset ini belum boleh dipakai sebagai rilis aplikasi.
