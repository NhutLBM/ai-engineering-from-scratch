"""Phase 5, bài 02: biến đoạn văn thành vectơ bằng cách đếm từ.

Chạy:  python3 learning-artifacts/p5_02_tfidf.py
"""
import math
import re

# ====== THỬ ĐỔI Ở ĐÂY ======
CACH = "dem_tu"         # thử "dem_tu", rồi thử "tfidf"
# ===========================

tai_lieu = [
    "điều kiện hoàn tiền khi khách đổi ý",
    "cửa hàng có mở cửa ngày lễ",
    "cửa hàng có chỗ đậu xe",
    "cửa hàng có bán vé xe",
    "cửa hàng có wifi",
]
cau_hoi = "cửa hàng có hoàn tiền không"


def cat_tu(cau):
    return re.findall(r"[^\W\d_]+|\d+", cau.lower())


docs = [cat_tu(d) for d in tai_lieu]
tu_vung = sorted({t for d in docs for t in d})
N = len(docs)


def idf(tu):        # từ càng HIẾM trong kho thì điểm càng cao
    df = sum(tu in d for d in docs)
    return math.log(N / df)


def vecto(tokens):
    if CACH == "dem_tu":
        return [tokens.count(t) for t in tu_vung]
    return [tokens.count(t) / len(tokens) * idf(t) for t in tu_vung]


def cosine(a, b):
    dai = math.sqrt(sum(x * x for x in a)) * math.sqrt(sum(x * x for x in b))
    return sum(x * y for x, y in zip(a, b)) / dai if dai else 0.0


print(f"cách: {CACH}      câu hỏi: {cau_hoi}\n")
print("trọng số của vài từ (idf):")
for t in ["có", "cửa", "xe", "hoàn"]:
    print(f"  {t:<5} có trong {sum(t in d for d in docs)}/{N} đoạn   idf = {idf(t):.2f}")

q = vecto(cat_tu(cau_hoi))
print("\nxếp hạng:")
for diem, d in sorted(((cosine(q, vecto(x)), d) for x, d in zip(docs, tai_lieu)), reverse=True):
    print(f"  {diem:.3f}  {d}")
