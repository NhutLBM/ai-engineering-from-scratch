"""Phase 2, bài 01: model HỌC quy luật hay chỉ HỌC THUỘC LÒNG?

Dữ liệu: mỗi email có 2 con số (số từ quảng cáo, số đường link).
Nhãn:    0 = bình thường, 1 = spam. Hai nhóm có phần lẫn vào nhau.

Chạy:  python3 learning-artifacts/p2_01_hoc_hay_thuoc_long.py
"""
import math
import random

# ====== THỬ ĐỔI Ở ĐÂY ======
MODEL = "thuoc_long"      # thử "thuoc_long", rồi thử "trung_tam"
# ===========================

random.seed(42)


def tao_email(n):
    du_lieu = []
    for _ in range(n):
        nhan = random.choice([0, 1])
        tam = 5 if nhan == 1 else 3
        du_lieu.append(((random.gauss(tam, 1.5), random.gauss(tam, 1.5)), nhan))
    return du_lieu


train = tao_email(200)      # dữ liệu để học
test = tao_email(1000)      # dữ liệu MỚI, model chưa từng thấy


def thuoc_long(x):
    """Nhớ hết 200 email. Gặp email mới thì chép nhãn của email giống nhất."""
    return min(train, key=lambda d: math.dist(x, d[0]))[1]


def tinh_tam(nhan):
    nhom = [x for x, y in train if y == nhan]
    return tuple(sum(cot) / len(nhom) for cot in zip(*nhom))


TAM = {0: tinh_tam(0), 1: tinh_tam(1)}


def trung_tam(x):
    """Chỉ nhớ điểm trung tâm của mỗi nhóm. Email gần tâm nào thì thuộc nhóm đó."""
    return min(TAM, key=lambda nhan: math.dist(x, TAM[nhan]))


def do_chinh_xac(model, du_lieu):
    return sum(model(x) == y for x, y in du_lieu) / len(du_lieu)


model = {"thuoc_long": thuoc_long, "trung_tam": trung_tam}[MODEL]
print(f"model: {MODEL}")
print(f"  đúng trên dữ liệu ĐÃ HỌC (train): {do_chinh_xac(model, train):.1%}")
print(f"  đúng trên dữ liệu MỚI (test):     {do_chinh_xac(model, test):.1%}")
print(f"  đoán bừa (test):                  {do_chinh_xac(lambda x: random.choice([0, 1]), test):.1%}")
