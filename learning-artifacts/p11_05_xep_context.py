"""Phase 11, bài 5: xếp các phần vào context window có hạn.

Số token được viết sẵn và làm nhỏ lại cho dễ nhìn, script không gọi LLM thật.
Bản tóm tắt cũng được giả định là đã giữ lại mã đơn.
Ở lượt 1, khách nói: "Đơn của tôi là 1042." Giờ là lượt 11, khách hỏi:
"Đơn của tôi còn hoàn tiền được không?"

Chạy:  python learning-artifacts/p11_05_xep_context.py
"""
import sys

sys.stdout.reconfigure(encoding="utf-8")

# ====== THỬ ĐỔI Ở ĐÂY ======
LICH_SU = "tom_tat"     # thử "giu_het", rồi "3_luot_cuoi", rồi "tom_tat"
# ===========================

CUA_SO = 1000           # context window chứa được bấy nhiêu token
SYSTEM_PROMPT = 100
CAU_HOI = 30
DE_TRA_LOI = 200        # chừa chỗ cho model viết câu trả lời
MOI_LUOT = 60           # mỗi lượt trò chuyện cũ
SO_LUOT_CU = 10
MOI_DOAN = 100          # mỗi đoạn tài liệu tìm được
SO_DOAN_TIM_DUOC = 4

if LICH_SU == "giu_het":
    lich_su, nho_ma_don = SO_LUOT_CU * MOI_LUOT, True
elif LICH_SU == "3_luot_cuoi":
    lich_su, nho_ma_don = 3 * MOI_LUOT, False
else:                   # tóm tắt 7 lượt đầu thành 60 token + giữ 3 lượt cuối
    lich_su, nho_ma_don = 60 + 3 * MOI_LUOT, True

con_lai = CUA_SO - SYSTEM_PROMPT - CAU_HOI - DE_TRA_LOI - lich_su
so_doan = min(SO_DOAN_TIM_DUOC, con_lai // MOI_DOAN)

print(f"LICH_SU = {LICH_SU}\n")
for ten, token in [("system prompt", SYSTEM_PROMPT), ("lịch sử", lich_su),
                   ("tài liệu", so_doan * MOI_DOAN), ("câu hỏi", CAU_HOI),
                   ("để trả lời", DE_TRA_LOI)]:
    print(f"{ten:14} {token:4} token  {'#' * (token // 20)}")
print(f"\nđưa vào được {so_doan} / {SO_DOAN_TIM_DUOC} đoạn tài liệu")
print(f"còn nhớ mã đơn 1042: {'CÓ' if nho_ma_don else 'KHÔNG'}")
