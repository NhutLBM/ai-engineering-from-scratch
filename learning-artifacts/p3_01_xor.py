"""Phase 3, bài 01: giải XOR bằng cách ghép 3 perceptron thành 2 lớp.

Chạy:  python3 learning-artifacts/p3_01_xor.py
"""

# ====== THỬ ĐỔI Ở ĐÂY ======
NEURON_CUOI = "OR"      # thử "OR", rồi thử "AND"
# ===========================


def perceptron(w1, w2, b):
    return lambda x1, x2: 1 if w1 * x1 + w2 * x2 + b >= 0 else 0


OR = perceptron(1, 1, -0.5)         # ít nhất một số bằng 1
NAND = perceptron(-1, -1, 1.5)      # KHÔNG phải cả hai cùng bằng 1
AND = perceptron(1, 1, -1.5)        # cả hai cùng bằng 1

cuoi = {"OR": OR, "AND": AND}[NEURON_CUOI]

print(f"lớp 1: OR và NAND    lớp 2: {NEURON_CUOI}\n")
print("x1 x2 |  OR  NAND | kết quả | đáp án XOR")
so_dung = 0
for x1, x2, dung in [(0, 0, 0), (0, 1, 1), (1, 0, 1), (1, 1, 0)]:
    h1, h2 = OR(x1, x2), NAND(x1, x2)       # lớp 1 nhìn đầu vào gốc
    ra = cuoi(h1, h2)                       # lớp 2 chỉ nhìn kết quả của lớp 1
    so_dung += ra == dung
    print(f" {x1}  {x2} |   {h1}    {h2} |    {ra}    |     {dung}  {'đúng' if ra == dung else 'SAI'}")
print(f"\nđúng {so_dung}/4")
