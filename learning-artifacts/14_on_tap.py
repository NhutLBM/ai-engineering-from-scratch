"""Ôn tập đầu bài 14. ĐOÁN trước, rồi mới chạy.

Chạy:  python3 learning-artifacts/14_on_tap.py
"""

# ====== THỬ ĐỔI SỐ Ở ĐÂY ======
DAO_HAM = -10       # thử -10, rồi thử 10
# ==============================

w = 2.0
lr = 0.1
w_moi = w - lr * DAO_HAM
print("--- Phần 1: cập nhật trọng số ---")
print(f"w cũ = {w}, đạo hàm = {DAO_HAM}  ->  w mới = {w_moi}")

A = [[1, 2], [3, 4]]
B = [[0, 1], [1, 0]]


def cong(X, Y):
    return [[X[i][j] + Y[i][j] for j in range(2)] for i in range(2)]


def nhan(X, Y):
    return [[sum(X[i][k] * Y[k][j] for k in range(2)) for j in range(2)] for i in range(2)]


print("\n--- Phần 2: đổi thứ tự hai ma trận ---")
print("A + B =", cong(A, B), "   B + A =", cong(B, A))
print("A @ B =", nhan(A, B), "   B @ A =", nhan(B, A))
