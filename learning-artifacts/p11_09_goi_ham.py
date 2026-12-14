"""Phase 11, bài 9: một vòng function calling, từ yêu cầu của model tới kết quả.

Yêu cầu của model được viết sẵn để minh họa, script không gọi LLM thật.
Phần kiểm tra và chạy hàm thì chạy thật.

Chạy:  python learning-artifacts/p11_09_goi_ham.py
"""
import json
import sys

sys.stdout.reconfigure(encoding="utf-8")

# ====== THỬ ĐỔI Ở ĐÂY ======
YEU_CAU = 1             # thử lần lượt 1, 2, 3, 4
# ===========================

KHACH_DANG_HOI = "An"   # lấy từ phần đăng nhập, không lấy từ model

# model viết ra một trong các yêu cầu này
YEU_CAU_CUA_MODEL = {
    1: '{"ham": "tra_don_hang", "tham_so": {"ma_don": 1042}}',
    2: '{"ham": "tra_don_hang", "tham_so": {"ma_don": 1024}}',
    3: '{"ham": "xoa_don_hang", "tham_so": {"ma_don": 1042}}',
    4: '{"ham": "tra_don_hang", "tham_so": {"ma_don": 1050}}',
}

DON_HANG = {
    1042: {"khach": "An", "trang_thai": "đang giao", "ngay_toi": "mai"},
    1050: {"khach": "Bình", "trang_thai": "đã giao", "ngay_toi": "hôm qua"},
}


def tra_don_hang(ma_don):
    don = DON_HANG.get(ma_don)
    if don is None or don["khach"] != KHACH_DANG_HOI:
        return {"loi": f"Không tìm thấy đơn {ma_don} của khách này. Hãy hỏi lại mã đơn."}
    return {"trang_thai": don["trang_thai"], "ngay_toi": don["ngay_toi"]}


HAM_CHO_PHEP = {"tra_don_hang": tra_don_hang}


def chay(chu):
    """Code của bạn: đọc yêu cầu, kiểm tra, rồi mới chạy hàm."""
    yeu_cau = json.loads(chu)
    ham = HAM_CHO_PHEP.get(yeu_cau["ham"])
    if ham is None:
        return {"loi": f"Không có hàm {yeu_cau['ham']}."}
    ma_don = yeu_cau["tham_so"].get("ma_don")
    if not isinstance(ma_don, int):
        return {"loi": "ma_don phải là số nguyên."}
    return ham(ma_don)


print(f"Khách {KHACH_DANG_HOI} đang hỏi về đơn hàng.")
print(f"1. Model viết yêu cầu:    {YEU_CAU_CUA_MODEL[YEU_CAU]}")
ket_qua = chay(YEU_CAU_CUA_MODEL[YEU_CAU])
print(f"2. Code của bạn trả về:   {json.dumps(ket_qua, ensure_ascii=False)}")
print("3. Kết quả này được gửi lại cho model để nó viết câu trả lời.")
