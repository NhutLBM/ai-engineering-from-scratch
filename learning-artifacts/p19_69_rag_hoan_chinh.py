"""Phase 19, bài 69: một hệ thống RAG hoàn chỉnh trên p19_so_tay.md.

Sổ tay -> cắt đoạn -> viết lại câu hỏi -> hybrid -> reranker -> trả lời có trích nguồn -> chấm điểm
Mọi bước đều chạy thật, nhưng 4 chỗ cần model được thay bằng bản đơn giản:
  viết lại  = bảng từ đồng nghĩa và tách ở chữ "và"   (thật: gọi LLM)
  embedding = so các cụm 3 chữ cái                     (thật: embedding model)
  reranker  = câu hỏi có bao nhiêu phần từ nằm trong đoạn, từ hiếm nặng hơn  (thật: cross-encoder)
  trả lời   = chép nguyên đoạn tốt nhất                (thật: gọi LLM)

Chạy:  python3 learning-artifacts/p19_69_rag_hoan_chinh.py
"""
import math
import re
import sys
from collections import Counter
from pathlib import Path

sys.stdout.reconfigure(encoding="utf-8")

# ====== THỬ ĐỔI Ở ĐÂY ======
VIET_LAI = True         # thử False: đem nguyên câu của khách đi tìm
RERANK = True           # thử False: tin luôn thứ tự của hybrid
NGUONG = 0.5            # thử 0.0 và 0.95: điểm reranker thấp hơn thì nói không biết
CAU_CUA_BAN = ""        # viết câu hỏi của bạn vào đây để xem từng bước
# ===========================

N = 5                                       # hybrid đưa 5 đoạn cho reranker
K1, B, RRF_K = 1.5, 0.75, 60
DAT = 1.0                                   # phải đúng hết bộ đề mới được phát hành
TU_THUA = set("thì có là được không ở đâu về mấy cho và với sao gì bao nhiêu các của trong mất bị thế nào".split())
DONG_NGHIA = {"lấy lại tiền": "hoàn tiền", "trả hàng": "hoàn tiền", "ship": "giao hàng", "mấy hôm": "mấy ngày",
              "bao lâu": "thời hạn", "hư": "lỗi", "giấy tờ": "hóa đơn"}


# ---------- 1. Cắt đoạn: mỗi câu một đoạn, kèm tên mục và mã nguồn ----------
def cat_doan(van_ban):
    doan = {}
    for muc in van_ban.split("\n## ")[1:]:
        ten, noi_dung = muc.strip().split("\n", 1)
        for i, c in enumerate(re.split(r"(?<=\.)\s+", noi_dung.strip()), 1):
            doan[f"{ten}:{i}"] = f"{ten}: {c.strip()}"
    return doan


# ---------- 2. Viết lại câu hỏi: tách ý, đổi sang từ của sổ tay ----------
def viet_lai(cau):
    if not VIET_LAI:
        return [cau]
    cac_cau = []
    for y in re.split(r"\s+và\s+", cau.lower()):
        for cu, moi in DONG_NGHIA.items():
            y = re.sub(rf"\b{cu}\b", moi, y)
        cac_cau.append(y)
    return cac_cau


# ---------- 3. Hybrid: BM25 + vector, gộp bằng RRF ----------
def tach_tu(chu):
    return [t for t in re.findall(r"\w+", chu.lower()) if t not in TU_THUA]


def vector(chu):
    s = " ".join(tach_tu(chu))
    return Counter(s[i:i + 3] for i in range(len(s) - 2))


def cosine(a, b):
    dai = math.sqrt(sum(v * v for v in a.values()) * sum(v * v for v in b.values()))
    return sum(v * b[k] for k, v in a.items()) / dai if dai else 0.0


DOAN = cat_doan(Path(__file__).with_name("p19_so_tay.md").read_text(encoding="utf-8"))
KHO = {ma: tach_tu(d) for ma, d in DOAN.items()}
VECTOR = {ma: vector(d) for ma, d in DOAN.items()}
DAI_TB = sum(map(len, KHO.values())) / len(KHO)


