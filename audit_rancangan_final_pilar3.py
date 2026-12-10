#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
audit_rancangan_final_pilar3.py — REVISI FINAL (READ ONLY)

Perubahan dari versi sebelumnya:
  1. Inventaris: stats counter penuh (total_visited, classified, irrelevant,
     unclassified, depth_exceeded). Primitive/empty dicatat sebagai irrelevant,
     depth-exceeded sebagai unclassified.
  2. C.4 diperketat: identity + perbandingan content (pinyin/arti/catatan).
     Hanzi sama != konteks sama. linguistic_confidence menyesuaikan perbedaan.
  3. Topic map: sedang+rendah -> needs_review; topik beda -> conflict.
  4. run_final_validations: 15 checks (8 critical + 2 informational + 5 baru).
  5. Status akhir 4-level: teknis / inventaris / siap ditinjau / disetujui manusia.
  6. Output: suffix sama untuk TXT+JSON, tidak menimpa.

TIDAK membuat pilar_3_best.json. TIDAK merge. TIDAK Git/internet. READ-ONLY ke A/B.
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
MAX_CMD = 240
MAX_UNCLASSIFIED_KEPT = 100   # batas sample saja, bukan counter
MAX_DEPTH = 20

D_KA, D_KB, D_KK, D_GK = "PERTAHANKAN_A", "PERTAHANKAN_B", "PERTAHANKAN_KEDUANYA", "GABUNGKAN_KONTEN"
D_PF, D_KH, D_LK, D_TM = "PERBAIKI_SEBELUM_DIGUNAKAN", "KATEGORI_KHUSUS", "LATIHAN_KESALAHAN", "TINJAU_MANUAL"
ALL_DECISIONS = [D_KA, D_KB, D_KK, D_GK, D_PF, D_KH, D_LK, D_TM]

# ================================================================
# OVERRIDE C.1–C.4
# ================================================================
OVERRIDE_SPECS = {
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

NUANCE_PAIRS = [
    {"a_id": "A-0040", "b_id": "B-0024", "hanzi": "一个问题"},
    {"a_id": "A-0097", "b_id": "B-0077", "hanzi": "一件衣服"},
    {"a_id": "A-0124", "b_id": "B-0111", "hanzi": "一包糖"},
]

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
WRONG_LIANGCI = {
    ("个", "山"): "座", ("个", "树"): "棵", ("个", "飞机"): "架",
    ("个", "马"): "匹", ("个", "牛"): "头", ("个", "鱼"): "条",
    ("个", "河"): "条", ("个", "路"): "条", ("个", "笔"): "支",
    ("个", "花"): "朵", ("个", "伞"): "把", ("个", "刀"): "把",
    ("个", "椅子"): "把", ("个", "扇子"): "把", ("个", "书"): "本",
    ("个", "狗"): "只", ("个", "猫"): "只", ("个", "鞋"): "双",
    ("个", "帽子"): "顶", ("本", "纸"): "张",
}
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
    ("latihan", ["latihan", "rangkaian", "rangkuman", "rekap"]),
]

HANZI_RE = re.compile(r"[\u3400-\u4dbf\u4e00-\u9fff\uf900-\ufaff]")
HTML_RE = re.compile(r"<[^>]+>")
REVIEW_KEYWORDS_IN_ACTION = ("review", "verifikasi", "manual", "periksa", "tinjau", "bandingkan")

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
# OVERWRITE PREVENTION (suffix sama untuk TXT+JSON)
# ================================================================
def make_timestamped_paths():
    stamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    base = BASE_DIR / ("audit_rancangan_final_pilar3_%s" % stamp)
    n = 0
    while n < 1000:
        suffix = "" if n == 0 else "_%03d" % n
        txt = base.parent / (base.name + suffix + ".txt")
        js = base.parent / (base.name + suffix + ".json")
        if not txt.exists() and not js.exists():
            return txt, js
        n += 1
    raise RuntimeError("Tidak bisa menemukan nama file bebas (cek direktori %s)" % BASE_DIR)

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

# ================================================================
# PRIOR REPORTS
# ================================================================
FINDING_PATTERNS = [
    ("total_unit", re.compile(r"total\s+unit[^\d]{0,15}(\d+)", re.IGNORECASE)),
    ("matched", re.compile(r"matched[^\d]{0,20}(\d+)", re.IGNORECASE)),
    ("hash", re.compile(r"(sha256[^\n]{0,120})", re.IGNORECASE)),
    ("keputusan", re.compile(r"(keputusan[^\n]{0,120})", re.IGNORECASE)),
    ("perlu_manual", re.compile(r"(perlu\s+(pemeriksaan|tinjauan)\s+manual[^\n]{0,120})", re.IGNORECASE)),
]

def read_prior_reports(base_dir):
    results = {}
    names_to_check = list(REF_REPORTS)
    pattern = str(base_dir / REF_TIMESTAMPED_PATTERN)
    files = sorted(glob.glob(pattern))
    if files:
        names_to_check.append(Path(files[-1]).name)

    for name in names_to_check:
        path = base_dir / name
        if not path.is_file():
            results[name] = {"exists": False, "analyzed": False, "parse_status": "not_found"}
            continue
        try:
            text = path.read_text(encoding="utf-8", errors="replace")
        except Exception as e:
            results[name] = {"exists": True, "analyzed": False,
                             "parse_status": "read_error: %s" % e}
            continue
        findings = {}
        for fname, pat in FINDING_PATTERNS:
            hits = pat.findall(text)
            if hits:
                findings[fname] = [h if isinstance(h, str) else h[0] for h in hits[:5]]
        section_titles = re.findall(r"BAGIAN\s+\d+\s*[—-]\s*([^\n]+)", text)[:10]
        results[name] = {
            "exists": True, "analyzed": True,
            "size_bytes": len(text.encode("utf-8")),
            "preview": text.split("\n", 1)[0][:150] if text else "",
            "findings_extracted": findings,
            "section_titles_found": section_titles,
            "parse_status": "ok",
            "note": ("temuan diekstrak via regex; bukan pengganti pembacaan manual"
                     if findings else "tidak ada temuan yang bisa diekstrak via regex"),
        }
    return results

# ================================================================
# INVENTARIS (stats penuh)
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
    if not isinstance(node, dict): return None
    h = find_field(node, HANZI_KEYS); p = find_field(node, PINYIN_KEYS)
    a = find_field(node, ARTI_KEYS); c = find_field(node, CATATAN_KEYS)
    h = h.strip() if isinstance(h, str) else ""
    p = p.strip() if isinstance(p, str) else ""
    a = a.strip() if isinstance(a, str) else ""
    c = c.strip() if isinstance(c, str) else ""
    if h and (p or a): return {"hanzi": h, "pinyin": p, "arti": a, "catatan": c}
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
    header = None
    for hk in TABLE_HEADER_KEYS:
        if hk in node and isinstance(node[hk], list): header = node[hk]; break
    rows = None; rows_key_used = None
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
        "unit_type": unit_type, "raw_text": raw_text,
        "hanzi": hanzi, "pinyin": pinyin, "arti": arti, "catatan": catatan,
        "content_hash": content_hash(raw_text, hanzi, pinyin, arti, catatan),
        "meta": meta or {},
    }

def get_typed_kind(node):
    if not isinstance(node, dict): return None, None
    tipe = node.get("tipe", "")
    if not isinstance(tipe, str): return None, None
    tl = tipe.lower()
    text = None
    for k in ("teks", "text", "isi", "konten", "content"):
        v = node.get(k)
        if isinstance(v, str) and v.strip(): text = v.strip(); break
    if "peringatan" in tl or "warning" in tl: return "WARNING", text
    if "paragraf" in tl or "paragraph" in tl: return "PARAGRAPH", text
    if "rumus" in tl or "formula" in tl: return "FORMULA", text
    if "catatan" in tl or "note" in tl: return "NOTE", text
    if "ringkasan" in tl or "summary" in tl: return "SUMMARY", text
    return None, None

POINT_KEYS = ("daftar", "poin", "items", "list", "bullet")

def _new_stats():
    return {"total_visited": 0, "classified": 0, "irrelevant": 0,
            "unclassified": 0, "depth_exceeded": 0}

def _record_unclassified(stats, unclassified, path, reason, node_type=None):
    stats["unclassified"] += 1
    if len(unclassified) < MAX_UNCLASSIFIED_KEPT:
        entry = {"path": path_to_str(path), "reason": reason}
        if node_type: entry["node_type"] = node_type
        unclassified.append(entry)

