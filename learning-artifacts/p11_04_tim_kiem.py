"""Phase 11, bài 4: một công cụ tìm kiếm nhỏ cho chatbot RAG.

Mỗi đoạn tài liệu được biến thành vector, rồi so với vector của câu hỏi.
Vector "theo_nghia" ở đây được viết tay với 3 chủ đề để minh họa. Trong thực
tế, một embedding model tạo ra vector này, với hàng trăm đến hàng nghìn số.

Chạy:  python learning-artifacts/p11_04_tim_kiem.py
"""
import sys

import numpy as np

sys.stdout.reconfigure(encoding="utf-8")

# ====== THỬ ĐỔI Ở ĐÂY ======
CACH_TIM = "theo_nghia"    # thử "tu_khoa", rồi thử "theo_nghia"
TOP_K = 1               # lấy mấy đoạn điểm cao nhất
# ===========================

CAU_HOI = "máy hỏng muốn lấy lại tiền"
TAI_LIEU = [
    "muốn mua máy mới xin xem bảng giá",
    "sản phẩm lỗi được hoàn trả trong 7 ngày",
    "phí giao hàng là 20 nghìn đồng",
    "laptop được bảo hành 12 tháng",
]
#                  [trả hàng, mua bán, giao hàng]
NGHIA = {
    CAU_HOI:       [0.9, 0.2, 0.0],
    TAI_LIEU[0]:   [0.1, 0.9, 0.1],
    TAI_LIEU[1]:   [0.9, 0.1, 0.1],
    TAI_LIEU[2]:   [0.0, 0.2, 0.9],
    TAI_LIEU[3]:   [0.6, 0.4, 0.0],
}
tu_dien = sorted({tu for cau in NGHIA for tu in cau.split()})


def tao_vector(cau):
    if CACH_TIM == "theo_nghia":
        v = np.array(NGHIA[cau])
    else:                                   # đếm từng từ trong từ điển
        v = np.array([cau.split().count(tu) for tu in tu_dien], dtype=float)
    return v / np.linalg.norm(v)            # đưa về độ dài 1


# Bước 1 (làm một lần): biến mọi đoạn tài liệu thành vector
kho = np.array([tao_vector(d) for d in TAI_LIEU])

# Bước 2 (mỗi câu hỏi): so câu hỏi với mọi đoạn, lấy TOP_K đoạn cao điểm nhất
diem = kho @ tao_vector(CAU_HOI)            # độ dài đều là 1 nên đây là cosine
thu_tu = np.argsort(-diem)

print(f"CACH_TIM = {CACH_TIM}")
print(f"Khách hỏi: {CAU_HOI}\n")
for hang, i in enumerate(thu_tu, 1):
    print(f"{'LẤY' if hang <= TOP_K else '   '}  {diem[i]:.2f}  {TAI_LIEU[i]}")
