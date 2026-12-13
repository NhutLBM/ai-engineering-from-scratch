"""Phase 5, bài 14: tìm bằng mẩu nhỏ, trả về cả mục lớn (parent-doc).

Chạy:  python3 learning-artifacts/p5_14_doan_cha.py
"""
import re

# ====== THỬ ĐỔI Ở ĐÂY ======
TRA_VE = "con"          # thử "con" (mẩu nhỏ), rồi thử "cha" (cả mục)
# ===========================

tai_lieu = {
    "Đổi trả": [
        "Khách được hoàn tiền trong 7 ngày.",
        "Hàng giảm giá thì chỉ được đổi, không hoàn tiền.",
        "Cần mang theo hóa đơn gốc.",
    ],
    "Giao hàng": [
        "Nội thành giao trong 2 ngày.",
        "Phí giao là 20 nghìn.",
        "Đơn trên 500 nghìn được miễn phí giao.",
    ],
}
cau_hoi = "khách được hoàn tiền trong mấy ngày"
CAN_BIET = ["7 ngày", "Hàng giảm giá", "hóa đơn"]       # đủ 3 ý thì mới trả lời trọn vẹn


def tu(cau):
    return set(re.findall(r"\w+", cau.lower()))


# 1. Cắt thành mẩu nhỏ (con), mỗi mẩu nhớ nó thuộc mục nào (cha)
mau = [(cau, muc) for muc, cac_cau in tai_lieu.items() for cau in cac_cau]

# 2. Tìm mẩu nhỏ khớp nhất với câu hỏi
con, cha = max(mau, key=lambda m: len(tu(cau_hoi) & tu(m[0])))

# 3. Đưa cho LLM mẩu nhỏ, hoặc cả mục chứa nó
dua_llm = con if TRA_VE == "con" else " ".join(tai_lieu[cha])

print(f"câu hỏi: {cau_hoi}?")
print(f"mẩu khớp nhất: '{con}'  (thuộc mục: {cha})\n")
print(f"TRA_VE = {TRA_VE}, LLM nhận được:\n  {dua_llm}\n")
co = [y for y in CAN_BIET if y in dua_llm]
print(f"có {len(co)}/{len(CAN_BIET)} ý cần để trả lời trọn vẹn: {co}")
