"""Phase 7, bài 5: residual (đường tắt) giúp thông tin gốc đi qua nhiều layer.

Cho một vectơ đi qua nhiều layer (trọng số ngẫu nhiên, chưa train), rồi xem còn giống ban đầu không.

Chạy:  python learning-artifacts/p7_05_di_duong_tat.py
"""
import sys

import numpy as np

sys.stdout.reconfigure(encoding="utf-8")

# ====== THỬ ĐỔI Ở ĐÂY ======
DUNG_RESIDUAL = False       # thử False, rồi thử True
# ===========================

CHIEU, SO_LAYER = 256, 12
rng = np.random.default_rng(0)


def norm(v):                # đưa các số về cùng một cỡ, để không phình to hay teo lại
    return v / np.sqrt(np.mean(v ** 2))


def layer(v):               # thay cho attention hoặc FFN: biến đổi vectơ theo một cách nào đó
    W = rng.normal(0, 0.3 / np.sqrt(CHIEU), (CHIEU, CHIEU))
    return W @ norm(v)


def giong(a, b):            # cosine: 100% = y hệt hướng ban đầu, 0% = không còn liên quan
    return a @ b / (np.linalg.norm(a) * np.linalg.norm(b))


goc = rng.normal(size=CHIEU)
x = goc.copy()
print(f"DUNG_RESIDUAL = {DUNG_RESIDUAL}\n\nsau layer   còn giống vectơ gốc")
for i in range(1, SO_LAYER + 1):
    x = x + layer(x) if DUNG_RESIDUAL else layer(x)
    if i in (1, 2, 4, 8, 12):
        d = max(giong(goc, x), 0)
        print(f"{i:>6}      {d:>5.0%}  {'#' * round(d * 30)}")
