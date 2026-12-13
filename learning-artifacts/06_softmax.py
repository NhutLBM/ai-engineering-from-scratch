"""Bài 06: từ điểm số thô đến xác suất, rồi chọn từ.

Chạy:  python3 learning-artifacts/06_softmax.py
"""
import math
import random

# ====== THỬ ĐỔI CÁC SỐ Ở ĐÂY ======
TU = ["đẹp", "mưa", "xanh"]
DIEM = [2.0, 1.0, 0.1]      # điểm thô (logits) model cho mỗi từ
TEMPERATURE = 1.0           # thử 0.2, rồi thử 5.0
# ==================================


def softmax(diem, temperature):
    diem = [d / temperature for d in diem]
    lon_nhat = max(diem)
    mu = [math.exp(d - lon_nhat) for d in diem]   # exp: mọi số đều thành số dương
    tong = sum(mu)
    return [m / tong for m in mu]                 # chia cho tổng: cộng lại bằng 1


xac_suat = softmax(DIEM, TEMPERATURE)

print(f"temperature = {TEMPERATURE}\n")
for tu, d, p in zip(TU, DIEM, xac_suat):
    print(f"{tu:<5} điểm {d:>5}   xác suất {p:.3f}  {'#' * round(p * 40)}")
print(f"\ntổng xác suất = {sum(xac_suat):.3f}")

print("\nChọn từ 10 lần:", " ".join(random.choices(TU, weights=xac_suat, k=10)))
