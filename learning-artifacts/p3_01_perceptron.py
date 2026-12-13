"""Phase 3, bài 01: một perceptron tự học.

Chạy:  python3 learning-artifacts/p3_01_perceptron.py
"""

# ====== THỬ ĐỔI Ở ĐÂY ======
BAI_TOAN = "AND"        # thử "AND", "OR", rồi "XOR"
# ===========================

DAP_AN = {
    "AND": [0, 0, 0, 1],    # ra 1 khi CẢ HAI bằng 1
    "OR":  [0, 1, 1, 1],    # ra 1 khi ÍT NHẤT MỘT bằng 1
    "XOR": [0, 1, 1, 0],    # ra 1 khi hai số KHÁC NHAU
}[BAI_TOAN]
DAU_VAO = [(0, 0), (0, 1), (1, 0), (1, 1)]

w1, w2, b = 0.0, 0.0, 0.0
lr = 0.1


def doan(x1, x2):
    tong = w1 * x1 + w2 * x2 + b        # dot product, rồi cộng bias
    return 1 if tong >= 0 else 0        # hàm bậc thang: chỉ có 0 hoặc 1


print(f"bài toán: {BAI_TOAN}")
for vong in range(1, 101):
    so_loi = 0
    for (x1, x2), dung in zip(DAU_VAO, DAP_AN):
        sai_so = dung - doan(x1, x2)    # 0 nếu đoán đúng
        w1 += lr * sai_so * x1
        w2 += lr * sai_so * x2
        b += lr * sai_so
        so_loi += sai_so != 0
    if vong <= 8 or so_loi == 0:
        print(f"  vòng {vong:>3}: sai {so_loi}/4   w1={w1:5.1f}  w2={w2:5.1f}  b={b:5.1f}")
    if so_loi == 0:
        print(f"HỌC XONG sau {vong} vòng")
        break
else:
    print("  ...")
    print("KHÔNG HỌC ĐƯỢC sau 100 vòng")

print()
for (x1, x2), dung in zip(DAU_VAO, DAP_AN):
    d = doan(x1, x2)
    print(f"  ({x1}, {x2}) -> đoán {d}, đáp án {dung}  {'đúng' if d == dung else 'SAI'}")
