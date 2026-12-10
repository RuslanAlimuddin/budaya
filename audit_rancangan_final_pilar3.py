#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
audit_rancangan_final_pilar3.py — REVISI (READ ONLY)

Rancangan keputusan final Pilar 3. Menghasilkan TXT + JSON decision document.
BUKAN penggabungan. BUKAN pilar_3_best.json. Sumber A dan B tidak diubah.

Sumber DIBACA (wajib):
  A = C:\\mandarin_app\\data\\pelajaran\\New folder\\pilar_3.json
  B = C:\\mandarin_app\\data\\pelajaran\\New folder\\pilar_3_fixed.json

Laporan DIBACA (opsional, isi dibaca; timestamped terbaru dipilih):
  7 laporan audit lama (lihat REF_REPORTS)

File DITULIS (timestamped, tidak menimpa):
  audit_rancangan_final_pilar3_YYYYMMDD_HHMMSS.txt
  audit_rancangan_final_pilar3_YYYYMMDD_HHMMSS.json

PERLINDUNGAN SUMBER:
  - SHA256 sebelum & sesudah wajib identik
  - Jika SHA256 tidak cocok acuan → override di-disable total
  - Tidak ada operasi tulis ke A/B
  - JSON output diverifikasi read-back
"""

from pathlib import Path
import sys, json, hashlib, re, glob, traceback
from collections import defaultdict, Counter
from datetime import datetime

# ================================================================
# KONFIGURASI
# ================================================================
BASE_DIR = Path(r"C:\mandarin_app")
FILE_A = BASE_DIR / "data" / "pelajaran" / "New folder" / "pilar_3.json"
FILE_B = BASE_DIR / "data" / "pelajaran" / "New folder" / "pilar_3_fixed.json"

REF_REPORTS = [
    "audit_banding_pilar3.txt",
    "audit_kualitas_pilar3.txt",
    "audit_contoh_pilar3.txt",
    "audit_validasi_liangci_pilar3.txt",
    "audit_final_linguistik_pilar3.txt",
    "audit_keputusan_penggabungan_pilar3.txt",
    "audit_verifikasi_keputusan_pilar3_20261210_095101.txt",
]
REF_TIMESTAMPED_PATTERN = "audit_verifikasi_keputusan_pilar3_*.txt"

EXPECTED_SHA_A = "83078d957b25f299f3ccf8219638016c0a7af6c6990bf0242fb742bddf5fb9b2"
EXPECTED_SHA_B = "32d86fdd9836c78f8b46e0e389000662fa2d6351301808e58ecfc7e95c9ffcde"

SEP = "=" * 78
SUB = "-" * 78
MAX_CMD = 200

# Keputusan
D_KA, D_KB, D_KK, D_GK = "PERTAHANKAN_A", "PERTAHANKAN_B", "PERTAHANKAN_KEDUANYA", "GABUNGKAN_KONTEN"
D_PF, D_KH, D_LK, D_TM = "PERBAIKI_SEBELUM_DIGUNAKAN", "KATEGORI_KHUSUS", "LATIHAN_KESALAHAN", "TINJAU_MANUAL"
ALL_DECISIONS = [D_KA, D_KB, D_KK, D_GK, D_PF, D_KH, D_LK, D_TM]

# ================================================================
# OVERRIDE KHUSUS (dengan syarat verifikasi identitas)
# Setiap override memuat: expected_hanzi, expected_unit_type, expected_source
# ================================================================
OVERRIDE_SPECS = {
    # C.1 — 5 misclassified
    "A-0013": {"expected_hanzi": "这张照片", "expected_unit_type": "EXAMPLE", "expected_source": "A",
               "decision": D_KA, "confidence": "tinggi",
               "reason": "Bentuk 这张照片 benar (张 = 量词 benda datar, mengikuti demonstratif 这).",
               "action": "Gunakan versi A; klasifikasi LATIHAN_KESALAHAN di audit sebelumnya keliru.",
               "category": "C1_misclassified"},
    "A-0084": {"expected_hanzi": "两辆公交车来了。", "expected_unit_type": "EXAMPLE", "expected_source": "A",
               "decision": D_KA, "confidence": "tinggi",
               "reason": "Bentuk 两辆公交车来了 benar (辆 = 量词 kendaraan beroda).",
               "action": "Gunakan versi A; klasifikasi LATIHAN_KESALAHAN keliru.",
               "category": "C1_misclassified"},
    "A-0179": {"expected_hanzi": "两箱矿泉水", "expected_unit_type": "EXAMPLE", "expected_source": "A",
               "decision": D_KA, "confidence": "tinggi",
               "reason": "Bentuk 两箱矿泉水 benar (箱 = 量词 wadah/kardus).",
               "action": "Gunakan versi A; klasifikasi LATIHAN_KESALAHAN keliru.",
               "category": "C1_misclassified"},
    "A-0201": {"expected_hanzi": "一枚宅男", "expected_unit_type": "EXAMPLE", "expected_source": "A",
               "decision": D_KH, "confidence": "tinggi",
               "reason": "一枚宅男 = penggunaan kreatif/internet/slang; bukan kesalahan tata bahasa.",
               "action": "Pindahkan ke subbagian 'kreativitas 量词', bukan latihan kesalahan.",
               "category": "C1_misclassified"},
    "B-0028": {"expected_hanzi": "三种颜色", "expected_unit_type": "EXAMPLE", "expected_source": "B",
               "decision": D_KB, "confidence": "tinggi",
               "reason": "Bentuk 三种颜色 benar (种 = 量词 untuk jenis/kategori).",
               "action": "Gunakan versi B; klasifikasi LATIHAN_KESALAHAN keliru.",
               "category": "C1_misclassified"},
    # C.2 — 4 form corrections
    "B-0118": {"expected_hanzi": "一个山", "expected_unit_type": "EXAMPLE", "expected_source": "B",
               "decision": D_PF, "confidence": "tinggi",
               "reason": "一个山 → 一座山 (山 menggunakan 座).",
               "action": "Perbaiki atau pindahkan ke latihan kesalahan dengan label eksplisit.",
               "category": "C2_form"},
    "B-0120": {"expected_hanzi": "一个飞机", "expected_unit_type": "EXAMPLE", "expected_source": "B",
               "decision": D_PF, "confidence": "tinggi",
               "reason": "一个飞机 → 一架飞机 (飞机 menggunakan 架).",
               "action": "Perbaiki atau pindahkan ke latihan kesalahan dengan label eksplisit.",
               "category": "C2_form"},
    "B-0122": {"expected_hanzi": "一个树", "expected_unit_type": "EXAMPLE", "expected_source": "B",
               "decision": D_PF, "confidence": "tinggi",
               "reason": "一个树 → 一棵树 (树 menggunakan 棵).",
               "action": "Perbaiki atau pindahkan ke latihan kesalahan dengan label eksplisit.",
               "category": "C2_form"},
    "B-0132": {"expected_hanzi": "一本纸", "expected_unit_type": "EXAMPLE", "expected_source": "B",
               "decision": D_TM, "confidence": "sedang",
               "reason": "一本纸 tidak lazim untuk selembar kertas (→ 一张纸). "
                         "Jika maksudnya 'buku yang terbuat dari kertas', perlu konteks lebih jelas.",
               "action": "Verifikasi konteks; jika selembar kertas ganti 量词; jika buku, perjelas frasa.",
               "category": "C2_form"},
}

# C.3 — 3 pasangan nuansa (PERTAHANKAN_KEDUANYA)
NUANCE_PAIRS = [
    {"a_id": "A-0040", "b_id": "B-0024", "hanzi": "一个问题"},
    {"a_id": "A-0097", "b_id": "B-0077", "hanzi": "一件衣服"},
    {"a_id": "A-0124", "b_id": "B-0111", "hanzi": "一包糖"},
]

# C.4 — 18 pasangan same-content (PERTAHANKAN_KEDUANYA)
SAME_CONTENT_PAIRS = [
    ("A-0011", "B-0005", "三本书"), ("A-0025", "B-0169", "一本书"),
    ("A-0038", "B-0023", "一个人"), ("A-0039", "B-0037", "三个学生"),
    ("A-0041", "B-0027", "一种语言"), ("A-0071", "B-0058", "一条鱼"),
    ("A-0073", "B-0061", "一粒米"), ("A-0125", "B-0112", "一盒饼干"),
    ("A-0126", "B-0113", "一瓶水"), ("A-0127", "B-0114", "一碗饭"),
    ("A-0128", "B-0115", "一杯咖啡"), ("A-0152", "B-0127", "一条鱼"),
    ("A-0153", "B-0128", "一块鱼"), ("A-0154", "B-0059", "一张纸"),
    ("A-0155", "B-0131", "一叠纸"), ("A-0190", "B-0140", "三心二意"),
    ("A-0322", "B-0226", "三本书"), ("A-0325", "B-0227", "一位老师"),
]

# ================================================================
# KONSTANTA
# ================================================================
HANZI_KEYS = ["hanzi", "汉字", "漢字", "aksara", "karakter", "mandarin", "zh", "chinese", "teks_mandarin"]
PINYIN_KEYS = ["pinyin", "pīnyīn", "pin_yin", "pronunciation", "cara_baca", "baca", "bacaan", "romanisasi", "latin"]
ARTI_KEYS = ["arti", "meaning", "arti_indonesia", "terjemahan", "translate", "translation", "indonesia", "makna", "id"]
CATATAN_KEYS = ["catatan", "penjelasan", "note", "notes", "keterangan", "usage", "penggunaan", "info", "komentar", "tips"]
TITLE_KEYS = ["judul", "title", "nama", "heading", "name", "topik", "topic"]
SECTION_KEYS = ["bagian", "sections", "daftar_bagian", "materi", "section", "bab", "units", "unit"]
TABLE_ROW_KEYS = ["baris", "rows", "data_tabel", "tabel_data"]
TABLE_HEADER_KEYS = ["header", "kolom", "columns", "header_tabel"]

STRONG_ERROR = ["salah", "kesalahan", "keliru", "tidak benar", "wrong", "error", "❌", "✗", "×"]
KREATIF_HINT = ["kreatif", "internet", "slang", "bercanda", "playful", "gaul",
                "metaforis", "humor", "ironis", "genit", "bukan bentuk netral",
                "bukan bentuk baku", "penggunaan kreatif"]

NUMERAL_CHARS = set("一二三四五六七八九十零两半几百万千壹贰叁肆伍陆柒捌玖拾")
PRECEDING_UNITS = NUMERAL_CHARS | set("这那哪每各几多少")
LIANGCI_CHARS = set(
    "个本张只条件位名双杯瓶碗盘份辆架台部把支根棵座所间家头匹群朵片"
    "块颗粒次遍场阵封套对层级种艘枚滴束副串排滩缕番趟项门顶贴页节章"
    "篇首堵幅具盒包袋罐桶箱口眼句段截面栋幢列行组叠摞捆卷"
)

# (量词, noun) yang PASTI salah/tidak lazim (ungrammatical)
WRONG_LIANGCI = {
    ("个", "山"): "座", ("个", "树"): "棵", ("个", "飞机"): "架",
    ("个", "马"): "匹", ("个", "牛"): "头", ("个", "鱼"): "条",
    ("个", "河"): "条", ("个", "路"): "条", ("个", "笔"): "支",
    ("个", "花"): "朵", ("个", "伞"): "把", ("个", "刀"): "把",
    ("个", "椅子"): "把", ("个", "扇子"): "把", ("个", "书"): "本",
    ("个", "狗"): "只", ("个", "猫"): "只", ("个", "鞋"): "双",
    ("个", "帽子"): "顶", ("本", "纸"): "张",
}

# (量词, noun) yang KONTEKSTUAL — bisa benar tergantung perspektif
CONTEXT_DEPENDENT_LIANGCI = {
    ("只", "鞋"): "Benar jika merujuk satu sepatu dari sepasang",
    ("套", "书"): "Benar jika merujuk satu set/seri buku",
    ("群", "人"): "Lazim untuk sekelompok orang",
    ("片", "纸"): "Benar untuk potongan/bidang kertas",
    ("块", "鱼"): "Benar untuk sepotong ikan",
    ("块", "肉"): "Lazim untuk sepotong daging",
    ("条", "鱼"): "Lazim untuk ikan utuh",
    ("张", "纸"): "Lazim untuk selembar kertas",
    ("滴", "水"): "Lazim untuk setetes air",
}

CORRECT_LIANGCI = {
    "山": ["座"], "树": ["棵"], "飞机": ["架"], "纸": ["张"],
    "狗": ["只", "条"], "猫": ["只", "条"], "鞋": ["双"], "帽子": ["顶"],
    "糖": ["包", "颗", "袋", "块"], "书": ["本"], "杂志": ["本"],
    "车": ["辆"], "汽车": ["辆"], "公交车": ["辆"], "矿泉水": ["瓶", "箱", "桶"],
    "水": ["杯", "瓶", "桶"], "颜色": ["种", "个"], "照片": ["张"],
    "宅男": ["个", "位", "名"], "问题": ["个"], "衣服": ["件"],
    "人": ["个", "位", "名", "口"], "米饭": ["碗"], "咖啡": ["杯"],
}
SPECIAL_NOUNS = {"小仙女", "宅男", "女神", "男神", "奇葩", "小白", "大佬",
                 "杠精", "咸鱼", "狗粮", "单身狗", "打工人", "渣男", "渣女",
                 "网红", "学霸", "学渣", "高富帅", "白富美", "小可爱", "小鲜肉"}

STOPWORDS_ID = {"satu", "se", "seekor", "sebuah", "sepasang", "seorang",
                "sebutir", "selembar", "sebatang", "setangkai", "atau", "dan",
                "serta", "tapi", "tetapi", "namun", "yang", "itu", "ini",
                "di", "ke", "dari", "untuk", "dengan", "ada", "adalah",
                "merupakan", "para", "beberapa", "banyak", "buah", "biji"}

CANONICAL_TOPICS = [
    ("konsep_dasar", ["konsep dasar", "mengapa", "pengertian", "apa itu"]),
    ("rumus_struktur", ["angka satu", "penghilangan", "posisi", "rumus", "struktur"]),
    ("ge_dan_zhong", ["个 dan", "serba guna", "dua kata bantu dasar"]),
    ("manusia", ["manusia", "profesi", "nuansa sosial"]),
    ("bentuk_fisik", ["bentuk", "fisik"]),
    ("kendaraan", ["kendaraan", "mesin"]),
    ("pakaian", ["pakaian", "aksesori"]),
    ("kelompok", ["kelompok", "tumpukan", "set", "gugus"]),
    ("wadah", ["wadah", "kemasan", "pengemasan"]),
    ("tindakan", ["tindakan", "frekuensi", "sudut pandang"]),
    ("perspektif", ["perspektif"]),
    ("abstrak", ["abstrak", "peristiwa", "suara", "makan"]),
    ("idiom", ["idiom", "pengecualian", "tidak boleh digeneralisasikan"]),
    ("slang", ["gaul", "internet", "kreativitas", "kreatif"]),
    ("register", ["formal", "informal", "regional"]),
    ("kesalahan", ["kesalahan umum", "salah vs benar"]),
    ("strategi", ["strategi", "memilih"]),
    ("tabel", ["tabel perbandingan", "tabel lengkap"]),
    ("latihan", ["latihan", "rangkuman", "rekap"]),
]

HANZI_RE = re.compile(r"[\u3400-\u4dbf\u4e00-\u9fff\uf900-\ufaff]")
HTML_RE = re.compile(r"<[^>]+>")

# ================================================================
# UTIL
# ================================================================
def strip_html(s):
    if not isinstance(s, str): return s
    return HTML_RE.sub("", s)

def trunc(s, n=180):
    s = "" if s is None else str(s)
    s = s.replace("\n", " ⏎ ")
    return s if len(s) <= n else s[: n - 3] + "..."

def sha256_file(path):
    h = hashlib.sha256()
    with path.open("rb") as f:
        for chunk in iter(lambda: f.read(65536), b""):
            h.update(chunk)
    return h.hexdigest()

def load_json(path):
    try:
        with path.open("r", encoding="utf-8-sig") as f:
            return json.load(f), None
    except FileNotFoundError:
        return None, "file tidak ditemukan"
    except json.JSONDecodeError as e:
        return None, "JSON tidak valid: %s" % e
    except Exception as e:
        return None, "gagal membaca: %s" % e

def content_hash(*parts):
    s = "|".join((str(p) if p is not None else "").strip() for p in parts)
    return hashlib.sha256(s.encode("utf-8")).hexdigest()[:16]

def path_to_str(path):
    s = ""
    for p in path:
        if isinstance(p, int): s += "[%d]" % p
        else: s += ("." if s else "") + str(p)
    return s or "(root)"

def find_field(node, candidates):
    if not isinstance(node, dict): return None
    low = [c.lower() for c in candidates]
    for k in node:
        if isinstance(k, str) and k.lower().strip() in low:
            return node[k]
    return None

def get_title(node):
    if isinstance(node, str): return trunc(strip_html(node.strip()), 100) or "(kosong)"
    if isinstance(node, dict):
        for k in TITLE_KEYS:
            v = node.get(k)
            if isinstance(v, str) and v.strip():
                return trunc(strip_html(v.strip()), 100)
    return "(tanpa judul)"

def text_similar(a, b):
    if not a or not b: return 0.0
    a, b = strip_html(a), strip_html(b)
    na = re.sub(r"\s+", "", a); nb = re.sub(r"\s+", "", b)
    if na == nb: return 1.0
    def ngrams(s, n=3):
        return Counter(s[i:i+n] for i in range(max(1, len(s)-n+1)))
    ga, gb = ngrams(na), ngrams(nb)
    if not ga or not gb: return 0.0
    return sum((ga & gb).values()) / float(sum((ga | gb).values()))

# ================================================================
# REPORTER
# ================================================================
class Reporter:
    def __init__(self, path):
        self.path = path
        self.fh = open(path, "w", encoding="utf-8")
        self.cmd_lines = 0
    def file(self, s=""): self.fh.write(s + "\n")
    def cmd(self, s=""):
        if self.cmd_lines < MAX_CMD: print(s); self.cmd_lines += 1
        elif self.cmd_lines == MAX_CMD: print("... [CMD dibatasi; lihat TXT]"); self.cmd_lines += 1
    def both(self, s=""): self.file(s); self.cmd(s)
    def section(self, n, title):
        b = "\n" + SEP + "\nBAGIAN %d — %s\n" % (n, title) + SEP
        self.file(b)
        if self.cmd_lines < MAX_CMD: print(b); self.cmd_lines += 4
    def sub(self, title):
        b = "\n" + SUB + "\n" + title + "\n" + SUB
        self.file(b)
        if self.cmd_lines < MAX_CMD: print(b); self.cmd_lines += 4
    def progress(self, m): print("  [proses] " + m)
    def close(self):
        try: self.fh.close()
        except Exception: pass

def make_timestamped_paths():
    stamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    return (
        BASE_DIR / ("audit_rancangan_final_pilar3_%s.txt" % stamp),
        BASE_DIR / ("audit_rancangan_final_pilar3_%s.json" % stamp),
    )

# ================================================================
# READ PRIOR REPORTS
# ================================================================
def read_prior_reports(base_dir):
    """Baca isi laporan lama (bukan hanya cek is_file)."""
    results = {}
    for name in REF_REPORTS:
        path = base_dir / name
        if path.is_file():
            try:
                text = path.read_text(encoding="utf-8", errors="replace")
                results[name] = {
                    "exists": True,
                    "size_bytes": len(text.encode("utf-8")),
                    "preview": text.split("\n", 1)[0][:200] if text else "",
                }
            except Exception as e:
                results[name] = {"exists": True, "error": str(e)}
        else:
            results[name] = {"exists": False}

    # Cari laporan timestamped terbaru
    pattern = str(base_dir / REF_TIMESTAMPED_PATTERN)
    files = sorted(glob.glob(pattern))
    if files:
        newest = Path(files[-1])
        try:
            text = newest.read_text(encoding="utf-8", errors="replace")
            results["<timestamped_newest>"] = {
                "exists": True,
                "path": str(newest),
                "size_bytes": len(text.encode("utf-8")),
                "preview": text.split("\n", 1)[0][:200] if text else "",
            }
        except Exception as e:
            results["<timestamped_newest>"] = {"exists": True, "path": str(newest), "error": str(e)}
    else:
        results["<timestamped_newest>"] = {"exists": False,
                                            "note": "tidak ada file %s" % REF_TIMESTAMPED_PATTERN}
    return results

# ================================================================
# INVENTARIS (REVISI)
# ================================================================
def find_sections_root(data):
    if isinstance(data, list) and data: return data, ()
    if isinstance(data, dict):
        for k in SECTION_KEYS:
            v = data.get(k)
            if isinstance(v, list) and v: return v, (k,)
        for k in ("materi", "content", "data", "pelajaran"):
            v = data.get(k)
            if isinstance(v, dict):
                for kk in SECTION_KEYS:
                    vv = v.get(kk)
                    if isinstance(vv, list) and vv: return vv, (k, kk)
    return [], ()

def extract_example(node):
    """Ekstrak contoh jika dict punya hanzi + (pinyin atau arti)."""
    if not isinstance(node, dict): return None
    h = find_field(node, HANZI_KEYS); p = find_field(node, PINYIN_KEYS)
    a = find_field(node, ARTI_KEYS); c = find_field(node, CATATAN_KEYS)
    h = h.strip() if isinstance(h, str) else ""
    p = p.strip() if isinstance(p, str) else ""
    a = a.strip() if isinstance(a, str) else ""
    c = c.strip() if isinstance(c, str) else ""
    if h and (p or a):
        return {"hanzi": h, "pinyin": p, "arti": a, "catatan": c}
    return None

def is_table(node):
    if not isinstance(node, dict): return False
    for k in TABLE_ROW_KEYS:
        v = node.get(k)
        if isinstance(v, list) and v:
            if any(h in node for h in TABLE_HEADER_KEYS): return True
            tipe = str(node.get("tipe", "")).lower()
            if "tabel" in tipe or "table" in tipe: return True
    return False

def get_table_data(node):
    """Ambil header dan rows dari tabel, dukung semua variasi key."""
    header = None
    for hk in TABLE_HEADER_KEYS:
        if hk in node and isinstance(node[hk], list):
            header = node[hk]; break
    rows = None
    rows_key_used = None
    for rk in TABLE_ROW_KEYS:
        if rk in node and isinstance(node[rk], list):
            rows = node[rk]; rows_key_used = rk; break
    return header or [], rows or [], rows_key_used

def make_unit(unit_type, path, section_idx, section_title, source, counter_val,
              raw_text="", hanzi="", pinyin="", arti="", catatan="", meta=None):
    return {
        "id": "%s-%04d" % (source, counter_val), "source": source,
        "path": path_to_str(path), "_path_tuple": path,
        "section_idx": section_idx, "section_title": section_title,
        "unit_type": unit_type, "raw_text": raw_text,  # FULL, tidak dipotong
        "hanzi": hanzi, "pinyin": pinyin, "arti": arti, "catatan": catatan,
        "content_hash": content_hash(raw_text, hanzi, pinyin, arti, catatan),
        "meta": meta or {},
    }

def get_typed_kind(node):
    """Return klasifikasi unit untuk dict yang bertipe (peringatan, paragraf, dll)."""
    if not isinstance(node, dict): return None, None
    tipe = node.get("tipe", "")
    if not isinstance(tipe, str): return None, None
    tl = tipe.lower()
    text = None
    for k in ("teks", "text", "isi", "konten", "content"):
        v = node.get(k)
        if isinstance(v, str) and v.strip():
            text = v.strip(); break
    if "peringatan" in tl or "warning" in tl: return "WARNING", text
    if "paragraf" in tl or "paragraph" in tl: return "PARAGRAPH", text
    if "rumus" in tl or "formula" in tl: return "FORMULA", text
    if "catatan" in tl or "note" in tl: return "NOTE", text
    if "ringkasan" in tl or "summary" in tl: return "SUMMARY", text
    return None, None

def walk_section(node, path, section_idx, section_title, source, counter, units,
                 unclassified, depth=0):
    """Walker rekursif revisi — tidak membuang materi hanya karena pendek."""
    if depth > 20:  # guard against pathological nesting
        unclassified.append({"path": path_to_str(path), "reason": "max_depth_reached",
                              "type": type(node).__name__})
        return

    if isinstance(node, dict):
        # 1) Example?
        ex = extract_example(node)
        if ex:
            counter[0] += 1
            raw = " | ".join(x for x in (ex["hanzi"], ex["pinyin"], ex["arti"], ex["catatan"]) if x)
            units.append(make_unit("EXAMPLE", path, section_idx, section_title, source,
                                   counter[0], raw_text=raw, hanzi=ex["hanzi"],
                                   pinyin=ex["pinyin"], arti=ex["arti"], catatan=ex["catatan"]))
            # Contoh tidak punya anak yang perlu ditelusuri, tapi simpan extra keys jika ada
            extra_keys = [k for k in node.keys()
                          if k not in HANZI_KEYS + PINYIN_KEYS + ARTI_KEYS + CATATAN_KEYS
                          and k not in ("tipe", "type", "jenis")]
            if extra_keys:
                units[-1]["meta"]["extra_keys"] = extra_keys
            return

        # 2) Table?
        if is_table(node):
            counter[0] += 1
            table_id = "%s-%04d" % (source, counter[0])
            header, rows, rows_key = get_table_data(node)
            units.append(make_unit("TABLE", path, section_idx, section_title, source, counter[0],
                                   raw_text=json.dumps(node, ensure_ascii=False),
                                   meta={"table_id": table_id, "header": header,
                                         "rows": rows, "row_count": len(rows),
                                         "rows_key_used": rows_key}))
            return

        # 3) Typed dict (peringatan, paragraf, rumus, catatan, ringkasan)
        ttype, ttext = get_typed_kind(node)
        if ttype and ttext:
            counter[0] += 1
            units.append(make_unit(ttype, path, section_idx, section_title, source,
                                   counter[0], raw_text=ttext))
            return

        # 4) Poin/daftar/items list
        for key in ("daftar", "poin", "items", "list", "bullet"):
            v = node.get(key)
            if isinstance(v, list):
                handled = False
                for i, item in enumerate(v):
                    if isinstance(item, str) and item.strip():
                        counter[0] += 1
                        units.append(make_unit("POINT", path + (key, i), section_idx,
                                               section_title, source, counter[0],
                                               raw_text=item.strip()))
                        handled = True
                    elif isinstance(item, dict):
                        walk_section(item, path + (key, i), section_idx, section_title,
                                     source, counter, units, unclassified, depth + 1)
                        handled = True
                if handled:
                    # Recurse only non-list keys
                    for k, val in node.items():
                        if k in ("daftar", "poin", "items", "list", "bullet"): continue
                        if isinstance(val, (dict, list)):
                            walk_section(val, path + (k,), section_idx, section_title,
                                         source, counter, units, unclassified, depth + 1)
                    return

        # 5) Rekurs normal
        for k, v in node.items():
            walk_section(v, path + (k,), section_idx, section_title, source,
                         counter, units, unclassified, depth + 1)

    elif isinstance(node, list):
        for i, item in enumerate(node):
            walk_section(item, path + (i,), section_idx, section_title, source,
                         counter, units, unclassified, depth + 1)

    elif isinstance(node, str):
        s = strip_html(node.strip())
        if not s: return
        if s == section_title: return
        # Terima semua string (tidak ada threshold)
        # Klasifikasi berdasarkan panjang: PARAGRAPH jika > 200, TEXT lainnya
        utype = "PARAGRAPH" if len(s) > 200 else "TEXT"
        counter[0] += 1
        units.append(make_unit(utype, path, section_idx, section_title, source,
                               counter[0], raw_text=s))

def build_inventory(data, source):
    units = []; counter = [0]; unclassified = []
    if isinstance(data, dict):
        for k in ("judul", "title", "ringkasan", "summary", "deskripsi"):
            v = data.get(k)
            if isinstance(v, str) and v.strip():
                counter[0] += 1
                units.append(make_unit("META", (k,), 0, "(root metadata)", source,
                                       counter[0], raw_text=strip_html(v.strip())))
    sections, prefix = find_sections_root(data)
    if sections:
        for i, sec in enumerate(sections):
            title = get_title(sec)
            counter[0] += 1
            units.append(make_unit("HEADING", prefix + (i,), i + 1, title, source,
                                   counter[0], raw_text=title))
            walk_section(sec, prefix + (i,), i + 1, title, source, counter, units, unclassified)
    else:
        walk_section(data, (), 0, "(root)", source, counter, units, unclassified)
    return units, unclassified

# ================================================================
# 量词 & KLASIFIKASI
# ================================================================
def find_liangci_uses(hanzi):
    if not isinstance(hanzi, str) or not hanzi: return []
    chars = list(hanzi); out = []
    for i, ch in enumerate(chars):
        if ch not in LIANGCI_CHARS: continue
        j = i - 1
        while j >= 0 and j >= i - 2 and chars[j] in PRECEDING_UNITS: j -= 1
        num_start = j + 1
        if num_start == i: continue
        numeral = "".join(chars[num_start:i])
        k = i + 1; noun_chars = []
        while k < len(chars) and len(noun_chars) < 5:
            c = chars[k]
            if not HANZI_RE.match(c) or c in NUMERAL_CHARS or c in LIANGCI_CHARS: break
            noun_chars.append(c); k += 1
        out.append({"numeral": numeral, "liangci": ch, "noun": "".join(noun_chars),
                    "raw": "".join(chars[num_start:k])})
    return out

def analyze_liangci(hanzi):
    """Heuristik. Kategori: strong/soft/correct/creative/context_dependent."""
    uses = find_liangci_uses(hanzi)
    out = {"all": uses, "strong": [], "soft": [], "correct": [],
           "creative": [], "context_dependent": []}
    for u in uses:
        lc, noun = u["liangci"], u["noun"]
        if not noun: continue
        key = (lc, noun)
        if key in CONTEXT_DEPENDENT_LIANGCI:
            out["context_dependent"].append({
                **u, "note": CONTEXT_DEPENDENT_LIANGCI[key],
                "reason": "Pemakaian kontekstual — tidak otomatis salah",
            })
        elif key in WRONG_LIANGCI:
            out["strong"].append({**u, "correct": WRONG_LIANGCI[key],
                                  "reason": "'%s' + '%s' tidak lazim; sebaiknya %s"
                                            % (lc, noun, WRONG_LIANGCI[key])})
        elif noun in CORRECT_LIANGCI:
            if lc in CORRECT_LIANGCI[noun]:
                out["correct"].append({**u, "reason": "sesuai"})
            else:
                out["soft"].append({**u, "suggested": CORRECT_LIANGCI[noun],
                                    "reason": "'%s' kurang lazim untuk '%s'; lazimnya %s"
                                              % (lc, noun, "/".join(CORRECT_LIANGCI[noun]))})
    for sn in SPECIAL_NOUNS:
        if sn in (hanzi or ""): out["creative"].append(sn)
    return out

def classify_translation(a, b):
    a = (a or "").strip(); b = (b or "").strip()
    if a == b: return "IDENTIK", "teks sama"
    if not a or not b: return "PERLU_TINJAU_MANUAL", "satu sisi kosong"
    la, lb = a.lower(), b.lower()
    ta = set(re.findall(r"[a-z]+", la)) - STOPWORDS_ID
    tb = set(re.findall(r"[a-z]+", lb)) - STOPWORDS_ID
    if not ta or not tb: return "PERLU_TINJAU_MANUAL", "tidak bisa ditokenisasi"
    inter = ta & tb; union = ta | tb
    jac = len(inter) / float(len(union)) if union else 0.0
    extra_a = ta - tb; extra_b = tb - ta
    has_or_a = " atau " in (" " + la + " ")
    has_or_b = " atau " in (" " + lb + " ")
    if has_or_a != has_or_b and jac >= 0.4:
        return "VARIASI_LINGKUP", "satu sisi menyebut 'atau', jac=%.2f" % jac
    if jac >= 0.5 and len(extra_a) + len(extra_b) <= 2:
        return "VARIASI_REDAKSI", "overlap tinggi (jac=%.2f)" % jac
    if jac >= 0.4: return "VARIASI_LINGKUP", "overlap sebagian, jac=%.2f" % jac
    return "PERBEDAAN_MAKNA", "overlap rendah, jac=%.2f" % jac

# ================================================================
# MATCHING A↔B (kandidat, bukan bukti merge)
# ================================================================
def match_units(units_a, units_b):
    """Return {a_id: {b_id|None, category, similarity, is_verified, is_ambiguous, candidates?}}."""
    a_du = [u for u in units_a if u["unit_type"] != "TABLE_ROW" and u["unit_type"] != "HEADING"]
    b_du = [u for u in units_b if u["unit_type"] != "TABLE_ROW" and u["unit_type"] != "HEADING"]

    b_by_hash = defaultdict(list); b_by_key = defaultdict(list)
    b_by_sec_hanzi = defaultdict(list); b_by_hanzi = defaultdict(list)
    for b in b_du:
        b_by_hash[b["content_hash"]].append(b)
        if b["hanzi"]:
            b_by_key[(b["hanzi"], b.get("pinyin",""), b.get("arti",""), b.get("catatan",""))].append(b)
            b_by_sec_hanzi[(b["section_idx"], b["hanzi"])].append(b)
            b_by_hanzi[b["hanzi"]].append(b)

    used = set(); matches = {}

    def try_pass(bucket, a, sim, category, verified, key=None):
        if a["id"] in matches: return
        if key is None: return
        cands = [b for b in bucket.get(key, []) if b["id"] not in used]
        if len(cands) == 1:
            used.add(cands[0]["id"])
            matches[a["id"]] = {"b_id": cands[0]["id"], "similarity": sim,
                                "category": category, "is_verified": verified,
                                "is_ambiguous": False}
        elif len(cands) > 1:
            matches[a["id"]] = {"b_id": None, "similarity": sim,
                                "category": category, "is_verified": False,
                                "is_ambiguous": True,
                                "candidates": [c["id"] for c in cands]}

    # Pass 1: hash identik
    for a in a_du: try_pass(b_by_hash, a, 1.0, "exact_hash", True, key=a["content_hash"])
    # Pass 2: fields identik
    for a in a_du:
        if not a["hanzi"]: continue
        key = (a["hanzi"], a.get("pinyin",""), a.get("arti",""), a.get("catatan",""))
        try_pass(b_by_key, a, 0.99, "exact_fields", True, key=key)
    # Pass 3: hanzi + section sama
    for a in a_du:
        if not a["hanzi"]: continue
        try_pass(b_by_sec_hanzi, a, 0.9, "same_context_hanzi", True,
                 key=(a["section_idx"], a["hanzi"]))
    # Pass 4: hanzi sama, section beda
    for a in a_du:
        if not a["hanzi"]: continue
        try_pass(b_by_hanzi, a, 0.7, "diff_context_hanzi", False, key=a["hanzi"])

    # Pass 5: text similarity (hanya TEXT/PARAGRAPH/META/NOTE/FORMULA/WARNING)
    b_texts = [b for b in b_du
               if b["unit_type"] in ("TEXT","PARAGRAPH","META","NOTE","FORMULA","WARNING")
               and b["id"] not in used]
    for a in a_du:
        if a["id"] in matches: continue
        if a["unit_type"] not in ("TEXT","PARAGRAPH","META","NOTE","FORMULA","WARNING"): continue
        best, bsim = None, 0.0
        for b in b_texts:
            if b["id"] in used: continue
            s = text_similar(a.get("raw_text",""), b.get("raw_text",""))
            if s > bsim: bsim = s; best = b
        if best and bsim >= 0.5:
            used.add(best["id"])
            matches[a["id"]] = {"b_id": best["id"], "similarity": bsim,
                                "category": "text_similar", "is_verified": False,
                                "is_ambiguous": False}
    return matches

# ================================================================
# DECISION ENGINE
# ================================================================
def decide_general(unit, match_info, matched_unit):
    """Return (decision, reason, manual). Semua jalur 3-tuple."""
    ut = unit["unit_type"]
    h = unit.get("hanzi", ""); c = unit.get("catatan", "")
    lc = analyze_liangci(h) if ut == "EXAMPLE" else {
        "strong": [], "soft": [], "correct": [], "creative": [], "context_dependent": []
    }
    has_error = any(m in c.lower() for m in STRONG_ERROR)
    is_special = any(sn in h for sn in SPECIAL_NOUNS)
    kreatif_hit = any(m in c.lower() for m in KREATIF_HINT)

    if match_info is None:
        if ut == "EXAMPLE":
            if has_error and lc["strong"]:
                return (D_LK, "label kesalahan di catatan + 量词 tidak lazim", False)
            if kreatif_hit or is_special or lc["creative"]:
                return (D_KH, "kreatif/slang/kiasan", False)
            if lc["strong"]:
                return (D_PF, "dugaan 量词 salah tanpa label kesalahan eksplisit", False)
            # context_dependent / soft / correct → tidak salah secara otomatis
            return ((D_KA if unit["source"] == "A" else D_KB),
                    "hanya di versi %s; tidak ada masalah linguistik otomatis"
                    % unit["source"], False)
        return ((D_KA if unit["source"] == "A" else D_KB),
                "hanya di versi %s" % unit["source"], False)

    if match_info.get("is_ambiguous"):
        return (D_TM, "matching ambigu: %d kandidat" % len(match_info.get("candidates", [])), True)
    if match_info.get("b_id") is None:
        return (D_TM, "matching tidak lengkap", True)

    cat = match_info["category"]
    sim = match_info["similarity"]

    if cat == "exact_hash":
        return (D_KK, "identik (hash sama)", False)

    if cat == "exact_fields":
        return (D_KK, "field identik (hanzi+pinyin+arti+catatan)", False)

    if cat == "same_context_hanzi" and matched_unit:
        if unit.get("pinyin") and matched_unit.get("pinyin") and unit["pinyin"] != matched_unit["pinyin"]:
            return (D_TM, "pinyin berbeda untuk hanzi sama", True)
        if unit.get("arti") and matched_unit.get("arti") and unit["arti"] != matched_unit["arti"]:
            cls, note = classify_translation(unit["arti"], matched_unit["arti"])
            if cls == "VARIASI_REDAKSI":
                return (D_KK, "variasi redaksi (makna sama)", False)
            return (D_TM, "%s: %s" % (cls, note), True)
        if unit.get("catatan") != matched_unit.get("catatan"):
            return (D_GK, "catatan berbeda; bisa digabung", False)
        return (D_KK, "identik pada semua field", False)

    if cat == "diff_context_hanzi":
        return (D_KK, "hanzi sama tetapi konteks section berbeda; pertahankan kedua konteks", False)

    if cat == "text_similar" and matched_unit:
        la = len(unit.get("raw_text", "")); lb = len(matched_unit.get("raw_text", ""))
        if lb > la * 1.3: return (D_KB, "B lebih lengkap", False)
        if la > lb * 1.3: return (D_KA, "A lebih lengkap", False)
        if sim >= 0.85: return (D_KK, "konten sebanding", False)
        return (D_TM, "kemiripan sedang; perlu tinjauan", True)

    return (D_TM, "perlu penilaian manual", True)

def _safe_decide(unit, match_info, matched_unit):
    try:
        return decide_general(unit, match_info, matched_unit)
    except Exception as e:
        return (D_TM, "decide_general error: %s" % e, True)

# ================================================================
# OVERRIDE VERIFICATION
# ================================================================
def verify_and_apply_override(override_id, spec, units_a, units_b,
                               decisions, mapping_issues, overrides_stats):
    """Strict: cocokkan ID + hanzi + unit_type + source."""
    expected_source = spec.get("expected_source", "A" if override_id.startswith("A") else "B")
    expected_hanzi = spec.get("expected_hanzi", "")
    expected_type = spec.get("expected_unit_type", "EXAMPLE")

    pool = units_a if expected_source == "A" else units_b
    unit = None
    matched_by = None
    for u in pool:
        if u["id"] == override_id:
            unit = u; matched_by = "direct_id"; break

    if unit is None:
        # Fallback: cari via hanzi + type yang cocok
        candidates = [u for u in pool
                      if u["unit_type"] == expected_type and u["hanzi"] == expected_hanzi]
        if len(candidates) == 1:
            unit = candidates[0]
            matched_by = "unique_hanzi_fallback"
            mapping_issues.append({
                "override_id": override_id, "issue": "id_not_found_resolved_by_unique_hanzi",
                "resolved_to": unit["id"], "severity": "warning",
                "action": "APPLIED_WITH_WARNING"
            })
        elif len(candidates) > 1:
            mapping_issues.append({
                "override_id": override_id, "issue": "ambiguous_hanzi_match",
                "candidate_ids": [c["id"] for c in candidates], "severity": "error",
                "action": "SKIP_OVERRIDE"
            })
            overrides_stats["skipped"] += 1
            return False
        else:
            mapping_issues.append({
                "override_id": override_id, "issue": "not_found_in_inventory",
                "expected_hanzi": expected_hanzi, "expected_source": expected_source,
                "severity": "error", "action": "SKIP_OVERRIDE"
            })
            overrides_stats["skipped"] += 1
            return False

    # Verify attributes
    if unit["hanzi"] != expected_hanzi:
        mapping_issues.append({
            "override_id": override_id, "issue": "hanzi_mismatch",
            "expected": expected_hanzi, "actual": unit["hanzi"],
            "severity": "error", "action": "SKIP_OVERRIDE"
        })
        overrides_stats["skipped"] += 1
        return False
    if unit["unit_type"] != expected_type:
        mapping_issues.append({
            "override_id": override_id, "issue": "unit_type_mismatch",
            "expected": expected_type, "actual": unit["unit_type"],
            "severity": "error", "action": "SKIP_OVERRIDE"
        })
        overrides_stats["skipped"] += 1
        return False
    if unit["source"] != expected_source:
        mapping_issues.append({
            "override_id": override_id, "issue": "source_mismatch",
            "expected": expected_source, "actual": unit["source"],
            "severity": "error", "action": "SKIP_OVERRIDE"
        })
        overrides_stats["skipped"] += 1
        return False

    # Apply
    decisions[unit["id"]] = {
        "id": unit["id"], "source": unit["source"], "path": unit["path"],
        "section_idx": unit["section_idx"], "section_title": unit["section_title"],
        "unit_type": unit["unit_type"],
        "hanzi": unit.get("hanzi", ""), "pinyin": unit.get("pinyin", ""),
        "arti": unit.get("arti", ""), "catatan": unit.get("catatan", ""),
        "decision": spec["decision"], "reason": spec["reason"],
        "confidence": spec["confidence"],
        "risk_if_wrong": "Konteks bisa berbeda dari asumsi; verifikasi manual disarankan",
        "next_action": spec["action"], "manual_check_required": spec["decision"] == D_TM,
        "override": True, "override_category": spec.get("category", "C"),
        "matched_by": matched_by,
        "matched_b_id": None, "matched_a_id": None,
    }
    overrides_stats["applied"] += 1
    overrides_stats["by_category"][spec.get("category", "C")] = \
        overrides_stats["by_category"].get(spec.get("category", "C"), 0) + 1
    return True

# ================================================================
# TOPIK
# ================================================================
def classify_section_topic(title):
    tl = title.lower()
    for key, kws in CANONICAL_TOPICS:
        for kw in kws:
            if kw in tl: return key, "sedang"
    return "unmapped", "rendah"

def audit_section_map(data_a, data_b):
    secs_a, _ = find_sections_root(data_a); secs_b, _ = find_sections_root(data_b)
    titles_a = [get_title(s) for s in secs_a]; titles_b = [get_title(s) for s in secs_b]
    matched_a, matched_b = set(), set(); pairs = []
    for ia, ta in enumerate(titles_a, 1):
        best_ib, best_sim = None, 0.0
        for ib, tb in enumerate(titles_b, 1):
            if ib in matched_b: continue
            sim = text_similar(ta, tb)
            if sim > best_sim: best_sim = sim; best_ib = ib
        if best_ib and best_sim >= 0.6:
            matched_a.add(ia); matched_b.add(best_ib)
            ta_topic, _ = classify_section_topic(ta)
            tb_topic, _ = classify_section_topic(titles_b[best_ib - 1])
            pairs.append({"a_idx": ia, "a_title": ta, "a_topic": ta_topic,
                          "b_idx": best_ib, "b_title": titles_b[best_ib - 1],
                          "b_topic": tb_topic, "similarity": best_sim})
    only_a = [{"a_idx": i, "a_title": t, "topic": classify_section_topic(t)[0]}
              for i, t in enumerate(titles_a, 1) if i not in matched_a]
    only_b = [{"b_idx": i, "b_title": t, "topic": classify_section_topic(t)[0]}
              for i, t in enumerate(titles_b, 1) if i not in matched_b]
    by_topic = defaultdict(lambda: {"A": [], "B": []})
    for i, t in enumerate(titles_a, 1):
        by_topic[classify_section_topic(t)[0]]["A"].append({"idx": i, "title": t})
    for i, t in enumerate(titles_b, 1):
        by_topic[classify_section_topic(t)[0]]["B"].append({"idx": i, "title": t})
    return {"matched_pairs": pairs, "only_a": only_a, "only_b": only_b,
            "by_topic": dict(by_topic),
            "total_a": len(titles_a), "total_b": len(titles_b)}

# ================================================================
# JSON WRITE + VERIFY
# ================================================================
def write_json_verified(path, doc):
    try:
        with path.open("w", encoding="utf-8") as f:
            json.dump(doc, f, ensure_ascii=False, indent=2)
    except Exception as e:
        return False, "write_failed: %s" % e
    try:
        with path.open("r", encoding="utf-8") as f:
            loaded = json.load(f)
        if loaded != doc:
            return False, "read_back_mismatch"
        return True, "ok"
    except Exception as e:
        return False, "read_back_failed: %s" % e

# ================================================================
# RUN AUDIT
# ================================================================
def run_audit(r, json_out_path):
    start_ts = datetime.now().isoformat()
    r.both(SEP); r.both("AUDIT RANCANGAN FINAL PILAR 3")
    r.both("Waktu: %s" % start_ts); r.both(SEP)
    r.both("Sumber A : %s" % FILE_A)
    r.both("Sumber B : %s" % FILE_B)
    r.both("Laporan  : %s" % r.path)
    r.both("JSON out : %s" % json_out_path); r.both("")

    for p, l in ((FILE_A, "A"), (FILE_B, "B")):
        if not p.is_file():
            r.both("[GAGAL] File %s tidak ditemukan: %s" % (l, p))
            return 1

    r.progress("Membaca laporan audit sebelumnya...")
    ref_data = read_prior_reports(BASE_DIR)

    r.progress("SHA256 sebelum audit...")
    sha_a_before = sha256_file(FILE_A); sha_b_before = sha256_file(FILE_B)
    size_a = FILE_A.stat().st_size; size_b = FILE_B.stat().st_size

    hash_a_ok = (sha_a_before == EXPECTED_SHA_A)
    hash_b_ok = (sha_b_before == EXPECTED_SHA_B)
    hash_ok = hash_a_ok and hash_b_ok

    if not hash_ok:
        print("\n" + "!" * 78)
        print("PERINGATAN BESAR: SHA256 tidak cocok dengan acuan!")
        print("  A: expected %s, actual %s" % (EXPECTED_SHA_A[:16], sha_a_before[:16]))
        print("  B: expected %s, actual %s" % (EXPECTED_SHA_B[:16], sha_b_before[:16]))
        print("  Override yang bergantung ID lama AKAN DI-DISABLE.")
        print("!" * 78 + "\n")

    r.progress("Membaca JSON A...")
    data_a, err = load_json(FILE_A)
    if err: r.both("[GAGAL] A: %s" % err); return 1
    r.progress("Membaca JSON B...")
    data_b, err = load_json(FILE_B)
    if err: r.both("[GAGAL] B: %s" % err); return 1

    r.progress("Membangun inventaris A...")
    units_a, unclass_a = build_inventory(data_a, "A")
    r.progress("Membangun inventaris B...")
    units_b, unclass_b = build_inventory(data_b, "B")

    du_a = [u for u in units_a if u["unit_type"] != "TABLE_ROW"]
    du_b = [u for u in units_b if u["unit_type"] != "TABLE_ROW"]

    r.progress("Matching A↔B...")
    matches = match_units(units_a, units_b)

    b_by_id = {b["id"]: b for b in units_b}
    a_by_id = {a["id"]: a for a in units_a}
    matched_b_ids = set(m["b_id"] for m in matches.values() if m.get("b_id"))

    decisions = {}
    mapping_issues = []
    overrides_stats = {"applied": 0, "skipped": 0, "by_category": {}}

    # Apply overrides (jika hash ok)
    if hash_ok:
        r.progress("Menerapkan override (hash OK)...")
        for oid, spec in OVERRIDE_SPECS.items():
            verify_and_apply_override(oid, spec, units_a, units_b, decisions,
                                      mapping_issues, overrides_stats)

        # C.3 nuance pairs
        for pair in NUANCE_PAIRS:
            ua, _ = None, None
            for u in units_a:
                if u["id"] == pair["a_id"]: ua = u; break
            ub = None
            for u in units_b:
                if u["id"] == pair["b_id"]: ub = u; break
            if ua is None or ub is None or ua["hanzi"] != pair["hanzi"] or ub["hanzi"] != pair["hanzi"]:
                mapping_issues.append({
                    "override_id": "%s/%s" % (pair["a_id"], pair["b_id"]),
                    "issue": "nuance_pair_not_resolved", "severity": "error",
                    "action": "SKIP_OVERRIDE"
                })
                overrides_stats["skipped"] += 1
                continue
            reason = ("Pasangan nuansa %s: A dan B sama-sama benar; A mungkin lebih luas "
                      "cakupannya, B lebih ringkas. Pertahankan keduanya atau pilih satu "
                      "setelah review manual." % pair["hanzi"])
            for u in (ua, ub):
                decisions[u["id"]] = {
                    "id": u["id"], "source": u["source"], "path": u["path"],
                    "section_idx": u["section_idx"], "section_title": u["section_title"],
                    "unit_type": u["unit_type"], "hanzi": u["hanzi"],
                    "pinyin": u.get("pinyin",""), "arti": u.get("arti",""),
                    "catatan": u.get("catatan",""),
                    "decision": D_KK, "reason": reason, "confidence": "tinggi",
                    "risk_if_wrong": "Kehilangan nuansa salah satu terjemahan",
                    "next_action": "Review manual; pertahankan kedua konteks atau pilih yang lebih lengkap",
                    "manual_check_required": False, "override": True,
                    "override_category": "C3_nuance",
                    "matched_by": "override_C3",
                    "matched_b_id": ub["id"] if u is ua else None,
                    "matched_a_id": ua["id"] if u is ub else None,
                }
            overrides_stats["by_category"]["C3_nuance"] = \
                overrides_stats["by_category"].get("C3_nuance", 0) + 1

        # C.4 same-content pairs
        for a_id, b_id, hanzi in SAME_CONTENT_PAIRS:
            ua = next((u for u in units_a if u["id"] == a_id), None)
            ub = next((u for u in units_b if u["id"] == b_id), None)
            if ua is None or ub is None or ua["hanzi"] != hanzi or ub["hanzi"] != hanzi:
                mapping_issues.append({
                    "override_id": "%s/%s" % (a_id, b_id),
                    "issue": "same_content_pair_not_resolved", "severity": "error",
                    "action": "SKIP_OVERRIDE"
                })
                overrides_stats["skipped"] += 1
                continue
            reason = ("Hanzi sama (%s) tetapi konteks section berbeda. Pertahankan kedua "
                      "konteks agar tidak kehilangan tujuan pengajaran." % hanzi)
            for u in (ua, ub):
                decisions[u["id"]] = {
                    "id": u["id"], "source": u["source"], "path": u["path"],
                    "section_idx": u["section_idx"], "section_title": u["section_title"],
                    "unit_type": u["unit_type"], "hanzi": u["hanzi"],
                    "pinyin": u.get("pinyin",""), "arti": u.get("arti",""),
                    "catatan": u.get("catatan",""),
                    "decision": D_KK, "reason": reason, "confidence": "tinggi",
                    "risk_if_wrong": "Duplikasi bila digabung sembarangan",
                    "next_action": "Pertahankan kedua konteks; satu bisa jadi contoh utama, "
                                   "satunya variasi",
                    "manual_check_required": False, "override": True,
                    "override_category": "C4_same_content",
                    "matched_by": "override_C4",
                    "matched_b_id": ub["id"] if u is ua else None,
                    "matched_a_id": ua["id"] if u is ub else None,
                }
            overrides_stats["by_category"]["C4_same_content"] = \
                overrides_stats["by_category"].get("C4_same_content", 0) + 1
    else:
        r.progress("Hash tidak cocok → override di-SKIP total")
        for oid in OVERRIDE_SPECS:
            mapping_issues.append({
                "override_id": oid,
                "issue": "overrides_disabled_due_to_hash_mismatch",
                "severity": "error",
                "action": "SKIP_OVERRIDE"
            })
        for pair in NUANCE_PAIRS:
            mapping_issues.append({
                "override_id": "%s/%s" % (pair["a_id"], pair["b_id"]),
                "issue": "overrides_disabled_due_to_hash_mismatch",
                "severity": "error", "action": "SKIP_OVERRIDE"
            })
        for a_id, b_id, _ in SAME_CONTENT_PAIRS:
            mapping_issues.append({
                "override_id": "%s/%s" % (a_id, b_id),
                "issue": "overrides_disabled_due_to_hash_mismatch",
                "severity": "error", "action": "SKIP_OVERRIDE"
            })

    # General decisions
    r.progress("Keputusan umum untuk unit lainnya...")
    for a in du_a:
        if a["id"] in decisions: continue
        m = matches.get(a["id"]); mb = b_by_id.get(m["b_id"]) if m and m.get("b_id") else None
        dec, reason, manual = _safe_decide(a, m, mb)
        conf = ("tinggi" if dec == D_KK and m and m.get("is_verified")
                else "rendah" if dec == D_TM else "sedang")
        risk = {D_KA: "Kehilangan konteks B bila ada",
                D_KB: "Kehilangan konteks A bila ada",
                D_KK: "Potensi duplikasi bila digabung",
                D_GK: "Kehilangan nuansa jika digabung sembarangan",
                D_PF: "Kesalahan bentuk terbawa ke materi final",
                D_KH: "Kategori kreatif tercampur materi standar",
                D_LK: "Kesalahan tampak seperti aturan",
                D_TM: "Keputusan salah karena bukti tidak cukup"}.get(dec, "-")
        action = {D_KA: "Gunakan versi A",
                  D_KB: "Gunakan versi B",
                  D_KK: "Pertahankan kedua konteks; pilih satu yang lebih lengkap bila ruang terbatas",
                  D_GK: "Gabungkan isi A dan B secara manual",
                  D_PF: "Perbaiki bentuk/量词 sebelum digunakan",
                  D_KH: "Pindahkan ke subbagian khusus",
                  D_LK: "Pindahkan ke latihan kesalahan dengan label eksplisit",
                  D_TM: "Verifikasi manual oleh ahli bahasa Mandarin"}.get(dec, "-")
        decisions[a["id"]] = {
            "id": a["id"], "source": "A", "path": a["path"],
            "section_idx": a["section_idx"], "section_title": a["section_title"],
            "unit_type": a["unit_type"], "hanzi": a.get("hanzi",""),
            "pinyin": a.get("pinyin",""), "arti": a.get("arti",""),
            "catatan": a.get("catatan",""),
            "decision": dec, "reason": reason, "confidence": conf,
            "risk_if_wrong": risk, "next_action": action,
            "manual_check_required": manual, "override": False,
            "override_category": None, "matched_by": None,
            "matched_b_id": m["b_id"] if m and m.get("b_id") else None,
            "matched_a_id": None,
            "matching_category": m.get("category") if m else None,
            "matching_ambiguous": m.get("is_ambiguous") if m else False,
        }

    # B-side: unmatched only
    for b in du_b:
        if b["id"] in decisions: continue
        if b["id"] in matched_b_ids: continue  # diwakili decision A
        dec, reason, manual = _safe_decide(b, None, None)
        decisions[b["id"]] = {
            "id": b["id"], "source": "B", "path": b["path"],
            "section_idx": b["section_idx"], "section_title": b["section_title"],
            "unit_type": b["unit_type"], "hanzi": b.get("hanzi",""),
            "pinyin": b.get("pinyin",""), "arti": b.get("arti",""),
            "catatan": b.get("catatan",""),
            "decision": dec, "reason": reason,
            "confidence": "rendah" if dec == D_TM else "sedang",
            "risk_if_wrong": "Keputusan salah karena bukti tidak cukup" if dec == D_TM
                              else "Kehilangan konteks unik",
            "next_action": "Verifikasi manual" if dec == D_TM else "Gunakan versi B",
            "manual_check_required": manual, "override": False,
            "override_category": None, "matched_by": None,
            "matched_b_id": None, "matched_a_id": None,
            "matching_category": None, "matching_ambiguous": False,
        }

    # Table structure (full rows)
    r.progress("Menyusun struktur tabel...")
    table_structure = {"tables_a": [], "tables_b": []}
    for src, units, key in (("A", units_a, "tables_a"), ("B", units_b, "tables_b")):
        for t in units:
            if t["unit_type"] == "TABLE":
                table_structure[key].append({
                    "table_id": t["id"],
                    "table_path": t["path"],
                    "section_idx": t["section_idx"],
                    "section_title": t["section_title"],
                    "header": t["meta"].get("header", []),
                    "rows": t["meta"].get("rows", []),
                    "row_count": t["meta"].get("row_count", 0),
                    "rows_key_used": t["meta"].get("rows_key_used"),
                })

    # Topic map
    r.progress("Membuat peta topik...")
    topic_map = audit_section_map(data_a, data_b)

    # Manual list
    manual_list = [d for d in decisions.values() if d["manual_check_required"]]

    # SHA after
    r.progress("SHA256 sesudah audit...")
    sha_a_after = sha256_file(FILE_A); sha_b_after = sha256_file(FILE_B)
    integrity_ok = (sha_a_before == sha_a_after) and (sha_b_before == sha_b_after)

    # ============ REKONSILIASI ============
    r.progress("Rekonsiliasi...")
    du_a_ids = set(u["id"] for u in du_a)
    du_b_unmatched_ids = set(u["id"] for u in du_b) - matched_b_ids
    all_needed = du_a_ids | du_b_unmatched_ids
    all_decision_ids = set(decisions.keys())
    missing = all_needed - all_decision_ids
    extra = all_decision_ids - all_needed
    reconciliation = {
        "total_units_a": len(units_a),
        "total_units_b": len(units_b),
        "decision_units_a": len(du_a),
        "decision_units_b": len(du_b),
        "matched_b_ids": len(matched_b_ids),
        "du_b_unmatched": len(du_b_unmatched_ids),
        "expected_decision_count": len(all_needed),
        "actual_decision_count": len(all_decision_ids),
        "missing_decisions": sorted(list(missing)),
        "extra_decisions": sorted(list(extra)),
        "reconciled_ok": len(missing) == 0 and len(extra) == 0,
    }

    # ============ TULIS TXT ============
    r.section(1, "IDENTITAS SUMBER & SHA256")
    r.both("Sumber A : %s" % FILE_A)
    r.both("  ukuran       : %d byte" % size_a)
    r.both("  SHA256 awal  : %s" % sha_a_before)
    r.both("  SHA256 akhir : %s" % sha_a_after)
    r.both("  acuan        : %s (%s)" % (EXPECTED_SHA_A, "COCOK" if hash_a_ok else "BERBEDA"))
    r.both("  status       : %s" % ("UTUH" if sha_a_before == sha_a_after else "BERUBAH!"))
    r.both("")
    r.both("Sumber B : %s" % FILE_B)
    r.both("  ukuran       : %d byte" % size_b)
    r.both("  SHA256 awal  : %s" % sha_b_before)
    r.both("  SHA256 akhir : %s" % sha_b_after)
    r.both("  acuan        : %s (%s)" % (EXPECTED_SHA_B, "COCOK" if hash_b_ok else "BERBEDA"))
    r.both("  status       : %s" % ("UTUH" if sha_b_before == sha_b_after else "BERUBAH!"))
    r.both("")
    if not hash_ok:
        r.both("!! PERINGATAN: hash tidak cocok acuan — override di-DISABLE !!")
    if integrity_ok:
        r.both("[KONFIRMASI] Sumber A dan B TIDAK berubah selama audit.")
    else:
        r.both("[PERINGATAN] SHA256 berubah selama audit!")

    r.section(2, "LAPORAN AUDIT SEBELUMNYA (REFERENSI)")
    for name, info in ref_data.items():
        if info.get("exists"):
            r.both("  %s : ADA (%s byte)" % (name, info.get("size_bytes", "?")))
            if info.get("preview"):
                r.both("      preview: %s" % info["preview"])
            if info.get("error"):
                r.both("      ERROR: %s" % info["error"])
        else:
            r.both("  %s : TIDAK ADA" % name)
    r.both("")
    r.both("CATATAN: JSON A dan B tetap sumber kebenaran utama.")

    r.section(3, "STATISTIK INVENTARIS (REVISI)")
    type_a = Counter(u["unit_type"] for u in units_a)
    type_b = Counter(u["unit_type"] for u in units_b)
    r.both("Total unit A       : %d" % len(units_a))
    r.both("Total unit B       : %d" % len(units_b))
    r.both("Decision units A   : %d (tanpa TABLE_ROW)" % len(du_a))
    r.both("Decision units B   : %d" % len(du_b))
    r.both("")
    r.both("Tipe unit A:")
    for t, n in type_a.most_common():
        r.both("  %-14s : %d" % (t, n))
    r.both("")
    r.both("Tipe unit B:")
    for t, n in type_b.most_common():
        r.both("  %-14s : %d" % (t, n))
    r.both("")
    r.both("Unclassified nodes A: %d | B: %d" % (len(unclass_a), len(unclass_b)))
    for u in unclass_a[:10]: r.file("  A: %s" % u)
    for u in unclass_b[:10]: r.file("  B: %s" % u)

    r.section(4, "MATCHING KANDIDAT A↔B")
    r.both("Total kandidat pairs: %d" % len(matches))
    verified_cnt = sum(1 for m in matches.values() if m.get("is_verified"))
    ambiguous_cnt = sum(1 for m in matches.values() if m.get("is_ambiguous"))
    r.both("  Verified (hash/field/same-context) : %d" % verified_cnt)
    r.both("  Ambiguous (perlu review)           : %d" % ambiguous_cnt)
    r.both("  Kandidat lain (diff-context/text)  : %d" % (len(matches) - verified_cnt - ambiguous_cnt))
    r.both("")
    r.both("Kategori matching:")
    for cat, n in Counter(m["category"] for m in matches.values()).most_common():
        r.both("  %-22s : %d" % (cat, n))

    r.section(5, "RINGKASAN KEPUTUSAN")
    dec_counter = Counter(d["decision"] for d in decisions.values())
    r.both("Total decision records: %d" % len(decisions))
    r.both("")
    for d in ALL_DECISIONS:
        r.both("  %-30s : %d" % (d, dec_counter.get(d, 0)))
    r.both("")
    r.both("Override stats:")
    r.both("  applied : %d" % overrides_stats["applied"])
    r.both("  skipped : %d" % overrides_stats["skipped"])
    for cat, n in overrides_stats["by_category"].items():
        r.both("  %s: %d" % (cat, n))

    r.section(6, "MAPPING ISSUES")
    r.both("Total issue: %d" % len(mapping_issues))
    for issue in mapping_issues:
        r.both("  [%s] override_id=%s severity=%s action=%s"
               % (issue.get("issue"), issue.get("override_id"),
                  issue.get("severity"), issue.get("action")))
        for k in ("expected_hanzi", "actual", "expected", "resolved_to", "candidate_ids"):
            if k in issue: r.both("      %s: %s" % (k, issue[k]))

    r.section(7, "STRUKTUR TABEL (LENGKAP)")
    r.both("Kebijakan: tabel utuh sebagai unit keputusan.")
    r.both("Header dan rows tersimpan LENGKAP di JSON output.")
    r.both("")
    r.both("Tabel A: %d" % len(table_structure["tables_a"]))
    for t in table_structure["tables_a"]:
        r.both("  [%s] section %d '%s' — %d baris (key: %s)"
               % (t["table_id"], t["section_idx"], trunc(t["section_title"], 40),
                  t["row_count"], t["rows_key_used"]))
    r.both("Tabel B: %d" % len(table_structure["tables_b"]))
    for t in table_structure["tables_b"]:
        r.both("  [%s] section %d '%s' — %d baris (key: %s)"
               % (t["table_id"], t["section_idx"], trunc(t["section_title"], 40),
                  t["row_count"], t["rows_key_used"]))

    r.section(8, "PETA TOPIK SECTION")
    r.both("Section A: %d | B: %d" % (topic_map["total_a"], topic_map["total_b"]))
    r.both("Pasangan cocok: %d" % len(topic_map["matched_pairs"]))
    for p in topic_map["matched_pairs"]:
        r.both("  A[%d] '%s' (%s) ↔ B[%d] '%s' (%s) sim=%.2f"
               % (p["a_idx"], trunc(p["a_title"], 40), p["a_topic"],
                  p["b_idx"], trunc(p["b_title"], 40), p["b_topic"], p["similarity"]))
    r.both("")
    r.both("Section hanya di A: %d" % len(topic_map["only_a"]))
    for x in topic_map["only_a"]:
        r.both("  A[%d] '%s' → %s" % (x["a_idx"], trunc(x["a_title"], 50), x["topic"]))
    r.both("Section hanya di B: %d" % len(topic_map["only_b"]))
    for x in topic_map["only_b"]:
        r.both("  B[%d] '%s' → %s" % (x["b_idx"], trunc(x["b_title"], 50), x["topic"]))

    r.section(9, "OVERRIDE DETAIL (C.1–C.4)")
    by_cat = defaultdict(list)
    for d in decisions.values():
        if d["override"]: by_cat[d["override_category"]].append(d)
    for cat in sorted(by_cat.keys()):
        r.sub(cat)
        for d in by_cat[cat]:
            r.both("  [%s] → %s (%s)" % (d["id"], d["decision"], d["confidence"]))
            r.both("       hanzi   : %s" % d["hanzi"])
            r.both("       path    : %s" % d["path"])
            r.both("       matched : %s" % (d.get("matched_by") or "-"))
            r.both("       alasan  : %s" % d["reason"])

    r.section(10, "DAFTAR PEMERIKSAAN MANUAL")
    r.both("Total: %d" % len(manual_list))
    for d in manual_list[:80]:
        r.both("  [%s] %s — %s"
               % (d["id"], d["decision"], trunc(d["reason"], 100)))
    if len(manual_list) > 80:
        r.both("  ... (%d lagi; lihat JSON)" % (len(manual_list) - 80))

    r.section(11, "REKONSILIASI UNIT")
    for k, v in reconciliation.items():
        if isinstance(v, list) and len(v) > 10:
            r.both("  %s : %d items" % (k, len(v)))
            for item in v[:5]: r.both("    - %s" % item)
            r.both("    ... (lebih lengkap di JSON)")
        else:
            r.both("  %s : %s" % (k, v))
    r.both("")
    if reconciliation["reconciled_ok"]:
        r.both("[OK] Setiap decision unit memiliki tepat satu keputusan.")
    else:
        r.both("[WARN] Ada gap. Lihat missing_decisions/extra_decisions di atas.")

    r.section(12, "KESIMPULAN & BATASAN")
    r.both("Keputusan otomatis bersifat HEURISTIK.")
    r.both("Override C.1–C.4 hanya diterapkan jika ID+hanzi+type+source cocok.")
    r.both("Jika hash sumber berbeda dari acuan, override di-DISABLE total.")
    r.both("")
    r.both("Yang dapat dipastikan:")
    r.both("  - Inventaris lengkap dengan full content (raw_text utuh)")
    r.both("  - Mapping ID terverifikasi")
    r.both("  - Hash sumber sebelum/sesudah")
    r.both("")
    r.both("Yang TIDAK dapat dipastikan otomatis:")
    r.both("  - Ketepatan linguistik akhir (butuh ahli)")
    r.both("  - Kesesuaian arti dengan Hanzi")
    r.both("")
    r.both("Item TINJAU_MANUAL wajib diverifikasi sebelum pilar_3_best.json dibuat.")

    # ============ JSON DOCUMENT ============
    r.progress("Menyusun JSON document...")
    json_doc = {
        "audit_metadata": {
            "generated_at": start_ts,
            "script": "audit_rancangan_final_pilar3.py (REVISI)",
            "purpose": "Decision document — BUKAN pilar_3_best.json",
            "read_only_confirmation": "Sumber A dan B tidak diubah",
            "integrity_ok": integrity_ok,
            "hashes_match_expected": hash_ok,
            "overrides_applied": hash_ok,
        },
        "source_files": {
            "A": {"path": str(FILE_A), "sha256_before": sha_a_before,
                  "sha256_after": sha_a_after, "size_bytes": size_a,
                  "hash_matches_expected": hash_a_ok},
            "B": {"path": str(FILE_B), "sha256_before": sha_b_before,
                  "sha256_after": sha_b_after, "size_bytes": size_b,
                  "hash_matches_expected": hash_b_ok},
        },
        "reference_reports": ref_data,
        "inventory": {
            "total_units_a": len(units_a), "total_units_b": len(units_b),
            "decision_units_a": len(du_a), "decision_units_b": len(du_b),
            "units_by_type_a": dict(type_a), "units_by_type_b": dict(type_b),
            "units_a": units_a,  # FULL
            "units_b": units_b,  # FULL
        },
        "unclassified_nodes": {"A": unclass_a, "B": unclass_b},
        "matching_candidates": {
            "total": len(matches),
            "records": [
                {"a_id": a_id, "b_id": m.get("b_id"),
                 "category": m["category"], "similarity": m["similarity"],
                 "is_verified": m.get("is_verified", False),
                 "is_ambiguous": m.get("is_ambiguous", False),
                 "candidates": m.get("candidates", [])}
                for a_id, m in matches.items()
            ],
        },
        "decisions": {
            "distribution": dict(dec_counter),
            "records": list(decisions.values()),
        },
        "override_verification": {
            "applied_count": overrides_stats["applied"],
            "skipped_count": overrides_stats["skipped"],
            "by_category": overrides_stats["by_category"],
            "mapping_issues": mapping_issues,
        },
        "table_structure": table_structure,
        "topic_map": topic_map,
        "manual_review_list": [
            {"id": d["id"], "decision": d["decision"], "reason": d["reason"]}
            for d in manual_list
        ],
        "reconciliation": reconciliation,
    }

    # Write JSON + verify
    r.progress("Menulis JSON dan verifikasi read-back...")
    json_ok, json_msg = write_json_verified(json_out_path, json_doc)
    if json_ok:
        r.both("")
        r.both("[OK] JSON ditulis dan diverifikasi read-back: %s" % json_out_path)
    else:
        r.both("")
        r.both("[GAGAL] JSON write/verify: %s" % json_msg)

    # CMD summary
    print()
    print("=" * 56)
    print("AUDIT RANCANGAN FINAL PILAR 3")
    print("=" * 56)
    print()
    print("STATUS PEMBACAAN:")
    print("- File A: %s | SHA256 %s" % ("OK" if hash_a_ok else "HASH MISMATCH", sha_a_before[:16]))
    print("- File B: %s | SHA256 %s" % ("OK" if hash_b_ok else "HASH MISMATCH", sha_b_before[:16]))
    print()
    print("INVENTARIS:")
    print("- Unit A total       : %d" % len(units_a))
    print("- Unit B total       : %d" % len(units_b))
    print("- Decision units A   : %d" % len(du_a))
    print("- Decision units B   : %d" % len(du_b))
    print("- Matched pairs      : %d" % len(matches))
    print()
    print("KEPUTUSAN:")
    for d in ALL_DECISIONS:
        print("- %-30s : %d" % (d, dec_counter.get(d, 0)))
    print()
    print("OVERRIDE:")
    print("- Applied : %d" % overrides_stats["applied"])
    print("- Skipped : %d" % overrides_stats["skipped"])
    for cat, n in overrides_stats["by_category"].items():
        print("  %s: %d" % (cat, n))
    print()
    print("PEMERIKSAAN MANUAL: %d item" % len(manual_list))
    print()
    print("TABEL:")
    print("- Tabel A: %d | Tabel B: %d"
          % (len(table_structure["tables_a"]), len(table_structure["tables_b"])))
    print()
    print("REKONSILIASI:")
    print("- Expected decisions : %d" % reconciliation["expected_decision_count"])
    print("- Actual decisions   : %d" % reconciliation["actual_decision_count"])
    print("- Missing / Extra    : %d / %d"
          % (len(reconciliation["missing_decisions"]),
             len(reconciliation["extra_decisions"])))
    print("- Status             : %s"
          % ("OK" if reconciliation["reconciled_ok"] else "ADA GAP"))
    print()
    print("KEAMANAN:")
    print("- SHA256 A: %s → %s" % (sha_a_before[:16]+"...", sha_a_after[:16]+"..."))
    print("- SHA256 B: %s → %s" % (sha_b_before[:16]+"...", sha_b_after[:16]+"..."))
    print("- Integritas sumber : %s" % ("UTUH" if integrity_ok else "BERUBAH!"))
    print()
    print("LAPORAN:")
    print("- TXT  : %s" % r.path)
    print("- JSON : %s%s" % (json_out_path, "" if json_ok else " (GAGAL!)"))
    print()
    overall_status = "SELESAI" if (integrity_ok and json_ok) else "GAGAL/PARIAL"
    print("STATUS: %s" % overall_status)
    print("=" * 56)
    return 0 if (integrity_ok and json_ok) else 3

# ================================================================
# MAIN
# ================================================================
def main():
    if hasattr(sys.stdout, "reconfigure"):
        try: sys.stdout.reconfigure(encoding="utf-8", errors="replace")
        except Exception: pass

    txt_path, json_path = make_timestamped_paths()
    reporter = None
    try:
        reporter = Reporter(txt_path)
    except Exception as e:
        print("[GAGAL] Tidak dapat membuat laporan TXT: %s" % e)
        return 2

    try:
        return run_audit(reporter, json_path)
    except Exception as e:
        tb = traceback.format_exc()
        try:
            reporter.both("")
            reporter.both(SEP)
            reporter.both("[ERROR TIDAK TERDUGA] %s" % e)
            reporter.both(SEP)
            reporter.both("Traceback lengkap:")
            for line in tb.splitlines():
                reporter.both("  " + line)
            reporter.both("")
            reporter.both("Sumber A dan B TIDAK diubah (READ-ONLY).")
        except Exception:
            pass
        print("\n[FATAL] %s" % e, file=sys.stderr)
        print(tb, file=sys.stderr)
        return 2
    finally:
        if reporter: reporter.close()

if __name__ == "__main__":
    sys.exit(main())