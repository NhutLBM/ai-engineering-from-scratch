"""Phase 7, bài 2: self-attention. Mỗi từ trong câu nhìn mọi từ khác trong CHÍNH câu đó.

Các ma trận được viết tay cho dễ nhìn. Trong model thật, Wq, Wk, Wv do máy tự học.

Chạy:  python learning-artifacts/p7_02_self_attention.py
"""
import sys

import numpy as np

sys.stdout.reconfigure(encoding="utf-8")

# ====== THỬ ĐỔI Ở ĐÂY ======
CHE_TUONG_LAI = False       # thử False, rồi thử True
# ===========================

cau = ["mèo", "uống", "sữa", "vì", "nó", "đói"]
X = np.array([              # mỗi từ một hàng: [con vật, đồ uống, hành động, đại từ]
    [1, 0, 0, 0],           # mèo
    [0, 0, 1, 0],           # uống
    [0, 1, 0, 0],           # sữa
    [0, 0, 0, 0],           # vì
    [0, 0, 0, 1],           # nó
    [0, 0, 1, 0],           # đói
], dtype=float)

Wq = 6.0 * np.array([       # loại từ này đi tìm loại từ nào?
    [0, 0, 1, 0],           # con vật   tìm hành động
    [0, 0, 1, 0],           # đồ uống   tìm hành động
    [1, 1, 0, 0],           # hành động tìm con vật và đồ uống
    [1, 0, 0, 0],           # đại từ    tìm con vật
])
Wk = np.eye(4)              # nhãn của từ: giữ nguyên loại từ
Wv = np.eye(4)              # nội dung của từ: giữ nguyên


def softmax(x):
    mu = np.exp(x - x.max(axis=-1, keepdims=True))
    return mu / mu.sum(axis=-1, keepdims=True)


Q, K, V = X @ Wq, X @ Wk, X @ Wv                        # 1. tạo Q, K, V từ cùng một câu
diem = Q @ K.T / np.sqrt(K.shape[-1])                   # 2. so mọi Q với mọi K, rồi chia căn(dk)
if CHE_TUONG_LAI:
    diem[np.triu_indices(len(cau), k=1)] = -np.inf      #    che các từ đứng sau
trong_so = softmax(diem)                                # 3. mỗi hàng cộng lại bằng 100%
ket_qua = trong_so @ V                                  # 4. trộn V theo trọng số

print(f"CHE_TUONG_LAI = {CHE_TUONG_LAI}\nmỗi hàng: từ đó chú ý tới từng từ bao nhiêu %\n")
print("        " + "".join(f"{t:>7}" for t in cau))
for t, hang in zip(cau, trong_so):
    print(f"{t:<8}" + "".join(f"{w:>7.0%}" for w in hang))
print(f"\nshape của bảng: {trong_so.shape}")
print(f"vectơ mới của 'nó': {ket_qua[4].round(2)}   [con vật, đồ uống, hành động, đại từ]")
