"""Phase 11, bài 10: cần bao nhiêu câu hỏi thử để tin được kết quả?

Script giả lập hai chatbot bằng số ngẫu nhiên, không gọi LLM thật.
Ta biết trước bản MỚI tệ hơn bản CŨ, rồi xem bài kiểm tra có phát hiện ra không.

Chạy:  python learning-artifacts/p11_10_bao_nhieu_cau.py
"""
import random
import sys

sys.stdout.reconfigure(encoding="utf-8")

# ====== THỬ ĐỔI Ở ĐÂY ======
SO_CAU_THU = 500         # thử 20, rồi thử 500
# ===========================

CU_DUNG = 0.90          # sức thật của bản cũ: đúng 90%
MOI_DUNG = 0.80         # sức thật của bản mới: đúng 80%, TỆ HƠN

random.seed(1)


def cham(suc_that):
    """Cho chatbot làm SO_CAU_THU câu, trả về tỉ lệ đúng."""
    return sum(random.random() < suc_that for _ in range(SO_CAU_THU)) / SO_CAU_THU


print(f"Sức thật: cũ {CU_DUNG:.0%}, mới {MOI_DUNG:.0%}. Mỗi lần kiểm tra dùng {SO_CAU_THU} câu.\n")
bi_lua = 0
for lan in range(1, 11):
    cu, moi = cham(CU_DUNG), cham(MOI_DUNG)
    sai = moi >= cu
    bi_lua += sai
    print(f"lần {lan:2}:  cũ {cu:4.0%}   mới {moi:4.0%}   {'<-- tưởng bản mới không tệ hơn' if sai else ''}")
print(f"\nbị lừa {bi_lua} / 10 lần")
