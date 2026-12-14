"""Phase 5, bài 23: cắt tài liệu thành từng đoạn (chunk) trước khi đưa vào RAG.

Chạy:  python learning-artifacts/p5_23_cat_doan.py
"""
import re
import sys

sys.stdout.reconfigure(encoding="utf-8")

# ====== THỬ ĐỔI Ở ĐÂY ======
CACH_CAT = "co_dinh"    # thử "co_dinh", rồi thử "de_quy"
KICH_THUOC = 100        # mỗi đoạn dài tối đa mấy ký tự
# ===========================

tai_lieu = """Giao hàng. Nội thành giao trong 2 ngày. Phí giao là 20 nghìn đồng.

Đổi trả. Khách được hoàn tiền trong vòng 7 ngày kể từ khi nhận hàng. Cần mang theo hóa đơn gốc.

Bảo hành. Máy in được bảo hành 12 tháng tại cửa hàng. Mực in không được bảo hành."""

cau_hoi = "khách được hoàn tiền trong vòng mấy ngày"
CAU_TRA_LOI = "hoàn tiền trong vòng 7 ngày"


def co_dinh(text, size):
    """Cứ đủ size ký tự là cắt, không cần biết đang ở giữa câu hay giữa từ."""
    return [text[i:i + size] for i in range(0, len(text), size)]


def de_quy(text, size, dau_cat=("\n\n", "\n", ". ", " ")):
    """Cắt ở ranh giới lớn nhất trước: khổ văn -> dòng -> câu -> từ. Đoạn đủ ngắn thì để yên."""
    if len(text) <= size:
        return [text]
    if not dau_cat:
        return co_dinh(text, size)
    dau, *con_lai = dau_cat
    doan, dem = [], ""
    for phan in text.split(dau):
        thu = dem + dau + phan if dem else phan
        if len(thu) <= size:
            dem = thu                                   # còn chỗ: gộp thêm vào
        else:
            if dem:
                doan.append(dem)
            dem = phan
            if len(phan) > size:                        # vẫn quá dài: cắt bằng dấu nhỏ hơn
                *xong, dem = de_quy(phan, size, con_lai)
                doan += xong
    return doan + [dem]


def tu(cau):
    return set(re.findall(r"\w+", cau.lower()))


cac_doan = {"co_dinh": co_dinh, "de_quy": de_quy}[CACH_CAT](tai_lieu, KICH_THUOC)
tot_nhat = max(cac_doan, key=lambda d: len(tu(cau_hoi) & tu(d)))        # đoạn chung nhiều từ nhất

print(f"CACH_CAT = {CACH_CAT}, KICH_THUOC = {KICH_THUOC}\n")
for i, d in enumerate(cac_doan, 1):
    print(f"[{i}]{'  <- RAG lấy đoạn này' if d is tot_nhat else ''}\n    {' '.join(d.split())}")
print(f"\ncâu hỏi: {cau_hoi}?")
print(f"đoạn lấy về có chứa trọn câu trả lời: {'CÓ' if CAU_TRA_LOI in tot_nhat else 'KHÔNG'}")
