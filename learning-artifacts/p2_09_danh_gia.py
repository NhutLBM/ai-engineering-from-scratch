"""Phase 2, bài 09: vì sao "đúng 99%" có thể vô dụng.

1000 email, trong đó chỉ có 10 email là spam.
Model cho mỗi email một điểm nghi ngờ từ 0 đến 1.
Điểm >= NGUONG thì báo là spam.

Chạy:  python3 learning-artifacts/p2_09_danh_gia.py
"""
import random

# ====== THỬ ĐỔI SỐ Ở ĐÂY ======
NGUONG = 1.1        # thử 1.1 (không bao giờ báo spam), rồi 0.5, rồi 0.8
# ==============================

random.seed(7)
email = [(min(1, max(0, random.gauss(0.75, 0.15))), 1) for _ in range(10)]
email += [(min(1, max(0, random.gauss(0.25, 0.13))), 0) for _ in range(990)]

TP = sum(d >= NGUONG and y == 1 for d, y in email)   # spam, báo đúng
FP = sum(d >= NGUONG and y == 0 for d, y in email)   # email thường, bị báo oan
FN = sum(d < NGUONG and y == 1 for d, y in email)    # spam, bị bỏ sót
TN = sum(d < NGUONG and y == 0 for d, y in email)    # email thường, cho qua đúng

accuracy = (TP + TN) / len(email)
precision = TP / (TP + FP) if TP + FP else 0.0
recall = TP / (TP + FN)
f1 = 2 * precision * recall / (precision + recall) if precision + recall else 0.0

print(f"ngưỡng = {NGUONG}\n")
print(f"bắt đúng spam (TP): {TP:>4}     báo oan (FP):     {FP:>4}")
print(f"bỏ sót spam (FN):   {FN:>4}     cho qua đúng (TN):{TN:>4}\n")
print(f"accuracy  = {accuracy:.1%}")
print(f"precision = {precision:.1%}   (trong số bị báo spam, bao nhiêu là spam thật)")
print(f"recall    = {recall:.1%}   (trong số spam thật, bắt được bao nhiêu)")
print(f"F1        = {f1:.1%}")
