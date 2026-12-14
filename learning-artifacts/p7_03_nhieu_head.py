"""Phase 7, bài 3: một head và nhiều head cùng đọc một câu.

Vectơ và ma trận viết tay cho dễ nhìn. Trong model thật, mỗi head tự học cách nhìn của mình.
Để bảng dễ đọc, ở đây mỗi head dùng đủ 4 chiều. Model thật chia đều số chiều cho các head.

Chạy:  python learning-artifacts/p7_03_nhieu_head.py
"""
import sys

import numpy as np

sys.stdout.reconfigure(encoding="utf-8")

# ====== THỬ ĐỔI Ở ĐÂY ======
SO_HEAD = 2             # thử 1, rồi thử 2
# ===========================

TU = "uống"             # xem từ này chú ý tới đâu
cau = ["mèo", "uống", "sữa", "vì", "nó", "đói"]
X = np.array([          # mỗi từ một hàng: [con vật, đồ uống, hành động, đại từ]
    [1, 0, 0, 0], [0, 0, 1, 0], [0, 1, 0, 0], [0, 0, 0, 0], [0, 0, 0, 1], [0, 0, 1, 0],
], dtype=float)

tim_ai = np.zeros((4, 4))
tim_ai[2, 0] = 6.0      # hành động đi tìm con vật: AI làm?
tim_gi = np.zeros((4, 4))
tim_gi[2, 1] = 6.0      # hành động đi tìm đồ uống: làm với CÁI GÌ?

cac_head = {
    1: {"head duy nhất": tim_ai + tim_gi},              # một head phải ôm cả hai việc
    2: {"head 1": tim_ai, "head 2": tim_gi},            # mỗi head lo một việc
}[SO_HEAD]


def softmax(x):
    mu = np.exp(x - x.max(axis=-1, keepdims=True))
    return mu / mu.sum(axis=-1, keepdims=True)


print(f"SO_HEAD = {SO_HEAD}\ntừ '{TU}' chú ý tới:\n")
print(" " * 15 + "".join(f"{t:>7}" for t in cau))
i = cau.index(TU)
ghep = []
for ten, Wq in cac_head.items():
    trong_so = softmax((X @ Wq) @ X.T / np.sqrt(4))     # attention như bài 2
    ghep.append(trong_so[i] @ X)                        # kết quả riêng của head này
    print(f"{ten:<15}" + "".join(f"{w:>7.0%}" for w in trong_so[i]))

print("\nkết quả [con vật, đồ uống, hành động, đại từ]:")
for ten, v in zip(cac_head, ghep):
    print(f"  {ten:<14} {v.round(2)}")
