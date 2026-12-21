# 🏥 Hệ Thống Học Tập Y Khoa - ĐHYHN

Medical education platform với nội dung tương tác cho sinh viên Y khoa Đại Học Y Hà Nội.

## 🌟 Tổng Quan

**Live Demo:** https://minhthu7411.github.io/phuongtehoc/

Hệ thống học tập Y khoa toàn diện với 2 môn học:
- **Phương Tễ Học** (Y học cổ truyền) - Hoàn chỉnh
- **Sản Phụ Khoa** (Y học hiện đại) - Phase 1/5

## 🎯 Môn Học

### 1. 🌿 Phương Tễ Học - Hoàn Chỉnh

**Link:** https://minhthu7411.github.io/phuongtehoc/phuong-te-full.html

**Nội dung:**
- ✅ **20 bài thuốc** kinh điển Y học cổ truyền
- ✅ **299 flashcards** tương tác
- ✅ **199 câu hỏi MCQ** (Bloom 2-3-4)

**Phân nhóm bài thuốc:**
- 🌬️ **Giải Biểu** (10 bài): Ma Hoàng Thang, Quế Chi Thang, Hương Tô Ẩm, Tiểu Thanh Long Thang...
- 💊 **Thống Hạ** (5 bài): Ôn Tỳ Thang, Đại Hoàng Phụ Tử Thang, Ma Tử Nhân Hoàn...
- ⚖️ **Hòa Giải** (5 bài): Tiểu Sài Hồ Thang, Tiêu Dao Tán, Tứ Nghịch Tán...

### 2. 👶 Sản Phụ Khoa - Phase 1 Complete

**Link:** https://minhthu7411.github.io/phuongtehoc/san-phu-khoa-full.html

**Chương 1: Giải Phẫu và Sinh Lý (Hoàn thành)**
- ✅ **5 bài học** hoàn chỉnh
- ✅ **30 tiểu mục** với nội dung chi tiết
- ✅ **150 câu hỏi MCQ** (Bloom 2-3)
- ✅ **121 flashcards** tương tác
- ✅ **50 clinical cases** (10 cases/bài)

**5 Bài Học:**
1. **Bài 1:** Giải Phẫu Cơ Quan Sinh Dục Nữ (14 tiểu mục)
2. **Bài 2:** Sự Thụ Tinh, Làm Tổ và Phát Triển (6 tiểu mục)
3. **Bài 3:** Đặc Điểm và Chăm Sóc Trẻ Sơ Sinh (4 tiểu mục)
4. **Bài 4:** Hội Chứng Vàng Da Trẻ Sơ Sinh (4 tiểu mục)
5. **Bài 5:** Thay Đổi Giải Phẫu Sinh Lý Khi Có Thai (2 tiểu mục)

## ✨ Tính Năng

### 🎴 Flashcards Tương Tác
- Học thuộc nhanh với thẻ ghi nhớ có hiệu ứng lật 3D
- Format chuẩn với `**bold**` và xuống dòng
- Đánh dấu "đã thuộc" để theo dõi tiến độ

### 📝 Trắc Nghiệm MCQ
- Câu hỏi trắc nghiệm với 4 lựa chọn
- Giải thích chi tiết sau mỗi câu
- Phân loại theo Bloom Level 2-3-4
- Hiển thị màu xanh (đúng) / đỏ (sai) ngay lập tức

### 🏥 Clinical Cases
- Bài tập tình huống lâm sàng thực tế
- Kịch bản - Câu hỏi - Đáp án chi tiết
- Bloom Level 2-3 phù hợp với sinh viên
- 10 cases cho mỗi bài học

### 📊 Theo Dõi Tiến Độ
- Thanh tiến độ tròn hiển thị % hoàn thành
- Tính điểm theo % câu trả lời đúng
- Thống kê số câu đã làm / tổng số câu

### 📱 Responsive Design
- Hoạt động mượt mà trên Desktop, Tablet, Mobile
- UI hiện đại với Tailwind CSS
- Animation mượt mà, trải nghiệm tốt

