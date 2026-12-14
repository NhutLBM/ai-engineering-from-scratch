"""Phase 11, bài 7: tìm theo nghĩa, tìm theo từ khóa, và kết hợp cả hai (hybrid).

Điểm "nghia" được viết tay để minh họa, trong thực tế embedding model tạo ra nó.
Điểm "tu_khoa" được tính thật: từ trùng càng hiếm thì điểm càng cao.
"hybrid" gộp 3 kết quả đầu của mỗi cách, chỉ dựa vào thứ hạng (RRF).

Chạy:  python learning-artifacts/p11_07_hybrid.py
"""
import math
import re
import sys

sys.stdout.reconfigure(encoding="utf-8")

# ====== THỬ ĐỔI Ở ĐÂY ======
CAU_HOI = 1             # thử 1, rồi thử 2
# ===========================

TAI_LIEU = [
    "Lỗi E-4021: tắt nguồn, thay hộp mực rồi bật lại.",
    "Lỗi E-4012: mở nắp sau, lấy giấy bị kẹt ra.",
    "Máy in bị hỏng: các bước tự kiểm tra tại nhà.",
    "Máy in được bảo hành 12 tháng, sửa tại cửa hàng.",
    "Phí giao hàng là 20 nghìn đồng.",
]
# số câu hỏi: (câu hỏi, vị trí của đoạn đúng, điểm theo nghĩa của 5 đoạn)
CAC_CAU = {
    1: ("Lỗi E-4021 sửa thế nào?", 0, [0.89, 0.90, 0.80, 0.60, 0.05]),
    2: ("Thời hạn sửa miễn phí là bao lâu?", 3, [0.20, 0.18, 0.40, 0.88, 0.15]),
}
cau_hoi, dung, diem_nghia = CAC_CAU[CAU_HOI]


def tach_tu(chu):
    return set(re.findall(r"[\w-]+", chu.lower()))


def diem_tu_khoa(doan):
    trung = tach_tu(cau_hoi) & tach_tu(doan)
    return sum(math.log(1 + len(TAI_LIEU) / sum(tu in tach_tu(d) for d in TAI_LIEU)) for tu in trung)


def xep_hang(diem):
    """Trả về vị trí của 3 đoạn điểm cao nhất, bỏ đoạn 0 điểm."""
    return [i for i in sorted(range(len(diem)), key=lambda i: -diem[i]) if diem[i] > 0][:3]


hang_nghia = xep_hang(diem_nghia)
hang_tu_khoa = xep_hang([diem_tu_khoa(d) for d in TAI_LIEU])

# RRF: mỗi danh sách cho đoạn ở hạng r số điểm 1 / (60 + r), rồi cộng lại
rrf = [0.0] * len(TAI_LIEU)
for danh_sach in (hang_nghia, hang_tu_khoa):
    for hang, i in enumerate(danh_sach, 1):
        rrf[i] += 1 / (60 + hang)
hang_hybrid = xep_hang(rrf)

print(f"Khách hỏi: {cau_hoi}")
for ten, ds in [("THEO NGHĨA", hang_nghia), ("THEO TỪ KHÓA", hang_tu_khoa), ("HYBRID", hang_hybrid)]:
    print(f"\n{ten}")
    for hang, i in enumerate(ds, 1):
        print(f"  {hang}. {TAI_LIEU[i]}{'   <== ĐOẠN ĐÚNG' if i == dung else ''}")
