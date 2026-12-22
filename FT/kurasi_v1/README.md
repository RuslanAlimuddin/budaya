# Kandidat data kurasi FT v1

**Status: kandidat kerja, bukan rilis produksi.**  
**Sumber:** batch FT historis dan manifest kurasi untuk rentang FT-001–635 pada branch kerja ini.  
**Branch kerja:** `audit-bagian3-v1.6-penanggalan-festival`.

## Isi

- `FT_KANDIDAT_001_635_BAGIAN_01.json` sampai `BAGIAN_08.json`: 418 rekaman kandidat yang dipertahankan, dipisahkan agar mudah diperiksa.
- `MANIFEST_KANDIDAT_FT_V1.csv`: seluruh 635 ID, asal batch, keputusan register, hasil review, dan status kandidat.

## Komposisi

- 332 entri dari keputusan awal PERTAHANKAN; belum diverifikasi satu per satu.
- 27 entri berstatus PERTAHANKAN bersyarat (26 memerlukan/pernah memerlukan pembatasan editorial; satu telah dipertahankan sesuai cakupan).
- 20 entri yang dikembalikan ke PERTAHANKAN setelah review, dengan catatan editorial.
- 41 entri hasil review yang dipertahankan dengan pembatasan cakupan.
- 1 entri yang semula berkeputusan KELUARKAN dikembalikan ke FT setelah review sumber.
- Total kandidat: **418 rekaman**.

Tidak masuk kandidat:
- 170 entri dengan keputusan register KELUARKAN yang belum ditinjau per ID.
- 2 entri berkeputusan KELUARKAN tetap di luar keluaran FT setelah review.
- 29 entri yang tetap di luar FT setelah review.
- 8 entri duplikat/relasi yang tidak dirilis terpisah.
- 4 entri ditahan: FT-109, FT-115, FT-256, FT-254.
- FT-232 dikeluarkan karena objek generiknya adalah 节气, bukan festival.

## Status penerapan editorial

Catatan batas editorial telah diterapkan pada field `catatan` dan diringkas kembali pada field `makna` untuk seluruh **88 rekaman** kelompok 27 + 20 + 41. Dengan demikian, batas lokasi/komunitas, bentuk kegiatan, variasi kalender, dan hubungan dengan festival induk terlihat pada deskripsi utama. FT-376, FT-382, dan FT-395 secara eksplisit ditandai sebagai unsur festival, bukan festival mandiri.

**Penting:** setelah penyelarasan `makna`, dilakukan koreksi terarah pada field `adat_dan_kegiatan` dan `variasi_daerah` untuk 15 rekaman yang memiliki risiko penggabungan praktik lokal, generalisasi peserta, atau uraian teknis yang tidak sesuai status unsur festival: FT-099, FT-114, FT-120, FT-132, FT-181, FT-201, FT-252, FT-264, FT-266, FT-267, FT-268, FT-376, FT-382, FT-395, dan FT-490. Ini bukan berarti seluruh 88 rekaman telah disunting penuh. Field `asal_usul` dan `makanan_khas` belum diaudit ulang pada tahap ini. Sebanyak 332 rekaman awal PERTAHANKAN juga belum diverifikasi satu per satu.

## Validasi terakhir

- 8 JSON berisi 419 rekaman.
- 419 ID unik; tidak ada ID ganda.
- Set ID JSON sama persis dengan 419 baris kandidat pada manifest.
- Seluruh 88 ID sasaran memiliki catatan editorial di `catatan` dan ringkasan batas pada `makna`.
- FT-109, FT-115, FT-256, FT-254, dan FT-232 tidak muncul dalam dataset kandidat.
- FT-376, FT-382, dan FT-395 memiliki penanda unsur festival.
- Struktur `adat_dan_kegiatan` untuk 15 rekaman yang ditangani pada tahap ini diperiksa; empat rekaman FT-252, FT-264, FT-266, FT-267, dan FT-268 yang memakai daftar string lama dikonversi ke bentuk objek `kegiatan`/`daerah` sesuai skema kandidat.
- Ada anomali lama pada FT-413: field `conto例` hadir berdampingan dengan `contoh`. Selain itu, 26 rekaman kandidat lain dari kelompok lama FT-226–FT-270 masih memakai daftar string pada `adat_dan_kegiatan`, bukan objek `kegiatan`/`daerah`. Ini adalah variasi skema lama yang belum dinormalisasi karena berada di luar patch 88 rekaman.

Batch historis, prompt resmi, master registry, manifest audit awal, dan branch `main` tidak diubah. Dataset ini belum boleh dipakai sebagai rilis aplikasi.

### Tahap koreksi terarah berikutnya — 2026-12-21
Sebanyak 14 rekaman tambahan diselaraskan pada `adat_dan_kegiatan` dan `variasi_daerah`: FT-092, FT-116, FT-137, FT-138, FT-139, FT-163, FT-172, FT-180, FT-206, FT-211, FT-284, FT-307, FT-309, dan FT-334. Fokusnya adalah membatasi objek festival induk, membedakan ritual publik dari praktik lokal, memperjelas rentang dan hari puncak, serta menyebut komunitas/lokasi yang benar-benar tercakup. Validasi tetap menunjukkan 421 rekaman unik dan cocok dengan 421 kandidat manifest. Koreksi ini bukan verifikasi seluruh klaim sejarah dan bukan penyuntingan penuh semua field.


### Koreksi terarah — 2026-12-21
- FT-142: kegiatan dan variasi daerah diperjelas untuk membedakan 公祭/告祭 sebagai penghormatan publik resmi yang jadwalnya mengikuti penyelenggara, dari 民祭 sebagai praktik masyarakat. Tidak lagi memberi kesan siklus resmi selalu tahunan.
- FT-301: kegiatan dan variasi daerah diperjelas untuk memisahkan 拈达则三日节祭 pada bulan ketiga lunar dari periode 封山 yang lebih panjang hingga sekitar tanggal 15 bulan kedelapan lunar; larangan yang disebut dibatasi pada penebangan pohon besar dan perburuan sesuai catatan rekaman.
- Koreksi hanya menyelaraskan kegiatan/variasi dengan hasil review rekaman dan batas yang sudah tercantum; bukan verifikasi menyeluruh semua klaim sejarah atau etnografi.

Validasi tahap ini tetap mengacu pada dataset 421 rekaman; koreksi terarah tambahan pada FT-142 dan FT-301. Dataset masih kandidat kerja, bukan rilis produksi.


### Koreksi terarah — 2026-12-21 (FT-337–344)
- FT-337: kegiatan dibedakan antara festival utama yang hanya berlangsung pada tahun 甲子 dan祭祀 biasa pada tahun-tahun lain; legenda Xu Fu tetap dipisahkan dari fakta sejarah.
- FT-338: ditegaskan sebagai tradisi hubungan ritual lintas komunitas Shipu–Fugang yang terkait dengan sebagian kegiatan 中国开渔节, bukan festival mandiri; kegiatan dan variasi dibatasi pada hubungan 省亲/迎亲 lintas selat.
- FT-339: kegiatan diselaraskan ke urutan 诞辰祭典 di 白礁慈济宫 pada 三月十五; praktik Qingjiao dan komunitas lain tidak dicampur sebagai satu rangkaian yang sama.
- FT-340: kegiatan difokuskan pada perayaan 三月二十 di 回山王母宫, Jingchuan, termasuk kehadiran peziarah lintas provinsi; doa/permohonan dijelaskan sebagai keyakinan peserta.
- FT-343: status kurasi diperjelas sebagai unsur pertunjukan/ritual penyerta perayaan lokal sekitar 重阳节 atau hari kelahiran Hu Gong, bukan festival mandiri.
- FT-344: cakupan FT dibatasi pada penggunaan 会鼓 sebagai unsur 春节; penggunaan pada pernikahan, kelahiran, panen dan pindah rumah dicatat sebagai konteks lebih luas, bukan festival yang dikurasi.
- FT-335 ditinjau ulang dan tidak diubah karena makna, kegiatan, lokasi, dan pengelolaan bergilir desa sudah selaras dengan uraian resmi ICH.
- Perubahan merupakan penyelarasan editorial berdasarkan rekaman dan sumber resmi yang ditinjau; bukan verifikasi menyeluruh semua klaim sejarah/etnografi.

Dataset kandidat tetap 421 rekaman; perubahan pada tahap ini menyentuh enam rekaman, sedangkan FT-335 diperiksa dan dipertahankan tanpa perubahan.

### Normalisasi anomali skema FT-413 — 2026-12-21
Field typo `conto例` yang kosong dihapus dari FT-413; field baku `contoh` beserta seluruh isinya dipertahankan. Tidak ada isi contoh, identitas rekaman, atau struktur rekaman lain yang diubah. Pemeriksaan kelompok FT-348–350 dan FT-371–412 tidak memunculkan kebutuhan koreksi tambahan yang dapat dibenarkan tanpa mengulang sumber atau mengubah isi yang sudah selaras.

### Review sumber terarah kandidat awal — FT-001–005 — 2026-12-21
Lima entri awal diperiksa terhadap rekaman batch dan rujukan pemerintah/ICH/akademis yang tercantum atau relevan. FT-001: pembedaan legenda 年兽 dari asal-usul historis serta variasi 饺子/年糕 tetap dipertahankan. FT-002: Qingming dibedakan sebagai 节气 sekaligus festival; kisah Jie Zitui dibatasi sebagai legenda yang terutama terkait 寒食. FT-003: asal-usul 端午 tetap dinyatakan multi-teori, bukan semata-mata peringatan Qu Yuan. FT-004: asal-usul 中秋 diperlakukan sebagai perkembangan bertahap dan makanan lokal tidak digeneralisasi. FT-005: tradisi 乞巧 dan pemujaan bintang dibedakan dari romantisasi modern 牛郎织女. Tidak diperlukan patch editorial pada lima entri ini. Review bersifat terarah, bukan verifikasi menyeluruh semua klaim sejarah atau semua referensi.


### Review sumber FT-006–FT-010

Review terarah terhadap lima rekaman awal batch 02 selesai. FT-006 元宵节, FT-007 重阳节, FT-009 冬至, dan FT-010 中元节 dipertahankan tanpa perubahan substansi karena cakupan, tanggal, serta batas legenda/variasi dinilai memadai berdasarkan pemeriksaan sumber ICH dan pemerintah. FT-008 腊八节 diperjelas: 腊八豆腐 dibatasi ke 黟县, Anhui, dan 腊八面 ditambahkan untuk 澄城, Shaanxi. Ini merupakan review terarah, bukan verifikasi menyeluruh seluruh klaim atau seluruh referensi.

Status review per ID dicatat di MANIFEST_KANDIDAT_FT_V1.csv. Jumlah kandidat tetap 421; lima ID pertama dari batch 02 kini berstatus telah direview.

### Review sumber FT-011–FT-015

