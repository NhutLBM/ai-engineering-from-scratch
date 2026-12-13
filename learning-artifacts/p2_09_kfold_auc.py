"""Phase 2, bài 09: K-fold và AUC.

Chạy:  python3 learning-artifacts/p2_09_kfold_auc.py
"""
import random

# ====== THỬ ĐỔI SỐ Ở ĐÂY ======
K = 5               # chia thành mấy phần: thử 5, rồi thử 2
PHAN_BIET = 0.0     # model phân biệt spam giỏi cỡ nào: thử 0.0, rồi thử 3.0
# ==============================

# --- Phần 1: K-fold trên 10 mẫu dữ liệu ---
mau = list(range(10))
so_lan_cham = [0] * 10
print(f"--- Phần 1: K-fold, K = {K} ---")
for i in range(K):
    val = mau[i::K]
    print(f"lượt {i + 1}:  ", " ".join("[VAL]" if m in val else "train" for m in mau))
    for m in val:
        so_lan_cham[m] += 1
print("số lần mỗi mẫu được dùng làm VAL:", so_lan_cham)

# --- Phần 2: AUC ---
# Lấy mọi cặp (1 spam, 1 bình thường). AUC = tỷ lệ cặp mà spam có điểm cao hơn.
random.seed(1)
spam = [random.gauss(PHAN_BIET, 1) for _ in range(1500)]
thuong = [random.gauss(0, 1) for _ in range(1500)]
auc = sum(s > t for s in spam for t in thuong) / (len(spam) * len(thuong))
print(f"\n--- Phần 2: AUC, PHAN_BIET = {PHAN_BIET} ---")
print(f"AUC = {auc:.2f}")
