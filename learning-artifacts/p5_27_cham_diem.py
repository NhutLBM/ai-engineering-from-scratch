"""Phase 5, bài 27: chấm câu trả lời của RAG bằng hai thước đo.

  - faithfulness (trung thực):  bao nhiêu phần câu trả lời có trong tài liệu lấy về?
  - relevance (đúng trọng tâm): câu trả lời có nói về điều được hỏi không?

Ở đây chấm bằng cách so từ cho đơn giản. Thực tế, người ta nhờ một LLM khác chấm.

Chạy:  python learning-artifacts/p5_27_cham_diem.py
"""
import re
import sys

sys.stdout.reconfigure(encoding="utf-8")

# ====== THỬ ĐỔI Ở ĐÂY ======
TRA_LOI = 3             # thử 1, 2, rồi 3
# ===========================

cau_hoi = "Khách được hoàn tiền trong mấy ngày?"
tai_lieu = "Khách được hoàn tiền trong 7 ngày. Cần mang theo hóa đơn gốc. Cửa hàng mở cửa từ 8 giờ đến 21 giờ."
tra_loi = {
    1: "Khách được hoàn tiền trong 7 ngày. Cần mang theo hóa đơn gốc.",
    2: "Khách được hoàn tiền trong 7 ngày. Hàng giảm giá cũng được hoàn tiền.",
    3: "Cửa hàng mở cửa từ 8 giờ đến 21 giờ.",
}[TRA_LOI]


def tu(cau):
    return set(re.findall(r"\w+", cau.lower()))


print(f"câu hỏi:   {cau_hoi}\ntài liệu:  {tai_lieu}\ntrả lời:   {tra_loi}\n")

# Faithfulness: tách câu trả lời thành từng ý, rồi kiểm tra từng ý với tài liệu
cac_y = re.findall(r"[^.]+\.", tra_loi)
co_can_cu = 0
for y in cac_y:
    ok = tu(y) <= tu(tai_lieu)          # mọi từ của ý này đều có trong tài liệu
    co_can_cu += ok
    print(f"  {'[có trong tài liệu]   ' if ok else '[KHÔNG có trong tài liệu]'} {y.strip()}")

# Relevance: các từ chính của câu hỏi có xuất hiện trong câu trả lời không
tu_chinh = tu(cau_hoi) - {"mấy"}
dung_trong_tam = len(tu_chinh & tu(tra_loi)) / len(tu_chinh)

print(f"\nfaithfulness = {co_can_cu} / {len(cac_y)} ý = {co_can_cu / len(cac_y):.0%}")
print(f"relevance    = {dung_trong_tam:.0%}")
