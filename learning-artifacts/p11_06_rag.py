"""Phase 11, bài 6: một hệ thống RAG nhỏ, đọc tài liệu từ p11_06_tai_lieu.txt.

Script làm đủ các bước cho tới khi có prompt hoàn chỉnh, không gọi LLM thật.
Bạn có thể chép prompt đó dán vào một chatbot để lấy câu trả lời.
Vector ở đây dùng TF-IDF, nên chỉ khớp theo từ. Sản phẩm thật sẽ thay hàm
tao_vector bằng một embedding model.

Chạy:  python learning-artifacts/p11_06_rag.py
"""
import math
import re
import sys
from pathlib import Path

import numpy as np

sys.stdout.reconfigure(encoding="utf-8")

# ====== THỬ ĐỔI Ở ĐÂY ======
CAU_HOI = "Bảo hành laptop ở đâu?"
TOP_K = 2
# ===========================


def tach_tu(chu):
    return re.findall(r"\w+", chu.lower())


# ---------- CHUẨN BỊ: làm một lần, và làm lại khi tài liệu thay đổi ----------
van_ban = Path(__file__).with_name("p11_06_tai_lieu.txt").read_text(encoding="utf-8")

# 1. Cắt: mỗi đoạn văn là một chunk
chunks = [d.strip() for d in re.split(r"\n\s*\n", van_ban) if d.strip()]

# 2. Biến mỗi chunk thành vector, từ càng hiếm càng nặng điểm
tu_dien = sorted({tu for c in chunks for tu in tach_tu(c)})
idf = np.array([math.log((1 + len(chunks)) / (1 + sum(tu in tach_tu(c) for c in chunks))) + 1
                for tu in tu_dien])


def tao_vector(chu):
    tu = tach_tu(chu)
    v = np.array([tu.count(t) for t in tu_dien]) * idf
    do_dai = np.linalg.norm(v)
    return v / do_dai if do_dai else v


# 3. Cất vào kho
kho = np.array([tao_vector(c) for c in chunks])

# ---------- TRẢ LỜI: làm lại với mỗi câu hỏi ----------
# 4. Biến câu hỏi thành vector, rồi tìm các chunk điểm cao nhất
diem = kho @ tao_vector(CAU_HOI)
chon = np.argsort(-diem)[:TOP_K]

# 5. Ghép chunk và câu hỏi vào prompt
tai_lieu = "\n".join(f"[{n}] {chunks[i]}" for n, i in enumerate(chon, 1))
prompt = f"""Bạn là nhân viên hỗ trợ của cửa hàng máy tính.
Chỉ trả lời dựa trên tài liệu dưới đây, và ghi số của đoạn bạn dùng, ví dụ [1].
Nếu tài liệu không nhắc tới, hãy nói không biết và mời khách gọi cửa hàng.

Tài liệu:
{tai_lieu}

Câu hỏi: {CAU_HOI}"""

print(f"Kho có {len(chunks)} chunk. Điểm của các chunk được lấy:")
for i in chon:
    print(f"  {diem[i]:.2f}  {chunks[i][:50]}...")
print(f"\n===== PROMPT GỬI CHO MODEL =====\n{prompt}")