Review terarah lima entri batch 03 selesai. FT-011 泼水节, FT-013 那达慕, dan FT-014 三月三 dipertahankan tanpa perubahan substansi setelah pemeriksaan sumber pemerintah/otoritatif. FT-012 火把节 dipertajam agar tanggal 24–26 bulan keenam lunar secara eksplisit merujuk pada praktik Chuxiong, bukan seluruh komunitas Yi. FT-015 雪顿节 dipersempit rentang Masehinya menjadi sekitar Juli–Agustus; tanggal tepat mengikuti kalender Tibet. Status review dicatat dalam manifest. Ini bukan verifikasi menyeluruh setiap klaim historis/etnografis.

### Review sumber FT-016–FT-020 — 2026-12-21
Lima rekaman dari `batch_04_hasil.json` diperiksa terhadap rekaman asli dan sumber resmi. FT-016 三月街: Komisi Urusan Etnis Nasional mendukung tanggal mulai 三月十五, pasar, kegiatan budaya/olahraga, dan masa pasar tradisional sekitar 7–10 hari; durasi diperjelas dan cakupan tetap di Dali. FT-017 目瑙纵歌节: sumber ICH nasional mendukung festival Jingpo di Dehong, tarian massal, 目瑙示栋, serta tanggal tradisional 正月十五–十六; tidak perlu patch substantif. FT-018 盘王节: NEAC mengonfirmasi penetapan tanggal bersama 十月十六 pada 1984 dan variasi praktik Yao; tidak perlu patch substantif. FT-019 望果节: sumber ICH nasional mengonfirmasi festival agraris komunal, waktu berdasarkan kematangan tanaman dan kesepakatan warga desa, serta durasi 1–3 hari; rincian ini ditambahkan. FT-020 阿露窝罗节: sumber resmi Yunnan/NEAC mengonfirmasi penyatuan 窝罗节 Lianghe dan 阿露节 Husa pada 1993 serta tanggal tradisional sekitar 20–21 Maret; catatan diperjelas bahwa acara publik tahunan dapat bergeser. Review bersifat terarah, bukan verifikasi menyeluruh seluruh klaim.

Validasi tahap ini: jumlah kandidat tetap 421; lima ID FT-016–FT-020 telah ditandai telah direview pada manifest. Dataset tetap kandidat kerja, bukan rilis produksi.


### Review sumber FT-021–FT-025 — 2026-12-21
FT-021 姊妹节: ICH nasional mengonfirmasi perayaan Taijiang di Laotun/Shidong pada lunar 三月十五至十七, dengan 姊妹饭, nyanyian, tari, busana, 游方 dan pertukaran tanda kasih; tidak perlu patch. FT-022 水族端节: ICH nasional mengonfirmasi akhir/awal tahun 水历 saat padi matang, sekitar lunar bulan 8–10, penentuan menurut 亥日, tujuh giliran masa kini dan rentang sekitar lima puluh hari; catatan kandidat diperjelas. FT-023 侗年: pemerintah Huaihua mengonfirmasi tanggal bersama lunar 十一月初一 yang disepakati pada 1984 serta 过冬 bergilir menurut marga, sekitar lunar 十月二十六 hingga 十一月初八; catatan diperjelas. FT-024 羌年: ICH nasional mengonfirmasi tanggal umum lunar 十月初一 dan durasi 3–5 hari, serta menyatakan asal-usulnya tidak dapat dipastikan; narasi asal-usul kandidat diperjelas. FT-025 查白歌节: ICH nasional mengonfirmasi tanggal utama lunar 六月二十一 di Desa Chabai dan legenda lokal. Rujukan resmi mengucapkan 查 sebagai zhā, sehingga pinyin judul dan 查郎 dikoreksi dari chá menjadi zhā; sumber budaya lain mencatat rangkaian dapat berlangsung hingga lunar 六月二十三, sehingga durasi dibatasi sebagai variasi sumber.

Review terarah, bukan verifikasi menyeluruh semua klaim sejarah/etnografi. Lima ID FT-021–FT-025 telah ditandai selesai direview pada manifest.


### Review sumber FT-026–FT-030 — 2026-12-21
FT-026 刀杆节: sumber NEAC dan pemerintah Tengchong sama-sama mendokumentasikan tradisi Lisu, tetapi tanggal yang dicatat berbeda. Uraian NEAC menyebut 二月十七 untuk Dehong/Tengchong, sedangkan pemerintah Diantan mencatat rangkaian 二月初七至初八. Kandidat diperjelas agar 二月初八 hanya menjadi rujukan lokal Diantan, bukan tanggal universal. FT-027 舍巴节: sumber resmi Hunan mendukung perayaan ritual leluhur Tujia, pelaksanaan umumnya pada 戊日 kelima setelah 立春, prosesi, dan 摆手舞; variasi desa tetap dipertahankan, tanpa patch substantif. FT-028 牛王节: sumber pusat bahasa universitas dan China Civilization mendukung tanggal 十月初一 serta praktik penghormatan kepada sapi; cakupan uraian dipersempit pada komunitas Gelao terdokumentasi di Renhuai/Zunyi. FT-029 开斋节: sumber urusan etnis dan gazetteer mendukung praktik komunitas Hui di Tiongkok; tanggal mengikuti 1 Syawal kalender Hijriah, bukan kalender lunar Tiongkok; tidak perlu patch. FT-030 卡雀哇节: ICH nasional mengonfirmasi tanggal resmi 10 Januari sejak 1991, durasi 3–9 hari, dan perayaan antardesa secara bergiliran di Lembah Dulong; keterangan durasi kandidat diperbaiki dari 2–5 menjadi 3–9 hari.

Pemeriksaan bersifat terarah terhadap rekaman dan rujukan resmi/kelembagaan, bukan verifikasi menyeluruh seluruh klaim sejarah atau etnografi. FT-026–FT-030 telah dicatat selesai direview pada manifest.


### Review sumber FT-031–FT-035 — 2026-12-21
FT-031 三朵节: NEAC mendukung festival utama Naxi di Lijiang pada lunar 二月初八; penghormatan Sanduo pada 羊日 bulan kedelapan dan hari pertama tahun baru dibedakan sebagai praktik lain. Tidak perlu patch. FT-032 矻扎扎节: ICH nasional dan pemerintah daerah mendukung festival agraris Hani; Yuanyang mencatat rangkaian tiga hari, sementara kelompok Nuobi Yuanjiang memulai pada hari 申 pertama bulan kelima dan berlangsung 3–5 hari. Catatan kandidat diperjelas agar kalender subkelompok tidak digeneralisasi. FT-033 佤族新米节: NEAC, Kementerian Pertanian, dan kalender ICH mendukung perayaan sekitar lunar bulan kedelapan dengan jadwal daerah Pu'er 8/13–15 dan Cangyuan 8/14; tradisi desa tetap mengikuti kematangan padi. Catatan diperjelas. FT-034 葫芦节: sumber kelembagaan mendukung penetapan 阿朋阿龙尼 di Lancang pada 1992 dan perubahan jadwal resmi menjadi 8–10 April pada 2006; uraian diperjelas sebagai festival resmi Lancang, bukan tanggal universal semua Lahu. FT-035 大十五节: NEAC dan pusat bahasa universitas mendukung praktik khusus Pumi Ninglang yang dimulai lunar 腊月十四 dan berlanjut tanggal 15; cakupan kandidat sudah tepat, tidak perlu patch.

Pemeriksaan bersifat terarah terhadap rekaman asli dan sumber resmi/kelembagaan, bukan verifikasi menyeluruh seluruh klaim sejarah atau etnografi. Manifest menandai FT-031–FT-035 selesai direview.


### Review sumber FT-036–FT-040 — 2026-12-21
FT-036 怒族仙女节: ICH nasional, NEAC, dan ICH Yunnan mengonfirmasi perayaan di komunitas Nu 丙中洛乡, Gongshan, dimulai lunar 三月十五 dan berlangsung tiga hari; kegiatan meliputi ritual 仙女洞/迎圣水,歌舞, dan olahraga. Tidak perlu patch. FT-037 特懋克节: ICH nasional dan ICH Yunnan mendukung festival Jino yang berpusat pada 祭大鼓、祭铁匠神、备耕; jadwal tradisional mengikuti musim dan desa, sedangkan perayaan modern dipusatkan pada 6–8 Februari. Tidak perlu patch. FT-038 仫佬族依饭节: ICH nasional dan pemerintah Guangxi mendukung ritual/festival komunal Mulao di Luocheng; sumber berbeda mengenai frekuensi (umumnya tiga tahunan vs tiga kali dalam sepuluh tahun), sehingga catatan kandidat diperjelas agar tidak menganggap satu siklus universal. FT-039 瑶族祝著节: ICH nasional mendukung tanggal lunar 五月二十九, wilayah inti Bama/Dahua/Du'an dan kawasan Hongshui; cakupan kandidat dinilai memadai, tidak perlu patch. FT-040 毛南族分龙节: pemerintah Guangxi, NEAC, dan sumber kelembagaan mendukung kalender lokal berbeda: 下南 pada 辰日 pertama setelah 夏至, 上南/中南 pada 亥日 lima hari sebelumnya; catatan kandidat dinilai tepat dan tidak perlu patch.

Perubahan kandidat hanya pada FT-038 untuk merekam perbedaan sumber mengenai siklus pelaksanaan. Kelima ID telah dicatat selesai direview pada manifest. Pemeriksaan bersifat terarah, bukan verifikasi menyeluruh seluruh klaim sejarah/etnografi.


### Review sumber FT-041–FT-045 — 2026-12-21
FT-041 仡佬族吃新节: Guizhou Digital Village Encyclopedia, People's Daily, dan NEAC mendukung festival panen Gelao dengan tanggal lokal berbeda. Anshun/Pingba/Puding mencatat hari 辰 atau 戌 pada bulan ketujuh, sedangkan Longlin mencatat bulan kedelapan tanggal lima belas; kandidat diperjelas. FT-042 鄂伦春族古伦木沓节: ICH nasional menjelaskan asal ritual penghormatan dewa api dan kegiatan komunal serta menyebut musim semi; NEAC dan pemerintah Heilongjiang menyebut awal Juni untuk perayaan kontemporer. Catatan kandidat diperjelas untuk membedakan konteks waktu. FT-043 满族颁金节: maklumat 1635 terjadi pada lunar 十月十三; pertemuan kebudayaan Manchu pada 1989 menetapkan 3 Desember sebagai tanggal peringatan modern. Bagian asal-usul kandidat dikoreksi agar kronologi tidak tertukar. FT-044 鄂温克族瑟宾节: ICH nasional mengonfirmasi hari pilihan pada pertengahan–akhir bulan lunar kelima dan rangkaian kegiatan komunal di Nehe; tidak perlu patch. FT-045 赫哲族乌日贡节: ICH nasional mengonfirmasi penetapan festival sekitar lunar 五月十五 pada 1991 dan 乌日贡大会 bergilir empat tahunan sejak 1997; kandidat telah membedakan festival dari pertemuan besar, tidak perlu patch.

