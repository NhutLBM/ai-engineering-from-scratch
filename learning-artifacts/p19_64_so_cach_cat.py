"""Phase 19, bài 64: so các cách cắt tài liệu bằng điểm số, trên p19_so_tay.md.

Với mỗi câu hỏi, ta biết trước đoạn chữ phải tìm ra. Một câu được tính là đúng
khi một trong K chunk đứng đầu chứa TRỌN đoạn chữ đó. Tìm kiếm dùng TF-IDF.

Chạy:  python learning-artifacts/p19_64_so_cach_cat.py
"""
import math
import re
import sys
from pathlib import Path

import numpy as np

sys.stdout.reconfigure(encoding="utf-8")

# ====== THỬ ĐỔI Ở ĐÂY ======
CACH_CAT = "co_dinh"    # thử "co_dinh", rồi "theo_cau", rồi "theo_tieu_de"
K = 1                   # xem mấy chunk đứng đầu
# ===========================

VAN_BAN = Path(__file__).with_name("p19_so_tay.md").read_text(encoding="utf-8")
CAU_HOI = [  # (câu hỏi, đoạn chữ phải tìm ra)
    ("Hoàn tiền trong mấy ngày?", "Thời hạn là 7 ngày"),
    ("Đổi máy trong mấy ngày?", "Thời hạn là 30 ngày"),
    ("Chuột bảo hành bao lâu?", "Chuột và bàn phím được bảo hành 6 tháng"),
    ("Phí giao hàng bao nhiêu?", "Phí là 20 nghìn đồng"),
    ("Có trả góp không?", "Trả góp 0% trong 6 tháng"),
]


def cat(cach):
    if cach == "co_dinh":               # cứ 80 ký tự là cắt
        ds = [VAN_BAN[i:i + 80] for i in range(0, len(VAN_BAN), 80)]
    elif cach == "theo_cau":            # mỗi câu hoặc mỗi tiêu đề là một chunk
        ds = re.split(r"(?<=\.)\s+|\n+", VAN_BAN)
    else:                               # mỗi mục (## ...) là một chunk, giữ cả tiêu đề
        ds = re.split(r"\n(?=## )", VAN_BAN)
    return [d.strip() for d in ds if d.strip()]


def tach_tu(chu):
    return re.findall(r"\w+", chu.lower())


chunks = cat(CACH_CAT)
tu_dien = sorted({t for c in chunks for t in tach_tu(c)})
idf = np.array([math.log((1 + len(chunks)) / (1 + sum(t in tach_tu(c) for c in chunks))) + 1 for t in tu_dien])


def tao_vector(chu):
    tu = tach_tu(chu)
    v = np.array([tu.count(t) for t in tu_dien]) * idf
    return v / (np.linalg.norm(v) or 1)


kho = np.array([tao_vector(c) for c in chunks])
print(f"CACH_CAT = {CACH_CAT}, {len(chunks)} chunk, K = {K}\n")
so_dung = 0
for hoi, can_tim in CAU_HOI:
    top = np.argsort(-(kho @ tao_vector(hoi)), kind="stable")[:K]
    dung = any(can_tim in chunks[i] for i in top)
    so_dung += dung
    print(f"{'[ĐÚNG]' if dung else '[SAI] '} {hoi}")
    print(f"        chunk đứng đầu: {chunks[top[0]]!r}")
print(f"\nrecall@{K} = {so_dung}/{len(CAU_HOI)} = {so_dung / len(CAU_HOI):.0%}")
