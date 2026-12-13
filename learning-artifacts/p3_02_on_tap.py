"""Ôn tập: precision và recall khi RAG lấy đoạn văn. ĐOÁN trước, rồi mới chạy.

Chạy:  python3 learning-artifacts/p3_02_on_tap.py
"""

# ====== THỬ ĐỔI SỐ Ở ĐÂY ======
SO_DOAN_LAY = 8         # lấy mấy đoạn đầu: thử 2, rồi thử 8
# ==============================

# Câu hỏi: "Cửa hàng có cho đổi trả hàng không?"
# Kết quả tìm kiếm, xếp từ điểm cao xuống thấp. True = thật sự cần để trả lời.
ket_qua = [
    ("Chính sách đổi trả trong 7 ngày", True),
    ("Giờ mở cửa các chi nhánh", False),
    ("Điều kiện để được hoàn tiền", True),
    ("Cách đăng ký thẻ thành viên", False),
    ("Sản phẩm không áp dụng đổi trả", True),
    ("Phí giao hàng nội thành", False),
    ("Tuyển dụng nhân viên bán hàng", False),
    ("Giới thiệu về cửa hàng", False),
]

lay_ve = ket_qua[:SO_DOAN_LAY]
co_ich = sum(can for _, can in lay_ve)
can_thiet = sum(can for _, can in ket_qua)

for ten, can in lay_ve:
    print(f"  {'[CẦN]  ' if can else '[thừa] '} {ten}")
print(f"\nprecision = {co_ich} có ích / {len(lay_ve)} lấy về   = {co_ich / len(lay_ve):.0%}")
print(f"recall    = {co_ich} tìm được / {can_thiet} cần thiết = {co_ich / can_thiet:.0%}")