Perubahan kandidat hanya pada FT-041 dan FT-042. Kelima ID telah dicatat selesai direview di manifest. Pemeriksaan bersifat terarah, bukan verifikasi menyeluruh seluruh klaim sejarah/etnografi.


Review sumber FT-046–FT-050 (2026-12-21): FT-046 哈节 dikonfirmasi ICH nasional dengan tanggal berbeda menurut desa; FT-047 巴斯克节 dikonfirmasi sebagai Paskah Ortodoks komunitas Ergun, umumnya akhir April–awal Mei dan sekitar satu minggu; catatan durasi diperjelas. FT-048 纳顿节 dikonfirmasi berlangsung 63 hari bergiliran di lebih dari 70 desa San Chuan. FT-049 库木勒节 dikonfirmasi sebagai festival Daur yang memakai 柳蒿芽 dan dijadwalkan pada satu hari Minggu akhir Mei/awal Juni di Meilisi. FT-050 东迁节 dikonfirmasi dipulihkan pada 2017 dan berlangsung minggu kedua Juni di Minghua, Sunan. Perubahan kandidat hanya pada FT-047 untuk menambahkan durasi sekitar satu minggu. Pemeriksaan sumber terarah, bukan verifikasi menyeluruh seluruh klaim sejarah/etnografi.


Review sumber FT-051–FT-055 (2026-12-21): FT-051 壮族侬峒节 dikonfirmasi sebagai perayaan berbasis 峒 dengan musim semi/gugur dan tanggal lokal yang tersebar; FT-052 秀山苗族羊马节 dikonfirmasi untuk komunitas lima marga Miao setempat dengan 报菜节 pada lunar 四月二十六 dan 羊马节 pada hari 午/未 berikutnya; FT-053 德昂族浇花节 dikonfirmasi berlangsung tiga hari mulai hari ketujuh setelah Qingming; FT-054 塔塔尔族撒班节 ditinjau dari sumber ICH nasional dan dokumen perluasan Qitai, yang memberi penjelasan asal-usul 撒班 berbeda; kandidat diperjelas agar tidak menyatukan dua penjelasan sebagai kepastian; FT-055 江孜达玛节 dikonfirmasi khusus Gyantse pada 藏历四月十日至二十八日. Hanya FT-054 menerima koreksi editorial. Pemeriksaan terarah, bukan verifikasi menyeluruh seluruh klaim sejarah/etnografi.


Review sumber FT-056–FT-060 (2026-12-21): FT-056 侗族萨玛节 dikonfirmasi dengan variasi waktu, skala, dan partisipasi desa; FT-057 苗族鼓藏节 merupakan review lanjutan atas koreksi yang sudah diterapkan, termasuk pembersihan duplikasi catatan cakupan; FT-058 畲族三月三 dikunci pada proyek ICH Jingning, Zhejiang, dan rincian Fujian yang tidak didukung sumber proyek dihapus; FT-059 白族绕三灵 diperjelas dengan rute utama Dali dan tanggal lunar 23–25; FT-060 傈僳族阔时节 diperjelas menurut urutan hari dan dibedakan antara rentang tradisional dengan tanggal publik Nujiang. Kelima ID tercatat selesai direview. Pemeriksaan terarah, bukan verifikasi menyeluruh seluruh klaim sejarah/etnografi.


Review sumber FT-061–FT-065 (2026-12-21): FT-061 锡伯族西迁节 dikonfirmasi oleh ICH nasional: perpindahan 1764 pada lunar 四月十八 dan rangkaian peringatan; FT-062 苗族四月八姑娘节 dikonfirmasi untuk Suining, termasuk kepulangan perempuan menikah, 祭女祖, 祭狗祭牛, 黑饭 dan 糍粑; FT-063 苗族独木龙舟节 dikonfirmasi pada lunar 五月二十四至二十七, lomba tiga hari, dan badan perahu dari tiga batang pohon besar; FT-064 苗族花山节 diperjelas pada empat tahap dan persiapan tiang sebelum festival; FT-065 苗族跳花节 diperjelas pada penyerahan花树 dan praktik penutupan khusus pasangan lama menikah yang belum memiliki anak. Kelima ID selesai direview dan rincian kandidat diselaraskan dengan sumber ICH nasional. Pemeriksaan terarah, bukan verifikasi menyeluruh seluruh klaim sejarah/etnografi.


Review sumber FT-066–FT-070 (2026-12-21): FT-066 彝族年 dikonfirmasi ICH sebagai 库史, festival leluhur dan perayaan Liangshan sekitar 20 November dengan hari baik; FT-067 哈尼族十月年 diperjelas berdasarkan perbedaan kalender Yuanyang (辰至午) dan Yuanjiang (辰至申, tradisional 5–6 hari; sejumlah pelaksanaan kini 3 hari); FT-068 侗族花炮节 dipertegas pada Fulu, Sanjiang, 三月初三 dengan pertandingan抢花炮 dan rangkaian budaya; FT-069 米阔勒 dikonfirmasi sebagai perayaan peternakan Ewenki di Morgele pada Mei; FT-070 卯节 diperjelas sebagai perayaan empat giliran berdasarkan kalender Shui dan hari 卯, termasuk lokasi giliran terbesar. Lima ID selesai direview. Pemeriksaan terarah, bukan verifikasi menyeluruh semua klaim sejarah/etnografi.

### Review sumber FT-071–FT-075 — 2026-12-21

FT-071 恩施土家女儿会: sumber ICH nasional dan penelitian menjelaskan akar tradisi赶场、相亲 dan对歌 serta tanggal tradisional lunar 七月十二; kandidat diperjelas pada tanggal dan membedakan tradisi lokal dari festival modern yang meluas ke kota/lokasi wisata. FT-072 蒙古族祭敖包: status review terdahulu direkonsiliasi; cakupan Xilingol, rentang lunar bulan 5–7, dan variasi skala komunal tetap dipertahankan tanpa perubahan baru. FT-073 达斡尔族沃其贝节: ICH nasional menyebut lunar 六月初八 sebagai waktu yang kini umum, sedangkan laman pemerintah Tacheng yang lebih lama menyebut 8 Juni Masehi; konflik dicatat dan tanggal tidak diseragamkan. FT-074 老爷山花儿会: ICH nasional mengonfirmasi lunar 六月初六, pertemuan nyanyian besar, akar朝山会, serta partisipasi penyanyi Han, Hui, Tu, dan Tibet; tidak perlu patch. FT-075 莲花山花儿会: pemerintah Linxia/Kangle dan ICH mendukung rentang utama lunar 六月初一至初六; perbedaan hitungan empat hari empat malam, enam hari, dan rentang beberapa lokasi dijelaskan dalam catatan kandidat.

Perubahan kandidat hanya pada FT-071 (tanggal tradisional) dan FT-075 (penjelasan perbedaan durasi). FT-072, FT-073, dan FT-074 tidak memerlukan perubahan JSON baru. Kelima ID ditandai selesai direview pada manifest. Pemeriksaan terarah, bukan verifikasi menyeluruh seluruh klaim sejarah/etnografi.

### Review sumber FT-076–FT-080 — 2026-12-21

FT-076 禾丰布依族六月六歌节: pemerintah Kaiyang mengonfirmasi tanggal lunar 六月初六 dan kegiatan祭神祭祖 serta doa agar tanaman terhindar dari kekeringan/banjir; contoh kalimat yang menyebut 'merayakan panen' diperbaiki menjadi doa agar panen melimpah. FT-077 苗族赶秋节: ICH nasional dan pemerintah Hunan mengonfirmasi perayaan pada 立秋, dengan 祭祖、迎宾、八人秋、苗鼓、山歌 dan kegiatan budaya; cakupan Xiangxi tetap dibatasi. FT-078 壮族蚂虫另节: ICH nasional mengonfirmasi tradisi katak di aliran Hongshui dan rangkaian ritual 正月初一–二月初二; karakter khusus 虫另 dibaca guǎi, sehingga pinyin yang salah dikoreksi dari mǎ chóng lìng menjadi mǎ guǎi pada judul dan kata kunci. FT-079 宾阳炮龙节: ICH nasional dan sumber pemerintah mengonfirmasi hari utama 正月十一 serta struktur游彩架、灯酒会、舞炮龙; kisah Di Qing dipertahankan sebagai legenda, bukan fakta sejarah. FT-080 渔民开洋谢洋节: ICH nasional mengonfirmasi dua bagian tradisi dan persebaran multi-lokasi; jadwal Xiangshan (开洋 三月十五–二十三; 谢洋 六月二十–二十三) dibedakan dari Daishan dan tradisi 谷雨 di Shandong. Nama lokasi 院夼村 diperbaiki, dan duplikasi batas cakupan dibersihkan.

Perubahan kandidat diterapkan pada FT-076, FT-078, dan FT-080. FT-077 dan FT-079 tidak memerlukan patch baru. Kelima ID ditandai selesai direview pada manifest. Pemeriksaan terarah, bukan verifikasi menyeluruh seluruh klaim sejarah/etnografi.

### Review sumber FT-081–FT-085 — 2026-12-21

FT-081 羌族瓦尔俄足节: ICH nasional dan pemerintah Maoxian mengonfirmasi tradisi Qiang di Xihu寨 dan Hexi村, Qugu, Maoxian, dengan tanggal inti lunar 五月初五. Perempuan menjadi tokoh utama; paman dari pihak ibu memimpin tahapan ritual dan laki-laki membantu jamuan. Kandidat telah mencakup batas ini dengan tepat. FT-082 壮族霜降节: ICH nasional mengonfirmasi pelaksanaan dalam sembilan hari setelah istilah matahari 霜降, terutama di Tiandeng, Daxin, Debao, Jingxi, dan Napo; isi panen padi, penghormatan Wa Shi, pasar dan pertunjukan didukung sumber. FT-083 仫佬族走坡节: pemerintah Guangxi mengonfirmasi penetapan tanggal lunar 八月十五 sejak 1983 di Luocheng; sebelumnya kegiatan berlangsung pada bulan pertama dan kedelapan. Pusat sumber bahasa mencatat variasi di Guizhou; batas kandidat sudah sesuai. FT-084 土家年: ICH nasional dan pemerintah Hunan mengonfirmasi perayaan sehari sebelum Tahun Baru Han, yaitu 腊月廿九 pada bulan besar atau 廿八 pada bulan kecil; kegiatan 摆手 berbeda antardesa. Legenda keberangkatan perang tidak diperlakukan sebagai fakta sejarah. Keempat kandidat ini tidak memerlukan perubahan JSON.

