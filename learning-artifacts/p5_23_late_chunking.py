"""Phase 5, bài 23: late chunking = tạo vectơ cho cả tài liệu trước, cắt đoạn sau.

Vectơ ở đây viết tay, và attention được giả lập đơn giản: mỗi từ trộn thêm 40% nghĩa chung
của phần văn bản mà model nhìn thấy.

Chạy:  python learning-artifacts/p5_23_late_chunking.py
"""
import math
import sys

sys.stdout.reconfigure(encoding="utf-8")

# ====== THỬ ĐỔI Ở ĐÂY ======
CACH = "cat_truoc"      # thử "cat_truoc" (cách thường), rồi thử "cat_sau" (late chunking)
# ===========================

# Nghĩa của từng từ: [máy in, máy giặt, bảo hành]. Từ không có ở đây là [0, 0, 0].
NGHIA = {"máy_in": [1, 0, 0], "máy_giặt": [0, 1, 0], "bảo_hành": [0, 0, 1]}

# Mỗi tài liệu gồm 2 đoạn. Đoạn thứ hai chỉ nói "nó".
tai_lieu = [
    ["máy_giặt này rất bền", "nó được bảo_hành 24 tháng"],
    ["máy_in này rất bền",   "nó được bảo_hành 12 tháng"],
]
cau_hoi = "máy_in bảo_hành bao lâu"


def trung_binh(cac_vec):
    return [sum(cot) / len(cac_vec) for cot in zip(*cac_vec)]


def model(van_ban):
    """Trả về một vectơ cho mỗi từ, đã trộn nghĩa của các từ khác mà model nhìn thấy."""
    goc = [NGHIA.get(t, [0, 0, 0]) for t in van_ban.split()]
    chung = trung_binh(goc)
    return [[0.6 * x + 0.4 * c for x, c in zip(v, chung)] for v in goc]


def cosine(a, b):
    return sum(x * y for x, y in zip(a, b)) / math.sqrt(sum(x * x for x in a) * sum(x * x for x in b))


hoi = trung_binh(model(cau_hoi))
print(f"CACH = {CACH}\ncâu hỏi: {cau_hoi}?\n")
for cac_doan in tai_lieu:
    if CACH == "cat_truoc":             # model chỉ nhìn thấy từng đoạn riêng lẻ
        vec_doan = [trung_binh(model(d)) for d in cac_doan]
    else:                               # model đọc cả tài liệu, rồi mới chia vectơ từ về từng đoạn
        vec_tu, vec_doan = model(" ".join(cac_doan)), []
        for d in cac_doan:
            n = len(d.split())
            vec_doan.append(trung_binh(vec_tu[:n]))
            vec_tu = vec_tu[n:]
    print(f"  điểm {cosine(hoi, vec_doan[1]):.2f}   {cac_doan[1]}")
