"""Phase 5, bài 14: tìm theo từ khóa (BM25), theo nghĩa (dense), và kết hợp (hybrid).

Chạy:  python3 learning-artifacts/p5_14_tim_kiem.py
"""
import math

# ====== THỬ ĐỔI Ở ĐÂY ======
CAU_HOI = 1             # thử 1, rồi thử 2
# ===========================

# Vectơ nghĩa được viết tay: [hoàn tiền, lỗi máy, giao hàng]. Model thật tự tạo ra chúng.
tai_lieu = [
    ("khách được hoàn tiền trong 7 ngày",            [1.0, 0.0, 0.1]),
    ("mã lỗi E42 là do máy in hết mực",              [0.0, 1.0, 0.0]),
    ("mã lỗi E17 là do máy in kẹt giấy",             [0.0, 1.0, 0.0]),
    ("máy không in được thì khởi động lại",          [0.0, 0.9, 0.1]),
    ("đơn hàng giao trong 2 ngày",                   [0.1, 0.0, 1.0]),
]
cau_hoi, vec_hoi, dung = {
    1: ("tôi muốn refund",     [1.0, 0.1, 0.1], 0),
    2: ("E17 nghĩa là gì",     [0.0, 1.0, 0.1], 2),
}[CAU_HOI]

docs = [d.lower().split() for d, _ in tai_lieu]
N, dai_tb = len(docs), sum(map(len, docs)) / len(docs)


def bm25(tu_hoi, doc, k1=1.5, b=0.75):
    diem = 0.0
    for t in tu_hoi:
        df = sum(t in d for d in docs)
        if t in doc:
            idf = math.log(1 + (N - df + 0.5) / (df + 0.5))                # từ hiếm: điểm cao
            tf = doc.count(t)
            diem += idf * tf * (k1 + 1) / (tf + k1 * (1 - b + b * len(doc) / dai_tb))
    return diem


def cosine(a, b):
    return sum(x * y for x, y in zip(a, b)) / math.sqrt(sum(x * x for x in a) * sum(x * x for x in b))


def xep_hang(diem):     # tài liệu điểm 0 coi như không tìm thấy
    return [i for i in sorted(range(N), key=lambda i: -diem[i]) if diem[i] > 0]


tu_khoa = xep_hang([bm25(cau_hoi.lower().split(), d) for d in docs])
nghia = xep_hang([cosine(vec_hoi, v) for _, v in tai_lieu])


def rrf(*bang, k=60):   # cộng 1/(k + hạng): chỉ dùng THỨ HẠNG, không dùng điểm
    return xep_hang([sum(1 / (k + b.index(i) + 1) for b in bang if i in b) for i in range(N)])


print(f"câu hỏi:  {cau_hoi}\ncần tìm:  {tai_lieu[dung][0]}\n")
for ten, bang in [("từ khóa (BM25)", tu_khoa), ("nghĩa (dense)", nghia), ("kết hợp (hybrid)", rrf(tu_khoa, nghia))]:
    hang = f"hạng {bang.index(dung) + 1}" if dung in bang else "KHÔNG THẤY"
    dau = tai_lieu[bang[0]][0] if bang else "(không có gì)"
    print(f"{ten:<17} đoạn cần tìm: {hang:<11} đứng đầu: {dau}")
