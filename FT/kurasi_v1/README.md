# Kandidat data kurasi FT v1

**Status: kandidat kerja, bukan rilis produksi.**  
**Sumber:** batch FT historis 001–127 dan manifest kurasi yang dibekukan pada blob SHA `29b8e4cdc98af54e6e693a911a9bb061c0b562d9`.  
**Branch kerja:** `audit-bagian3-v1.6-penanggalan-festival`.

## Isi

- `FT_KANDIDAT_001_635_BAGIAN_01.json` sampai `BAGIAN_08.json`: 420 rekaman kandidat yang dipertahankan, dipisahkan agar mudah diperiksa.
- `MANIFEST_KANDIDAT_FT_V1.csv`: seluruh 635 ID, asal batch, keputusan register, hasil review, dan status kandidat.

## Komposisi

- 332 entri dari keputusan awal PERTAHANKAN; belum diverifikasi satu per satu.
- 27 entri hasil review bersyarat yang boleh masuk kandidat setelah koreksi editorial.
- 20 entri yang dikembalikan ke PERTAHANKAN.
- 41 entri hasil review yang dipertahankan dengan pembatasan cakupan.
- Total kandidat: **420 rekaman**.

Tidak masuk kandidat:
- 173 entri dengan keputusan register KELUARKAN yang belum ditinjau per ID.
- 29 entri yang tetap di luar FT setelah review.
- 8 entri duplikat/relasi yang tidak dirilis terpisah.
- 4 entri ditahan: FT-109, FT-115, FT-256, FT-254.
- FT-232 dikeluarkan karena objek generiknya adalah 节气, bukan festival.

## Batas penting

Rekaman dalam file JSON mempertahankan teks asli dari batch sumber. **Patch editorial untuk 27 entri bersyarat dan batasan uraian 41/20 entri belum ditulis ke field rekaman**; instruksi per ID tersedia di `../USULAN_PATCH_KURASI_FT_92_ENTRI.md`. Karena itu dataset ini belum boleh dipakai sebagai rilis aplikasi atau dianggap sudah memenuhi seluruh koreksi konten.

Batch historis, prompt resmi, master registry, dan branch `main` tidak diubah. Tujuan tahap ini adalah membentuk baseline kandidat yang dapat dibandingkan dan diaudit sebelum perubahan teks editorial diterapkan.
