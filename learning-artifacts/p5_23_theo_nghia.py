"""Phase 5, bài 23: cắt theo nghĩa (semantic chunking) và độ dài tối thiểu.

Hai câu liền nhau mà nghĩa khác nhau nhiều (cosine thấp) thì cắt ở giữa.

Chạy:  python learning-artifacts/p5_23_theo_nghia.py
"""
import math
import sys

sys.stdout.reconfigure(encoding="utf-8")

# ====== THỬ ĐỔI Ở ĐÂY ======
TOI_THIEU = 0           # đoạn phải dài ít nhất mấy ký tự mới được cắt: thử 0, rồi thử 60
# ===========================
NGUONG = 0.8            # cosine dưới mức này thì coi là đổi chủ đề

# Vectơ nghĩa viết tay: [đổi trả, giấy tờ, giao hàng]. Model thật tự tạo ra chúng.
cac_cau = [
    ("Khách được hoàn tiền trong 7 ngày.",       [1.0, 0.1, 0.0]),
    ("Cần có hóa đơn.",                          [0.3, 1.0, 0.0]),
    ("Trừ hàng giảm giá.",                       [1.0, 0.0, 0.1]),
    ("Nội thành giao hàng trong 2 ngày.",        [0.0, 0.0, 1.0]),
    ("Phí giao là 20 nghìn đồng.",               [0.0, 0.1, 1.0]),
]


def cosine(a, b):
    return sum(x * y for x, y in zip(a, b)) / math.sqrt(sum(x * x for x in a) * sum(x * x for x in b))


doan = [cac_cau[0][0]]
for (_, truoc), (cau, nay) in zip(cac_cau, cac_cau[1:]):
    if cosine(truoc, nay) < NGUONG and len(doan[-1]) >= TOI_THIEU:
        doan.append(cau)                # đổi chủ đề, và đoạn cũ đã đủ dài: mở đoạn mới
    else:
        doan[-1] += " " + cau           # gộp vào đoạn cũ

print(f"TOI_THIEU = {TOI_THIEU}  ->  {len(doan)} đoạn\n")
for i, d in enumerate(doan, 1):
    print(f"[{i}] ({len(d)} ký tự) {d}")
