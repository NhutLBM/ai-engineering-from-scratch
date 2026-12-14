"""Phase 11, bài 2: hỏi model nhiều lần rồi lấy đáp án được nhiều phiếu nhất.

Script giả lập model bằng số ngẫu nhiên, không gọi LLM thật.
Mỗi lần được hỏi, model trả lời đúng với xác suất TI_LE_DUNG.
Khi sai, nó chọn ngẫu nhiên một trong ba đáp án sai.

Chạy:  python learning-artifacts/p11_02_bo_phieu.py
"""
import random
import sys
from collections import Counter

sys.stdout.reconfigure(encoding="utf-8")

# ====== THỬ ĐỔI Ở ĐÂY ======
SO_LAN_HOI = 5          # thử 1, rồi thử 5
# ===========================

TI_LE_DUNG = 0.7
SO_CAU = 2000
DUNG = "600 nghìn"
SAI = ["620 nghìn", "580 nghìn", "300 nghìn"]

random.seed(0)


def hoi_model():
    return DUNG if random.random() < TI_LE_DUNG else random.choice(SAI)


so_dung = 0
for i in range(SO_CAU):
    tra_loi = [hoi_model() for _ in range(SO_LAN_HOI)]
    chon = Counter(tra_loi).most_common(1)[0][0]
    so_dung += chon == DUNG
    if i < 3:
        print(f"Câu {i + 1}: {', '.join(tra_loi)}  ->  chọn {chon}")

print(f"\nhỏi mỗi câu {SO_LAN_HOI} lần")
print(f"đúng:    {so_dung / SO_CAU:.0%} trên {SO_CAU} câu")
print(f"chi phí: gấp {SO_LAN_HOI} lần")