def walk_section(node, path, section_idx, section_title, source, counter, units,
                 stats, unclassified, depth=0, parent_key=None):
    stats["total_visited"] += 1

    if depth > MAX_DEPTH:
        stats["depth_exceeded"] += 1
        _record_unclassified(stats, unclassified, path, "max_depth_reached",
                              type(node).__name__)
        return

    if isinstance(node, dict):
        if not node:
            stats["irrelevant"] += 1
            return
        ex = extract_example(node)
        if ex:
            counter[0] += 1
            raw = " | ".join(x for x in (ex["hanzi"], ex["pinyin"], ex["arti"], ex["catatan"]) if x)
            u = make_unit("EXAMPLE", path, section_idx, section_title, source,
                          counter[0], raw_text=raw, hanzi=ex["hanzi"],
                          pinyin=ex["pinyin"], arti=ex["arti"], catatan=ex["catatan"])
            known = set(HANZI_KEYS + PINYIN_KEYS + ARTI_KEYS + CATATAN_KEYS + ["tipe", "type", "jenis"])
            extra = [k for k in node.keys() if k not in known]
            if extra:
                u["meta"]["extra_keys"] = extra
                stats["total_visited"] += len(extra)
                stats["irrelevant"] += len(extra)
            units.append(u)
            stats["classified"] += 1
            return
        if is_table(node):
            counter[0] += 1
            tid = "%s-%04d" % (source, counter[0])
            header, rows, rk = get_table_data(node)
            units.append(make_unit("TABLE", path, section_idx, section_title, source,
                                   counter[0],
                                   raw_text=json.dumps(node, ensure_ascii=False),
                                   meta={"table_id": tid, "header": header,
                                         "rows": rows, "row_count": len(rows),
                                         "rows_key_used": rk}))
            stats["classified"] += 1
            return
        ttype, ttext = get_typed_kind(node)
        if ttype and ttext:
            counter[0] += 1
            u = make_unit(ttype, path, section_idx, section_title, source,
                          counter[0], raw_text=ttext)
            known = {"tipe", "type", "jenis", "teks", "text", "isi", "konten", "content"}
            extra = [k for k in node.keys() if k not in known]
            if extra:
                u["meta"]["extra_keys"] = extra
                stats["total_visited"] += len(extra)
                stats["irrelevant"] += len(extra)
            units.append(u)
            stats["classified"] += 1
            return
        for k, v in node.items():
            walk_section(v, path + (k,), section_idx, section_title, source,
                         counter, units, stats, unclassified, depth + 1, parent_key=k)
        return

    if isinstance(node, list):
        if not node:
            stats["irrelevant"] += 1
            return
        is_point_list = parent_key in POINT_KEYS
        for i, item in enumerate(node):
            if is_point_list and isinstance(item, str) and item.strip():
                counter[0] += 1
                units.append(make_unit("POINT", path + (i,), section_idx, section_title,
                                       source, counter[0], raw_text=item.strip()))
                stats["classified"] += 1
                stats["total_visited"] += 1
            else:
                walk_section(item, path + (i,), section_idx, section_title, source,
                             counter, units, stats, unclassified, depth + 1, parent_key=parent_key)
        return

    if isinstance(node, str):
        s = strip_html(node.strip())
        if not s or s == section_title:
            stats["irrelevant"] += 1
            return
        utype = "PARAGRAPH" if len(s) > 200 else "TEXT"
        counter[0] += 1
        units.append(make_unit(utype, path, section_idx, section_title, source,
                               counter[0], raw_text=s))
        stats["classified"] += 1
        return

    if isinstance(node, (int, float, bool)) or node is None:
        stats["irrelevant"] += 1
        return

    _record_unclassified(stats, unclassified, path, "unknown_type",
                          type(node).__name__)

def build_inventory(data, source):
    units = []; counter = [0]; unclassified = []; stats = _new_stats()

    if isinstance(data, dict):
        for k in ("judul", "title", "ringkasan", "summary", "deskripsi"):
            v = data.get(k)
            if isinstance(v, str) and v.strip():
                counter[0] += 1
                units.append(make_unit("META", (k,), 0, "(root metadata)", source,
                                       counter[0], raw_text=strip_html(v.strip())))
                stats["classified"] += 1
                stats["total_visited"] += 1
        # Metadata structural (tidak material, tetapi dicatat)
        for k in ("pilar", "level", "version", "schema_version"):
            if k in data:
                stats["total_visited"] += 1
                stats["irrelevant"] += 1

    sections, prefix = find_sections_root(data)
    if sections:
        stats["total_visited"] += 1  # the "bagian" container
        for i, sec in enumerate(sections):
            title = get_title(sec)
            counter[0] += 1
            units.append(make_unit("HEADING", prefix + (i,), i + 1, title, source,
                                   counter[0], raw_text=title))
            stats["classified"] += 1
            stats["total_visited"] += 1
            walk_section(sec, prefix + (i,), i + 1, title, source, counter, units,
                         stats, unclassified)
    else:
        walk_section(data, (), 0, "(root)", source, counter, units,
                     stats, unclassified)
    return units, unclassified, stats

def coverage_check(units, unclassified, stats, source):
    containers = max(0, stats["total_visited"] - stats["classified"]
                     - stats["irrelevant"] - stats["unclassified"])
    is_complete = (stats["unclassified"] == 0 and stats["depth_exceeded"] == 0)
    return {
        "source": source,
        "total_visited": stats["total_visited"],
        "classified": stats["classified"],
        "irrelevant": stats["irrelevant"],
        "unclassified": stats["unclassified"],
        "depth_exceeded": stats["depth_exceeded"],
        "containers_traversed": containers,
        "classified_units_count": len(units),
        "unclassified_sample_count": len(unclassified),
        "stats_consistent": (stats["classified"] == len(units)),
        "is_complete": is_complete,
        "note": ("Inventaris lengkap: semua node terklasifikasi (material/irrelevant)"
                 if is_complete
                 else "%d unclassified + %d depth-exceeded — inventaris BELUM lengkap"
                      % (stats["unclassified"], stats["depth_exceeded"])),
    }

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
    uses = find_liangci_uses(hanzi)
    out = {"all": uses, "strong": [], "soft": [], "correct": [],
           "creative": [], "context_dependent": []}
    for u in uses:
        lc, noun = u["liangci"], u["noun"]
        if not noun: continue
        key = (lc, noun)
        if key in CONTEXT_DEPENDENT_LIANGCI:
            out["context_dependent"].append({**u, "note": CONTEXT_DEPENDENT_LIANGCI[key],
                                             "reason": "Pemakaian kontekstual — tidak otomatis salah"})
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
    has_or_a = " atau " in (" " + la + " ")
    has_or_b = " atau " in (" " + lb + " ")
    if has_or_a != has_or_b and jac >= 0.4:
        return "VARIASI_LINGKUP", "satu sisi menyebut 'atau', jac=%.2f" % jac
    if jac >= 0.5 and len((ta - tb) | (tb - ta)) <= 2:
        return "VARIASI_REDAKSI", "overlap tinggi (jac=%.2f)" % jac
    if jac >= 0.4: return "VARIASI_LINGKUP", "overlap sebagian, jac=%.2f" % jac
    return "PERBEDAAN_MAKNA", "overlap rendah, jac=%.2f" % jac

def _compare_pair_content(ua, ub):
    """Bandingkan field content penting; return list of (field, va, vb)."""
    diffs = []
    for field in ("hanzi", "pinyin", "arti", "catatan"):
        va = (ua.get(field) or "").strip()
        vb = (ub.get(field) or "").strip()
        if va != vb:
            diffs.append((field, va, vb))
    return diffs

