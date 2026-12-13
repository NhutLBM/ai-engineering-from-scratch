"""Phase 5, bài 01: cắt câu thành từng token.

Chạy:  python3 learning-artifacts/p5_01_cat_tu.py
"""
import re

# ====== THỬ ĐỔI Ở ĐÂY ======
KIEU = "tieng_anh"      # thử "tieng_anh", rồi thử "unicode"
# ===========================

MAU = {
    # chỉ biết chữ A-Z không dấu, như trong bài học gốc
    "tieng_anh": r"[A-Za-z]+(?:'[A-Za-z]+)?|[0-9]+|[^\sA-Za-z0-9]",
    # [^\W\d_] nghĩa là "mọi chữ cái của mọi ngôn ngữ", kể cả ử, đ, ề
    "unicode": r"[^\W\d_]+(?:'[^\W\d_]+)?|\d+|[^\w\s]",
}


def cat_tu(cau):
    return re.findall(MAU[KIEU], cau)


print(f"kiểu cắt: {KIEU}\n")
for cau in ["The cats weren't running at 3pm.", "Cửa hàng đổi trả trong 7 ngày."]:
    tokens = cat_tu(cau)
    print(cau)
    print(f"  {len(tokens)} token: {tokens}\n")