FT-085 仡佬族吃虫节: pemeriksaan tambahan menemukan atribusi yang lebih kompleks daripada kesimpulan lama. 中国民族文化资源库 mengaitkan 吃虫节 dengan Gelao pada lunar 六月初二; Minzu University Language Resources Center mengaitkan 驱虫保苗节/吃虫节, juga pada 六月初二 dan dengan 甲娘/吃虫庙, dengan Mulao; Southwest University mencatat 捉虫节 dalam daftar Gelao tetapi tidak menjelaskan kesamaan identitas tradisi. Karena lokasi dan relasi kedua bentuk belum dibuktikan secara memadai, FT-085 tetap di luar kandidat dan statusnya diubah menjadi DITAHAN_BUKTI_TAMBAHAN untuk klarifikasi, bukan dikeluarkan final. Kesimpulan lama bahwa atribusi Gelao pasti salah ditarik kembali.

FT-081–084 ditandai selesai direview dan dipertahankan tanpa patch JSON. FT-085 direview tetapi ditahan di luar kandidat. Pemeriksaan bersifat terarah, bukan verifikasi menyeluruh seluruh klaim sejarah/etnografi.

### Review sumber FT-086–FT-090 — 2026-12-21

FT-086 塔吉克族引水节和播种节: review sebelumnya atas ICH nasional mengonfirmasi pertemuan seluruh desa untuk membuka air, pengumpulan benih, penaburan simbolis oleh tetua, dan gotong royong. Patch editorial sebelumnya sudah memisahkan unsur perayaan komunal dari pekerjaan pertanian rutin; tidak ada patch JSON tambahan. FT-087 热贡六月会: ICH nasional mengonfirmasi periode lunar 六月十七至二十五 dan penyelenggaraan di lebih dari 50 desa Tongren. Sumber juga menyebut peserta resmi ritual adalah laki-laki dan perempuan muda yang belum menikah, sedangkan warga lain menjadi penonton; batas ini ditambahkan ke catatan dan variasi. FT-088 瑶族耍歌堂: ICH nasional mengonfirmasi tanggal 十月十六 serta dua bentuk yang berbeda: 大歌堂 tiga hari setiap tiga atau lima tahun, 小歌堂 satu hari setiap dua atau tiga tahun; perbedaan ini ditambahkan ke catatan dan variasi. FT-089 苗族系列坡会群: ICH nasional mengonfirmasi rangkaian pertemuan desa Rongshui dari 正月初三至十七, dengan坡会 bergiliran; kandidat sudah akurat dan tidak diubah. FT-090 黎族三月三节: ICH nasional mengonfirmasi tanggal 三月初三 dan kegiatan penghormatan leluhur, nyanyian, tarian serta pertemuan. Sumber yang menguraikan persebaran menyebut 昌江黎族自治县 dan 东方市 sebagai wilayah paling menonjol, sementara proyek ICH tercatat diajukan/dilindungi melalui Wuzhishan. Kandidat diperjelas untuk membedakan pusat tradisi terdokumentasi dari lokasi proyek/panggung modern.

Perubahan JSON kandidat diterapkan pada FT-087, FT-088, dan FT-090. FT-086 hanya direkonsiliasi dengan patch sebelumnya; FT-089 tidak memerlukan perubahan. Kelima ID ditandai selesai direview. Pemeriksaan bersifat terarah, bukan verifikasi menyeluruh seluruh klaim sejarah/etnografi.


### Review sumber FT-091–FT-095 — 2026-12-21

FT-091 诺茹孜节: ICH nasional mengonfirmasi awal tahun pada 21/22 Maret saat ekuinoks, tata cara tradisional sekitar dua minggu, hidangan tujuh bahan, kunjungan antarkampung, doa 巴塔, dan kegiatan komunitas. Kandidat diperjelas tentang durasi tradisional. FT-092 祭寨神林: rekonsiliasi review terdahulu; tetap sebagai komponen 昂玛突节, bukan festival mandiri, dengan variasi desa dan praktik Habo dibatasi. FT-093 仡佬毛龙节: keputusan register KELUARKAN dikoreksi setelah pemeriksaan ICH nasional dan sumber pemerintah Tongren. ICH mencatat proyek ini sebagai tradisi 民俗 Gelao Shiqian yang aktif pada 元宵节; pemerintah Tongren juga mendokumentasikan acara publik kabupaten tahunan 正月十一 dengan parade kelompok dari berbagai desa. Entri dikembalikan ke kandidat sebagai festival lokal Shiqian, dengan tanggal praktik desa dibedakan dari acara kabupaten modern. FT-094 侗族月也: ICH nasional mengonfirmasi kunjungan kolektif antardesa Dong, umumnya pada bulan lunar pertama dan kedelapan, durasi tiga sampai lima hari; tidak perlu patch. FT-095 成吉思汗祭典: ICH nasional mengonfirmasi ritual mausoleum harian dan lebih dari 60 upacara khusus setahun; tetap di luar FT karena bukan satu festival komunal tahunan. Perubahan JSON kandidat: FT-091 diperjelas tentang durasi tradisional dua minggu; FT-093 dikembalikan sebagai kandidat dengan batas cakupan dan pemisahan jadwal desa/kabupaten. FT-092/094 tidak memerlukan patch tambahan; FT-095 tetap di luar kandidat. Pemeriksaan bersifat terarah, bukan verifikasi menyeluruh seluruh klaim sejarah/etnografi.


## Review sumber per ID — pembaruan 2026-12-21
- Pemeriksaan terarah FT-001–FT-100 telah diselesaikan; FT-099 memakai hasil review bersyarat terdahulu dan tidak diulang.
- FT-096, FT-097, dan FT-098 dipertahankan setelah pemeriksaan sumber; FT-100 tetap di luar FT karena sumber resmi mendefinisikannya sebagai rangkaian ritual membayar nazar, bukan festival mandiri.
- FT-093 telah dikembalikan ke kandidat setelah bukti baru; jumlah kandidat aktif saat ini 421. Review terarah bukan verifikasi menyeluruh seluruh klaim historis.


## Review sumber per ID — pembaruan 2026-12-21 (FT-101–105)
- FT-101 dan FT-105 memperoleh klarifikasi editorial berdasarkan sumber lokal/akademis tentang variasi kalender dan praktik.
- FT-102–104 dipertahankan tanpa patch isi setelah pemeriksaan terarah.
- Kelima ID tetap menjadi kandidat FT; jumlah kandidat tidak berubah dari 421.


## Review sumber per ID — pembaruan 2026-12-21 (FT-106–110)
- FT-106, FT-108, FT-110 memperoleh klarifikasi isi berdasarkan sumber ICH/pemerintah.
- FT-107 dipertahankan tanpa patch isi setelah pemeriksaan pemerintah Xinhuang.
- FT-109 tetap ditahan dan tidak masuk kandidat aktif sampai bukti struktur festival komunal mencukupi.
- Total kandidat aktif tetap 421.


## Review sumber per ID — pembaruan 2026-12-21 (FT-111–115)
- FT-111 dan FT-114: hasil review terdahulu direkonsiliasi dan status editorial diperbarui.
- FT-112: dipertahankan setelah pemeriksaan sumber; diperjelas sebagai pertemuan komunal Shui di Chenmengpo pada hari Mao pertama setelah Qingming.
- FT-113 tetap di luar FT; FT-115 tetap ditahan pending bukti struktur festival komunal.
- Total kandidat aktif tetap 421.


## Review sumber per ID — pembaruan 2026-12-21 (FT-116–120)
- FT-116 畲族招兵节: hasil review bersyarat terdahulu direkonsiliasi. Siklus sekitar tiga sampai lima tahun dan rangkaian tiga hari dibatasi pada komunitas She 凤凰山/粤东 yang terdokumentasi; kandidat telah memuat pembatasan ini.
- FT-117 仡佬族灯杆节: kalender ICH nasional mendukung dua tanggal, 正月初一 dan 正月十五, serta kegiatan memasang lentera pada tiang, berkumpul, dan permainan tradisional. Dipertahankan tanpa patch isi.
- FT-118 门巴族十二月新年: NEAC mendukung perayaan Mêdog mulai bulan kedua belas kalender Tibet selama sekitar 10–15 hari; kalender ICH membedakannya dari tahun baru Monpa Menyu. Kandidat sudah membedakan lokasi dan kalender; tidak perlu patch.
- FT-119 侗族斗牛节: sumber budaya mendukung tradisi pertandingan antardesa pada hari 亥 bulan kedua dan kedelapan di sejumlah wilayah Dong Guizhou. Dipertahankan sebagai dokumentasi tradisi, dengan catatan netral kesejahteraan hewan.
- FT-120 仡佬族拜树节: hasil review bersyarat terdahulu direkonsiliasi. 正月十四 merupakan penghormatan tingkat rumah tangga; 八月十五 merupakan pertemuan klan di 祖宗树. Kandidat membatasi cakupan FT pada bentuk komunal/klan dan tidak menggabungkan keduanya sebagai satu ritual seragam.
- Tidak ada perubahan pada JSON kandidat dalam tahap ini karena koreksi FT-116 dan FT-120 sudah tercermin dan FT-117–119 tidak memerlukan patch editorial. Manifest, README, LOG, dan STATUS diperbarui. Total kandidat aktif tetap 421.
- Pemeriksaan sumber bersifat terarah, bukan verifikasi menyeluruh seluruh klaim sejarah/etnografi.


## Review sumber per ID — pembaruan 2026-12-21 (FT-121–125)
- FT-121 佤族新火节: dipertahankan. NEAC mendokumentasikan kegiatan komunal pembaruan api, pengambilan api dari gunung keramat, dan pembagian api ke rumah tangga. Rentang waktu bulan kedua belas kalender lunar atau bulan pertama tahun berikutnya dipertahankan tanpa dipaksakan menjadi satu tanggal.
- FT-122 佤族播种节: dipertahankan. NEAC mendukung waktu sekitar农历三月十五, pemilihan hari tanam oleh tetua, persembahan kepada谷魂, dimulainya penanaman, serta pertemuan warga pada malam hari.
- FT-123 纳西族祭天节: tetap di luar FT sesuai hasil review sebelumnya. Bentuk yang ditinjau merupakan upacara Dongba/kelompok ritual desa, bukan satu festival publik yang dapat digeneralisasi; status di luar kandidat tidak berubah.
- FT-124 纳西族棒棒会: dipertahankan. NEAC dan Dinas Kebudayaan dan Pariwisata Yunnan mendukung tanggal 正月十五, pasar alat pertanian/bibit/bunga, serta perkembangan lokasi dan bentuk pasar. Asal-usul memiliki beberapa versi lokal sehingga tidak dinyatakan sebagai satu kronologi pasti.
- FT-125 彝族插花节: dipertahankan dengan cakupan dipersempit ke masyarakat Yi Tanhua, Dayao, pada农历二月初八. Sumber Pusat Perlindungan Warisan Budaya Takbenda Yunnan mendukung upacara dewa bunga, Bimo, pertemuan, musik dan tarian. Festival 马缨花节 di Bendantshan, Chuxiong, dibedakan sebagai penyelenggaraan lokal di lokasi lain.
- JSON kandidat diperbarui pada FT-124 dan FT-125. Manifest, README, LOG, dan STATUS diperbarui. FT-121 dan FT-122 tidak memerlukan patch isi; FT-123 tetap di luar kandidat. Total kandidat aktif tetap 421.
- Pemeriksaan bersifat terarah terhadap sumber dan cakupan, bukan verifikasi menyeluruh seluruh klaim sejarah/etnografi.


