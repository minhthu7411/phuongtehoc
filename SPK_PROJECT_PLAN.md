# 📋 KẾ HOẠCH DỰ ÁN SẢN PHỤ KHOA WEB APP

## ✅ ĐÃ HOÀN THÀNH

### 1. Extract PDF
- ✅ **482 trang** đã extract thành công
- ✅ File: `spk_full_text.txt` (toàn bộ text)
- ✅ File: `spk_pages_data.json` (dữ liệu JSON)

## 🎯 CÔNG VIỆC TIẾP THEO

### Giai đoạn 1: Phân Tích Cấu Trúc
**File cần tạo:** `analyze_structure.py`

```python
# Nhiệm vụ:
# 1. Đọc spk_full_text.txt
# 2. Tìm tất cả CHƯƠNG, BÀI, MỤC (1.2.3...)
# 3. Lọc bỏ nội dung BANNED theo danh sách
# 4. Xuất: spk_structure_analyzed.json
```

**Danh sách BANNED (loại bỏ hoàn toàn):**
1. Các phương pháp thăm dò trong sản khoa
2. Thăm dò chẩn đoán trước sinh  
3. Thuốc và vaccine
4. Siêu âm trong sản khoa
5. Gây tê ngoài màng cứng giảm đau
6. Bệnh tim / tim mạch trong thai kỳ
7. Bệnh thận - tiết niệu
8. Lupus (SLE)
9. Thalassemia
10. **TOÀN BỘ Chương VI - Hậu sản**

### Giai đoạn 2: Tạo Học Liệu Chương 1 (Giải phẫu và Sinh lý)
**File:** `generate_chapter1.py`

Cho MỖI tiểu mục (ví dụ: 1.2.1, 1.2.2...):
- **5 câu MCQ** (4 đáp án, giải thích)
- **3-5 Flashcards** (Front/Back)

Cuối bài:
- **10 Case lâm sàng** (Bloom 2 & 3)

### Giai đoạn 3: Tạo Học Liệu Chương 3 (Chuyển dạ đẻ)
**File:** `generate_chapter3.py`

Tương tự Chương 1

### Giai đoạn 4: Tạo Học Liệu Chương 4 (Thai kỳ nguy cao)
**File:** `generate_chapter4.py`

Tương tự Chương 1

### Giai đoạn 5: Xử Lý Chương 2, 5 (lọc bỏ phần cấm)
**File:** `generate_chapter2_5.py`

Chỉ xử lý các bài KHÔNG nằm trong danh sách BANNED

### Giai đoạn 6: Xây Dựng Web App
**Files:**
- `index_home.html` - Trang chủ với 2 lựa chọn
- `san-phu-khoa/` - Thư mục riêng
  - `app.html`
  - `data/`
    - `formulas.json`
    - `flashcards.json`
    - `mcq.json`
    - `cases.json`

## 📊 ƯỚC TÍNH CÔNG VIỆC

### Số lượng dự kiến:
- **Chương 1**: ~10 bài → 50 mục → 250 MCQ + 200 Flashcards + 100 Cases
- **Chương 3**: ~15 bài → 75 mục → 375 MCQ + 300 Flashcards + 150 Cases  
- **Chương 4**: ~12 bài → 60 mục → 300 MCQ + 240 Flashcards + 120 Cases
- **Chương 2, 5**: ~20 bài (sau lọc) → 100 mục → 500 MCQ + 400 Flashcards + 200 Cases

**TỔNG CỘ

NG:**
- **~1,425 câu MCQ**
- **~1,140 Flashcards**
- **~570 Cases lâm sàng**

### Thời gian ước tính:
- Phân tích cấu trúc: 1-2 giờ
- Generate học liệu Chương 1-4: 4-6 giờ
- Generate Chương 2,5: 2-3 giờ
- Build web app: 1-2 giờ
- **TỔNG: 8-13 giờ làm việc**

## 🔄 HƯỚNG DẪN TIẾP TỤC

### Option A: Tôi làm tiếp (nhiều session)
Bạn gõ: **"Tiếp tục Giai đoạn 1"** → Tôi sẽ tạo script phân tích cấu trúc

### Option B: Làm từng chương
Bạn gõ: **"Làm Chương 1"** → Tôi tập trung vào Chương 1 trước

### Option C: Demo nhanh
Bạn gõ: **"Demo với 2 bài mẫu"** → Tôi làm 2 bài để bạn xem kết quả

## 📝 GHI CHÚ QUAN TRỌNG

### Quy tắc xử lý TỪNG tiểu mục:
- Đọc toàn bộ nội dung tiểu mục đó
- Tạo đúng 5 MCQ bám sát kiến thức
- Tạo 3-5 Flashcards phủ đủ khái niệm
- **KHÔNG tóm tắt, KHÔNG gộp mục**

### Bloom Level cho Cases:
- **Mức 2 (Hiểu)**: Giải thích cơ chế, phân biệt, diễn giải ý nghĩa
- **Mức 3 (Vận dụng)**: Áp dụng vào tình huống lâm sàng, lựa chọn xử trí

## 🎯 MỤC TIÊU CUỐI CÙNG

Web app với:
- ✅ Trang chủ chọn môn (Phương Tễ / Sản Phụ Khoa)
- ✅ Sản Phụ Khoa có ~40 bài (sau lọc)
- ✅ ~1,425 MCQ + ~1,140 Flashcards + ~570 Cases
- ✅ Lọc theo chương, theo bài
- ✅ Giao diện đẹp, responsive

---

**Hãy cho tôi biết bạn muốn tiếp tục như thế nào!** 🚀
