#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
audit_verifikasi_keputusan_pilar3.py — READ ONLY

Verifikasi keputusan audit sebelumnya. TIDAK mengubah sumber maupun laporan lama.

BACA:
  A = C:\\mandarin_app\\data\\pelajaran\\New folder\\pilar_3.json
  B = C:\\mandarin_app\\data\\pelajaran\\New folder\\pilar_3_fixed.json
  prior = C:\\mandarin_app\\audit_keputusan_penggabungan_pilar3.txt (jika ada)

TULIS (satu):
  audit_verifikasi_keputusan_pilar3.txt (nama alternatif bertimestamp bila ada)

TIDAK membuat pilar_3_best.json. TIDAK merge. TIDAK Git. TIDAK internet.
"""

from pathlib import Path
import sys, json, hashlib, re
from collections import defaultdict, Counter
from datetime import datetime

# ================================================================
# KONFIGURASI
# ================================================================
BASE_DIR = Path(r"C:\mandarin_app")
FILE_A = BASE_DIR / "data" / "pelajaran" / "New folder" / "pilar_3.json"
FILE_B = BASE_DIR / "data" / "pelajaran" / "New folder" / "pilar_3_fixed.json"
PRIOR_REPORT = BASE_DIR / "audit_keputusan_penggabungan_pilar3.txt"
BASE_REPORT = BASE_DIR / "audit_verifikasi_keputusan_pilar3.txt"

EXPECTED_SHA_A = "83078d957b25f299f3ccf8219638016c0a7af6c6990bf0242fb742bddf5fb9b2"
EXPECTED_SHA_B = "32d86fdd9836c78f8b46e0e389000662fa2d6351301808e58ecfc7e95c9ffcde"

SEP = "=" * 78
SUB = "-" * 78
MAX_CMD = 180

V_KONFIRMASI = "KONFIRMASI"
V_DIRAGUKAN = "DIRAGUKAN"
V_REFUTED = "REFUTED"
V_BUTUH_AHLI = "BUTUH_AHLI"

D_KA, D_KB, D_KK, D_GK = "PERTAHANKAN_A", "PERTAHANKAN_B", "PERTAHANKAN_KEDUANYA", "GABUNGKAN_KONTEN"
D_PF, D_KH, D_LK, D_TM = "PERBAIKI_SEBELUM_DIGUNAKAN", "KATEGORI_KHUSUS", "LATIHAN_KESALAHAN", "TINJAU_MANUAL"

# Target verifikasi (sesuai spec)
TARGET_LATIHAN_KESALAHAN = [
    ("A-0013", "这张照片"),
    ("A-0084", "两辆公交车来了"),
    ("A-0179", "两箱矿泉水"),
    ("A-0201", "一枚宅男"),
    ("B-0028", "三种颜色"),
]
TARGET_CALON_KESALAHAN_B = [
    ("B-0118", "一个山"),
    ("B-0120", "一个飞机"),
    ("B-0122", "一个树"),
    ("B-0132", "一本纸"),
]
TARGET_TINJAU_MANUAL = [
    ("A-0040", "一个问题"),
    ("A-0097", "一件衣服"),
    ("A-0124", "一包糖"),
]

HANZI_KEYS = ["hanzi", "汉字", "漢字", "aksara", "karakter", "mandarin", "zh", "chinese", "teks_mandarin"]
PINYIN_KEYS = ["pinyin", "pīnyīn", "pin_yin", "pronunciation", "cara_baca", "baca", "bacaan", "romanisasi", "latin"]
ARTI_KEYS = ["arti", "meaning", "arti_indonesia", "terjemahan", "translate", "translation", "indonesia", "makna", "id"]
CATATAN_KEYS = ["catatan", "penjelasan", "note", "notes", "keterangan", "usage", "penggunaan", "info", "komentar", "tips"]
TITLE_KEYS = ["judul", "title", "nama", "heading", "name", "topik", "topic"]
SECTION_KEYS = ["bagian", "sections", "daftar_bagian", "materi", "section", "bab", "units", "unit"]

# Marker
STRONG_ERROR = ["salah", "kesalahan", "keliru", "tidak benar", "wrong", "error", "❌", "✗", "×"]
CORRECTION_HINT = ["seharusnya", "sebaiknya", "yang benar", "bentuk yang benar",
                   "correct", "should be", "→", "->", "diganti"]
NEGATION_HINT = ["bukan kesalahan", "tidak salah", "bukan salah",
                 "bukan berarti salah", "bukan contoh salah", "bukan bentuk salah"]
CONTEXT_ERROR_HINT = ["kesalahan umum", "kesalahan yang sering", "sering salah",
                      "umum terjadi", "koreksi"]
# KREATIF_HINT: penanda slang/kiasan/kreativitas (BUKAN kesalahan)
KREATIF_HINT = ["kreatif", "internet", "slang", "bercanda", "imut", "playful",
                "gaul", "metaforis", "metafora", "humor", "ironis", "genit",
                "bukan bentuk netral", "bukan bentuk baku", "bukan bentuk standar",
                "penggunaan kreatif"]

# Numerals + demonstratif untuk deteksi 量词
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

HANZI_RE = re.compile(r"[\u3400-\u4dbf\u4e00-\u9fff\uf900-\ufaff]")
HTML_RE = re.compile(r"<[^>]+>")

# ================================================================
# UTIL
# ================================================================
def strip_html(s):
    if not isinstance(s, str):
        return s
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

def resolve_report_path(base):
    if not base.exists(): return base, False
    stamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    root, ext = base.stem, base.suffix or ".txt"
    n = 0
    while n < 500:
        sfx = "" if n == 0 else "_%d" % n
        cand = base.parent / ("%s_%s%s%s" % (root, stamp, sfx, ext))
        if not cand.exists(): return cand, True
        n += 1
    raise RuntimeError("Tidak bisa menentukan nama laporan alternatif")

# ================================================================
# INVENTARIS (identik dengan prior)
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
    for k in ("baris", "rows", "data_tabel", "tabel_data"):
        v = node.get(k)
        if isinstance(v, list) and v:
            if any(h in node for h in ("header", "kolom", "columns", "header_tabel")) or \
               "tabel" in str(node.get("tipe", "")).lower(): return True
    return False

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

def walk_section(node, path, section_idx, section_title, source, counter, units):
    if isinstance(node, dict):
        ex = extract_example(node)
        if ex:
            counter[0] += 1
            raw = " | ".join(x for x in (ex["hanzi"], ex["pinyin"], ex["arti"], ex["catatan"]) if x)
            units.append(make_unit("EXAMPLE", path, section_idx, section_title, source,
                                   counter[0], raw_text=raw, hanzi=ex["hanzi"],
                                   pinyin=ex["pinyin"], arti=ex["arti"], catatan=ex["catatan"]))
            return
        if is_table(node):
            counter[0] += 1
            units.append(make_unit("TABLE", path, section_idx, section_title, source, counter[0],
                                   raw_text=trunc(strip_html(str(node)), 300)))
            rows = node.get("baris") or node.get("rows") or []
            for i, row in enumerate(rows):
                counter[0] += 1
                units.append(make_unit("TABLE_ROW", path + ("rows", i), section_idx,
                                       section_title, source, counter[0],
                                       raw_text=trunc(strip_html(str(row)), 200),
                                       meta={"parent_path": path_to_str(path)}))
            for k, v in node.items():
                if k in ("baris", "rows", "header", "kolom", "columns", "header_tabel"): continue
                walk_section(v, path + (k,), section_idx, section_title, source, counter, units)
            return
        for k, v in node.items():
            kl = str(k).lower()
            if isinstance(v, str) and v.strip() and v.strip() != section_title:
                utype = None
                if any(x in kl for x in ("rumus", "pola", "formula")): utype = "FORMULA"
                elif any(x in kl for x in ("peringatan", "warning", "hati")): utype = "WARNING"
                elif any(x in kl for x in ("catatan", "note", "keterangan", "penjelasan")): utype = "NOTE"
                if utype:
                    counter[0] += 1
                    units.append(make_unit(utype, path + (k,), section_idx, section_title,
                                           source, counter[0], raw_text=strip_html(v.strip())))
                    continue
            walk_section(v, path + (k,), section_idx, section_title, source, counter, units)
    elif isinstance(node, list):
        for i, item in enumerate(node):
            walk_section(item, path + (i,), section_idx, section_title, source, counter, units)
    elif isinstance(node, str):
        s = strip_html(node.strip())
        if not s or s == section_title: return
        if len(s) > 50 or HANZI_RE.search(s):
            utype = "PARAGRAPH" if len(s) > 200 else "TEXT"
            counter[0] += 1
            units.append(make_unit(utype, path, section_idx, section_title, source, counter[0], raw_text=s))

def build_inventory(data, source):
    units = []; counter = [0]
    if isinstance(data, dict):
        for k in ("judul", "title", "ringkasan", "summary", "deskripsi"):
            v = data.get(k)
            if isinstance(v, str) and v.strip():
                counter[0] += 1
                units.append(make_unit("META", (k,), 0, "(root metadata)", source, counter[0],
                                       raw_text=strip_html(v.strip())))
    sections, prefix = find_sections_root(data)
    if sections:
        for i, sec in enumerate(sections):
            title = get_title(sec)
            counter[0] += 1
            units.append(make_unit("HEADING", prefix + (i,), i + 1, title, source, counter[0], raw_text=title))
            walk_section(sec, prefix + (i,), i + 1, title, source, counter, units)
    else:
        walk_section(data, (), 0, "(root)", source, counter, units)
    return units

# ================================================================
# KONTEKS
# ================================================================
def walk_path(data, path_tuple):
    node = data
    for p in path_tuple:
        try:
            if isinstance(p, int):
                if not isinstance(node, list) or p >= len(node): return None
                node = node[p]
            else:
                if not isinstance(node, dict) or p not in node: return None
                node = node[p]
        except Exception:
            return None
    return node

def get_section_node(data, unit):
    sections, _ = find_sections_root(data)
    idx = unit["section_idx"]
    if 1 <= idx <= len(sections): return sections[idx - 1]
    return None

def context_text(node, max_depth=4, depth=0):
    if depth > max_depth: return []
    out = []
    if isinstance(node, str):
        out.append(strip_html(node))
    elif isinstance(node, dict):
        for k, v in node.items():
            if k in ("__path__",): continue
            out.extend(context_text(v, max_depth, depth + 1))
    elif isinstance(node, list):
        for v in node:
            out.extend(context_text(v, max_depth, depth + 1))
    return out

# ================================================================
# SCAN MARKER
# ================================================================
def scan_error_evidence(texts):
    joined = " ".join(t for t in texts if isinstance(t, str))
    low = joined.lower()
    direct = [m for m in STRONG_ERROR if m in low]
    correction = [m for m in CORRECTION_HINT if m in low]
    negation = [m for m in NEGATION_HINT if m in low]
    ctx = [m for m in CONTEXT_ERROR_HINT if m in low]
    return {"direct": direct, "correction": correction, "negation": negation,
            "context_hint": ctx, "has_direct": bool(direct), "has_correction": bool(correction),
            "has_negation": bool(negation), "has_context": bool(ctx)}

def scan_kreatif_hint(catatan):
    if not isinstance(catatan, str): return []
    low = catatan.lower()
    return [m for m in KREATIF_HINT if m in low]

# ================================================================
# 量词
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
    out = {"all": uses, "strong": [], "soft": [], "correct": [], "creative": []}
    for u in uses:
        lc, noun = u["liangci"], u["noun"]
        if not noun: continue
        if (lc, noun) in WRONG_LIANGCI:
            out["strong"].append({**u, "correct": WRONG_LIANGCI[(lc, noun)],
                                  "reason": "'%s' + '%s' tidak lazim; sebaiknya %s" % (lc, noun, WRONG_LIANGCI[(lc, noun)])})
        elif noun in CORRECT_LIANGCI:
            if lc in CORRECT_LIANGCI[noun]:
                out["correct"].append({**u, "reason": "sesuai"})
            else:
                out["soft"].append({**u, "suggested": CORRECT_LIANGCI[noun],
                                    "reason": "'%s' kurang lazim untuk '%s'; lazimnya %s" % (lc, noun, "/".join(CORRECT_LIANGCI[noun]))})
    for sn in SPECIAL_NOUNS:
        if sn in (hanzi or ""): out["creative"].append(sn)
    return out

# ================================================================
# KLASIFIKASI TERJEMAHAN
# ================================================================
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
        return "VARIASI_LINGKUP", "satu sisi menyebut alternatif ('atau'), jac=%.2f" % jac
    if jac >= 0.5 and len(extra_a) + len(extra_b) <= 2:
        return "VARIASI_REDAKSI", "overlap tinggi (jac=%.2f); extra A=%s B=%s" % (jac, list(extra_a), list(extra_b))
    if jac >= 0.4: return "VARIASI_LINGKUP", "overlap sebagian, jac=%.2f" % jac
    return "PERBEDAAN_MAKNA", "overlap rendah, jac=%.2f" % jac

# ================================================================
# KLASIFIKASI UNIT (untuk rekonstruksi keputusan lama)
# ================================================================
def classify_unit(unit):
    if unit["unit_type"] != "EXAMPLE": return
    h = unit["hanzi"]; c = unit["catatan"]; meta = unit["meta"]
    meta["is_special"] = any(sn in h for sn in SPECIAL_NOUNS)
    meta["has_error_label"] = any(m in c.lower() for m in STRONG_ERROR)
    meta["lc_audit"] = analyze_liangci(h)
    meta["category"] = "DASAR"
    if meta["is_special"]: meta["category"] = "KHUSUS"
    elif meta["has_error_label"] and (meta["lc_audit"]["strong"] or meta["lc_audit"]["soft"]):
        meta["category"] = "KESALAHAN_DISENGAJA"
    elif meta["lc_audit"]["strong"]: meta["category"] = "CALON_KESALAHAN"
    elif meta["lc_audit"]["creative"]: meta["category"] = "KHUSUS"

# ================================================================
# MATCHING & DECISION (rekonstruksi)
# ================================================================
def match_units(units_a, units_b):
    b_by_hash = defaultdict(list); b_by_key = defaultdict(list)
    b_by_hanzi = defaultdict(list); b_by_sec = defaultdict(list)
    for b in units_b:
        b_by_hash[b["content_hash"]].append(b)
        if b["hanzi"]:
            b_by_key[(b["hanzi"], b["pinyin"], b["arti"], b["catatan"])].append(b)
            b_by_hanzi[b["hanzi"]].append(b)
            b_by_sec[(b["section_idx"], b["hanzi"])].append(b)
    used = set(); matches = {}
    for a in units_a:
        if a["id"] in matches: continue
        cands = [b for b in b_by_hash.get(a["content_hash"], []) if b["id"] not in used]
        if cands: used.add(cands[0]["id"]); matches[a["id"]] = (cands[0]["id"], 1.0, "exact_hash")
    for a in units_a:
        if a["id"] in matches or not a["hanzi"]: continue
        key = (a["hanzi"], a["pinyin"], a["arti"], a["catatan"])
        cands = [b for b in b_by_key.get(key, []) if b["id"] not in used]
        if cands: used.add(cands[0]["id"]); matches[a["id"]] = (cands[0]["id"], 0.99, "exact_fields")
    for a in units_a:
        if a["id"] in matches or not a["hanzi"]: continue
        cands = [b for b in b_by_sec.get((a["section_idx"], a["hanzi"]), []) if b["id"] not in used]
        if cands: used.add(cands[0]["id"]); matches[a["id"]] = (cands[0]["id"], 0.9, "same_section_hanzi")
    for a in units_a:
        if a["id"] in matches or not a["hanzi"]: continue
        cands = [b for b in b_by_hanzi.get(a["hanzi"], []) if b["id"] not in used]
        if cands: used.add(cands[0]["id"]); matches[a["id"]] = (cands[0]["id"], 0.8, "same_hanzi_diff_section")
    b_texts = [b for b in units_b if b["unit_type"] in ("TEXT","PARAGRAPH","META","NOTE","FORMULA","WARNING") and b["id"] not in used]
    for a in units_a:
        if a["id"] in matches: continue
        if a["unit_type"] not in ("TEXT","PARAGRAPH","META","NOTE","FORMULA","WARNING"): continue
        best, bsim = None, 0.0
        for b in b_texts:
            if b["id"] in used: continue
            s = text_similar(a["raw_text"], b["raw_text"])
            if s > bsim: bsim = s; best = b
        if best and bsim >= 0.5:
            used.add(best["id"]); matches[a["id"]] = (best["id"], bsim, "text_similar")
    return matches

def decide(unit, match_info, matched_unit):
    ut = unit["unit_type"]; meta = unit["meta"] or {}
    if not match_info:
        if ut == "EXAMPLE":
            if meta.get("has_error_label"): return D_LK, "label kesalahan di catatan"
            if meta.get("is_special"): return D_KH, "slang/kiasan"
            if meta.get("lc_audit", {}).get("strong"): return D_PF, "量词 salah tanpa label"
        return D_KA if unit["source"] == "A" else D_KB, "hanya di %s" % unit["source"]
    b_id, sim, mt = match_info
    if mt == "exact_hash": return D_KK, "identik", False
    if ut == "EXAMPLE" and matched_unit and matched_unit["unit_type"] == "EXAMPLE":
        if unit["pinyin"] != matched_unit["pinyin"] and unit["pinyin"] and matched_unit["pinyin"]:
            return D_TM, "pinyin berbeda", True
        if unit["arti"] != matched_unit["arti"] and unit["arti"] and matched_unit["arti"]:
            cls, note = classify_translation(unit["arti"], matched_unit["arti"])
            if cls == "VARIASI_REDAKSI": return D_KK, "variasi redaksi", False
            return D_TM, "%s: %s" % (cls, note), True
        if unit["catatan"] != matched_unit["catatan"]:
            return D_GK, "catatan berbeda", False
    if ut in ("TEXT","PARAGRAPH","META","NOTE","FORMULA","WARNING"):
        la, lb = len(unit["raw_text"]), len(matched_unit["raw_text"])
        if lb > la * 1.3: return D_KB, "B lebih lengkap", False
        if la > lb * 1.3: return D_KA, "A lebih lengkap", False
        if sim >= 0.85: return D_KK, "konten sebanding", False
        return D_GK, "beda signifikan; gabungkan", False
    return D_TM, "perlu penilaian", True

# ================================================================
# VERIFIKASI TARGET
# ================================================================
def resolve_unit(units, id_str, hanzi_hint):
    for u in units:
        if u["id"] == id_str: return u, "direct_id"
    cands = [u for u in units if u["unit_type"] == "EXAMPLE"
             and hanzi_hint and hanzi_hint in (u.get("hanzi") or "")]
    if cands: return cands[0], "hanzi_fallback"
    return None, "not_found"

def verify_latihan_kesalahan(unit, data, r):
    ctx_node = get_section_node(data, unit)
    ctx_texts = []
    if ctx_node is not None: ctx_texts.extend(context_text(ctx_node, max_depth=3))
    evidence = scan_error_evidence(ctx_texts)  # HANYA dari section context
    # Marker dari catatan sendiri (terpisah, lebih kuat)
    own_evidence = scan_error_evidence([unit["catatan"]])
    kreatif_hits = scan_kreatif_hint(unit["catatan"])

    lc = analyze_liangci(unit["hanzi"])
    verdict = V_BUTUH_AHLI; reason = ""

    if own_evidence["has_negation"] or evidence["has_negation"]:
        verdict = V_REFUTED; reason = "Konteks/catatan menyatakan BUKAN kesalahan."
    elif own_evidence["has_direct"] and own_evidence["has_correction"]:
        verdict = V_KONFIRMASI; reason = "Catatan sendiri sebut 'salah' + koreksi."
    elif own_evidence["has_direct"]:
        if lc["strong"]: verdict = V_KONFIRMASI; reason = "Catatan sebut salah + 量词 tidak lazim."
        else: verdict = V_BUTUH_AHLI; reason = "Catatan sebut salah tapi 量词 terlihat wajar."
    elif kreatif_hits:
        verdict = V_REFUTED
        reason = "Catatan menyebut pemakaian kreatif/internet (%s) — bukan kesalahan tata bahasa; usul KATEGORI_KHUSUS." % ", ".join(kreatif_hits[:2])
    elif unit["meta"].get("is_special"):
        verdict = V_REFUTED
        reason = "Slang/kiasan — bukan kesalahan tata bahasa; usul KATEGORI_KHUSUS."
    elif lc["correct"] and not lc["strong"]:
        verdict = V_REFUTED
        reason = "量词 sesuai; tidak ada bukti kesalahan di catatan atau section."
    elif lc["soft"]:
        verdict = V_BUTUH_AHLI; reason = "量词 kurang lazim tapi konteks tidak jelas."
    else:
        verdict = V_BUTUH_AHLI; reason = "Bukti tidak cukup untuk konfirmasi atau tolak."

    r.file("  ID        : %s" % unit["id"])
    r.file("  path      : %s" % unit["path"])
    r.file("  section   : %s" % unit["section_title"])
    r.file("  hanzi     : %s" % unit["hanzi"])
    r.file("  pinyin    : %s" % unit["pinyin"])
    r.file("  arti      : %s" % unit["arti"])
    r.file("  catatan   : %s" % (unit["catatan"] or "(kosong)"))
    r.file("  node asli :")
    for line in json.dumps(walk_path(data, unit["_path_tuple"]), ensure_ascii=False, indent=2).splitlines():
        r.file("    " + line)
    r.file("  marker catatan : direct=%s correction=%s negation=%s kreatif=%s"
           % (own_evidence["direct"], own_evidence["correction"],
              own_evidence["negation"], kreatif_hits))
    r.file("  marker section : direct=%s correction=%s context=%s"
           % (evidence["direct"], evidence["correction"], evidence["context_hint"]))
    r.file("  量词 uses :")
    for u in lc["all"]:
        tag = "correct" if any(c["raw"] == u["raw"] for c in lc["correct"]) else \
              ("strong" if any(s["raw"] == u["raw"] for s in lc["strong"]) else
               ("soft" if any(s["raw"] == u["raw"] for s in lc["soft"]) else "other"))
        r.file("    - %s [%s]" % (u["raw"], tag))
    if lc["creative"]:
        r.file("  kreatif   : %s" % ", ".join(lc["creative"]))
    r.file("  VERDICT   : %s — %s" % (verdict, reason))
    if verdict == V_REFUTED:
        if kreatif_hits or unit["meta"].get("is_special"):
            r.file("  USUL      : ubah ke %s" % D_KH)
        else:
            r.file("  USUL      : ubah ke PERTAHANKAN_%s" % unit["source"])
    elif verdict == V_KONFIRMASI:
        r.file("  USUL      : pertahankan %s" % D_LK)
    else:
        r.file("  USUL      : %s" % D_TM)
    r.file("")
    return verdict

def verify_candidate_error(unit, data, r):
    ctx_node = get_section_node(data, unit)
    ctx_texts = []
    if ctx_node is not None: ctx_texts.extend(context_text(ctx_node, max_depth=3))
    evidence = scan_error_evidence(ctx_texts)
    own_evidence = scan_error_evidence([unit["catatan"]])
    kreatif_hits = scan_kreatif_hint(unit["catatan"])
    lc = analyze_liangci(unit["hanzi"])

    verdict = V_BUTUH_AHLI; reason = ""; recommended = D_TM

    if kreatif_hits or unit["meta"].get("is_special"):
        verdict = V_REFUTED
        reason = "Konteks kreatif/slang; bukan kesalahan tata bahasa."
        recommended = D_KH
    elif lc["strong"]:
        if own_evidence["has_direct"] and own_evidence["has_correction"]:
            verdict = V_KONFIRMASI; reason = "Bentuk salah + catatan sendiri memberi koreksi."
            recommended = D_LK
        elif own_evidence["has_direct"]:
            verdict = V_KONFIRMASI; reason = "Bentuk salah + catatan menandai."
            recommended = D_LK
        elif evidence["has_context"]:
            verdict = V_KONFIRMASI; reason = "Bentuk salah + section bertema kesalahan."
            recommended = D_LK
        else:
            verdict = V_DIRAGUKAN
            reason = "Bentuk tidak lazim, tanpa label kesalahan eksplisit — sebaiknya diperbaiki."
            recommended = D_PF
    elif lc["soft"]:
        verdict = V_DIRAGUKAN
        reason = "量词 kurang lazim; konteks tidak jelas."
        recommended = D_TM
    elif lc["correct"]:
        verdict = V_REFUTED
        reason = "Bentuk sebenarnya lazim; bukan kesalahan."
        recommended = D_KK
    else:
        verdict = V_BUTUH_AHLI; reason = "Tidak dapat dipastikan; noun di luar peta."

    r.file("  ID        : %s" % unit["id"])
    r.file("  path      : %s" % unit["path"])
    r.file("  hanzi     : %s" % unit["hanzi"])
    r.file("  pinyin    : %s" % unit["pinyin"])
    r.file("  arti      : %s" % unit["arti"])
    r.file("  catatan   : %s" % (unit["catatan"] or "(kosong)"))
    r.file("  section   : %s" % unit["section_title"])
    r.file("  node asli :")
    for line in json.dumps(walk_path(data, unit["_path_tuple"]), ensure_ascii=False, indent=2).splitlines():
        r.file("    " + line)
    r.file("  量词 uses :")
    for u in lc["all"]:
        tag = "strong" if any(s["raw"] == u["raw"] for s in lc["strong"]) else \
              ("soft" if any(s["raw"] == u["raw"] for s in lc["soft"]) else "correct/other")
        r.file("    - %s [%s]" % (u["raw"], tag))
    r.file("  marker catatan : direct=%s correction=%s" % (own_evidence["direct"], own_evidence["correction"]))
    r.file("  marker section : direct=%s context=%s" % (evidence["direct"], evidence["context_hint"]))
    r.file("  VERDICT   : %s — %s" % (verdict, reason))
    r.file("  USUL      : %s" % recommended)
    r.file("")
    return verdict, recommended

def verify_tinjau_manual(unit_a, unit_b, data_a, data_b, r):
    a_cls, a_note = classify_translation(unit_a["arti"], unit_b["arti"] if unit_b else "")
    p_diff = unit_b is not None and unit_a["pinyin"] != unit_b["pinyin"]

    verdict = V_DIRAGUKAN; reason = ""; recommended = D_TM

    if a_cls == "IDENTIK":
        verdict = V_REFUTED; reason = "Arti identik; keputusan TINJAU_MANUAL keliru."
        recommended = D_KK
    elif a_cls == "VARIASI_REDAKSI":
        verdict = V_REFUTED; reason = "Variasi redaksi, bukan perbedaan makna: %s" % a_note
        recommended = D_KK
    elif a_cls == "VARIASI_LINGKUP":
        verdict = V_DIRAGUKAN
        reason = "Variasi cakupan: %s. Satu versi lebih luas, yang lain lebih sempit — keduanya bisa dipertahankan." % a_note
        recommended = D_KK
    elif a_cls == "PERBEDAAN_MAKNA":
        verdict = V_KONFIRMASI; reason = "Perbedaan makna substantif: %s" % a_note
        recommended = D_TM
    else:
        verdict = V_BUTUH_AHLI; reason = "Tidak bisa diklasifikasi otomatis: %s" % a_note
        recommended = D_TM

    if p_diff:
        verdict = V_BUTUH_AHLI; reason += " | pinyin juga berbeda."

    r.file("  ID A      : %s" % unit_a["id"])
    r.file("  ID B      : %s" % (unit_b["id"] if unit_b else "(tidak ada)"))
    r.file("  hanzi     : %s" % unit_a["hanzi"])
    r.file("  pinyin A  : %s" % unit_a["pinyin"])
    r.file("  pinyin B  : %s" % (unit_b["pinyin"] if unit_b else "-"))
    r.file("  arti A    : %s" % unit_a["arti"])
    r.file("  arti B    : %s" % (unit_b["arti"] if unit_b else "-"))
    r.file("  catatan A : %s" % (unit_a["catatan"] or "(kosong)"))
    r.file("  catatan B : %s" % ((unit_b["catatan"] if unit_b else "") or "(kosong)"))
    r.file("  klasifikasi: %s (%s)" % (a_cls, a_note))
    r.file("  VERDICT   : %s — %s" % (verdict, reason))
    r.file("  USUL      : %s" % recommended)
    r.file("")
    return verdict, recommended

def verify_merge_decision(unit_a, unit_b, r):
    unique_a, unique_b = [], []
    for field in ("pinyin", "arti", "catatan"):
        va = unit_a.get(field, "").strip(); vb = unit_b.get(field, "").strip()
        if va != vb:
            if va: unique_a.append("%s: %s" % (field, trunc(va, 80)))
            if vb: unique_b.append("%s: %s" % (field, trunc(vb, 80)))
    same_section = unit_a["section_title"] == unit_b["section_title"]

    verdict = V_DIRAGUKAN; reason = ""; recommended = D_GK

    if not unique_a and not unique_b:
        verdict = V_REFUTED; reason = "Konten identik; keputusan GABUNGKAN_KONTEN keliru."
        recommended = D_KK
    elif not same_section and (unique_a or unique_b):
        verdict = V_DIRAGUKAN
        reason = "Section berbeda; bisa jadi konteks pengajaran berbeda → PERTAHANKAN_KEDUANYA lebih aman."
        recommended = D_KK
    elif unique_a and unique_b:
        verdict = V_KONFIRMASI; reason = "Keduanya punya info unik; penggabungan masuk akal."
        recommended = D_GK
    elif unique_a or unique_b:
        longer = "A" if unique_a else "B"
        verdict = V_KONFIRMASI
        reason = "Satu sisi lebih lengkap; PERTAHANKAN_%s bisa lebih tepat." % longer
        recommended = D_KA if longer == "A" else D_KB

    r.file("  A : [%s] %s | pinyin=%s | arti=%s"
           % (unit_a["id"], unit_a["hanzi"], unit_a["pinyin"], trunc(unit_a["arti"], 100)))
    r.file("      catatan: %s" % (unit_a["catatan"] or "(kosong)"))
    r.file("      section: %s | path: %s" % (unit_a["section_title"], unit_a["path"]))
    r.file("  B : [%s] %s | pinyin=%s | arti=%s"
           % (unit_b["id"], unit_b["hanzi"], unit_b["pinyin"], trunc(unit_b["arti"], 100)))
    r.file("      catatan: %s" % (unit_b["catatan"] or "(kosong)"))
    r.file("      section: %s | path: %s" % (unit_b["section_title"], unit_b["path"]))
    if unique_a: r.file("  unik di A: %s" % " | ".join(unique_a))
    if unique_b: r.file("  unik di B: %s" % " | ".join(unique_b))
    r.file("  section sama: %s" % ("YA" if same_section else "TIDAK"))
    r.file("  VERDICT   : %s — %s" % (verdict, reason))
    r.file("  USUL      : %s" % recommended)
    r.file("")
    return verdict, recommended

def verify_matched_pair(unit_a, unit_b, match_type, sim, r):
    if match_type == "exact_hash": cat = "DUPLIKASI_PERSIS"
    elif match_type == "exact_fields": cat = "DUPLIKASI_FIELDS"
    elif unit_a["unit_type"] == "EXAMPLE" and unit_b["unit_type"] == "EXAMPLE":
        if unit_a["pinyin"] != unit_b["pinyin"]: cat = "BEDA_PINYIN"
        elif classify_translation(unit_a["arti"], unit_b["arti"])[0] == "PERBEDAAN_MAKNA": cat = "BEDA_MAKNA"
        elif unit_a["arti"] != unit_b["arti"]: cat = "VARIASI_REDAKSI"
        elif unit_a["catatan"] != unit_b["catatan"]: cat = "BEDA_CATATAN"
        else: cat = "IDENTIK_SEMUA_FIELD"
    elif unit_a["section_idx"] != unit_b["section_idx"]: cat = "KONTEKS_SECTION_BERBEDA"
    else: cat = "MATCH_LAINNYA"

    r.file("  A=[%s] B=[%s] | match=%s sim=%.2f | kategori=%s"
           % (unit_a["id"], unit_b["id"], match_type, sim, cat))
    r.file("      A: %s | %s | %s" % (trunc(unit_a["hanzi"] or unit_a["raw_text"], 60),
                                       trunc(unit_a["pinyin"], 30), trunc(unit_a["arti"], 60)))
    r.file("      B: %s | %s | %s" % (trunc(unit_b["hanzi"] or unit_b["raw_text"], 60),
                                       trunc(unit_b["pinyin"], 30), trunc(unit_b["arti"], 60)))
    return cat

# ================================================================
# TABEL & SECTION
# ================================================================
def audit_tables(units_a, units_b, decisions, r):
    findings = []
    for label, units in (("A", units_a), ("B", units_b)):
        tables = [u for u in units if u["unit_type"] == "TABLE"]
        rows = [u for u in units if u["unit_type"] == "TABLE_ROW"]
        rows_by_parent = defaultdict(list)
        for row in rows:
            pp = row["meta"].get("parent_path")
            if pp: rows_by_parent[pp].append(row)
        for t in tables:
            t_rows = rows_by_parent.get(t["path"], [])
            t_dec = decisions.get(t["id"], (None,))[0]
            row_decs = set(decisions.get(rw["id"], (None,))[0] for rw in t_rows)
            inconsistent = len(row_decs) > 1 or (t_dec and t_dec not in row_decs)
            if inconsistent:
                findings.append({"label": label, "table": t, "rows": t_rows,
                                 "t_dec": t_dec, "row_decs": row_decs})
        r.both("Versi %s: %d tabel, %d baris, %d grup" % (label, len(tables), len(rows), len(rows_by_parent)))

    r.both("")
    r.both("Temuan inkonsistensi keputusan tabel↔baris: %d" % len(findings))
    for f in findings:
        r.file("  [%s] tabel %s → keputusan=%s | baris=%s"
               % (f["label"], f["table"]["path"], f["t_dec"], f["row_decs"]))
        r.file("      risiko: baris dimasukkan dua kali jika keduanya diambil.")
    r.both("")
    r.both("Rekomendasi: pilih SATU strategi konsisten — (1) ambil tabel utuh, ATAU")
    r.both("(2) ambil baris terpisah tanpa objek tabel induk. Jangan campur.")

def audit_section_map(units_a, units_b, data_a, data_b, r):
    secs_a, _ = find_sections_root(data_a); secs_b, _ = find_sections_root(data_b)
    titles_a = [get_title(s) for s in secs_a]; titles_b = [get_title(s) for s in secs_b]
    r.both("Total section A: %d | B: %d" % (len(titles_a), len(titles_b)))
    r.both("")
    matched_a, matched_b = set(), set(); pairs = []
    for ia, ta in enumerate(titles_a, 1):
        best_ib, best_sim = None, 0.0
        for ib, tb in enumerate(titles_b, 1):
            if ib in matched_b: continue
            sim = text_similar(ta, tb)
            if sim > best_sim: best_sim = sim; best_ib = ib
        if best_ib and best_sim >= 0.6:
            matched_a.add(ia); matched_b.add(best_ib)
            pairs.append((ia, ta, best_ib, titles_b[best_ib - 1], best_sim))
    r.both("Pasangan section cocok (sim≥0.6): %d" % len(pairs))
    for ia, ta, ib, tb, sim in pairs:
        r.file("  A[%d] %s ↔ B[%d] %s (sim=%.2f)" % (ia, trunc(ta, 50), ib, trunc(tb, 50), sim))
    r.both("")
    r.both("Section hanya di A:")
    for i, t in enumerate(titles_a, 1):
        if i not in matched_a: r.file("  - A[%d] %s" % (i, trunc(t, 80)))
    r.both("Section hanya di B:")
    for i, t in enumerate(titles_b, 1):
        if i not in matched_b: r.file("  - B[%d] %s" % (i, trunc(t, 80)))
    r.both("")
    r.both("Rekomendasi: kelompokkan section berdasarkan PETA DI ATAS, bukan nomor urut.")

# ================================================================
# MAIN
# ================================================================
def run_audit(r):
    r.both(SEP); r.both("VERIFIKASI KEPUTUSAN AUDIT PILAR 3")
    r.both("Waktu: %s" % datetime.now().strftime("%Y-%m-%d %H:%M:%S"))
    r.both(SEP)
    r.both("File A : %s" % FILE_A); r.both("File B : %s" % FILE_B)
    r.both("Laporan: %s" % r.path); r.both("")

    for p, l in ((FILE_A, "A"), (FILE_B, "B")):
        if not p.is_file():
            r.both("[GAGAL] File %s tidak ditemukan: %s" % (l, p)); return 1

    r.progress("SHA256 sebelum...")
    sha_a_before, sha_b_before = sha256_file(FILE_A), sha256_file(FILE_B)
    r.progress("Membaca JSON...")
    data_a, err = load_json(FILE_A)
    if err: r.both("[GAGAL] A: %s" % err); return 1
    data_b, err = load_json(FILE_B)
    if err: r.both("[GAGAL] B: %s" % err); return 1

    r.progress("Rekonstruksi inventaris (ID identik dengan audit sebelumnya)...")
    units_a = build_inventory(data_a, "A"); units_b = build_inventory(data_b, "B")
    for u in units_a + units_b: classify_unit(u)

    r.progress("Matching A↔B...")
    matches = match_units(units_a, units_b)
    b_by_id = {b["id"]: b for b in units_b}; a_by_id = {a["id"]: a for a in units_a}

    r.progress("Rekonstruksi keputusan lama...")
    decisions = {}; matched_b = set()
    for a in units_a:
        m = matches.get(a["id"]); mb = None
        if m: mb = b_by_id.get(m[0]); matched_b.add(m[0])
        dec, reason, manual = decide(a, m, mb)
        decisions[a["id"]] = (dec, reason, manual, m[0] if m else None)
    for b in units_b:
        if b["id"] in matched_b: continue
        dec, reason, manual = decide(b, None, None)
        decisions[b["id"]] = (dec, reason, manual, None)

    # ===== 1. INTEGRITAS =====
    r.section(1, "INTEGRITAS SUMBER")
    r.both("File A : %s" % FILE_A)
    r.both("  SHA256 : %s" % sha_a_before)
    r.both("  ukuran : %d byte" % FILE_A.stat().st_size)
    r.both("  acuan  : %s" % EXPECTED_SHA_A)
    r.both("  cocok  : %s" % ("YA" if sha_a_before == EXPECTED_SHA_A else "TIDAK"))
    r.both("File B : %s" % FILE_B)
    r.both("  SHA256 : %s" % sha_b_before)
    r.both("  ukuran : %d byte" % FILE_B.stat().st_size)
    r.both("  acuan  : %s" % EXPECTED_SHA_B)
    r.both("  cocok  : %s" % ("YA" if sha_b_before == EXPECTED_SHA_B else "TIDAK"))
    r.both("")
    r.both("Unit A: %d | Unit B: %d | matched: %d" % (len(units_a), len(units_b), len(matches)))
    r.both("Laporan audit sebelumnya: %s" % ("ADA (read-only)" if PRIOR_REPORT.exists() else "TIDAK ADA — verifikasi tetap jalan"))
    r.both("CATATAN: keputusan lama direkonstruksi dari logika identik dengan audit")
    r.both("sebelumnya. Jika laporan lama berisi keputusan berbeda, gunakan laporan")
    r.both("lama sebagai referensi primer; script ini independen.")

    # ===== 2. LATIHAN_KESALAHAN =====
    r.section(2, "VERIFIKASI 5 LATIHAN_KESALAHAN YANG DIMINTA")
    verdicts_lk = {}
    for id_str, hanzi in TARGET_LATIHAN_KESALAHAN:
        source_units = units_a if id_str.startswith("A") else units_b
        source_data = data_a if id_str.startswith("A") else data_b
        unit, how = resolve_unit(source_units, id_str, hanzi)
        r.sub("Target %s (%s) — resolve: %s" % (id_str, hanzi, how))
        if unit is None:
            r.both("  TIDAK DITEMUKAN (ID maupun hanzi).")
            verdicts_lk[id_str] = (V_REFUTED, "not_found")
            r.both(""); continue
        prior = decisions.get(unit["id"], ("?",))[0]
        r.both("  keputusan lama (rekonstruksi): %s" % prior)
        v = verify_latihan_kesalahan(unit, source_data, r)
        verdicts_lk[id_str] = (v, unit["id"])

    # ===== 3. CALON KESALAHAN B =====
    r.section(3, "VERIFIKASI 4 CALON KESALAHAN DARI B")
    verdicts_ck = {}
    for id_str, hanzi in TARGET_CALON_KESALAHAN_B:
        unit, how = resolve_unit(units_b, id_str, hanzi)
        r.sub("Target %s (%s) — resolve: %s" % (id_str, hanzi, how))
        if unit is None:
            r.both("  TIDAK DITEMUKAN."); continue
        prior = decisions.get(unit["id"], ("?",))[0]
        r.both("  keputusan lama: %s" % prior)
        v, rec = verify_candidate_error(unit, data_b, r)
        verdicts_ck[id_str] = (v, rec, unit["id"])

    # ===== 4. TINJAU_MANUAL =====
    r.section(4, "VERIFIKASI 3 MATERI TINJAU_MANUAL")
    verdicts_tm = {}
    for id_str, hanzi in TARGET_TINJAU_MANUAL:
        unit_a, how = resolve_unit(units_a, id_str, hanzi)
        r.sub("Target %s (%s) — resolve: %s" % (id_str, hanzi, how))
        if unit_a is None: r.both("  TIDAK DITEMUKAN di A."); continue
        m = matches.get(unit_a["id"]); unit_b = b_by_id.get(m[0]) if m else None
        prior = decisions.get(unit_a["id"], ("?",))[0]
        r.both("  keputusan lama: %s | B match: %s" % (prior, unit_b["id"] if unit_b else "-"))
        v, rec = verify_tinjau_manual(unit_a, unit_b, data_a, data_b, r)
        verdicts_tm[id_str] = (v, rec, unit_a["id"])

    # ===== 5. GABUNGKAN_KONTEN =====
    r.section(5, "VERIFIKASI SELURUH GABUNGKAN_KONTEN")
    gk_a = [(uid, info) for uid, info in decisions.items() if info[0] == D_GK and uid.startswith("A")]
    r.both("Dari rekontruksi: %d keputusan GABUNGKAN_KONTEN (A-side)" % len(gk_a))
    r.both("Spec menyebut 18 — jika berbeda, ikuti data aktual.")
    r.both("")
    gk_verdicts = []
    for uid, (dec, reason, manual, mid) in gk_a:
        a = a_by_id.get(uid); b = b_by_id.get(mid) if mid else None
        if not a or not b: continue
        r.sub("GABUNGKAN_KONTEN %s ↔ %s" % (a["id"], b["id"]))
        r.both("  alasan lama: %s" % reason)
        v, rec = verify_merge_decision(a, b, r)
        gk_verdicts.append((a["id"], b["id"], v, rec))

    # ===== 6. MATCHED PAIRS =====
    r.section(6, "VERIFIKASI SELURUH PASANGAN MATCHED")
    r.both("Total matched: %d (spec 27)" % len(matches))
    r.both("")
    cat_counter = Counter()
    for a in units_a:
        m = matches.get(a["id"])
        if not m: continue
        b = b_by_id.get(m[0])
        if not b: continue
        cat_counter[verify_matched_pair(a, b, m[2], m[1], r)] += 1
    r.both("Kategori matched:")
    for c, n in cat_counter.most_common(): r.both("  %s: %d" % (c, n))

    # ===== 7. TABEL =====
    r.section(7, "AUDIT TABEL INDUK DAN BARIS TABEL")
    audit_tables(units_a, units_b, decisions, r)

    # ===== 8. SECTION MAP =====
    r.section(8, "PETA KESAMAAN TOPIK SECTION A DAN B")
    audit_section_map(units_a, units_b, data_a, data_b, r)

    # ===== 9. KOREKSI =====
    r.section(9, "DAFTAR KEPUTUSAN YANG HARUS DIKOREKSI")
    corrections = []
    for id_str, (v, uid) in verdicts_lk.items():
        if v == V_REFUTED:
            corrections.append(("LATIHAN_KESALAHAN", uid, "verdict REFUTED — bukan kesalahan"))
        elif v == V_KONFIRMASI:
            corrections.append(("LATIHAN_KESALAHAN", uid, "KONFIRMASI — pertahankan"))
    for id_str, (v, rec, uid) in verdicts_ck.items():
        if rec in (D_PF, D_TM, D_KK):
            corrections.append(("CALON_KESALAHAN", uid, "usul: %s (verdict %s)" % (rec, v)))
    for id_str, (v, rec, uid) in verdicts_tm.items():
        if rec != D_TM:
            corrections.append(("TINJAU_MANUAL", uid, "usul: %s (verdict %s)" % (rec, v)))
    for a_id, b_id, v, rec in gk_verdicts:
        if rec != D_GK:
            corrections.append(("GABUNGKAN_KONTEN", a_id, "usul: %s (verdict %s)" % (rec, v)))

    r.both("Total usulan koreksi: %d" % len(corrections))
    for cat, uid, note in corrections:
        r.both("  [%s] %s — %s" % (cat, uid, note))

    # ===== 10. BUTUH AHLI =====
    r.section(10, "DAFTAR YANG MASIH MEMBUTUHKAN AHLI BAHASA")
    ahli = []
    for id_str, (v, uid) in verdicts_lk.items():
        if v == V_BUTUH_AHLI: ahli.append((uid, "LATIHAN_KESALAHAN", "bukti tidak cukup"))
    for id_str, (v, rec, uid) in verdicts_ck.items():
        if v == V_BUTUH_AHLI: ahli.append((uid, "CALON_KESALAHAN", "量词 di luar peta"))
    for id_str, (v, rec, uid) in verdicts_tm.items():
        if v == V_BUTUH_AHLI: ahli.append((uid, "TINJAU_MANUAL", "tidak dapat diklasifikasi"))
    r.both("Total item BUTUH_AHLI: %d" % len(ahli))
    for uid, cat, why in ahli:
        r.both("  [%s] %s — %s" % (cat, uid, why))

    # ===== 11. REKOMENDASI =====
    r.section(11, "REKOMENDASI RANCANGAN PENGGABUNGAN BERIKUTNYA")
    r.both("1. Terapkan koreksi terverifikasi (Bagian 9) ke RANCANGAN keputusan baru —")
    r.both("   jangan edit laporan lama.")
    r.both("2. GABUNGKAN_KONTEN dengan verdict DIRAGUKAN (section beda) → pertimbangkan")
    r.both("   PERTAHANKAN_KEDUANYA agar konteks pengajaran tidak hilang.")
    r.both("3. Tabel: pilih SATU strategi (tabel-utuh ATAU baris-terpisah).")
    r.both("4. Section: kelompokkan berdasarkan peta Bagian 8, bukan nomor urut.")
    r.both("5. Item BUTUH_AHLI wajib diverifikasi ahli bahasa Mandarin sebelum final.")
    r.both("6. Susun pilar_3_best.json secara manual. Script ini TIDAK menggabungkan.")

    # ===== SHA sesudah =====
    r.progress("SHA256 sesudah...")
    sha_a_after, sha_b_after = sha256_file(FILE_A), sha256_file(FILE_B)

    # CMD summary
    retained = sum(1 for v, _ in verdicts_lk.values() if v == V_KONFIRMASI)
    retained += sum(1 for v, _, _ in verdicts_ck.values() if v == V_KONFIRMASI)
    retained += sum(1 for v, _, _ in verdicts_tm.values() if v == V_KONFIRMASI)
    retained += sum(1 for _, _, v, _ in gk_verdicts if v == V_KONFIRMASI)
    safe_merge = sum(1 for _, _, v, _ in gk_verdicts if v == V_KONFIRMASI)
    keep_separate = sum(1 for _, _, v, rec in gk_verdicts if rec == D_KK)

    print()
    print("=" * 56)
    print("VERIFIKASI KEPUTUSAN AUDIT PILAR 3")
    print("=" * 56)
    print()
    print("VERIFIKASI:")
    print("- Materi diverifikasi: %d"
          % (len(verdicts_lk) + len(verdicts_ck) + len(verdicts_tm) + len(gk_verdicts) + len(matches)))
    print("- Keputusan dikonfirmasi: %d" % retained)
    print("- Keputusan perlu dikoreksi: %d" % len(corrections))
    print("- Perlu tinjauan manusia: %d" % len(ahli))
    print("- Pasangan aman digabung: %d" % safe_merge)
    print("- Pasangan tetap terpisah: %d" % keep_separate)
    print()
    print("KEAMANAN:")
    print("- SHA256 A: %s → %s" % (sha_a_before[:16]+"...", sha_a_after[:16]+"..."))
    print("- SHA256 B: %s → %s" % (sha_b_before[:16]+"...", sha_b_after[:16]+"..."))
    print("- Status integritas: %s"
          % ("UTUH" if (sha_a_before==sha_a_after and sha_b_before==sha_b_after) else "PERINGATAN!"))
    print()
    print("LAPORAN: %s" % r.path)
    print()
    print("STATUS: AUDIT SELESAI")
    print("=" * 56)
    return 0

def main():
    if hasattr(sys.stdout, "reconfigure"):
        try: sys.stdout.reconfigure(encoding="utf-8", errors="replace")
        except Exception: pass
    try: rp, alt = resolve_report_path(BASE_REPORT)
    except Exception as e:
        print("[GAGAL] %s" % e); return 2
    if alt:
        print("[INFO] Laporan default sudah ada: %s" % BASE_REPORT)
        print("[INFO] Menggunakan: %s" % rp); print()
    try: r = Reporter(rp)
    except Exception as e:
        print("[GAGAL] Tidak dapat membuat laporan: %s" % e); return 2
    try: code = run_audit(r)
    except Exception as e:
        try:
            r.both(""); r.both("[ERROR TIDAK TERDUGA] %s" % e); r.both("File sumber tidak diubah.")
        except Exception: pass
        code = 2
    finally: r.close()
    return code

if __name__ == "__main__":
    sys.exit(main())