## Review sumber per ID — pembaruan 2026-12-21 (FT-126–130)
- FT-126 傣族关门节: dipertahankan. Sumber mendukung tanggal傣历九月十五日 dan dimulainya masa雨安居 sekitar tiga bulan. Hari pembuka dan keseluruhan masa observansi dibedakan; praktik sosial tidak digeneralisasi ke semua Dai.
- FT-127 傣族开门节: dipertahankan. Sumber China Civilization Network mendukung傣历十二月十五日 sebagai akhir masa雨安居. Sumber NEAC untuk komunitas Deang mencatat bentuk lokal出洼 dan durasi tiga hari; rincian kelompok tersebut tidak digeneralisasi ke Dai.
- FT-128 蒙古族珠拉格乃日（马奶节）: dipertahankan. Nama diperjelas sesuai nama ICH. Kalender dan kegiatan dibatasi pada dokumentasi Hanggin Banner, Ordos; klaim sejarah lebih dari 400 tahun diatribusikan kepada pewaris tradisi.
- FT-129 藏族甘丹安曲节: dipertahankan. China Tibetology Research Center mendukung藏历十月二十五日, penghormatan kepada Tsongkhapa, serta lampu mentega di rumah dan biara dalam tradisi Gelug.
- FT-130 藏族萨嘎达瓦节: dipertahankan. Pemerintah Kebudayaan dan Pariwisata Changdu mendokumentasikan kegiatan tanggal 1–15 bulan keempat kalender Tibet, dengan ziarah, doa, persembahan, dana, dan kegiatan sosial; hari ke-15 menjadi puncak di banyak komunitas.
- JSON kandidat diperbarui pada FT-128 untuk memakai nama proyek ICH yang lebih tepat dan membatasi klaim kronologi. Manifest, README, LOG, dan STATUS diperbarui. Total kandidat aktif tetap 421.
- Pemeriksaan bersifat terarah terhadap sumber dan cakupan, bukan verifikasi menyeluruh seluruh klaim sejarah/etnografi.


## Review sumber per ID — pembaruan 2026-12-21 (FT-131–135)
- FT-131 彝族赛装节: dipertahankan; ICH Yunnan dan pemerintah Yongren mendukung tradisi komunal di直苴村 pada正月十五 dengan peragaan busana, sulaman, nyanyian, tarian, olahraga, dan pertemuan antardesa. Kisah asal-usul dibatasi sebagai tradisi lokal.
- FT-132 彝族密枝节: status review lama direkonsiliasi. Festival publik desa Sani di Xianrendong dibedakan dari ritual inti di密枝林 yang memiliki pembatasan peserta. Tidak ada pengulangan audit isi; koreksi lama tetap berlaku.
- FT-133 朝鲜族百种节: dipertahankan; ICH nasional secara eksplisit menyebut 百种节 juga dikenal sebagai农夫节, tanggal农历七月十五, dengan Yanbian sebagai kawasan utama. Kedua nama tidak dianggap dua festival berbeda.
- FT-134 布朗族桑衎新年（桑衎比迈）: nama kandidat dikoreksi dari 桑康节 mengikuti sumber kebudayaan nasional/Yunnan. Waktu umumnya pertengahan bulan keenam kalender Dai (sekitar pertengahan April); Xishuangbanna dan Lincang memiliki bentuk perayaan berbeda.
- FT-135 彝族花脸节: dipertahankan; sumber lokal mendukung tradisi Yi Qiu bei pada hari pertama bershio Ular atau Babi dalam bulan keenam kalender lunar, dengan jelaga wajah, jamuan, gulat, nyanyian, dan弦子舞.
- Dataset kandidat, manifest, README, LOG, dan STATUS diperbarui. Total kandidat aktif tetap 421.
- Pemeriksaan ini bersifat terarah terhadap sumber dan cakupan, bukan verifikasi menyeluruh seluruh klaim sejarah/etnografi.


### Review sumber terarah — FT-136–140 — 2026-12-21
- FT-136 都江堰放水节: ICH nasional mengonfirmasi perayaan pada istilah matahari 清明 setelah pemeliharaan tahunan, dengan祭祀 di 二王庙 dan upacara pembukaan air di 鱼嘴. Tanggal bukan tanggal lunar tetap.
- FT-137 祭孔大典: cakupan tetap pada 公祭孔子大典 di Qufu sebagai inti 中国国际孔子文化节. Tanggal kelahiran tradisional lunar 8/27 dibedakan dari rentang penyelenggaraan modern 26 September–10 Oktober yang dicatat ICH.
- FT-138 妈祖祭典: ICH nasional mengonfirmasi upacara di lapangan Kuil Leluhur Mazu dan Tianhou pada lunar 3/23, dengan tata prosesi publik. Cakupan Meizhou dibedakan dari praktik kuil Mazu lain.
- FT-139 太昊伏羲祭典: koreksi penting membedakan 公祭 resmi modern Tianshui (22 Juni sejak penetapan 2007) dari 民祭/庙会 musim semi pada bulan pertama lunar. Kedua rangkaian tidak boleh disatukan sebagai satu jadwal.
- FT-140 女娲祭典: ICH nasional mengonfirmasi庙会 Wahuanggong berlangsung lunar 3/1–18, mencakup民祭、公祭 dan朝拜; lunar 3/18 sebagai hari lahir Nüwa ditandai sebagai kepercayaan setempat. Cakupan hanya Shexian, Hebei.

Review ini merupakan pemeriksaan terarah terhadap rekaman batch dan sumber ICH/pemerintah yang relevan, bukan verifikasi menyeluruh seluruh klaim sejarah atau etnografi.


### Review sumber terarah — FT-141–145 — 2026-12-21
- FT-141 黄帝陵祭典: peraturan Shaanxi 2025 menetapkan 公祭 resmi tahunan pada Qingming; 民祭 dibedakan sebagai praktik masyarakat yang waktunya bervariasi.
- FT-142 炎帝陵祭典: jawaban resmi Hunan 2023 menyebut 公祭 diselenggarakan 11 kali sejak 1993; penyelenggaraan tahunan memerlukan persetujuan tersendiri. Kandidat tidak menyebutnya festival tahunan.
- FT-143 东岳庙庙会: sejarah ICH membedakan jadwal historis dengan kegiatan modern yang terutama berlangsung saat Tahun Baru Imlek.
- FT-144 妙峰山庙会: 春香 lunar 4/1–15 dan 秋香 lunar 7/25–8/1 dikonfirmasi sumber ICH/pemerintah.
- FT-145 丫髻山庙会: catatan Ming/Qing dibedakan dari jadwal kontemporer; pelaksanaan 2026 tercatat lunar 4/1–18.

Review ini merupakan pemeriksaan terarah terhadap rekaman batch dan sumber ICH/pemerintah, bukan verifikasi menyeluruh seluruh klaim sejarah atau etnografi.


### Review sumber terarah — FT-146–150 — 2026-12-21
- FT-146 晋祠庙会: ICH nasional mengonfirmasi赛神会 mulai lunar 7/1, hari utama penghormatan 7/2, dan pertunjukan opera berlangsung lima hari sejak hari utama.
- FT-147 上海龙华庙会: ICH nasional mencatat sejarah pergeseran hari utama dari lunar 3/3 ke 3/15 pada masa Qing; penyelenggaraan umumnya sekitar Qingming.
- FT-148 武当山庙会: dua rentang lunar dikonfirmasi, tetapi frekuensi berbeda redaksi antara laman ICH nasional (dua periode per tahun) dan ICH Provinsi Hubei 2017 (dua periode setiap dua tahun). Frekuensi ditandai belum terselesaikan.
- FT-149 秦淮灯会: ICH nasional mendukung tradisi春节至元宵节; edisi 2026 menurut Pemerintah Nanjing berlangsung lunar 1/1–1/18 dan diperpanjang hingga 31 Maret.
- FT-150 豫园灯会: Pemerintah Shanghai mengonfirmasi pola tradisional lunar 1/1–1/18, 上灯日 1/13 dan 落灯日 1/18; edisi 2026 berlangsung 36 hari dengan enam zona.

Review ini merupakan pemeriksaan terarah terhadap rekaman batch dan sumber ICH/pemerintah, bukan verifikasi menyeluruh seluruh klaim sejarah atau etnografi.


### Review sumber terarah — FT-151–155 — 2026-12-21
- FT-151 青羊宫花会: Chengdu Museum dan dokumentasi Sichuan mendukung tanggal tradisional lunar 2/15, lokasi 青羊宫/二仙庵, serta perkembangan dari pasar bunga menjadi pameran perdagangan.
- FT-152 泰山东岳庙会: ICH nasional mengonfirmasi hari tradisional lunar 3/28 sejak Song; jadwal 6–12 Mei merujuk edisi pemulihan 1986, bukan tanggal Gregorian tetap.
- FT-153 金村庙会: ICH nasional mengonfirmasi awal浴佛, perkembangan penghormatan kepada Jin Qi pada lunar 4/8, perayaan tiga hari, dan organisasi komunitas desa.
- FT-154 苏州轧神仙庙会: ICH nasional mengonfirmasi lunar 4/14, durasi tiga hari, dan asal tradisi pada masa Chunxi Song Selatan; kisah penyembuhan dipisahkan sebagai kepercayaan lokal.
- FT-155 浚县正月古庙会: ICH nasional mengonfirmasi rentang lunar 1/1–2/2 dan puncak社火朝顶 terutama 1/9 serta 1/15–16.

Review ini merupakan pemeriksaan terarah terhadap rekaman batch dan sumber ICH/pemerintah/museum, bukan verifikasi menyeluruh seluruh klaim sejarah atau etnografi.


### Review sumber terarah — FT-156–160 — 2026-12-21
- FT-156 洛阳牡丹文化节: sumber Kementerian Kebudayaan dan Pariwisata membedakan jadwal festival edisi 2025 (1–15 April) dari masa赏花 hingga 30 April; edisi ke-43 disetujui berlangsung 1–30 April 2026. Tidak ada tanggal lunar tetap.
- FT-157 潍坊国际风筝会: Kementerian Kebudayaan dan Pariwisata mengonfirmasi edisi pertama pada 1984 dan pendirian International Kite Federation di Weifang pada 1989. Tradisi lokal yang lebih tua dibedakan dari festival internasional modern.
- FT-158 哈尔滨冰雪节: Pemerintah Heilongjiang mengonfirmasi urutan sejarah 1963首届冰灯游园会, 1985首届冰雪节, dan 1999冰雪大世界.
- FT-159 莫愁湖海棠花会: Pemerintah Distrik Jianye mengonfirmasi edisi ke-43 dibuka 20 Maret 2026; waktu penyelenggaraan mengikuti musim mekar begonia.
- FT-160 白云观庙会: sumber pariwisata Beijing mendukung rentang tradisional正月初一至十九 dan kegiatan khas庙会. Kajian akademik memperjelas bahwa pemulihan 1987 pada awalnya hanya sampai正月初五/初六; kegiatan会神仙/燕九 diselenggarakan terpisah, sehingga narasi pemulihan penuh dikoreksi.