def do_hiem(t):
    n = sum(t in d for d in KHO.values())
    return math.log((len(KHO) - n + 0.5) / (n + 0.5) + 1)


def bm25(cau, ma):
    diem = 0
    for t in set(tach_tu(cau)):
        dem = KHO[ma].count(t)
        diem += do_hiem(t) * dem * (K1 + 1) / (dem + K1 * (1 - B + B * len(KHO[ma]) / DAI_TB))
    return diem


def hybrid(cau):
    v = vector(cau)
    tong = Counter()
    for diem in ({m: bm25(cau, m) for m in DOAN}, {m: cosine(v, VECTOR[m]) for m in DOAN}):
        for hang, m in enumerate(sorted((m for m in diem if diem[m] > 0), key=lambda m: -diem[m]), 1):
            tong[m] += 1 / (RRF_K + hang)
    return [m for m, _ in tong.most_common(N)]


# ---------- 4. Reranker: đọc câu hỏi và đoạn cùng lúc, cho điểm từ 0 tới 1 ----------
def cham(cau, ma):
    tu = set(tach_tu(cau))
    return sum(do_hiem(t) for t in tu if t in KHO[ma]) / (sum(map(do_hiem, tu)) or 1)


# ---------- 5. Trả lời: trích nguồn, hoặc nói không biết ----------
def hoi(cau, in_ra=False):
    """Trả về danh sách mã đoạn dùng để trả lời. None nghĩa là 'không biết'."""
    nguon = []
    for y in viet_lai(cau):
        ung_vien = hybrid(y)
        xep = sorted(ung_vien, key=lambda m: -cham(y, m)) if RERANK else ung_vien
        chon = xep[0] if xep and cham(y, xep[0]) >= NGUONG else None
        nguon.append(chon)
        if in_ra:
            print(f"  đem đi tìm : {y}")
            print(f"  hybrid     : {', '.join(ung_vien) or '(không có gì)'}")
            print(f"  reranker   : {', '.join(f'{m} {cham(y, m):.2f}' for m in xep[:3])}")
            print(f"  trả lời    : {DOAN[chon].split(': ', 1)[1] + f' [{chon}]' if chon else 'Tôi không biết.'}")
    return nguon


# ---------- 6. Bộ đề do người soạn. None = sổ tay không có câu trả lời ----------
DE = [
    ("Hoàn tiền trong mấy ngày?", ["Hoàn tiền:2"]),
    ("Ship về quê mấy hôm thì tới?", ["Giao hàng:3"]),
    ("Lấy lại tiền cần giấy tờ gì?", ["Hoàn tiền:3"]),
    ("Laptop bảo hành mấy tháng và trả góp thế nào?", ["Bảo hành:1", "Thanh toán:2"]),
    ("Gửi máy bảo hành tại quầy nào?", ["Bảo hành:3"]),
    ("Cửa hàng có sửa tivi không?", [None]),
]


def main():
    if CAU_CUA_BAN:
        print(f"Khách hỏi: {CAU_CUA_BAN}")
        hoi(CAU_CUA_BAN, in_ra=True)
        return 0
    print(f"VIET_LAI = {VIET_LAI}, RERANK = {RERANK}, NGUONG = {NGUONG}\n")
    so_dung = 0
    for cau, can in DE:
        nguon = hoi(cau)
        ok = nguon == can
        so_dung += ok
        print(f"{'[ĐÚNG]' if ok else '[SAI] '} {cau}")
        for m in nguon:
            print(f"        {DOAN[m].split(': ', 1)[1] + f' [{m}]' if m else 'Tôi không biết.'}")
    dat = so_dung / len(DE) >= DAT
    print(f"\nĐúng {so_dung}/{len(DE)}  ->  {'ĐẠT, được phát hành' if dat else 'KHÔNG ĐẠT, chặn lại'}")
    return 0 if dat else 1                  # máy kiểm tra tự động (CI) đọc con số này


if __name__ == "__main__":
    sys.exit(main())
