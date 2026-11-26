# Quản lý và Xếp loại Điểm Sinh viên (Python)

## 1. Thông tin sinh viên
- **Họ và tên:** Trần Bình Minh
- **Đơn vị:** Nhóm 338 - Khoa Công nghệ Thông tin, Trường Đại học Mỏ - Địa chất (HUMG)

## 2. Mô tả bài toán
Chương trình cho phép người dùng nhập họ tên sinh viên, số lượng môn học và điểm số từng môn (từ 0 đến 10). Sau khi kiểm tra tính hợp lệ của dữ liệu đầu vào, chương trình thực hiện:
- Tính điểm trung bình cộng của các môn học.
- Xếp loại học lực theo thang điểm 10:
  - **Giỏi:** $\ge 8.5$
  - **Khá:** $7.0 \le \text{Điểm TB} < 8.5$
  - **Trung bình:** $5.5 \le \text{Điểm TB} < 7.0$
  - **Yếu:** $< 5.5$

## 3. Cấu trúc thư mục
```text
bai-tap-python-github/
├── quan_ly_diem.py   # Mã nguồn chính của chương trình
└── README.md         # Tài liệu mô tả bài toán và hướng dẫn chạy
