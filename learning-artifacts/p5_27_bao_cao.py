"""Phase 5, bài 27: đọc báo cáo điểm faithfulness của 10 câu hỏi thử. Điểm là số giả định.

Chạy:  python learning-artifacts/p5_27_bao_cao.py
"""
import sys

sys.stdout.reconfigure(encoding="utf-8")

# ====== THỬ ĐỔI Ở ĐÂY ======
XEM_DIEM_THAP = False           # phần 1: thử False, rồi thử True
GIAM_KHAO = "v1"                # phần 2: thử "v1", rồi thử "v2"
# ===========================

# Cùng một bộ câu trả lời của RAG, chấm bởi hai phiên bản giám khảo. v2 khó tính hơn.
diem = {
    "v1": [1.0, 0.95, 1.0, 0.9, 1.0, 0.95, 0.0, 1.0, 0.9, 0.9],
    "v2": [0.9, 0.80, 0.9, 0.8, 0.9, 0.80, 0.0, 0.9, 0.7, 0.7],
}[GIAM_KHAO]
cau_hoi = [
    "hoàn tiền trong mấy ngày", "phí giao hàng", "giờ mở cửa", "bảo hành bao lâu", "địa chỉ cửa hàng",
    "có giao ngoại thành không", "hàng giảm giá có được hoàn tiền không", "cần giấy tờ gì", "số điện thoại",
    "thanh toán bằng thẻ",
]

print(f"giám khảo {GIAM_KHAO}   điểm trung bình của {len(diem)} câu: {sum(diem) / len(diem):.2f}")
if XEM_DIEM_THAP:
    print("\n3 câu điểm thấp nhất:")
    for d, c in sorted(zip(diem, cau_hoi))[:3]:
        print(f"  {d:.2f}  {c}")
