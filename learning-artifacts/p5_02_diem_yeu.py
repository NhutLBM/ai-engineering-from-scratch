"""Phase 5, bài 02: túi từ bị "mù" ở đâu?

Chạy:  python3 learning-artifacts/p5_02_diem_yeu.py
"""
import math
from collections import Counter

# ====== THỬ ĐỔI Ở ĐÂY ======
CAP = 1         # thử 1, rồi 2
# ===========================

cau_1, cau_2, that_ra = {
    1: ("phim này hay chứ không dở", "phim này dở chứ không hay", "NGƯỢC nghĩa"),
    2: ("làm sao để hoàn tiền", "tôi muốn được refund", "CÙNG ý"),
}[CAP]


def cosine(a, b):
    tu = set(a) | set(b)
    dai = math.sqrt(sum(v * v for v in a.values())) * math.sqrt(sum(v * v for v in b.values()))
    return sum(a[t] * b[t] for t in tu) / dai


a, b = Counter(cau_1.split()), Counter(cau_2.split())
print(f"câu 1: {cau_1}\ncâu 2: {cau_2}")
print(f"từ chung: {sorted(set(a) & set(b))}")
print(f"\ntúi từ nói: giống nhau {cosine(a, b):.0%}")
print(f"thật ra:    {that_ra}")
