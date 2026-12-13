"""Phase 5, bài 01: xử lý tài liệu một kiểu, xử lý câu hỏi một kiểu khác.

Chạy:  python3 learning-artifacts/p5_01_lech_xu_ly.py
"""
import re
import unicodedata

# ====== THỬ ĐỔI Ở ĐÂY ======
DUNG_CHUNG_HAM = False      # thử False, rồi thử True
# ===========================


def cat_tu(cau):
    return re.findall(r"[^\W\d_]+|\d+", cau)


def xu_ly(cau):
    cau = unicodedata.normalize("NFC", cau)     # gộp chữ và dấu thành một ký tự
    return cat_tu(cau.lower())                  # rồi viết thường, rồi cắt


tai_lieu = [
    "Cửa hàng cho đổi trả trong 7 ngày",
    "Phí giao hàng nội thành là 20 nghìn",
    "Cửa hàng mở cửa từ 8 giờ sáng",
]
kho = [set(xu_ly(d)) for d in tai_lieu]         # tài liệu luôn đi qua xu_ly

# Người dùng gõ chữ hoa, trên máy lưu dấu thành ký tự riêng (NFD)
cau_hoi = unicodedata.normalize("NFD", "ĐỔI TRẢ trong mấy ngày")
tu_hoi = xu_ly(cau_hoi) if DUNG_CHUNG_HAM else cat_tu(cau_hoi)

print(f"DUNG_CHUNG_HAM = {DUNG_CHUNG_HAM}")
print(f"câu hỏi trên màn hình: {cau_hoi}")
print(f"token của câu hỏi:     {tu_hoi}\n")
for d, tu in zip(tai_lieu, kho):
    trung = [t for t in tu_hoi if t in tu]
    print(f"  trùng {len(trung)} từ {str(trung):<40} {d}")
