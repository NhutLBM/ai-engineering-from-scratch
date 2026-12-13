"""Phase 3, bài 02: càng nhiều neuron ẩn, mạng càng vẽ được đường cong giống thật.

Mạng 1 -> SO_NEURON -> 1. Mỗi neuron ẩn tạo ra một "bậc thang" trơn.
Trọng số ở đây được đặt sẵn theo công thức, không phải do mạng tự học.

Chạy:  python3 learning-artifacts/p3_02_ve_duong_cong.py
"""
import math

# ====== THỬ ĐỔI SỐ Ở ĐÂY ======
SO_NEURON = 4           # thử 4, rồi 16, rồi 64
# ==============================


def sigmoid(z):
    return 1 / (1 + math.exp(-max(-500, min(500, z))))


def that(x):                            # đường cong cần bắt chước
    return math.sin(2 * math.pi * x)


buoc = 1 / SO_NEURON
tam = [(i + 0.5) * buoc for i in range(SO_NEURON)]                     # vị trí mỗi bậc
cao = [that((i + 1) * buoc) - that(i * buoc) for i in range(SO_NEURON)]  # độ cao mỗi bậc
doc = 4 / buoc                                                         # độ dốc mỗi bậc


def mang(x):
    return that(0) + sum(c * sigmoid(doc * (x - t)) for c, t in zip(cao, tam))


print(f"{SO_NEURON} neuron ẩn      o = đường cong thật   # = mạng đoán   @ = trùng nhau\n")
for k in range(21):
    x = k / 20
    cot_that, cot_mang = (round((v + 1.3) * 18) for v in (that(x), mang(x)))
    dong = [" "] * 48
    dong[cot_that] = "o"
    dong[cot_mang] = "@" if cot_mang == cot_that else "#"
    print(f"x={x:4.2f} |" + "".join(dong).rstrip())

sai = [abs(that(k / 500) - mang(k / 500)) for k in range(501)]
print(f"\nsai lệch trung bình = {sum(sai) / len(sai):.3f}")
