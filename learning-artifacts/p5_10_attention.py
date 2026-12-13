"""Phase 5, bài 10: attention, nhìn lại đúng những từ quan trọng.

Đang dịch câu "con mèo đen ngủ" sang tiếng Anh: "the black cat sleeps".
Vectơ được viết tay cho dễ nhìn. Trong model thật, chúng do máy tự học.

Chạy:  python3 learning-artifacts/p5_10_attention.py
"""
import math

# ====== THỬ ĐỔI Ở ĐÂY ======
DANG_DICH = "cat"       # thử "cat", rồi "black", rồi "sleeps"
# ===========================

# câu gốc: mỗi từ một vectơ  [con vật, màu sắc, hành động]
cau_goc = {
    "con": [1.0, 0.0, 0.0],
    "mèo": [3.0, 0.0, 0.0],
    "đen": [0.0, 3.0, 0.0],
    "ngủ": [0.0, 0.0, 3.0],
}
# "câu hỏi" mà bộ dịch đặt ra khi sắp viết mỗi từ tiếng Anh
can_tim = {
    "cat":    [1.5, 0.0, 0.0],
    "black":  [0.0, 1.5, 0.0],
    "sleeps": [0.0, 0.0, 1.5],
}


def softmax(diem):
    mu = [math.exp(d - max(diem)) for d in diem]
    return [m / sum(mu) for m in mu]


q = can_tim[DANG_DICH]
diem = [sum(a * b for a, b in zip(q, v)) for v in cau_goc.values()]     # 1. dot product
trong_so = softmax(diem)                                                # 2. softmax
ngu_canh = [sum(w * v[i] for w, v in zip(trong_so, cau_goc.values()))   # 3. trung bình có trọng số
            for i in range(3)]

print(f"sắp viết từ: {DANG_DICH}\n")
print("từ gốc    điểm   chú ý")
for tu, d, w in zip(cau_goc, diem, trong_so):
    print(f"{tu:<8} {d:>5.1f}   {w:6.1%}  {'#' * round(w * 30)}")
print(f"\ntổng chú ý = {sum(trong_so):.0%}")
print(f"vectơ ngữ cảnh = {[round(x, 2) for x in ngu_canh]}   [con vật, màu sắc, hành động]")
