def tinh_diem_trung_binh(danh_sach_diem):
    """Tính điểm trung bình từ một danh sách điểm."""
    if not danh_sach_diem:
        return 0.0
    return sum(danh_sach_diem) / len(danh_sach_diem)


def xep_loai_hoc_luc(diem_tb):
    """Xếp loại học lực dựa trên thang điểm 10."""
    if diem_tb >= 8.5:
        return "Giỏi"
    elif diem_tb >= 7.0:
        return "Khá"
    elif diem_tb >= 5.5:
        return "Trung bình"
    else:
        return "Yếu"


def main():
    print("=== CHƯƠNG TRÌNH QUẢN LÝ & XẾP LOẠI ĐIỂM SINH VIÊN ===")
    ho_ten = input("Nhập họ và tên sinh viên: ").strip()
    so_mon = int(input("Nhập số lượng môn học: "))

    danh_sach_diem = []
    for i in range(1, so_mon + 1):
        while True:
            diem = float(input(f"Nhập điểm môn thứ {i} (0 - 10): "))
            if 0 <= diem <= 10:
                danh_sach_diem.append(diem)
                break
            print("Điểm không hợp lệ! Vui lòng nhập lại trong khoảng từ 0 đến 10.")

    diem_tb = tinh_diem_trung_binh(danh_sach_diem)
    hoc_luc = xep_loai_hoc_luc(diem_tb)

    print("\n--- KẾT QUẢ ---")
    print(f"Sinh viên: {ho_ten}")
    print(f"Danh sách điểm: {danh_sach_diem}")
    print(f"Điểm trung bình: {diem_tb:.2f}")
    print(f"Xếp loại học lực: {hoc_luc}")


if __name__ == "__main__":
    main()
