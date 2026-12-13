"""Phase 3, bài 02: dữ liệu chảy qua mạng nhiều lớp (forward pass).

Chạy:  python3 learning-artifacts/p3_02_forward.py
"""
import math
import random

# ====== THỬ ĐỔI SỐ Ở ĐÂY ======
SO_NEURON_AN = 3        # số neuron ở lớp ẩn: thử 3, rồi thử 5
# ==============================

random.seed(0)
x = [0.5, 0.8]          # đầu vào: 2 con số


def sigmoid(z):         # ép mọi số về khoảng từ 0 đến 1
    return 1 / (1 + math.exp(-z))


def tao_lop(so_vao, so_neuron):
    W = [[random.uniform(-1, 1) for _ in range(so_vao)] for _ in range(so_neuron)]
    b = [0.0] * so_neuron
    return W, b


def chay_lop(W, b, vao):
    ra = []
    for hang, bias in zip(W, b):                            # mỗi HÀNG là một neuron
        z = sum(w * v for w, v in zip(hang, vao)) + bias    # dot product + bias
        ra.append(sigmoid(z))
    return ra


W1, b1 = tao_lop(2, SO_NEURON_AN)       # 2 số vào       -> các neuron ẩn
W2, b2 = tao_lop(SO_NEURON_AN, 1)       # các neuron ẩn  -> 1 số ra

an = chay_lop(W1, b1, x)
ra = chay_lop(W2, b2, an)

print(f"mạng 2 -> {SO_NEURON_AN} -> 1\n")
print(f"đầu vào:  {x}")
print(f"W1 có shape ({len(W1)}, {len(W1[0])}):")
for hang in W1:
    print("   ", [round(w, 2) for w in hang])
print(f"lớp ẩn:   {[round(v, 3) for v in an]}")
print(f"W2 có shape ({len(W2)}, {len(W2[0])})")
print(f"đầu ra:   {[round(v, 3) for v in ra]}")
