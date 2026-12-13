"""Phase 5, bài 03: Word2Vec tí hon, tự học nghĩa của từ qua các từ đứng cạnh.

Chạy:  python3 learning-artifacts/p5_03_word2vec.py      (mất vài giây)
"""
import math
import random

# ====== THỬ ĐỔI Ở ĐÂY ======
SO_VONG_HOC = 0         # thử 0 (chưa học gì), rồi thử 30
TU_CAN_XEM = "refund"   # sau đó thử "phở"
# ===========================

random.seed(0)
MAU_CAU = [
    (["khách muốn {} vì hàng lỗi", "cửa hàng sẽ {} trong bảy ngày", "chính sách {} cho đơn hàng"],
     ["hoàn_tiền", "refund"]),
    (["buổi sáng tôi ăn {} nóng", "quán này nấu {} rất ngon", "một tô {} bò thêm rau"],
     ["phở", "bún"]),
]
cau = [random.choice(mau).format(random.choice(tu)).split()
       for mau, tu in MAU_CAU for _ in range(150)]
tu_vung = sorted({t for c in cau for t in c})
CHIEU = 12
W = {t: [random.gauss(0, 0.1) for _ in range(CHIEU)] for t in tu_vung}     # embedding cần học
W2 = {t: [random.gauss(0, 0.1) for _ in range(CHIEU)] for t in tu_vung}    # bảng phụ


def dot(a, b):
    return sum(x * y for x, y in zip(a, b))


def hoc(tu, hang_xom, dich, lr=0.05):
    """dich = 1: hai từ đứng cạnh nhau, kéo lại gần. dich = 0: cặp ngẫu nhiên, đẩy ra xa."""
    a, b = W[tu], W2[hang_xom]
    sai = 1 / (1 + math.exp(-dot(a, b))) - dich
    for i in range(CHIEU):
        a[i], b[i] = a[i] - lr * sai * b[i], b[i] - lr * sai * a[i]


for _ in range(SO_VONG_HOC):
    for c in cau:
        for i, tu in enumerate(c):
            for j in range(max(0, i - 2), min(len(c), i + 3)):
                if i != j:
                    hoc(tu, c[j], 1)
                    for _ in range(3):
                        hoc(tu, random.choice(tu_vung), 0)


def giong(a, b):
    return dot(W[a], W[b]) / math.sqrt(dot(W[a], W[a]) * dot(W[b], W[b]))


cung_cau = sum("refund" in c and "hoàn_tiền" in c for c in cau)
print(f"{len(cau)} câu để học, số câu có CẢ 'refund' và 'hoàn_tiền': {cung_cau}")
print(f"đã học {SO_VONG_HOC} vòng\n\ntừ '{TU_CAN_XEM}' giống với:")
for t in ["refund", "hoàn_tiền", "phở", "bún"]:
    if t != TU_CAN_XEM:
        print(f"  {t:<10} {giong(TU_CAN_XEM, t):6.2f}")