## 📊 Tiến Độ Dự Án

### Sản Phụ Khoa - 5 Phases

| Phase | Chapter | Status | Lessons | Sections | MCQ | Flashcards | Cases |
|-------|---------|--------|---------|----------|-----|------------|-------|
| **Phase 0** | Demo | ✅ Done | 1 (partial) | 3 | 15 | 13 | 3 |
| **Phase 1** | 1: Giải phẫu và Sinh lý | ✅ Done | 5 | 30 | 150 | 121 | 50 |
| **Phase 2** | 3: Chu kỳ kinh nguyệt | 🔜 Next | ~9 | ~54 | ~270 | ~220 | 90 |
| **Phase 3** | 4 | ⏳ Planned | ~9 | ~54 | ~270 | ~220 | 90 |
| **Phase 4** | 2 & 5 (selected) | ⏳ Planned | ~8 | ~40 | ~200 | ~160 | 80 |
| **Phase 5** | Merge & Deploy | ⏳ Planned | - | - | - | - | - |
| **TOTAL** | - | **20%** | **~32** | **~181** | **~905** | **~734** | **313** |

### Nội Dung Loại Trừ

**10 chủ đề bị loại:**
1. Phương pháp thăm dò trong sản khoa
2. Chẩn đoán trước sinh
3. Thuốc và vaccine
4. Siêu âm trong sản khoa
5. Gây tê ngoài màng cứng
6. Bệnh tim/tim mạch trong thai kỳ
7. Bệnh thận - tiết niệu
8. Lupus (SLE)
9. Thalassemia
10. **TOÀN BỘ Chương VI - Hậu sản**

## 🛠️ Công Nghệ

### Tech Stack
- **Frontend:** React 18 (via CDN)
- **Styling:** Tailwind CSS 3 (via CDN)
- **Data:** Static JSON files
- **Hosting:** GitHub Pages
- **Deployment:** Automatic via git push

### Architecture
- Single-page applications (SPAs)
- Dynamic JSON loading via Fetch API
- No build tools required (CDN-based)
- Static site generation

## 📁 Cấu Trúc Project

```
phuongtehoc/
├── index.html                      # Homepage (2 subjects)
├── phuong-te-full.html            # Phương Tễ Học app
├── san-phu-khoa-full.html         # Sản Phụ Khoa app (Phase 1)
├── san-phu-khoa.html              # Sản Phụ Khoa demo (old)
│
├── chapter_1_complete.json        # Phase 1 data (183KB)
├── formulas_complete.json         # Phương Tễ data
├── flashcards_complete.json       # Phương Tễ flashcards
├── mcq_complete.json              # Phương Tễ MCQ
│
├── generate_phase1_auto.py        # Phase 1 auto-generator
├── verify_json.py                 # JSON validator
│
├── SPK_PHASES_PLAN.md            # 5-phase breakdown
├── PHASE1_COMPLETE_SUMMARY.md    # Phase 1 summary
└── README.md                      # This file
```

## 🚀 Hướng Dẫn Sử Dụng

### 1. Trực Tuyến (Recommended)
Truy cập: https://minhthu7411.github.io/phuongtehoc/

### 2. Chạy Local
```bash
# Clone repository
git clone https://github.com/minhthu7411/phuongtehoc.git
cd phuongtehoc

# Mở file HTML trong trình duyệt
# Windows:
start index.html

# macOS:
open index.html

# Linux:
xdg-open index.html
```

## 🔧 Development

### Generate Phase Content

```bash
# Generate Phase 1 (Chapter 1)
python generate_phase1_auto.py
# Output: chapter_1_complete.json
```

### Verify JSON Structure

```bash
# Validate JSON structure and content
python verify_json.py
# Output: Statistics + validation results
```

### Deploy to GitHub Pages

```bash
# Add changes
git add .

# Commit with message
git commit -m "Update content"

# Push to main branch
git push origin main

# GitHub Pages auto-deploys in 1-2 minutes
```