Review ini merupakan pemeriksaan terarah terhadap rekaman batch dan sumber pemerintah/akademis, bukan verifikasi menyeluruh seluruh klaim sejarah atau etnografi.


### Review sumber terarah — FT-161–165 — 2026-12-21
- FT-161 蒲县朝山会: ICH nasional mengonfirmasi ziarah tahunan ke Dongshen Mountain pada lunar 3/28, prasasti 1504, empat kelompok祭醮, dan pembiayaan/organisasi warga. Kandidat sesuai.
- FT-162 泰伯庙会: ICH nasional dan Arsip/Sejarah Wuxi mengonfirmasi perayaan lunar 1/9, pendirian kuil pada 154 M, serta perpaduan祭祀 dan pasar tradisional节场. Kandidat sesuai.
- FT-163 宝顶架香庙会: ICH nasional mengonfirmasi tradisi sejak Song Selatan, masa tradisional 40–50 hari di sekitar lunar 2/19, dan kegiatan modern umumnya 3–7 hari. Hasil review bersyarat sebelumnya direkonsiliasi; entri dipertahankan sebagai pekan ziarah publik yang terorganisasi.
- FT-164 丰都庙会: ICH nasional mengonfirmasi asal dari名山香会, pemulihan penyelenggaraan pada Maret 1988, serta pola satu atau dua tahun sekali sesudahnya. Kandidat tidak menetapkan tanggal lunar tetap.
- FT-165 千军台庄户幡会: ICH nasional dan pemerintah Mentougou mengonfirmasi prosesi pada lunar 1/15–16. Sumber pemerintah daerah 2026 memperjelas bahwa kegiatan utama berlangsung di Qianjuntai pada tanggal 15 dan Zhuanghu pada tanggal 16; uraian kandidat diperbaiki untuk menegaskan pergiliran tuan rumah.

Review ini merupakan pemeriksaan terarah terhadap rekaman batch dan sumber ICH/pemerintah, bukan verifikasi menyeluruh seluruh klaim sejarah atau etnografi.


### Review sumber terarah — FT-166–170 — 2026-12-21
- FT-166 贵德六月庙会: ICH nasional mengonfirmasi perayaan bersama Zhou Tun dan Liu Tun pada lunar 六月十九至二十五; rentang tanggal kini dicatat langsung di field tanggal_lunar.
- FT-167 茶园游会: ICH nasional dan pemerintah Chashan mengonfirmasi东岳庙会 komunal pada lunar 三月二十五至二十八 dengan prosesi antardesa dan rangkaian ritual.
- FT-168 圣堂庙会: sumber ICH Suzhou memperjelas rentang tradisional 三月二十六至二十八; puncak prosesi sore 27 hingga pagi 28 dibedakan dari keseluruhan pekan kuil.
- FT-169 天成观庙会: ICH nasional mengonfirmasi asal penghormatan kepada孙思邈 dan peralihan jadwal dari sekitar lunar 四月二十八 ke 正月十五.
- FT-170 厂甸庙会: ICH nasional mengonfirmasi sejarah sejak masa Jiajing, penetapan jadwal 1918, jeda dan pembukaan kembali 1963, serta pemulihan 2001; urutan kronologi diperjelas.

Review terarah terhadap rekaman batch 34 dan sumber ICH/pemerintah; kelima entri tetap berada dalam cakupan FT. Bukan verifikasi menyeluruh seluruh klaim sejarah atau etnografi.


### Review sumber terarah — FT-171–175 — 2026-12-21
- FT-171 当阳关陵庙会: ICH nasional mengonfirmasi penyelenggaraan setiap musim semi atau gugur, penghormatan Guan Yu, drama 当阳杀故事, hiburan rakyat, nazar, dan pasar kuil; tidak ada tanggal lunar tunggal.
- FT-172 汉阳归元庙会: rekonsiliasi review bersyarat sebelumnya. ICH nasional menyebut Guiyuan Temple didirikan pada 1685 (bukan 1658); kunjungan berlangsung sekitar Tahun Baru Imlek dan puncak pada 正月初九. Tahun pendirian kandidat dikoreksi.
- FT-173 西山万寿宫庙会: ICH nasional mengonfirmasi 香期 dari lunar 7/20 hingga 9/1, pembukaan utama pagi 8/1, prosesi peziarah, persembahan, dan opera malam.
- FT-174 张山寨七七会: ICH nasional mengonfirmasi pertemuan di招序村, Jinyun pada Qixi/lunar 7/7, rangkaian ritual, prosesi, pertunjukan, dan pengelolaan giliran antardesa.
- FT-175 方岩庙会: ICH nasional mengonfirmasi rentang awal lunar bulan 8 hingga Chongyang, lebih dari 50 hari, dengan dua puncak kegiatan.

Review terarah terhadap batch 35 dan sumber ICH nasional; kelima entri tetap dipertahankan sebagai kandidat FT. Bukan verifikasi menyeluruh seluruh klaim sejarah atau etnografi.


### Review sumber terarah — FT-176–180 — 2026-12-21
- FT-176 绍兴舜王庙会: ICH nasional mencatat rangkaian 舜王诞 pada lunar 九月廿四至廿八, dengan hari kelahiran Shun pada tanggal 27 dan sekitar 30 kuil terkait. Rentang tanggal kandidat diperluas dari 26–28 menjadi 24–28.
- FT-177 商丘火神台庙会: ICH nasional mengonfirmasi tiga pertemuan tahunan pada lunar 正月初七、四月初四、六月廿三; tanggal 1/7 adalah yang terbesar.
- FT-178 南岳庙会: ICH nasional mengonfirmasi tiga rangkaian: pekan Tahun Baru, 赶八月, dan天符庙会 dengan kalender berbeda.
- FT-179 佛山祖庙庙会: ICH nasional mengonfirmasi 北帝诞 pada lunar 三月初三 sebagai puncak, serta kegiatan terkait pada tanggal-tanggal lain.
- FT-180 药王山庙会: Dinas Kebudayaan Shaanxi mencatat durasi tradisional sepuluh hari lunar 二月初二至十一, dengan opera mulai tanggal 6. Jadwal kontemporer dibedakan dari pola tradisional.

Review terarah terhadap batch 36 dan sumber ICH/pemerintah; kelima entri tetap dipertahankan sebagai kandidat FT. Bukan verifikasi menyeluruh seluruh klaim sejarah atau etnografi.


### Review sumber terarah — FT-181–185 — 2026-12-22
- FT-181 赶茶场: ICH nasional mencatat 春社 pada 正月十五 dan 秋社 pada 十月十五. Klaim 十月十六 dari versi kandidat sebelumnya tidak dipertahankan karena sumber yang diperiksa tidak mendukungnya.
- FT-182 前童元宵行会: kronologi dipertegas: rapat 1/10,祭祖 dan巡游 1/14,灯会 malam 1/14–15 dengan puncak 1/15.
- FT-183 柳林盘子会: alias 天官会会 / 小子会会, lokasi Liulin dan Mucun, periode 1/13–26 dengan puncak 1/15 dikonfirmasi ICH nasional.
- FT-184 石城灯会: mulai 1/1 dan berakhir setelah 谢灯 pada 元宵节; ragam lampion serta musik lokal dikonfirmasi.
- FT-185 渔灯节: ICH nasional mengonfirmasi lebih dari sepuluh desa nelayan dan urutan送灯祭神、祭船、祭海、海边放灯; arsip Yantai menunjukkan tanggal dapat berbeda menurut desa.

Kelima entri dipertahankan sebagai kandidat FT. Pemeriksaan terarah pada batch 37 dan sumber ICH/pemerintah; bukan verifikasi menyeluruh seluruh klaim sejarah/etnografi.


## Review sumber FT-186–190 — 2026-12-22

- FT-186 九华山庙会: empat pertemuan utama dan tanggal lunar dikonfirmasi melalui ICH nasional; referensi diperbarui ke halaman proyek ICH yang aktif.
- FT-187 北山庙会: empat hari utama sesuai ICH nasional; catatan lokal juga merekam hari Guandi lain, sehingga variasi historis dicatat.
- FT-188 敛巧饭习俗: praktik komunal 正月十六 dan rincian kegiatan dikonfirmasi pemerintah Beijing/Huairou; nama desa diseragamkan menjadi 杨树下村 (Yangshuxia).
- FT-189 瑷珲上元节: asal-usul, tradisi lintas kelompok etnis, dan rangkaian闹秧歌 sejak 正月初三 hingga puncak malam 正月十五 dikonfirmasi ICH nasional.
- FT-190 赣南客家唱船习俗: rentang sekitar 20 hari, pembuatan神船, kunjungan ke balai leluhur, nyanyian, dan penutupan dikonfirmasi ICH nasional serta pemerintah Nan Kang.
- Kelima entri tetap berada dalam cakupan FT; tidak ada perubahan jumlah kandidat.


## Review sumber FT-191–195 — 2026-12-22

- FT-191 火宫殿庙会: ICH nasional mendukung祭祀火神 pada bulan tengah musim semi dan musim gugur, 湘剧 tiga hari, serta seni rakyat; tanggal lunar 6/23 yang tercantum dalam kandidat lama tidak didukung halaman ICH dan dihapus sebagai tanggal baku.
- FT-192 河上龙灯胜会: ICH nasional mengonfirmasi kegiatan lima hari dan 开光大典 pada 正月初五; kandidat membedakan pembukaan dari rangkaian keseluruhan.
- FT-193 淄博花灯会: ICH nasional mengonfirmasi periode 正月十四–十六 dan persiapan kelompok pertunjukan sejak 正月初八.
- FT-194 彬县灯山会: ICH nasional mengonfirmasi pelaksanaan komunal tahunan pada 正月十五, lampu minyak di lubang tebing, serta tanggung jawab bergilir warga; kronologi Tang/Ming dibatasi sesuai sumber.
- FT-195 茅山会船: ICH nasional mengonfirmasi ritual Qingming, persiapan sekitar sepuluh hari sebelumnya, dan lapisan sejarah yang beragam; tidak direduksi menjadi satu pertempuran.
- Kelima entri dipertahankan; jumlah kandidat tidak berubah.


## Review sumber FT-196–200 — 2026-12-22

