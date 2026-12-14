"""Phase 19, bài 67: viết lại câu hỏi trước khi tìm, trên p19_so_tay.md.

BM25 được tính thật. Phần "LLM viết lại" được viết sẵn để chạy không cần mạng.
Trong thực tế đó là một lần gọi LLM, và HyDE thường đi với embedding.

Chạy:  python3 learning-artifacts/p19_67_viet_lai.py
"""
import math
import re
import sys
from pathlib import Path

sys.stdout.reconfigure(encoding="utf-8")

# ====== THỬ ĐỔI Ở ĐÂY ======
CACH = "hyde"            # thử "goc", "hyde", "nhieu_cach", "tach"
# ===========================

K = 2                   # đưa 2 đoạn đầu cho LLM trả lời
K1, B, RRF_K = 1.5, 0.75, 60
TU_THUA = set("thì có là được không ở đâu về mấy cho và với sao gì bao nhiêu".split())

# Mỗi câu trong sổ tay là một đoạn, có kèm tên mục ở đầu
van_ban = Path(__file__).with_name("p19_so_tay.md").read_text(encoding="utf-8")
DOAN = []
for muc in van_ban.split("\n## ")[1:]:
    ten, noi_dung = muc.strip().split("\n", 1)
    DOAN += [f"{ten}: {c.strip().rstrip('.')}" for c in re.split(r"(?<=\.)\s+", noi_dung.strip())]

# "can": mỗi đoạn cần tìm được nhận ra bằng một cụm từ có trong đoạn đó
CAU_HOI = [
    {"goc": "Ship về quê mấy hôm thì có?",
     "can": ["Hàng tới trong"],
     "hyde": "Giao hàng: hàng tới nơi trong 5 đến 7 ngày.",
     "nhieu_cach": ["Giao hàng mất mấy ngày?", "Bao lâu thì hàng tới?", "Thời gian vận chuyển là bao lâu?"],
     "tach": ["Ship về quê mấy hôm thì có?"]},
    {"goc": "Laptop bảo hành bao lâu và trả góp được mấy tháng?",
     "can": ["Laptop được", "Trả góp"],
     "hyde": "Bảo hành: laptop được bảo hành 24 tháng kể từ ngày mua.",
     "nhieu_cach": ["Laptop được bảo hành mấy tháng, có trả góp không?", "Thời hạn bảo hành laptop và trả góp?",
                    "Bảo hành laptop bao lâu, góp mấy tháng?"],
     "tach": ["Laptop bảo hành bao lâu?", "Trả góp như thế nào?"]},
    {"goc": "Quầy số 2 nhận việc gì?",
     "can": ["quầy số 2"],
     "hyde": "Thanh toán: nhân viên thu ngân nhận tiền mặt hoặc thẻ của khách.",
     "nhieu_cach": ["Quầy số 2 làm gì?", "Đến quầy số 2 để làm gì?", "Quầy số 2 phục vụ việc gì?"],
     "tach": ["Quầy số 2 nhận việc gì?"]},
]


def tach_tu(chu):
    return [t for t in re.findall(r"\w+", chu.lower()) if t not in TU_THUA]


KHO = [tach_tu(d) for d in DOAN]
DAI_TB = sum(map(len, KHO)) / len(KHO)


def tim(cau):
    """BM25: trả về số thứ tự các đoạn, tốt nhất đứng đầu."""
    diem = []
    for tu_doan in KHO:
        s = 0
        for t in set(tach_tu(cau)):
            n = sum(t in d for d in KHO)
            dem = tu_doan.count(t)
            s += math.log((len(KHO) - n + 0.5) / (n + 0.5) + 1) * dem * (K1 + 1) / (
                dem + K1 * (1 - B + B * len(tu_doan) / DAI_TB))
        diem.append(s)
    return [i for i in sorted(range(len(KHO)), key=lambda i: -diem[i]) if diem[i] > 0]


def rrf(cac_danh_sach):
    tong = {}
    for ds in cac_danh_sach:
        for hang, i in enumerate(ds, 1):
            tong[i] = tong.get(i, 0) + 1 / (RRF_K + hang)
    return sorted(tong, key=lambda i: -tong[i])


so_dung = 0
print(f"CACH = {CACH}\n")
for c in CAU_HOI:
    cau_tim = c[CACH] if isinstance(c[CACH], list) else [c[CACH]]
    ket_qua = [DOAN[i] for i in rrf([tim(q) for q in cau_tim])[:K]]     # tìm từng câu rồi gộp
    thay = sum(any(can in d for d in ket_qua) for can in c["can"])
    ok = thay == len(c["can"])
    so_dung += ok
    print(f"{'[ĐỦ]   ' if ok else '[THIẾU]'} Khách hỏi: {c['goc']}   (thấy {thay}/{len(c['can'])} đoạn cần)")
    for q in cau_tim:
        print(f"          đem đi tìm: {q}")
    for d in ket_qua or ["(không tìm thấy gì)"]:
        print(f"          -> {d}")
    print()
print(f"Đủ đoạn cần: {so_dung}/{len(CAU_HOI)} câu")
