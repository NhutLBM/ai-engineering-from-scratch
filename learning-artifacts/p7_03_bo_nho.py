"""Phase 7, bài 3: nhiều head Q dùng chung K và V (GQA) để tiết kiệm bộ nhớ khi LLM viết chữ.

Số liệu theo cỡ Llama 3 70B: 80 layer, 64 head Q, mỗi head 128 chiều, mỗi số chiếm 2 byte.

Chạy:  python learning-artifacts/p7_03_bo_nho.py
"""
import sys

sys.stdout.reconfigure(encoding="utf-8")

# ====== THỬ ĐỔI Ở ĐÂY ======
SO_HEAD_KV = 64         # thử 64 (mỗi head Q có K, V riêng), rồi thử 8 (8 head Q dùng chung một cặp K, V)
# ===========================

SO_LAYER, SO_HEAD_Q, CHIEU_MOI_HEAD, SO_BYTE = 80, 64, 128, 2
SO_TOKEN = 8192         # độ dài hội thoại, gồm cả tài liệu RAG đưa vào

# mỗi token phải nhớ 2 vectơ (K và V) cho từng head KV, ở từng layer
gb = SO_LAYER * SO_HEAD_KV * CHIEU_MOI_HEAD * 2 * SO_BYTE * SO_TOKEN / 1e9

print(f"{SO_HEAD_Q} head Q, {SO_HEAD_KV} head K/V   ({SO_HEAD_Q // SO_HEAD_KV} head Q dùng chung một cặp K, V)")
print(f"bộ nhớ cho MỘT cuộc hội thoại {SO_TOKEN} token: {gb:.1f} GB")
