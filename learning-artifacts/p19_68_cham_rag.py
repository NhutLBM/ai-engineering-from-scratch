"""Phase 19, bài 68: chấm 4 hệ thống RAG, mỗi hệ thống hỏng một chỗ khác nhau.

Danh sách đoạn tìm được, câu trả lời và nhãn "đúng câu hỏi" được viết sẵn để
minh họa. Trong thực tế một LLM giám khảo chấm câu trả lời. Các con số được tính thật.

Chạy:  python3 learning-artifacts/p19_68_cham_rag.py
"""
import sys

sys.stdout.reconfigure(encoding="utf-8")

# ====== THỬ ĐỔI Ở ĐÂY ======
HE_THONG = "A"          # thử "A", "B", "C", "D"
K = 3                   # phần 2: thử 1. Chỉ lấy K đoạn đầu
# ===========================

DOAN = {
    "a": "Hoàn tiền: thời hạn là 7 ngày kể từ ngày mua",
    "b": "Hoàn tiền: khách cần mang theo hóa đơn",
    "d": "Đổi máy: thời hạn là 30 ngày kể từ ngày mua",
    "e": "Bảo hành: laptop được bảo hành 12 tháng",
    "f": "Bảo hành: khách gửi máy tại quầy số 2",
    "g": "Giao hàng: hàng tới trong 2 đến 3 ngày",
    "h": "Giao hàng: đơn trên 1 triệu đồng được miễn phí",
}
# Bộ đề: câu hỏi và các đoạn cần tìm, do NGƯỜI soạn
DE = [
    ("Hoàn tiền trong mấy ngày?", {"a"}),
    ("Laptop bảo hành mấy tháng, gửi ở đâu?", {"e", "f"}),
    ("Mua 2 triệu có mất phí ship không?", {"h"}),
]
# Mỗi câu: (thứ tự đoạn tìm được, [(ý trong câu trả lời, đoạn làm chứng)], trả lời đúng câu hỏi không)
KET_QUA = {
    "A": [("dbg", [("Thời hạn là 30 ngày.", "d")], 1),
          ("edb", [("Laptop được bảo hành 12 tháng.", "e")], 1),
          ("gbd", [("Hàng tới trong 2 đến 3 ngày.", "g")], 0)],
    "B": [("dba", [("Thời hạn là 7 ngày.", "a")], 1),
          ("bef", [("Bảo hành 12 tháng.", "e"), ("Gửi tại quầy số 2.", "f")], 1),
          ("gbh", [("Đơn trên 1 triệu được miễn phí.", "h")], 1)],
    "C": [("abd", [("Thời hạn là 7 ngày.", "a"), ("Tiền về thẻ sau 24 giờ.", None)], 1),
          ("efb", [("Bảo hành 12 tháng.", "e"), ("Có cho mượn máy khác.", None)], 1),
          ("hgb", [("Miễn phí ship.", "h"), ("Được tặng thêm chuột.", None)], 1)],
    "D": [("abd", [("Khách cần mang theo hóa đơn.", "b")], 0),
          ("efb", [("Bảo hành 12 tháng.", "e"), ("Gửi tại quầy số 2.", "f")], 1),
          ("hgb", [("Hàng tới trong 2 đến 3 ngày.", "g")], 0)],
}


def precision(tim_duoc, can):
    return sum(d in can for d in tim_duoc) / len(tim_duoc)


def recall(tim_duoc, can):
    return sum(d in can for d in tim_duoc) / len(can)


def hang_nghich_dao(tim_duoc, can):
    """1 / vị trí của đoạn đúng ĐẦU TIÊN. Trung bình qua các câu là MRR."""
    for vi_tri, d in enumerate(tim_duoc, 1):
        if d in can:
            return 1 / vi_tri
    return 0.0


def trung_thuc(cac_y, tim_duoc):
    """Bao nhiêu phần các ý có đoạn làm chứng trong những gì đã tìm được."""
    return sum(chung is not None and chung in tim_duoc for _, chung in cac_y) / len(cac_y)


bang = []
print(f"HỆ THỐNG {HE_THONG}, K = {K}\n")
for (cau, can), (thu_tu, cac_y, dung_cau_hoi) in zip(DE, KET_QUA[HE_THONG]):
    tim_duoc = thu_tu[:K]
    bang.append((precision(tim_duoc, can), recall(tim_duoc, can), hang_nghich_dao(tim_duoc, can),
                 trung_thuc(cac_y, tim_duoc), dung_cau_hoi))
    print(f"Khách hỏi: {cau}")
    for vi_tri, d in enumerate(tim_duoc, 1):
        print(f"   {vi_tri}. {'[CẦN]' if d in can else '     '} {DOAN[d]}")
    print(f"   Bot trả lời: {' '.join(y for y, _ in cac_y)}\n")

TEN = ["precision", "recall", "MRR", "trung thực", "đúng câu hỏi"]
for ten, cot in zip(TEN, zip(*bang)):
    print(f"{ten:13} {sum(cot) / len(cot):.2f}")
