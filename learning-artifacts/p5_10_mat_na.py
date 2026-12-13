"""Phase 5, bài 10: self-attention và mặt nạ (mask).

Các câu trong một lô phải dài bằng nhau, nên câu ngắn được chèn thêm token đệm.
Câu ở đây: "nước đá lạnh" + 3 token đệm.

Chạy:  python3 learning-artifacts/p5_10_mat_na.py
"""
import math

# ====== THỬ ĐỔI Ở ĐÂY ======
DUNG_MASK = False       # thử False, rồi thử True
# ===========================

tu = ["nước", "đá", "lạnh", "[đệm]", "[đệm]", "[đệm]"]
K = [[1.5, 0.0], [1.0, 0.6], [1.6, 0.0], [0.3, 0.3], [0.3, 0.3], [0.3, 0.3]]  # nhãn để so khớp
V = [[1.0, 0.0], [0.5, 0.5], [1.0, 0.0], [0.0, 0.0], [0.0, 0.0], [0.0, 0.0]]  # nội dung [đồ lạnh, bóng đá]
Q = [1.2, 0.2]          # câu hỏi của từ "đá": "tôi đang đứng cạnh những từ nào?"

diem = [sum(q * k for q, k in zip(Q, key)) for key in K]
if DUNG_MASK:
    diem = [-math.inf if t == "[đệm]" else d for t, d in zip(tu, diem)]     # exp(-inf) = 0

mu = [math.exp(d) for d in diem]
chu_y = [m / sum(mu) for m in mu]
moi = [sum(w * v[i] for w, v in zip(chu_y, V)) for i in range(2)]

print(f"DUNG_MASK = {DUNG_MASK}\ntừ 'đá' chú ý tới:")
for t, w in zip(tu, chu_y):
    print(f"  {t:<7} {w:6.1%}  {'#' * round(w * 40)}")
dem = sum(w for t, w in zip(tu, chu_y) if t == "[đệm]")
print(f"\nlãng phí vào token đệm: {dem:.1%}")
print(f"vectơ của 'đá'  [đồ lạnh, bóng đá]:  trước {V[1]}  ->  sau {[round(x, 2) for x in moi]}")
