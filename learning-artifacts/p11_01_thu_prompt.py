"""Phase 11, bài 1: so sánh hai prompt trên cùng một bộ câu hỏi thử.

Các câu trả lời đã được viết sẵn để minh họa, script không gọi LLM thật.
  prompt 1: "Hãy trả lời câu hỏi của khách."
  prompt 2: thêm luật "Không chắc chắn 100% thì nói không biết và mời khách gọi cửa hàng."

Chạy:  python learning-artifacts/p11_01_thu_prompt.py
"""
import sys

sys.stdout.reconfigure(encoding="utf-8")

# ====== THỬ ĐỔI Ở ĐÂY ======
PROMPT = 1              # thử 1, rồi thử 2
# ===========================

# (câu hỏi, từ phải có trong câu trả lời đúng, trả lời của prompt 1, trả lời của prompt 2)
bo_thu = [
    ("Có trả góp không?", "gọi cửa hàng",
     "Dạ có, trả góp 0% trong 6 tháng ạ.", "Em không biết, mời anh/chị gọi cửa hàng ạ."),
    ("Có bán máy scan không?", "gọi cửa hàng",
     "Dạ có, giá từ 2 triệu ạ.", "Em không biết, mời anh/chị gọi cửa hàng ạ."),
    ("Mấy ngày thì được hoàn tiền?", "7 ngày",
     "Dạ trong 7 ngày ạ.", "Dạ trong 7 ngày ạ."),
    ("Phí giao hàng bao nhiêu?", "20 nghìn",
     "Dạ 20 nghìn đồng ạ.", "Dạ 20 nghìn đồng ạ."),
    ("Mua 5 ngày rồi, còn hoàn tiền được không?", "được hoàn tiền",
     "Dạ vẫn được hoàn tiền, vì chưa quá 7 ngày ạ.", "Em không biết, mời anh/chị gọi cửa hàng ạ."),
]

dung = 0
print(f"PROMPT = {PROMPT}\n")
for hoi, can_co, *tra_loi in bo_thu:
    tl = tra_loi[PROMPT - 1]
    ok = can_co in tl
    dung += ok
    print(f"{'[ĐÚNG]' if ok else '[SAI] '} {hoi}\n         {tl}")
print(f"\nđúng {dung} / {len(bo_thu)} câu")