- FT-196 嵩山百节龙: ICH nasional menyebut usia tradisi lebih dari 390 tahun, 101 ruas, panjang lebih dari 400 meter, serta pusat di 严家畈湾, 燕矶镇; lokasi salah tulis “Kota Yanji” dinormalisasi.
- FT-197 德江炸龙习俗: urutan 起水、出龙、游龙、炸龙、烧龙 dan puncak 正月十五 dikonfirmasi ICH nasional.
- FT-198 苗族舞龙嘘花习俗: cakupan 156 desa dan jadwal 正月初五至十七 dikonfirmasi; puncak 正月十四至十五 dan 化龙 pada 十七.
- FT-199 东山转灯: dikoreksi siklus yang sangat penting—五年三度, yaitu tiga tahun berturut-turut diadakan lalu jeda dua tahun; bukan tahunan tanpa jeda. Lokasi inti dan tahapan ritual dibatasi sesuai ICH nasional.
- FT-200 潜江灯会: empat kelompok kegiatan dan urutan 上灯日、正月十五游灯日、正月十六燃灯日 dikonfirmasi; 园林城区 bukan “Kota Yuanlin”.
- Kelima entri dipertahankan; jumlah kandidat tidak berubah.


## Review sumber FT-201–205 — selesai 2026-12-22

- FT-201 苇子灯阵: ICH nasional menjelaskan 24 lampion gelagah besar, 9 lampion kecil, 32 penampil, dan puncak pada 元宵节. Sesuai keputusan cakupan terdahulu, entri hanya dipertahankan sebagai komponen pertunjukan 春节/灯会, bukan festival mandiri.
- FT-202 南安英都拔拔灯: ICH nasional dan Pemerintah Fujian mengonfirmasi prosesi 正月初九, rangkaian tahun baru Yingdu, asal yang terkait kerja纤夫, dan kesinambungan lebih dari 700 tahun menurut arsip/tradisi.
- FT-203 泮村灯会: tanggal tradisional 正月十三; ICH nasional menggambarkan tradisi tahunan, sementara sumber pemerintah lokal 2024 menyebut edisi besar setiap tiga tahun sejak 2005. Kedua konteks dicatat tanpa menyamakan kalender tradisional dengan frekuensi edisi modern.
- FT-204 胜芳灯会: diperjelas menjadi tiga komponen—中元灯会 pada 七月十五, 元宵冰灯, dan 元宵花灯. Jadwal historis 正月十三至十八 dibedakan dari program edisi 2026.
- FT-205 河曲河灯会: ICH nasional mengonfirmasi tanggal 七月十五, durasi tiga hari, ritual祭禹, persembahan lampion, dan partisipasi warga lintas kawasan晋陕蒙.
- Kelima rekaman tetap dalam dataset kandidat; FT-201 hanya komponen festival, bukan entri festival mandiri.


## Review sumber FT-206–210 — selesai 2026-12-22

- FT-206 三门祭冬: menindaklanjuti review bersyarat terdahulu. ICH nasional mengonfirmasi ritual 冬至 di desa-desa berbasis marga, terutama Yangjia, Shang keng, dan Xiaopu; cakupan dibatasi pada komunitas pewaris, bukan kebiasaan seluruh Zhejiang.
- FT-207 安仁赶分社: ICH nasional mengonfirmasi festival pasar dan ritual春分社日; inti sekitar tiga hari sebelum/sesudah 春分 dan keseluruhan kegiatan sekitar setengah bulan. Kegiatan 神农/祈谷, pasar, pertunjukan, dan开耕 didokumentasikan.
- FT-208 泽林旱龙舟: Pemerintah Ezhou mengonfirmasi 大端午 pada 五月十五至十八, rangkaian 太平船会 dan饯舟 pada tanggal 18. Sumber yang tidak terkait langsung dengan festival dihapus dari daftar rujukan.
- FT-209 吉安中秋烧塔习俗: ICH nasional mengonfirmasi lokasi penting di Anfu, terutama enam wilayah aliran Chenshan, tahapan 垒塔、烧塔、封塔, dan tanggal 八月十五. Klaim asal-usul disajikan secara hati-hati.
- FT-210 大坑舞火龙: ICH nasional dan Pemerintah Hong Kong mengonfirmasi ritual komunitas Hakka Tai Hang selama tiga malam sekitar Mid-Autumn, pembukaan pada 八月十四 dan 龙归天 pada 八月十六.
- Kelima entri dipertahankan. FT-206 tetap memiliki batasan cakupan bersyarat; jumlah kandidat tidak berubah.


## Review sumber FT-211–215 — selesai 2026-12-22

- FT-211 下元节: sudah ditinjau sebelumnya dalam review entri bersyarat. Status dipertahankan; ICH nasional mengonfirmasi 农历十月十五, kaitan 三官/水官, praktik kuil dan keluarga, serta kenyataan bahwa tradisi telah memudar di banyak tempat. Tidak dilakukan audit ulang.
- FT-212 云丘山中和节: dipertahankan. ICH nasional menetapkan hari utama 农历二月十五 dan mendokumentasikan会儿 desa, 朝顶, genderang/秧歌, persembahan, dan variasi晋南. Asal-usul kuno tidak dinyatakan sebagai fakta pasti.
- FT-213 土族鸡蛋会节: dipertahankan. ICH nasional mencatat komunitas Tu di Huzhu dan Datong, tanggal berbeda (三月初三、初八、十八), persembahan kuil, 酬神舞, serta permainan telur. Cakupan dan tanggal dibatasi menurut lokasi.
- FT-214 河东劝耕节: tetap di luar keluaran FT. Sumber ICH mencatat praktik historis pejabat daerah memegang bajak pada 农历二月初二, tetapi tidak memberi bukti cukup tentang festival komunal tersendiri yang masih berlangsung; rekaman sumber tidak dihapus.
- FT-215 小年祭灶节: dipertahankan. Sumber ICH mengonfirmasi 小年/祭灶 sebagai rangkaian perayaan pra-Tahun Baru, dengan tanggal dan isi berbeda menurut daerah; hindari generalisasi sederhana utara–selatan.
- Jumlah kandidat tidak berubah. FT-212, FT-213, dan FT-215 sudah ada dalam dataset dan kini berstatus selesai direview; FT-214 tetap di luar dataset kandidat. FT-211 telah direkonsiliasi ke status selesai direview.


## Review sumber FT-216–220 — selesai 2026-12-22

- FT-216 侗年: dipertahankan. ICH nasional mengonfirmasi praktik bergiliran di komunitas Rongjiang barat laut dan ritual 斗莎. Kalender ICH menjelaskan bahwa tanggal lunar 十一月初一 merupakan tanggal yang disepakati pada awal 1980-an di sejumlah wilayah; riwayat 杨节 sebelumnya berbeda antardaerah.
- FT-217 苗年: dipertahankan. ICH nasional menegaskan perayaan mengikuti 苗历, bukan satu tanggal lunar Han yang seragam, berlangsung setelah panen dan diatur bergiliran antardesa. Cakupan dipersempit pada komunitas Danzhai/Leishan yang didokumentasikan; narasi 蚩尤 diperlakukan sebagai ingatan/kepercayaan tradisional, bukan fakta sejarah terverifikasi.
- FT-218 彝族年: dipertahankan. ICH nasional mengonfirmasi nama 库史, perayaan di Liangshan sekitar 20 November pada hari baik setelah panen, tanpa tanggal tetap. Catatan Tang/Nanzhao tidak disamakan dengan bukti bahwa bentuk modern tidak berubah sejak masa itu.
- FT-219 羌年: dipertahankan. ICH nasional mengonfirmasi tanggal umum 农历十月初一 dan durasi tiga sampai lima hari, dengan variasi antardesa serta sejarah gangguan dan upaya pemulihan pewarisan. Asal-usul awal dinyatakan tidak dapat dipastikan.
- FT-220 畲族三月三: dipertahankan. ICH nasional mengonfirmasi tanggal 农历三月初三 dan tradisi Jingning, termasuk penghormatan leluhur, 乌饭, dan歌会. Legenda 乌稔 dicatat sebagai legenda komunitas; tidak dicampur dengan 三月三 milik kelompok etnis lain.
- Kelima entri memenuhi ruang lingkup FT sebagai perayaan tradisional dengan praktik komunal. Tidak ada perubahan jumlah kandidat.


### Review sumber FT-246–250 — selesai 2026-12-22
- FT-246 查干淖尔冬捕习俗: keputusan sebelumnya untuk tetap di luar keluaran FT dipertahankan. ICH nasional mengategorikannya sebagai adat penangkapan ikan musim dingin; festival wisata modern di sekitar kegiatan tersebut tidak otomatis menjadikan adat kerja itu festival mandiri.
- FT-247 苗族芦笙节: dipertahankan sebagai kelompok festival lokal, bukan satu perayaan Miao dengan tanggal universal. Kandidat diperjelas dengan contoh 舟溪甘囊香芦笙节 (Kaili; lunar 正月十六至二十一 menurut dokumentasi daerah) dan 谷陇“九·二七”芦笙会 (Huangping; lunar 九月二十七至二十九).
- FT-248 苗族新禾节: dipertahankan dan diperbaiki. Sumber menyebut waktu sekitar 小暑至大暑 ketika padi musim panas tumbuh baik/awal mulai matang; desa memilih tanggal sesuai adat dan keadaan tanaman. Redaksi yang mengesankan padi baru mulai tumbuh telah dikoreksi.
- FT-249 傈僳族澡塘会: dipertahankan dan kalender diperjelas. Untuk 登埂, sumber Kementerian Kebudayaan mencatat musim mekarnya kapuk sekitar Desember–Maret, serta pertemuan pada 阔时节 atau春节; tidak ada tanggal lunar tunggal.
- FT-250 傈僳族收获节: dipertahankan. Pusat Bahasa Etnis Universitas Minzu mendukung waktu lunar bulan 9–10 saat padi baru dan jagung dipanen, dengan jamuan, api unggun, nyanyian, dan tari.
- FT-247–250 kini berstatus selesai ditinjau pada manifest. FT-246 tetap di luar kandidat. Jumlah kandidat aktif tetap 418; batch sumber historis tidak diubah. Review ini bersifat terarah, bukan verifikasi menyeluruh semua klaim sejarah.


### Review sumber FT-251–255 — selesai 2026-12-22
- FT-251 瑶族洗泥节: dipertahankan. Pemerintah Hunan/Yongzhou mendukung perayaan agraris komunal pada lunar 5/13 setelah春耕, secara historis tersebar di lebih dari 100 desa平地瑶 di kawasan perbatasan Hunan-Guangxi-Guangdong. Tradisi yang paling utuh terdokumentasi kini terutama di勾蓝瑶寨, Jiangyong. Kandidat diperbaiki agar tidak menggeneralisasi satu desa untuk semua komunitas.
- FT-252 仡佬族敬雀节: status pertahankan bersyarat dan koreksi yang telah diselesaikan pada audit sebelumnya tetap berlaku; review ini hanya rekonsiliasi, bukan audit ulang.
- FT-253 布依族祭老人房: tetap di luar FT. Sumber warisan budaya Yunnan mendeskripsikannya sebagai ritual penghormatan leluhur di bangunan desa, bukan festival komunal mandiri dengan struktur perayaan yang cukup jelas.
- FT-254 仡佬族祭婆王节: tetap ditahan untuk bukti lokal tambahan. Ada dokumentasi Gelao tentang 三月三全村祭婆王, tetapi istilah 婆王/花婆 juga terdokumentasi kuat dalam tradisi Mulao; identitas dan batas praktik entri khusus ini belum cukup terverifikasi secara lokal.
- FT-255 瑶族牛节: tetap di luar FT. Sumber pemerintah menggambarkan praktik utama rumah tangga: membersihkan kandang, memberi sapi istirahat dan pakan, serta persembahan keluarga kepada 牛神. Belum ada bukti cukup tentang struktur festival komunal mandiri.
- Dataset kandidat tetap 418 entri; batch sumber historis tidak diubah.