# ================================================================
# MATCHING
# ================================================================
def match_units(units_a, units_b):
    a_du = [u for u in units_a if u["unit_type"] not in ("TABLE_ROW", "HEADING")]
    b_du = [u for u in units_b if u["unit_type"] not in ("TABLE_ROW", "HEADING")]
    b_by_hash = defaultdict(list); b_by_key = defaultdict(list)
    b_by_sec = defaultdict(list); b_by_hanzi = defaultdict(list)
    for b in b_du:
        b_by_hash[b["content_hash"]].append(b)
        if b["hanzi"]:
            b_by_key[(b["hanzi"], b.get("pinyin",""), b.get("arti",""), b.get("catatan",""))].append(b)
            b_by_sec[(b["section_idx"], b["hanzi"])].append(b)
            b_by_hanzi[b["hanzi"]].append(b)
    used = set(); matches = {}

    def try_pass(bucket, a, sim, cat, verified, key):
        if a["id"] in matches: return
        cands = [b for b in bucket.get(key, []) if b["id"] not in used]
        if len(cands) == 1:
            used.add(cands[0]["id"])
            matches[a["id"]] = {"b_id": cands[0]["id"], "similarity": sim,
                                "category": cat, "is_verified": verified,
                                "is_ambiguous": False}
        elif len(cands) > 1:
            matches[a["id"]] = {"b_id": None, "similarity": sim,
                                "category": cat, "is_verified": False,
                                "is_ambiguous": True,
                                "candidates": [c["id"] for c in cands]}

    for a in a_du: try_pass(b_by_hash, a, 1.0, "exact_hash", True, a["content_hash"])
    for a in a_du:
        if not a["hanzi"]: continue
        try_pass(b_by_key, a, 0.99, "exact_fields", True,
                 (a["hanzi"], a.get("pinyin",""), a.get("arti",""), a.get("catatan","")))
    for a in a_du:
        if not a["hanzi"]: continue
        try_pass(b_by_sec, a, 0.9, "same_context_hanzi", True, (a["section_idx"], a["hanzi"]))
    for a in a_du:
        if not a["hanzi"]: continue
        try_pass(b_by_hanzi, a, 0.7, "diff_context_hanzi", False, a["hanzi"])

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
    ut = unit["unit_type"]
    h = unit.get("hanzi", ""); c = unit.get("catatan", "")
    lc = analyze_liangci(h) if ut == "EXAMPLE" else {
        "strong": [], "soft": [], "correct": [], "creative": [], "context_dependent": []}
    has_error = any(m in c.lower() for m in STRONG_ERROR)
    is_special = any(sn in h for sn in SPECIAL_NOUNS)
    kreatif_hit = any(m in c.lower() for m in KREATIF_HINT)

    if match_info is None:
        if ut == "EXAMPLE":
            if has_error and lc["strong"]:
                return (D_LK, "label kesalahan + 量词 tidak lazim", False)
            if kreatif_hit or is_special or lc["creative"]:
                return (D_KH, "kreatif/slang/kiasan", False)
            if lc["strong"]:
                return (D_PF, "dugaan 量词 salah tanpa label", False)
            return ((D_KA if unit["source"] == "A" else D_KB),
                    "hanya di versi %s; tidak ada masalah linguistik otomatis"
                    % unit["source"], False)
        return ((D_KA if unit["source"] == "A" else D_KB),
                "hanya di versi %s" % unit["source"], False)

    if match_info.get("is_ambiguous"):
        return (D_TM, "matching ambigu: %d kandidat"
                % len(match_info.get("candidates", [])), True)
    if match_info.get("b_id") is None:
        return (D_TM, "matching tidak lengkap", True)

    cat = match_info["category"]; sim = match_info["similarity"]

    if cat == "exact_hash": return (D_KK, "identik (hash sama)", False)
    if cat == "exact_fields": return (D_KK, "field identik", False)

    if cat == "same_context_hanzi" and matched_unit:
        if unit.get("pinyin") and matched_unit.get("pinyin") and unit["pinyin"] != matched_unit["pinyin"]:
            return (D_TM, "pinyin berbeda untuk hanzi sama", True)
        if unit.get("arti") and matched_unit.get("arti") and unit["arti"] != matched_unit["arti"]:
            cls, note = classify_translation(unit["arti"], matched_unit["arti"])
            if cls == "VARIASI_REDAKSI": return (D_KK, "variasi redaksi", False)
            return (D_TM, "%s: %s" % (cls, note), True)
        if unit.get("catatan") != matched_unit.get("catatan"):
            return (D_GK, "catatan berbeda", False)
        return (D_KK, "identik semua field", False)

    if cat == "diff_context_hanzi":
        return (D_KK, "hanzi sama, konteks section berbeda; pertahankan kedua", False)

    if cat == "text_similar" and matched_unit:
        la = len(unit.get("raw_text","")); lb = len(matched_unit.get("raw_text",""))
        if lb > la * 1.3: return (D_KB, "B lebih lengkap", False)
        if la > lb * 1.3: return (D_KA, "A lebih lengkap", False)
        if sim >= 0.85: return (D_KK, "konten sebanding", False)
        return (D_TM, "kemiripan sedang", True)

    return (D_TM, "perlu penilaian manual", True)

def _safe_decide(unit, match_info, matched_unit):
    try:
        return decide_general(unit, match_info, matched_unit)
    except Exception as e:
        return (D_TM, "decide error: %s" % e, True)

# ================================================================
# OVERRIDE VERIFICATION
# ================================================================
def verify_and_apply_override(override_id, spec, units_a, units_b,
                               decisions, mapping_issues, overrides_stats):
    expected_source = spec.get("expected_source", "A" if override_id.startswith("A") else "B")
    expected_hanzi = spec.get("expected_hanzi", "")
    expected_type = spec.get("expected_unit_type", "EXAMPLE")
    pool = units_a if expected_source == "A" else units_b

    unit = None; matched_by = None
    for u in pool:
        if u["id"] == override_id: unit = u; matched_by = "direct_id"; break

    if unit is None:
        candidates = [u for u in pool
                      if u["unit_type"] == expected_type and u["hanzi"] == expected_hanzi]
        if len(candidates) == 1:
            unit = candidates[0]; matched_by = "unique_hanzi_fallback"
            mapping_issues.append({
                "override_id": override_id,
                "issue": "id_not_found_resolved_by_unique_hanzi",
                "resolved_to": unit["id"], "severity": "warning",
                "action": "APPLIED_WITH_WARNING"})
        elif len(candidates) > 1:
            mapping_issues.append({
                "override_id": override_id, "issue": "ambiguous_hanzi_match",
                "candidate_ids": [c["id"] for c in candidates],
                "severity": "error", "action": "SKIP_OVERRIDE"})
            overrides_stats["skipped"] += 1; return False
        else:
            mapping_issues.append({
                "override_id": override_id, "issue": "not_found_in_inventory",
                "expected_hanzi": expected_hanzi, "expected_source": expected_source,
                "severity": "error", "action": "SKIP_OVERRIDE"})
            overrides_stats["skipped"] += 1; return False

    for check, actual, expected in (("hanzi", unit["hanzi"], expected_hanzi),
                                     ("unit_type", unit["unit_type"], expected_type),
                                     ("source", unit["source"], expected_source)):
        if actual != expected:
            mapping_issues.append({
                "override_id": override_id, "issue": "%s_mismatch" % check,
                "expected": expected, "actual": actual,
                "severity": "error", "action": "SKIP_OVERRIDE"})
            overrides_stats["skipped"] += 1; return False

    decisions[unit["id"]] = {
        "id": unit["id"], "source": unit["source"], "path": unit["path"],
        "section_idx": unit["section_idx"], "section_title": unit["section_title"],
        "unit_type": unit["unit_type"],
        "hanzi": unit.get("hanzi",""), "pinyin": unit.get("pinyin",""),
        "arti": unit.get("arti",""), "catatan": unit.get("catatan",""),
        "decision": spec["decision"], "reason": spec["reason"],
        "confidence": spec["confidence"],
        "identity_confidence": "tinggi",
        "linguistic_confidence": spec["confidence"],
        "risk_if_wrong": "Konteks bisa berbeda dari asumsi; verifikasi manual disarankan",
        "next_action": spec["action"],
        "manual_check_required": spec["decision"] == D_TM,
        "override": True, "override_category": spec.get("category", "C"),
        "matched_by": matched_by, "matched_b_id": None, "matched_a_id": None,
    }
    overrides_stats["applied"] += 1
    cat = spec.get("category", "C")
    overrides_stats["by_category"][cat] = overrides_stats["by_category"].get(cat, 0) + 1
    return True

