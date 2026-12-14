"""Phase 11, bài 3: kiểm tra JSON mà model trả về.

Các câu trả lời đã được viết sẵn để minh họa, script không gọi LLM thật.
Tin nhắn của khách: "Đơn 1042 của tôi mua 5 ngày rồi, tôi muốn hoàn tiền."

Chạy:  python learning-artifacts/p11_03_kiem_tra_json.py
"""
import json
import sys

sys.stdout.reconfigure(encoding="utf-8")

# ====== THỬ ĐỔI Ở ĐÂY ======
TRA_LOI = 5             # thử lần lượt 1, 2, 3, 4
# ===========================

cac_tra_loi = {
    1: 'Dạ đây là JSON ạ: {"nhan": "hoan_tien", "ma_don": 1042, "so_ngay": 5}',
    2: '{"nhan": "tra_hang", "ma_don": 1042, "so_ngay": "năm"}',
    3: '{"nhan": "hoan_tien", "ma_don": 1042, "so_ngay": 5}',
    4: '{"nhan": "hoan_tien", "ma_don": 1042, "so_ngay": 15}',
}

# schema: bản mô tả JSON phải có những gì
KIEU = {"nhan": str, "ma_don": int, "so_ngay": int}
NHAN_HOP_LE = ["giao_hang", "hoan_tien", "san_pham"]


def kiem_tra(chu):
    """Trả về danh sách lỗi. Danh sách rỗng nghĩa là đạt."""
    try:
        du_lieu = json.loads(chu)
    except json.JSONDecodeError:
        return ["không đọc được JSON"]
    loi = []
    for ten, kieu in KIEU.items():
        if ten not in du_lieu:
            loi.append(f"thiếu trường {ten}")
        elif not isinstance(du_lieu[ten], kieu):
            loi.append(f"{ten} phải là kiểu {kieu.__name__}, nhưng nhận được {du_lieu[ten]!r}")
    if du_lieu.get("nhan") not in NHAN_HOP_LE:
        loi.append(f"nhan phải là một trong {NHAN_HOP_LE}, nhưng nhận được {du_lieu.get('nhan')!r}")
    return loi


print('Khách: "Đơn 1042 của tôi mua 5 ngày rồi, tôi muốn hoàn tiền."')
print(f"Model: {cac_tra_loi[TRA_LOI]}\n")
cac_loi = kiem_tra(cac_tra_loi[TRA_LOI])
print("ĐẠT" if not cac_loi else "KHÔNG ĐẠT")
for l in cac_loi:
    print("  -", l)