### Review sumber FT-256–260 — selesai 2026-12-22
- FT-256 仡佬族春社节: tetap ditahan. China Ethnic Culture Resource Database secara eksplisit mencatat 二月春社日 dalam tradisi Gelao (糍粑, persembahan leluhur, membawa menantu perempuan pulang, dan pengumpulan dana bersama untuk persembahan daging); artikel jurnal 2016 juga mencatat tanggal lunar 二月初二. Namun sumber yang ditemukan belum mengidentifikasi komunitas/lokasi spesifik atau menyediakan dokumentasi lapangan yang cukup untuk memastikan skala komunal dan mencegah generalisasi. Status tahan dipertahankan, tetapi dasar atribusi kini lebih kuat.
- FT-257 仡佬族祭三界公: tetap di luar FT. Sumber yang ditemukan hanya tabel sekunder yang menggambarkannya sebagai ritual di lahan pertanian untuk mengusir hama; tidak menunjukkan festival komunal mandiri.
- FT-258 仡佬族保苗节: tetap di luar FT. Tabel sekunder hanya mencatat persembahan kepada 保苗神 pada lunar 六月初八, tanpa struktur perayaan komunal yang cukup.
- FT-259 仡佬族六月初六敬秧苗土地: tetap di luar FT. Sumber NEAC/MUC mencatat persembahan ayam dan粽子 kepada 秧苗土地 di sejumlah wilayah Gelao; bukti mendukung ritual agraria lokal, bukan festival komunal mandiri.
- FT-260 仡佬年: dipertahankan dan kini ditandai selesai ditinjau. Sumber Pusat Bahasa Etnis Universitas Minzu mendukung春节 sebagai perayaan terpenting Gelao dengan penghormatan leluhur dan variasi lokal; tabel jurnal 2016 mencatat rentang除夕至正月十五 serta舞草龙、舞狮、斗鸡会. Klaim kalender lama bulan kesepuluh tetap diberi kualifikasi sebagai sumber sekunder.
- Jumlah kandidat aktif tetap 418; batch historis tidak diubah.


### Review sumber FT-261–265 — selesai 2026-12-22
- FT-261 五大连池药泉会: dipertahankan. ICH nasional dan pemerintah provinsi mengonfirmasi festival Duanwu lintas komunitas Daur, Oroqen, Mongol, Manchu, dan Han, dengan rangkaian kegiatan ritual, seni, sosial, dan rekreasi selama tiga hari pada lunar 五月初四–初六. Koreksi penting: entri kandidat sebelumnya menyebut Ewenki; sumber ICH nasional menyebut Oroqen (鄂伦春族), sehingga kandidat diperbaiki.
- FT-262 朝鲜族流头节: dipertahankan. Pemerintah Heilongjiang mengonfirmasi lunar 六月十五 dan rangkaian荐新, penghormatan dewa pertanian/leluhur, mandi di air mengalir ke timur, 流头面 dan jamuan. Sumber pemerintah 2026 di Ning'an juga mencatat festival tahunan di 江西村.
- FT-263 达斡尔族抹黑节: dipertahankan. Pemerintah provinsi mengonfirmasi tradisi Meilisi pada 正月十六; laporan 2026 yang bersumber dari Departemen Propaganda Qiqihar mendokumentasikan perayaan komunal di莽格吐乡. Cerita asal-usul Khitan/惊鬼 tetap diperlakukan sebagai legenda.
- FT-264 锡伯族鱼清明: tidak diaudit ulang karena sudah direview sebelumnya dan dikembalikan ke PERTAHANKAN; sumber pemerintah provinsi mendukung rangkaian komunal捕鱼、鱼宴、赛马、射箭、摔跤、音乐、歌舞 dan pertemuan哈拉.
- FT-265 多克多尔山祭祀: tetap di luar FT; sumber menggambarkan ritual penghormatan gunung dengan tata persembahan khusus, tanpa bukti rangkaian festival publik mandiri.
- Jumlah kandidat aktif tetap 418; batch sumber historis tidak diubah.


### Review sumber FT-266–270 — selesai 2026-12-22
- FT-266 扎崇节: dipertahankan sebagai festival pasar/perdagangan publik. Pemerintah Kabupaten Aba mengonfirmasi pasar perdagangan tembikar dan pertemuan lintas wilayah Sichuan–Gansu–Qinghai. Klaim pemulihan 1985 dan tanggal modern 15–17 Juni hanya didukung profil daerah sekunder; kandidat kini menyatakan batas kekuatan sumber itu secara eksplisit.
- FT-267 若木纽节: tidak diaudit ulang karena telah ditinjau sebelumnya dan dipertahankan dengan batasan komunitas Jiarong serta variasi 仁古若木纽/党日若木纽. Sumber pemerintah daerah menjelaskan dua pertemuan, kalender, durasi, kegiatan, dan partisipasi antardesa.
- FT-268 新山傈僳族约德节: tidak diaudit ulang karena telah ditinjau sebelumnya dan dipertahankan khusus untuk komunitas Lisu Xinshan, Miyi.
- FT-269 合江开秧门习俗: tetap di luar FT. Ini adalah adat pembukaan musim tanam dan ritual agraris; lomba serta demonstrasi pertanian modern tidak menjadikannya festival mandiri.
- FT-270 川兴大蜡会: dipertahankan dengan batasan. 《四川省志·民俗志》 mencatat prosesi historis pada 正月初八; 西昌市文化馆 mencatat巡游 pada 2023, dan sumber pers daerah Sichuan mendokumentasikan prosesi publik pada 2026. Kandidat kini menyebut pelestarian/penghidupan kembali, bukan mengklaim kesinambungan tanpa putus.
- Jumlah kandidat aktif tetap 418; batch sumber historis tidak diubah.


### Review sumber dan deduplikasi FT-271–275 — 2026-12-22
- FT-271 特懋克节: duplikat FT-037 特懋克节; FT-037 dipertahankan sebagai rekaman kanonis.
- FT-272 泮村灯会: duplikat FT-203 泮村灯会; FT-203 dipertahankan.
- FT-273 三门祭冬: duplikat FT-206 三门祭冬; FT-206 dipertahankan.
- FT-274 佤族木鼓节: duplikat FT-101 佤族木鼓节; FT-101 dipertahankan.
- FT-275 米阔勒节: duplikat FT-069 鄂温克族米阔鲁节; FT-069 dipertahankan sebagai entri lebih awal yang sudah memuat atribusi etnis dan cakupan lebih jelas.
- Kelima entri dikeluarkan dari keluaran kandidat aktif, tetapi rekaman batch sumber dan register_decision awal tidak dihapus/diubah. Ini adalah deduplikasi berdasarkan identitas festival, bukan penilaian bahwa tradisinya tidak layak sebagai FT.
- Jumlah kandidat aktif berkurang dari 418 menjadi 413.


### Review sumber FT-276–280 dan deduplikasi — 2026-12-22
- FT-276 西和乞巧节: dipertahankan sebagai varian regional 乞巧 yang tercatat dalam proyek warisan budaya nasional. Tanggal diperjelas: mulai malam 六月三十, atau 六月二十九 pada bulan kecil, sampai malam 七月初七; cakupan mencakup Xihe dan wilayah terkait di Lixian.
- FT-277 瑶族耍望节: dikeluarkan sebagai duplikat FT-088 瑶族耍歌堂. Sumber Minzu University menjelaskan 耍望节 sebagai nama lain dari 耍歌堂, sehingga tidak layak dihitung sebagai festival tersendiri.
- FT-278 朝鲜族秋夕节: dipertahankan sebagai ID kanonis lebih awal. Konten diperkaya dengan sumber resmi warisan budaya yang lebih rinci; FT-393 (judul/identitas tradisi sama) dikeluarkan dari keluaran aktif.
- FT-279 延边朝鲜族老年节: dipertahankan sebagai perayaan komunitas modern khusus Yanbian. Kronologi diperjelas: usulan pada 1983 dan keputusan pemerintah prefektur pada April 1984; tanggal perayaan 15 Agustus Masehi.
- FT-280 赫哲族开江节: dipertahankan dengan batasan komunitas Siping, Raohe. Sumber pemerintah mengonfirmasi kegiatan tahunan awal Mei dengan祭江、醒网 dan祈福; unsur wisata kontemporer dipisahkan dari inti tradisi.
- FT-277 dan FT-393 diarsipkan di luar keluaran aktif; rekaman sumber dan register awal tetap dipertahankan.


### Review sumber FT-281–285 — 2026-12-22
- FT-281 牟定三月会: dipertahankan sebagai pertemuan publik tahunan Mouding dengan 左脚舞, pertunjukan dan pasar. Jadwal edisi modern berubah; 2026 berlangsung 13–15 Mei.
- FT-282 陇端节: dipertahankan sebagai festival komunal Zhuang di Funing. Sumber ICH Yunnan mencatat undangan antardesa, opera 壮戏, 对歌, permainan, pasar, dan 长街宴; rentang jadwal lunar ditentukan desa tuan rumah.
- FT-283 双柏彝族虎文化节: dipertahankan dengan batasan sebagai festival budaya kabupaten modern sejak 2007, umumnya sekitar 二月初八. Edisi 2025 berlangsung 7–10 Maret (农历二月初八至十一). Dibedakan dari 虎节 tradisional Xiaomaidi pada 正月初八至十五.
- FT-284 彝族阿细祭火: syarat review sebelumnya diselesaikan. Uraian dibatasi pada perayaan komunal Hongwan, Xiyi, Maitreya pada 二月初三; program 2026 mencatat迎宾、敬献神龙树、松毛宴、钻木取火、送旧火迎新火 dan祭火狂欢.
- FT-285 石宝山歌会: dipertahankan. ICH nasional mengonfirmasi pertemuan Bai di Shibao Mountain pada 七月二十七至八月初一, dengan peserta lintas wilayah dan nyanyian berbalasan sebagai inti.
- Penelusuran duplikasi tidak menemukan duplikat langsung untuk lima identitas tersebut dalam dataset aktif. FT-283 dibedakan dari 虎节 tradisional; kemiripan tema tidak menjadikannya satu acara yang sama.
