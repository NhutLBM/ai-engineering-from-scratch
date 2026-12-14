"""Phase 5, bài 22: cắt ngắn vectơ embedding để tiết kiệm bộ nhớ.

So sánh hai loại model (vectơ ở đây là giả lập, không phải model thật):
  - model thường:      thông tin rải đều trên cả 1024 số
  - model Matryoshka:  thông tin quan trọng được dồn về những số đầu

Chạy:  python learning-artifacts/p5_22_cat_ngan.py
"""
import sys

import numpy as np

sys.stdout.reconfigure(encoding="utf-8")

# ====== THỬ ĐỔI SỐ Ở ĐÂY ======
SO_CHIEU = 1024         # giữ lại mấy số đầu: thử 1024, 128, rồi 16
# ==============================

DU, SO_DOAN, SO_CAU_HOI = 1024, 2000, 500
rng = np.random.default_rng(0)


def chuan_hoa(v):       # đưa độ dài về 1, để dot product bằng cosine
    return v / np.linalg.norm(v, axis=1, keepdims=True)


def ti_le_dung(do_lon):
    """Câu hỏi i cần tìm đoạn i. Trả về tỉ lệ câu hỏi có đoạn đúng đứng đầu."""
    doan = rng.normal(size=(SO_DOAN, DU)) * do_lon
    nhieu = rng.normal(size=(SO_CAU_HOI, DU)) * np.sqrt(np.mean(do_lon ** 2)) * 3.0
    hoi = doan[:SO_CAU_HOI] + nhieu * (do_lon / np.sqrt(np.mean(do_lon ** 2))) ** 0.5
    doan, hoi = chuan_hoa(doan[:, :SO_CHIEU]), chuan_hoa(hoi[:, :SO_CHIEU])     # cắt, rồi chuẩn hóa lại
    return np.mean((hoi @ doan.T).argmax(axis=1) == np.arange(SO_CAU_HOI))


rai_deu = np.ones(DU)
don_ve_dau = 1 / np.sqrt(1 + np.arange(DU) / 20)

gb = 1_000_000 * SO_CHIEU * 4 / 1e9     # mỗi số float32 chiếm 4 byte
print(f"giữ {SO_CHIEU} / {DU} số đầu   ->   1 triệu đoạn văn chiếm {gb:.2f} GB\n")
print(f"model thường      tìm đúng: {ti_le_dung(rai_deu):6.1%}")
print(f"model Matryoshka  tìm đúng: {ti_le_dung(don_ve_dau):6.1%}")
