"""Bài 14: đo xem đoạn văn nào "gần" câu hỏi nhất.

Chạy:  python3 learning-artifacts/14_khoang_cach.py
"""
import math

# ====== THỬ ĐỔI SỐ Ở ĐÂY ======
DO_DAI = 1          # bài công thức phở dài gấp mấy lần: thử 1, rồi thử 10
# ==============================

# Mỗi vectơ đếm: [số từ về nấu ăn, số từ về lập trình]
cau_hoi = [2, 0]
tai_lieu = {
    "Công thức nấu phở": [2 * DO_DAI, 0.2 * DO_DAI],
    "Ghi chú nấu ăn": [3, 1],
    "Sửa lỗi Python": [1, 3],
}


def dot(a, b):
    return sum(x * y for x, y in zip(a, b))


def do_dai(a):                      # chuẩn L2: độ dài của vectơ
    return math.sqrt(dot(a, a))


def khoang_cach_l2(a, b):           # đường thẳng nối hai điểm: càng NHỎ càng giống
    return do_dai([x - y for x, y in zip(a, b)])


def cosine(a, b):                   # góc giữa hai vectơ: càng gần 1 càng giống
    return dot(a, b) / (do_dai(a) * do_dai(b))


print(f"DO_DAI = {DO_DAI}\n")
print(f"{'tài liệu':<20}{'L2':>8}{'cosine':>9}")
for ten, v in tai_lieu.items():
    print(f"{ten:<20}{khoang_cach_l2(cau_hoi, v):>8.2f}{cosine(cau_hoi, v):>9.3f}")

print("\nL2 chọn:     ", min(tai_lieu, key=lambda t: khoang_cach_l2(cau_hoi, tai_lieu[t])))
print("cosine chọn: ", max(tai_lieu, key=lambda t: cosine(cau_hoi, tai_lieu[t])))
