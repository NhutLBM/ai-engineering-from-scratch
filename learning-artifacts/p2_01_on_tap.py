"""Ôn tập: Mahalanobis và Wasserstein. ĐOÁN trước, rồi mới chạy.

Chạy:  python3 learning-artifacts/p2_01_on_tap.py
"""
import math

# ====== THỬ ĐỔI SỐ Ở ĐÂY ======
DICH = 6            # dời phân phối Q sang phải mấy ô: thử 3, rồi thử 6
# ==============================

# --- Phần 1: chiều cao (m) và cân nặng (kg), người cao thường nặng hơn ---
TB = (1.65, 60)             # người trung bình
DO_LECH = (0.08, 10)        # mức dao động thông thường của mỗi đặc trưng
TUONG_QUAN = 0.9            # hai đặc trưng liên quan chặt với nhau


def euclid(a, b):
    return math.sqrt(sum((x - y) ** 2 for x, y in zip(a, b)))


def mahalanobis(a, b):
    z1, z2 = [(x - y) / s for x, y, s in zip(a, b, DO_LECH)]   # đưa về cùng thang đo
    r = TUONG_QUAN
    return math.sqrt((z1**2 + z2**2 - 2 * r * z1 * z2) / (1 - r**2))


print("--- Phần 1: ai khác thường hơn so với người trung bình (1.65 m, 60 kg)? ---")
for ten, nguoi in [("An   1.75 m, 70 kg", (1.75, 70)), ("Bình 1.75 m, 55 kg", (1.75, 55))]:
    print(f"{ten}   Euclid = {euclid(nguoi, TB):5.2f}   Mahalanobis = {mahalanobis(nguoi, TB):4.2f}")


# --- Phần 2: hai phân phối xác suất trên các ô 0..9 ---
def kl(p, q):
    tong = 0.0
    for a, b in zip(p, q):
        if a > 0:
            if b == 0:
                return math.inf
            tong += a * math.log(a / b)
    return tong


def wasserstein(p, q):
    du, tong = 0.0, 0.0
    for a, b in zip(p, q):
        du += a - b
        tong += abs(du)
    return tong


P = [0.5, 0.5] + [0.0] * 8
Q = [0.0] * DICH + [0.5, 0.5] + [0.0] * (8 - DICH)
print(f"\n--- Phần 2a: Q cách P {DICH} ô, không chồng lên nhau ---")
print(f"KL = {kl(P, Q)}   Wasserstein = {wasserstein(P, Q)}")

M, N = [0.9, 0.1], [0.5, 0.5]
print("\n--- Phần 2b: đổi chiều đo ---")
print(f"KL:           M->N = {kl(M, N):.3f}   N->M = {kl(N, M):.3f}")
print(f"Wasserstein:  M->N = {wasserstein(M, N):.3f}   N->M = {wasserstein(N, M):.3f}")