## 🎯 Quy Tắc Nội Dung

Mọi nội dung được tạo theo tiêu chuẩn chặt chẽ:

### Sản Phụ Khoa
- ✅ Xử lý TỪNG tiểu mục riêng lẻ
- ✅ **5 MCQ** cho MỖI tiểu mục (không thiếu, không thừa)
- ✅ **3-5 flashcards** cho MỖI tiểu mục
- ✅ **10 clinical cases** cho MỖI bài học
- ✅ **Bloom Level 2-3** cho TẤT CẢ câu hỏi
- ✅ Giải thích chi tiết cho mọi MCQ
- ✅ Format chuẩn: `\n` xuống dòng, `**text**` in đậm

### Phương Tễ Học
- ✅ **15 flashcards** mỗi bài thuốc
- ✅ **10 MCQ** mỗi bài thuốc
- ✅ **Bloom Level 2-3-4** phân bổ đều
- ✅ Thành phần đầy đủ: công năng, chủ trị, cơ chế, Quân-Thần-Tá-Sứ

## 📈 Statistics

### Tổng Quan

| Môn Học | Status | Lessons | Sections | MCQ | Flashcards | Cases |
|---------|--------|---------|----------|-----|------------|-------|
| **Phương Tễ Học** | ✅ 100% | 20 | - | 199 | 299 | - |
| **Sản Phụ Khoa** | ⏳ 20% | 5 | 30 | 150 | 121 | 50 |
| **TOTAL** | - | **25** | **30** | **349** | **420** | **50** |

### Phương Tễ Học (Complete)
- **Bài thuốc:** 20
  - Giải Biểu: 10
  - Thống Hạ: 5
  - Hòa Giải: 5
- **Flashcards:** 299 (15/bài)
- **MCQ:** 199 (10/bài)
  - Bloom 2: 60 câu
  - Bloom 3: 79 câu
  - Bloom 4: 60 câu

### Sản Phụ Khoa (Phase 1 Complete)
- **Chương hoàn thành:** 1/5 (20%)
- **Bài học:** 5
- **Tiểu mục:** 30
- **MCQ:** 150 (5/tiểu mục)
- **Flashcards:** 121 (3-5/tiểu mục)
- **Clinical Cases:** 50 (10/bài)

## 🤝 Đóng Góp

Mọi đóng góp để cải thiện hệ thống đều được hoan nghênh!

### Báo Lỗi
- Tạo Issue trên GitHub với mô tả chi tiết
- Include: browser, device, steps to reproduce

### Đề Xuất Tính Năng
- Tạo Issue với label "enhancement"
- Mô tả rõ tính năng và use case

### Pull Request
1. Fork repository
2. Tạo branch mới: `git checkout -b feature/my-feature`
3. Commit changes: `git commit -m 'Add new feature'`
4. Push to branch: `git push origin feature/my-feature`
5. Tạo Pull Request

## 📄 License

Educational project for ĐHYHN medical students.  
Dữ liệu từ giáo trình Y học, chỉ phục vụ mục đích học tập.

## 👨‍💻 Author

**Minh Thu** ([@minhthu7411](https://github.com/minhthu7411))

## 🙏 Acknowledgments

- Đại Học Y Hà Nội
- Y học cổ truyền Việt Nam
- Medical education community
- React & Tailwind CSS teams

## 🔗 Links

- **GitHub:** https://github.com/minhthu7411/phuongtehoc
- **Live App:** https://minhthu7411.github.io/phuongtehoc/
- **Issues:** https://github.com/minhthu7411/phuongtehoc/issues
- **Phương Tễ:** https://minhthu7411.github.io/phuongtehoc/phuong-te-full.html
- **Sản Phụ Khoa:** https://minhthu7411.github.io/phuongtehoc/san-phu-khoa-full.html

---

**Last Updated:** December 17, 2026  
**Version:** Phase 1 Complete  
**Status:** 🟢 Active Development

*Phát triển với ❤️ cho cộng đồng sinh viên Y khoa ĐHYHN*
