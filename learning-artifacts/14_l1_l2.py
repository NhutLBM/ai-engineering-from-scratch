"""Bài 14: hai kiểu "phạt" trọng số, L1 và L2.

Để dễ thấy, ở đây chỉ có phần phạt, không có dữ liệu huấn luyện.
Chạy:  python3 learning-artifacts/14_l1_l2.py
"""

# ====== THỬ ĐỔI SỐ Ở ĐÂY ======
SO_BUOC = 5          # thử 5, rồi thử 20
# ==============================

w_l1 = [3.0, 0.5, 0.1]
w_l2 = [3.0, 0.5, 0.1]
print("ban đầu:", w_l1)

for _ in range(SO_BUOC):
    # L1: mỗi bước bớt đi một lượng CỐ ĐỊNH 0.05, chạm 0 thì dừng
    w_l1 = [max(0.0, w - 0.05) for w in w_l1]
    # L2: mỗi bước bớt đi 10% của chính nó
    w_l2 = [w * 0.9 for w in w_l2]

print(f"sau {SO_BUOC} bước:")
print("  L1:", [round(w, 4) for w in w_l1])
print("  L2:", [round(w, 4) for w in w_l2])
