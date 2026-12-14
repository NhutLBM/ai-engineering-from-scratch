"""Phase 11, bài 11: semantic cache, dùng lại câu trả lời cũ cho câu hỏi giống nghĩa.

Mỗi câu hỏi có một vector 2 chiều viết tay dưới dạng góc, để minh họa. Trong
thực tế embedding model tạo ra vector. Giá tiền cũng là số giả định.

Chạy:  python learning-artifacts/p11_11_cache.py
"""
import math
import sys

sys.stdout.reconfigure(encoding="utf-8")

# ====== THỬ ĐỔI Ở ĐÂY ======
NGUONG = 0.8            # thử 1.0, rồi 0.9, rồi 0.8
# ===========================

GIA_MOT_LAN_GOI = 200   # đồng

# (câu hỏi, góc của vector, ý thật sự của câu hỏi)
CAU_HOI = [
    ("Phí giao hàng bao nhiêu?", 0, "phí giao"),
    ("Ship hết bao nhiêu tiền?", -20, "phí giao"),
    ("Giao hàng mất mấy ngày?", 33, "thời gian giao"),
    ("Mấy ngày thì được hoàn tiền?", 90, "hoàn tiền"),
    ("Phí giao hàng bao nhiêu?", 0, "phí giao"),
    ("Trả máy lấy lại tiền trong bao lâu?", 105, "hoàn tiền"),
    ("Đổi máy khác trong mấy ngày?", 124, "đổi máy"),
]

cache = []              # các câu đã hỏi LLM: (câu hỏi, góc, ý)
so_lan_goi = tra_sai = 0

print(f"NGUONG = {NGUONG}\n")
for cau, goc, y in CAU_HOI:
    # tìm câu giống nhất trong cache; cosine của hai vector là cos của góc giữa chúng
    giong, cu = max(((math.cos(math.radians(goc - c[1])), c) for c in cache), default=(0, None))
    if giong >= NGUONG:
        sai = cu[2] != y
        tra_sai += sai
        print(f"CACHE   {cau}\n        giống {giong:.2f} với: {cu[0]}{'   <== TRẢ LỜI SAI Ý' if sai else ''}")
    else:
        so_lan_goi += 1
        cache.append((cau, goc, y))
        print(f"GỌI LLM {cau}")

print(f"\ngọi LLM {so_lan_goi} / {len(CAU_HOI)} lần, tốn {so_lan_goi * GIA_MOT_LAN_GOI} đồng")
print(f"trả lời sai ý: {tra_sai} câu")
