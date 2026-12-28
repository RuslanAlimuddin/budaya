# Checkpoint Serah-Terima — 2026-12-28

## Repositori dan branch
- Repo: `RuslanAlimuddin/budaya`
- Branch kerja: `audit-bagian3-v1.6-penanggalan-festival`
- HEAD sebelum pembaruan checkpoint: `26f1ee48f574f7c5fa5a38852ce5e12e12c5690b`
- Branch `main` tidak disentuh.

## Titik berhenti
Review sumber/rekaman kandidat FT terakhir yang selesai adalah **FT-281–285**. Tidak ada unit atau batch FT-286–290 yang dimulai pada serah-terima ini. Tunggu instruksi pengguna sebelum melanjutkan.

## Pekerjaan selesai pada checkpoint terakhir
- FT-281 牟定三月会: dipertahankan sebagai pertemuan publik Mouding; jadwal modern berubah, edisi 2026 13–15 Mei.
- FT-282 陇端节: dipertahankan sebagai festival komunal Zhuang di Funing; jadwal ditentukan desa tuan rumah dalam rentang lunar yang dicatat sumber.
- FT-283 双柏彝族虎文化节: dipertahankan dengan batasan sebagai festival budaya kabupaten modern sejak 2007; dibedakan dari 虎节 tradisional.
- FT-284 彝族阿细祭火: dipertahankan dengan batasan pada perayaan komunal Hongwan, Xiyi, Maitreya; legenda asal-usul tetap diperlakukan sebagai legenda lokal.
- FT-285 石宝山歌会: dipertahankan sebagai pertemuan nyanyian komunal Bai dengan tanggal dan cakupan peserta berdasarkan ICH nasional.
- Penelusuran duplikasi tidak menemukan duplikat langsung untuk lima identitas tersebut.
- Manifest dan delapan JSON kandidat telah diperbarui; README/status/log kini menyatakan 411 kandidat aktif.

## Keputusan yang tetap berlaku
- Dataset `FT/kurasi_v1` adalah kandidat kerja, bukan rilis produksi.
- Manifest mencakup FT-001–635 dan mempertahankan keputusan awal register di kolom tersendiri; keputusan review berada pada kolom tindakan/status review.
- Empat kasus yang sebelumnya ditahan FT-109, FT-115, FT-256, dan FT-254 tetap ditahan sampai bukti tambahan memadai.
- FT-232 (立春 generik) tetap di luar FT.
- FT-376, FT-382, dan FT-395 hanya dipertahankan sebagai unsur festival induk, bukan festival mandiri.
- Duplikat dikeluarkan dari keluaran aktif tanpa menghapus arsip batch historis.
- Jangan mengubah prompt resmi, skema, master registry, batch historis, `main`, atau repo `mandarin_app` tanpa persetujuan eksplisit.

## Validasi
- Manifest: 635 baris data, 635 ID unik.
- Dataset kandidat: 411 rekaman, 411 ID unik.
- Himpunan 411 ID aktif di manifest sama persis dengan seluruh ID dalam delapan JSON.
- Jumlah per bagian: `[70, 63, 70, 46, 56, 61, 38, 7]`.
- Metadata seluruh bagian: `total_candidate_records=411`; `source_manifest_sha=bfe04564d90c7290a21417fdd71a49c38a42f4d4`.
- Pemeriksaan parse JSON, keunikan ID, kesesuaian himpunan, dan metadata berhasil. Tidak ada CI test yang dijalankan. Validasi ini bukan verifikasi seluruh klaim sejarah/etnografi.

## Belum selesai / hambatan
- 99 kandidat masih belum ditinjau per ID.
- 5 kandidat masih berstatus perlu patch editorial.
- Normalisasi penuh variasi struktur field pada rekaman lama belum selesai.
- Metadata judul bagian pada sejumlah JSON belum konsisten menyebut total bagian.
- FT-286–290 belum dimulai.
- Working tree lokal pengguna tidak dapat diperiksa dari koneksi GitHub ini; status lokal perlu dikonfirmasi pengguna bila diperlukan.

## Langkah berikutnya setelah instruksi baru
Lanjutkan review sumber FT-286–290 dengan prosedur yang sudah berjalan: ambil manifest dan batch sumber, bandingkan rekaman kandidat, telusuri sumber otoritatif, periksa duplikasi, patch hanya jika didukung bukti, sinkronkan metadata manifest, lalu validasi ulang. Jangan memulai langkah tersebut sebelum ada instruksi pengguna.
