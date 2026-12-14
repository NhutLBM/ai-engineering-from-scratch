"""Phase 11, bài 13: một câu hỏi đi qua cả ứng dụng, và chuyện gì xảy ra khi có sự cố.

Các model và sự cố được giả lập, script không gọi LLM thật và không chờ thật.

Chạy:  python learning-artifacts/p11_13_ung_dung.py
"""
import sys

sys.stdout.reconfigure(encoding="utf-8")

# ====== THỬ ĐỔI Ở ĐÂY ======
# "khong", "cache_hong", "model_chinh_hong", "moi_model_hong"
SU_CO = "model_chinh_hong"
# ===========================

CAU_HOI = "Mấy ngày thì được hoàn tiền?"
TAI_LIEU = "Hoàn tiền trong 7 ngày kể từ ngày mua."
cache = {}


def buoc(ten, ket_qua):
    print(f"  {ten:16} {ket_qua}")


def doc_cache(cau):
    if SU_CO == "cache_hong":
        raise ConnectionError("không kết nối được cache")
    return cache.get(cau)


def goi_model(ten):
    if SU_CO == "moi_model_hong" or (SU_CO == "model_chinh_hong" and ten == "model chính"):
        raise TimeoutError("máy chủ không trả lời")
    return "Dạ trong 7 ngày kể từ ngày mua ạ. [1]"


def goi_co_du_phong():
    """Thử model chính 3 lần, mỗi lần chờ lâu hơn. Vẫn hỏng thì thử model dự phòng."""
    for ten, so_lan in [("model chính", 3), ("model dự phòng", 1)]:
        for lan in range(so_lan):
            try:
                tra_loi = goi_model(ten)
                buoc(ten, "OK")
                return tra_loi
            except TimeoutError as loi:
                cho = f", chờ {2 ** lan} giây rồi thử lại" if lan + 1 < so_lan else ""
                buoc(ten, f"LỖI: {loi}{cho}")
    return None


def tra_loi_khach(cau):
    buoc("lọc đầu vào", "OK")
    try:
        cu = doc_cache(cau)
        buoc("cache", "có sẵn" if cu else "chưa có")
        if cu:
            return cu
    except ConnectionError as loi:
        buoc("cache", f"LỖI: {loi}, bỏ qua và đi tiếp")
    buoc("tìm tài liệu", f"[1] {TAI_LIEU}")
    tra_loi = goi_co_du_phong()
    if tra_loi is None:
        return "Hệ thống đang bận, anh/chị thử lại sau hoặc gọi cửa hàng giúp em ạ."
    buoc("lọc đầu ra", "OK")
    if SU_CO != "cache_hong":
        cache[cau] = tra_loi
    return tra_loi


print(f"SU_CO = {SU_CO}")
for lan in (1, 2):
    print(f"\nKhách {lan} hỏi: {CAU_HOI}")
    print(f"  ==> {tra_loi_khach(CAU_HOI)}")
