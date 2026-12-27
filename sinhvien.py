danh_sach_sinh_vien = []


def them_sinh_vien():
    """
    Thêm sinh viên mới vào danh sách.

    Args:
        Không có.

    Returns:
        None: Không trả về giá trị.
    """
    ten = input("Nhập tên sinh viên: ")
    ma_sv = input("Nhập mã sinh viên: ")

    sinh_vien = {
        "ten": ten,
        "ma_sv": ma_sv
    }

    danh_sach_sinh_vien.append(sinh_vien)
    print("Thêm sinh viên thành công!")


def hien_thi_sinh_vien():
    """
    Hiển thị danh sách sinh viên.

    Args:
        Không có.

    Returns:
        None: Không trả về giá trị.
    """
    if not danh_sach_sinh_vien:
        print("Chưa có sinh viên nào!")
    else:
        for sv in danh_sach_sinh_vien:
            print("Tên:", sv["ten"])
            print("Mã sinh viên:", sv["ma_sv"])