# ================================================================
# TOPIK
# ================================================================
def classify_section_topic(title):
    tl = title.lower()
    for key, kws in CANONICAL_TOPICS:
        matched = [kw for kw in kws if kw in tl]
        if matched:
            return key, ("tinggi" if len(matched) >= 2 else "sedang")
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
            ta_topic, ta_conf = classify_section_topic(ta)
            tb_topic, tb_conf = classify_section_topic(titles_b[best_ib - 1])
            # pair confidence: turun jika topik beda/unmapped
            if ta_topic == tb_topic and ta_topic != "unmapped":
                pair_conf = "tinggi" if best_sim >= 0.85 else "sedang"
            elif ta_topic == "unmapped" or tb_topic == "unmapped":
                pair_conf = "rendah"
            else:
                pair_conf = "rendah"  # topics differ
            pairs.append({
                "a_idx": ia, "a_title": ta, "a_topic": ta_topic, "a_topic_conf": ta_conf,
                "b_idx": best_ib, "b_title": titles_b[best_ib - 1],
                "b_topic": tb_topic, "b_topic_conf": tb_conf,
                "similarity": best_sim, "pair_confidence": pair_conf,
            })

    only_a = []; only_b = []
    for i, t in enumerate(titles_a, 1):
        if i not in matched_a:
            topic, conf = classify_section_topic(t)
            only_a.append({"a_idx": i, "a_title": t, "topic": topic, "confidence": conf})
    for i, t in enumerate(titles_b, 1):
        if i not in matched_b:
            topic, conf = classify_section_topic(t)
            only_b.append({"b_idx": i, "b_title": t, "topic": topic, "confidence": conf})

    by_topic = defaultdict(lambda: {"A": [], "B": []})
    for i, t in enumerate(titles_a, 1):
        topic, _ = classify_section_topic(t)
        by_topic[topic]["A"].append({"idx": i, "title": t})
    for i, t in enumerate(titles_b, 1):
        topic, _ = classify_section_topic(t)
        by_topic[topic]["B"].append({"idx": i, "title": t})

    needs_review = []
    for p in pairs:
        if p["a_topic_conf"] in ("rendah", "sedang") or p["b_topic_conf"] in ("rendah", "sedang"):
            needs_review.append({
                "type": "low_topic_confidence_in_pair",
                "a_idx": p["a_idx"], "b_idx": p["b_idx"],
                "a_topic": p["a_topic"], "b_topic": p["b_topic"],
                "a_conf": p["a_topic_conf"], "b_conf": p["b_topic_conf"],
                "note": "Topik berbasis keyword dengan keyakinan rendah/sedang — verifikasi manual"
            })
        if (p["a_topic"] != "unmapped" and p["b_topic"] != "unmapped"
                and p["a_topic"] != p["b_topic"]):
            needs_review.append({
                "type": "topic_conflict_in_pair",
                "a_idx": p["a_idx"], "b_idx": p["b_idx"],
                "a_topic": p["a_topic"], "b_topic": p["b_topic"],
                "note": "Judul mirip tapi topik kanonik berbeda; verifikasi manual"
            })
    for x in only_a:
        if x["confidence"] in ("rendah", "sedang"):
            needs_review.append({"type": "low_confidence_a_section",
                                 "a_idx": x["a_idx"], "title": x["a_title"],
                                 "topic": x["topic"], "conf": x["confidence"]})
    for x in only_b:
        if x["confidence"] in ("rendah", "sedang"):
            needs_review.append({"type": "low_confidence_b_section",
                                 "b_idx": x["b_idx"], "title": x["b_title"],
                                 "topic": x["topic"], "conf": x["confidence"]})

    return {
        "matched_pairs": pairs, "only_a": only_a, "only_b": only_b,
        "by_topic": dict(by_topic),
        "total_a": len(titles_a), "total_b": len(titles_b),
        "needs_review": needs_review,
        "disclaimer": ("Klasifikasi topik berbasis keyword adalah USULAN, bukan "
                       "keputusan kurikulum final. Pasangan dengan topik berbeda "
                       "atau keyakinan rendah/sedang WAJIB diperiksa manual."),
    }

