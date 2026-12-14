"""Phase 19, bài 65: BM25 tự viết, gộp với tìm theo nghĩa, trên p19_so_tay.md.

BM25 được tính thật. Vector nghĩa được viết tay theo 5 chủ đề để minh họa,
trong thực tế embedding model tạo ra nó. Hai danh sách được gộp bằng RRF.

Chạy:  python learning-artifacts/p19_65_hybrid.py
"""
import math
import re
import sys
from pathlib import Path

sys.stdout.reconfigure(encoding="utf-8")

# ====== THỬ ĐỔI Ở ĐÂY ======
BO_TU_THUA = True      # thử False, rồi True: bỏ các từ như "thì", "có", "là"
HE_SO_TIEU_DE = 3       # từ trong tiêu đề được đếm mấy lần
# ===========================

K1, B, RRF_K = 1.5, 0.75, 60
TU_THUA = set("thì có là được không ở đâu về mấy cho và với sao gì".split())

van_ban = Path(__file__).with_name("p19_so_tay.md").read_text(encoding="utf-8")
MUC = [m.strip().split("\n", 1) for m in van_ban.split("\n## ")[1:]]    # [tiêu đề, nội dung]
TEN = [m[0] for m in MUC]

# 5 chủ đề: [lấy lại tiền, đổi máy, sửa máy, vận chuyển, cách trả tiền]
NGHIA_MUC = {"Hoàn tiền": [9, 3, 1, 0, 2], "Đổi máy": [3, 9, 4, 0, 0], "Bảo hành": [0, 3, 9, 0, 0],
             "Giao hàng": [0, 0, 0, 9, 2], "Thanh toán": [2, 0, 0, 1, 9]}
CAU_HOI = [  # (câu hỏi, mục đúng, vector nghĩa của câu hỏi)
    ("Không ưng thì lấy lại tiền được không?", "Hoàn tiền", [9, 2, 0, 0, 2]),
    ("Ship về quê mấy hôm thì có?", "Giao hàng", [0, 0, 0, 9, 1]),
    ("Đổi máy cần gì?", "Đổi máy", [2, 9, 3, 0, 0]),
    ("Quầy số 2 ở đâu?", "Bảo hành", [5, 1, 4, 1, 2]),
    ("Bàn phím hư sau 4 tháng thì sao?", "Bảo hành", [2, 5, 8, 0, 0]),
]


def tach_tu(chu):
    tu = re.findall(r"\w+", chu.lower())
    return [t for t in tu if t not in TU_THUA] if BO_TU_THUA else tu


# ---------- BM25 ----------
# Nhân hệ số bằng cách LẶP LẠI các từ của tiêu đề khi lập chỉ mục
kho_tu = [tach_tu(tieu_de) * HE_SO_TIEU_DE + tach_tu(noi_dung) for tieu_de, noi_dung in MUC]
dai_tb = sum(map(len, kho_tu)) / len(kho_tu)


def bm25(cau, tu_doan):
    diem = 0
    for t in set(tach_tu(cau)):
        so_doan_co = sum(t in d for d in kho_tu)
        hiem = math.log((len(kho_tu) - so_doan_co + 0.5) / (so_doan_co + 0.5) + 1)    # từ hiếm: điểm cao
        dem = tu_doan.count(t)                                                         # lặp nhiều: tăng chậm dần
        diem += hiem * dem * (K1 + 1) / (dem + K1 * (1 - B + B * len(tu_doan) / dai_tb))
    return diem


def cosine(a, b):
    return sum(x * y for x, y in zip(a, b)) / (math.hypot(*a) * math.hypot(*b))


def xep_hang(diem):
    return [t for t in sorted(diem, key=lambda t: -diem[t]) if diem[t] > 0]


def rrf(*cac_danh_sach):
    tong = dict.fromkeys(TEN, 0.0)
    for ds in cac_danh_sach:
        for hang, t in enumerate(ds, 1):
            tong[t] += 1 / (RRF_K + hang)
    return xep_hang(tong)


dung = {"BM25": 0, "nghĩa": 0, "hybrid": 0}
print(f"BO_TU_THUA = {BO_TU_THUA}, HE_SO_TIEU_DE = {HE_SO_TIEU_DE}\n")
for cau, muc_dung, nghia in CAU_HOI:
    a = xep_hang({t: bm25(cau, d) for t, d in zip(TEN, kho_tu)})
    b = xep_hang({t: cosine(nghia, NGHIA_MUC[t]) for t in TEN})
    print(f"{cau}   (mục đúng: {muc_dung})")
    for ten, ds in [("BM25", a), ("nghĩa", b), ("hybrid", rrf(a, b))]:
        ok = bool(ds) and ds[0] == muc_dung
        dung[ten] += ok
        print(f"    {ten:7} {'[ĐÚNG]' if ok else '[SAI] '} {ds[0] if ds else '(không tìm thấy gì)'}")
print("\nrecall@1:  " + "   ".join(f"{t} {n}/{len(CAU_HOI)}" for t, n in dung.items()))
