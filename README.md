# 🌿 Phương Tễ Học - Hệ Thống Học Tập Tương Tác

Ứng dụng web học tập môn Phương Tễ Học (Y Học Cổ Truyền) với giao diện hiện đại, tương tác cao.

## ✨ Tính Năng

### 📚 Danh Sách Bài Thuốc
- Hiển thị danh sách bài thuốc với thông tin tổng quan
- Tìm kiếm theo tên bài thuốc, vị thuốc, triệu chứng
- Theo dõi tiến độ học tập cho từng bài

### 📖 Chi Tiết Bài Thuốc
Mỗi bài thuốc bao gồm đầy đủ thông tin:
- **Thông tin tổng quan**: Tên (Việt + Hán), nguồn gốc, nhóm phương tễ
- **Công năng & Chủ trị**: Triệu chứng, lưỡi, mạch
- **Thành phần**: Bảng vị thuốc, liều lượng, vai trò (Quân-Thần-Tá-Sứ), chức năng
- **Phân tích Quân-Thần-Tá-Sứ**: Giải thích chi tiết cơ chế phối ngũ
- **Cơ chế bệnh sinh**: Giải thích theo Y Học Cổ Truyền
- **Cách dùng & Bào chế**: Hướng dẫn sắc thuốc
- **Chống chỉ định**: Các trường hợp không nên dùng
- **Gia giảm**: Điều chỉnh theo triệu chứng
- **Phụ phương**: Các bài thuốc liên quan

### 🃏 Flashcard Ôn Tập
- Hệ thống flashcard thông minh
- Lật thẻ tương tác
- Đánh dấu "Đã thuộc" / "Cần ôn lại"
- Lọc theo chế độ "Tất cả" hoặc "Cần ôn"
- Lưu tiến độ tự động
- Hiển thị % hoàn thành

### 📝 Trắc Nghiệm MCQ
- **10 câu hỏi/bài thuốc** theo thang Bloom 2-3-4:
  - **Mức 2 (Hiểu)**: Giải thích cơ chế, vai trò vị thuốc
  - **Mức 3 (Vận dụng)**: Áp dụng vào tình huống lâm sàng
  - **Mức 4 (Phân tích)**: So sánh, phân tích sâu
- 4 đáp án A-B-C-D
- Giải thích chi tiết sau mỗi câu
- Tính điểm tự động
- Xem kết quả & phân tích

## 🎨 Thiết Kế

- Giao diện hiện đại, responsive (desktop + mobile)
- Màu sắc trang nhã (vàng ngà, hổ phách, xanh ngọc)
- Hiệu ứng mượt mà (lật thẻ, hover, transitions)
- Font chữ dễ đọc (Noto Sans, Noto Serif)

## 🚀 Cách Sử Dụng

### Mở Trực Tiếp
1. Clone repository này
2. Mở file `phuong-te-app.html` bằng trình duyệt web
3. Không cần cài đặt gì thêm!

```bash
git clone https://github.com/minhthu7411/phuongtehoc.git
cd phuongtehoc
# Double-click file phuong-te-app.html hoặc:
# Windows: start phuong-te-app.html
# Mac: open phuong-te-app.html
# Linux: xdg-open phuong-te-app.html
```

### Hoặc Dùng Live Server (VSCode)
1. Mở thư mục trong VSCode
2. Cài extension "Live Server"
3. Click chuột phải vào `phuong-te-app.html` → "Open with Live Server"

## 📚 Nội Dung Hiện Tại

### Bài Thuốc Đã Có:
1. **Ma Hoàng Thang** (麻黃湯)
   - Nguồn: Thương Hàn Luận
   - Nhóm: Giải Biểu - Tản Ôn Giải Biểu
   - Công năng: Phát hãn giải biểu, tuyên Phế bình suyễn

2. **Quế Chi Thang** (桂枝湯)
   - Nguồn: Thương Hàn Luận
   - Nhóm: Giải Biểu - Tản Ôn Giải Biểu
   - Công năng: Giải cơ phát biểu, điều hòa doanh vệ

### Mỗi bài có:
- ✅ 15-16 flashcards
- ✅ 10 câu trắc nghiệm (Bloom 2-3-4)
- ✅ Thông tin chi tiết đầy đủ

## 🛠️ Công Nghệ

- **Frontend**: React 18 (via CDN)
- **Styling**: Tailwind CSS (via CDN)
- **Storage**: LocalStorage (lưu tiến độ học tập)
- **No build required**: Single HTML file - mở trực tiếp trên trình duyệt!

## 📖 Nguồn Tài Liệu

Dữ liệu được trích xuất từ:
- **Giáo trình**: Phương Tễ Học - Sách đào tạo bác sĩ Y học cổ truyền, Ấn bản lần 2
- **Chủ biên**: TS.BS. Lê Bảo Lưu, ThS.BS Nguyễn Trường Minh Thế
- **Đơn vị**: Bộ môn Y học cổ truyền Cơ sở - Đại học Y Dược TP. HCM
- **NXB**: Đại học Quốc gia TP.HCM, 2025

## ⚠️ Lưu Ý

- Nội dung chỉ phục vụ mục đích **học tập**
- **KHÔNG** thay thế tư vấn y tế chuyên nghiệp
- Mọi quyết định điều trị cần có sự giám sát của bác sĩ

## 🤝 Đóng Góp

Nếu bạn muốn đóng góp:
- Báo lỗi/đề xuất: Tạo [Issue](https://github.com/minhthu7411/phuongtehoc/issues)
- Thêm bài thuốc mới
- Cải thiện giao diện
- Thêm tính năng mới

## 📝 License

Nội dung giáo trình thuộc bản quyền của tác giả và NXB Đại học Quốc gia TP.HCM.

---

**Phát triển bởi**: Hệ thống AI hỗ trợ học tập Y Học Cổ Truyền 🌿

**Liên hệ**: [GitHub @minhthu7411](https://github.com/minhthu7411)