# ================================================================
# FINAL VALIDATIONS
# ================================================================
def run_final_validations(units_a, units_b, decisions, matches, reconciliation,
                            integrity_ok, json_ok, cov_a, cov_b,
                            mapping_issues, topic_map, manual_list):
    checks = []

    # --- 1-8: existing ---
    checks.append({"check": "all_decisions_have_valid_source",
                   "pass": all(d.get("source") in ("A", "B") for d in decisions.values()),
                   "critical": True, "detail": "source A/B"})
    checks.append({"check": "no_duplicate_decision_ids",
                   "pass": len(decisions) == len(set(decisions.keys())),
                   "critical": True, "detail": "%d unique" % len(set(decisions.keys()))})
    checks.append({"check": "no_missed_units",
                   "pass": reconciliation["reconciled_ok"], "critical": True,
                   "detail": "missing=%d, extra=%d" % (len(reconciliation["missing_decisions"]),
                                                        len(reconciliation["extra_decisions"]))})

    table_ids = set(u["meta"].get("table_id") for u in units_a + units_b
                    if u["unit_type"] == "TABLE" and u["meta"].get("table_id"))
    row_parents = set(u["meta"].get("parent_table_id") for u in units_a + units_b
                      if u["unit_type"] == "TABLE_ROW" and u["meta"].get("parent_table_id"))
    orphan = row_parents - table_ids
    checks.append({"check": "table_rows_have_valid_parent", "pass": len(orphan) == 0,
                   "critical": True, "detail": "orphan: %s" % (sorted(orphan) or "-")})

    all_table_ids = [u["id"] for u in units_a + units_b if u["unit_type"] == "TABLE"]
    checks.append({"check": "no_double_counted_tables",
                   "pass": len(all_table_ids) == len(set(all_table_ids)),
                   "critical": True, "detail": "%d tables" % len(all_table_ids)})
    checks.append({"check": "json_readback_ok", "pass": json_ok, "critical": True,
                   "detail": "ok" if json_ok else "JSON gagal"})
    checks.append({"check": "sha256_unchanged", "pass": integrity_ok, "critical": True,
                   "detail": "sumber tidak berubah" if integrity_ok else "BERUBAH!"})

    all_unit_ids = set(u["id"] for u in units_a + units_b)
    orphan_dec = set(decisions.keys()) - all_unit_ids
    checks.append({"check": "decision_ids_in_inventory", "pass": len(orphan_dec) == 0,
                   "critical": True,
                   "detail": "orphan: %s" % (sorted(list(orphan_dec))[:10] if orphan_dec else "-")})

    # --- 9-10: inventory completeness ---
    checks.append({"check": "inventory_complete_a", "pass": cov_a["is_complete"],
                   "critical": True,
                   "detail": "unclass=%d depth_exc=%d total_visited=%d"
                             % (cov_a["unclassified"], cov_a["depth_exceeded"],
                                cov_a["total_visited"])})
    checks.append({"check": "inventory_complete_b", "pass": cov_b["is_complete"],
                   "critical": True,
                   "detail": "unclass=%d depth_exc=%d total_visited=%d"
                             % (cov_b["unclassified"], cov_b["depth_exceeded"],
                                cov_b["total_visited"])})

    # --- 11: stats invariant ---
    checks.append({"check": "stats_classified_matches_units_count",
                   "pass": (cov_a["stats_consistent"] and cov_b["stats_consistent"]),
                   "critical": True,
                   "detail": "A: units=%d stats=%d | B: units=%d stats=%d"
                             % (cov_a["classified_units_count"], cov_a["classified"],
                                cov_b["classified_units_count"], cov_b["classified"])})

    # --- 12: all manual in review list ---
    decision_manual_ids = set(d["id"] for d in decisions.values() if d["manual_check_required"])
    manual_list_ids = set(d["id"] for d in manual_list)
    missing_from_manual = decision_manual_ids - manual_list_ids
    checks.append({"check": "all_manual_decisions_in_review_list",
                   "pass": len(missing_from_manual) == 0, "critical": True,
                   "detail": "missing: %s"
                             % (sorted(list(missing_from_manual))[:10] if missing_from_manual else "-")})

    # --- 13: consistency of manual flags ---
    inconsistent = []
    for d in decisions.values():
        manual = d.get("manual_check_required", False)
        lc = d.get("linguistic_confidence", "")
        na = (d.get("next_action") or "").lower()
        if manual:
            if lc not in ("rendah", "sedang"):
                inconsistent.append((d["id"], "manual=True but linguistic_confidence=%s" % lc))
            elif not any(kw in na for kw in REVIEW_KEYWORDS_IN_ACTION):
                inconsistent.append((d["id"], "manual=True but next_action lacks review keyword: '%s'"
                                     % d.get("next_action")))
    checks.append({"check": "manual_flags_consistent",
                   "pass": len(inconsistent) == 0, "critical": True,
                   "detail": "inconsistent: %s" % (inconsistent[:5] if inconsistent else "-")})

    # --- 14: no duplicate b_id in matches ---
    b_ids_used = [m["b_id"] for m in matches.values() if m.get("b_id")]
    dup_b = [bid for bid, cnt in Counter(b_ids_used).items() if cnt > 1]
    checks.append({"check": "no_duplicate_b_id_in_matches",
                   "pass": len(dup_b) == 0, "critical": True,
                   "detail": "duplicates: %s" % (dup_b if dup_b else "-")})

    # --- 15: expected_decision_count used ---
    expected = len(set(u["id"] for u in units_a if u["unit_type"] != "TABLE_ROW")) + \
               len(set(u["id"] for u in units_b if u["unit_type"] != "TABLE_ROW") - set(b_ids_used))
    checks.append({"check": "expected_decision_count_matches",
                   "pass": expected == reconciliation["expected_decision_count"],
                   "critical": True,
                   "detail": "computed=%d vs recorded=%d"
                             % (expected, reconciliation["expected_decision_count"])})

    # --- informational: overrides accounted ---
    override_decisions = [d for d in decisions.values() if d.get("override")]
    checks.append({"check": "overrides_accounted", "critical": False, "pass": True,
                   "detail": "applied decisions=%d, mapping_issues=%d"
                             % (len(override_decisions), len(mapping_issues))})

    # --- informational: topic conflicts tracked ---
    conflicts = [x for x in topic_map["needs_review"]
                 if x.get("type") == "topic_conflict_in_pair"]
    checks.append({"check": "topic_conflicts_tracked", "critical": False, "pass": True,
                   "detail": "%d topic conflicts tracked (informational)" % len(conflicts)})

    return checks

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
    r.both(SEP); r.both("AUDIT RANCANGAN FINAL PILAR 3"); r.both(SEP)
    r.both("Waktu    : %s" % start_ts)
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
    reports_analyzed = sum(1 for x in ref_data.values() if x.get("analyzed"))
    reports_present = sum(1 for x in ref_data.values() if x.get("exists"))

    r.progress("SHA256 sebelum audit...")
    sha_a_before = sha256_file(FILE_A); sha_b_before = sha256_file(FILE_B)
    size_a = FILE_A.stat().st_size; size_b = FILE_B.stat().st_size
    hash_a_ok = (sha_a_before == EXPECTED_SHA_A)
    hash_b_ok = (sha_b_before == EXPECTED_SHA_B)
    hash_ok = hash_a_ok and hash_b_ok

    if not hash_ok:
        print("\n" + "!" * 78)
        print("PERINGATAN BESAR: SHA256 tidak cocok acuan!")
        print("  A: expected %s, actual %s" % (EXPECTED_SHA_A[:16], sha_a_before[:16]))
        print("  B: expected %s, actual %s" % (EXPECTED_SHA_B[:16], sha_b_before[:16]))
        print("  Override C.1-C.4 di-DISABLE.")
        print("!" * 78 + "\n")

    r.progress("Membaca JSON A...")
    data_a, err = load_json(FILE_A)
    if err: r.both("[GAGAL] A: %s" % err); return 1
    r.progress("Membaca JSON B...")
    data_b, err = load_json(FILE_B)
    if err: r.both("[GAGAL] B: %s" % err); return 1

    r.progress("Membangun inventaris A...")
    units_a, unclass_a, stats_a = build_inventory(data_a, "A")
    cov_a = coverage_check(units_a, unclass_a, stats_a, "A")
    r.progress("Membangun inventaris B...")
    units_b, unclass_b, stats_b = build_inventory(data_b, "B")
    cov_b = coverage_check(units_b, unclass_b, stats_b, "B")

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

    if hash_ok:
        r.progress("Menerapkan override C.1-C.4...")
        for oid, spec in OVERRIDE_SPECS.items():
            verify_and_apply_override(oid, spec, units_a, units_b, decisions,
                                       mapping_issues, overrides_stats)

        # C.3 — nuance pairs (identity tinggi, linguistic rendah)
        for pair in NUANCE_PAIRS:
            ua = a_by_id.get(pair["a_id"]); ub = b_by_id.get(pair["b_id"])
            identity_ok = (ua is not None and ub is not None
                           and ua["hanzi"] == pair["hanzi"] and ub["hanzi"] == pair["hanzi"]
                           and ua["unit_type"] == "EXAMPLE" and ub["unit_type"] == "EXAMPLE"
                           and ua["source"] == "A" and ub["source"] == "B")
            if not identity_ok:
                mapping_issues.append({
                    "override_id": "%s/%s" % (pair["a_id"], pair["b_id"]),
                    "issue": "nuance_pair_not_resolved", "severity": "error",
                    "action": "SKIP_OVERRIDE"})
                overrides_stats["skipped"] += 1; continue
            diffs = _compare_pair_content(ua, ub)
            reason = ("Pasangan nuansa %s: identitas terverifikasi. Perbedaan field: %s. "
                      "Script tidak dapat memilih terjemahan yang lebih baik."
                      % (pair["hanzi"], diffs if diffs else "tidak ada"))
            for u in (ua, ub):
                decisions[u["id"]] = {
                    "id": u["id"], "source": u["source"], "path": u["path"],
                    "section_idx": u["section_idx"], "section_title": u["section_title"],
                    "unit_type": u["unit_type"], "hanzi": u["hanzi"],
                    "pinyin": u.get("pinyin",""), "arti": u.get("arti",""),
                    "catatan": u.get("catatan",""),
                    "decision": D_KK, "reason": reason,
                    "confidence": "rendah",
                    "identity_confidence": "tinggi",
                    "linguistic_confidence": "rendah",
                    "risk_if_wrong": "Kehilangan nuansa salah satu terjemahan",
                    "next_action": ("Review manual: bandingkan kedua versi, pilih yang lebih "
                                    "lengkap ATAU pertahankan keduanya"),
                    "manual_check_required": True,
                    "override": True, "override_category": "C3_nuance",
                    "matched_by": "override_C3",
                    "matched_b_id": ub["id"] if u is ua else None,
                    "matched_a_id": ua["id"] if u is ub else None,
                }
            overrides_stats["by_category"]["C3_nuance"] = \
                overrides_stats["by_category"].get("C3_nuance", 0) + 1

        # C.4 — same-content (dengan perbandingan content)
        for a_id, b_id, hanzi in SAME_CONTENT_PAIRS:
            ua = a_by_id.get(a_id); ub = b_by_id.get(b_id)
            identity_ok = (ua is not None and ub is not None
                           and ua["hanzi"] == hanzi and ub["hanzi"] == hanzi
                           and ua["source"] == "A" and ub["source"] == "B"
                           and ua["unit_type"] == "EXAMPLE" and ub["unit_type"] == "EXAMPLE")
            if not identity_ok:
                mapping_issues.append({
                    "override_id": "%s/%s" % (a_id, b_id),
                    "issue": "same_content_pair_not_resolved", "severity": "error",
                    "action": "SKIP_OVERRIDE"})
                overrides_stats["skipped"] += 1; continue

            diffs = _compare_pair_content(ua, ub)
            diff_fields = set(d[0] for d in diffs)

            if not diffs:
                linguistic_conf = "tinggi"; manual = False
                next_action = "Pertahankan kedua konteks (identik)"
                reason = ("Hanzi %s identik dan semua field sama di A dan B."
                          % hanzi)
            elif diff_fields == {"catatan"}:
                linguistic_conf = "sedang"; manual = True
                next_action = "Review manual: catatan berbeda, konteks pengajaran bisa berbeda"
                reason = ("Hanzi %s sama tetapi catatan berbeda. Konteks pengajaran "
                          "mungkin berbeda; verifikasi manual." % hanzi)
            else:
                linguistic_conf = "rendah"; manual = True
                next_action = "Review manual: pinyin/arti berbeda, perlu ahli bahasa"
                reason = ("Hanzi %s sama tetapi field %s berbeda: %s. "
                          "Perlu verifikasi ahli." % (hanzi, sorted(diff_fields), diffs))

            for u in (ua, ub):
                decisions[u["id"]] = {
                    "id": u["id"], "source": u["source"], "path": u["path"],
                    "section_idx": u["section_idx"], "section_title": u["section_title"],
                    "unit_type": u["unit_type"], "hanzi": u["hanzi"],
                    "pinyin": u.get("pinyin",""), "arti": u.get("arti",""),
                    "catatan": u.get("catatan",""),
                    "decision": D_KK, "reason": reason,
                    "confidence": linguistic_conf,
                    "identity_confidence": "tinggi",
                    "linguistic_confidence": linguistic_conf,
                    "risk_if_wrong": "Kehilangan nuansa konteks pengajaran" if diffs else "Duplikasi",
                    "next_action": next_action,
                    "manual_check_required": manual,
                    "override": True, "override_category": "C4_same_content",
                    "matched_by": "override_C4",
                    "matched_b_id": ub["id"] if u is ua else None,
                    "matched_a_id": ua["id"] if u is ub else None,
                }
            overrides_stats["by_category"]["C4_same_content"] = \
                overrides_stats["by_category"].get("C4_same_content", 0) + 1
    else:
        r.progress("Hash tidak cocok -> override di-SKIP total")
        for oid in OVERRIDE_SPECS:
            mapping_issues.append({"override_id": oid,
                                   "issue": "overrides_disabled_due_to_hash_mismatch",
                                   "severity": "error", "action": "SKIP_OVERRIDE"})
        for pair in NUANCE_PAIRS:
            mapping_issues.append({"override_id": "%s/%s" % (pair["a_id"], pair["b_id"]),
                                   "issue": "overrides_disabled_due_to_hash_mismatch",
                                   "severity": "error", "action": "SKIP_OVERRIDE"})
        for a_id, b_id, _ in SAME_CONTENT_PAIRS:
            mapping_issues.append({"override_id": "%s/%s" % (a_id, b_id),
                                   "issue": "overrides_disabled_due_to_hash_mismatch",
                                   "severity": "error", "action": "SKIP_OVERRIDE"})

    # General decisions
    r.progress("Keputusan umum...")
    for a in du_a:
        if a["id"] in decisions: continue
        m = matches.get(a["id"]); mb = b_by_id.get(m["b_id"]) if m and m.get("b_id") else None
        dec, reason, manual = _safe_decide(a, m, mb)
        conf = ("tinggi" if dec == D_KK and m and m.get("is_verified")
                else "rendah" if dec == D_TM else "sedang")
        risk = {D_KA: "Kehilangan konteks B", D_KB: "Kehilangan konteks A",
                D_KK: "Potensi duplikasi", D_GK: "Kehilangan nuansa",
                D_PF: "Kesalahan bentuk terbawa", D_KH: "Kategori khusus tercampur",
                D_LK: "Kesalahan tampak seperti aturan",
                D_TM: "Keputusan salah karena bukti kurang"}.get(dec, "-")
        action = {D_KA: "Gunakan versi A", D_KB: "Gunakan versi B",
                  D_KK: "Pertahankan kedua / pilih yang lebih lengkap",
                  D_GK: "Gabungkan manual", D_PF: "Perbaiki sebelum digunakan",
                  D_KH: "Pindahkan ke subbagian khusus",
                  D_LK: "Latihan kesalahan + label eksplisit",
                  D_TM: "Review manual oleh ahli bahasa Mandarin"}.get(dec, "-")
        decisions[a["id"]] = {
            "id": a["id"], "source": "A", "path": a["path"],
            "section_idx": a["section_idx"], "section_title": a["section_title"],
            "unit_type": a["unit_type"], "hanzi": a.get("hanzi",""),
            "pinyin": a.get("pinyin",""), "arti": a.get("arti",""),
            "catatan": a.get("catatan",""),
            "decision": dec, "reason": reason, "confidence": conf,
            "identity_confidence": "tinggi" if m else "sedang",
            "linguistic_confidence": conf,
            "risk_if_wrong": risk, "next_action": action,
            "manual_check_required": manual, "override": False,
            "override_category": None, "matched_by": None,
            "matched_b_id": m["b_id"] if m and m.get("b_id") else None,
            "matched_a_id": None,
            "matching_category": m.get("category") if m else None,
            "matching_ambiguous": m.get("is_ambiguous") if m else False,
        }

    for b in du_b:
        if b["id"] in decisions: continue
        if b["id"] in matched_b_ids: continue
        dec, reason, manual = _safe_decide(b, None, None)
        decisions[b["id"]] = {
            "id": b["id"], "source": "B", "path": b["path"],
            "section_idx": b["section_idx"], "section_title": b["section_title"],
            "unit_type": b["unit_type"], "hanzi": b.get("hanzi",""),
            "pinyin": b.get("pinyin",""), "arti": b.get("arti",""),
            "catatan": b.get("catatan",""),
            "decision": dec, "reason": reason,
            "confidence": "rendah" if dec == D_TM else "sedang",
            "identity_confidence": "tinggi",
            "linguistic_confidence": "rendah" if dec == D_TM else "sedang",
            "risk_if_wrong": "Keputusan salah karena bukti tidak cukup" if dec == D_TM
                              else "Kehilangan konteks unik",
            "next_action": "Review manual" if dec == D_TM else "Gunakan versi B",
            "manual_check_required": manual, "override": False,
            "override_category": None, "matched_by": None,
            "matched_b_id": None, "matched_a_id": None,
            "matching_category": None, "matching_ambiguous": False,
        }

    # Table structure
    r.progress("Menyusun struktur tabel...")
    table_structure = {"tables_a": [], "tables_b": []}
    for src, units, key in (("A", units_a, "tables_a"), ("B", units_b, "tables_b")):
        for t in units:
            if t["unit_type"] == "TABLE":
                table_structure[key].append({
                    "table_id": t["id"], "table_path": t["path"],
                    "section_idx": t["section_idx"], "section_title": t["section_title"],
                    "header": t["meta"].get("header", []),
                    "rows": t["meta"].get("rows", []),
                    "row_count": t["meta"].get("row_count", 0),
                    "rows_key_used": t["meta"].get("rows_key_used"),
                })

    r.progress("Membuat peta topik...")
    topic_map = audit_section_map(data_a, data_b)

    manual_list = [d for d in decisions.values() if d["manual_check_required"]]

    r.progress("SHA256 sesudah audit...")
    sha_a_after = sha256_file(FILE_A); sha_b_after = sha256_file(FILE_B)
    integrity_ok = (sha_a_before == sha_a_after) and (sha_b_before == sha_b_after)

    # Rekonsiliasi (termasuk override_decision_ids)
    r.progress("Rekonsiliasi...")
    du_a_ids = set(u["id"] for u in du_a)
    du_b_unmatched_ids = set(u["id"] for u in du_b) - matched_b_ids
    override_decision_ids = set(d["id"] for d in decisions.values() if d.get("override"))
    all_needed = du_a_ids | du_b_unmatched_ids | override_decision_ids
    all_decision_ids = set(decisions.keys())
    missing = all_needed - all_decision_ids
    extra = all_decision_ids - all_needed
    reconciliation = {
        "total_units_a": len(units_a), "total_units_b": len(units_b),
        "decision_units_a": len(du_a), "decision_units_b": len(du_b),
        "matched_b_ids": len(matched_b_ids),
        "du_b_unmatched": len(du_b_unmatched_ids),
        "override_decision_ids": len(override_decision_ids),
        "expected_decision_count": len(all_needed),
        "actual_decision_count": len(all_decision_ids),
        "missing_decisions": sorted(list(missing)),
        "extra_decisions": sorted(list(extra)),
        "reconciled_ok": len(missing) == 0 and len(extra) == 0,
    }

    # =========== TXT ===========
    r.section(1, "IDENTITAS SUMBER & SHA256")
    for label, path, sha_b, sha_a, expected, size, ok in (
        ("A", FILE_A, sha_a_before, sha_a_after, EXPECTED_SHA_A, size_a, hash_a_ok),
        ("B", FILE_B, sha_b_before, sha_b_after, EXPECTED_SHA_B, size_b, hash_b_ok),
    ):
        r.both("Sumber %s : %s" % (label, path))
        r.both("  ukuran       : %d byte" % size)
        r.both("  SHA256 awal  : %s" % sha_b)
        r.both("  SHA256 akhir : %s" % sha_a)
        r.both("  acuan        : %s (%s)" % (expected, "COCOK" if ok else "BERBEDA"))
        r.both("  status       : %s" % ("UTUH" if sha_b == sha_a else "BERUBAH!"))
        r.both("")
    if not hash_ok:
        r.both("!! PERINGATAN: hash tidak cocok acuan - override di-DISABLE !!")
    if integrity_ok:
        r.both("[KONFIRMASI] Sumber tidak berubah (READ-ONLY).")
    else:
        r.both("[PERINGATAN] SHA256 BERUBAH selama audit!")

    r.section(2, "ANALISIS LAPORAN SEBELUMNYA")
    r.both("Laporan hadir    : %d" % reports_present)
    r.both("Laporan dianalisis: %d" % reports_analyzed)
    r.both("")
    for name, info in ref_data.items():
        r.both("- %s" % name)
        if not info.get("exists"): r.both("    status: TIDAK ADA"); continue
        r.both("    size_bytes   : %s" % info.get("size_bytes", "?"))
        r.both("    analyzed     : %s" % info.get("analyzed", False))
        r.both("    parse_status : %s" % info.get("parse_status", "?"))
        if info.get("preview"): r.both("    preview      : %s" % info["preview"])
        if info.get("findings_extracted"):
            for k, vals in info["findings_extracted"].items():
                r.both("    [%s] : %s" % (k, "; ".join(str(v)[:80] for v in vals[:3])))
        if info.get("note"): r.both("    note         : %s" % info["note"])
    r.both("")
    r.both("CATATAN: regex extraction bukan pengganti pembacaan manual penuh.")
    r.both("JSON A dan B tetap sumber kebenaran utama.")

    r.section(3, "INVENTARIS & CAKUPAN")
    type_a = Counter(u["unit_type"] for u in units_a)
    type_b = Counter(u["unit_type"] for u in units_b)
    for label, cov, type_cnt in (("A", cov_a, type_a), ("B", cov_b, type_b)):
        r.both("Coverage %s:" % label)
        r.both("  total_visited        : %d" % cov["total_visited"])
        r.both("  classified           : %d" % cov["classified"])
        r.both("  irrelevant           : %d" % cov["irrelevant"])
        r.both("  unclassified         : %d" % cov["unclassified"])
        r.both("  depth_exceeded       : %d" % cov["depth_exceeded"])
        r.both("  containers_traversed : %d" % cov["containers_traversed"])
        r.both("  classified_units     : %d" % cov["classified_units_count"])
        r.both("  stats_consistent     : %s" % cov["stats_consistent"])
        r.both("  is_complete          : %s" % cov["is_complete"])
        r.both("  note                 : %s" % cov["note"])
        r.both("  Tipe unit:")
        for t, n in type_cnt.most_common():
            r.both("    %-14s : %d" % (t, n))
        r.both("")
    if unclass_a or unclass_b:
        r.both("Sampel unclassified A (maks 10):")
        for x in unclass_a[:10]: r.both("  %s" % x)
        r.both("Sampel unclassified B (maks 10):")
        for x in unclass_b[:10]: r.both("  %s" % x)

    r.section(4, "MATCHING KANDIDAT A↔B")
    verified_cnt = sum(1 for m in matches.values() if m.get("is_verified"))
    ambiguous_cnt = sum(1 for m in matches.values() if m.get("is_ambiguous"))
    r.both("Total kandidat: %d" % len(matches))
    r.both("  Verified : %d" % verified_cnt)
    r.both("  Ambiguous: %d" % ambiguous_cnt)
    for cat, n in Counter(m["category"] for m in matches.values()).most_common():
        r.both("  %-22s : %d" % (cat, n))

    r.section(5, "RINGKASAN KEPUTUSAN")
    dec_counter = Counter(d["decision"] for d in decisions.values())
    r.both("Total decision records: %d" % len(decisions))
    for d in ALL_DECISIONS:
        r.both("  %-30s : %d" % (d, dec_counter.get(d, 0)))
    r.both("")
    r.both("Override applied: %d | skipped: %d"
           % (overrides_stats["applied"], overrides_stats["skipped"]))
    for cat, n in overrides_stats["by_category"].items():
        r.both("  %s: %d" % (cat, n))

    r.section(6, "MAPPING ISSUES")
    r.both("Total: %d" % len(mapping_issues))
    for issue in mapping_issues:
        r.both("  [%s] id=%s severity=%s action=%s"
               % (issue.get("issue"), issue.get("override_id"),
                  issue.get("severity"), issue.get("action")))
        for k in ("expected_hanzi", "actual", "expected", "resolved_to", "candidate_ids"):
            if k in issue: r.both("    %s: %s" % (k, issue[k]))

    r.section(7, "STRUKTUR TABEL")
    r.both("Tabel A: %d | B: %d"
           % (len(table_structure["tables_a"]), len(table_structure["tables_b"])))
    for t in table_structure["tables_a"] + table_structure["tables_b"]:
        r.both("  [%s] section %d '%s' - %d baris"
               % (t["table_id"], t["section_idx"], trunc(t["section_title"], 40),
                  t["row_count"]))

    r.section(8, "PETA TOPIK (USULAN)")
    r.both(topic_map["disclaimer"])
    r.both("")
    r.both("Section A: %d | B: %d" % (topic_map["total_a"], topic_map["total_b"]))
    r.both("Pasangan cocok: %d" % len(topic_map["matched_pairs"]))
    for p in topic_map["matched_pairs"]:
        r.both("  A[%d] '%s' (%s/%s) <-> B[%d] '%s' (%s/%s) sim=%.2f conf=%s"
               % (p["a_idx"], trunc(p["a_title"], 30), p["a_topic"], p["a_topic_conf"],
                  p["b_idx"], trunc(p["b_title"], 30), p["b_topic"], p["b_topic_conf"],
                  p["similarity"], p["pair_confidence"]))
    r.both("")
    r.both("Section hanya di A: %d" % len(topic_map["only_a"]))
    for x in topic_map["only_a"]:
        r.both("  A[%d] '%s' -> %s (%s)"
               % (x["a_idx"], trunc(x["a_title"], 50), x["topic"], x["confidence"]))
    r.both("Section hanya di B: %d" % len(topic_map["only_b"]))
    for x in topic_map["only_b"]:
        r.both("  B[%d] '%s' -> %s (%s)"
               % (x["b_idx"], trunc(x["b_title"], 50), x["topic"], x["confidence"]))
    r.both("")
    r.both("Perlu review topik (rendah/sedang/konflik): %d" % len(topic_map["needs_review"]))
    for x in topic_map["needs_review"][:30]:
        r.both("  %s" % x)

    r.section(9, "OVERRIDE DETAIL (C.1–C.4)")
    by_cat = defaultdict(list)
    for d in decisions.values():
        if d["override"]: by_cat[d["override_category"]].append(d)
    for cat in sorted(by_cat.keys()):
        r.sub(cat)
        for d in by_cat[cat]:
            r.both("  [%s] -> %s" % (d["id"], d["decision"]))
            r.both("      hanzi                : %s" % d["hanzi"])
            r.both("      identity_confidence  : %s" % d["identity_confidence"])
            r.both("      linguistic_confidence: %s" % d["linguistic_confidence"])
            r.both("      manual_check_required: %s" % d["manual_check_required"])
            r.both("      reason               : %s" % d["reason"])
            r.both("      next_action          : %s" % d["next_action"])

    r.section(10, "DAFTAR PEMERIKSAAN MANUAL")
    r.both("Total: %d" % len(manual_list))
    for d in manual_list[:80]:
        r.both("  [%s] %s - %s" % (d["id"], d["decision"], trunc(d["reason"], 100)))
    if len(manual_list) > 80:
        r.both("  ... (%d lagi; lihat JSON)" % (len(manual_list) - 80))

    r.section(11, "REKONSILIASI UNIT")
    for k, v in reconciliation.items():
        if isinstance(v, list) and len(v) > 10:
            r.both("  %s : %d items (contoh 5)" % (k, len(v)))
            for item in v[:5]: r.both("    - %s" % item)
        else:
            r.both("  %s : %s" % (k, v))
    r.both("")
    if reconciliation["reconciled_ok"]:
        r.both("[OK] Setiap unit unik punya tepat satu keputusan.")
    else:
        r.both("[WARN] Ada gap; lihat missing/extra di atas.")

    # =========== JSON ===========
    r.progress("Menyusun JSON document...")
    json_doc = {
        "audit_metadata": {
            "generated_at": start_ts,
            "script": "audit_rancangan_final_pilar3.py (REVISI FINAL)",
            "purpose": "Decision document - BUKAN pilar_3_best.json",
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
        "prior_reports_analysis": ref_data,
        "inventory": {
            "total_units_a": len(units_a), "total_units_b": len(units_b),
            "decision_units_a": len(du_a), "decision_units_b": len(du_b),
            "units_by_type_a": dict(type_a), "units_by_type_b": dict(type_b),
            "units_a": units_a, "units_b": units_b,
            "coverage_a": cov_a, "coverage_b": cov_b,
            "unclassified_sample_a": unclass_a,
            "unclassified_sample_b": unclass_b,
        },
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
        "decisions": {"distribution": dict(dec_counter),
                       "records": list(decisions.values())},
        "override_verification": {
            "applied_count": overrides_stats["applied"],
            "skipped_count": overrides_stats["skipped"],
            "by_category": overrides_stats["by_category"],
            "mapping_issues": mapping_issues,
        },
        "table_structure": table_structure,
        "topic_map": topic_map,
        "manual_review_list": [
            {"id": d["id"], "decision": d["decision"], "reason": d["reason"],
             "identity_confidence": d["identity_confidence"],
             "linguistic_confidence": d["linguistic_confidence"],
             "next_action": d["next_action"]}
            for d in manual_list
        ],
        "reconciliation": reconciliation,
    }

    r.progress("Menulis JSON + read-back verify...")
    json_ok, json_msg = write_json_verified(json_out_path, json_doc)
    if json_ok:
        r.both("")
        r.both("[OK] JSON ditulis dan read-back verified: %s" % json_out_path)
    else:
        r.both("")
        r.both("[GAGAL] JSON: %s" % json_msg)

    # Final validations
    r.progress("Final validations...")
    final_checks = run_final_validations(
        units_a, units_b, decisions, matches, reconciliation,
        integrity_ok, json_ok, cov_a, cov_b,
        mapping_issues, topic_map, manual_list)
    critical_pass = all(c["pass"] for c in final_checks if c.get("critical"))
    all_pass = all(c["pass"] for c in final_checks)

    # Status akhir 4-level
    audit_teknis_berhasil = integrity_ok and json_ok and critical_pass
    inventaris_lengkap = cov_a["is_complete"] and cov_b["is_complete"]
    keputusan_siap_ditinjau = (audit_teknis_berhasil and inventaris_lengkap
                               and reconciliation["reconciled_ok"]
                               and not any(i.get("severity") == "error"
                                          for i in mapping_issues))
    keputusan_sudah_disetujui_manusia = False  # selalu False

    r.section(12, "FINAL VALIDATIONS")
    for c in final_checks:
        r.both("  [%s] %s%s"
               % ("PASS" if c["pass"] else "FAIL", c["check"],
                  " (info)" if not c.get("critical") else ""))
        if c.get("detail"): r.both("       %s" % c["detail"])
    r.both("")
    r.both("Semua critical checks PASS: %s" % ("YA" if critical_pass else "TIDAK"))

    r.section(13, "STATUS AKHIR (4 LEVEL)")
    r.both("AUDIT TEKNIS BERHASIL              : %s"
           % ("YA" if audit_teknis_berhasil else "TIDAK"))
    r.both("  (SHA256 utuh + JSON read-back + critical technical checks)")
    r.both("INVENTARIS LENGKAP                 : %s"
           % ("YA" if inventaris_lengkap else "TIDAK"))
    r.both("  (semua node terklasifikasi: material/irrelevant, no unclassified)")
    r.both("KEPUTUSAN SIAP DITINJAU            : %s"
           % ("YA" if keputusan_siap_ditinjau else "TIDAK"))
    r.both("  (critical checks PASS + inventory lengkap + no critical mapping error)")
    r.both("KEPUTUSAN SUDAH DISETUJUI MANUSIA  : TIDAK")
    r.both("  (script tidak dapat menilai ini; diperlukan review ahli bahasa)")

    # Rewrite JSON with validations & status
    json_doc["final_validations"] = final_checks
    json_doc["status_akhir"] = {
        "audit_teknis_berhasil": audit_teknis_berhasil,
        "inventaris_lengkap": inventaris_lengkap,
        "keputusan_siap_ditinjau": keputusan_siap_ditinjau,
        "keputusan_sudah_disetujui_manusia": keputusan_sudah_disetujui_manusia,
        "note": "script tidak dapat approve; diperlukan review manusia",
    }
    if json_ok:
        try:
            with json_out_path.open("w", encoding="utf-8") as f:
                json.dump(json_doc, f, ensure_ascii=False, indent=2)
            with json_out_path.open("r", encoding="utf-8") as f:
                _ = json.load(f)
        except Exception as e:
            r.both("[GAGAL] Rewrite JSON: %s" % e)
            json_ok = False

    # CMD summary
    print()
    print("=" * 56)
    print("AUDIT RANCANGAN FINAL PILAR 3")
    print("=" * 56)
    print()
    print("SHA256 & INTEGRITAS:")
    print("- A: %s (%s)" % (sha_a_before[:16]+"...", "OK" if hash_a_ok else "MISMATCH"))
    print("- B: %s (%s)" % (sha_b_before[:16]+"...", "OK" if hash_b_ok else "MISMATCH"))
    print("- Sumber tidak berubah: %s" % ("YA" if integrity_ok else "TIDAK!"))
    print()
    print("INVENTARIS:")
    for label, cov in (("A", cov_a), ("B", cov_b)):
        print("- %s: total_visited=%d classified=%d irrelevant=%d unclassified=%d depth_exc=%d"
              % (label, cov["total_visited"], cov["classified"], cov["irrelevant"],
                 cov["unclassified"], cov["depth_exceeded"]))
        print("     is_complete=%s" % cov["is_complete"])
    print()
    print("MATCHING: %d pairs (verified=%d, ambiguous=%d)"
          % (len(matches),
             sum(1 for m in matches.values() if m.get("is_verified")),
             sum(1 for m in matches.values() if m.get("is_ambiguous"))))
    print()
    print("KEPUTUSAN:")
    for d in ALL_DECISIONS:
        print("- %-30s : %d" % (d, dec_counter.get(d, 0)))
    print()
    print("OVERRIDE: applied=%d skipped=%d"
          % (overrides_stats["applied"], overrides_stats["skipped"]))
    print("MANUAL REVIEW: %d item" % len(manual_list))
    print()
    print("REKONSILIASI: expected=%d actual=%d missing=%d extra=%d -> %s"
          % (reconciliation["expected_decision_count"],
             reconciliation["actual_decision_count"],
             len(reconciliation["missing_decisions"]),
             len(reconciliation["extra_decisions"]),
             "OK" if reconciliation["reconciled_ok"] else "GAP"))
    print()
    print("STATUS AKHIR:")
    print("- AUDIT TEKNIS BERHASIL            : %s" % ("YA" if audit_teknis_berhasil else "TIDAK"))
    print("- INVENTARIS LENGKAP               : %s" % ("YA" if inventaris_lengkap else "TIDAK"))
    print("- KEPUTUSAN SIAP DITINJAU          : %s" % ("YA" if keputusan_siap_ditinjau else "TIDAK"))
    print("- KEPUTUSAN SUDAH DISETUJUI MANUSIA: TIDAK (perlu review ahli)")
    print()
    print("LAPORAN:")
    print("- TXT : %s" % r.path)
    print("- JSON: %s%s" % (json_out_path, "" if json_ok else " (GAGAL!)"))
    print("=" * 56)

    return 0 if (audit_teknis_berhasil and inventaris_lengkap
                 and keputusan_siap_ditinjau) else 3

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
            reporter.both(""); reporter.both(SEP)
            reporter.both("[ERROR TIDAK TERDUGA] %s" % e); reporter.both(SEP)
            reporter.both("Traceback lengkap:")
            for line in tb.splitlines(): reporter.both("  " + line)
            reporter.both(""); reporter.both("Sumber A dan B TIDAK diubah (READ-ONLY).")
        except Exception: pass
        print("\n[FATAL] %s" % e, file=sys.stderr)
        print(tb, file=sys.stderr)
        return 2
    finally:
        if reporter: reporter.close()

if __name__ == "__main__":
    sys.exit(main())