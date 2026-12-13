"""Bài 06: vì sao dùng log, và loss đo độ sai thế nào.

Chạy:  python3 learning-artifacts/06_log_va_loss.py
"""
import math

# ====== THỬ ĐỔI CÁC SỐ Ở ĐÂY ======
P_DUNG = 0.9      # xác suất model gán cho đáp án ĐÚNG: thử 0.5, rồi 0.01
SO_TU = 10        # số từ trong câu: thử 100, rồi 200
# ==================================

print("--- Phần 1: loss ---")
print(f"model cho đáp án đúng xác suất {P_DUNG}  ->  loss = {-math.log(P_DUNG):.3f}")

print("\n--- Phần 2: xác suất của cả câu ---")
P_MOI_TU = 0.01
tich = 1.0
tong_log = 0.0
for _ in range(SO_TU):
    tich = tich * P_MOI_TU
    tong_log = tong_log + math.log(P_MOI_TU)
print(f"câu có {SO_TU} từ, mỗi từ xác suất {P_MOI_TU}")
print(f"nhân các xác suất  = {tich}")
print(f"cộng các log       = {tong_log:.1f}")
