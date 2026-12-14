"""Phase 5, bài 22: chọn model theo bảng xếp hạng chung, hay theo dữ liệu của mình?

Điểm ở đây là số giả định để minh họa, không phải điểm của model thật.

Chạy:  python learning-artifacts/p5_22_chon_model.py
"""
import sys

sys.stdout.reconfigure(encoding="utf-8")

# ====== THỬ ĐỔI Ở ĐÂY ======
XEM_DU_LIEU_CUA_MINH = False        # thử False, rồi thử True
# ===========================

# Tỉ lệ tìm đúng (%) trên từng loại dữ liệu
cac_model = {
    "model A": {"tin tức": 88, "y khoa": 84, "lập trình": 86, "pháp luật": 82},
    "model B": {"tin tức": 80, "y khoa": 78, "lập trình": 75, "pháp luật": 79},
}
# Tự đo trên 50 câu hỏi thật của khách, bằng tiếng Việt
du_lieu_cua_minh = {"model A": 61, "model B": 83}

for ten, diem in cac_model.items():
    dong = f"{ten}   điểm trung bình trên bảng xếp hạng: {sum(diem.values()) / len(diem):.1f}"
    if XEM_DU_LIEU_CUA_MINH:
        dong += f"   |   trên dữ liệu của mình: {du_lieu_cua_minh[ten]}"
    print(dong)
