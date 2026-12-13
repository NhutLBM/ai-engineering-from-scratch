"""Phase 5, bài 03: cộng trừ với từ, và điểm yếu của Word2Vec.

Vectơ ở đây được viết tay cho dễ nhìn: [hoàng gia, giới tính nữ, đồ uống lạnh, bóng đá].
Vectơ thật có hàng trăm chiều và do máy tự học, không có tên cho từng chiều.

Chạy:  python3 learning-artifacts/p5_03_phep_tinh_tu.py
"""
import math

# ====== THỬ ĐỔI Ở ĐÂY ======
PHEP_TINH = ("vua", "đàn_ông", "phụ_nữ")    # nghĩa là: vua - đàn_ông + phụ_nữ
# ===========================

V = {
    "vua":       [0.9, 0.1, 0.0, 0.0],
    "nữ_hoàng":  [0.9, 0.9, 0.0, 0.0],
    "đàn_ông":   [0.1, 0.1, 0.0, 0.1],
    "phụ_nữ":    [0.1, 0.9, 0.0, 0.1],
    "trà_đá":    [0.0, 0.0, 0.9, 0.0],
    "cầu_thủ":   [0.0, 0.1, 0.0, 0.9],
    "đá":        [0.0, 0.0, 0.5, 0.5],      # MỘT vectơ cho cả "nước đá" và "đá bóng"
}


def cosine(a, b):
    d = sum(x * y for x, y in zip(a, b))
    return d / math.sqrt(sum(x * x for x in a) * sum(x * x for x in b))


a, b, c = PHEP_TINH
kq = [x - y + z for x, y, z in zip(V[a], V[b], V[c])]
print(f"{a} - {b} + {c} = {[round(v, 1) for v in kq]}")
gan = max((t for t in V if t not in PHEP_TINH), key=lambda t: cosine(kq, V[t]))
print(f"từ gần nhất: {gan}  ({cosine(kq, V[gan]):.2f})\n")

print("từ 'đá' có đúng một vectơ, dù đứng trong câu nào:")
for cau, tu in [("cho tôi ly nước đá", "trà_đá"), ("tối nay đi đá bóng", "cầu_thủ")]:
    print(f"  '{cau}'   đá giống {tu}: {cosine(V['đá'], V[tu]):.2f}")
