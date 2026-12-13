"""Phase 5, bài 19: BPE, tự học cách cắt từ bằng việc gộp cặp hay gặp nhất.

Chạy:  python3 learning-artifacts/p5_19_bpe.py
"""
from collections import Counter

# ====== THỬ ĐỔI Ở ĐÂY ======
SO_LAN_GOP = 0          # thử 0, rồi 4, rồi 12
# ===========================

# văn bản để học: từ và số lần xuất hiện
kho = {"low": 5, "lower": 2, "newest": 6, "widest": 3}
tu_moi = ["lowest", "newer"]        # hai từ CHƯA TỪNG có trong kho


def gop(manh, cap):
    ra, i = [], 0
    while i < len(manh):
        if tuple(manh[i:i + 2]) == cap:
            ra.append(manh[i] + manh[i + 1])
            i += 2
        else:
            ra.append(manh[i])
            i += 1
    return ra


tu_dien = {tu: list(tu) + ["_"] for tu in kho}      # bắt đầu: cắt rời từng chữ, _ là cuối từ
luat = []
for lan in range(SO_LAN_GOP):
    cap = Counter()
    for tu, manh in tu_dien.items():
        for c in zip(manh, manh[1:]):
            cap[c] += kho[tu]
    if not cap:
        break
    hay_nhat, so_lan = cap.most_common(1)[0]
    luat.append(hay_nhat)
    tu_dien = {tu: gop(manh, hay_nhat) for tu, manh in tu_dien.items()}
    print(f"gộp lần {lan + 1:>2}: '{hay_nhat[0]}' + '{hay_nhat[1]}'  (gặp {so_lan} lần)")


def cat(tu):                                        # áp dụng các luật đã học, đúng thứ tự
    manh = list(tu) + ["_"]
    for cap in luat:
        manh = gop(manh, cap)
    return manh


print(f"\nsau {len(luat)} lần gộp:")
for tu in list(kho) + tu_moi:
    m = cat(tu)
    print(f"  {tu:<8}{'(từ mới)' if tu in tu_moi else '':<10}{len(m)} token: {m}")
