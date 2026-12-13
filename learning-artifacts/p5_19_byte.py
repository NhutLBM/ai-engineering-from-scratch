"""Phase 5, bài 19: một ký tự chiếm mấy byte?

Tokenizer kiểu byte (GPT, Llama) bắt đầu từ byte, rồi mới gộp dần.
Nếu chưa có luật gộp nào thì mỗi byte là 1 token.

Chạy:  python3 learning-artifacts/p5_19_byte.py
"""

# ====== THỬ ĐỔI Ở ĐÂY ======
CAU_CUA_BAN = "xin chào"          # thử tên bạn, một câu có dấu, hoặc emoji
# ===========================

for chu in ["a", "à", "ề", "👍", "👍🏽"]:
    b = chu.encode("utf-8")
    print(f"{chu}\t{len(b)} byte: {list(b)}")

print()
for cau in ["refund policy", "chính sách hoàn tiền", "chinh sach hoan tien", CAU_CUA_BAN]:
    print(f"{len(cau):>3} ký tự, {len(cau.encode('utf-8')):>3} byte:  {cau}")
