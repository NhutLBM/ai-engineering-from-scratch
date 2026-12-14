"""Phase 19, bài 66: hybrid lấy N ứng viên, reranker chấm lại và giữ 1 đoạn.

Thứ tự của hybrid, điểm của reranker và thời gian chấm đều được viết sẵn để
minh họa. Trong thực tế reranker là một cross-encoder, như bge-reranker-v2-m3.

Chạy:  python learning-artifacts/p19_66_rerank.py
"""
import sys

sys.stdout.reconfigure(encoding="utf-8")

# ====== THỬ ĐỔI Ở ĐÂY ======
N = 1                   # thử 1, 3, 5, 8: hybrid đưa mấy đoạn cho reranker
NGUONG = 0.0            # phần 2: thử 0.3. Điểm thấp hơn ngưỡng thì nói không biết
# ===========================

GIAY_MOI_DOAN = 0.02
DOAN = {
    "a": "Hoàn tiền: thời hạn là 7 ngày kể từ ngày mua.",
    "b": "Hoàn tiền: khách cần mang theo hóa đơn.",
    "c": "Đổi máy: áp dụng khi máy có lỗi của nhà sản xuất.",
    "d": "Đổi máy: thời hạn là 30 ngày kể từ ngày mua.",
    "e": "Bảo hành: laptop được bảo hành 12 tháng.",
    "f": "Bảo hành: khách gửi máy tại quầy số 2.",
    "g": "Giao hàng: hàng tới trong 2 đến 3 ngày.",
    "h": "Giao hàng: đơn trên 1 triệu đồng được miễn phí.",
}
# (câu hỏi, đoạn đúng, thứ tự hybrid trả về, điểm reranker; không ghi = 0.05)
CAU_HOI = [
    ("Hoàn tiền trong mấy ngày?", "a", "abdgcefh", {"a": 0.96, "d": 0.21, "b": 0.30}),
    ("Hoàn tiền cần giấy tờ gì?", "b", "abdcefgh", {"b": 0.93, "a": 0.25}),
    ("Đem laptop đi bảo hành ở đâu?", "f", "ecfdabgh", {"f": 0.91, "e": 0.40}),
    ("Mua 2 triệu thì có mất tiền ship không?", "h", "gabdhcef", {"h": 0.88, "g": 0.35}),
    ("Cửa hàng có sửa tivi không?", None, "cefdabgh", {"c": 0.12, "e": 0.09, "f": 0.08}),
]

so_dung = 0
for cau, dung, thu_tu, diem in CAU_HOI:
    ung_vien = thu_tu[:N]                                       # bước 1: hybrid lọc nhanh
    chon = max(ung_vien, key=lambda d: diem.get(d, 0.05))       # bước 2: reranker chấm kỹ
    cao_nhat = diem.get(chon, 0.05)
    tra_loi = chon if cao_nhat >= NGUONG else None
    ok = tra_loi == dung
    so_dung += ok
    print(f"{'[ĐÚNG]' if ok else '[SAI] '} {cau}")
    print(f"        {f'{cao_nhat:.2f}  {DOAN[chon]}' if tra_loi else f'{cao_nhat:.2f}  -> KHÔNG BIẾT'}")

print(f"\nN = {N}, NGUONG = {NGUONG}:  đúng {so_dung}/{len(CAU_HOI)},  reranker mất {N * GIAY_MOI_DOAN:.2f} giây mỗi câu")
