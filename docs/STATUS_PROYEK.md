# STATUS PROYEK — PERPUSTAKAAN BUDAYA MANDARIN

Terakhir diperbarui: 2026-11-29

## Tujuan dan batas repo
- Repo kerja tunggal: https://github.com/RuslanAlimuddin/budaya
- Repo aplikasi https://github.com/RuslanAlimuddin/mandarin_app hanya referensi baca-saja. Tidak boleh mengubah file atau folder di sana.
- Semua hasil budaya, dokumen pengendali, dan alat bantu disimpan di repo `budaya`.
- Ikuti prompt kategori secara persis; jangan mengarang skema, sumber, asal-usul, atau atribusi.

## Prompt yang tersedia
`PROMPT_BUDAYA_Bagian1_Umum_dan_Kategori_1-4.md` memuat BLOK UMUM dan kategori:
- CY — Chengyu (成语)
- YY — Pepatah rakyat (谚语)
- GY — Ungkapan sehari-hari (惯用语)
- GE — Kata-kata bijak (格言、名言)

Prompt Bagian 2–4 belum ditemukan pada path yang diperiksa. Jangan mengerjakan kategori 5–16 sebelum prompt resminya diberikan.

## Aturan kerja yang terkonfirmasi
- 10 entri per batch; satu percakapan baru untuk satu batch.
- Mode ISI atau BUAT.
- Satu blok JSON valid sesuai skema prompt.
- Pinyin bertanda nada; jumlah suku kata sesuai jumlah karakter Hanzi.
- Minimal 3 contoh per entri; 2–5 kata kunci; tema harus dari daftar prompt.
- Ketidakpastian sumber harus dinyatakan, bukan ditutupi dengan cerita rekaan.

## Hasil percobaan pertama
Pada percakapan 2026-11-28/29, GPT menghasilkan satu keluaran CY mode ISI berisi 10 Hanzi:
一举两得、半途而废、画蛇添足、守株待兔、掩耳盗铃、亡羊补牢、井底之蛙、一心一意、三心二意、马马虎虎。

Status: **DRAF DIHASILKAN DI PERCAKAPAN — BELUM TERSIMPAN SEBAGAI FILE JSON DAN BELUM DIEVALUASI CLAUDE.**

Penting: jangan menandai batch ini DITERIMA atau siap integrasi. Pengguna akan menempelkan keluaran GPT ke Claude untuk pemeriksaan mesin dan isi. Setelah hasil evaluasi tersedia, catat keputusan per entri: DITERIMA / PERLU PERBAIKAN / DITOLAK, alasan, dan pola kesalahan. Revisi metode harus dituangkan ke BLOK UMUM atau BLOK KATEGORI agar berlaku pada percakapan baru.

## Status kategori
| Kategori | Status |
|---|---|
| CY — uji coba ISI 10 entri | Draf di percakapan; menunggu penyimpanan JSON dan evaluasi Claude |
| YY | Belum dimulai |
| GY | Belum dimulai |
| GE | Belum dimulai |
| Kategori 5–16 | Menunggu prompt resmi |

## Langkah berikutnya
1. Ambil keluaran JSON CY ISI 10 entri dari percakapan uji coba dan simpan utuh sebagai `bahan_budaya/CY/batch_01_hasil.json`; jangan menulis ulang atau meringkas isi.
2. Tempelkan JSON yang sama ke Claude untuk evaluasi sesuai enam aspek: bahasa, budaya, konteks pemakaian, bahasa Indonesia, struktur, keunikan.
3. Catat keputusan satu per entri beserta alasan; pemeriksaan mesin dilakukan sebelum penilaian isi.
4. Terapkan pola koreksi hanya melalui revisi prompt BLOK UMUM/BLOK KATEGORI dan minta pengguna menyetujui/menempelkan revisinya.
5. Jangan memulai batch/kategori berikutnya sebelum hasil uji coba memenuhi standar.

## Dokumen pengendali
- `docs/STATUS_PROYEK.md`
- `docs/PANDUAN_KELANJUTAN_ANTAR_PERCAKAPAN.md`
- `docs/LOG_PEKERJAAN.md`
